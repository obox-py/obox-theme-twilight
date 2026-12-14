# obox-theme-twilight

obox 主题套件 **暮色星云（Twilight Iris）**：丝绒暮紫 · 静谧星尘微光。

本仓是从 [obox](https://github.com/obox-py/obox) 的 `theme/twilight` 拆分出的独立主题仓，包含完整的 22 色令牌与样式模板，可直接安装到 obox。

## 安装

下载 [Releases](../../releases) 里的 `twilight.obox.1.0.0.oix`，在 obox 的扩展管理页点「安装扩展」选中该文件即可；重启后在「设置 → 外观 → 主题」里出现「暮色星云」。

也可以手动解压到数据目录的扩展安装根：

```text
%LOCALAPPDATA%\obox\extensions\twilight\
    theme.json
    styles.qss
```

obox 扫描主题时会同时读取 `themes/` 与 `extensions/<name>/`，包内没有 `extension.json`，不会被当成扩展加载。

## 内容

| 文件 | 说明 |
|---|---|
| `theme.json` | 22 个颜色令牌 + 三档圆角、四档控件高度、两层投影、九档字阶与动效 |
| `styles.qss` | 壳层与原生控件的样式模板，`{TOKEN}` 由 obox 装配层替换 |

## 构建

```bash
python scripts/build.py
# 产物：dist/twilight.obox.1.0.0.oix
```

## 许可

MIT。主题数据来自 obox 的设计令牌；字体由 obox 主仓统一提供，本仓不含字体文件。
