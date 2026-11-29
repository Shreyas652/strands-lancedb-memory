"""Demonstrate local memory surviving two separate Python processes.

Run ``seed`` and ``recall`` as separate commands against the same directory.
The model is an offline stub: this proves storage and prompt injection, not
language-model answer quality.
"""

from __future__ import annotations

import argparse
import asyncio
import copy
from pathlib import Path
from typing import Any

from strands import Agent
from strands.memory import MemoryManager
from strands.models import Model

from strands_lancedb_memory import LanceDBMemoryStore


class InspectingModel(Model):
    """Capture the prompt that a real model would receive."""

    def __init__(self) -> None:
        self.seen: list[Any] = []

    def update_config(self, **model_config: Any) -> None:
        del model_config

    def get_config(self) -> dict[str, str]:
        return {"model_id": "offline-memory-inspection"}

    async def structured_output(self, *args: Any, **kwargs: Any):
        del args, kwargs
        if False:
            yield {}

    async def stream(
        self,
        messages: Any,
        tool_specs: Any = None,
        system_prompt: Any = None,
        **kwargs: Any,
    ):
        del tool_specs, system_prompt, kwargs
        self.seen.append(copy.deepcopy(messages))
        yield {"messageStart": {"role": "assistant"}}
        yield {"contentBlockStart": {"start": {}}}
        yield {
            "contentBlockDelta": {
                "delta": {"text": "Offline model received the prompt."}
            }
        }
        yield {"contentBlockStop": {}}
        yield {"messageStop": {"stopReason": "end_turn"}}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("session", choices=("seed", "recall"))
    parser.add_argument(
        "--db", type=Path, required=True, help="Persistent local LanceDB directory"
    )
    parser.add_argument("--tenant", required=True, help="Stable demo tenant ID")
    parser.add_argument("--fact", help="Fact to save in the seed session")
    parser.add_argument("--query", help="Question to ask in the recall session")
    args = parser.parse_args()

    if args.session == "seed":
        if not args.fact or not args.fact.strip():
            parser.error("seed requires a nonempty --fact")
        store = LanceDBMemoryStore(uri=args.db, tenant_id=args.tenant)
        entry_id = asyncio.run(store.add(args.fact))
        print(f"Saved fact for tenant {args.tenant}; entry ID: {entry_id}")
        print(
            "Exit this process, then run the recall command with the same --db and --tenant."
        )
        return

    if not args.query or not args.query.strip():
        parser.error("recall requires a nonempty --query")
    store = LanceDBMemoryStore(uri=args.db, tenant_id=args.tenant, writable=False)
    matches = asyncio.run(store.search(args.query))
    if not matches:
        raise SystemExit("No relevant memory found for this tenant and query.")

    model = InspectingModel()
    agent = Agent(
        model=model,
        callback_handler=None,
        memory_manager=MemoryManager(stores=[store]),
    )
    agent(args.query)
    injected = [
        block["text"]
        for turn in model.seen[-1]
        for block in turn.get("content", [])
        if isinstance(block, dict) and "<memory>" in block.get("text", "")
    ]
    if not injected or not any(
        match.content in text for match in matches for text in injected
    ):
        raise SystemExit(
            "Memory search worked, but Agent prompt injection was not observed."
        )
    print(f"Reopened {len(matches)} matching memory item(s) for tenant {args.tenant}.")
    print("The Agent's model prompt contained the persisted memory:")
    print(injected[0])
    print("The offline stub does not evaluate answer quality.")


if __name__ == "__main__":
    main()
