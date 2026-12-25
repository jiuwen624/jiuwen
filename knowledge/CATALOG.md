# 猪病与养猪兽医权威资料总索引 (`knowledge/CATALOG.md`)

> **策略**：权威资料 **100% 全收录（零 `SKIP`）**，仅移除经核验的重复文件；`P0/P1/P2` 仅用于排定精加工顺序。

## 一、总体概览
- **待精加工唯一资料（`inbox/`）**：`278` 份（`ERROR`: `0`）
- **已归档并建卡（`archive/`）**：`1` 份（`nutrition_metabolism/inflammatory-responses-mtorc1-metabolism.md`）
- **已移除重复文件**：`98` 份（释放 `344.16 MB`，详见 [`dedup_report_2025_leman.json`](raw/dedup_report_2025_leman.json)）
- **分类模型与消耗**：`gemini-decision-1` ｜ Input `769,185` tokens ｜ **Output `0` tokens**

## 二、8 大领域 × 优先级 × 扫描件分布

| 领域目录 (`<domain>`) | 中文名称 | 总数 | P0（核心疫病） | P1 | P2 | 扫描件 (`pdf_5page`) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `disease_clinical` | 临床疫病与防控 | 86 | 79 | 4 | 3 | 7 |
| `diagnostics_surveillance` | 诊断检测与监测 | 20 | 9 | 5 | 6 | 1 |
| `biosecurity_air_filtration` | 生物安全与空气过滤 | 36 | 7 | 8 | 21 | 2 |
| `nutrition_metabolism` | 营养饲料与炎症代谢 | 40 | 0 | 0 | 40 | 5 |
| `reproduction_gilt_sow` | 繁殖管理与后备母猪 | 27 | 1 | 0 | 26 | 0 |
| `production_environment` | 生产批次与环控 | 13 | 0 | 0 | 13 | 0 |
| `economics_industry_ai` | 疾病经济、产业与AI | 34 | 4 | 2 | 28 | 1 |
| `talent_training_breeding` | 育种遗传与人才培养 | 22 | 0 | 1 | 21 | 5 |

## 三、3 类知识卡模板分布

| 模板 (`card_template`) | 中文名称 | 数量 |
| :--- | :--- | ---: |
| `clinical_disease` | 临床疾病卡 | 28 |
| `mechanism_science` | 机制科研卡 | 54 |
| `field_sop_case` | 实战 SOP/管理卡 | 196 |

## 四、全量分类明细（按领域与优先级排序）

### `disease_clinical` — 临床疫病与防控（86 份）

