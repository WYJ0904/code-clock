import runpy
import unittest
from datetime import datetime
from pathlib import Path
from unittest.mock import patch


class ClockTest(unittest.TestCase):
    @patch("os.system")
    @patch("time.sleep", side_effect=[None, KeyboardInterrupt])
    @patch("datetime.datetime")
    @patch("builtins.print")
    def test_midnight_and_next_second(self, output, now, sleep, clear):
        now.now.side_effect = [datetime(2026, 1, 1, 23, 59, 59), datetime(2026, 1, 2)]
        with self.assertRaises(KeyboardInterrupt):
            runpy.run_path(str(Path(__file__).with_name("clock.py")))
        self.assertEqual(clear.call_count, 2)
        self.assertEqual(sleep.call_count, 2)
        sleep.assert_called_with(1)
        before, after = [call.args[0] for call in output.call_args_list]
        self.assertIn("second: 59", before)
        self.assertIn("day: 02", after)
        self.assertIn("dayProgress: 0.00%", after)
