# GitHub Setup

## 1. 在 GitHub 上创建空仓库

- 用户名：`coding2world`
- 仓库名：`100-days-pcie`
- **不要**勾选 README / .gitignore / License（本地已有）
- 对外课程建议 Public；如果商业模式未定，可以先 Private，准备好再 Public。

## 2. 本地已有 remote

```bash
git remote -v
# 应该是：
# origin  git@github.com:coding2world/100-days-pcie.git
```

## 3. 首次推送

```bash
git push -u origin main
```

## 4. 如果使用 HTTPS

```bash
git remote set-url origin https://github.com/coding2world/100-days-pcie.git
git push -u origin main
```

## 5. 如果 GitHub 上已经建了带 README 的仓库

先 `git pull --rebase origin main`，再 push；或者删除远程的 README 后 push。

## 6. 每天

```bash
./scripts/commit_day.sh 1 "PCIe 全景"
```

脚本会自动 mark progress、commit、push。