| 优先级 | 模板 | 页数 | 输入模式 | 置信度 | 文件 |
| :---: | :--- | ---: | :--- | ---: | :--- |
| P0 | `field_sop_case` | 70 | `text` | 0.73 | `防控猪蓝耳病的新策略, 吉欧万尼·特勒维萨，爱荷华州立大学.pdf` |
| P0 | `clinical_disease` | 70 | `text` | 0.98 | `13届10.26-分会3 – 生猪产业不可忽视的腹泻病原-轮状病毒的现在与未来， 冯力， 哈尔滨兽医研究所.pdf` |
| P0 | `clinical_disease` | 49 | `text` | 0.97 | `猪伪狂犬病的综合防治与净化， 吴斌，华中农业大学.pdf` |
| P0 | `field_sop_case` | 78 | `text` | 0.93 | `会前会2_新建场猪繁殖与呼吸综合征病毒净化案例分享-李超斯.pdf` |
| P0 | `clinical_disease` | 29 | `text` | 0.98 | `默沙东20231021 豬傳染性胸膜肺炎-從分子到臨床.pdf` |
| P0 | `mechanism_science` | 70 | `text` | 0.94 | `猪回肠炎诊断及免疫防控，范红结， 南京农业大学.pdf` |
| P0 | `mechanism_science` | 27 | `text` | 0.96 | `猪轮状病毒感染 – 生猪产业中不容忽视的重要问题及解决方案，冯力，哈尔滨兽医研究所.pdf` |
| P0 | `field_sop_case` | 26 | `text` | 0.89 | `14届10.18-会前会1-2种PRRSV驯化方式的应用效果对比与分析，张超，广西扬翔集团.pdf` |
| P0 | `clinical_disease` | 29 | `text` | 0.97 | `13届10.26-分会3 - 非洲猪瘟时代如何控制PED，苏普特·瓦塔纳潘萨克，朱拉隆功大学.pdf` |
| P0 | `clinical_disease` | 21 | `text` | 0.73 | `13届会前会1-中国主要养猪地区回肠炎感染情况调查，梅小伟，礼蓝（上海）动物保健有限公司.pdf` |
| P0 | `mechanism_science` | 35 | `text` | 0.99 | `非洲猪瘟疫苗的研制;现状和未来反方向，道格拉斯·格莱德, 美国农业部.pdf` |
| P0 | `clinical_disease` | 57 | `text` | 0.99 | `会前会6_New and Emerging Diseases of Swine-朱稳森.pdf` |
| P0 | `clinical_disease` | 29 | `text` | 0.85 | `伪狂犬案例分析及检测评估， 耿健， 东北农业大学.pdf` |
| P0 | `field_sop_case` | 26 | `text` | 0.91 | `13届会前会4-猪回肠炎–一个巨大经济疾病的禁区，苏普特·瓦塔纳潘萨克，朱拉隆功大学.pdf` |
| P0 | `field_sop_case` | 19 | `text` | 0.73 | `13届10.27-分会 - 了解野生型 PRRS 病毒感染和引入风险，蒙特塞拉特·托雷莫雷尔，明尼苏达大学.pdf` |
| P0 | `field_sop_case` | 53 | `text` | 0.85 | `非洲猪瘟弱毒株的田间多样性，闫之春，新希望六和.pdf` |
| P0 | `clinical_disease` | 39 | `text` | 0.77 | `14届10.19-分会3-非洲猪瘟弱毒株的防控挑战-识别、检测、清除,张伟超，扬翔集团.pdf` |
| P0 | `field_sop_case` | 28 | `text` | 0.58 | `13届10.26-分会1 -非洲猪瘟空气传播及群体内“流调-清除”净化研究与应用， 李孝文， 聊城大学夏津新希望六和.pdf` |
| P0 | `field_sop_case` | 34 | `text` | 0.96 | `13届10.26-主论坛 – 控制流感的挑战，蒙特塞拉特·托雷莫雷尔，明尼苏达大学.pdf` |
| P0 | `field_sop_case` | 40 | `text` | 0.93 | `14届10.19-分会3-欧洲的非洲猪瘟控制 - 吸取和未吸取的经验教训，海科·纳图斯, 伯尼尔大学.pdf` |
| P0 | `field_sop_case` | 26 | `text` | 0.90 | `13届会前会1-规模化猪场利用血清净化蓝耳病的实践和应用，杜兴乾，派斯通畜牧技术咨询（上海）有限公司.pdf` |
| P0 | `field_sop_case` | 34 | `text` | 0.90 | `分会4_四周批模式 PED紧急处置方案与效果评估.pdf` |
| P0 | `field_sop_case` | 26 | `text` | 0.95 | `13届10.27-分会 - 蓝耳病L1C.5 和其他剧毒蓝耳病病毒，马特·艾尔森，霍顿农场.pdf` |
| P0 | `clinical_disease` | 56 | `text` | 0.90 | `分会6_Overview of ASF Vaccine Development in Vietnam.pdf` |
| P0 | `field_sop_case` | 52 | `text` | 0.93 | `猪流行性腹泻流行现状与防控对策，钱平， 华中农业大学.pdf` |
| P0 | `mechanism_science` | 30 | `text` | 0.96 | `猪瘟根除策略， 王琴，WOAH猪瘟参考实验室.pdf` |
| P0 | `field_sop_case` | 20 | `text` | 0.91 | `建立高水平猪流行性腹泻病毒母源保护的方法探索, 刘源, 派斯通畜牧管理.pdf` |
| P0 | `field_sop_case` | 20 | `text` | 0.94 | `连续生产蓝耳病控制措施， 牛建强，温氏集团.pdf` |
| P0 | `field_sop_case` | 24 | `text` | 0.89 | `14届10.20-大会主论坛-快速实现群体非瘟净化的三个关键问题，闫之春，北京正准农业科技有限公司.pdf` |
| P0 | `field_sop_case` | 24 | `text` | 0.94 | `14届10.18-会前会1- 一例规模化猪场蓝耳混群感染处置案例分析，赵凤奎，齐鲁动物保健.pdf` |
| P0 | `field_sop_case` | 18 | `text` | 0.77 | `McREBEL在蓝耳净化中的作用， 张有权， 长荣农业科技.pdf` |
| P0 | `field_sop_case` | 27 | `text` | 0.94 | `猪呼吸系统疾病的防控，玛丽亚·皮特斯，明尼苏达大学.pdf` |
| P0 | `mechanism_science` | 21 | `text` | 0.89 | `14届10.18-会前会1-新型猪圆环病毒5型的发现、鉴定及病毒特性研究, 刘献辉，中国科学院微生物研究所.pdf` |
| P0 | `clinical_disease` | 27 | `text` | 0.97 | `猪传染性胸膜肺炎的防控， 李玉峰，南京农业大学.pdf` |
| P0 | `clinical_disease` | 54 | `pdf_5page` | 0.96 | `Oct.21_当前猪群蓝耳病的流行趋势及防控案例_张桂红，华南农业大学.pdf` |
| P0 | `field_sop_case` | 12 | `text` | 0.97 | `分会5_Vaccination Strategies to Control PCV2 and PCV3.pdf` |
| P0 | `mechanism_science` | 46 | `text` | 0.97 | `高致病性猪繁殖与呼吸综合征防控技术研究进展，武华，华威特.pdf` |
| P0 | `field_sop_case` | 36 | `text` | 0.54 | `分会8_Mark_PRRSV_Leman_China_2023_Risk_Factors.pdf` |
| P0 | `clinical_disease` | 18 | `text` | 0.96 | `14届10.18-会前会1-泰妙菌素防控支原体肺炎的药物敏感性测定与应用实践，任静雷，礼蓝（上海）动物保健.pdf` |
| P0 | `field_sop_case` | 29 | `text` | 0.89 | `分会8_自繁自养场后备母猪的蓝耳防控--王伟松.pdf` |
| P0 | `field_sop_case` | 29 | `text` | 0.82 | `14届10.18-会前会1- 一例猪肺炎支原体不稳定农场的处置及经验总结, 刘源，瑞东农牧.pdf` |
| P0 | `field_sop_case` | 23 | `text` | 0.92 | `14届10.18-会前会11-葡萄牙非洲猪瘟和其他重大疾病的控制和根除经验，安东尼奥·塔瓦雷斯，COPA-COGECA.pdf` |
| P0 | `field_sop_case` | 26 | `text` | 0.93 | `外来动物疾病(猪类)在世界各地的传播现况，玛丽亚·索尔·佩雷斯，美国动物健康与食品安全中心.pdf` |
| P0 | `clinical_disease` | 23 | `text` | 0.96 | `13届10.26-分会3 - PED 控制原理，蒙特塞拉特·托雷莫雷尔，明尼苏达大学.pdf` |
| P0 | `clinical_disease` | 35 | `text` | 0.93 | `分会5_我国猪圆环病毒的流行现状与诊断 - 李向东.pdf` |
| P0 | `field_sop_case` | 29 | `text` | 0.48 | `会前会8_张丙周-李曼猪病会报告.pdf` |
| P0 | `field_sop_case` | 34 | `text` | 0.75 | `13届会前会1-蓝耳是可以管理好的条件性疾病，黄建平，PSY应用研究院.pdf` |
| P0 | `field_sop_case` | 23 | `text` | 0.70 | `13届10.26-分会1 - 群体状态下，精准净化非洲猪瘟的技术改进，张 伟，东瑞股份有限公司.pdf` |
| P0 | `field_sop_case` | 20 | `text` | 0.62 | `14届10.18-会前会7-蓝耳病监测和净化，李明，神农集团.pdf` |
| P0 | `field_sop_case` | 38 | `text` | 0.96 | `PRRS防控与实践的思考，徐志文，四川农业大学.pdf` |
| P0 | `field_sop_case` | 16 | `text` | 0.72 | `14届10.18-会前会1-蓝耳净化精准筛选案例分享，金浩，勃林格动物保健（中国）.pdf` |
| P0 | `clinical_disease` | 16 | `text` | 0.74 | `关于PCV-3相关疾病的诊断标准的共识。我们是否已经达到了？,法比奥·万努奇，明尼苏达大学- Chinese.pdf` |
| P0 | `field_sop_case` | 57 | `text` | 0.76 | `非瘟背景下生物安全重点提升，陈芳洲， 金新农.pdf` |
| P0 | `field_sop_case` | 69 | `text` | 0.95 | `13届会前会4-中药防治蓝耳病的研究及创新应用，曾忠良，恒通动保.pdf` |
| P0 | `clinical_disease` | 30 | `text` | 0.95 | `猪圆环病毒3型相关疾病及母猪场动态流动规律， 杨振， 南京农业大学.pdf` |
| P0 | `field_sop_case` | 28 | `text` | 0.82 | `聚落化农场扩群时的蓝耳病防控策略和经济学分析，王伟松，丹俄国际.pdf` |
| P0 | `field_sop_case` | 29 | `text` | 0.88 | `低毒力非洲猪瘟病毒的危害及其防控策略， 仇华吉，哈尔滨兽医研究所.pdf` |
| P0 | `mechanism_science` | 46 | `text` | 0.96 | `14届10.19-中牧股份-猪病毒性腹泻疫苗研发及疫情变化下的防控实践，肖进，中牧股份.pdf` |
| P0 | `field_sop_case` | 27 | `text` | 0.94 | `LEMAN_practical experiences with ASF management in BE.pdf` |
| P0 | `mechanism_science` | 23 | `text` | 0.53 | `猪流行性腹泻病毒(PEDV) 诊断、监控和感染后管理措施，约翰·迪恩，明尼苏达大学.pdf` |
| P0 | `clinical_disease` | 40 | `text` | 0.84 | `14届10.18-会前会4-猪流感的防控策略和免疫效益分析，路伟，华威特.pdf` |
| P0 | `field_sop_case` | 28 | `text` | 0.62 | `全国猪繁殖与呼吸综合征流行情况、其影响因素及对生产成绩的影响，李超斯, 勃林格殷格翰.pdf` |
| P0 | `clinical_disease` | 24 | `text` | 0.65 | `分会2_20231021 乳豬肺部病變評估和支原體與肺炎支原體之分子檢測.pdf` |
| P0 | `clinical_disease` | 74 | `pdf_5page` | 0.93 | `Oct.21_猪伪狂犬病流行病学特点与净化_何启盖，华中农业大学.pdf` |
| P0 | `field_sop_case` | 46 | `text` | 0.87 | `13届10.27-主论坛 -非洲猪瘟-东西方相遇，约翰·卡尔,墨尔本大学.pdf` |
| P0 | `field_sop_case` | 42 | `pdf_5page` | 0.62 | `Oct.22_非瘟下PED返饲防控方案的决策机制_李建军，丹俄国际.pdf` |
| P0 | `mechanism_science` | 17 | `text` | 0.96 | `大会主论坛_From PCV2 to PCV3-Thomas M. Petznick.pdf` |
| P0 | `clinical_disease` | 72 | `text` | 0.97 | `猪呼吸道病“金三角”防控方案，赵福相.pdf` |
| P0 | `field_sop_case` | 33 | `text` | 0.49 | `风险与非洲猪瘟 ，丹妮拉·谢蒂诺，巴西马托格罗索州农业防御研究所.pdf` |
| P0 | `field_sop_case` | 28 | `text` | 0.86 | `13届10.27-分会 - 精准剔除技术在猪蓝耳病净化中的应用 （续）， 伍少钦，广东京基智农.pdf` |
| P0 | `clinical_disease` | 27 | `text` | 0.69 | `13届会前会4-猪圆环病毒病流行及防治措施，左玉柱，河北农业大学.pdf` |
| P0 | `clinical_disease` | 40 | `text` | 0.88 | `13届会前会7-规模化猪场猪流感防控措施及免疫评估，路伟，华威特.pdf` |
| P0 | `field_sop_case` | 51 | `pdf_5page` | 0.90 | `Oct.22_规模猪场非洲猪瘟常态化防范原理和控制策略_伍少钦，新航道.pdf` |
| P0 | `mechanism_science` | 22 | `text` | 0.54 | `14届10.20-分会6-改进PRRSV分类以提高我们的追踪能力，伊戈尔·帕普洛斯基，明尼苏达大学.pdf` |
| P0 | `field_sop_case` | 18 | `text` | 0.68 | `14届10.18-会前会1-某PED双阴GP场转阳后采用部分清群净化的案例研究，吴硕文，环山集团.pdf` |
| P0 | `field_sop_case` | 30 | `text` | 0.82 | `分会6_仇华吉-低致病力非洲猪瘟病毒的检测与防控20231013.pdf` |
| P0 | `clinical_disease` | 49 | `pdf_5page` | 0.92 | `Oct.21_PRRS防控现状及其防控思考_蔡雪辉，哈尔滨兽医研究所.pdf` |
| P0 | `field_sop_case` | 37 | `text` | 0.78 | `13届10.27-主论坛 - 如何设计和控制根除计划？海科·纳图斯，伯尔尼大学.pdf` |
| P0 | `field_sop_case` | 30 | `pdf_5page` | 0.70 | `Oct.22_新建猪场非瘟防控系统的建立_陈芳洲，武汉天种.pdf` |
| P1 | `field_sop_case` | 32 | `pdf_5page` | 0.47 | `Oct.22_非洲猪瘟在国内流行三年防控策略回顾研究_李孝文，新希望六和.pdf` |
| P1 | `mechanism_science` | 43 | `text` | 0.97 | `14届10.18-会前会7-口蹄疫病毒样颗粒疫苗组装机制及免疫特性研究，杜平，华派生物集团.pdf` |
| P1 | `clinical_disease` | 27 | `text` | 0.77 | `断奶仔猪腹泻的鉴别诊断与预防， 郭昌明，吉林大学.pdf` |
| P1 | `field_sop_case` | 12 | `text` | 0.61 | `会前会8_会前会4_Throughput and the Importance of Health at.pdf` |
| P2 | `mechanism_science` | 36 | `text` | 0.96 | `无血清悬浮培养助力高品质口蹄疫疫苗--中牧股份 王飞_20230625113743.pdf` |
| P2 | `mechanism_science` | 27 | `text` | 0.53 | `13届10.27-主论坛 - 评估农场的新产品 - 田间试验方法，汤姆·韦策尔, For His Kindom.pdf` |
| P2 | `field_sop_case` | 35 | `text` | 0.44 | `14届10.18-会前会4-生产中的应用研究 – 它们的优缺点，海科·纳图斯, 伯尼尔大学.pdf` |

