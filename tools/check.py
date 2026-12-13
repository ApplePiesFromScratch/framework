"""check: run every folder's own check and compare what it prints with the recorded verdict. The run fails if any
verdict changes. --plant flips one recorded verdict, and the run must
then fail. Lean is needed for the one-file Lean check; without it that line says skip."""
import os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKS = [
    # name, folder, command, pattern that must appear, note
    ("carriers: library", "carriers", "python3 library_verify.py", r"verdict PASS/STIPULATED", ""),
    ("carriers: numbers gate", "carriers", "python3 tests/gate.py", r"gate: PASS", "README and CATALOG state the data's counts"),
    ("carriers: numbers gate plant", "carriers", "python3 tests/gate.py --plant; test $? -eq 1 && echo PLANT_CAUGHT", r"PLANT_CAUGHT", ""),
    ("carriers: eastern section = logic/eastern", ".", "python3 tools/import_eastern.py --check", r"identical to logic/eastern", "generated, so the two cannot drift"),
    ("carriers: eastern import plant", ".", "python3 tools/import_eastern.py --check --plant; test $? -eq 1 && echo PLANT_CAUGHT", r"PLANT_CAUGHT", ""),
    ("carriers: kernel copy in sync", ".", "python3 tools/sync_check.py", r"sync: identical", ""),
    ("carriers: sync plant", ".", "python3 tools/sync_check.py --plant; test $? -eq 1 && echo PLANT_CAUGHT", r"PLANT_CAUGHT", ""),
    ("carriers: one-file Lean", "carriers/lean", "lean PropagationLogic.lean", r"(does not depend on any axioms[\s\S]*){14}", "needs Lean 4.36"),
    ("kernel: verify", "kernel", "python3 verify.py", r"MEGA GATE PASSED", ""),
    ("kernel: PROCESS.py", "kernel", "python3 pl/PROCESS.py", r"verdict PASS", ""),
    ("kernel: opengine", "kernel", "python3 opengine/verify_all.py", r"VERIFY_ALL PASS", ""),
    ("kernel: carriersets (working copy)", "kernel/carriersets", "python3 library_verify.py", r"verdict PASS/STIPULATED", ""),
    ("kernel: modal", "kernel", "python3 -m modal.verify", r"ALL PASS", ""),
    ("kernel: modal slash", "kernel", "python3 -m modal.slash", r"ALL PASS", ""),
    ("workbook: gate", "workbook", "python3 tests/run.py", r"GATE PASSED", ""),
    ("workbook: planted fault", "workbook", "WB_PLANT=not_identity python3 workbook_verified.py", r"8/24 checks passed|16/24 checks passed", "NOT as the identity must fail the Liar checks"),
    ("logic: modus", "logic/modus", "python3 tests/run.py", r"vacuity canary: degenerate carriers distinguishable : yes", ""),
    ("logic: eastern", "logic/eastern", "python3 tests/run.py", r"PASS/STIPULATED \(syāt\)", ""),
    ("arithmetic: closure", "arithmetic/closure", "python3 tests/run.py", r"BUILD PASSED", ""),
    ("arithmetic: origin", "arithmetic/origin", "python3 tests/run.py", r"BUILD PASSED", ""),
    ("arithmetic: peano", "arithmetic/peano/peano", "python3 selftest.py", r"SELF-TEST GREEN", ""),
    ("history: dras-calculus", "history/dras-calculus", "python3 tests/run.py", r"BUILD PASSED", "historical; see HISTORY_NOTE.md"),
    ("teaching: lessons", "teaching/lessons", "python3 tests/run.py", r"BUILD PASSED", ""),
    ("teaching: student", "teaching/student", "python3 tests/run.py", r"REPO VERDICT\s+: PASS / STIPULATED", ""),
    ("tools: idlint (agreeing outputs are not one method)", ".", "python3 tools/idlint.py", r"idlint: PASS", "rigor RIGOR.md rule 10"),
    ("tools: idlint plants", ".", "python3 tools/idlint.py --plant && printf 'The sweep is known else''where as backpropagation.\\n' > /tmp/_id_plant.md && ! python3 tools/idlint.py /tmp/_id_plant.md > /dev/null && echo PLANT_CAUGHT", r"PLANT_CAUGHT", ""),
    ("tools: idlint pinned to its recorded version", ".", "python3 tools/idlint_pin.py && python3 tools/idlint_pin.py --plant", r"idlint pin plant \(an unrecorded edit\): caught", "rigor RIGOR.md rule 11"),
    ("tools: shlint (checks a set -e gate cannot see)", ".", "python3 tools/shlint.py && python3 tools/shlint.py --plant", r"shlint plants: 5 of 5 flagged; safe lines: 8 of 8 pass", "rigor RIGOR.md rule 3"),
]

def main(plant=False):
    bad = 0
    for k, (name, folder, cmd, pat, note) in enumerate(CHECKS):
        if plant and k != 9:
            continue                                  # the planted run only needs the check it flips
        if plant and k == 9:
            pat = r"verdict FAIL"
        if cmd.startswith("lean ") and not shutil.which("lean"):
            print("  skip  %-36s (lean not installed)" % name); continue
        p = subprocess.run(cmd, shell=True, cwd=os.path.join(ROOT, folder), capture_output=True, text=True, timeout=900)
        out = p.stdout + p.stderr
        ok = re.search(pat, out) is not None
        bad += not ok
        print("  %-4s  %-36s %s" % ("ok" if ok else "FAIL", name, note))
        if not ok:
            print("        expected /%s/; last lines:\n        %s" % (pat, "\n        ".join(out.strip().splitlines()[-3:])))
    print("framework check:", "every verdict as recorded" if not bad else "%d verdict(s) changed" % bad)
    return bad

if __name__ == "__main__":
    sys.exit(1 if main("--plant" in sys.argv) else 0)
