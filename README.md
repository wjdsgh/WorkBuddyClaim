# WorkBuddyClaim · 积分自动领取

适用于 macOS 的 WorkBuddy 每日积分领取助手。本项目为独立工具，与 WorkBuddy 官方无关联。

![WorkBuddyClaim 运行流程](WorkBuddyClaim-flow.svg)

## 安装

下载项目 ZIP 并解压。在终端输入 `zsh `，将 `WorkBuddyClaim-install.command` 拖入终端，按回车。需要系统允许脚本访问 WorkBuddy 窗口。

安装位置为 `~/Library/Application Support/WorkBuddyClaim`。登录后自动运行，启动项位于 `~/Library/LaunchAgents/local.workbuddy.claim.plist`。

## 设置和使用

编辑安装目录中的 `WorkBuddyClaim-config.json`，将 `daily_time` 设置为本地时间，例如 `08:30`。默认从午夜开始检查。修改后重新运行安装脚本即可重启，已有配置会保留。

每天到设定时间后尝试一次。关机错过时，登录后若当天尚未尝试便会执行。程序寻找窗口里的“立即领取”按钮。页面布局、按钮名称或窗口权限变化可能导致失败。点击后请在 WorkBuddy 核对到账。失败当天不会重试。

助手只在自行启动 WorkBuddy 且它当前不在前台时尝试退出。后台任务是否正在使用无法可靠判断。日志保存在安装目录的 `WorkBuddyClaim.log` 和 `WorkBuddyClaim-error.log`。

## 卸载

在终端输入 `zsh `，将 `WorkBuddyClaim-uninstall.command` 拖入终端，按回车。脚本会停止启动项，删除安装文件、日志和领取记录。它不会卸载 WorkBuddy。

## 使用限制

本项目基于可见界面按钮名称，尚需在具体版本上验证。请遵守 WorkBuddy 的使用规则。积分是否发放及有效期由 WorkBuddy 决定。
