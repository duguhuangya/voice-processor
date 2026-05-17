# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

语音处理工具 — 集音频降噪/人声增强和语音转文字于一体的 Python 应用。提供 Web 界面（Flask）、命令行工具、以及手机端访问三种使用方式。

## Commands

```bash
# 安装依赖
pip install -r requirements.txt

# 启动 Web 服务（默认 http://localhost:5000）
python app.py

# CLI 音频增强
python cli.py enhance input.wav output.wav
python cli.py enhance input.wav output.wav --denoise-only

# CLI 语音转文字
python cli.py transcribe input.wav -o output.txt
python cli.py transcribe input.wav -o output.txt --model paraformer-en

# 手机端启动（自动获取本机 IP）
start_mobile.bat       # Windows
./start_mobile.sh      # macOS/Linux
```

## Architecture

三个入口对应同一套核心处理模块：

- **app.py** — Flask Web 应用。路由：`/upload`（上传文件并转 WAV）、`/process`（执行增强/转录/两者）、`/output/<file>` 和 `/uploads/<file>`（静态文件服务）。上传文件存 `uploads/`，输出存 `outputs/`，文件通过 UUID 命名。
- **cli.py** — argparse CLI，子命令 `enhance` 和 `transcribe`，直接调用核心模块。
- **audio_enhancer.py** — `AudioEnhancer` 类，封装 Resemble Enhance（`resemble_enhance.enhancer.inference` 的 `denoise` 和 `enhance` 函数）。自动检测 CUDA。输入音频自动转单声道。
- **audio_transcriber.py** — `AudioTranscriber` 类，封装 FunASR `AutoModel`。支持三种模型：`paraformer-zh`（中文，含 VAD + 标点恢复）、`paraformer-en`（英文，含 VAD）、`sensevoice-small`（轻量多语言）。

前端是单页面 [templates/index.html](templates/index.html)，原生 HTML/CSS/JS，无构建步骤。支持拖拽上传，三种处理模式（降噪增强 / 语音转文字 / 全部处理）。

## Key Dependencies

- **resemble-enhance** — 音频降噪和增强模型（基于 torch）
- **funasr** — 阿里巴巴语音识别框架
- **torch / torchaudio** — 深度学习后端，支持 GPU 加速
- **flask** — Web 框架
- **pydub / soundfile / librosa** — 音频格式转换和读写

## Notes

- 没有测试套件和 lint 配置
- `requirements.txt` 中没有锁定版本号
- FunASR 模型在首次运行时自动下载，中文模型体积较大
- 音频处理依赖 CUDA（如果可用），否则回退 CPU，处理速度差异显著
- 支持 WAV/MP3/M4A/OGG/FLAC/AAC 输入，非 WAV 格式通过 pydub 转换
