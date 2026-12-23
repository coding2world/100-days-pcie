# Daily Workflow

> 100 sessions = 20 weeks × 5 sessions/week；周末复盘、补 lab、push。  
> 每个 session 90–120 分钟；如果只有 1 小时，拉长到 150 天。

## 每日时间盒

| 时间 | 动作 |
|---|---|
| 10 min | 回忆昨天/本周关键词，不看笔记 |
| 30 min | 读 spec/书；只读今天主题相关章节 |
| 30 min | 写 `notes/day-XXX.md`：定义/机制/验证点/常见坑 |
| 20 min | 做 lab/写断言/跑仿真/回答 3 个面试题 |
| 10 min | 更新 `PROGRESS.md`，commit + push |

## 每天提交

```bash
# 在仓库根目录
./scripts/commit_day.sh 1 "USB 全景"
```

脚本做三件事：

1. 把 `PROGRESS.md` 里 Day 001 的 `- [ ]` 改成 `- [x]`；
2. 把 `notes/day-001.md` 的 `status: todo` 改成 `status: done`（如果有）；
3. `git add -A`、`git commit -m "day-001: ..."`、`git push`。

如果不想自动 push：

```bash
git add .
git commit -m "day-001: USB 全景"
# 稍后手动
git push
```

## 周复盘（周末）

1. 看 `PROGRESS.md`：本周 5 天完成了吗？
2. 把本周 artifact 放到 `labs/week-XX-...`；
3. 写 `templates/weekly-review.md` 的副本到 `qa/weekly/week-XX.md`：
   - 本周学会的 3 件事
   - 还卡住的 2 个问题
   - 下周要补的 1 个 lab
4. 跑 `python3 scripts/progress.py` 看总进度；
5. 更新 `PLAN.md`/`PROGRESS.md`，push。

## 规则

- **不补课式赶进度**：漏一天就记录，不要一天补三天的量。
- **不抄 spec**：笔记必须用自己的话；至少 1 张图/1 段代码。
- **不收藏强迫症**：每个阶段只用一个主 lab，其他仓库只做查漏。
- **AI 用法**：让 AI 出题/检查理解/生成反例；不要让它替你读 spec 或直接抄答案。
- **Definition of Done**：笔记 + 图/代码 + 3 个问答 + 1 个 lab 步骤 + commit。
