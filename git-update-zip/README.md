# git-update-zip

导出某次commit的文件作为更新包

## 用法

``` bash
# 导出某一次commit
git archive --format=zip -o update.zip <commit_id> $(git diff-tree --no-commit-id --name-only -r <commit_id>)
```