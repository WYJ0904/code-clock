# Code Clock

终端时钟，每秒以代码对象格式显示本地时间、星期和当日进度。

A terminal clock showing local time and daily progress as a code snippet.

[官网](https://www.thewyj.uk/) · [GitHub](https://github.com/WYJ0904/code-clock) · [AGPL-3.0-only](LICENSE) · [署名](ATTRIBUTION.md) · [第三方致谢](THIRD_PARTY_NOTICES.md)

Original software by WYJ0904 — [https://www.thewyj.uk](https://www.thewyj.uk)

[v2026.12.29 下载与版本说明](https://github.com/WYJ0904/code-clock/releases/tag/v2026.12.29)。已授予的 [MIT](LICENSE-MIT-HISTORICAL.txt) 权利保持有效。

## 使用与验证

Python 3.8+。在终端执行 `python clock.py`，观察秒数与进度刷新，用 Ctrl+C 退出。仅一个脚本，无构建步骤。清屏需要交互式终端，进度按每天 86400 秒计算。

解压后在项目目录运行 `python -m unittest -v` 做离线回归测试。无需安装第三方库、配置凭证或部署服务器。

## 维护

当前公开源码按需维护。请先阅读 [贡献说明](CONTRIBUTING.md)，安全问题请[私下报告](SECURITY.md)。
