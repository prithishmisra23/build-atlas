import unittest
from app import retry_call

class RetryTests(unittest.TestCase):
    def test_retries_then_succeeds(self):
        calls=[]; sleeps=[]
        def op():
            calls.append(1)
            if len(calls)<3: raise TimeoutError()
            return "ok"
        result=retry_call(op, lambda e:isinstance(e, TimeoutError), max_attempts=3,
                          base_delay=1, sleep=sleeps.append, jitter=lambda x:x)
        self.assertEqual(result, "ok")
        self.assertEqual(sleeps, [1,2])

    def test_non_retryable_exception_is_raised(self):
        with self.assertRaises(ValueError):
            retry_call(lambda: (_ for _ in ()).throw(ValueError()), lambda e:False)

    def test_attempt_limit_is_respected(self):
        calls=[]
        def op():
            calls.append(1); raise TimeoutError()
        with self.assertRaises(TimeoutError):
            retry_call(op, lambda e:True, max_attempts=2, sleep=lambda _:None)
        self.assertEqual(len(calls), 2)

    def test_invalid_policy(self):
        with self.assertRaises(ValueError): retry_call(lambda:None, lambda e:True, max_attempts=0)

if __name__ == "__main__": unittest.main()
