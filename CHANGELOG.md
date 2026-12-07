# Changelog

## 1.0.5 — 2026-12-07

- 将 API 和 Worker 的 Framework 最低版本升级至 1.0.5，接入定时任务的目录隔离和提醒调度修复。

[配套部署说明](https://github.com/lu2547/egis-agentkit-framework/blob/1.0.5/scripts/releases/1.0.5/README.md)

## 1.0.4 — 2026-12-05

- 并行工具调用在发起调用的回复中等待结果。慢检索超过 10 秒后继续等待，知识库请求沿用其配置超时。
- 接入 Framework 1.0.4 的会话工具批量授权。恢复中断的聊天请求时进行去重，并保留工作区错误信息。
- 支持通过对话创建专家，管理接口补充资源审核内容和会话记忆进度，适配 NAS 历史存储与 Redis 事件回放。

[配套部署说明](https://github.com/lu2547/egis-agentkit-framework/blob/1.0.4/scripts/releases/1.0.4/README.md)

## 1.0.3 — 2026-11-23

- 升级配套 Framework 至 1.0.3，继续使用 AgentScope 2.0.12。
- 接入经过企业鉴权的原生队列 CRUD、排序和引导接口，以及用户消息编辑重发。
- 新增项目定时任务与运行记录接口，挂载受管调度生命周期。
- 虚拟用户技能导入改用独立 `/integrations/skills/imports` 入口。
- CLI 仅保留 `serve`、`serve-files`、`provision-admin`；结构初始化和升级走部署 SQL。

完整 [Release Notes](https://github.com/lu2547/egis-agentkit-framework/blob/1.0.3/scripts/releases/1.0.3/release-notes.md) 和 [SQL/部署说明](https://github.com/lu2547/egis-agentkit-framework/blob/1.0.3/scripts/releases/1.0.3/README.md)。

## 1.0.1 — 2026-11-16

- 应用版本与 Framework 1.0.1 对齐，启动过程使用 Framework 提供的中间件包。
- 更新部署文档，说明企业环境初始化步骤。

## 1.0.0 — 2026-11-16

- 首次发布 AgentKit 应用服务，提供项目工作区、团队协作及资源管理 API。
- 接入 Framework 启动流程，整理控制器，并支持使用 NAS 配置执行数据库升级。
