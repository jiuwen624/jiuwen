---
name: triage-swine-doc
description: 先用 scripts/dedup_inbox.py 仅移除重复文件，再调用 gemini-decision-1（0 输出成本，支持纯图片 PDF 前 5 页内联识别）将全部资料 100% 收录并按 8 大领域 × 3 类模板 × P0/P1/P2 优先级分类。
---
# Skill 2: 权威兽医资料去重与全收录分类 (`triage-swine-doc`)

## 唯一职责
不淘汰任何权威兽医资料（**零 `SKIP`**）：仅移除确认重复的文件，再用 0 输出成本的 `gemini-decision-1` 给每份资料打上领域、模板和加工优先级标签。

## 执行步骤
1. **仅去重（优先保留中文/双语版及 `archive/` 已有版本）**：
   ```bash
   python3 scripts/dedup_inbox.py --dry-run
   python3 scripts/dedup_inbox.py --apply
   ```
   按二进制 SHA-256、归一化全文哈希、已归档对照与已核验双语配对移除重复文件；去重账本写入 `knowledge/raw/dedup_report_2025_leman.json`。
2. **全量 0 输出成本分类（100% `INCLUDE`）**：
   - 单份文件：`bash scripts/triage.sh inbox/<filename>`
   - 批量文件：`python3 scripts/batch_triage.py`（断点续跑，自动生成 `knowledge/CATALOG.md` 与 `knowledge/raw/catalog_2025_leman.json`）
   - 3 个 `gemini-decision-1` 决策题：
     - **`domain` (`choice`，8 大领域)**：`disease_clinical`、`diagnostics_surveillance`、`biosecurity_air_filtration`、`nutrition_metabolism`、`reproduction_gilt_sow`、`production_environment`、`economics_industry_ai`、`talent_training_breeding`。
     - **`card_template` (`choice`，3 类模板)**：`clinical_disease`、`mechanism_science`、`field_sop_case`。
     - **`is_core_swine_disease` (`noul`，仅决定加工顺序)**：`>= 0.80` → `P0`；`0.40–0.79` → `P1`；`< 0.40` → `P2`。
3. **扫描/纯图片 PDF 兜底**：若 `pdftotext` 提取文本 `< 40` 字符，脚本自动抽取前 `min(5, pages)` 页合并为临时 PDF 并以 `type: "document"`（`application/pdf`）内联传给 `gemini-decision-1` 直接识图分类；极端超限时退回文件名分类并标记 `filename_fallback`。
4. **批处理纪律**：按 `P0 → P1 → P2` 推进；单次独立资料 `>= 5` 份可使用 `/swarm` 并行，`< 5` 份单会话顺序处理。
