#!/usr/bin/env python3
"""Minimal self-contained reference demo of ZDEFC's three coordination operators.

Uses only the Python standard library (ast, hashlib, json, argparse) so readers
can inspect Child-Masked AST-OCC splicing, bounded BOFCQ turn-start digests,
the symmetric SHA-256 barrier with Termite's 1-shot guard, and the 12-repository
benchmark snapshot without external API keys.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import pathlib
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


def _sha12(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


class ChildMaskedASTStore:
    """Optimistic AST concurrency control with child-masked class shell hashes."""

    def __init__(self, path: str, source: str) -> None:
        self.path = path
        self.source = source

    def snapshot_slots(self) -> Dict[str, str]:
        tree = ast.parse(self.source)
        slots: Dict[str, str] = {}
        for node in tree.body:
            if isinstance(node, ast.ClassDef):
                placeholders: List[str] = []
                for item in node.body:
                    if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        key = f"{node.name}.{item.name}"
                        slots[key] = _sha12(ast.unparse(item))
                        placeholders.append(f"<CHILD:{item.name}>")
                    else:
                        placeholders.append(ast.unparse(item))
                slots[f"{node.name}.__shell__"] = _sha12("\n".join(placeholders))
            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                slots[node.name] = _sha12(ast.unparse(node))
        return slots

    def commit_method(
        self, symbol: str, read_hash: str, new_method_src: str
    ) -> Tuple[bool, Dict[str, str]]:
        live_slots = self.snapshot_slots()
        live_hash = live_slots.get(symbol, "")
        if live_hash != read_hash:
            cls_name, fn_name = symbol.split(".", 1)
            live_fn = self._extract_method(cls_name, fn_name)
            return False, {
                "status": "STALE_AST_NODE",
                "symbol": symbol,
                "expected_hash": read_hash,
                "live_hash": live_hash,
                "refresh_hint": live_fn,
            }

        cls_name, fn_name = symbol.split(".", 1)
        tree = ast.parse(self.source)
        replacement = ast.parse(new_method_src).body[0]
        for node in tree.body:
            if isinstance(node, ast.ClassDef) and node.name == cls_name:
                for idx, item in enumerate(node.body):
                    if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)) and item.name == fn_name:
                        node.body[idx] = replacement
                        break
        self.source = ast.unparse(tree) + "\n"
        updated = self.snapshot_slots()
        return True, {
            "status": "COMMITTED",
            "symbol": symbol,
            "new_hash": updated[symbol],
            "shell_hash": updated[f"{cls_name}.__shell__"],
        }

    def _extract_method(self, cls_name: str, fn_name: str) -> str:
        tree = ast.parse(self.source)
        for node in tree.body:
            if isinstance(node, ast.ClassDef) and node.name == cls_name:
                for item in node.body:
                    if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)) and item.name == fn_name:
                        return ast.unparse(item)
        return ""


def build_bofcq_digest(
    path: str,
    symbol: str,
    signature: str,
    delta_preview: str,
    caller_imports_symbol: bool = True,
) -> Dict[str, object]:
    """Construct a bounded (<= 512 token) turn-start receipt and 1-hop Ant cue."""
    digest: Dict[str, object] = {
        "partner_contract_frontier": [
            {
                "symbol": f"{path}::{symbol}",
                "status": "verified_pass",
                "signature": signature,
                "delta": delta_preview,
            }
        ],
        "partner_modified_files": [path],
        "chat_tokens": 0,
    }
    if caller_imports_symbol:
        digest["pheromone_alerts"] = [
            {"hop": 1, "tau": 0.50, "threshold": 0.40, "target": f"{path}::{symbol}"}
        ]
        digest["firefly_beacon"] = {"pulse": "1/2", "live_signature": signature}
    else:
        digest["pheromone_alerts"] = []
    return digest


@dataclass
class SymmetricBarrier:
    """Zero-token symmetric barrier with SHA-256 memoization and 1-shot Termite guard."""

    frozen_tests: List[str] = field(default_factory=list)
    repair_issued: bool = False
    memoized_trees: Dict[str, bool] = field(default_factory=dict)

    def submit_first(self, agent_id: str, passing_test_ids: List[str]) -> Dict[str, object]:
        self.frozen_tests = list(passing_test_ids)
        return {
            "agent": agent_id,
            "deferred_barrier": True,
            "wait_tokens_per_turn": 0,
            "termite_mold_armed": self.frozen_tests,
        }

    def submit_second(self, tree_source: str, joint_tests_ok: bool, failed_test: Optional[str] = None) -> Dict[str, object]:
        tree_sha = _sha12(tree_source)
        if tree_sha in self.memoized_trees and self.memoized_trees[tree_sha]:
            return {"status": "SEALED", "tree_sha256": tree_sha, "cache_hit_sec": 0.0}

        if not joint_tests_ok and not self.repair_issued:
            self.repair_issued = True
            return {
                "status": "TERMITE_REPAIR_PROMPT",
                "failed_partner_test": failed_test,
                "max_repairs": 1,
            }

        self.memoized_trees[tree_sha] = joint_tests_ok
        return {
            "status": "SEALED" if joint_tests_ok else "SEALED_WITH_WARNING",
            "identical_snapshot": True,
            "tree_sha256": tree_sha,
            "post_barrier_conflicts": 0,
        }


SAMPLE_TIKTOKEN = """class Encoding:
    def encode(self, text: str) -> list[int]:
        return self._bpe(text)

    def decode_batch(self, batch: list[list[int]]) -> list[str]:
        return [self.decode(x) for x in batch]
