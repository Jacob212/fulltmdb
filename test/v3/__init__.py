"""Historical integration suite. Some cases modify the authenticated account."""

import os
import unittest

if os.getenv("FULLTMDB_ALLOW_LIVE_WRITES") != "1":
    raise unittest.SkipTest("Live TMDB account modifications are disabled")