### `diagnostics_surveillance` — 诊断检测与监测（20 份）

| 优先级 | 模板 | 页数 | 输入模式 | 置信度 | 文件 |
| :---: | :--- | ---: | :--- | ---: | :--- |
| P0 | `clinical_disease` | 46 | `text` | 0.66 | `在规模养殖企业检测PCV2PCV3的方法研究，李莲瑞， 塔里木大学.pdf` |
| P0 | `field_sop_case` | 46 | `text` | 0.78 | `14届10.20-分会6-扁桃体口腔刮取液检测母猪蓝耳的一个新工具及其在母猪群蓝耳净化中的应用，李鹏，爱荷华州立大学.pdf` |
| P0 | `mechanism_science` | 53 | `text` | 0.96 | `非洲猪瘟以及猪冠状病毒现场快速检测技术研究，刘斐，南京农业大学.pdf` |
| P0 | `field_sop_case` | 25 | `text` | 0.79 | `大会主论坛_田克恭--猪蓝耳病检测与净化的技术之道.pdf` |
| P0 | `mechanism_science` | 32 | `text` | 0.84 | `非洲猪瘟抗体检测试剂盒的设计思路与实践-中牧股份 张蕾.pdf` |
| P0 | `clinical_disease` | 17 | `text` | 0.67 | `非洲猪瘟诊断的历史教训， 樊福好，农业农村部种猪质量监督检验测试中心（广州）.pdf` |
| P0 | `field_sop_case` | 16 | `text` | 0.91 | `杜绝非洲猪瘟检测中的假阴性，周茜，扬州大学.pdf` |
| P0 | `clinical_disease` | 52 | `text` | 0.65 | `分会2_疾病诊断在现代养猪的新视界-邱明堂.pdf` |
| P0 | `field_sop_case` | 47 | `text` | 0.99 | `13届10.27-分会5 - 母猪群的监控和监测体系，马塞洛·阿尔梅达，爱荷华州立大学.pdf` |
| P1 | `field_sop_case` | 42 | `text` | 0.99 | `13届会前会4-诊断、监控及监测的群体样本和采样，马塞洛·阿尔梅达，爱荷华州立大学.pdf` |
| P1 | `field_sop_case` | 33 | `text` | 0.93 | `13届10.27-分会5 - 从诊断医师的角度看窍门、技巧和愿望，马塞洛·阿尔梅达，爱荷华州立大学.pdf` |
| P1 | `mechanism_science` | 26 | `text` | 0.95 | `非洲猪瘟病毒荧光PCR检测的试验误差及临界值样品的重复性，张鹤晓，中国海关科学技术研究中心.pdf` |
| P1 | `field_sop_case` | 29 | `text` | 0.89 | `远程病理诊断在中国的落地与实践，安玉甫，猪事安.pdf` |
| P1 | `field_sop_case` | 21 | `text` | 0.95 | `利用诊断工具了解畜群的健康状况  ， 赛萨尔·科尔索, 明尼苏达大学.pdf` |
| P2 | `clinical_disease` | 27 | `text` | 0.62 | `13届会前会1-应用饱和尿素法对全国仔猪球虫流行情况的普查报告，臧富玉，礼蓝（上海）动物保健有限公司.pdf` |
| P2 | `mechanism_science` | 21 | `text` | 0.99 | `Diagnostics China Deen 2022 Eng audio_20230625134743.pdf` |
| P2 | `mechanism_science` | 41 | `pdf_5page` | 0.90 | `Oct.21_动物源细菌耐药性的检测与监测_孙坚，华南农业大学.pdf` |
| P2 | `field_sop_case` | 27 | `text` | 0.71 | `诊断的进步与数据有关，理查德·弗兰奇  全球动物健康伙伴有限公司.pdf` |
| P2 | `field_sop_case` | 29 | `text` | 0.86 | `13届10.27-分会5 - 痕迹监测在猪病控制中的应用，樊福好，农业农村部种猪质量检验测试中心（广州）.pdf` |
| P2 | `field_sop_case` | 29 | `text` | 0.99 | `分会2_猪群感染性疾病分子诊断的细节管理.pdf` |

