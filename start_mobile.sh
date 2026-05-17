#!/bin/bash
# 移动端友好启动脚本

echo "🚀 正在启动语音处理服务..."
echo ""
echo "📱 移动端使用说明："
echo ""
echo "1. 确保手机和电脑在同一 WiFi 网络"
echo "2. 查找电脑的 IP 地址："
echo "   - macOS/Linux: 在终端运行 ifconfig 或 ip addr"
echo "   - Windows: 在命令提示符运行 ipconfig"
echo "3. 在手机浏览器访问: http://[电脑IP]:5000"
echo ""
echo "正在获取本机 IP 地址..."
echo ""

# 尝试获取 IP 地址
if command -v ip &> /dev/null; then
    IP=$(ip addr show | grep -Eo 'inet (addr:)?([0-9]*\.){3}[0-9]*' | grep -Eo '([0-9]*\.){3}[0-9]*' | grep -v '127.0.0.1' | head -n1)
elif command -v ifconfig &> /dev/null; then
    IP=$(ifconfig | grep -Eo 'inet (addr:)?([0-9]*\.){3}[0-9]*' | grep -Eo '([0-9]*\.){3}[0-9]*' | grep -v '127.0.0.1' | head -n1)
else
    IP="您的电脑IP"
fi

if [ "$IP" != "您的电脑IP" ]; then
    echo "✅ 您的 IP 地址是: $IP"
    echo "📱 手机请访问: http://$IP:5000"
    echo ""
fi

echo "按 Ctrl+C 停止服务"
echo ""

# 启动应用
python app.py
