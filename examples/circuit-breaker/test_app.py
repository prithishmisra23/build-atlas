import unittest
from app import CircuitBreaker, CircuitOpenError

class BreakerTests(unittest.TestCase):
    def test_opens_after_threshold(self):
        now=[0.0]; breaker=CircuitBreaker(2, 5, lambda: now[0])
        for _ in range(2):
            with self.assertRaises(RuntimeError): breaker.call(lambda: (_ for _ in ()).throw(RuntimeError("down")))
        self.assertEqual(breaker.state, "open")
        with self.assertRaises(CircuitOpenError): breaker.call(lambda: "ok")

    def test_first_failure_below_threshold_keeps_closed(self):
        breaker=CircuitBreaker(2, 5, lambda: 0.0)
        with self.assertRaises(RuntimeError): breaker.call(lambda: (_ for _ in ()).throw(RuntimeError("down")))
        self.assertEqual(breaker.state, "closed")
        self.assertEqual(breaker.failures, 1)

    def test_half_open_success_closes(self):
        now=[0.0]; breaker=CircuitBreaker(1, 3, lambda: now[0])
        with self.assertRaises(ZeroDivisionError): breaker.call(lambda: 1/0)
        now[0]=3.0
        self.assertEqual(breaker.call(lambda: "healthy"), "healthy")
        self.assertEqual(breaker.state, "closed")

    def test_half_open_failure_reopens(self):
        now=[0.0]; breaker=CircuitBreaker(1, 2, lambda: now[0])
        with self.assertRaises(ZeroDivisionError): breaker.call(lambda: 1/0)
        now[0]=2.0
        with self.assertRaises(ZeroDivisionError): breaker.call(lambda: 1/0)
        self.assertEqual(breaker.state, "open")

    def test_invalid_configuration(self):
        with self.assertRaises(ValueError): CircuitBreaker(0, 2)

if __name__ == "__main__": unittest.main()