### `biosecurity_air_filtration` — 生物安全与空气过滤（36 份）

| 优先级 | 模板 | 页数 | 输入模式 | 置信度 | 文件 |
| :---: | :--- | ---: | :--- | ---: | :--- |
| P0 | `field_sop_case` | 29 | `text` | 0.75 | `14届10.18-会前会9-季节性空气过滤系统对非洲猪瘟防控与净化的应用研究，李孝文，聊城大学.pdf` |
| P0 | `field_sop_case` | 25 | `text` | 0.47 | `山东省高养殖密度地区某正压空气过滤猪场9年蓝耳疫情回顾，李月田, 环山集团.pdf` |
| P0 | `field_sop_case` | 29 | `text` | 0.51 | `分会5_家庭农场PCV2感染减量化实践路径与效果评估-殷华平（贵州富之源集团）.pdf` |
| P0 | `field_sop_case` | 36 | `text` | 0.43 | `分会1_Mark_Implementing internal and external.pdf` |
| P0 | `field_sop_case` | 22 | `text` | 0.79 | `13届会前会1-一例正压空气过滤猪场PRRS暴发的原因分析，董桂伟，环山集团股份有限公司.pdf` |
| P0 | `field_sop_case` | 33 | `pdf_5page` | 0.59 | `Oct.22_公司+规模家庭农场的生物安全体系建立_王帅彪，丹俄国际.pdf` |
| P0 | `field_sop_case` | 24 | `text` | 0.78 | `合理化SOP和如何落地亟待解决的问题, 李孝文， 新希望六和.pdf` |
| P1 | `field_sop_case` | 24 | `text` | 0.77 | `13届会前会9-防止病毒间接传播的生物安全策略，蒙特塞拉特·托雷莫雷尔，明尼苏达大学.pdf` |
| P1 | `field_sop_case` | 34 | `text` | 0.61 | `13届会前会5-非洲猪瘟疫情下中国商品猪场生物安全策略的适应与演化探索，杨振，南京农业大学.pdf` |
| P1 | `field_sop_case` | 30 | `text` | 0.95 | `空气过滤系统在母猪场疫病防控的效益，蔡世一，派普斯通兽医服务.pdf` |
| P1 | `field_sop_case` | 48 | `text` | 0.94 | `北方大型正压空气过滤母猪场健康管理实践，赵康宁.pdf` |
| P1 | `field_sop_case` | 50 | `text` | 0.87 | `13届会前会10–空气过滤在当前生物安全迭代升级中的价值和意义，王连想，温氏集团.pdf` |
| P1 | `field_sop_case` | 138 | `text` | 0.89 | `非洲猪瘟下生物安全体系建设和非洲猪瘟野毒和弱毒精准剔除--广西农垦-程珂.pdf` |
| P1 | `field_sop_case` | 22 | `text` | 0.79 | `14届10.18-会前会9-空气过滤的成本收益分析，马克·施瓦茨，明尼苏达大学.pdf` |
| P1 | `field_sop_case` | 44 | `text` | 0.94 | `13届-会前会10- 养猪生产中生物气溶胶的传播，防控及其在猪群健康中的应用，赵康宁，浙江青莲食品股份.pdf` |
| P2 | `field_sop_case` | 40 | `text` | 0.92 | `13届10.26-分会1 -预防非洲猪瘟的生物安全回顾与展望，刘从敏，PIC（中国）.pdf` |
| P2 | `mechanism_science` | 24 | `text` | 0.87 | `纳米抗菌涂料对非洲猪瘟灭活效果评价， 谢小红， 畜禽保健湖南省工程研究中心.pdf` |
| P2 | `field_sop_case` | 46 | `text` | 0.80 | `引种生物安全关键点， 刘从敏，皮埃西.pdf` |
| P2 | `field_sop_case` | 28 | `pdf_5page` | 0.65 | `Oct.22_如何确保有效性淋浴_王孝彬，环山集团.pdf` |
| P2 | `field_sop_case` | 38 | `text` | 0.92 | `13届会前会5-生物安全、漏洞和后门 - 欧洲的经验和观点, 海科·纳图斯，伯尔尼大学.pdf` |
| P2 | `field_sop_case` | 32 | `text` | 0.94 | `13届会前会10-大型正压空滤生产体系在中国疾病高风险区域的设计、建设、维护实践，王帅， 环山集团.pdf` |
| P2 | `mechanism_science` | 34 | `text` | 0.92 | `光技术对猪场环境病原菌杀灭技术研究-唐宇龙-ZWL-M.pdf` |
| P2 | `field_sop_case` | 21 | `text` | 0.48 | `13届会前会5-生物安全培训，约翰·迪恩，明尼苏达大学.pdf` |
| P2 | `field_sop_case` | 23 | `text` | 0.96 | `14届10.18-会前会11-猪场生物安全的减法和重点，黄建强，立华食品集团.pdf` |
| P2 | `field_sop_case` | 29 | `text` | 0.98 | `14届10.18-会前会11-空滤改造后的猪场生物安全重塑实践，李月田，环山集团.pdf` |
| P2 | `field_sop_case` | 20 | `text` | 0.97 | `13届会前会5-楼房养猪生物安全，方奎，唐人神集团.pdf` |
| P2 | `field_sop_case` | 26 | `text` | 0.62 | `14届10.18-会前会3-多措并施确保后备母猪成功入群，张明辉，PIC.pdf` |
| P2 | `field_sop_case` | 39 | `text` | 0.95 | `分会1_200pm - 规模化猪场外部生物安全风险评估 - 王孝彬，托佩克 (中国).pdf` |
| P2 | `field_sop_case` | 38 | `text` | 0.76 | `14届10.18-会前会11-猪场生物安保体系与卫生方案的价值创造，牛宇峰，世德来.pdf` |
| P2 | `field_sop_case` | 36 | `text` | 0.72 | `会前会4-扬翔智慧楼房猪场的疾病防控实践-张伟超.pdf` |
| P2 | `field_sop_case` | 42 | `text` | 0.94 | `欧洲生物安全经验模型，杰文·德沃尔夫， 根特大学.pdf` |
| P2 | `field_sop_case` | 18 | `text` | 0.98 | `14届10.18-会前会9-猪场空气过滤器滤材的选择、测试及失效分析，郑博凯，贺氏.pdf` |
| P2 | `mechanism_science` | 23 | `text` | 0.99 | `过滤生物气溶胶的机制, 克里斯·霍根, 明尼苏达大学.pdf` |
| P2 | `field_sop_case` | 23 | `text` | 0.93 | `13届会前会5–坚持生物安全与卫生管理优化，促进健康与降本，牛宇峰，CID LINES 世德来.pdf` |
| P2 | `field_sop_case` | 19 | `text` | 0.97 | `13届会前会10–空气过滤原理及失效原因分析，H&V贺氏.pdf` |
| P2 | `field_sop_case` | 37 | `text` | 0.97 | `牧原空气过滤猪场实践与应用， 周耀昌， 牧原食品.pdf` |

