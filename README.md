# phil0215.github.io

旧网址 `https://phil0215.github.io/cuoti/` 的迁移通知与自动跳转站点。

- `cuoti/`：旧网址迁移通知页，提示用户新网址为 `https://phil0215.github.io/3brash/`，5 秒后自动跳转，也可立即前往或复制新网址。
- `cuoti/<旧入口>/`：保留旧版 `home / math / reading / notebook / library / sat / settings / drill / analytics / plan` 书签，统一显示通知并按旧路径映射到新站对应路由。
- `index.html` / `404.html`：根路径与未匹配路径兜底，同样提示并跳转到新站。
- 页面完全自包含（内联 CSS / JS / SVG，无外部依赖），支持浅色 / 深色、手机 / 平板 / 桌面与减少动态效果。
- 修改模板后运行 `python3 build_notice.py` 重新生成所有页面。

新站仓库：<https://github.com/phil0215/3brash>
