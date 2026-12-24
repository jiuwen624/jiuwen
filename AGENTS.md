# Jiuwen 猪病知识流水线规则 (AGENTS.md)

> 本文件保持在 50 行以内。详细执行步骤已拆分至 `.agents/skills/` 按需加载。

## 目录结构
- `inbox/` : 待处理的原始猪病 PDF / 论文 / 病例 / 网页文本
- `archive/` : 已完成处理并归档的原始文件
- `knowledge/raw/` : 抽取后的带页码/段落溯源的结构化 JSON
- `knowledge/cards/` : 通过校验的猪病知识卡与横向鉴别诊断矩阵
- `knowledge/quizzes/` : 互动病例推演脚本与分层测验题库
- `scripts/` : 初筛脚本 (`triage.sh`) 与确定性校验护栏 (`guard.sh`)
- `.agents/skills/` : 单一职责 Skill (`ingest-swine-doc`、`triage-swine-doc`、`build-study-pack`)

## 校验命令
- `bash scripts/triage.sh <file>` : 调用 `gemini-decision-1` 对单份资料做 0 输出成本初筛
- `bash scripts/guard.sh` : 校验知识卡与题库的来源溯源、鉴别表结构与临床安全红线

## 模型与档位路由
- 架构变更 / 规则设计 / 复杂重构 : `gemini-4-neon` (`High`)
- 日常解析 / 写知识卡 / 改脚本 : `gemini-4-neon` (`Medium`)
- 批量资料初筛 / 去重 / 质量打分 : `gemini-decision-1` (Gemini API, 0 output tokens)
- 独立资料批处理 : 单次 `>= 5` 份才允许使用 `/swarm`；`< 5` 份单会话顺序处理

## 不可违背红线
1. **原文溯源**：所有症状、剖检病变、实验室检测与防控要点必须标注出处（文件名 + 页码/段落）；资料外常识必须显式标记 `[补充参考]`。
2. **临床与法定边界**：严禁编造原文未提及的药物剂量、停药期或确诊结论；涉及处方用药、免疫程序或法定重大动物疫病（如非洲猪瘟、口蹄疫等）必须注明“以最新官方规范与执业兽医意见为准”。
3. **护栏放行**：未通过 `bash scripts/guard.sh`（返回码 0）前，不得将文件移至 `archive/` 或宣告完成。
4. **密钥隔离**：严禁打印、记录或提交 `.env` 及任何 API Key。