### `nutrition_metabolism` — 营养饲料与炎症代谢（40 份）

| 优先级 | 模板 | 页数 | 输入模式 | 置信度 | 文件 |
| :---: | :--- | ---: | :--- | ---: | :--- |
| P2 | `field_sop_case` | 43 | `pdf_5page` | 0.50 | `Oct.21_减抗限抗政策下抗菌药物在养猪业中的应用展望_曾振灵，华南农业大学.pdf` |
| P2 | `mechanism_science` | 77 | `text` | 0.99 | `猪的脂肪酸营养与免疫，刘玉兰，武汉轻工大学.pdf` |
| P2 | `field_sop_case` | 43 | `text` | 0.79 | `会前会4-精准营养技术在楼房养殖模式的应用实践-杨宽民.pdf` |
| P2 | `mechanism_science` | 39 | `text` | 0.97 | `抗生素替代方案有效性与可靠性的评估体系，左建军，华南农业大学.pdf` |
| P2 | `field_sop_case` | 45 | `text` | 0.27 | `欧洲在减抗方面的经验，伊莉丝·伯纳德特, 根特大学.pdf` |
| P2 | `mechanism_science` | 46 | `pdf_5page` | 0.98 | `Oct.21_猪饲料替代原料的应用技术_刘岭，中国农业大学.pdf` |
| P2 | `mechanism_science` | 59 | `pdf_5page` | 0.98 | `Oct.21_猪饲粮中促生长抗生素替代及案例分析_朴香淑，中国农业大学.pdf` |
| P2 | `mechanism_science` | 57 | `text` | 0.94 | `优化母源营养以促进乳猪生长和肠道健康的研究新进展，朴香淑， 中国农业大学.pdf` |
| P2 | `mechanism_science` | 83 | `text` | 0.93 | `13届10.26 - 主论坛-生猪动态营养需求研究： 挑战与探索， 印遇龙，中国工程院院士.pdf` |
| P2 | `mechanism_science` | 33 | `text` | 0.99 | `13届会前会8-低蛋白配方对猪黏膜健康和生长的影响，Sung Woo Kim，北卡罗来纳州立大学.pdf` |
| P2 | `mechanism_science` | 33 | `text` | 0.96 | `分会7_低豆粕母猪日粮技术的应用.pdf` |
| P2 | `field_sop_case` | 24 | `pdf_5page` | 0.84 | `Oct.21_饲料成本控制_吴方舟，美国派普斯通兽医服务.pdf` |
| P2 | `mechanism_science` | 35 | `text` | 0.99 | `13届会前会8-功能性氨基酸：对猪生长的影响，丹·哥伦布，加拿大草原养猪中心.pdf` |
| P2 | `mechanism_science` | 49 | `text` | 0.99 | `14届10.19-大会主论坛-饲用微量元素新产品创制与应用,印遇龙,中国科学院亚热带农业生态研究所.pdf` |
| P2 | `mechanism_science` | 43 | `text` | 0.98 | `13届会前会2–在猪日粮中使用受霉菌毒素污染的饲料，丹·哥伦布，加拿大草原养猪中心.pdf` |
| P2 | `mechanism_science` | 24 | `text` | 0.96 | `13届会前会8-先肌营养分配技术在生长育肥猪上的应用，刘少帅，君德同创.pdf` |
| P2 | `mechanism_science` | 28 | `text` | 1.00 | `会前会3_930am  - 提高饲料蛋白质利用率的技术与应用， 刘岭，中国农业大学.pdf` |
| P2 | `mechanism_science` | 20 | `text` | 0.79 | `14届10.18-会前会2-商业生产中的营养应用研究，朱正鹏，ADM.pdf` |
| P2 | `mechanism_science` | 29 | `text` | 0.71 | `会前会7_John Patience_Slat level strategies to improve feed.pdf` |
| P2 | `mechanism_science` | 27 | `text` | 0.98 | `降低猪料中豆粕使用量的实践与思考， 吴方舟，派普斯通.pdf` |
| P2 | `field_sop_case` | 20 | `text` | 0.60 | `14届10.18-会前会10-智能化营养赋能精准饲喂，莫森·阿贝丁，泰高北美区.pdf` |
| P2 | `field_sop_case` | 36 | `text` | 0.50 | `14届10.18-会前会2-生猪养殖、屠宰全链条数据管理，谢建安，帝斯曼-芬美意.pdf` |
| P2 | `field_sop_case` | 15 | `text` | 0.86 | `13届会前会8-中国不同类型猪场饲养策略与营养标准制定的实践，邓波波，独立养猪营养师.pdf` |
| P2 | `mechanism_science` | 39 | `text` | 0.90 | `13届会前会8-优质猪肉高效生产的饲养管理与营养调控，尹靖东，中国农业大学.pdf` |
| P2 | `mechanism_science` | 27 | `pdf_5page` | 0.93 | `Oct.21_行业低迷时猪饲料的营养与原料开发应用_朱正鹏，越秀风行农牧.pdf` |
| P2 | `mechanism_science` | 68 | `text` | 0.84 | `生长育肥猪技术，印遇龙，中国工程院院士.pdf` |
| P2 | `mechanism_science` | 25 | `text` | 0.98 | `大会主论坛_John Patience_Energy and how to optimize.pdf` |
| P2 | `mechanism_science` | 21 | `text` | 1.00 | `保持保育猪健康的饮食策略， 梅根·爱德华兹, 综合营养管理.pdf` |
| P2 | `field_sop_case` | 26 | `text` | 0.45 | `会前会7_鲁宁 PIC  落地执行母猪饲喂程序助力农场增效降本.pdf` |
| P2 | `mechanism_science` | 55 | `text` | 0.96 | `会前会3_脂肪酸平衡及其对母仔猪的影响.pdf` |
| P2 | `field_sop_case` | 32 | `text` | 0.94 | `控制饲料成本，杰拉尔德·舒尔森, 明尼苏达大学.pdf` |
| P2 | `mechanism_science` | 25 | `text` | 0.96 | `13届会前会1-不同呕吐毒素浓度过渡料对保育猪生长及免疫的影响，刘本杰，猪事安（杭州）技术服务有限公司.pdf` |
| P2 | `field_sop_case` | 21 | `text` | 0.89 | `会前会3_会养猪的营养师 - 吴方舟.pdf` |
| P2 | `mechanism_science` | 27 | `text` | 0.99 | `13届会前会2-猪饲料原料净能体系的建立与应用，刘岭，中国农业大学.pdf` |
| P2 | `mechanism_science` | 37 | `text` | 0.93 | `13届会前会2-饲料评价科学的价值及多国原料数据案例的对比分析，李平，广东省农业科学院动物科学研究所.pdf` |
| P2 | `mechanism_science` | 38 | `text` | 1.00 | `13届会前会2–钙，被忽略的营养素，翟恒孝，帝斯曼-芬美意.pdf` |
| P2 | `mechanism_science` | 35 | `text` | 0.73 | `14届10.18-会前会10-母猪PSY 30+：被忽略的营养素，纤维的重要角色，姚任杰，四川农业大学.pdf` |
| P2 | `mechanism_science` | 31 | `text` | 0.97 | `分会7_Maximizing or minimizing soybean meal.pdf` |
| P2 | `mechanism_science` | 38 | `text` | 0.99 | `分会7_猪饲料应用低蛋白低豆粕日粮的关键技术-朱正鹏.pdf` |
| P2 | `mechanism_science` | 20 | `text` | 0.96 | `替代性饲料原料成分评估，佩卓·尤罗拉，明尼苏达大学.pdf` |

