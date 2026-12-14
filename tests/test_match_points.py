from pathlib import Path
import unittest

from test_contract import run_source


class MatchPointsTests(unittest.TestCase):
    def check_score(self, home, away, expected):
        # The documented inputs are the first two set instructions in the .asm.
        path = Path(__file__).resolve().parents[1] / "examples" / "match_points.asm"
        source = path.read_text(encoding="utf-8")
        lines = source.splitlines()
        for index, line in enumerate(lines):
            if line.startswith("set $t0,"):
                lines[index] = f"set $t0, {home}"
            elif line.startswith("set $t1,"):
                lines[index] = f"set $t1, {away}"
        result = run_source("\n".join(lines))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, f"{expected}\n")

    def test_home_win(self):
        self.check_score(3, 1, 3)

    def test_home_loss(self):
        self.check_score(1, 3, 0)

    def test_score_draw(self):
        self.check_score(2, 2, 1)

    def test_goalless_draw(self):
        self.check_score(0, 0, 1)

    def test_away_clean_sheet(self):
        self.check_score(0, 4, 0)

    def test_home_clean_sheet(self):
        self.check_score(4, 0, 3)