"""


def demo_splice(same_method: bool) -> None:
    store = ChildMaskedASTStore("tiktoken/core.py", SAMPLE_TIKTOKEN)
    c0 = store.snapshot_slots()
    print("Initial child-masked slots:", json.dumps(c0, indent=2))

    ok_a, receipt_a = store.commit_method(
        "Encoding.encode",
        c0["Encoding.encode"],
        "def encode(self, text: str) -> list[int]:\n"
        "    if self._use_transformers:\n"
        "        return self._encode_tr(text)\n"
        "    return self._bpe(text)\n",
    )
    print("\nAgent A commit receipt:", json.dumps(receipt_a, indent=2))

    if same_method:
        ok_b, receipt_b = store.commit_method(
            "Encoding.encode",
            c0["Encoding.encode"],
            "def encode(self, text: str) -> list[int]:\n    return self._fast_bpe(text)\n",
        )
        print("\nAgent B same-method collision receipt (local refresh_hint):")
        print(json.dumps(receipt_b, indent=2))
    else:
        ok_b, receipt_b = store.commit_method(
            "Encoding.decode_batch",
            c0["Encoding.decode_batch"],
            "def decode_batch(self, batch: list[list[int]]) -> list[str]:\n"
            "    if len(batch) >= 8:\n"
            "        return self._decode_parallel(batch)\n"
            "    return [self.decode(x) for x in batch]\n",
        )
        assert ok_a and ok_b
        print("\nAgent B sibling commit receipt:", json.dumps(receipt_b, indent=2))
        print("\nSpliced repository AST (0 locks, 0 conflicts):\n" + store.source.rstrip())


def demo_bofcq() -> None:
    digest = build_bofcq_digest(
        path="format.py",
        symbol="format_row:FunctionDef",
        signature='def format_row(items: list[str], *, delimiter: str = ",") -> str',
        delta_preview='+ def format_row(items: list[str], *, delimiter: str = ",") -> str:',
        caller_imports_symbol=True,
    )
    print(json.dumps(digest, indent=2))


def demo_barrier() -> None:
    barrier = SymmetricBarrier()
    print("Step 1 (Agent A early submit):", json.dumps(barrier.submit_first("agent_a", ["test_free_shipping_over_50"]), indent=2))
    print(
        "\nStep 2 (Agent B introduces $5 coupon regression):",
        json.dumps(barrier.submit_second("shipping_fee(cart.total)", False, "test_free_shipping_over_50"), indent=2),
    )
    print(
        "\nStep 3 (Agent B applies 1-shot subtotal repair):",
        json.dumps(barrier.submit_second("shipping_fee(cart.subtotal)", True), indent=2),
    )


def demo_benchmark(repo: Optional[str]) -> None:
    root = pathlib.Path(__file__).resolve().parents[1]
    data = json.loads((root / "data" / "figure_data.json").read_text(encoding="utf-8"))
    if repo:
        matches = [r for r in data["repos"] if r["repo"] == repo]
        if not matches:
            raise SystemExit(f"Unknown repository '{repo}'. Valid: {[r['repo'] for r in data['repos']]}")
        print(json.dumps(matches[0], indent=2))
    else:
        print(json.dumps(data["summary"], indent=2))


def main() -> None:
    parser = argparse.ArgumentParser(description="ZDEFC minimal protocol walkthrough & benchmark query CLI")
    parser.add_argument("--mode", choices=["splice", "bofcq", "barrier", "benchmark"], default="splice")
    parser.add_argument("--same-method", action="store_true", help="Trigger same-method stale write and local refresh_hint")
    parser.add_argument("--repo", type=str, default=None, help="Repository name for --mode benchmark (e.g., jinja, tiktoken)")
    args = parser.parse_args()

    if args.mode == "splice":
        demo_splice(args.same_method)
    elif args.mode == "bofcq":
        demo_bofcq()
    elif args.mode == "barrier":
        demo_barrier()
    else:
        demo_benchmark(args.repo)


if __name__ == "__main__":
    main()
