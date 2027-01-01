import unittest
from app import analyze

class LogTests(unittest.TestCase):
    def test_counts_levels_and_statuses(self):
        report=analyze(['{"level":"info","status":200}', '{"level":"ERROR","status":500}'])
        self.assertEqual(report["total"], 2)
        self.assertEqual(report["levels"], {"ERROR":1,"INFO":1})
        self.assertEqual(report["statuses"], {"200":1,"500":1})

    def test_latency_statistics(self):
        report=analyze(['{"level":"info","latency_ms":10}', '{"level":"info","latency_ms":30}'])
        self.assertEqual(report["latency_avg_ms"], 20)
        self.assertEqual(report["latency_p95_ms"], 30)

    def test_malformed_lines_are_counted(self):
        report=analyze(["not json", "[]", '{"level":"INFO"}'])
        self.assertEqual(report["malformed"], 2)
        self.assertEqual(report["total"], 1)

    def test_invalid_latency_does_not_partially_count_record(self):
        report=analyze(['{"level":"ERROR","status":500,"latency_ms":-1}'])
        self.assertEqual(report["total"], 0)
        self.assertEqual(report["statuses"], {})
        self.assertEqual(report["malformed"], 1)

    def test_non_finite_latency_is_rejected(self):
        report=analyze(['{"level":"INFO","latency_ms":1e999}'])
        self.assertEqual(report["total"], 0)
        self.assertEqual(report["malformed"], 1)

    def test_empty_input(self):
        report=analyze([])
        self.assertIsNone(report["latency_avg_ms"])
        self.assertEqual(report["total"], 0)

if __name__ == "__main__": unittest.main()
