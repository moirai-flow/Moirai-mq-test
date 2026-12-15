import os
import unittest

import app


class AppTest(unittest.TestCase):
    def test_add(self):
        self.assertEqual(app.total(1, 2), 3)

    def test_sub(self):
        self.assertEqual(app.sub(3, 2), 1)

    def test_push_only_marker(self):
        # 沙盒用：放 FAIL_ON_PUSH 檔可讓 beta 的 push 跑紅，模擬合併後才壞
        if os.path.exists("FAIL_ON_PUSH") and os.environ.get("GITHUB_EVENT_NAME") == "push":
            self.fail("FAIL_ON_PUSH")


if __name__ == "__main__":
    unittest.main()
