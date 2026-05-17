# 🎙️ 语音处理工具

一款集音频降噪、人声增强和语音转文字于一体的强大工具。

## ✨ 功能特点

- **降噪增强**: 基于 Resemble Enhance，有效去除背景噪音，增强人声清晰度
- **语音转文字**: 基于 FunASR，支持中文、英文等多种语言的高精度识别
- **Web界面**: 美观友好的图形界面，支持拖拽上传
- **命令行工具**: 强大的CLI，支持批量处理
- **多格式支持**: 支持 WAV, MP3, M4A, OGG, FLAC 等常见音频格式

## 🚀 快速开始

### 🪟 Windows 用户

请查看详细的 Windows 安装指南：[WINDOWS_SETUP.md](file:///workspace/WINDOWS_SETUP.md)

### 环境要求

- Python 3.8+
- 推荐使用 conda 创建虚拟环境

### 安装

```bash
# 克隆或下载项目
cd voice-processor

# 安装依赖
pip install -r requirements.txt
```

**国内用户推荐使用清华镜像加速：**
```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 使用方式

#### 方式一：电脑端 Web 界面

```bash
python app.py
```

然后在浏览器访问 `http://localhost:5000`

#### 方式二：手机端使用（推荐）

**Windows 用户：**
```bash
start_mobile.bat
```

**macOS/Linux 用户：**
```bash
chmod +x start_mobile.sh
./start_mobile.sh
```

然后：
1. 确保手机和电脑在 **同一 WiFi**
2. 在手机浏览器访问显示的地址（如 `http://192.168.1.100:5000`）
3. 直接从手机上传录音进行处理！

详细说明请查看：[MOBILE_GUIDE.md](file:///workspace/MOBILE_GUIDE.md)

#### 方式三：命令行工具

```bash
# 查看帮助
python cli.py --help

# 音频增强（降噪 + 人声增强）
python cli.py enhance input.wav output.wav

# 仅降噪
python cli.py enhance input.wav output.wav --denoise-only

# 语音转文字（中文）
python cli.py transcribe input.wav -o output.txt

# 语音转文字（英文）
python cli.py transcribe input.wav -o output.txt --model paraformer-en
```

## 📁 项目结构

```
voice-processor/
├── app.py                  # Web应用主文件
├── cli.py                  # 命令行工具
├── audio_enhancer.py       # 音频增强模块
├── audio_transcriber.py    # 语音转录模块
├── requirements.txt        # 依赖包列表
├── templates/
│   └── index.html         # Web界面模板
├── uploads/               # 上传文件目录（自动创建）
└── outputs/               # 输出文件目录（自动创建）
```

## 🎯 使用场景

- 会议录音整理：降噪增强后转文字
- 采访录音处理：提高音质并生成文稿
- 课程录音优化：让语音更清晰
- 播客后期制作：一键优化音质

## 🛠️ 技术栈

- **后端框架**: Flask
- **音频处理**: Resemble Enhance, Librosa, SoundFile
- **语音识别**: FunASR (阿里巴巴开源)
- **前端**: HTML5 + 原生 JavaScript

## 📝 模型说明

### 音频增强

使用 Resemble Enhance 模型，包含两个核心模块：
- Denoiser: 去除背景噪音
- Enhancer: 修复音频失真，扩展带宽

### 语音转文字

支持以下模型：
- `paraformer-zh`: 中文通用模型（推荐）
- `paraformer-en`: 英文通用模型
- `sensevoice-small`: 轻量级多语言模型

## ⚙️ 配置选项

### 音频增强参数

- `--lambd`: 降噪强度，范围 0-1，默认 0.8
- `--tau`: 先验温度，默认 0.6
- `--solver`: 数值求解器，可选 midpoint 或 euler

## 📄 许可证

本项目仅供学习和研究使用。

## 🙏 致谢

- [Resemble Enhance](https://github.com/resemble-ai/resemble-enhance) - 音频增强
- [FunASR](https://github.com/alibaba-damo-academy/FunASR) - 语音识别

---

如有问题，欢迎反馈！
