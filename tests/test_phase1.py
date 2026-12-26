"""
Phase 1 automated tests.

Covers:
  1. t() fallback: missing key in chosen locale → English text + warning logged.
  2. t() fallback: missing key in all locales → key name returned + warning.
  3. All five locale files have identical sets of keys.
  4. AppTest: app renders without exceptions and no sidebar is present.
"""

import json
import logging
import os
import sys
import unittest
from unittest.mock import patch

# ── Path setup ────────────────────────────────────────────────────────────────
# Tests run from the project root so imports resolve correctly.
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

LOCALES_DIR = os.path.join(PROJECT_ROOT, "locales")


# ── Helpers ───────────────────────────────────────────────────────────────────

def _load_locale(code: str) -> dict:
    path = os.path.join(LOCALES_DIR, f"{code}.json")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# ── Test 1 & 2: t() fallback behaviour ───────────────────────────────────────

class TestTranslationFallback(unittest.TestCase):

    def setUp(self):
        """Clear the translation cache before each test."""
        import services.translation_service as ts
        ts._cache.clear()
        self.ts = ts

    def _run_with_language(self, lang_code: str):
        """Patch session_state to simulate a language selection."""
        return patch(
            "streamlit.session_state",
            new={"language": lang_code},
        )

    def test_missing_key_in_locale_falls_back_to_english(self):
        """
        A key present in English but absent in the chosen locale must
        return the English value and log a WARNING.
        """
        # Inject a temporary key into the English locale only.
        with self._run_with_language("bho"):
            self.ts._cache.clear()

            # Directly patch the loaded English data to have a test-only key.
            en_data = _load_locale("en")
            en_data["__test_only_key__"] = "English fallback text"
            bho_data = _load_locale("bho")
            bho_data.pop("__test_only_key__", None)   # ensure absent in bho

            self.ts._cache["en"] = en_data
            self.ts._cache["bho"] = bho_data

            with self.assertLogs("services.translation_service", level="WARNING") as log:
                result = self.ts.t("__test_only_key__")

            self.assertEqual(result, "English fallback text",
                             "Should return English text when key missing in chosen locale")
            self.assertTrue(
                any("falling back to English" in msg for msg in log.output),
                f"Expected 'falling back to English' warning. Got: {log.output}",
            )

    def test_missing_key_in_all_locales_returns_key_name(self):
        """
        A key absent in both the chosen locale and English must
        return the key name itself and log a WARNING.
        """
        with self._run_with_language("en"):
            self.ts._cache.clear()
            # Give the cache an English locale with no test key.
            self.ts._cache["en"] = {"app_name": "Bhasha Setu AI"}

            with self.assertLogs("services.translation_service", level="WARNING") as log:
                result = self.ts.t("__totally_absent_key__")

            self.assertEqual(result, "__totally_absent_key__",
                             "Should return the key name when absent everywhere")
            self.assertTrue(
                any("not found in any locale" in msg for msg in log.output),
                f"Expected 'not found in any locale' warning. Got: {log.output}",
            )


# ── Test 3: locale key parity ─────────────────────────────────────────────────

class TestLocaleKeyParity(unittest.TestCase):

    CODES = ["en", "hi", "bho", "awa", "braj"]
    # Private keys (prefixed _) are metadata, not UI strings.
    PRIVATE_PREFIX = "_"

    def _public_keys(self, data: dict) -> set:
        return {k for k in data if not k.startswith(self.PRIVATE_PREFIX)}

    def test_all_locales_have_identical_keys(self):
        """
        Every locale file must contain exactly the same set of public keys
        as the English file.
        """
        en_data = _load_locale("en")
        en_keys = self._public_keys(en_data)

        failures = []
        for code in self.CODES:
            if code == "en":
                continue
            data = _load_locale(code)
            locale_keys = self._public_keys(data)

            missing = en_keys - locale_keys
            extra   = locale_keys - en_keys

            if missing:
                failures.append(f"{code}.json missing keys: {sorted(missing)}")
            if extra:
                failures.append(f"{code}.json has extra keys: {sorted(extra)}")

        self.assertFalse(
            failures,
            "Locale key mismatch found:\n" + "\n".join(failures),
        )


# ── Test 4: AppTest — no exceptions, no sidebar ───────────────────────────────

class TestAppRendering(unittest.TestCase):

    def test_app_runs_without_exception(self):
        """
        AppTest must complete the welcome page script without raising
        any exceptions.
        """
        from streamlit.testing.v1 import AppTest

        at = AppTest.from_file(os.path.join(PROJECT_ROOT, "app.py"), default_timeout=30)
        at.run()

        self.assertFalse(
            at.exception,
            f"App raised an exception during render: {at.exception}",
        )

    def test_no_sidebar_elements(self):
        """
        With position='hidden' on st.navigation, no sidebar elements
        should be rendered.
        """
        from streamlit.testing.v1 import AppTest

        at = AppTest.from_file(os.path.join(PROJECT_ROOT, "app.py"), default_timeout=30)
        at.run()

        self.assertEqual(
            len(at.sidebar),
            0,
            f"Expected empty sidebar, found {len(at.sidebar)} element(s): {at.sidebar}",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
