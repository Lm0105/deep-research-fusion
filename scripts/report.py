#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""研究报告渲染器：校验 findings 并输出"现状→数据→格局→趋势→结论"结构报告。

输入 research.json 格式示例：
{
  "topic": "2024-2026 中国智能门锁行业研究",
  "purpose": "立项参考",
  "depth": "简版",
  "retrieved_at": "2026-10-04",
  "findings": [
    {"section": "现状", "claim": "智能门锁线上渠道占比持续提升。",
     "kind": "fact", "source": "洛图科技公开报告摘要", "date": "2026-09-20", "grade": "公开数据"},
    {"section": "趋势", "claim": "分析观点：价格战可能压缩中小品牌空间。",
     "kind": "view", "source": "本报告综合研判", "date": "2026-10-04", "grade": "媒体报道"}
  ],
  "gaps": ["2026 年全行业市场规模无公开口径数据"]
}

校验规则（缺一不可，否则阻塞渲染、退出码 1）：
  - findings 非空；每条 section 必须属于五节之一
  - kind 只能是 fact（事实）/ view（观点）
  - source、date（YYYY-MM-DD）必填

用法：
    python scripts/report.py --input research.json --out 研究报告.md
"""
import argparse
import json
import re
import sys

SECTIONS = ["现状", "数据", "格局", "趋势", "结论"]
KINDS = {"fact": "事实", "view": "观点"}
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def validate(data):
    errors = []
    findings = data.get("findings")
    if not findings:
        errors.append("findings 为空：没有可渲染的研究结论。")
        return errors
    for i, f in enumerate(findings, 1):
        tag = f"第 {i} 条"
        sec = f.get("section", "")
        if sec not in SECTIONS:
            errors.append(f"{tag}：section「{sec}」非法，必须是{'/'.join(SECTIONS)}之一。")
        if f.get("kind") not in KINDS:
            errors.append(f"{tag}：kind「{f.get('kind')}」非法，只能是 fact/view。")
        if not f.get("source"):
            errors.append(f"{tag}：缺 source（来源），该结论不许进报告。")
        if not f.get("date") or not DATE_RE.match(str(f.get("date"))):
            errors.append(f"{tag}：缺 date 或格式非法（须为 YYYY-MM-DD）。")
        if not f.get("claim"):
            errors.append(f"{tag}：缺 claim（结论内容）。")
    return errors


def render(data):
    L = []
    L.append(f"# {data.get('topic', '研究报告')}\n")
    L.append(f"- 报告用途：{data.get('purpose', '未填写')}")
    L.append(f"- 输出深度：{data.get('depth', '未填写')}")
    L.append(f"- 检索截止：{data.get('retrieved_at', '未填写')}")
    L.append(f"- 结论条数：{len(data['findings'])}（事实 "
             f"{sum(1 for f in data['findings'] if f['kind'] == 'fact')} / 观点 "
             f"{sum(1 for f in data['findings'] if f['kind'] == 'view')}）")
    L.append("")
    L.append("> 本报告只用公开资料；观点均为可能性表述，不构成决策建议。")
    L.append("")

    by_sec = {s: {"fact": [], "view": []} for s in SECTIONS}
    for f in data["findings"]:
        by_sec[f["section"]][f["kind"]].append(f)

    for idx, sec in enumerate(SECTIONS, 1):
        L.append(f"## {idx}. {sec}\n")
        facts, views = by_sec[sec]["fact"], by_sec[sec]["view"]
        if facts:
            L.append("### 事实区\n")
            for f in facts:
                grade = f"（{f['grade']}）" if f.get("grade") else ""
                L.append(f"- {f['claim']}{grade}[来源：{f['source']}，检索日期：{f['date']}]")
            L.append("")
        if views:
            L.append("### 观点区\n")
            for f in views:
                L.append(f"- 分析观点：{f['claim']}[来源：{f['source']}，检索日期：{f['date']}]")
            L.append("")
        if not facts and not views:
            L.append("（本节暂无结论）\n")

    L.append("## 来源清单\n")
    seen = []
    for f in data["findings"]:
        key = (f["source"], f["date"])
        if key not in seen:
            seen.append(key)
            grade = f"（{f['grade']}）" if f.get("grade") else ""
            L.append(f"- {f['source']}{grade}，检索日期：{f['date']}")
    L.append("")

    gaps = data.get("gaps", [])
    L.append("## 信息缺口\n")
    if gaps:
        for g in gaps:
            L.append(f"- {g}")
    else:
        L.append("- 无（所有关键信息均有公开来源支撑）")
    L.append("")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description="研究报告渲染器")
    ap.add_argument("--input", required=True, help="research.json 路径")
    ap.add_argument("--out", default="", help="报告输出路径（默认只打印）")
    args = ap.parse_args()

    try:
        with open(args.input, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print(f"读输入失败：{e}", file=sys.stderr)
        return 2

    errors = validate(data)
    if errors:
        print("🔴 校验未通过，渲染已阻塞：\n")
        for e in errors:
            print(f"  - {e}")
        print("\n请补齐缺失项后重试。缺失来源的结论不许进报告。")
        return 1

    report = render(data)
    print(report)
    if args.out:
        try:
            with open(args.out, "w", encoding="utf-8") as f:
                f.write(report + "\n")
        except OSError as e:
            print(f"写报告失败：{e}", file=sys.stderr)
            return 2
        print(f"\n报告已写入：{args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
