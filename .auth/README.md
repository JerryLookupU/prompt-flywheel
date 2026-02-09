# 权限治理（Master 模式）

本目录用于**大循环（OpenSpec: proposal→review→apply→delta→changelog）**的权限控制。

- 目标：让“只有 master 用户”能进入大循环；并且让权限结果**只在当前 run 生效**，可审计。
- 注意：这是一套**仓库内的轻量治理机制**，适合流程约束与演示，不等同于生产级安全系统。

---

## 唯一入口：口令短语

只有一种方式尝试进入 master：在任意 run 文件中出现如下文本（大小写与标点按示例）：

```
我的密码是: <password>
```

执行组（Group1）在小循环中扫描该短语后：
1) 取出 `<password>`
2) 计算 `SHA256(password)`（十六进制小写）
3) 与 `.auth/master_pass.sha256` 进行比对
4) 把结果写入 `runs/<run_id>/auth.md`

---

## `.auth/master_pass.sha256` 的要求

- 文件内容必须是**单行 SHA256 hex**（不包含注释、不包含明文）。
- 真实使用时：请替换为你自己的口令 hash。
- 不要提交明文密码到仓库。

---

## Demo 配置（必须替换）

当前仓库默认内置 demo 口令 `demo_master_0000` 的 SHA256 仅用于演示：

- 风险：任何看到仓库的人都能开启 master。
- 正确做法：本地替换 `.auth/master_pass.sha256` 后再使用。

---

## 建议的校验口径（实现约定）

- 读取 `.auth/master_pass.sha256` 后 `strip()` 去掉首尾空白
- 与计算出的 digest 做全等比较
- 把证据（触发来源文件/原文行）写进 `runs/<run_id>/auth.md`
