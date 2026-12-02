# Power BI Desktop 安装记录（2026-12-02）

**当前状态：已安装。** 用户在 D 盘完成 Power BI Desktop x64 安装；本机注册表显示版本 `2.160.1151.0`，开始菜单入口指向 `D:\PowerBI（MS）\bin\PBIDesktop.exe`，该文件存在，当前正在运行“无标题”Power BI Desktop 窗口。M3 下一步是打开 [独立基线副本](M3_Baseline_Working_Copy.pbix)，照 [P1–P3 手把手指南](M3_P1_P3_手把手操作指南.md)制作页面。安装成功不代表 M3 页面已经实测。

## 历史排障依据

原先从[微软官方下载页](https://www.microsoft.com/en-us/download/details.aspx?id=58494)获取 64 位安装包，微软签名 `Valid`，SHA-256 `89ACE9881D43A350E205C93DA9681A8211A521B2CCD63211E1BAF6020EFDCB85`。C 盘空间不足时，安装日志报 `0x80070070`；用户重新下载的 `D:\Download_Chrome\PBIDesktopSetup_x64.exe` 字节与原包相同。两组已失败的安装进程后来已关闭。此段是历史记录，不需要再次运行安装包。

若以后重装仍报 `0x80070070`，先检查 C 盘可用空间；即使程序装在 D 盘，Windows Installer 仍需要 C 盘缓存。不要手动删除 `C:\Windows\Installer` 或 `C:\ProgramData\Package Cache`。
