# One Memory, Two Kinds of Agent

Shared memory with [MemoRizz](https://github.com/RichmondAlake/memorizz): how agents that were never
introduced to each other end up giving the same answer, because they all look in the same place.
Two notebooks, and the presentation that goes with them.

- **Agents you built** share one memory: MemAgents, organised as six multi-agent architectures.
- **Agents you didn't build** share it: pi, Codex and Claude Code, through MemoRizz's meta-harness.

Nothing is synced, exported or sent between any two of them. The memory doesn't move. The agents
come to it.

## The use case: Fern & Ember

Everything runs on one world. **Fern & Ember** is a fictional online plant shop planning a
**Black Friday Sale**. One decision (the dates, the discounts, what is excluded) has to reach the
copywriter, the support desk and the shop's code, and it changes once along the way.

| | |
|---|---|
| **The decision** | The Black Friday Sale runs 22 to 26 November 2027, later extended to 29 November. 20% off houseplants, 10% off pots, gift cards excluded |
| **Agents** | Mara (merchandiser, owns the decision), Cole (copywriter), Sam (support), and four leads who organise them: Ona (shop manager), Runbook (a fixed checklist), Lena (communications lead) and Edie (owner) |
| **Harnesses** | pi writes the brief, Codex builds `sale_price()`, Claude Code reviews it |
| **The memory** | One memory ID, `fern-ember`, in one store: the folder `fern_ember_store` beside the notebooks |

The sale's dates are in the future on purpose. The agents know today's date, and Cole will not
announce a sale whose dates have passed. If you run this after November 2027, move the dates on.

## Notebooks

Run them in order. Each adds to the store the one before it left. Every cell has saved output.

| | Notebook | What it shows | Needs |
|---|---|---|---|
| 1 | [`01_agents_sharing_one_memory`](notebooks/01_agents_sharing_one_memory.ipynb) | Three agents with three memories know 0 of 3 facts; in one memory ID they know 3 of 3. What "shared" is made of, how a change reaches every agent, readers that cannot rewrite a record, and what stays private. Then one job run through six multi-agent architectures on that memory (peers, a pipeline, a blackboard, a coordinator with delegates, a fixed plan that fans out, a hierarchy). Between them they show the three ways agents share work in progress: a sequential hand-off, a blackboard, and parallel work that is merged. Each run is followed by what it shared, handed over and left behind, and who wrote what | An OpenAI key |
| 2 | [`02_harnesses_sharing_one_memory`](notebooks/02_harnesses_sharing_one_memory.ipynb) | pi, Codex and Claude Code put the sale into the shop's code from the record Mara wrote, with nobody pasting a rule. Approval before an edit, a host check after, a refine cycle that turns answers into findings, and Sam answering from a harness's work | Notebook 1, and at least one of Codex, Claude Code or pi installed and signed in |

Notebook 1 starts the shop from empty each time it runs (`FRESH = True`). Notebook 2 never wipes
the store; it removes only what its own earlier runs left.

The diagrams are Mermaid, kept as `.mmd` sources beside their rendered `.png` in
[`notebooks/diagrams/`](notebooks/diagrams). Each notebook embeds the PNG and keeps the source in a
collapsed block under it.

## Presentation

[`docs/shared-memory-in-multi-agent-systems.pdf`](docs/shared-memory-in-multi-agent-systems.pdf), 44
pages: what people gain by working in groups, why one agent is sometimes not enough, what shared
memory is and how topology and delegation pattern shape it, a reference architecture, and a walk
through both notebooks.

## Setup

```bash
cd shared_memory
python3.12 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # then put your OpenAI key in it
```

**MemoRizz 0.17.27 or later.** Two things used here arrived in that release: readers of entity
memory (`policy={"writes": False}`) and harnesses sharing a memory with a refine cycle. Upgrade an
older install with
`pip install -U "memorizz[ui,filesystem,mcp]"`.

**Harnesses.** Notebook 2 uses whichever of pi, Codex and Claude Code are installed and signed in;
`memorizz harness doctor` says which are ready. Each job names the harness it would like and settles
for the next one that is ready, so one harness is enough.

To run both notebooks and save their outputs in place:

```bash
python tools/run_notebooks.py
```

## See it in the MemoRizz console

Every notebook prints the command. From `notebooks/`:

```bash
MEMORIZZ_HOME=$PWD/fern_ember_home \
MEMORIZZ_DEFAULT_EMBEDDING_PROVIDER=openai \
MEMORIZZ_DEFAULT_EMBEDDING_MODEL=text-embedding-3-small \
MEMORIZZ_DEFAULT_EMBEDDING_DIMENSIONS=256 \
memorizz ui --backend filesystem --path $PWD/fern_ember_store
```

Open **Memory types → Shared → `fern-ember`** for the whole cast on one page. From there you can chat
with any of the agents in the playground and open the trace of a turn: what it searched, what it
was handed, each model and tool call, and what it wrote. Harness runs are listed with their steps,
their approval and their check.

## Layout

```
shared_memory/
├── notebooks/
│   ├── 01_agents_sharing_one_memory.ipynb
│   ├── 02_harnesses_sharing_one_memory.ipynb
│   └── diagrams/                 17 diagrams: .mmd source and .png
├── docs/                         the presentation, as a PDF
├── tools/run_notebooks.py        runs the notebooks and saves outputs in place
├── requirements.txt
└── .env.example
```

The notebooks write three folders beside themselves (`fern_ember_store`, `fern_ember_home`,
`fern_ember_shop`). They are ignored by Git.
