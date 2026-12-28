#from ntpath import exists
from pathlib import Path
#import tempfile as tmp
import subprocess as sbp
import os
from rich.console import Console

cns = Console()

cmd = ["tp", "--icon"]

# with tmp.NamedTemporaryFile(mode="w+", delete=False, suffix=".txt") as temp_file:
#     sbp.run(["tp", "--icon"], stdout=temp_file, text=True, check=True)
#     temp_path = temp_file.name

# try:
#     # Pass the temp file path to your next command
#     sbp.run(["your_next_command", temp_path], check=True)
# finally:
#     # Clean up the temp file when done
#     os.remove(temp_path)
# file is in spam-detector/automation/flowIt.py

ROOT = Path(__file__).resolve().parent.parent
FILE_PATH = ROOT / "flowchart.txt"

try:
    result = sbp.run(
        cmd,
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
        env={**os.environ, "PYTHONUTF8": "1"},
    )
    new = result.stdout

    old = FILE_PATH.read_text(encoding="utf-8") if FILE_PATH.exists() else None

    if new == old:
        cns.print("[yellow]No changes, flowchart.txt left untouched.[/yellow]")
    else:
        FILE_PATH.write_text(new, encoding="utf-8")
        cns.print(f"[green]Updated {FILE_PATH.name} with new structure.[/green]")

except sbp.CalledProcessError as e:
    cns.print(f"[red]tp failed with exit code {e.returncode}.[/red]\n{e.stderr}")
except FileNotFoundError as e:
    cns.print(f"[red]Command 'tp' is not installed in the virtual environment.\n{e}[/red]")
finally:
    ... 
