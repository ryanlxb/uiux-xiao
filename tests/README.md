# 守卫自测

```bash
# 好夹具：应 FAIL 0（退出码 0）
python3 scripts/check_ui.py tests/fixtures-good references/tokens.css references/components.css examples/demo.html

# 坏夹具：应多项 FAIL（退出码 1），覆盖裸色/rgb/Tailwind 调色板/小字号/紫蓝渐变/emoji/高危 grid
python3 scripts/check_ui.py tests/fixtures-bad/bad.html tests/fixtures-bad/bad.tsx
```

注：直接扫仓库根目录时守卫默认跳过 `fixtures-bad` 目录，避免坏夹具污染正常检查；显式传文件路径时照常检查。
