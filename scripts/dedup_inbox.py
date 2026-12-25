#!/usr/bin/env python3
"""Deduplicate inbox/ against itself and archive/.

Supports --dry-run (default) and --apply.
Safety invariant: never deletes a file unless its kept_counterpart exists on
disk and is a different path.
"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from typing import Dict, List, Tuple

INBOX_DIR = "inbox"
ARCHIVE_DIR = "archive"
REPORT_FILE = "knowledge/raw/dedup_report_2025_leman.json"

# Verified 13th Leman EN -> ZH counterpart mapping (29 pairs; mTORC1 EN+ZH handled via archive).
VERIFIED_13TH_EN_TO_ZH: List[Tuple[str, str]] = [
    (
        "inbox/13th10.25-会前会3 - Saving your bacon!Carbon capture throughsingle serving，John Carr, Melbourne University.pdf",
        "inbox/13届会前会3-通过单一育种技术增强养猪生产的可持续性，约翰·卡尔，墨尔本大学.pdf",
    ),
    (
        "inbox/13th10.25-会前会3 –Biggest mistakes with gilts, Mark Wilson, Independent consultant.pdf",
        "inbox/13届会前会3–关于后备母猪的最大误区，马克·威尔逊，独立顾问.pdf",
    ),
    (
        "inbox/13th10.25-会前会4 - Population samples and sampling for diagnostics, monitoring and surveillance, Marcelo Almeida, Iowa State University.pdf",
        "inbox/13届会前会4-诊断、监控及监测的群体样本和采样，马塞洛·阿尔梅达，爱荷华州立大学.pdf",
    ),
    (
        "inbox/13th10.25-会前会4 -Swine ileitis the forbidden disease thatcaused of huge economic loss, Suphot Wattanapansak, Chulalongkorn University.pdf",
        "inbox/13届会前会4-猪回肠炎–一个巨大经济疾病的禁区，苏普特·瓦塔纳潘萨克，朱拉隆功大学.pdf",
    ),
    (
        "inbox/13th10.25-会前会5 - Biosecurity, bugs & backdoors – European experiences & perspectives, Heiko Nathues, University of Bern.pdf",
        "inbox/13届会前会5-生物安全、漏洞和后门 - 欧洲的经验和观点, 海科·纳图斯，伯尔尼大学.pdf",
    ),
    (
        "inbox/13th10.25-会前会5 - Training in Biosecurity, John Deen, University of Minnesota.pdf",
        "inbox/13届会前会5-生物安全培训，约翰·迪恩，明尼苏达大学.pdf",
    ),
    (
        "inbox/13th10.25-会前会8 -  Impacts of low protein formulation on mucosal health and growth of pigs, Sung Woo Kim, North Carolina State University.pdf",
        "inbox/13届会前会8-低蛋白配方对猪黏膜健康和生长的影响，Sung Woo Kim，北卡罗来纳州立大学.pdf",
    ),
    (
        "inbox/13th10.25-会前会8 - Functional amino acids：impact beyond growth in swine, Dan Columbus, Prairie Swine Center.pdf",
        "inbox/13届会前会8-功能性氨基酸：对猪生长的影响，丹·哥伦布，加拿大草原养猪中心.pdf",
    ),
    (
        "inbox/13th10.25-会前会9 -  Biosecurity strategies to prevent indirect transmission of viruses, Montserrat Torremorell, University of Minnesota.pdf",
        "inbox/13届会前会9-防止病毒间接传播的生物安全策略，蒙特塞拉特·托雷莫雷尔，明尼苏达大学.pdf",
    ),
    (
        "inbox/13th10.25-会前会9 - Developingveterinary talent tomeet pork industryneeds,Tom Wetzell, For His Kingdom.pdf",
        "inbox/13届会前会9-如何培养兽医人才？汤姆·韦策尔， For His Kindom.pdf",
    ),
    (
        "inbox/13th10.26-主论坛 - Building a sustainable biosecurity culture, Matt Allerson, Holdens.pdf",
        "inbox/13届10.26-主论坛 - 建立可持续的生物安全文化，马特·艾尔森，霍顿斯农场.pdf",
    ),
    (
        "inbox/13th10.26-主论坛 -Impacts of nutrition and inflammation on gilts and sows, Mark Wilson, Independent consultant.pdf",
        "inbox/13届10.26-主论坛 - 营养和炎症对后背和经产母猪的影响，马克·威尔逊，独立顾问.pdf",
    ),
    (
        "inbox/13th10.26-主论坛 – Challenges in Influenza Control, Montserrat Torremorell, University of Minnesota.pdf",
        "inbox/13届10.26-主论坛 – 控制流感的挑战，蒙特塞拉特·托雷莫雷尔，明尼苏达大学.pdf",
    ),
    (
        "inbox/13th10.26-分会2 - Swine production research How to implement and extract value, Matt Allerson, Holdens.pdf",
        "inbox/13届10.26-分会2 - 养猪生产研究：如何实施和提取价值，马特·艾尔森，霍顿斯农场.pdf",
    ),
    (
        "inbox/13th10.26-分会3 -  Principles of PED control, Montserrat Torremorell, University of Minnesota.pdf",
        "inbox/13届10.26-分会3 - PED 控制原理，蒙特塞拉特·托雷莫雷尔，明尼苏达大学.pdf",
    ),
    (
        "inbox/13th10.26-分会3 - How to control PED in the era of ASF, Suphot Wattanapansak, Chulalongkorn University.pdf",
        "inbox/13届10.26-分会3 - 非洲猪瘟时代如何控制PED，苏普特·瓦塔纳潘萨克，朱拉隆功大学.pdf",
    ),
    (
        "inbox/13th10.26-分会4 -The six economies of swine production, John Deen, University of Minnesota.pdf",
        "inbox/13届10.26-分会4 - 财务成本与机会成本，约翰·迪恩，明尼苏达大学.pdf",
    ),
    (
        "inbox/13th10.27-主论坛 - Eradication of infectious diseases in pigs-Lessons learned & challenges in the future,Heiko Nathues, University of Bern.pdf",
        "inbox/13届10.27-主论坛 - 如何设计和控制根除计划？海科·纳图斯，伯尔尼大学.pdf",
    ),
    (
        "inbox/13th10.27-主论坛 - Evaluating new product on the farm - approaches to field trials, Tom Wetzell, For His Kingdom.pdf",
        "inbox/13届10.27-主论坛 - 评估农场的新产品 - 田间试验方法，汤姆·韦策尔, For His Kindom.pdf",
    ),
    (
        "inbox/13th10.27-主论坛-1130am -ASF - East meets West, John Carr, Melbourne University.pdf",
        "inbox/13届10.27-主论坛 -非洲猪瘟-东西方相遇，约翰·卡尔,墨尔本大学.pdf",
    ),
    (
        "inbox/13th10.27-分会5 -  Monitoring and surveillance systems for sow herds, Marcelo Almeida, Iowa State University.pdf",
        "inbox/13届10.27-分会5 - 母猪群的监控和监测体系，马塞洛·阿尔梅达，爱荷华州立大学.pdf",
    ),
    (
        "inbox/13th10.27-分会5 - Tips, tricks, and  wishes from a diagnostician perspective, Marcelo Almeida, Iowa State University.pdf",
        "inbox/13届10.27-分会5 - 从诊断医师的角度看窍门、技巧和愿望，马塞洛·阿尔梅达，爱荷华州立大学.pdf",
    ),
    (
        "inbox/13th10.27-分会6 - It is not the technology, it is the algorithms, John Deen, University of Minnesota.pdf",
        "inbox/13届10.27-分会6 - 这不是技术而是算法，约翰·迪恩，明尼苏达大学.pdf",
    ),
    (
        "inbox/13th10.27-分会7 - Measuring sustainability, Gordon Spronk, Pipestone.pdf",
        "inbox/13届10.27-分会7 - 衡量可持续性，戈登·斯普朗克，派普斯通.pdf",
    ),
    (
        "inbox/13th10.27-分会7 - Value chain in pig production - a global comparison perspective, Robert Hoste, Wageningen University.pdf",
        "inbox/13届10.27-分会7 - 生猪生产的价值链—全球比较视角，罗伯特·霍斯特，瓦赫宁根大学.pdf",
    ),
    (
        "inbox/13th10.27-分会7 -Cost of PRRS & ROI of intervention-Use of an economic simulator, Heiko Nathues, University of Bern.pdf",
        "inbox/13届10.27-分会7 - PRRS 的成本和不同干预策略的经济效益，海科·纳图斯，伯尔尼大学.pdf",
    ),
    (
        "inbox/13th10.27-分会7-200pm - Integrated sustainability in pig production, Robert Hoste, Wageningen University.pdf",
        "inbox/13届10.27-分会7 - 养猪生产的综合可持续性，罗伯特·霍斯特，瓦赫宁根大学.pdf",
    ),
    (
        "inbox/13th10.27-分会8 - Understanding the risks for wild-type PRRS virus infections and introductions, Montserrat Torremorell, University of Minnesota.pdf",
        "inbox/13届10.27-分会 - 了解野生型 PRRS 病毒感染和引入风险，蒙特塞拉特·托雷莫雷尔，明尼苏达大学.pdf",
    ),
    (
        "inbox/13th10.27-分会8 -Field experiences and new observations with PRRSv L1C.5 and other virulent PRRS viruses, Matt Allerson, Holdens.pdf",
        "inbox/13届10.27-分会 - 蓝耳病L1C.5 和其他剧毒蓝耳病病毒，马特·艾尔森，霍顿农场.pdf",
    ),
]

# Already-archived Mark Wilson talk (Chinese version duplicate of archive entry).
VERIFIED_ARCHIVE_DUPS: List[Tuple[str, str]] = [
    (
        "inbox/13届会前会3–炎症反应和 mTORC1 代谢，马克·威尔逊，独立顾问.pdf",
        "archive/13th10.25-会前会3_–_Inflammatory_responses_and_mTORC1_metabolism,_Mark_Wilson,_independent_consultant.pdf",
    ),
]

# Other-edition verified EN -> ZH pairs (16 pairs).
VERIFIED_OTHER_EN_TO_ZH: List[Tuple[str, str]] = [
    (
        "inbox/会前会3_提高饲料蛋白质利用效率的技术与应用-刘岭.pdf",
        "inbox/会前会3_930am  - 提高饲料蛋白质利用率的技术与应用， 刘岭，中国农业大学.pdf",
    ),
    (
        "inbox/会前会4_精准营养技术在楼房养殖模式的应用实践-杨宽民.pdf",
        "inbox/会前会4-精准营养技术在楼房养殖模式的应用实践-杨宽民.pdf",
    ),
    (
        "inbox/会前会6_Lee_Mortality.pdf",
        "inbox/会前会6_Lee_Mortality_1_35_translate.pdf",
    ),
    (
        "inbox/会前会7_落地执行母猪饲喂程序助力农场增效降本-鲁宁 PIC.pdf",
        "inbox/会前会7_鲁宁 PIC  落地执行母猪饲喂程序助力农场增效降本.pdf",
    ),
    (
        "inbox/会前会8-张丙周-李曼猪病会报告.pdf",
        "inbox/会前会8_张丙周-李曼猪病会报告.pdf",
    ),
    (
        "inbox/会前会8_Throughput and the Importance of Health at.pdf",
        "inbox/会前会8_会前会4_Throughput and the Importance of Health at.pdf",
    ),
    (
        "inbox/关于PCV-3相关疾病的诊断标准的共识。我们是否已经达到了？,法比奥·万努奇，明尼苏达大学.pdf",
        "inbox/关于PCV-3相关疾病的诊断标准的共识。我们是否已经达到了？,法比奥·万努奇，明尼苏达大学- Chinese.pdf",
    ),
    (
        "inbox/分会1_规模化猪场外部生物安全风险评估-王孝彬.pdf",
        "inbox/分会1_200pm - 规模化猪场外部生物安全风险评估 - 王孝彬，托佩克 (中国).pdf",
    ),
    (
        "inbox/分会1_Mark_Implementing internal and external biosecurity.pdf",
        "inbox/分会1_Mark_Implementing internal and external.pdf",
    ),
    (
        "inbox/分会3-低成本竞争下的猪场管理（肖非）.pdf",
        "inbox/分会3_低成本竞争下的猪场管理（肖非）.pdf",
    ),
    (
        "inbox/分会4_四周批模式 PED紧急处置方案与效果评估-陈来运.pdf",
        "inbox/分会4_四周批模式 PED紧急处置方案与效果评估.pdf",
    ),
    (
        "inbox/分会6_仇华吉-低致病力非洲猪瘟病毒的检测与防控.pdf",
        "inbox/分会6_仇华吉-低致病力非洲猪瘟病毒的检测与防控20231013.pdf",
    ),
    (
        "inbox/分会7_低豆粕母猪日粮技术的应用- 许啸.pdf",
        "inbox/分会7_低豆粕母猪日粮技术的应用.pdf",
    ),
    (
        "inbox/分会9_轻资产项目中的经济决策模型-陈芳洲.pdf",
        "inbox/分会9_陈芳洲-轻资产项目中的经济决策模型-V1.pdf",
    ),
    (
        "inbox/大会主论坛_猪蓝耳病检测与净化的技术之道-田克恭.pdf",
        "inbox/大会主论坛_田克恭--猪蓝耳病检测与净化的技术之道.pdf",
    ),
    (
        "inbox/降低断奶后死亡率，约翰·迪恩，明尼苏达大学.pdf",
        "inbox/降低断奶后死亡率，约翰·迪恩，明尼苏达大学 (chinese).pdf",
    ),
]

# Confirmed single-slide fragment duplicate.
VERIFIED_FRAGMENT_DUPS: List[Tuple[str, str]] = [
    (
        "inbox/tmp/pdfs/mcrebel10.png",
        "inbox/McREBEL在蓝耳净化中的作用， 张有权， 长荣农业科技.pdf",
    ),
]


def list_files(root: str) -> List[str]:
    if not os.path.isdir(root):
        return []
    out = []
    for dp, _, fns in os.walk(root):
        for fn in sorted(fns):
            if fn == ".gitkeep":
                continue
            out.append(os.path.relpath(os.path.join(dp, fn), "."))
    return sorted(out)


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def normalized_text_hash(path: str) -> str:
    if not path.lower().endswith(".pdf"):
        return ""
    try:
        txt = subprocess.check_output(
            ["pdftotext", path, "-"],
            stderr=subprocess.DEVNULL,
            timeout=20,
        ).decode("utf-8", errors="replace")
    except Exception:
        return ""
    norm = re.sub(r"\s+", "", txt).lower()
    if len(norm) < 100:
        return ""
    return hashlib.sha256(norm.encode("utf-8")).hexdigest()


def preference_rank(path: str) -> Tuple[int, int, str]:
    """Lower rank is preferred to KEEP."""
    in_archive = 0 if path.startswith(ARCHIVE_DIR + "/") else 1
    base = os.path.basename(path)
    # Prefer Chinese filename (14届/13届/contains CJK without pure EN prefix) over 14th/13th
    has_en_ed = bool(re.match(r"^(13th|14th)", base, re.I))
    has_zh_ed = bool(re.match(r"^(13届|14届)", base))
    cjk_count = len(re.findall(r"[\u4e00-\u9fff]", base))
    if has_zh_ed:
        lang_pref = 0
    elif not has_en_ed and cjk_count > 0:
        lang_pref = 1
    elif has_en_ed:
        lang_pref = 3
    else:
        lang_pref = 2
    return (in_archive, lang_pref, path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Deduplicate inbox/ safely.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="Report duplicates without deleting.")
    mode.add_argument("--apply", action="store_true", help="Delete verified duplicate files.")
    args = parser.parse_args()
    do_apply = args.apply

    inbox_files = list_files(INBOX_DIR)
    archive_files = list_files(ARCHIVE_DIR)
    planned: Dict[str, dict] = {}

    def add_removal(removed: str, kept: str, reason: str) -> None:
        if removed in planned:
            return
        if not os.path.isfile(removed):
            return
        if not os.path.isfile(kept) or os.path.normpath(removed) == os.path.normpath(kept):
            raise RuntimeError(f"Safety violation: counterpart missing or identical: {removed} -> {kept}")
        if not removed.startswith(INBOX_DIR + "/"):
            raise RuntimeError(f"Safety violation: refusing to remove outside inbox/: {removed}")
        planned[removed] = {
            "removed": removed,
            "kept_counterpart": kept,
            "reason": reason,
            "size_mb": round(os.path.getsize(removed) / (1024 * 1024), 3),
        }

    # Rule 1: Generic exact binary SHA-256 duplicate check (archive + inbox)
    by_bin: Dict[str, List[str]] = {}
    for p in archive_files + inbox_files:
        by_bin.setdefault(sha256_file(p), []).append(p)
    for _, grp in by_bin.items():
        if len(grp) > 1:
            grp_sorted = sorted(grp, key=preference_rank)
            keeper = grp_sorted[0]
            for dup in grp_sorted[1:]:
                if dup.startswith(INBOX_DIR + "/"):
                    add_removal(dup, keeper, "exact_binary_sha256_duplicate")

    # Rule 2: Generic normalized pdftotext SHA-256 duplicate check (covers all 50 14th/14届 + archived EN Mark Wilson)
    by_txt: Dict[str, List[str]] = {}
    for p in archive_files + inbox_files:
        if p in planned:
            continue
        th = normalized_text_hash(p)
        if th:
            by_txt.setdefault(th, []).append(p)
    for _, grp in by_txt.items():
        if len(grp) > 1:
            grp_sorted = sorted(grp, key=preference_rank)
            keeper = grp_sorted[0]
            for dup in grp_sorted[1:]:
                if dup.startswith(INBOX_DIR + "/"):
                    reason = (
                        "exact_text_match_with_archive"
                        if keeper.startswith(ARCHIVE_DIR + "/")
                        else "exact_normalized_text_duplicate_keep_zh"
                    )
                    add_removal(dup, keeper, reason)

    # Rule 3: Verified explicit mappings (13th EN->ZH, archived Chinese Mark Wilson, other EN->ZH, slide fragment)
    explicit_groups = [
        (VERIFIED_13TH_EN_TO_ZH, "verified_13th_bilingual_pair_keep_zh"),
        (VERIFIED_ARCHIVE_DUPS, "verified_chinese_duplicate_of_archived_talk"),
        (VERIFIED_OTHER_EN_TO_ZH, "verified_other_edition_bilingual_pair_keep_zh"),
        (VERIFIED_FRAGMENT_DUPS, "verified_single_slide_fragment_duplicate"),
    ]
    for pairs, reason in explicit_groups:
        for rem, keep in pairs:
            if os.path.isfile(rem):
                add_removal(rem, keep, reason)

    # Validate every kept counterpart exists and is NOT itself scheduled for removal
    for rem, entry in planned.items():
        kept = entry["kept_counterpart"]
        if kept in planned:
            raise RuntimeError(f"Safety violation: kept counterpart is also marked for removal: {rem} -> {kept}")
        if not os.path.isfile(kept):
            raise RuntimeError(f"Safety violation: kept counterpart does not exist: {kept}")

    items = sorted(planned.values(), key=lambda x: (x["reason"], x["removed"]))
    reason_counts: Dict[str, int] = {}
    for e in items:
        reason_counts[e["reason"]] = reason_counts.get(e["reason"], 0) + 1
    total_mb = round(sum(e["size_mb"] for e in items), 2)
    remaining_count = len(inbox_files) - len(items)

    report = {
        "mode": "apply" if do_apply else "dry-run",
        "initial_inbox_files": len(inbox_files),
        "total_removed": len(items),
        "remaining_in_inbox": remaining_count,
        "archive_files": len(archive_files),
        "total_mb_freed": total_mb,
        "by_reason": reason_counts,
        "removed_items": items,
    }

    if do_apply:
        for e in items:
            os.remove(e["removed"])
        # Prune empty directories under inbox/ (e.g., inbox/tmp/pdfs, inbox/tmp)
        for dp, dns, fns in os.walk(INBOX_DIR, topdown=False):
            if dp == INBOX_DIR:
                continue
            if not dns and not fns:
                os.rmdir(dp)
            elif not os.listdir(dp):
                os.rmdir(dp)
        os.makedirs(os.path.dirname(REPORT_FILE), exist_ok=True)
        with open(REPORT_FILE, "w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=2)

    print(json.dumps({k: v for k, v in report.items() if k != "removed_items"}, ensure_ascii=False, indent=2))
    if do_apply:
        print(f"Wrote dedup ledger to {REPORT_FILE}")


if __name__ == "__main__":
    main()
