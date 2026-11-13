"""Double-click launcher (runs without a console window via pythonw).

Uses the project's .venv automatically, and shows a message box instead of failing silently when the
required packages are missing (a .pyw has no console, so errors would otherwise be invisible).
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
VENV = os.path.join(HERE, ".venv")
VENV_PYTHONW = os.path.join(VENV, "Scripts", "pythonw.exe")


def message(text: str) -> None:
    try:
        import ctypes
        ctypes.windll.user32.MessageBoxW(None, text, "ScanProcessor", 0x10)  # MB_ICONERROR
    except Exception:
        print(text, file=sys.stderr)


# Started by some other Python (e.g. double-click / py launcher)? Re-launch with the project's venv.
if os.path.exists(VENV_PYTHONW) and os.path.normcase(os.path.abspath(sys.prefix)) != os.path.normcase(VENV):
    subprocess.Popen([VENV_PYTHONW, os.path.abspath(__file__), *sys.argv[1:]], cwd=HERE)
    sys.exit(0)

sys.path.insert(0, HERE)
try:
    from scanproc.app import main
except ImportError as ex:
    message(f"ScanProcessor can't start: {ex}.\n\n"
            "Install its packages once, from the ScanProcessor folder:\n"
            "    py -3 -m venv .venv\n"
            "    .venv\\Scripts\\python.exe -m pip install -r requirements.txt\n\n"
            "Then double-click ScanProcessor.pyw again.")
    sys.exit(1)

main()
