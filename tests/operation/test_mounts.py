import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "clublabctl"))

from clublabctl_lib.operational_runtime import OperationalRuntime


class MountTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.runtime = OperationalRuntime(Mock(), Mock(), root, root)
        self.token = root / "secrets" / "team01.token"
        self.token.parent.mkdir()
        self.token.touch()
        self.mount = dict(Type="bind", Source=str(self.token), RW=False,
                          Destination="/run/secrets/clublab_recovery_token")

    def allowed(self, **changes):
        return self.runtime.mount_allowed("team01", "toolbox", self.mount | changes)

    def test_token_scope(self):
        self.assertTrue(self.allowed())
        self.assertFalse(self.runtime.mount_allowed("team02", "toolbox", self.mount))
        self.assertFalse(self.runtime.mount_allowed("team01", "api", self.mount))
        self.assertFalse(self.allowed(Destination="/other"))
        self.assertFalse(self.allowed(RW=True))
        del self.mount["RW"]
        self.assertFalse(self.allowed())

    def test_missing_and_linked_token(self):
        self.token.unlink()
        self.assertFalse(self.allowed())
        other = self.token.with_name("team02.token")
        other.touch()
        self.token.symlink_to(other)
        self.assertFalse(self.allowed())

    def test_arbitrary_host_mounts(self):
        for source in ("/", "/home/operator", "/srv/apps", "/var/run/docker.sock"):
            with self.subTest(source=source):
                self.assertFalse(self.allowed(Source=source))
        self.assertFalse(self.allowed(Type="unknown"))

    def test_managed_storage(self):
        for kind in ("volume", "tmpfs"):
            self.assertTrue(self.allowed(Type=kind, Source="", Destination="/data"))
            self.assertFalse(self.allowed(Type=kind, Destination="/run/docker.sock"))
            self.assertFalse(self.allowed(Type=kind))
