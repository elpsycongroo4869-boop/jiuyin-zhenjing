"""空库、个人目录、访问边界和可选的最近记录。"""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CLI = Path(__file__).resolve().parents[1] / "tools" / "library.py"


class LibraryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "我的资料"
        self.index = self.root / "index.md"
        self.history = self.root / "history.jsonl"
        self.cli("init")

    def cli(self, command, *args, ok=True):
        result = subprocess.run([sys.executable, str(CLI), command, str(self.root),
                                 *map(str, args)], text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        return result.stdout

    def test_empty(self):
        self.assertEqual(self.cli("find"), "")
        self.assertEqual(list(self.root.iterdir()), [self.index])
        self.index.write_text("备忘\n", encoding="utf-8")
        self.cli("init", ok=False)
        self.assertEqual(self.index.read_text(encoding="utf-8"), "备忘\n")

    def test_lazy(self):
        self.index.write_text("# 我的资料\n- [自选](目录/选项.md) 关键词 [R1/R2]\n"
                              "- [工具](未建立.md) 说明\n- [链接](https://example.org) 说明\n",
                              encoding="utf-8-sig")
        self.assertIn("2  自选", self.cli("find", "关键词", "--stage", "r2"))
        self.assertNotIn("自选", self.cli("find", "--stage", "R0"))
        self.assertEqual(len(self.cli("find", "--limit", "1").splitlines()), 1)
        self.assertEqual(self.cli("find", "选项"), "")
        self.cli("show", 3, ok=False)
        self.cli("show", 4, ok=False)
        self.cli("show", 1, ok=False)
        (self.root / "目录").mkdir()
        (self.root / "目录/选项.md").write_text("正文", encoding="utf-8")
        self.assertEqual(self.cli("show", 2), "正文\n")
        self.assertEqual(self.cli("find", "正文"), "")

    def test_boundaries(self):
        outside = self.root.parent / "other.md"
        outside.write_text("outside", encoding="utf-8")
        (self.root / "other.txt").write_text("text", encoding="utf-8")
        for name in ("../other.md", "%2e%2e/other.md", "other.txt", outside.as_posix(),
                     "file:///other.md", r"C:\other.md"):
            self.index.write_text(f"- [测试]({name})\n", encoding="utf-8")
            self.cli("show", 1, ok=False)
        try:
            (self.root / "alias.md").symlink_to(outside)
        except OSError:
            self.skipTest("该环境无法建符号链接")
        self.index.write_text("- [测试](alias.md)\n", encoding="utf-8")
        self.cli("show", 1, ok=False)
        self.index.unlink()
        self.index.symlink_to(outside)
        self.cli("find", ok=False)

    def test_rotation(self):
        self.index.write_text("- [名称](./read%20me.md) 简介\n", encoding="utf-8")
        (self.root / "read me.md").write_text("资料", encoding="utf-8")
        opts = ["--history", self.history]
        self.cli("find", *opts)
        self.assertFalse(self.history.exists())
        self.cli("record", 1, *opts)
        self.cli("record", *opts)
        self.cli("record", *opts)
        self.assertIn("近三案", self.cli("find", *opts))
        self.assertIn("名称", self.cli("find", *opts))
        self.cli("record", *opts)
        self.assertNotIn("近三案", self.cli("find", *opts))
        self.history.write_text("其他数据", encoding="utf-8")
        self.cli("record", 1, *opts, ok=False)
        self.assertEqual(self.history.read_text(encoding="utf-8"), "其他数据")
        self.cli("record", 1, "--history", self.index, ok=False)


if __name__ == "__main__":
    unittest.main()
