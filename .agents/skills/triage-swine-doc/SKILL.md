---
name: triage-swine-doc
description: 使用 scripts/triage.sh（gemini-decision-1 零输出成本打分）并比对 knowledge/cards/ 现有条目，决定 inbox/ 新资料是新建卡片、增量合并还是直接跳过。
---
# Skill 2: 猪病资料低成本初筛与去重 (`triage-swine-doc`)

## 唯一职责
在调用高思考档位主模型精读之前，用 0 输出成本的 Decisions API 过滤低价值水文与重复资料，节省额度。

## 执行步骤
1. **列出已有知识库**：扫描 `knowledge/cards/` 现有文件名与标题，记录已覆盖病种。
2. **执行零输出初筛**：对 `inbox/` 中每份待处理文件运行：
   ```bash
   bash scripts/triage.sh inbox/<filename>
   ```
   脚本通过 `gemini-decision-1` 对 5 个维度独立输出概率分（0 output tokens）：
   - `clinical_signs`（含明确临床症状/日龄规律，权重 `0.25`）
   - `necropsy_lesions`（含剖检/病理特征病变，权重 `0.25`）
   - `differential_criteria`（含鉴别诊断要点，权重 `0.20`）
   - `diagnosis_or_biosecurity`（含实验室检测或生物安全/防控规范，权重 `0.15`）
   - `technical_signal`（确属临床/技术干货而非营销水文，权重 `0.15`）
3. **分级决策**：
   - 综合分 `>= 0.80` 且尚未建卡 → 标为 **`PROCESS`**（临床疾病卡，进入 `ingest-swine-doc` → `build-study-pack`）。
   - 综合分 `< 0.80` 但 `technical_signal >= 0.80` → 标为 **`PROCESS_MECHANISM`**（专业兽医/生理机制专题卡，同样进入 `ingest-swine-doc` → `build-study-pack` 收录，避免误杀高质量机制课件/文献）。
   - 综合分 `>= 0.50` 但 `knowledge/cards/` 已有同名主题/病种 → 标为 **`MERGE`**（只抽取增量事实补进原卡）。
   - 综合分 `< 0.50` 且 `technical_signal < 0.80` → 标为 **`SKIP`**（不进入主模型精加工，只记录跳过原因）。
4. **批处理纪律**：本轮 `PROCESS + PROCESS_MECHANISM + MERGE` 数量 `< 5` 份时单会话顺序处理；仅当 `>= 5` 份独立资料时才提示使用 `/swarm` 并行。
