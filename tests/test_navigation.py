"""
Navigation tests — Phase 1 fix verification.

Covers:
  1. The "import app" bug: clicking Continue must NOT raise
     StreamlitDuplicateElementKey or any other exception.
  2. After clicking Continue on welcome, switch_page targets auth
     and auth renders its heading exactly once.
  3. Each page stub renders without exception and shows its heading once.
  4. The first-visit redirect sends unauthenticated users to welcome.
  5. design_preview is reachable in dev mode and absent in production mode.
  6. No page file imports app.py.
"""

import os
import sys
import unittest

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


def _make_app_test(env_value=None):
    """Return a fresh AppTest for app.py with BHASHA_ENV set as requested."""
    from streamlit.testing.v1 import AppTest

    if env_value is None:
        os.environ.pop("BHASHA_ENV", None)
    else:
        os.environ["BHASHA_ENV"] = env_value

    return AppTest.from_file(
        os.path.join(PROJECT_ROOT, "app.py"),
        default_timeout=30,
    )


class TestImportAppBugFixed(unittest.TestCase):
    """
    The original bug: welcome.py imported app.py, causing app.py to re-execute
    and render the page twice, producing a duplicate element key.
    """

    def test_no_import_app_in_any_page(self):
        """No file under pages/ or components/ may contain 'import app'."""
        import ast

        dirs = [
            os.path.join(PROJECT_ROOT, "pages"),
            os.path.join(PROJECT_ROOT, "components"),
        ]
        violations = []
        for d in dirs:
            for root, _, files in os.walk(d):
                for fname in files:
                    if not fname.endswith(".py"):
                        continue
                    path = os.path.join(root, fname)
                    with open(path, encoding="utf-8") as f:
                        source = f.read()
                    try:
                        tree = ast.parse(source)
                    except SyntaxError:
                        continue
                    for node in ast.walk(tree):
                        if isinstance(node, ast.Import):
                            for alias in node.names:
                                if alias.name == "app":
                                    violations.append(path)
                        elif isinstance(node, ast.ImportFrom):
                            if node.module == "app":
                                violations.append(path)
        self.assertFalse(
            violations,
            "These files import app.py (forbidden):\n" + "\n".join(violations),
        )

    def test_welcome_continue_no_exception(self):
        """
        Clicking Continue on the welcome page must not raise any exception,
        in particular not StreamlitDuplicateElementKey.
        """
        at = _make_app_test("development")
        at.session_state["language_chosen"] = False
        at.run()

        self.assertFalse(
            at.exception,
            f"Exception on initial welcome render: {at.exception}",
        )
        self.assertTrue(
            len(at.button) > 0,
            "No button found on welcome page",
        )

        at.button[0].click()
        at.run()

        self.assertFalse(
            at.exception,
            f"Exception after clicking Continue: {at.exception}",
        )

    def test_welcome_heading_appears_exactly_once(self):
        """
        The welcome page title must appear exactly once — not twice, which
        would happen if app.py were imported and re-executed.
        """
        at = _make_app_test("development")
        at.session_state["language_chosen"] = False
        at.run()

        self.assertFalse(at.exception, f"Exception: {at.exception}")
        self.assertEqual(
            len(at.title),
            1,
            f"Expected 1 title element, got {len(at.title)}: {[t.value for t in at.title]}",
        )


class TestNavigationAfterContinue(unittest.TestCase):
    """After Continue is clicked, switch_page must target auth."""

    def test_switch_page_targets_auth(self):
        at = _make_app_test("development")
        at.session_state["language_chosen"] = False
        at.run()
        at.button[0].click()
        at.run()

        self.assertFalse(at.exception, f"Exception on click: {at.exception}")
        self.assertTrue(
            at.session_state.get("language_chosen"),
            "language_chosen should be True after Continue",
        )

        # Follow the switch_page to auth and verify it renders correctly.
        auth_at = at.switch_page("pages/auth.py")
        auth_at.run()

        self.assertFalse(
            auth_at.exception,
            f"Exception on auth page: {auth_at.exception}",
        )
        self.assertEqual(
            len(auth_at.title),
            1,
            f"Expected 1 title on auth, got {len(auth_at.title)}",
        )
        self.assertEqual(auth_at.title[0].value, "Sign In")


