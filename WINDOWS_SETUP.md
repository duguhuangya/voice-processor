# 🪟 Windows 详细安装运行指南

## 📦 当前项目文件位置

所有文件都在 `/workspace` 目录下，您需要把这些文件复制到您的 Windows 电脑上的一个文件夹中，例如 `C:\voice-processor`

### 📁 完整文件清单

| 文件名 | 说明 |
|--------|------|
| [app.py](file:///workspace/app.py) | Web 应用主程序 |
| [audio_enhancer.py](file:///workspace/audio_enhancer.py) | 音频增强模块 |
| [audio_transcriber.py](file:///workspace/audio_transcriber.py) | 语音转文字模块 |
| [cli.py](file:///workspace/cli.py) | 命令行工具 |
| [requirements.txt](file:///workspace/requirements.txt) | Python 依赖包 |
| [start_mobile.bat](file:///workspace/start_mobile.bat) | Windows 一键启动脚本 |
| [start_mobile.sh](file:///workspace/start_mobile.sh) | macOS/Linux 启动脚本（Windows 不需要） |
| [README.md](file:///workspace/README.md) | 项目说明 |
| [MOBILE_GUIDE.md](file:///workspace/MOBILE_GUIDE.md) | 移动端使用指南 |
| [templates/index.html](file:///workspace/templates/index.html) | Web 界面 |

---

## 🚀 Windows 上的运行步骤

### 第一步：准备 Python 环境

#### 1. 检查是否已安装 Python

打开「命令提示符」（按 Win+R，输入 `cmd`），运行：

```cmd
python --version
```

如果显示 Python 版本（需要 3.8 或更高），说明已安装。如果没有，继续下一步。

#### 2. 安装 Python

1. 访问 [python.org/downloads](https://www.python.org/downloads/)
2. 下载最新的 Python 3.x 安装包
3. ⚠️ **重要**：安装时勾选「Add Python to PATH」
4. 点击「Install Now」完成安装

安装完成后，重新打开命令提示符，验证：

```cmd
python --version
```

---

### 第二步：准备项目文件夹

1. 在电脑上创建一个文件夹，例如：`C:\voice-processor`
2. 把上面列出的所有文件复制到这个文件夹中
3. 确保文件夹结构如下：

```
C:\voice-processor\
├── app.py
├── audio_enhancer.py
├── audio_transcriber.py
├── cli.py
├── requirements.txt
├── start_mobile.bat
├── README.md
├── MOBILE_GUIDE.md
└── templates\
    └── index.html
```

---

### 第三步：安装依赖包

打开「命令提示符」，进入项目文件夹：

```cmd
cd C:\voice-processor
```

然后安装依赖：

```cmd
pip install -r requirements.txt
```

如果下载速度慢，可以使用国内镜像：

```cmd
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

---

### 第四步：启动应用（两种方式）

#### 方式 A：一键启动（推荐，包含手机访问）

双击运行 `start_mobile.bat`，或者在命令提示符运行：

```cmd
start_mobile.bat
```

脚本会自动显示您的电脑 IP 地址！

#### 方式 B：简单启动

```cmd
python app.py
```

---

### 第五步：访问界面

启动成功后，看到类似提示：

```
Running on http://0.0.0.0:5000
```

#### 电脑端访问
在浏览器打开：`http://localhost:5000`

#### 手机端访问
1. 确保手机和电脑在同一 WiFi
2. 查看脚本显示的 IP 地址（如 `192.168.1.100`）
3. 手机浏览器访问：`http://192.168.1.100:5000`

---

## 💡 使用示例

### 1. 电脑端使用

1. 访问 `http://localhost:5000`
2. 拖拽或点击上传音频文件
3. 选择处理方式（降噪增强、转文字、或全部）
4. 等待处理完成
5. 下载结果

### 2. 手机端使用

1. 运行 `start_mobile.bat`
2. 手机浏览器访问显示的地址
3. 直接上传手机里的录音

### 3. 命令行使用

```cmd
# 降噪增强
python cli.py enhance input.wav output.wav

# 语音转文字
python cli.py transcribe input.wav -o output.txt
```

---

## ⚠️ 常见问题解决

### 问题 1：pip 不是内部命令

**原因**：Python 没有添加到 PATH

**解决**：
- 重新安装 Python，勾选「Add Python to PATH」
- 或者手动添加 Python 到环境变量

### 问题 2：防火墙阻止

第一次运行时，Windows 防火墙可能会弹出提示，请选择「允许访问」。

### 问题 3：手机无法访问

1. 检查是否在同一 WiFi
2. 关闭 Windows 防火墙测试
3. 确认 IP 地址正确

### 问题 4：模型下载慢

第一次使用会自动下载模型，需要一些时间，请耐心等待。

---

## 📝 补充说明

- **uploads 文件夹**：上传的文件会保存在这里（自动创建）
- **outputs 文件夹**：处理后的文件会保存在这里（自动创建）
- **模型文件**：第一次使用时自动下载，会占用一些空间

---

## 🎉 完成！

现在您可以享受一键处理录音的便利了！
