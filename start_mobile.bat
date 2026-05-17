@echo off
chcp 65001 >nul
echo 🚀 正在启动语音处理服务...
echo.
echo 📱 移动端使用说明：
echo.
echo 1. 确保手机和电脑在同一 WiFi 网络
echo 2. 查找电脑的 IP 地址：
echo    - 在命令提示符运行 ipconfig
echo 3. 在手机浏览器访问: http://[电脑IP]:5000
echo.
echo 正在获取本机 IP 地址...
echo.

for /f "tokens=14" %%i in ('ipconfig ^| findstr /i "IPv4"') do (
    set IP=%%i
    goto :found_ip
)
:found_ip

if defined IP (
    echo ✅ 您的 IP 地址是: %IP%
    echo 📱 手机请访问: http://%IP%:5000
) else (
    echo ⚠️  未能自动获取 IP，请手动运行 ipconfig 查看
)

echo.
echo 按 Ctrl+C 停止服务
echo.

python app.py
