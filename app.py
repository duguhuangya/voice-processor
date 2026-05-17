from flask import Flask, render_template, request, jsonify, send_from_directory
import os
import sys
import uuid
import soundfile as sf
import numpy as np
import imageio_ffmpeg

_ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
os.environ["FFMPEG_BINARY"] = _ffmpeg_exe
os.environ["PATH"] = os.path.dirname(_ffmpeg_exe) + os.pathsep + os.environ.get("PATH", "")

from pydub import AudioSegment
AudioSegment.converter = _ffmpeg_exe
import torch

app = Flask(__name__)

# 创建上传和输出目录
UPLOAD_FOLDER = 'uploads'
OUTPUT_FOLDER = 'outputs'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['OUTPUT_FOLDER'] = OUTPUT_FOLDER

# 允许的音频格式
ALLOWED_EXTENSIONS = {'wav', 'mp3', 'm4a', 'ogg', 'flac', 'aac'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def convert_to_wav(input_path, output_path):
    """将音频转换为WAV格式（直接调用ffmpeg）"""
    try:
        import subprocess
        cmd = [_ffmpeg_exe, '-y', '-i', input_path, '-ac', '1', '-ar', '16000', output_path]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if result.returncode != 0:
            print(f"ffmpeg 转换失败: {result.stderr}")
            return False
        return True
    except Exception as e:
        import traceback
        print(f"转换失败: {e}")
        traceback.print_exc()
        return False

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': '未选择文件'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': '未选择文件'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': '不支持的文件格式'}), 400
    
    # 生成唯一文件名
    file_id = str(uuid.uuid4())
    original_filename = file.filename
    ext = original_filename.rsplit('.', 1)[1].lower()
    uploaded_path = os.path.join(app.config['UPLOAD_FOLDER'], f'{file_id}.{ext}')
    wav_path = os.path.join(app.config['UPLOAD_FOLDER'], f'{file_id}.wav')
    
    file.save(uploaded_path)
    
    # 转换为WAV
    if ext != 'wav':
        if not convert_to_wav(uploaded_path, wav_path):
            return jsonify({'error': '音频转换失败'}), 500
    else:
        import shutil
        shutil.copy(uploaded_path, wav_path)
    
    return jsonify({
        'file_id': file_id,
        'original_filename': original_filename
    })

@app.route('/process', methods=['POST'])
def process_audio():
    data = request.json
    file_id = data.get('file_id')
    task = data.get('task')  # 'enhance', 'transcribe', 'both'
    
    if not file_id or not task:
        return jsonify({'error': '缺少必要参数'}), 400
    
    wav_path = os.path.join(app.config['UPLOAD_FOLDER'], f'{file_id}.wav')
    if not os.path.exists(wav_path):
        return jsonify({'error': '文件不存在'}), 404
    
    result = {}
    
    try:
        # 处理增强任务
        if task in ['enhance', 'both']:
            from audio_enhancer import AudioEnhancer
            enhancer = AudioEnhancer()
            enhanced_path = os.path.join(app.config['OUTPUT_FOLDER'], f'{file_id}_enhanced.wav')
            enhancer.enhance(wav_path, enhanced_path)
            result['enhanced_file'] = f'/output/{file_id}_enhanced.wav'
        
        # 处理转录任务
        if task in ['transcribe', 'both']:
            from audio_transcriber import AudioTranscriber
            transcriber = AudioTranscriber()
            transcription = transcriber.transcribe(wav_path)
            result['transcription'] = {
                'text': transcription.get('text', ''),
                'segments': transcription.get('segments', []),
                'success': transcription.get('success', False)
            }

            # 保存转录文本
            txt_path = os.path.join(app.config['OUTPUT_FOLDER'], f'{file_id}_transcription.txt')
            with open(txt_path, 'w', encoding='utf-8') as f:
                f.write(transcription['text'])
            result['transcription_file'] = f'/output/{file_id}_transcription.txt'
        
        return jsonify(result)
    except Exception as e:
        print(f"处理失败: {e}")
        return jsonify({'error': f'处理失败: {str(e)}'}), 500

@app.route('/output/<filename>')
def serve_output(filename):
    return send_from_directory(app.config['OUTPUT_FOLDER'], filename)

@app.route('/uploads/<filename>')
def serve_upload(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