class TestEachPageRendersOnce(unittest.TestCase):
    """
    Every page stub must render without exception and show its heading
    exactly once when visited directly.
    """

    # (page_path, expected_title)
    PAGES = [
        ("pages/auth.py",     "Sign In"),
        ("pages/home.py",     "Bhasha Setu AI"),
        ("pages/chat.py",     "Ask Bhasha Setu"),
        ("pages/history.py",  "Your Conversations"),
        ("pages/settings.py", "Settings"),
    ]

    def _run_page(self, page_path):
        from streamlit.testing.v1 import AppTest

        os.environ.pop("BHASHA_ENV", None)
        at = AppTest.from_file(
            os.path.join(PROJECT_ROOT, page_path),
            default_timeout=30,
        )
        # Pages expect language in session state.
        at.session_state["language"] = "en"
        at.session_state["language_chosen"] = True
        at.run()
        return at

    def test_all_pages_render_without_exception(self):
        failures = []
        for page_path, _ in self.PAGES:
            at = self._run_page(page_path)
            if at.exception:
                failures.append(f"{page_path}: {at.exception}")
        self.assertFalse(
            failures,
            "Pages raised exceptions:\n" + "\n".join(failures),
        )

    def test_all_pages_show_heading_exactly_once(self):
        failures = []
        for page_path, expected_title in self.PAGES:
            at = self._run_page(page_path)
            count = len(at.title)
            if count != 1:
                failures.append(
                    f"{page_path}: expected 1 title, got {count} "
                    f"{[t.value for t in at.title]}"
                )
            elif at.title[0].value != expected_title:
                failures.append(
                    f"{page_path}: expected title '{expected_title}', "
                    f"got '{at.title[0].value}'"
                )
        self.assertFalse(
            failures,
            "Title issues:\n" + "\n".join(failures),
        )


class TestFirstVisitRedirect(unittest.TestCase):
    """Users who have not chosen a language must be redirected to welcome."""

    def test_unauthenticated_user_lands_on_welcome(self):
        """
        Starting with language_chosen=False on the welcome page must
        render the welcome page (no exception, correct title).
        """
        at = _make_app_test("development")
        at.session_state["language_chosen"] = False
        at.run()

        self.assertFalse(at.exception, f"Exception: {at.exception}")
        self.assertEqual(
            len(at.title), 1,
            f"Expected 1 title, got {len(at.title)}",
        )
        self.assertEqual(at.title[0].value, "Bhasha Setu AI")


class TestDesignPreviewGate(unittest.TestCase):
    """design_preview must only be reachable when BHASHA_ENV=development."""

    def test_design_preview_accessible_in_dev(self):
        os.environ["BHASHA_ENV"] = "development"
        from navigation import PAGES  # re-import picks up the env change

        # Reload to reflect env change inside the module's IS_DEV evaluation.
        import importlib, navigation as nav_module
        importlib.reload(nav_module)
        from navigation import PAGES as PAGES_DEV
        self.assertIn(
            "design_preview",
            PAGES_DEV,
            "design_preview should be in PAGES when BHASHA_ENV=development",
        )

    def test_design_preview_absent_when_env_unset(self):
        os.environ.pop("BHASHA_ENV", None)
        import importlib, navigation as nav_module
        importlib.reload(nav_module)
        from navigation import PAGES as PAGES_PROD
        self.assertNotIn(
            "design_preview",
            PAGES_PROD,
            "design_preview must not be in PAGES when BHASHA_ENV is unset",
        )

    def test_design_preview_absent_in_production(self):
        os.environ["BHASHA_ENV"] = "production"
        import importlib, navigation as nav_module
        importlib.reload(nav_module)
        from navigation import PAGES as PAGES_PROD
        self.assertNotIn(
            "design_preview",
            PAGES_PROD,
            "design_preview must not be in PAGES when BHASHA_ENV=production",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
