---
name: ingest-swine-doc
description: 从 inbox/ 中的单份猪病资料（PDF/MD/TXT/病例/网页文本）提取带出处页码或段落定位的结构化事实 JSON，写入 knowledge/raw/，不做发散改写。
---
# Skill 1: 猪病资料原文抽取 (`ingest-swine-doc`)

## 唯一职责
把 `inbox/` 中的 1 份原始资料转化为带出处定位的结构化事实文件 `knowledge/raw/<slug>.json`，为后续筛选与制卡提供可溯源底座。

## 执行步骤
1. **读取原文**：读取目标文件（若为 PDF，优先用 `pdftotext` 或 Python 提取纯文本并保留页码标记）。
2. **只抽事实，不补脑**：按以下字段抽取并写入 `knowledge/raw/<slug>.json`：
   - `source_file`: 原始文件名
   - `disease_names`: 涉及的猪病名称（含中英文/缩写）
   - `pathogen`: 病原类型、抵抗力、传染源与传播途径（每条附 `citation`）
   - `susceptible_groups`: 高发日龄/猪群（附 `citation`）
   - `clinical_signs`: 按病程（最急性/急性/亚急性/慢性）整理的症状（附 `citation`）
   - `necropsy_lesions`: 肉眼/剖检特征性病变，标明是否提示性病变（附 `citation`）
   - `differential_points`: 原文提到的易混淆疾病与区分要点（附 `citation`）
   - `lab_diagnosis`: PCR / ELISA / 细菌分离等确诊依据（附 `citation`）
   - `biosecurity_and_control`: 隔离、消毒、无害化、免疫与管理原则（附 `citation`；**严禁编造原文未给出的药物剂量与停药期**）
   - `notifiable_disease`: 布尔值，是否涉及法定重大动物疫病（如非洲猪瘟、口蹄疫等）
3. **空缺诚实留空**：原文未覆盖的字段统一填 `[]` 或 `null`，不要用通用常识填充。
4. **输出校验**：确认生成合法 JSON（`jq empty knowledge/raw/<slug>.json`），汇报涉及病种与缺失字段后结束本 Skill。
