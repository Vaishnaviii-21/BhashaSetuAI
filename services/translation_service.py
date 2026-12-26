"""
Translation Service
-------------------
Loads UI strings from locales/<code>.json.
Active from Stage 1. All pages use t() to retrieve display text.

Usage:
    from services.translation_service import t
    heading = t("welcome_heading")
    greeting = t("home_greeting_user", name="Priya")
"""

import json
import logging
import os

import streamlit as st

logger = logging.getLogger(__name__)

# Absolute path to the locales folder so imports work regardless of
# where the process is started from.
_LOCALES_DIR = os.path.join(os.path.dirname(__file__), "..", "locales")

# Supported language codes. Order controls display on the welcome screen.
SUPPORTED_LANGUAGES = ["en", "hi", "bho", "awa", "braj"]
DEFAULT_LANGUAGE = "en"

# In-process cache: avoids re-reading files on every rerun.
_cache: dict[str, dict] = {}


def _load(code: str) -> dict:
    """
    Read and cache a locale file.
    Returns an empty dict (not a fallback) so callers can distinguish
    between "locale missing" and "key missing".
    """
    if code in _cache:
        return _cache[code]

    path = os.path.join(_LOCALES_DIR, f"{code}.json")
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        _cache[code] = data
        return data
    except FileNotFoundError:
        logger.error("Locale file not found: %s", path)
        _cache[code] = {}
        return {}
    except json.JSONDecodeError as exc:
        logger.error("Locale file is not valid JSON (%s): %s", path, exc)
        _cache[code] = {}
        return {}


def t(key: str, **kwargs) -> str:
    """
    Return the UI string for `key` in the current session language.

    Fallback chain:
      1. Key found in the chosen locale  →  return it.
      2. Key missing in chosen locale but found in English  →  log a warning,
         return the English text.
      3. Key missing in both  →  log a warning, return the key name so the UI
         never shows a blank.

    Pass keyword arguments to fill placeholders, e.g.:
        t("home_greeting_user", name="Priya")
    """
    code = st.session_state.get("language") or DEFAULT_LANGUAGE
    strings = _load(code)
    value = strings.get(key)

    if value is None:
        if code != DEFAULT_LANGUAGE:
            # Attempt English fallback and warn so missing translations are
            # visible in the logs during development.
            en_strings = _load(DEFAULT_LANGUAGE)
            value = en_strings.get(key)
            if value is not None:
                logger.warning(
                    "Translation missing for key %r in locale %r — "
                    "falling back to English.",
                    key,
                    code,
                )

    if value is None:
        # Key is absent in the chosen locale AND in English.
        logger.warning(
            "Translation key %r not found in any locale. "
            "Returning key name as fallback.",
            key,
        )
        return key

    if kwargs:
        try:
            return value.format(**kwargs)
        except KeyError as exc:
            logger.warning(
                "Placeholder %s missing from kwargs for key %r. "
                "Returning unformatted string.",
                exc,
                key,
            )
            return value

    return value


def get_language_options() -> list[dict]:
    """
    Return a list of dicts for rendering language-selection buttons.
    Each dict has keys: code, label.
    Labels come from the English locale (lang_<code> key) so language names
    are always readable regardless of the current language setting.
    """
    en_strings = _load("en")
    return [
        {"code": code, "label": en_strings.get(f"lang_{code}", code)}
        for code in SUPPORTED_LANGUAGES
    ]
