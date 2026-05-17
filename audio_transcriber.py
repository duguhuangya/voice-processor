import os
import torch
import numpy as np
import soundfile as sf
from funasr import AutoModel

class AudioTranscriber:
    def __init__(self, model_name="paraformer-zh", device=None):
        if device is None:
            self.device = 'cuda' if torch.cuda.is_available() else 'cpu'
        else:
            self.device = device

        print(f"使用设备: {self.device}")
        print(f"加载模型: {model_name}")

        if model_name == "paraformer-zh":
            self.model = AutoModel(
                model="paraformer-zh",
                vad_model="fsmn-vad",
                vad_kwargs={"max_single_segment_time": 60000},
                punc_model="ct-punc",
                device=self.device
            )
        elif model_name == "paraformer-en":
            self.model = AutoModel(
                model="paraformer-en",
                vad_model="fsmn-vad",
                device=self.device
            )
        elif model_name == "sensevoice-small":
            self.model = AutoModel(
                model="iic/SenseVoiceSmall",
                device=self.device
            )
        else:
            self.model = AutoModel(
                model="paraformer-zh",
                vad_model="fsmn-vad",
                vad_kwargs={"max_single_segment_time": 60000},
                punc_model="ct-punc",
                device=self.device
            )

        print("模型加载完成")

    def transcribe(self, audio_path):
        try:
            result = self.model.generate(input=audio_path, batch_size_s=300)

            if isinstance(result, list) and len(result) > 0:
                res = result[0]
                text = res.get('text', '')

                # Debug: 写文件查看返回结构
                import json as _json
                with open('debug_result.json', 'w', encoding='utf-8') as _dbg:
                    _dbg.write(_json.dumps({
                        'keys': list(res.keys()),
                        'text_len': len(text),
                        'text_preview': text[:200],
                        'has_sentence_info': 'sentence_info' in res,
                        'has_timestamp': 'timestamp' in res,
                        'sentence_info_count': len(res.get('sentence_info', [])),
                        'sentence_info_first': str(res.get('sentence_info', [None])[0]) if res.get('sentence_info') else None,
                        'timestamp_count': len(res.get('timestamp', [])),
                        'timestamp_first': res.get('timestamp', [None])[0] if res.get('timestamp') else None,
                    }, ensure_ascii=False, indent=2))

                segments = []
                if 'sentence_info' in res:
                    segments = self._parse_sentence_info(res['sentence_info'])
                elif 'timestamp' in res:
                    segments = self._parse_timestamp(res['timestamp'], text)

                if not segments and text:
                    segments = [{'text': text, 'start': 0, 'end': 0, 'speaker': 0}]

                return {
                    'text': text,
                    'segments': segments,
                    'success': True
                }
            else:
                return {
                    'text': '',
                    'segments': [],
                    'success': False,
                    'error': '无转录结果'
                }

        except Exception as e:
            print(f"转录失败: {e}")
            import traceback
            traceback.print_exc()
            return {
                'text': '',
                'segments': [],
                'success': False,
                'error': str(e)
            }

    def _parse_sentence_info(self, sentence_info):
        segments = []
        for sent in sentence_info:
            if isinstance(sent, dict):
                segments.append({
                    'text': sent.get('text', ''),
                    'start': sent.get('start', 0),
                    'end': sent.get('end', 0),
                    'speaker': sent.get('spk', 0),
                })
            else:
                segments.append({
                    'text': str(sent),
                    'start': 0,
                    'end': 0,
                    'speaker': 0,
                })
        return segments

    def _parse_timestamp(self, timestamps, text):
        """将字级时间戳合并为句子级分段，按标点切分"""
        if not isinstance(timestamps, list) or not timestamps:
            return []

        # 每个时间戳对应文本中的一个字
        # 合并为句子：以标点作为句子边界
        import re
        sentence_ends = set('。！？；\n.!?;')
        clause_ends = set('，、,：:、')

        segments = []
        seg_chars = []
        seg_start = timestamps[0][0] if isinstance(timestamps[0], (list, tuple)) else 0

        for i, ts in enumerate(timestamps):
            if i < len(text):
                ch = text[i]
                seg_chars.append(ch)
            ts_end = ts[1] if isinstance(ts, (list, tuple)) and len(ts) > 1 else 0

            is_end = (i < len(text) and text[i] in sentence_ends)
            is_clause = (i < len(text) and text[i] in clause_ends)
            is_last = (i == len(timestamps) - 1)

            # 在句末标点处分段，或分句标点处（如果累积超过 20 字）
            if is_end or is_last or (is_clause and len(seg_chars) >= 20):
                seg_text = ''.join(seg_chars).strip()
                if seg_text:
                    segments.append({
                        'text': seg_text,
                        'start': seg_start,
                        'end': ts_end,
                        'speaker': 0,
                    })
                seg_chars = []
                if i + 1 < len(timestamps) and isinstance(timestamps[i + 1], (list, tuple)):
                    seg_start = timestamps[i + 1][0]

        return segments
