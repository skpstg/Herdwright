"""The real-shell helper (real_shell.Scratch) the guard tests hold their answers against: each case starts from the
same scratch folder, whatever the case before it did there."""
import os
import shutil
import tempfile
import unittest
from pathlib import Path

from real_shell import Scratch


def tree(folder):
    """Every path under `folder` with its type, mode, size and link target."""
    out = {}
    for path in sorted(Path(folder).rglob("*")):
        st = path.lstat()
        out[str(path.relative_to(folder))] = (st.st_mode, None if path.is_dir() else st.st_size,
                                              os.readlink(path) if path.is_symlink() else None)
    return out


class ScratchTests(unittest.TestCase):
    def setUp(self):
        root = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, root)
        self.s = Scratch(root)
        self.clean = tree(self.s.top)

    def test_a_case_that_changed_the_folder_never_leaks_into_the_next(self):
        for line in ("echo y > x", "chmod 000 sub", "rm afile", "ln -sfn afile link", "touch ../repo/new && git -C ../repo add new"):
            with self.subTest(line):
                self.s.reaches(line, "bash")
                self.assertEqual(tree(self.s.top), self.clean)
