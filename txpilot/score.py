#!/usr/bin/env python3
"""TrialScope-AD: local three-way inference over paired clinical claims."""
import argparse
import json
import random
import sys
from pathlib import Path

DATA = json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))
PAIRS, LABELS = DATA["pairs"], DATA["labels"]
GOLD = {item["id"]: item["label"] for pair in PAIRS for item in pair["items"]}
INSTRUCTION = (
    "仅据下列证据判断命题。支持表示证据直接支持该命题，反驳表示证据明确与命题冲突，"
    "不足表示证据不能决定命题真伪。未达统计显著不代表证明无效。"
    "只返回一行 JSON，字段 id 沿用题号，label 仅可填支持、反驳或不足。"
)


def prompts():
    """No explanations, topic names or answer labels in model inputs."""
    tasks = [dict(id=i["id"], instruction=INSTRUCTION, evidence=pair["evidence"], claim=i["claim"])
             for pair in PAIRS for i in pair["items"]]
    random.Random(2026).shuffle(tasks)
    return tasks


def parse(lines):
    predictions = {}
    for line_no, line in enumerate(lines, 1):
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"第 {line_no} 行无法解析为 JSON") from exc
        if not isinstance(row, dict) or set(row) != {"id", "label"}:
            raise ValueError(f"第 {line_no} 行仅允许 id、label 两个字段")
        key = row["id"]
        if not isinstance(key, str) or key not in GOLD:
            raise ValueError(f"第 {line_no} 行题号无效")
        if key in predictions:
            raise ValueError(f"题号 {key} 重复")
        if row["label"] not in LABELS:
            raise ValueError(f"题号 {key} 标签无效")
        predictions[key] = row["label"]
    if set(GOLD) != set(predictions):
        raise ValueError("缺失题号 " + ", ".join(sorted(set(GOLD) - set(predictions))))
    return predictions


def evaluate(predictions):
    if set(predictions) != set(GOLD) or any(v not in LABELS for v in predictions.values()):
        raise ValueError("请提交完整答卷并使用三种合法标签")
    cm = {a: {b: 0 for b in LABELS} for a in LABELS}
    for key, actual in GOLD.items():
        cm[actual][predictions[key]] += 1
    f1 = []
    for label in LABELS:
        n_gold = sum(cm[label].values())
        n_predicted = sum(cm[other][label] for other in LABELS)
        f1.append(2 * cm[label][label] / (n_gold + n_predicted))
    misses = [k for k in GOLD if predictions[k] != GOLD[k]]
    pair_errors = [p["id"] for p in PAIRS if any(i["id"] in misses for i in p["items"])]
    return {
        "items": len(GOLD),
        "pairs": len(PAIRS),
        "accuracy": (len(GOLD) - len(misses)) / len(GOLD),
        "macro_f1": sum(f1) / len(f1),
        "pair_accuracy": (len(PAIRS) - len(pair_errors)) / len(PAIRS),
        "unsupported_commitment_rate": 1 - cm["不足"]["不足"] / sum(cm["不足"].values()),
        "confusion_gold_by_prediction": cm,
        "incorrect_ids": misses,
    }


def report(name, predictions):
    print(name)
    for k, v in evaluate(predictions).items():
        display = f"{v:.4f}" if isinstance(v, float) else json.dumps(v, ensure_ascii=False)
        print(f"  {k} = {display}")


def main():
    parser = argparse.ArgumentParser(description="TrialScope-AD 离线评测")
    parser.add_argument("predictions", nargs="?", help="UTF-8 JSONL 答卷，- 表示标准输入")
    parser.add_argument("--export", action="store_true", help="导出不含答案的 JSONL 题目")
    args = parser.parse_args()
    if args.export:
        if args.predictions:
            parser.error("导出时请勿指定答卷")
        for question in prompts():
            print(json.dumps(question, ensure_ascii=False))
    elif args.predictions:
        if args.predictions == "-":
            answers = parse(sys.stdin)
        else:
            with Path(args.predictions).open(encoding="utf-8") as fp:
                answers = parse(fp)
        report(DATA["name"] + " v" + DATA["version"], answers)
    else:
        print("固定规则自检，未调用任何模型。")
        for label in LABELS:
            report("恒选" + label, dict.fromkeys(GOLD, label))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        raise SystemExit(str(exc))
