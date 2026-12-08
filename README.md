# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Vins1206/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Vins1206/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A small program that writes out a reusable prompt formula: the text a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in a single pass.

The formula sets the agent's role (senior TypeScript staff engineer), names non-negotiable constraints (strict typing, no `any`, no escape hatches, no untyped `catch`), requires explicit error handling and tests, forces a build + lint + test verification loop with proof before calling the app shipped, and stays reusable across projects through `[APP]`, `[GOAL]`, `[USER]`, `[STACK]`, `[INPUTS]` and `[OUTPUTS]` placeholders plus QUICK / STRICT variants.

## How to run

```sh
python3 main.py
```

It writes the formula (961 characters) to `/output/entry.txt`. Pure Python standard library, no dependencies, no network.

## make.fun

Entry for the [One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) bounty on make.fun.
