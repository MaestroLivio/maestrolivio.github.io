"""Legge tools/releases.json e prepara i dati di download per il sito.

Il file JSON è prodotto da tools/sync_releases.py e committato: il sito
pubblicato non chiama l'API GitHub. Questo modulo sceglie il pacchetto
principale per ogni sistema operativo e prepara le etichette bilingui.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "tools" / "releases.json"

OS_ORDER = ["windows", "macos", "android", "chromeos", "linux"]

KIND_ORDER = {
    "windows": ["installer", "installer_zip", "msi", "portable", "portable_zip"],
    "macos": ["dmg", "zip"],
    "android": ["apk"],
    "chromeos": ["zip"],
    "linux": ["appimage", "deb", "rpm", "tar"],
}

LABELS = {
    "it": {
        "windows": "Windows 10/11",
        "macos": "macOS",
        "android": "Android",
        "chromeos": "ChromeOS",
        "linux": "Linux",
        "ios": "iPhone e iPad",
        "installer": "Installer",
        "installer_zip": "Installer ZIP da estrarre",
        "portable": "Portable",
        "portable_zip": "Portable ZIP",
        "msi": "MSI",
        "dmg": "DMG",
        "zip": "ZIP",
        "apk": "APK",
        "appimage": "AppImage",
        "deb": "DEB",
        "rpm": "RPM",
        "tar": "Archivio",
        "arm64": "Apple Silicon",
        "universal": "universale",
        "x64_mac": "Intel",
        "x64": "64 bit",
        "it": "italiano",
        "en": "inglese",
        "unsigned": "non firmato, solo test",
        "debug": "debug, solo test",
    },
    "en": {
        "windows": "Windows 10/11",
        "macos": "macOS",
        "android": "Android",
        "chromeos": "ChromeOS",
        "linux": "Linux",
        "ios": "iPhone and iPad",
        "installer": "Installer",
        "installer_zip": "Installer ZIP (extract first)",
        "portable": "Portable",
        "portable_zip": "Portable ZIP",
        "msi": "MSI",
        "dmg": "DMG",
        "zip": "ZIP",
        "apk": "APK",
        "appimage": "AppImage",
        "deb": "DEB",
        "rpm": "RPM",
        "tar": "Archive",
        "arm64": "Apple Silicon",
        "universal": "universal",
        "x64_mac": "Intel",
        "x64": "64-bit",
        "it": "Italian",
        "en": "English",
        "unsigned": "unsigned, testing only",
        "debug": "debug build, testing only",
    },
}

SHORT = {
    "it": {
        "windows": "Windows",
        "macos": "macOS",
        "android": "Android",
        "chromeos": "ChromeOS",
        "linux": "Linux",
        "ios": "iPhone e iPad",
    },
    "en": {
        "windows": "Windows",
        "macos": "macOS",
        "android": "Android",
        "chromeos": "ChromeOS",
        "linux": "Linux",
        "ios": "iPhone and iPad",
    },
}


def load():
    if not DATA.exists():
        return {"apps": {}}
    return json.loads(DATA.read_text(encoding="utf-8"))


def human_size(size):
    if not size:
        return ""
    megabytes = size / (1024 * 1024)
    if megabytes >= 100:
        return "%d MB" % round(megabytes)
    return "%.1f MB" % megabytes


def arch_label(item, lang):
    arch = item.get("arch")
    if not arch:
        return ""
    key = "x64_mac" if (item["os"] == "macos" and arch == "x64") else arch
    return LABELS[lang].get(key, "")


def kind_label(item, lang):
    return LABELS[lang].get(item["kind"], item["kind"].upper())


def asset_label(item, lang, with_size=True):
    """Etichetta compatta: «macOS — DMG (Apple Silicon) · 133 MB»."""
    parts = [LABELS[lang].get(item["os"], item["os"]), kind_label(item, lang)]
    details = []
    arch = arch_label(item, lang)
    if arch:
        details.append(arch)
    if item.get("locale"):
        details.append(LABELS[lang].get(item["locale"], item["locale"]))
    if item.get("debug"):
        details.append(LABELS[lang]["debug"])
    elif item.get("signed") is False:
        details.append(LABELS[lang]["unsigned"])
    text = "%s — %s" % (parts[0], parts[1])
    if details:
        text += " (%s)" % ", ".join(details)
    if with_size and item.get("size"):
        text += " · " + human_size(item["size"])
    return text


def _kind_rank(item, lang="it"):
    order = KIND_ORDER.get(item["os"], [])
    rank = order.index(item["kind"]) if item["kind"] in order else 99
    return rank


def _windows_locale_rank(item, lang):
    if item["kind"] != "msi":
        return 0
    locale = item.get("locale")
    if locale == lang:
        return 0
    return 1


def _mac_arch_rank(item):
    return 0 if item.get("arch") == "arm64" else 1


def pick_primary(assets, lang):
    """Il pacchetto migliore per ogni sistema, o None se non esiste."""
    primary = {}
    for os_name in ("windows", "macos", "android", "chromeos", "linux"):
        candidates = [a for a in assets if a["os"] == os_name]
        if not candidates:
            primary[os_name] = None
            continue
        if os_name == "android":
            signed = [a for a in candidates if a.get("signed") is not False]
            if not signed:
                primary[os_name] = None
                continue
            candidates = signed
        candidates.sort(
            key=lambda item: (
                _kind_rank(item, lang),
                _windows_locale_rank(item, lang),
                _mac_arch_rank(item) if os_name == "macos" else 0,
                item["name"],
            )
        )
        primary[os_name] = candidates[0]
    return primary


def build(lang):
    """Dati pronti per i template, per ogni slug."""
    data = load()
    result = {}
    for slug, release in (data.get("apps") or {}).items():
        assets = release.get("assets") or []
        primary = pick_primary(assets, lang)
        alt = []
        for os_name in OS_ORDER:
            group = [a for a in assets if a["os"] == os_name]
            group.sort(key=lambda item: (_kind_rank(item, lang), _mac_arch_rank(item), item["name"]))
            for item in group:
                if primary.get(os_name) and item["name"] == primary[os_name]["name"]:
                    continue
                alt.append(
                    {
                        "url": item["url"],
                        "name": item["name"],
                        "label": asset_label(item, lang),
                        "os": os_name,
                    }
                )

        mac_intel = any(
            a["os"] == "macos" and a.get("arch") in ("x64", "universal")
            for a in assets
        )

        result[slug] = {
            "repo": release.get("repo"),
            "tag": release.get("tag"),
            "version": release.get("version"),
            "page": release.get("page"),
            "latest": release.get("latest"),
            "published": release.get("published"),
            "primary": primary,
            "alt": alt,
            "mac_intel": mac_intel,
            "has": {os_name: primary.get(os_name) is not None for os_name in OS_ORDER},
        }
    return result
