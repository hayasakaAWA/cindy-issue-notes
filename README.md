# cindy-issue-notes

在 Windows 11 上复现 [makecindy/cindy](https://github.com/makecindy/cindy) 的真实 issue，并把过程和证据留下来。

每条报告只回答三件事：**能不能复现、在什么条件下复现、证据是什么**。

## 已完成：#14009 并排时侧栏挤占正文

![侧栏宽度随窗口变化](assets/14009-measurement.png)

侧栏宽度是持久化的绝对像素值（本机 446px），窗口从 1598 缩到 814 都不变。窗口收到最小宽度时，侧栏占 54.8%，正文只剩 **368px**——低于代码里声明的 `min(400px, 100%)`。

定位到三处相关约束：

- `Sidebar.tsx:27` `RAIL_WIDTH = 78`
- `Sidebar.tsx:89` 默认宽度 `260`
- `MainLayout.tsx:2112` `--docked-sidebar-max-width: max(40vw, calc(100vw - 320px))`

[完整报告 →](issues/14009-sidebar-width.md) · [原 issue →](https://github.com/makecindy/cindy/issues/14009)

## 全部报告

| Issue | 结论 | 状态 |
|---|---|---|
| [#14009](issues/14009-sidebar-width.md) 并排时侧栏挤占正文 | 已复现，机制定位到三个代码位置 | ✅ |
| [#17197](issues/17197-copy-with-draft.md) 有草稿时无法选中/复制消息 | 待做草稿有/无的 A/B 对照 | 🔍 |
| [#17096](issues/17096-image-resize-windows.md) Windows 端内联图片全部读取失败 | 待确认修复归属（本仓打包 / 上游 pi） | 🔍 |

> 🔍 待复现 · 🧪 复现中 · ✅ 已复现 · 🟡 部分复现 · ❌ 未能复现 · 📤 已回帖 · 🔧 已提 PR

## 一份报告的结构

```
环境 → 最小步骤 → 实际结果 → 证据 → 假设与排除 → 结论与下一步
```

模板见 [`REPRO-TEMPLATE.md`](REPRO-TEMPLATE.md)。三条硬规矩：

1. 结论后面必须跟来源：截图、日志行或代码位置，三选一。
2. 能量化就不形容词。不写「太宽」，写「窗宽 814px 时侧栏 446px、正文 368px」。
3. 不复现也是结果，照样记录——它能排除「与平台相关」这类猜测。

## 复现环境

Windows 11 22H2（10.0.22621.4317）· Cindy 桌面端 0.1.172。

客户端会热更新，**每条报告只对它记录的那个版本负责**，上表不代表未来版本。

## 目录

```
issues/    每份复现报告
assets/    脱敏后的测量图（原始截图含个人对话，不入库）
redact.py  把截图转成可公开的测量图
```

## 说明

个人工作记录，不是官方仓库。报告基于单机环境，不代表官方结论；引用 issue 原文时会标注出处。
