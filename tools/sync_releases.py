#!/usr/bin/env python3
"""Legge l'ultima release GitHub dei sette progetti e aggiorna tools/releases.json.

Uso:
    python3 tools/sync_releases.py

Il sito pubblicato non chiama l'API GitHub: il file JSON viene committato e
tools/build_site.py lo incorpora nelle pagine. Rieseguire questo script quando
esce una nuova release, poi rigenerare il sito con build_site.py.
"""

import json
import re
import sys
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "tools" / "releases.json"

REPOS = {
    "sillabe": "MaestroLivio/SillabeInGioco",
    "semantica": "MaestroLivio/SemanticaInGioco",
    "ritmolab": "MaestroLivio/RitmoLab",
    "subitizing": "MaestroLivio/subitizing",
    "cubilab": "MaestroLivio/CubiLab",
    "caawriter": "MaestroLivio/caa-writer",
    "elephantcoding": "MaestroLivio/ElephantCoding",
}

API = "https://api.github.com/repos/{repo}/releases/latest"

OS_ORDER = ["windows", "macos", "android", "chromeos", "linux"]
KIND_ORDER = {
    "windows": ["installer", "installer_zip", "msi", "portable", "portable_zip"],
    "macos": ["dmg", "zip"],
    "android": ["apk"],
    "chromeos": ["zip"],
    "linux": ["appimage", "deb", "rpm", "tar"],
}

SKIP_SUFFIXES = (
    ".sha256", ".sha256.txt", ".blockmap", ".yml", ".yaml", ".json", ".txt",
    ".sig", ".asc", ".md5",
)


def fetch_latest(repo):
    request = urllib.request.Request(
        API.format(repo=repo),
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "maestro-livio-hub-release-sync",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def arch_of(name):
    n = name.lower()
    if "universal" in n:
        return "universal"
    if any(token in n for token in ("arm64", "aarch64", "apple-silicon", "apple silicon")):
        return "arm64"
    if any(token in n for token in ("x64", "x86_64", "x86-64", "amd64", "intel")):
        return "x64"
    return "arm64"


def classify(name):
    """Restituisce i metadati di un asset o None se non è un pacchetto utile."""
    n = name.lower()

    if n.endswith(SKIP_SUFFIXES) or "sha256" in n:
        return None

    if n.endswith(".apk"):
        debug = "debug" in n
        return {
            "os": "android",
            "kind": "apk",
            "signed": not debug and "unsigned" not in n,
            "debug": debug,
        }

    if n.endswith(".msi"):
        locale = None
        if "it-it" in n:
            locale = "it"
        elif "en-us" in n:
            locale = "en"
        return {"os": "windows", "kind": "msi", "arch": "x64", "locale": locale}

    if n.endswith(".exe"):
        if "portable" in n:
            kind = "portable"
        else:
            kind = "installer"
        return {"os": "windows", "kind": kind, "arch": "x64"}

    if n.endswith(".dmg"):
        return {"os": "macos", "kind": "dmg", "arch": arch_of(name)}

    if n.endswith((".appimage", ".deb", ".rpm", ".tar.gz", ".tar.xz")):
        kind = "appimage" if n.endswith(".appimage") else (
            "deb" if n.endswith(".deb") else (
                "rpm" if n.endswith(".rpm") else "tar"
            )
        )
        return {"os": "linux", "kind": kind, "arch": arch_of(name)}

    if n.endswith(".zip"):
        if "chromeos" in n:
            return {"os": "chromeos", "kind": "zip", "arch": None}
        if "web" in n or "pwa" in n:
            return None
        if re.search(r"(?:^|[-_.])win(?:dows)?(?:[-_.]|$)", n):
            if "installer" in n or "setup" in n:
                return {"os": "windows", "kind": "installer_zip", "arch": arch_of(name)}
            if "portable" in n:
                return {"os": "windows", "kind": "portable_zip", "arch": arch_of(name)}
        if "mac" in n or "osx" in n or "darwin" in n:
            return {"os": "macos", "kind": "zip", "arch": arch_of(name)}
        return None

    return None


def collect(version, assets):
    useful = []
    for asset in assets:
        meta = classify(asset["name"])
        if not meta:
            continue
        item = {
            "name": asset["name"],
            "size": asset["size"],
            "url": asset["browser_download_url"],
            **meta,
        }
        useful.append(item)

    # Alcune release hanno lo stesso pacchetto con e senza versione nel nome.
    best = {}
    for item in useful:
        key = (item["os"], item["kind"], item.get("arch"), item.get("locale"),
               item["size"], item.get("signed"))
        previous = best.get(key)
        if previous is None:
            best[key] = item
        elif version and version in item["name"] and version not in previous["name"]:
            best[key] = item

    def sort_key(item):
        os_rank = OS_ORDER.index(item["os"]) if item["os"] in OS_ORDER else 99
        kinds = KIND_ORDER.get(item["os"], [])
        kind_rank = kinds.index(item["kind"]) if item["kind"] in kinds else 99
        arch_rank = {"arm64": 0, "x64": 1}.get(item.get("arch"), 2)
        return (os_rank, kind_rank, arch_rank, item["name"])

    return sorted(best.values(), key=sort_key)


def main():
    apps = {}
    errors = []

    for slug, repo in REPOS.items():
        try:
            release = fetch_latest(repo)
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as exc:
            errors.append("%s (%s): %s" % (slug, repo, exc))
            continue

        tag = release.get("tag_name") or ""
        version = tag[1:] if tag.startswith("v") else tag
        version = version.strip()
        if not version or not release.get("html_url"):
            errors.append("%s (%s): metadati release incompleti" % (slug, repo))
            continue
        assets = collect(version, release.get("assets") or [])

        apps[slug] = {
            "repo": repo,
            "tag": tag,
            "version": version,
            "name": release.get("name") or tag,
            "page": release.get("html_url") or ("https://github.com/%s/releases" % repo),
            "latest": "https://github.com/%s/releases/latest" % repo,
            "published": (release.get("published_at") or "")[:10],
            "assets": assets,
        }

        counts = {}
        for item in assets:
            counts[item["os"]] = counts.get(item["os"], 0) + 1
        print("%-11s %-8s %s" % (slug, tag, ", ".join(
            "%s=%d" % (os_name, counts[os_name]) for os_name in OS_ORDER
            if os_name in counts
        ) or "nessun pacchetto nativo"))

    if errors:
        print("\nErrori:", file=sys.stderr)
        for error in errors:
            print("  " + error, file=sys.stderr)
        print("Sincronizzazione incompleta: releases.json invariato.", file=sys.stderr)
        return 1

    data = {
        "generated": date.today().isoformat(),
        "source": "GitHub REST API, releases/latest",
        "apps": apps,
    }
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("\nScritto %s" % OUT.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
