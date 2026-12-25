# Jiuwen 猪病与养猪兽医知识流水线规则 (AGENTS.md)

> 本文件保持在 50 行以内。详细执行步骤已拆分至 `.agents/skills/` 按需加载。

## 目录结构
- `inbox/` : 待处理的原始权威兽医 PDF / 论文 / 病例 / 课件（全收录，只去重不淘汰）
- `archive/` : 已完成处理并归档的原始文件
- `knowledge/CATALOG.md` : 全量 8 大领域 × 3 类模板 × 优先级总索引
- `knowledge/raw/` : 抽取后的结构化 JSON、去重账本与全量分类账本 (`catalog_2025_leman.json`)
- `knowledge/cards/<domain>/` : 通过校验的知识卡（临床疾病 / 机制科研 / 实战 SOP）
- `knowledge/quizzes/<domain>/` : 互动病例/场景推演与分层测验题库
- `scripts/` : 去重 (`dedup_inbox.py`)、分类 (`triage.sh` / `batch_triage.py`)、护栏 (`guard.sh`)
- `.agents/skills/` : 单一职责 Skill (`ingest-swine-doc`、`triage-swine-doc`、`build-study-pack`)

## 校验与分类命令
- `python3 scripts/dedup_inbox.py --dry-run` / `--apply` : 仅移除完全重复、双语配对与已归档重复文件
- `bash scripts/triage.sh <file>` : 调用 `gemini-decision-1`（0 输出成本）做 8 领域 × 3 模板分类
- `python3 scripts/batch_triage.py` : 断点续跑批量分类并刷新 `knowledge/CATALOG.md`
- `bash scripts/guard.sh` : 递归校验所有子目录卡片与题库的溯源、表格结构与临床安全红线

## 模型与档位路由
- 架构变更 / 规则设计 / 复杂重构 : `gemini-4-neon` (`High`)
- 日常解析 / 写知识卡 / 改脚本 : `gemini-4-neon` (`Medium`)
- 批量分类 / 优先级打分 : `gemini-decision-1` (Gemini API, 0 output tokens；扫描 PDF 自动抽前 5 页内联)
- 独立资料批处理 : 单次 `>= 5` 份才允许使用 `/swarm`；`< 5` 份单会话顺序处理

## 不可违背红线
1. **原文溯源**：所有症状、病变、数据、检测与防控要点必须标注出处（文件名 + 页码/段落）；资料外常识须显式标 `[补充参考]`。
2. **临床与法定边界**：严禁编造原文未提及的药物剂量、停药期或确诊结论；涉及处方用药、免疫程序或法定重大动物疫病（非洲猪瘟、口蹄疫等）必须注明“以最新官方规范与执业兽医意见为准”。
3. **权威全收录，只去重不淘汰**：严禁以 `SKIP` 丢弃任何兽医权威资料；优先级 (`P0/P1/P2`) 仅决定加工顺序。
4. **护栏放行与密钥隔离**：未通过 `bash scripts/guard.sh`（返回码 0）前不得归档；严禁打印、记录或提交 `.env` 及任何 API Key。
