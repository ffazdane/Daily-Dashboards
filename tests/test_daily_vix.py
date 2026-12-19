import datetime
import os
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import briefing

DateTime = datetime.datetime


class DailyVixTests(unittest.TestCase):
    def generate(self, report_day, sessions, cboe_rows=None):
        class ReportClock(DateTime):
            @classmethod
            def now(cls, tz=None):
                return cls.fromisoformat(f"{report_day}T09:00:00").replace(tzinfo=tz)

        def cboe_download(command, **kwargs):
            self.assertEqual(command[-1], briefing.VIX_CSV)
            if cboe_rows is None:
                raise subprocess.CalledProcessError(22, command)
            return "DATE,OPEN,HIGH,LOW,CLOSE\n" + cboe_rows

        quotes = [(datetime.date.fromisoformat(day), 100 + n)
                  for n, day in enumerate(sessions)]
        with tempfile.TemporaryDirectory() as workdir:
            for name in ("index.html", "assets/fazdane-logo.svg",
                         "reports/2026-11-01.html", "reports/2026-11-02.html"):
                target = Path(workdir, name)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / name, target)

            old_cwd = Path.cwd()
            try:
                os.chdir(workdir)
                with (patch("datetime.datetime", ReportClock),
                      patch.object(briefing, "quote", return_value=quotes),
                      patch.object(briefing, "calendar", return_value=""),
                      patch.object(briefing, "releases", return_value=""),
                      patch("subprocess.run", return_value=subprocess.CompletedProcess([], 1, "")),
                      patch("subprocess.check_output", side_effect=cboe_download)):
                    runpy.run_path(str(ROOT / "scripts/daily.py"), run_name="__main__")
                return Path(f"reports/FazDane_Daily_Market_Dashboard_{report_day}.html").read_text()
            finally:
                os.chdir(old_cwd)

    friday_sessions = ("2026-12-11", "2026-12-14", "2026-12-15",
                       "2026-12-16", "2026-12-17", "2026-12-18")

    def test_saturday_matches_friday_close(self):
        html = self.generate("2026-12-19", self.friday_sessions,
                             "12/17/2026,20,21,19,20.38\n12/18/2026,21,22,16,17.39\n")
        self.assertIn("Cboe VIX closed at 17.39 on 2026-12-18", html)
        self.assertIn("Source-verified · 2026-12-18", html)
        self.assertIn(briefing.VIX_SOURCE, html)
        self.assertIn("RISK-ON · CONSTRUCTIVE", html)

    def test_stale_or_future_vix_does_not_score(self):
        html = self.generate("2026-12-19", self.friday_sessions,
                             "12/17/2026,20,21,19,20.38\n12/21/2026,20,21,19,19.00\n")
        self.assertIn("No verified Cboe VIX close for the SPY session on 2026-12-18.", html)
        self.assertIn('<strong>N/V</strong><small>REGIME / 100</small>', html)
        self.assertNotIn("Source-verified · 2026-12-17", html)

    def test_early_close_before_holiday_is_a_valid_session(self):
        sessions = ("2026-12-17", "2026-12-18", "2026-12-21",
                    "2026-12-22", "2026-12-23", "2026-12-24")
        html = self.generate("2026-12-26", sessions, "12/24/2026,18,19,17,18.25\n")
        self.assertIn("Cboe VIX closed at 18.25 on 2026-12-24", html)

    def test_invalid_close_or_download_failure_does_not_score(self):
        for rows in ("12/18/2026,21,22,16,NaN\n", None):
            with self.subTest(rows=rows):
                html = self.generate("2026-12-19", self.friday_sessions, rows)
                self.assertIn("No verified Cboe VIX close for the SPY session on 2026-12-18.", html)
                self.assertIn('<strong>N/V</strong><small>REGIME / 100</small>', html)


if __name__ == "__main__":
    unittest.main()
