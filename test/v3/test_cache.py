import os
import tempfile
import unittest

import requests_cache
from fulltmdb import Setup, Changes


class CacheTest(unittest.TestCase):
    def test_cache(self):
        with tempfile.TemporaryDirectory() as tmp:
            old_dir = os.getcwd()
            try:
                os.chdir(tmp)
                Setup.set_cache(3600)
                Setup.just_json(False)
                Changes.movie()
                cached = Changes.movie()
                bypassed = Changes.movie(disable_cache=True)
                self.assertTrue(cached.from_cache)
                self.assertFalse(getattr(bypassed, "from_cache", False))
            finally:
                Setup.just_json(True)
                requests_cache.uninstall_cache()
                os.chdir(old_dir)