### `reproduction_gilt_sow` — 繁殖管理与后备母猪（27 份）

| 优先级 | 模板 | 页数 | 输入模式 | 置信度 | 文件 |
| :---: | :--- | ---: | :--- | ---: | :--- |
| P0 | `field_sop_case` | 27 | `text` | 0.50 | `14届10.18-会前会3-在疾病消除计划期间管理后备母猪, 杜兴乾，派斯通.pdf` |
| P2 | `field_sop_case` | 17 | `text` | 0.73 | `佰高威盛 母猪围产期综合征发生原因及解决方案,席祖义.pdf` |
| P2 | `field_sop_case` | 53 | `text` | 0.78 | `14届10.18-会前会3-规模猪场繁殖现状与突破思路，吴俊，威隆·亚士可.pdf` |
| P2 | `field_sop_case` | 62 | `text` | 0.91 | `13届会前会3–提高猪场繁殖效率的关键点，吴俊，资深养猪从业者.pdf` |
| P2 | `field_sop_case` | 20 | `text` | 0.94 | `14届10.18-会前会1-母猪产后子宫炎的解决方案， 曲东帅， 丹俄农业.pdf` |
| P2 | `field_sop_case` | 26 | `text` | 0.88 | `会前会4-楼房猪场与平层猪场母猪死亡原因比较.pdf` |
| P2 | `field_sop_case` | 19 | `text` | 0.83 | `13届会前会1-尿路感染对猪群繁殖性能的影响，葛强，丹俄农业技术咨询（郑州）有限公司.pdf` |
| P2 | `field_sop_case` | 24 | `text` | 0.99 | `14届10.18-会前会1-创新单次定时配种技术研究，吴俊辉，广州威生医药.pdf` |
| P2 | `field_sop_case` | 21 | `text` | 0.92 | `PCAI在后备母猪上的应用，常春龙，丹俄国际.pdf` |
| P2 | `field_sop_case` | 22 | `text` | 0.80 | `13届会前会3-通过单一育种技术增强养猪生产的可持续性，约翰·卡尔，墨尔本大学.pdf` |
| P2 | `field_sop_case` | 25 | `text` | 0.59 | `大会主论坛_Mark_Managing For a Successful Outcome.pdf` |
| P2 | `field_sop_case` | 24 | `text` | 0.96 | `会前会6_John Deen_Approaches to Sow Longevity.pdf` |
| P2 | `field_sop_case` | 20 | `text` | 0.98 | `14届10.19-宁波第二激素厂-卡贝缩宫素在猪场临床上的应用，李陈凡,大好河山.pdf` |
| P2 | `field_sop_case` | 35 | `text` | 0.64 | `妊娠母猪饲喂策略与体况管理， 辛海瑞，新希望六和.pdf` |
| P2 | `field_sop_case` | 26 | `text` | 0.97 | `后备猪的综合利用率与一胎综合症管理，汪德明，正大中国.pdf` |
| P2 | `field_sop_case` | 23 | `text` | 0.83 | `13届会前会1-某丹系纯种母猪场哺乳期母猪跛行的发展状况及相关风险因素分析，王俊彪，南京农业大学.pdf` |
| P2 | `field_sop_case` | 29 | `text` | 1.00 | `14届10.18-会前会3-后备母猪繁殖生理学、生育管理和诊断，罗伯特·诺克斯，伊利诺伊大.pdf` |
| P2 | `field_sop_case` | 14 | `text` | 0.62 | `猪场批次生产优化方案案例分析，江华，齐鲁动保.pdf` |
| P2 | `mechanism_science` | 24 | `text` | 0.96 | `背膘对回交二元母猪生产性能的影响及体况评估与背膘值的相关性研究，程则洪， 丹俄国际.pdf` |
| P2 | `field_sop_case` | 24 | `text` | 0.98 | `13届会前会3–关于后备母猪的最大误区，马克·威尔逊，独立顾问.pdf` |
| P2 | `field_sop_case` | 17 | `text` | 0.94 | `14届10.18-会前会4- 如何降低非生产天数，殷华平，贵州富之源集团.pdf` |
| P2 | `mechanism_science` | 26 | `text` | 0.80 | `13届10.26-主论坛 - 营养和炎症对后背和经产母猪的影响，马克·威尔逊，独立顾问.pdf` |
| P2 | `field_sop_case` | 37 | `text` | 0.84 | `14届10.18-会前会3-低背膘管理对母猪生产性能及成本的影响, 祖坤，安徽大自然.pdf` |
| P2 | `field_sop_case` | 33 | `text` | 0.96 | `选择优质后备母猪：提高母猪终生生产力的关键考虑因素，珍妮弗·帕特森，阿尔伯塔大学.pdf` |
| P2 | `field_sop_case` | 19 | `text` | 0.99 | `GnRH类似物在猪定时输精上的正确使用，大卫·雷耶罗，Vetoquino.pdf` |
| P2 | `field_sop_case` | 29 | `text` | 0.95 | `分会9_John Deen_Sow Mortality_ Biological Priorities.pdf` |
| P2 | `mechanism_science` | 52 | `text` | 0.99 | `宁波第二激素厂 铂金课件--- 递胎素对母猪繁殖性能的影响，张守全.pdf` |

