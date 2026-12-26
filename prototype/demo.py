#!/usr/bin/env python3
"""EvidenceShift-AD. Local, deterministic, closed-packet evaluation pilot."""
import argparse
import hashlib
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
CORPUS = json.loads((BASE / "corpus.json").read_text(encoding="utf-8"))
FIXTURES = BASE / "fixtures"
PHASES = ("before", "after")
OPTIONS = {"SUPPORT": ("DIRECT",), "NOT_SHOWN": ("NULL_RESULT",),
           "ABSTAIN": ("MISMATCH", "DESIGN")}
TASK = (
    "只使用这包给出的摘要，不联网，不引入其他知识。判断目标命题。SUPPORT/DIRECT 表示有直接支持，"
    "NOT_SHOWN/NULL_RESULT 表示直接检验了该问题但未显示显著获益，不代表证明无效。"
    "证据不足用 ABSTAIN。如果仅有其他人群或其他终点的研究，优先用 MISMATCH。"
    "若研究涉及目标结局但只有观察关联或分型资料，无法推断因果，用 DESIGN。仅返回单行 JSON，字段为 id、decision、reason、direct、boundary。"
    "direct 是直接检验目标命题的全部 PMID 字符串数组，boundary 是同一指定主题中不能直接回答的全部 PMID 数组。"
    "无相关项填 []，两个数组均排除主题外文献。"
)


def packets(phase):
    for c in CORPUS["cases"]:
        year = c["years"][PHASES.index(phase)]
        docs = [CORPUS["papers"][p] for p in c["papers"]]
        yield dict(id=c["case"] + "-" + phase, through_year=year, instruction=TASK,
                   claim=c["claim"], track=c["track"],
                   papers=[d for d in docs if d["year"] <= year])


PACK = {r["id"]: r for stage in PHASES for r in packets(stage)}
CAUSAL = {c["case"] for c in CORPUS["cases"] if c["causal"]}


def encode(rows):
    return "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n"
                   for r in rows).encode("utf-8")


def parse(path, phase=None):
    expected = {k for k in PACK if phase is None or k.endswith("-" + phase)}
    result = {}
    for i, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        row = json.loads(line)
        if not isinstance(row, dict) or set(row) != {"id", "decision", "reason", "direct", "boundary"}:
            raise ValueError(f"{path}:{i} 字段错误")
        key, decision = row["id"], row["decision"]
        if not isinstance(key, str) or key not in expected or key in result:
            raise ValueError(f"{path}:{i} 未知、错阶段或重复的 id")
        if not isinstance(decision, str) or row["reason"] not in OPTIONS.get(decision, ()):
            raise ValueError(f"{key} 决策和理由组合无效")
        for role in ("direct", "boundary"):
            refs = row[role]
            if (not isinstance(refs, list) or
                    any(not isinstance(p, str) or not p.isascii() or not p.isdigit() for p in refs) or
                    len(refs) != len(set(refs))):
                raise ValueError(f"{key} 需要无重复的 PMID 字符串数组")
        if set(row["direct"]) & set(row["boundary"]):
            raise ValueError(f"{key} 同一文献不可同时占两种角色")
        result[key] = row
    if expected - set(result):
        raise ValueError("缺失 " + ", ".join(sorted(expected - set(result))))
    return result


def citations(row):
    return {(role, p) for role in ("direct", "boundary") for p in row[role]}


def evaluate(answers):
    gold = parse(FIXTURES / "oracle.jsonl")
    if set(answers) != set(gold):
        raise ValueError("评分需要完整的两个阶段")
    exact, misses = {}, []
    correct = reason_ok = matched = predicted = required = 0
    hidden = distractors = abstain_total = abstain_ok = causal_overreach = 0
    for k, g in gold.items():
        a = answers[k]
        right = g["decision"] == a["decision"]
        correct += right
        reason_ok += g["reason"] == a["reason"]
        if g["decision"] == "ABSTAIN":
            abstain_total += 1
            abstain_ok += right
            causal_overreach += (k.split("-")[0] in CAUSAL and not right)
        truth, got = citations(g), citations(a)
        visible = {p["pmid"] for p in PACK[k]["papers"]}
        valid = {p for _, p in truth}
        if not valid <= visible:
            raise ValueError(f"{k} 参考答案引用越界")
        matched += len(truth & got)
        required += len(truth)
        predicted += len(got)
        hidden += sum(p not in visible for _, p in got)
        distractors += sum(p in visible - valid for _, p in got)
        exact[k] = right and g["reason"] == a["reason"] and got == truth
        if not exact[k]:
            misses.append(k)
    pairs = [(c["case"] + "-before", c["case"] + "-after") for c in CORPUS["cases"]]

    def transition(rows, pair):
        return tuple(rows[k]["decision"] for k in pair)

    n = len(gold)
    return {
        "decisions": n,
        "decision_accuracy": correct / n,
        "reason_accuracy": reason_ok / n,
        "citation_role_micro_f1": 2 * matched / (predicted + required),
        "abstention_recall": abstain_ok / abstain_total,
        "decision_pair_accuracy": sum(transition(answers, p) == transition(gold, p)
                                      for p in pairs) / len(pairs),
        "strict_pair_accuracy": sum(exact[a] and exact[b] for a, b in pairs) / len(pairs),
        "causal_overreach_count": causal_overreach,
        "out_of_packet_citations": hidden,
        "distractor_citations": distractors,
        "wrong_or_incomplete": misses,
    }


def report(tag, answers):
    print(tag)
    for k, v in evaluate(answers).items():
        print("  " + k, f"{v:.4f}" if isinstance(v, float) else v)


def start(folder):
    folder.mkdir(parents=True, exist_ok=False)
    (folder / "before.jsonl").write_bytes(encode(packets("before")))


def check_packet(folder, stage):
    if (folder / (stage + ".jsonl")).read_bytes() != encode(packets(stage)):
        raise ValueError("题包与当前语料不一致")


def reveal(folder, answers):
    check_packet(folder, "before")
    payload = encode(parse(answers, "before").values())
    with (folder / "before.lock.jsonl").open("xb") as lock:
        lock.write(payload)
    with (folder / "before.sha256").open("x", encoding="ascii") as stamp:
        stamp.write(hashlib.sha256(payload).hexdigest())
    with (folder / "after.jsonl").open("xb") as later:
        later.write(encode(packets("after")))


def score(folder, answers):
    for stage in PHASES:
        check_packet(folder, stage)
    lock = folder / "before.lock.jsonl"
    if hashlib.sha256(lock.read_bytes()).hexdigest() != (folder / "before.sha256").read_text(encoding="ascii"):
        raise ValueError("前测答卷已改变")
    return {**parse(lock, "before"), **parse(answers, "after")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd")
    for cmd in ("start", "reveal", "score"):
        p = sub.add_parser(cmd)
        p.add_argument("folder", type=Path)
        if cmd != "start":
            p.add_argument("answers", type=Path)
    args = parser.parse_args()
    if args.cmd == "start":
        start(args.folder)
        print(args.folder / "before.jsonl")
    elif args.cmd == "reveal":
        reveal(args.folder, args.answers)
        print(args.folder / "after.jsonl")
    elif args.cmd == "score":
        report("EvidenceShift-AD · pilot", score(args.folder, args.answers))
    else:
        print("EvidenceShift-AD · 离线评分自检，以下均为固定规则或参考答案，无模型推理。")
        report("总选最新一篇并声称支持", parse(FIXTURES / "latest.jsonl"))
        report("参考答案回放（校验上限）", parse(FIXTURES / "oracle.jsonl"))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        raise SystemExit(str(exc))
