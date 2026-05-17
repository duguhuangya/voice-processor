#!/usr/bin/env python3
"""
命令行语音处理工具
支持降噪增强和语音转文字
"""

import argparse
import os
import sys
from audio_enhancer import AudioEnhancer
from audio_transcriber import AudioTranscriber


def enhance_audio(input_path, output_path, denoise_only=False, lambd=0.8, tau=0.6, solver='midpoint'):
    """增强音频"""
    print(f"正在处理: {input_path}")
    enhancer = AudioEnhancer()
    
    if denoise_only:
        success = enhancer.denoise_only(input_path, output_path, lambd=lambd)
    else:
        success = enhancer.enhance(input_path, output_path, lambd=lambd, tau=tau, solver=solver)
    
    if success:
        print(f"✓ 处理完成: {output_path}")
        return 0
    else:
        print("✗ 处理失败")
        return 1


def transcribe_audio(input_path, output_path=None, model="paraformer-zh"):
    """转录音频"""
    print(f"正在转录: {input_path}")
    transcriber = AudioTranscriber(model_name=model)
    result = transcriber.transcribe(input_path)
    
    if result['success']:
        print("\n✓ 转录完成!")
        print("\n=== 转录文本 ===")
        print(result['text'])
        
        if output_path:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(result['text'])
            print(f"\n✓ 已保存到: {output_path}")
        
        return 0
    else:
        print(f"\n✗ 转录失败: {result.get('error', '未知错误')}")
        return 1


def main():
    parser = argparse.ArgumentParser(
        description='语音处理工具 - 降噪增强与语音转文字',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  # 仅降噪
  python cli.py enhance input.wav output.wav --denoise-only
  
  # 完整增强（降噪+人声增强）
  python cli.py enhance input.wav output.wav
  
  # 语音转文字（中文）
  python cli.py transcribe input.wav -o output.txt
  
  # 语音转文字（英文）
  python cli.py transcribe input.wav -o output.txt --model paraformer-en
        """
    )
    
    subparsers = parser.add_subparsers(title='命令', dest='command')
    
    # 增强命令
    enhance_parser = subparsers.add_parser('enhance', help='音频增强/降噪')
    enhance_parser.add_argument('input', help='输入音频文件')
    enhance_parser.add_argument('output', help='输出音频文件')
    enhance_parser.add_argument('--denoise-only', action='store_true', help='仅降噪，不做增强')
    enhance_parser.add_argument('--lambd', type=float, default=0.8, help='降噪强度 (0-1, 默认: 0.8)')
    enhance_parser.add_argument('--tau', type=float, default=0.6, help='先验温度 (默认: 0.6)')
    enhance_parser.add_argument('--solver', choices=['midpoint', 'euler'], default='midpoint', help='数值求解器')
    
    # 转录命令
    transcribe_parser = subparsers.add_parser('transcribe', help='语音转文字')
    transcribe_parser.add_argument('input', help='输入音频文件')
    transcribe_parser.add_argument('-o', '--output', help='输出文本文件')
    transcribe_parser.add_argument('--model', 
                                   choices=['paraformer-zh', 'paraformer-en', 'sensevoice-small'],
                                   default='paraformer-zh',
                                   help='模型选择 (默认: paraformer-zh)')
    
    args = parser.parse_args()
    
    if args.command is None:
        parser.print_help()
        return 1
    
    # 检查输入文件
    if not os.path.exists(args.input):
        print(f"错误: 文件不存在 - {args.input}")
        return 1
    
    if args.command == 'enhance':
        return enhance_audio(
            args.input, 
            args.output,
            denoise_only=args.denoise_only,
            lambd=args.lambd,
            tau=args.tau,
            solver=args.solver
        )
    elif args.command == 'transcribe':
        return transcribe_audio(args.input, args.output, args.model)
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
