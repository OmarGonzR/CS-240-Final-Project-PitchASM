"""Run both final demonstrations and compare MARS LE output with its prediction."""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent


def demo(name, description, stdin, expected):
    command = ["java", "-jar", "PitchASM.jar", f"examples/{name}.asm"]
    print("$ " + " ".join(command))
    print("Input:", description)
    print("Expected stdout:", expected.strip())
    result = subprocess.run(command, cwd=ROOT, input=stdin, text=True,
                            capture_output=True, timeout=15)
    print("Actual stdout:", result.stdout.strip())
    print("Exit code:", result.returncode)
    if result.returncode or result.stdout != expected:
        raise SystemExit(result.stderr.strip() or "Unexpected standard output")
    print("Result: PASS\n")


if __name__ == "__main__":
    demo("shootout", "1, 0, 1, 1, 0 (one kick per line)", "1\n0\n1\n1\n0\n", "3\n")
    demo("match_points", "home 2, away 2 (set in source)", "", "1\n")
