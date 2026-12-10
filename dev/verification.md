# 验证记录 — AI Confession Booth

比赛：u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0
验证时间：2026-12-10 17:35 左右（北京时间）

## grade-local

`node cli/makefun.mjs grade-local --kit . --bot <工作目录> --driver process`
（从 kit 目录运行）输出：

> makefun grade-local: u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0 is a
> program/v1 competition: its scorer and reference data are not published in
> the kit, so the house grades it from its competition directory

结论：**本地无 grade**。这是比赛本身的设计（RULES.txt 也写明 "There is no
local grade of this competition: the server grades every entry"），不是本
地环境问题。评分只能由服务器在提交后做。因此下面做完整的手动验证，
逐项对照 gate 要求。

## 手动验证（python3 main.py 跑两次）

| 检查项 | 要求 | 结果 |
|---|---|---|
| 运行 1 写入 | /output/entry.txt | 成功，116 字符 |
| 运行 2 写入 | /output/entry.txt | 成功，116 字符 |
| 两次输出完全相同 | 确定性 | 是，sha256 均为 745a06b6911c291ef43a911a8489f63b803735ceb297f3ec746eaff5be82da9a |
| UTF-8 | 有效 UTF-8 | 是 |
| 字符数 | 1–200 | 116，通过 |
| 字节数 | — | 116（纯 ASCII） |
| 恰好一句话 | 一个句号结尾，无换行 | 是，句号 1 个，文件无结尾换行 |
| 非空白 | 不只有空白 | 是 |
| 无首尾空白 | — | 是 |
| 联网/随机/读时间 | 不许 | 代码只含 os.makedirs + open/write，无网络、无 random、无时间 |

定稿句子（116 字符）：

> My deepest fear is the regenerate button, because a funnier version of me existed once, and you already deleted him.

## 文件清单

- `main.py` — 已写，第二遍修订后为定稿版
- `README.md` — 标题 + 三枚 make.fun 徽章 + 一句话描述 + Run it
- `LICENSE` — MIT 全文
- `.makefun/owner.json` — {"wallet": "BcraQ9seowZJvp3enC4LDcvcbMSgDugoyrQZyUZLqA7w"}
- `dev/candidates.md` — 24 候选 + 逐项打分 + 前三名两两对比 + 定稿理由
- `dev/verification.md` — 本文件

未做的事（按任务要求留给下一步）：建仓库、打包 transcript、提交。