### `production_environment` — 生产批次与环控（13 份）

| 优先级 | 模板 | 页数 | 输入模式 | 置信度 | 文件 |
| :---: | :--- | ---: | :--- | ---: | :--- |
| P2 | `field_sop_case` | 19 | `text` | 0.64 | `降低断奶后死亡率，约翰·迪恩，明尼苏达大学 (chinese).pdf` |
| P2 | `field_sop_case` | 35 | `text` | 0.40 | `养猪生产中的质量概念， 韦恩·约翰逊，恩睿康.pdf` |
| P2 | `field_sop_case` | 28 | `text` | 0.95 | `后非瘟时代多周批次生产管理在中国的实践与发展，刘向东，华中农业大学.pdf` |
| P2 | `field_sop_case` | 26 | `text` | 0.49 | `宁波三生 铂金课件---从财务角度看批次化生产， 杨碧泉.pdf` |
| P2 | `field_sop_case` | 34 | `text` | 0.76 | `13届10.26-分会2 - 猪场技术方案的落地管理，刘纪玉，环山集团.pdf` |
| P2 | `field_sop_case` | 43 | `text` | 0.52 | `14届10.19-分会2-他山之石，如何“功玉” ,王海峰，立华食品集团.pdf` |
| P2 | `field_sop_case` | 35 | `text` | 0.40 | `13届10.26-分会4 – 猪场过程管理及成本控制，肖非， 泰昆集团.pdf` |
| P2 | `field_sop_case` | 44 | `text` | 0.98 | `14届10.18-会前会4-美式猪舍环控的现场管理，段连茂，PIPESTONE.pdf` |
| P2 | `field_sop_case` | 29 | `text` | 0.53 | `13届10.26-分会2 - 养猪生产研究：如何实施和提取价值，马特·艾尔森，霍顿斯农场.pdf` |
| P2 | `field_sop_case` | 42 | `text` | 0.77 | `猪场批次化生产管理， 刘纪玉， 环山集团.pdf` |
| P2 | `field_sop_case` | 17 | `text` | 0.48 | `13届会前会1-产房母猪应用水料同槽效果，吴伟，丹俄农业技术咨询（郑州）有限公司.pdf` |
| P2 | `field_sop_case` | 28 | `text` | 0.66 | `13届会前会7-通过生产数据分析 “6s管理” 在猪场生产管理中的应用， 殷华平，富之源集团.pdf` |
| P2 | `field_sop_case` | 32 | `text` | 0.79 | `14届10.19-分会1- 育肥猪出栏管理，李铮，PIC®.pdf` |

### `economics_industry_ai` — 疾病经济、产业与AI（34 份）

| 优先级 | 模板 | 页数 | 输入模式 | 置信度 | 文件 |
| :---: | :--- | ---: | :--- | ---: | :--- |
| P0 | `field_sop_case` | 35 | `text` | 0.85 | `13届10.27-分会7 - PRRS 的成本和不同干预策略的经济效益，海科·纳图斯，伯尔尼大学.pdf` |
| P0 | `field_sop_case` | 34 | `text` | 0.48 | `新建猪场蓝耳病防控策略及经济考量, 张桂红，华南农业大学.pdf` |
| P0 | `field_sop_case` | 26 | `text` | 0.70 | `13届会前会4-评估 PRRS 对封闭和非封闭集团生产系统影响的模型，王帅彪，丹俄国际.pdf` |
| P0 | `field_sop_case` | 29 | `text` | 0.44 | `14届10.18-会前会1-价值链分析在与泔水喂猪相关的非洲猪瘟传播风险评估中的应用，李树博，辽宁省动物疫病预防控制中心.pdf` |
| P1 | `field_sop_case` | 18 | `pdf_5page` | 0.61 | `Oct.22_非洲猪瘟带给我们的反思_仇华吉，哈尔滨兽医研究所.pdf` |
| P1 | `field_sop_case` | 29 | `text` | 0.50 | `分会3_Work methods of the veterinarian to control.pdf` |
| P2 | `field_sop_case` | 26 | `text` | 0.96 | `运用经济学方法进行疾病防控决策，王帅彪，丹俄国际.pdf` |
| P2 | `field_sop_case` | 24 | `text` | 0.69 | `Quantitative evaluation of disease prevention and control measures in pig farms based on value chain.pdf` |
| P2 | `field_sop_case` | 28 | `text` | 0.95 | `14届10.20-大会主论坛-大数据和人工智能对养猪业的价值，海科·纳图斯, 伯尼尔大学.pdf` |
| P2 | `field_sop_case` | 72 | `text` | 0.97 | `分会9_陈芳洲-轻资产项目中的经济决策模型-V1.pdf` |
| P2 | `field_sop_case` | 50 | `text` | 0.61 | `宁波第二激素厂 非洲猪瘟影响下猪企降本增效措施及相关问题的探讨 殷宗俊教授.pdf` |
| P2 | `field_sop_case` | 16 | `text` | 0.32 | `13届会前会1-背膘水平及自动采精系统对公猪精液产能的影响及经济学分析，朱广楠，丹俄农业技术咨询（郑州）有限公司.pdf` |
| P2 | `field_sop_case` | 17 | `text` | 0.88 | `13届会前会7-猪场场长应该知晓的猪群成本和财务分析方法，李玉杰，托佩克中国.pdf` |
| P2 | `field_sop_case` | 35 | `text` | 0.95 | `会前会6_Lee_Mortality_1_35_translate.pdf` |
| P2 | `field_sop_case` | 25 | `text` | 0.99 | `14届10.20-分会7-猪周期波动与生猪产能调控,王祖力，中国农业科学院.pdf` |
| P2 | `field_sop_case` | 22 | `text` | 0.88 | `猪场综合成本管理提高猪场效益， 张从林， 扬翔股份.pdf` |
| P2 | `field_sop_case` | 28 | `text` | 0.44 | `分会3_低成本竞争下的猪场管理（肖非）.pdf` |
| P2 | `field_sop_case` | 32 | `text` | 0.94 | `13届10.26-分会2 - 公司加农户下的底线生产运营模式介绍和实践，陈芳洲，广东恒兴集团.pdf` |
| P2 | `field_sop_case` | 29 | `text` | 0.95 | `大会主论坛_Lee_Benchmarking.pdf` |
| P2 | `field_sop_case` | 17 | `text` | 0.99 | `14届10.19-分会4-扩展可持续发展经济学，约翰·迪恩，美国明尼苏达大学.pdf` |
| P2 | `field_sop_case` | 32 | `text` | 0.74 | `13届10.27-分会6 - 智慧养猪的现状、瓶颈与机遇，刘凯， 香港城市大学.pdf` |
| P2 | `field_sop_case` | 21 | `text` | 0.52 | `从企业经营角度思考生猪生产体系搭建，肖非，泰昆集团.pdf` |
| P2 | `field_sop_case` | 12 | `text` | 0.99 | `14届10.20-分会7-生猪生产的资金来源，约翰·迪恩，美国明尼苏达大学.pdf` |
| P2 | `field_sop_case` | 16 | `text` | 0.97 | `13届10.26-分会4 - 财务成本与机会成本，约翰·迪恩，明尼苏达大学.pdf` |
| P2 | `field_sop_case` | 22 | `text` | 0.98 | `13届10.27-分会7 - 生猪生产的价值链—全球比较视角，罗伯特·霍斯特，瓦赫宁根大学.pdf` |
| P2 | `field_sop_case` | 23 | `text` | 0.98 | `疾病经济学， 约翰·迪恩, 明尼苏达大学.pdf` |
| P2 | `field_sop_case` | 28 | `text` | 0.96 | `13届10.27-分会7 - 养猪生产的综合可持续性，罗伯特·霍斯特，瓦赫宁根大学.pdf` |
| P2 | `field_sop_case` | 22 | `text` | 0.58 | `13届10.27-分会6 - 这不是技术而是算法，约翰·迪恩，明尼苏达大学.pdf` |
| P2 | `field_sop_case` | 16 | `text` | 0.96 | `13届10.27-分会7 - 衡量可持续性，戈登·斯普朗克，派普斯通.pdf` |
| P2 | `field_sop_case` | 18 | `text` | 0.90 | `14届10.20-大会主论坛-欧洲猪肉生产、消费者对未来的期望、对可持续性、动物和环境福利的关注, 安东尼奥·塔瓦雷斯，COPA-COGECA.pdf` |
| P2 | `field_sop_case` | 14 | `text` | 0.98 | `13届10.27-主论坛 - 可持续发展的行业标准，戈登·斯普朗克，派普斯通.pdf` |
| P2 | `field_sop_case` | 35 | `text` | 1.00 | `分会3_Lee_Economics.pdf` |
| P2 | `field_sop_case` | 22 | `text` | 0.61 | `大会主论坛_John Deen_Operations Research  in Pig Production.pdf` |
| P2 | `field_sop_case` | 29 | `text` | 0.75 | `预测全球饲料供应的挑战，拉扬·莫伊， 斯通X.pdf` |

