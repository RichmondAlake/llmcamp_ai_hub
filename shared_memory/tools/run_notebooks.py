"""Run the notebooks in order and save their outputs in place.

    python tools/run_notebooks.py            # both
    python tools/run_notebooks.py 02         # only this one

Each notebook runs in the `notebooks/` folder, against real models (and, for notebook 2, the coding
harnesses signed in on this machine). After a run the script checks that no output carries this
machine's home folder, because the notebooks are published with their outputs.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import nbformat
from dotenv import load_dotenv
from nbclient import NotebookClient

MODULE = Path(__file__).resolve().parent.parent
NOTEBOOKS = MODULE / "notebooks"
# The kernel inherits this environment. A harness that signs in with a key (Claude Code needs
# ANTHROPIC_API_KEY when MemoRizz runs it) finds it here; values already set are kept.
load_dotenv(MODULE / ".env", override=False)


def run(path: Path) -> None:
    nb = nbformat.read(path, as_version=4)
    started = time.perf_counter()
    NotebookClient(nb, timeout=900, kernel_name="python3", resources={"metadata": {"path": str(NOTEBOOKS)}}).execute()
    for cell in nb.cells:                      # what a viewer needs, and nothing about this machine
        cell.metadata.pop("execution", None)
    nbformat.validate(nb)
    nbformat.write(nb, path)
    text = path.read_text()
    leaks = [word for word in (str(Path.home()), "sk-") if word in "".join(
        str(out) for cell in nb.cells if cell.cell_type == "code" for out in cell.get("outputs", []))]
    print(f"{path.name}: ran in {time.perf_counter() - started:.0f}s, {len(text) // 1024} KB"
          + (f" | CHECK THE OUTPUTS, they contain: {leaks}" if leaks else " | outputs carry no home path or key"))


def main() -> None:
    wanted = sys.argv[1:]
    for path in sorted(NOTEBOOKS.glob("0*.ipynb")):
        if not wanted or path.name[:2] in wanted:
            run(path)


if __name__ == "__main__":
    main()
