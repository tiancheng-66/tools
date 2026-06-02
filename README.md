# tools

个人常用的小工具集合。每个工具独立成一个子目录，进去看对应的 `README.md` 了解用法。

## 工具列表

| 工具 | 说明 | 语言 |
| --- | --- | --- |
| [clean-old-pics](./clean-old-pics) | 按创建时间清理目录下的旧图片，支持 dry-run 预览 | Python 3.6.8+ |
| [git-update-zip](./git-update-zip/) | git 根据某一次commit生成更新包 ｜ Shell |
| [ssh-log-clean](./ssh-log-clean/) | SSH 登录与认证日志查看、删除命令记录 | Shell |

## 约定

- 每个工具放在独立子目录，目录名用 kebab-case（如 `clean-old-pics`）
- 每个子目录内必须有一个 `README.md`，说明：功能、环境要求、用法、参数
- 优先使用标准库，尽量避免引入第三方依赖；如必须依赖，工具目录内放 `requirements.txt`
- 删除/覆盖等不可逆操作，默认 dry-run，需显式开关才真正执行

## 新增工具

1. 在根目录新建子目录，例如 `mkdir new-tool`
2. 把脚本和 `README.md` 放进去
3. 在本文件的"工具列表"表格中追加一行
