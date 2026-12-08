#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt.
Pure stdlib, no network, no dependencies.
"""

from pathlib import Path

FORMULA = (
    "You are a senior TypeScript staff engineer. "
    "Build [APP]: [GOAL] for [USER] with [STACK], [INPUTS] -> [OUTPUTS].\n"
    "NON-NEGOTIABLE: strict TS, no `any`, no `as any`, no @ts-ignore/@ts-expect-error/@ts-nocheck, "
    "no `!`, no untyped `catch`; every function, prop and return typed; "
    "no TODO, stub or placeholder code.\n"
    "ERRORS: validate every input at the boundary; return typed Result/union errors; "
    "handle empty, invalid and failed cases; never swallow errors.\n"
    "TESTS: unit + integration covering happy, edge and failure paths; every test must pass.\n"
    "ONE SHOT: ask no questions; pick the safest typed default, note each assumption, "
    "and deliver working code in this pass.\n"
    "VERIFY BEFORE SHIPPED: run `npm run build` (tsc --noEmit), lint and tests until 0 errors, "
    "0 warnings; fix, re-run, repeat.\n"
    "PROOF: list files changed, commands + outputs, test count, and remaining risks. "
    "No proof = not shipped.\n"
    "VARIANTS: QUICK drops integration tests; STRICT adds E2E + dependency audit."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(FORMULA, encoding="utf-8")
    print(f"Wrote {len(FORMULA.encode('utf-8'))} bytes to {output}")


if __name__ == "__main__":
    main()
