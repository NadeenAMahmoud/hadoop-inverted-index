"""Runs mapper, combiner and reducer on two tiny documents. Needs only Python: python3 tests/test_index.py"""
import os
import subprocess
import sys
import unittest

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src")


def step(script, text, document=""):
    env = {**os.environ, "mapreduce_map_input_file": "/library/" + document}
    return subprocess.run([sys.executable, script], input=text, text=True, cwd=SRC, env=env,
                          capture_output=True, check=True).stdout


def shuffle(text):
    return "".join(sorted(text.splitlines(keepends=True)))


def build_index(documents, combine=True):
    mapped = ""
    for name, text in documents.items():
        pairs = shuffle(step("mapper.py", text, name))
        mapped += step("combiner.py", pairs) if combine else pairs
    return step("reducer.py", shuffle(mapped)).splitlines()


class IndexTest(unittest.TestCase):
    documents = {"a.txt": "The cat, and the dog.\nCat!\n", "b.txt": "A dog at the park\n"}

    def test_counts_per_document(self):
        self.assertEqual(build_index(self.documents), ["cat --> a.txt:2", "dog --> a.txt:1, b.txt:1", "park --> b.txt:1"])

    def test_combiner_does_not_change_the_result(self):
        self.assertEqual(build_index(self.documents), build_index(self.documents, combine=False))


if __name__ == "__main__":
    unittest.main()