### `talent_training_breeding` — 育种遗传与人才培养（22 份）

| 优先级 | 模板 | 页数 | 输入模式 | 置信度 | 文件 |
| :---: | :--- | ---: | :--- | ---: | :--- |
| P1 | `field_sop_case` | 30 | `text` | 0.29 | `13届10.26-主论坛 - 建立可持续的生物安全文化，马特·艾尔森，霍顿斯农场.pdf` |
| P2 | `field_sop_case` | 55 | `text` | 0.49 | `14届10.18-会前会5-AI在养猪业人才培养方面的探索和应用，张炜，南京农业大学.pdf` |
| P2 | `field_sop_case` | 53 | `pdf_5page` | 0.93 | `Oct.20_从育种数据质量分析谈如何提高育种效率_朱砺，四川农业大学.pdf` |
| P2 | `field_sop_case` | 28 | `pdf_5page` | 0.98 | `Oct.20_动物医学专业实践教学及基地建设在人才培养中的作用_张龙现，河南农业大学.pdf` |
| P2 | `field_sop_case` | 76 | `pdf_5page` | 0.95 | `Oct.22_非瘟背景下猪育种及引种的思考_傅衍，浙江大学.pdf` |
| P2 | `field_sop_case` | 42 | `pdf_5page` | 0.87 | `Oct.20_培训对适度规模家庭农场的作用_赵毅博，丹俄-爱诸.pdf` |
| P2 | `field_sop_case` | 25 | `text` | 0.99 | `13届会前会9-如何培养兽医人才？汤姆·韦策尔， For His Kindom.pdf` |
| P2 | `field_sop_case` | 20 | `text` | 0.97 | `对中国猪育种所面临问题及对策的思考， 黄瑞华， 南京农业大学.pdf` |
| P2 | `field_sop_case` | 24 | `pdf_5page` | 0.97 | `Oct.20_猪育种实践中几个值得重视的问题_黄瑞华，南京农业大学.pdf` |
| P2 | `field_sop_case` | 50 | `text` | 0.99 | `会前会9_2023 李曼养猪大会-调查猪场中高层管理者对于培训的意见 - 赵毅博 1018.pdf` |
| P2 | `field_sop_case` | 46 | `text` | 0.91 | `高级管理培训对外派服务人员的作用，赵毅博，丹俄爱诸.pdf` |
| P2 | `field_sop_case` | 21 | `text` | 0.90 | `会前会9_打造学习型组织，养猪企业数字化学习探索-谭辉.pdf` |
| P2 | `field_sop_case` | 20 | `text` | 0.98 | `14届10.18-会前会5-从李曼养猪大会看养猪业人才培养需求，刘爱民，明尼苏达大学.pdf` |
| P2 | `field_sop_case` | 46 | `text` | 0.97 | `14届10.18-会前会5-猪兽医专科发展与人才培养，杨振，南京农业大学.pdf` |
| P2 | `field_sop_case` | 16 | `text` | 0.90 | `猪业价值链中的管理人才需求， 姚军，山西长荣.pdf` |
| P2 | `field_sop_case` | 28 | `text` | 0.99 | `14届10.19-大会主论坛-中国地方猪保护与利用策略，王爱国，中国农业大学.pdf` |
| P2 | `field_sop_case` | 40 | `text` | 0.98 | `会前会9_基于专业能力的猪兽医培养.pdf` |
| P2 | `field_sop_case` | 25 | `text` | 0.80 | `美国养猪服务公司对高级生产管理人才的培训方法，乔·康纳，迦太基兽医服务(1).pdf` |
| P2 | `field_sop_case` | 29 | `text` | 0.89 | `13届会前会9–农牧企业在BANI时代的心力建设之道，吉崇星，国际教练联盟.pdf` |
| P2 | `field_sop_case` | 27 | `text` | 0.86 | `培训后护理文化的长效性测量，莎拉·米勒，农业创新方案.pdf` |
| P2 | `field_sop_case` | 46 | `text` | 0.98 | `14届10.18-会前会5-以人为本，文化造魂，王军，武汉金龙集团.pdf` |
| P2 | `field_sop_case` | 16 | `text` | 0.91 | `14届10.18-会前会5-激励与保留人才，约翰·迪恩，明尼苏达大学.pdf` |
