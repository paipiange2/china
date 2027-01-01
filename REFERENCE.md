# 参考基准（上游来源）

本仓库是 **AI Skill Tree** 的中文汉化版，内容与结构均基于以下上游快照。汉化过程中不改动上游的资源链接、资源数量与目录编排。

| 项目 | 记录 |
| --- | --- |
| 上游仓库 | <https://github.com/unicodef1wn/aiskilltree> |
| 上游网站 | <https://aiskilltree.xyz> |
| 初始化快照对应的提交 | `0ae23be4a43645cd20505007085f070a108fb78f` |
| 提交说明 | Add 3,616 resources across 76 skills and refresh catalog counts |
| 上游提交时间 | 2027-01-01 02:43:52 +0300 |
| 上游作者 | unicodef1wn |
| 快照导入日期 | 2027-01-01（GMT+8） |
| 规模 | 17 个主题 · 76 个技能 · 53,584 个资源 |
| 上游许可证 | MIT + NO CLAUDE（MITNC-1.0），见 [LICENSE](LICENSE) |

## 汉化说明

- 默认文档为简体中文（`README.md`、`CONTRIBUTING.md` 等）；英文原版文档保留为 `README.en.md`、`CONTRIBUTING.en.md`，并在其中标注来源与许可证。
- 站点生成脚本 `scripts/catalog.py` 已改为输出中文导航、难度等级与资源类型标签，资源数据中的 `type`、`level` 枚举值保持上游格式，便于与上游合并。
- 技能名称（76 个）与主题说明已译为中文；资源标题属于第三方作品的原始名称，资源页面保留原文以便检索与溯源，另在 [translations/titles-zh-en.csv](translations/titles-zh-en.csv) 提供全部 53,584 条标题的中英对照表（AI 辅助参考译文，由 `scripts/export_bilingual_titles.py` 生成），详见 [translations/README.md](translations/README.md)。
- 第三方资源（教程、视频、论文、项目等）的版权归原作者所有，本仓库仅保留其标题与原始链接。
- 本仓库的汉化修改同样遵循上游的 [MIT + NO CLAUDE（MITNC-1.0）](LICENSE) 许可证，原版权声明与许可证全文保持不变。

## 与上游同步

```sh
git remote add upstream https://github.com/unicodef1wn/aiskilltree.git
git fetch upstream
git log upstream/main --oneline -5
```

同步新快照时，请更新上表中的提交哈希与日期，并重新运行 `python3 scripts/catalog.py` 生成中文页面。
