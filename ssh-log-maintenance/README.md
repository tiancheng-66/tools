# ssh-log-maintenance

SSH 登录、认证与会话日志维护命令记录。

本记录用于服务器运维中的日志查看、备份、轮转和按保留期清理。不要用它隐藏登录行为、绕过审计或删除安全事件证据。

## 适用范围

- SSH 登录成功、失败、认证异常排查
- 登录会话记录检查
- 日志备份与保留期维护
- systemd journal 日志容量控制

## 删除日志

```bash

# 清空 SSH 登录与认证日志
sudo truncate -s 0 /var/log/auth.log

# 清除用户登录历史 (wtmp/btmp/utmp)
sudo truncate -s 0 /var/log/wtmp
sudo truncate -s 0 /var/log/utmp
sudo truncate -s 0 /var/log/btmp

# 清除当前会话的历史记录
history -c

# 清空并覆盖历史记录文件
cat /dev/null > ~/.bash_history

```

## 查看 SSH 登录与认证日志

不同发行版日志路径可能不同。

```bash
# Debian / Ubuntu 常见路径
sudo tail -n 100 /var/log/auth.log

# RHEL / CentOS / Rocky / AlmaLinux 常见路径
sudo tail -n 100 /var/log/secure

# systemd 服务日志，服务名可能是 ssh 或 sshd
sudo journalctl -u ssh --since "24 hours ago"
sudo journalctl -u sshd --since "24 hours ago"
```

## 查看登录历史

```bash
# 最近登录记录
last

# 失败登录尝试
sudo lastb

# 当前登录用户
who
w
```

## 维护前备份

```bash
sudo install -d -m 700 /var/backups/ssh-audit
sudo cp -a /var/log/auth.log /var/log/secure /var/log/wtmp /var/log/btmp /var/backups/ssh-audit/ 2>/dev/null
```

## 使用 logrotate 轮转日志

优先使用系统已有的 logrotate 配置，而不是手动清空日志文件。

```bash
# 预览轮转动作，不实际修改文件
sudo logrotate -d /etc/logrotate.conf

# 按配置立即执行一次轮转
sudo logrotate -f /etc/logrotate.conf
```

示例配置片段：

```conf
/var/log/auth.log /var/log/secure {
    weekly
    rotate 12
    compress
    missingok
    notifempty
    copytruncate
}
```

## 清理 systemd journal 旧日志

```bash
# 只保留最近 30 天 journal
sudo journalctl --vacuum-time=30d

# 或限制 journal 总体占用空间
sudo journalctl --vacuum-size=1G
```

## 不建议操作

不要直接清空 SSH 认证日志、登录历史二进制文件或 shell history，例如 `/var/log/auth.log`、`/var/log/wtmp`、`/var/log/btmp`、`/var/log/utmp`、`~/.bash_history`。这些记录通常用于安全审计、入侵排查和合规留存，直接清空会破坏可追溯性。

## 建议流程

1. 先确认发行版使用的日志路径和 SSH 服务名
2. 查看最近日志，确认是否存在异常登录或暴力破解
3. 备份日志到受限权限目录
4. 用 `logrotate -d` 预览轮转动作
5. 按保留期执行 logrotate 或 journal vacuum
6. 记录维护时间、执行人、原因和影响范围
