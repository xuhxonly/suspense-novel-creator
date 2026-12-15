#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VCOS 剧本质检工具 (VCOS QA Guardian)

一键检测长剧集剧本中 6 类高频机械性错误，取代 120 集实战中"每批人工 grep + 肉眼比对"的返工流程。

检测项：
  1. foreign  外文/乱码残留（拉丁词/西里尔/日文假名/希腊字符，带白名单）
  2. length   字数区间（默认 600-900，可配置；季末集可放宽）
  3. bracket  括号/标点配对（全角优先，检测半角混入与不配对）
  4. repeat   相邻集防重复（自动提取"变量矩阵"的 V2 崩法比对）
  5. structure 必备结构标记（集号标题、钩子、出图提示词等）
  6. sequence 集号连续性（检测缺失、重复、越界）

用法：
  python3 scripts/vcos_qa.py outputs/<剧本名>/scripts
  python3 scripts/vcos_qa.py <目录> --min 600 --max 900 --window 3
  python3 scripts/vcos_qa.py <目录> --checks foreign,length,bracket
  python3 scripts/vcos_qa.py <目录> --json result.json --report report.md
  python3 scripts/vcos_qa.py <目录> --whitelist my_terms.txt --no-strict

退出码：全 PASS = 0；存在 FAIL = 1；参数/IO 错误 = 2
"""

import argparse
import glob
import json
import os
import re
import sys
from datetime import datetime

# ---------------------------------------------------------------------------
# 配置区
# ---------------------------------------------------------------------------

# 合法术语/标记/拟声词白名单（不区分大小写）
DEFAULT_WHITELIST = {
    # 资产与格式标记
    "CHAR", "STATE", "SCN", "PROP", "BGM", "AI", "OS", "NEW", "CP", "SET",
    "SOS", "EP", "DNA", "SPF", "OK", "V1", "V2", "V3", "V4", "V5",
    "S1", "S2", "S3", "S4", "F01", "F02", "F03", "T2V", "I2V",
    # 拟声词
    "BOING", "BGM", "OS",
    # 审核/状态术语
    "PASS", "FAIL", "JSON", "MD", "LOG",
    # 医疗剧专家团术语（v1.2）
    "CMO", "KODAK", "VISION", "PANAVISION", "SUSPENSE", "BGM",
    "L1", "L2", "L3", "L4", "PH", "TRPV1", "HPYLORI",
}

# 非严格模式下容忍的常见"口语/标记"词（仍会 WARN 提示）
LOOSE_TOLERANCE = {
    "FLAG", "RECURRING", "BOSS", "PRICES", "ONYMOUS", "RECORDS",
    "BRAKE", "DIRECTOR", "REVIEW", "AGENT", "STORYBOARD", "SEEDANCE",
    "ETC", "VS",
}

# 外文字符正则
RE_LATIN = re.compile(r"[A-Za-z]{2,}")
RE_CYRILLIC = re.compile(r"[\u0400-\u04FF]{1,}")
RE_KANA = re.compile(r"[\u3040-\u30FF]{1,}")
RE_GREEK = re.compile(r"[\u0370-\u03FF]{1,}")
RE_HANGUL = re.compile(r"[\uAC00-\uD7AF]{1,}")

# 集号提取：第01集 / 第1集 / EP01 等
RE_EPISODE = re.compile(r"第\s*0*(\d+)\s*集|EP\s*0*(\d+)", re.IGNORECASE)

# 变量矩阵 V2 崩法提取：V2=xxx｜ 或 V2：xxx
RE_V2 = re.compile(r"V2\s*[=：:]\s*([^｜|；;\n]+)")

# 括号配对表：左 -> 右
BRACKET_PAIRS = {"（": "）", "【": "】", "《": "》", "「": "」", "(": ")", "[": "]", "{": "}"}


# ---------------------------------------------------------------------------
# 数据结构
# ---------------------------------------------------------------------------

class Issue:
    def __init__(self, severity, check, file, line, message, snippet=""):
        self.severity = severity  # FAIL / WARN
        self.check = check
        self.file = file
        self.line = line
        self.message = message
        self.snippet = snippet.strip()[:80]

    def as_dict(self):
        return {
            "severity": self.severity, "check": self.check,
            "file": self.file, "line": self.line,
            "message": self.message, "snippet": self.snippet,
        }

    def __str__(self):
        icon = "✗" if self.severity == "FAIL" else "!"
        loc = f"{os.path.basename(self.file)}:{self.line}" if self.line else os.path.basename(self.file)
        tail = f'  「{self.snippet}」' if self.snippet else ""
        return f"  {icon} [{self.check}] {loc} - {self.message}{tail}"


# ---------------------------------------------------------------------------
# 工具函数
# ---------------------------------------------------------------------------

def load_whitelist(path):
    wl = set(DEFAULT_WHITELIST)
    if path and os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                term = line.strip().upper()
                if term and not term.startswith("#"):
                    wl.add(term)
    return wl


def collect_files(target, recursive=True):
    """收集 .md 文件；目标可以是单文件或目录。"""
    if os.path.isfile(target):
        return [target] if target.lower().endswith(".md") else []
    pattern = os.path.join(target, "**", "*.md") if recursive else os.path.join(target, "*.md")
    files = glob.glob(pattern, recursive=True)
    return sorted(files, key=natural_key)


def natural_key(path):
    """自然排序：第2集 排在 第10集 前面。"""
    name = os.path.basename(path)
    nums = re.findall(r"\d+", name)
    return (int(nums[0]) if nums else 0, name)


def get_episode(filename):
    m = RE_EPISODE.search(os.path.basename(filename))
    if m:
        return int(m.group(1) or m.group(2))
    return None


def read_lines(path):
    with open(path, encoding="utf-8") as f:
        return f.read().splitlines()


# ---------------------------------------------------------------------------
# 检查项实现
# ---------------------------------------------------------------------------

def check_foreign(issues, files, whitelist, strict):
    tolerance = set() if strict else LOOSE_TOLERANCE
    for path in files:
        for idx, line in enumerate(read_lines(path), 1):
            # 拉丁词
            for word in RE_LATIN.findall(line):
                if word.upper() in whitelist:
                    continue
                if word.upper() in tolerance:
                    issues.append(Issue("WARN", "foreign", path, idx,
                                        f"疑似口语/标记词 '{word}'（非严格模式容忍，严格模式请改中文）", line))
                else:
                    issues.append(Issue("FAIL", "foreign", path, idx,
                                        f"外文残留 '{word}'（请改为中文或加入白名单）", line))
            # 西里尔 / 日文假名 / 希腊 / 韩文（几乎总是乱码）
            for label, regex in (("俄文", RE_CYRILLIC), ("日文", RE_KANA),
                                 ("希腊文", RE_GREEK), ("韩文", RE_HANGUL)):
                m = regex.search(line)
                if m:
                    issues.append(Issue("FAIL", "foreign", path, idx,
                                        f"{label}乱码 '{m.group()}'（应为中文）", line))


def check_length(issues, files, min_chars, max_chars, exempt_finale):
    for path in files:
        text = "\n".join(read_lines(path))
        n = len(text)
        ep = get_episode(path)
        # 季末/大结局集可放宽上限（如 EP30/60/90/120）
        limit = max_chars + 100 if (exempt_finale and ep and ep % 30 == 0) else max_chars
        if n > limit:
            issues.append(Issue("FAIL", "length", path, 0,
                                f"字数 {n} 超过上限 {limit}（超出 {n - limit}）"))
        elif n < min_chars:
            issues.append(Issue("WARN", "length", path, 0,
                                f"字数 {n} 低于下限 {min_chars}（内容可能过短）"))


def check_bracket(issues, files):
    for path in files:
        for idx, line in enumerate(read_lines(path), 1):
            # 全角括号优先：检测"半角左 + 全角右"或"全角左 + 半角右"的混用
            if re.search(r"\([^)\n]*）", line) or re.search(r"（[^）\n]*\)", line):
                issues.append(Issue("FAIL", "bracket", path, idx,
                                    "半角/全角括号混用（如 `）` 写成 `)`），请统一全角", line))
            # 各类括号配对计数
            for left, right in BRACKET_PAIRS.items():
                lc, rc = line.count(left), line.count(right)
                if lc != rc:
                    issues.append(Issue("FAIL", "bracket", path, idx,
                                        f"括号不配对：{left}{right} 数量 {lc}/{rc}（行内应成对）", line))


def check_repeat(issues, files, window=3):
    """提取每集变量矩阵的 V2 崩法，检测相邻 window 集内是否重复。"""
    records = []
    for path in files:
        ep = get_episode(path)
        if ep is None:
            continue
        v2 = None
        for line in read_lines(path):
            if "变量矩阵" in line:
                m = RE_V2.search(line)
                if m:
                    v2 = m.group(1).strip()
                    break
        if v2:
            records.append((ep, v2, path))
    records.sort()
    for i, (ep, v2, path) in enumerate(records):
        for prev_ep, prev_v2, prev_path in records[max(0, i - window):i]:
            if ep - prev_ep <= window and v2 == prev_v2:
                issues.append(Issue("FAIL", "repeat", path, 0,
                                    f"崩法与相邻第{prev_ep}集重复：'{v2}'（违反相邻{window}集不重复铁律）"))


def check_structure(issues, files, required_markers):
    for path in files:
        lines = read_lines(path)
        text = "\n".join(lines)
        if not lines or not text.strip():
            issues.append(Issue("FAIL", "structure", path, 0, "文件为空"))
            continue
        if get_episode(path) is None and "第" not in text[:200]:
            issues.append(Issue("WARN", "structure", path, 0, "文件名未含集号，且开头未见集号标题"))
        for marker in required_markers:
            if marker not in text:
                issues.append(Issue("WARN", "structure", path, 0, f"缺少必备标记 '{marker}'"))


def check_sequence(issues, files, expected_start, expected_end):
    eps = [(get_episode(p), p) for p in files]
    eps = [(e, p) for e, p in eps if e is not None]
    if not eps:
        return
    eps.sort()
    seen = {}
    for e, p in eps:
        if e in seen:
            issues.append(Issue("FAIL", "sequence", p, 0, f"集号重复：第{e}集（另见 {os.path.basename(seen[e])}）"))
        seen[e] = p
    if expected_start is not None and expected_end is not None:
        full = set(range(expected_start, expected_end + 1))
        missing = sorted(full - set(seen.keys()))
        if missing:
            preview = "、".join(f"第{e}集" for e in missing[:12])
            more = f" 等 {len(missing)} 集" if len(missing) > 12 else ""
            issues.append(Issue("FAIL", "sequence", os.path.dirname(files[0]), 0,
                                f"缺失集号：{preview}{more}"))


# ---------------------------------------------------------------------------
# 报告输出
# ---------------------------------------------------------------------------

def print_human(issues, files, enabled):
    print("=" * 64)
    print("VCOS 剧本质检报告")
    print(f"时间：{datetime.now():%Y-%m-%d %H:%M:%S}")
    print(f"文件：{len(files)} 个 | 检查项：{', '.join(enabled)}")
    print("=" * 64)
    if not issues:
        print("\n✓ 全部通过：未发现任何问题。\n")
        return
    fails = [i for i in issues if i.severity == "FAIL"]
    warns = [i for i in issues if i.severity == "WARN"]
    for check in enabled:
        group = [i for i in issues if i.check == check]
        if not group:
            continue
        print(f"\n[{check}] {len(group)} 项")
        for issue in group:
            print(issue)
    print("\n" + "-" * 64)
    print(f"结果：{len(fails)} FAIL / {len(warns)} WARN / 共 {len(issues)} 项")
    print("=" * 64 + "\n")


def write_json(issues, files, path):
    data = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "file_count": len(files),
        "fail_count": sum(1 for i in issues if i.severity == "FAIL"),
        "warn_count": sum(1 for i in issues if i.severity == "WARN"),
        "issues": [i.as_dict() for i in issues],
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"JSON 结果已写入：{path}")


def write_report(issues, files, path):
    fails = [i for i in issues if i.severity == "FAIL"]
    lines = [
        "# VCOS 剧本质检报告", "",
        f"- 时间：{datetime.now():%Y-%m-%d %H:%M:%S}",
        f"- 文件数：{len(files)}",
        f"- 结果：**{'FAIL' if fails else 'PASS'}**（{len(fails)} FAIL / {len(issues) - len(fails)} WARN）", "",
        "## 问题清单", "",
    ]
    if not issues:
        lines.append("✓ 未发现任何问题。")
    else:
        lines.append("| 级别 | 检查项 | 文件:行 | 说明 |")
        lines.append("|------|--------|---------|------|")
        for i in issues:
            lines.append(f"| {i.severity} | {i.check} | {os.path.basename(i.file)}:{i.line or '-'} | {i.message} |")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"报告已写入：{path}")


# ---------------------------------------------------------------------------
# 主程序
# ---------------------------------------------------------------------------

def build_parser():
    p = argparse.ArgumentParser(
        description="VCOS 剧本质检工具：外文残留/字数/括号/防重复/结构/集号 一键判定",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="示例：python3 scripts/vcos_qa.py outputs/《剧名》/scripts --json qa.json",
    )
    p.add_argument("target", help="剧本目录或单个 .md 文件")
    p.add_argument("--min", type=int, default=600, dest="min_chars", help="字数下限（默认 600）")
    p.add_argument("--max", type=int, default=900, dest="max_chars", help="字数上限（默认 900）")
    p.add_argument("--window", type=int, default=3, help="防重复窗口：相邻 N 集崩法不重复（默认 3）")
    p.add_argument("--checks", default="foreign,length,bracket,repeat,structure,sequence",
                   help="启用的检查项，逗号分隔（默认全部）")
    p.add_argument("--whitelist", help="额外白名单词表文件（每行一词，# 开头为注释）")
    p.add_argument("--no-strict", action="store_true", help="非严格模式：口语/标记词仅 WARN 不 FAIL")
    p.add_argument("--no-finale-exempt", action="store_true", help="季末集（30的倍数）不放宽字数上限")
    p.add_argument("--require-markers", default="", help="必备结构标记，逗号分隔（如：钩子,AI出图提示词）")
    p.add_argument("--start", type=int, help="期望起始集号（用于集号连续性检查）")
    p.add_argument("--end", type=int, help="期望结束集号（用于集号连续性检查）")
    p.add_argument("--json", dest="json_out", help="输出 JSON 结果到指定文件")
    p.add_argument("--report", dest="report_out", help="输出 Markdown 报告到指定文件")
    p.add_argument("--no-recursive", action="store_true", help="不递归子目录")
    return p


def main():
    args = build_parser().parse_args()
    if not os.path.exists(args.target):
        print(f"错误：路径不存在：{args.target}", file=sys.stderr)
        return 2

    whitelist = load_whitelist(args.whitelist)
    enabled = [c.strip() for c in args.checks.split(",") if c.strip()]
    valid = {"foreign", "length", "bracket", "repeat", "structure", "sequence"}
    unknown = set(enabled) - valid
    if unknown:
        print(f"错误：未知检查项 {unknown}，可选：{sorted(valid)}", file=sys.stderr)
        return 2

    files = collect_files(args.target, recursive=not args.no_recursive)
    if not files:
        print(f"错误：未找到 .md 文件：{args.target}", file=sys.stderr)
        return 2

    issues = []
    if "foreign" in enabled:
        check_foreign(issues, files, whitelist, strict=not args.no_strict)
    if "length" in enabled:
        check_length(issues, files, args.min_chars, args.max_chars,
                     exempt_finale=not args.no_finale_exempt)
    if "bracket" in enabled:
        check_bracket(issues, files)
    if "repeat" in enabled:
        check_repeat(issues, files, args.window)
    if "structure" in enabled:
        markers = [m.strip() for m in args.require_markers.split(",") if m.strip()]
        check_structure(issues, files, markers)
    if "sequence" in enabled:
        check_sequence(issues, files, args.start, args.end)

    print_human(issues, files, enabled)
    if args.json_out:
        write_json(issues, files, args.json_out)
    if args.report_out:
        write_report(issues, files, args.report_out)

    return 1 if any(i.severity == "FAIL" for i in issues) else 0


if __name__ == "__main__":
    sys.exit(main())
