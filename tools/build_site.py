#!/usr/bin/env python3
"""Genera il sito bilingue di Maestro Livio.

Uso:
    python3 tools/build_site.py

Produce index.html, en/index.html, app/<slug>.html,
en/app/<slug>.html, 404.html e sitemap.xml.
"""

import html
import json
from pathlib import Path

from content_apps import APPS
from content_releases import SHORT as OS_SHORT
from content_releases import asset_label, build as build_releases
from content_ui import HUB, UI
from templates import (
    APP_BODY,
    ARROW_DOWN,
    ARROW_SVG,
    BRAND_SVG,
    DOODLES,
    FOOTER,
    HEAD,
    HEADER,
    HUB_BODY,
    PRINCIPLE_ICONS,
)

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://maestrolivio.github.io"
TODAY = "2026-12-01"

# Cambia insieme a CACHE in sw.js quando cambiano CSS o JavaScript.
ASSET_V = "11"

RELEASES = {"it": build_releases("it"), "en": build_releases("en")}

SHORT = {
    "it": ["Sillabe", "Semantica", "RitmoLab", "Subitizing", "CubiLab", "CAA Writer"],
    "en": ["Syllables", "Semantics", "RitmoLab", "Subitizing", "CubiLab", "CAA Writer"],
}


def t(value):
    return html.escape(str(value), quote=False)


def a(value):
    return html.escape(str(value), quote=True)


def render(tpl, **kw):
    out = tpl
    for key, value in kw.items():
        out = out.replace("{{" + key + "}}", str(value))
    return out


def facts_html(lang, app=None):
    ui = UI[lang]
    if app and app.get("demo"):
        items = [ui["caa_desktop"], ui["offline_after"], ui["no_tracking"]]
    else:
        items = [ui["pwa_installable"], ui["offline_after"], ui["no_tracking"]]
    return "".join("<li>%s</li>" % t(x) for x in items)


def stage_tiles(lang, base):
    out = []
    letters = "abcdef"
    # La composizione dell'hero è pensata per sei tessere: le altre app
    # compaiono nella griglia e nei download qui sotto.
    for index, app in enumerate(APPS[:6]):
        out.append(
            '<figure class="tile tile-%s">\n'
            '              <img src="%sassets/apps/%s/preview.jpg" alt="" width="512" height="512" loading="lazy">\n'
            "              <figcaption>%s</figcaption>\n"
            "            </figure>"
            % (letters[index], base, app["slug"], t(SHORT[lang][index]))
        )
    return "\n            ".join(out)


def marquee_html(lang):
    items = HUB[lang]["marquee"]
    one = "".join(
        '<span class="marquee__item"><span class="marquee__dot" aria-hidden="true"></span>%s</span>' % t(x)
        for x in items
    )
    return (
        '<div class="marquee" aria-hidden="true">\n'
        '      <div class="marquee__track">%s%s</div>\n'
        "    </div>" % (one, one)
    )


WARN_ICON = (
    '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
    '<path d="M12 4 2.6 20h18.8L12 4Zm0 5.6v5.2m0 3v.6"/></svg>'
)


def dev_warning_html(lang):
    ui = UI[lang]
    return (
        '<div class="dev-warning" role="note">\n'
        '            <p class="dev-warning__title">%s<span>%s</span></p>\n'
        '            <p class="dev-warning__text">%s</p>\n'
        "          </div>" % (WARN_ICON, t(ui["dev_warning_title"]), t(ui["dev_warning"]))
    )


def os_picker_html(lang):
    ui = UI[lang]
    buttons = [
        '<button type="button" class="os-pick" data-os-pick="auto" aria-pressed="true">%s</button>'
        % t(ui["picker_auto"])
    ]
    for os_name in ("windows", "macos", "android", "chromeos", "linux", "ios"):
        buttons.append(
            '<button type="button" class="os-pick" data-os-pick="%s" aria-pressed="false">%s</button>'
            % (a(os_name), t(OS_SHORT[lang][os_name]))
        )
    return (
        '<div class="os-picker">\n'
        '            <p class="os-picker__label" id="os-picker-label">%s</p>\n'
        '            <div class="os-picker__options" role="group" aria-labelledby="os-picker-label">\n'
        "              %s\n"
        "            </div>\n"
        '            <p class="os-status" data-os-status aria-live="polite"></p>\n'
        "          </div>" % (t(ui["picker_label"]), "\n              ".join(buttons))
    )


def download_card_html(lang, app, base, app_dir, compact=False):
    ui = UI[lang]
    d = app[lang]
    rel = RELEASES[lang].get(app["slug"])
    if not rel:
        return ""

    version = rel.get("version") or ""
    page = rel.get("page") or rel.get("latest") or app["repo"] + "/releases"
    live = app["live"]
    demo = bool(app.get("demo"))
    android_debug = not (rel.get("has") or {}).get("android") and any(
        item["os"] == "android" for item in rel.get("alt") or []
    )

    attrs = ['data-dl-page="%s"' % a(page)]
    for os_name in ("windows", "macos", "android", "chromeos", "linux", "ios"):
        item = (rel.get("primary") or {}).get(os_name)
        if item:
            attrs.append('data-dl-href-%s="%s"' % (os_name, a(item["url"])))
            attrs.append(
                'data-dl-btn-%s="%s"'
                % (os_name, a("%s %s" % (ui["download_for"], OS_SHORT[lang][os_name])))
            )
            attrs.append('data-dl-hint-%s="%s"' % (os_name, a(asset_label(item, lang))))
        else:
            attrs.append('data-dl-href-%s="%s"' % (os_name, a(live)))
            attrs.append(
                'data-dl-btn-%s="%s"'
                % (os_name, a(ui["demo"] if demo else ui["online"]))
            )
            if demo and os_name == "android":
                hint = ui["caa_android"]
            elif os_name == "android" and android_debug:
                hint = ui["android_debug"]
            else:
                hint = ui["caa_no_native"] if demo else ui["no_native"]
            attrs.append('data-dl-hint-%s="%s"' % (os_name, a(hint)))

    alt_items = []
    for item in rel.get("alt") or []:
        alt_items.append(
            '<li><a href="%s">%s</a></li>' % (a(item["url"]), t(item["label"]))
        )
    alt_html = ""
    if alt_items:
        alt_html = (
            '<details class="dl-alt">\n'
            "                <summary>%s</summary>\n"
            '                <ul class="dl-alt-list">\n'
            "                  %s\n"
            "                </ul>\n"
            '                <a class="link-quiet" href="%s">%s %s</a>\n'
            "              </details>"
            % (
                t(ui["alt_versions"]),
                "\n                  ".join(alt_items),
                a(page),
                t(ui["all_versions"]),
                ARROW_SVG,
            )
        )

    caveats = []
    if app["slug"] == "subitizing" and version == "2.5.2":
        caveats.append('<p class="dl-caveat">%s</p>' % t(ui["subitizing_release_note"]))
    if demo:
        caveats.append('<p class="dl-warn">%s</p>' % t(ui["caa_demo"]))
    if rel.get("has", {}).get("macos") and not rel.get("mac_intel"):
        caveat = ui["caa_mac_intel"] if demo else ui["mac_intel_missing"]
        caveats.append('<p class="dl-caveat">%s</p>' % t(caveat))
    caveat_html = "\n              ".join(caveats)

    head_html = ""
    if not compact:
        head_html = (
            '<div class="dl-head">\n'
            '                <img class="dl-app-icon" src="%sassets/apps/%s/%s" alt="" width="48" height="48" loading="lazy">\n'
            "                <div>\n"
            '                  <h3><a href="%s%s.html">%s</a></h3>\n'
            '                  <p class="dl-version">%s %s</p>\n'
            "                </div>\n"
            "              </div>\n"
            "              "
            % (
                base,
                app["slug"],
                app["icon"],
                app_dir,
                app["slug"],
                t(d["name"]),
                t(ui["version"]),
                t(version),
            )
        )

    classes = "dl-card dl-card--flat" if compact else "dl-card"
    tag = "div" if compact else "article"
    return (
        '<%s class="%s" id="dl-%s" data-dl-card %s style="--accent:%s; --accent-soft:%s">\n'
        "              %s"
        '              <a class="btn btn-primary dl-btn" href="%s" data-dl-primary %s>\n'
        '                <span class="btn-label">%s</span>\n'
        "                %s\n"
        "              </a>\n"
        '              <p class="dl-hint" data-dl-hint></p>\n'
        "              %s\n"
        "              %s\n"
        '              <p class="dl-online"><a class="link-quiet" href="%s" target="_blank" rel="noopener">%s %s</a></p>\n'
        "            </%s>"
        % (
            tag,
            classes,
            a(app["slug"]),
            " ".join(attrs),
            a(app["accent"]),
            a(app["soft"]),
            head_html,
            a(page),
            "",
            t(ui["download_default"]),
            ARROW_DOWN,
            alt_html,
            caveat_html,
            a(live),
            t(ui["demo"] if demo else ui["online"]),
            ARROW_SVG,
            tag,
        )
    )


def download_cards_html(lang, base, app_dir):
    return "\n              ".join(
        download_card_html(lang, app, base, app_dir) for app in APPS
    )


def app_cards_html(lang, base, app_dir):
    ui = UI[lang]
    out = []
    for app in APPS:
        d = app[lang]
        chips = "".join("<li>%s</li>" % t(c) for c in d["chips"])
        primary_link = (
            '<a class="btn btn-primary btn-sm" href="#dl-%s" aria-label="%s: %s">%s %s</a>'
            % (app["slug"], t(ui["download_app"]), t(d["name"]), t(ui["download_app"]), ARROW_DOWN)
        )
        out.append(
            '<article class="app-card reveal" style="--accent:%s; --accent-soft:%s">\n'
            '            <a class="shot" href="%s%s.html" aria-label="%s %s">\n'
            '              <div class="shot-bar" aria-hidden="true">\n'
            '                <span class="dots"><i></i><i></i><i></i></span>\n'
            '                <span class="url">maestrolivio.github.io/%s</span>\n'
            "              </div>\n"
            '              <div class="shot-img">\n'
            '                <img src="%sassets/apps/%s/preview.jpg" alt="%s" width="1400" height="1000" loading="lazy">\n'
            "              </div>\n"
            "            </a>\n"
            '            <div class="card-body">\n'
            '              <div class="card-head">\n'
            '                <img class="app-icon" src="%sassets/apps/%s/%s" alt="" width="56" height="56" loading="lazy">\n'
            "                <div>\n"
            '                  <h3><a href="%s%s.html">%s</a></h3>\n'
            '                  <p class="tagline">%s</p>\n'
            "                </div>\n"
            "              </div>\n"
            '              <p class="card-desc">%s</p>\n'
            '              <ul class="chips" aria-label="%s — %s">%s</ul>\n'
            '              <div class="card-links">\n'
            '                %s\n'
            '                <a class="link-quiet" href="%s%s.html">%s</a>\n'
            '                <a class="link-quiet" href="%s" target="_blank" rel="noopener">%s %s</a>\n'
            "              </div>\n"
            "            </div>\n"
            "          </article>"
            % (
                app["accent"],
                app["soft"],
                app_dir,
                app["slug"],
                t(ui["discover"]),
                t(d["name"]),
                t(app["live"].rstrip("/").split("/")[-1]),
                base,
                app["slug"],
                t(d["img_alt"]),
                base,
                app["slug"],
                app["icon"],
                app_dir,
                app["slug"],
                t(d["name"]),
                t(d["tagline"]),
                t(d["card"]),
                t(d["name"]),
                t(ui["summary"]),
                chips,
                primary_link,
                app_dir,
                app["slug"],
                t(ui["discover"]),
                app["repo"],
                t(ui["repository"]),
                ARROW_SVG,
            )
        )
    return "\n          ".join(out)


def principles_html(lang):
    out = []
    for index, (title, text) in enumerate(HUB[lang]["principles"]):
        out.append(
            '<li class="principle reveal">\n'
            '            <span class="p-icon" aria-hidden="true">%s</span>\n'
            "            <h3>%s</h3>\n"
            "            <p>%s</p>\n"
            "          </li>" % (PRINCIPLE_ICONS[index % len(PRINCIPLE_ICONS)], t(title), t(text))
        )
    return "\n          ".join(out)


def install_steps_html(lang):
    out = []
    for index, (title, text) in enumerate(HUB[lang]["install_steps"], 1):
        out.append(
            "<li>\n"
            '              <span class="step-n" aria-hidden="true">%d</span>\n'
            "              <div>\n"
            "                <h3>%s</h3>\n"
            "                <p>%s</p>\n"
            "              </div>\n"
            "            </li>" % (index, t(title), t(text))
        )
    return "\n            ".join(out)


def projects_html(lang):
    out = []
    for name, text, tag, url in HUB[lang]["projects"]:
        out.append(
            '<li class="reveal">\n'
            '            <div class="project-main">\n'
            "              <h3>%s</h3>\n"
            "              <p>%s</p>\n"
            "            </div>\n"
            '            <span class="project-tag">%s</span>\n'
            '            <a class="link-quiet" href="%s" target="_blank" rel="noopener">GitHub %s</a>\n'
            "          </li>" % (t(name), t(text), t(tag), a(url), ARROW_SVG)
        )
    return "\n          ".join(out)


def footer_links_html(lang, app_dir, current_slug=None):
    out = []
    for app in APPS:
        current = ' aria-current="page"' if app["slug"] == current_slug else ""
        out.append(
            '<a href="%s%s.html"%s>%s</a>'
            % (app_dir, app["slug"], current, t(app[lang]["name"]))
        )
    return "\n      ".join(out)


def header_html(lang, home, lang_href):
    ui = UI[lang]
    return render(
        HEADER,
        SKIP=t(ui["skip"]),
        HOME=home,
        BRAND_ARIA=a(ui["brand_aria"]),
        BRAND_SVG=BRAND_SVG,
        BRAND_SUB=t(ui["brand_sub"]),
        NAV_ARIA=a(ui["nav_aria"]),
        NAV_APPS=t(ui["nav_apps"]),
        NAV_DOWNLOAD=t(ui["nav_download"]),
        NAV_PRINCIPLES=t(ui["nav_principles"]),
        NAV_INSTALL=t(ui["nav_install"]),
        NAV_PROJECTS=t(ui["nav_projects"]),
        ARROW_SVG=ARROW_SVG,
        OPENS_NEW=t(ui["opens_new"]),
        LANG_HREF=a(lang_href),
        LANG_TARGET=a(ui["lang_target"]),
        LANG_LABEL=t(ui["lang_label"]),
        LANG_ARIA=a(ui["lang_aria"]),
    )


def footer_html(lang, home, app_dir, current_slug=None):
    ui = UI[lang]
    return render(
        FOOTER,
        HOME=home,
        FOOTER_TEXT=t(ui["footer_text"]),
        FOOTER_APPS_ARIA=a(ui["footer_apps_aria"]),
        FOOTER_APPS=t(ui["footer_apps"]),
        FOOTER_APP_LINKS=footer_links_html(lang, app_dir, current_slug),
        FOOTER_PROJECT=t(ui["footer_project"]),
        FOOTER_PRINCIPLES=t(ui["footer_principles"]),
        FOOTER_INSTALL=t(ui["footer_install"]),
        FOOTER_PROJECTS=t(ui["footer_projects"]),
        OPENS_NEW=t(ui["opens_new"]),
        RIGHTS=t(ui["rights"]),
        PRIVACY=t(ui["privacy"]),
        MOTION_PAUSE=t(ui["motion_pause"]),
        MOTION_PLAY=t(ui["motion_play"]),
    )


def head_html(lang, title, desc, canonical, alt_it, alt_en, alt_default, base,
              alt_path, og_title, og_desc, og_image, og_image_alt, jsonld):
    return render(
        HEAD,
        LANG=lang,
        TITLE=t(title),
        DESC=a(desc),
        CANONICAL=a(canonical),
        ALT_IT=a(alt_it),
        ALT_EN=a(alt_en),
        ALT_DEFAULT=a(alt_default),
        BASE=base,
        ASSET_V=ASSET_V,
        ALT_PATH=a(alt_path),
        OG_LOCALE="it_IT" if lang == "it" else "en_US",
        OG_ALT="en_US" if lang == "it" else "it_IT",
        OG_TITLE=a(og_title),
        OG_DESC=a(og_desc),
        OG_IMAGE=a(og_image),
        OG_IMAGE_ALT=a(og_image_alt),
        JSONLD=jsonld,
    )


def jsonld_block(data):
    return (
        '<script type="application/ld+json">\n'
        + json.dumps(data, ensure_ascii=False, indent=2)
        + "\n  </script>"
    )


def hub_jsonld(lang):
    items = []
    for index, app in enumerate(APPS, 1):
        d = app[lang]
        items.append(
            {
                "@type": "ListItem",
                "position": index,
                "item": {
                    "@type": "WebApplication",
                    "name": d["name"],
                    "url": app["live"],
                    "applicationCategory": "EducationalApplication",
                    "operatingSystem": "Windows, macOS, Android, Web",
                    "inLanguage": "it",
                    "description": d["lead"],
                },
            }
        )
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "@id": SITE + "/#website",
                "url": SITE + "/",
                "name": "Maestro Livio",
                "description": HUB[lang]["desc"],
                "inLanguage": lang,
                "publisher": {"@type": "Person", "name": "Livio Luppino"},
            },
            {
                "@type": "ItemList",
                "name": HUB[lang]["title"],
                "itemListElement": items,
            },
        ],
    }
    return jsonld_block(data)


def app_jsonld(lang, app):
    d = app[lang]
    data = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": d["name"],
        "url": app["live"],
        "applicationCategory": "EducationalApplication",
        "operatingSystem": "Windows, macOS, Android, Web",
        "inLanguage": "it",
        "description": d["lead"],
        "isAccessibleForFree": True,
    }
    return jsonld_block(data)


def hub_page(lang):
    hub = HUB[lang]
    if lang == "it":
        base, home, app_dir, lang_href, alt_path = "", "", "app/", "en/", "en/"
        canonical = SITE + "/"
        alt_it, alt_en, alt_default = SITE + "/", SITE + "/en/", SITE + "/"
        og_image = SITE + "/assets/apps/sillabe/preview.jpg"
        og_image_alt = "La schermata iniziale di Sillabe in Gioco"
    else:
        base, home, app_dir, lang_href, alt_path = "../", "", "app/", "../", "../"
        canonical = SITE + "/en/"
        alt_it, alt_en, alt_default = SITE + "/", SITE + "/en/", SITE + "/"
        og_image = SITE + "/assets/apps/sillabe/preview.jpg"
        og_image_alt = "The opening screen of Sillabe in Gioco"

    body = render(
        HUB_BODY,
        BASE=base,
        ASSET_V=ASSET_V,
        HEADER=header_html(lang, home, lang_href),
        HERO_EYEBROW=t(hub["hero_eyebrow"]),
        HERO_H1=hub["hero_h1"],
        HERO_LEAD=t(hub["hero_lead"]),
        CTA_APPS=t(hub["cta_apps"]),
        CTA_GITHUB=t(hub["cta_github"]),
        ARROW_DOWN=ARROW_DOWN,
        ARROW_SVG=ARROW_SVG,
        OPENS_NEW=t(UI[lang]["opens_new"]),
        FACTS="".join("<li>%s</li>" % t(x) for x in hub["facts"]),
        DOODLES=DOODLES,
        BADGE_OFFLINE=t(hub["badge_offline"]),
        BADGE_ACCESSIBLE=t(hub["badge_accessible"]),
        STAGE_TILES=stage_tiles(lang, base),
        MARQUEE=marquee_html(lang),
        APPS_EYEBROW=t(hub["apps_eyebrow"]),
        APPS_H2=t(hub["apps_h2"]),
        APPS_LEAD=t(hub["apps_lead"]),
        DOWNLOAD_EYEBROW=t(hub["download_eyebrow"]),
        DOWNLOAD_H2=t(hub["download_h2"]),
        DOWNLOAD_LEAD=t(hub["download_lead"]),
        DEV_WARNING=dev_warning_html(lang),
        OS_PICKER=os_picker_html(lang),
        DOWNLOAD_CARDS=download_cards_html(lang, base, app_dir),
        DOWNLOAD_NOTE=t(hub["download_note"]),
        PWA_LINK=t(hub["pwa_link"]),
        APP_CARDS=app_cards_html(lang, base, app_dir),
        SOURCE_NOTE=t(hub["source_note"]),
        PRINCIPLES_EYEBROW=t(hub["principles_eyebrow"]),
        PRINCIPLES_H2=t(hub["principles_h2"]),
        PRINCIPLES_LEAD=t(hub["principles_lead"]),
        PRINCIPLES=principles_html(lang),
        INSTALL_EYEBROW=t(hub["install_eyebrow"]),
        INSTALL_H2=t(hub["install_h2"]),
        INSTALL_LEAD=t(hub["install_lead"]),
        INSTALL_STEPS=install_steps_html(lang),
        PROJECTS_EYEBROW=t(hub["projects_eyebrow"]),
        PROJECTS_H2=t(hub["projects_h2"]),
        PROJECTS_LEAD=t(hub["projects_lead"]),
        PROJECTS=projects_html(lang),
        CTA_H2=t(hub["cta_h2"]),
        CTA_P=t(hub["cta_p"]),
        CTA_BTN=t(hub["cta_btn"]),
        FOOTER=footer_html(lang, home, app_dir),
    )
    head = head_html(
        lang, hub["title"], hub["desc"], canonical, alt_it, alt_en, alt_default,
        base, alt_path, hub["og_title"], hub["og_desc"], og_image, og_image_alt,
        hub_jsonld(lang),
    )
    return head + "\n" + body + "\n"


def app_page(lang, app):
    ui = UI[lang]
    d = app[lang]
    slug = app["slug"]
    if lang == "it":
        base, home, app_dir = "../", "../index.html", ""
        lang_href = "../en/app/%s.html" % slug
        alt_path = lang_href
        canonical = SITE + "/app/%s.html" % slug
        alt_it = canonical
        alt_en = SITE + "/en/app/%s.html" % slug
        alt_default = canonical
    else:
        base, home, app_dir = "../../", "../index.html", ""
        lang_href = "../../app/%s.html" % slug
        alt_path = lang_href
        canonical = SITE + "/en/app/%s.html" % slug
        alt_it = SITE + "/app/%s.html" % slug
        alt_en = canonical
        alt_default = alt_it

    chips = "".join("<li>%s</li>" % t(c) for c in d["chips"])
    features = "\n          ".join(
        '<li class="feature-card reveal">\n'
        '            <span class="feature-dot" aria-hidden="true"></span>\n'
        "            <h3>%s</h3>\n"
        "            <p>%s</p>\n"
        "          </li>" % (t(title), t(text))
        for title, text in d["features"]
    )
    steps = "\n            ".join(
        "<li>\n"
        '              <span class="step-nr" aria-hidden="true">%d</span>\n'
        "              <h3>%s</h3>\n"
        "              <p>%s</p>\n"
        "            </li>" % (index, t(title), t(text))
        for index, (title, text) in enumerate(d["steps"], 1)
    )
    specs = "\n          ".join(
        "<dt>%s</dt>\n          <dd>%s</dd>" % (t(label), t(value))
        for label, value in d["specs"]
    )

    body = render(
        APP_BODY,
        ASSET_V=ASSET_V,
        HEADER=header_html(lang, home, lang_href),
        TAGLINE=t(d["tagline"]),
        NAME=t(d["name"]),
        LEAD=t(d["lead"]),
        LIVE=a(app["live"]),
        REPO=a(app["repo"]),
        OPEN_APP=t(ui["open_app"]),
        HERO_DOWNLOAD=t(ui["hero_download"]),
        ARROW_DOWN=ARROW_DOWN,
        DOWNLOAD_EYEBROW=t(HUB[lang]["download_eyebrow"]),
        DOWNLOAD_H2=t(ui["download_h2_app"]),
        DOWNLOAD_LEAD=t(HUB[lang]["download_lead"]),
        DEV_WARNING=dev_warning_html(lang),
        OS_PICKER=os_picker_html(lang),
        DOWNLOAD_CARD=download_card_html(lang, app, base, app_dir, compact=True),
        DOWNLOAD_NOTE=t(HUB[lang]["download_note"]),
        PWA_LINK=t(HUB[lang]["pwa_link"]),
        PWA_HREF=a(home + "#install"),
        ARROW_SVG=ARROW_SVG,
        OPENS_NEW=t(ui["opens_new"]),
        FACTS=facts_html(lang, app),
        DOODLES=DOODLES,
        BASE=base,
        SLUG=slug,
        IMG_ALT=a(d["img_alt"]),
        ICON=a(app["icon"]),
        ACCENT=a(app["accent"]),
        SOFT=a(app["soft"]),
        SUMMARY=t(ui["summary"]),
        CHIPS=chips,
        FEATURES=features,
        LEARN_EYEBROW=t(ui["learn_eyebrow"]),
        LEARN_H2=t(ui["learn_h2"]),
        HOW_EYEBROW=t(ui["how_eyebrow"]),
        HOW_H2=t(ui["how_h2"]),
        STEPS=steps,
        SPECS_EYEBROW=t(ui["specs_eyebrow"]),
        SPECS_H2=t(ui["specs_h2"]),
        SPECS=specs,
        SOURCE_NOTE=t(ui["source_note_app"]),
        CTA_H2=t(("Prova %s adesso" if lang == "it" else "Try %s now") % d["name"]),
        CTA_P=t(ui["app_cta_p"]),
        REPOSITORY=t(ui["repository"]),
        FOOTER=footer_html(lang, home, app_dir, slug),
    )
    head = head_html(
        lang, d["name"] + " — Maestro Livio", d["lead"], canonical,
        alt_it, alt_en, alt_default, base, alt_path,
        d["name"] + " — Maestro Livio", d["lead"],
        SITE + "/assets/apps/%s/preview.jpg" % slug, d["img_alt"],
        app_jsonld(lang, app),
    )
    return head + "\n" + body + "\n"


def sitemap_xml():
    def entry(loc, it_url, en_url, priority):
        return (
            "  <url>\n"
            "    <loc>%s</loc>\n"
            "    <lastmod>%s</lastmod>\n"
            "    <changefreq>monthly</changefreq>\n"
            "    <priority>%s</priority>\n"
            '    <xhtml:link rel="alternate" hreflang="it" href="%s"/>\n'
            '    <xhtml:link rel="alternate" hreflang="en" href="%s"/>\n'
            '    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>\n'
            "  </url>\n" % (loc, TODAY, priority, it_url, en_url, it_url)
        )

    parts = [
        '<?xml version="1.0" encoding="UTF-8"?>\n',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n',
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n',
    ]
    parts.append(entry(SITE + "/", SITE + "/", SITE + "/en/", "1.0"))
    parts.append(entry(SITE + "/en/", SITE + "/", SITE + "/en/", "0.9"))
    for app in APPS:
        slug = app["slug"]
        parts.append(
            entry(
                SITE + "/app/%s.html" % slug,
                SITE + "/app/%s.html" % slug,
                SITE + "/en/app/%s.html" % slug,
                "0.8",
            )
        )
        parts.append(
            entry(
                SITE + "/en/app/%s.html" % slug,
                SITE + "/app/%s.html" % slug,
                SITE + "/en/app/%s.html" % slug,
                "0.7",
            )
        )
    parts.append("</urlset>\n")
    return "".join(parts)


NOT_FOUND = '''<!doctype html>
<html lang="it" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light">
  <meta name="theme-color" content="#f6f1e7">
  <meta name="robots" content="noindex">
  <title>Pagina non trovata — Maestro Livio</title>
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/assets/styles.css?v=11">
  <link rel="stylesheet" href="/assets/motion.css?v=11">
  <script>document.documentElement.classList.remove("no-js");document.documentElement.classList.add("js");</script>
</head>
<body>
  <a class="skip" href="#main">Vai al contenuto</a>
  <main id="main" class="error-page wrap">
    <span class="doodle doodle-star error-doodle" aria-hidden="true"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.5l2.6 5.6 6.1.8-4.5 4.2 1.2 6-5.4-3-5.4 3 1.2-6L3.3 8.9l6.1-.8L12 2.5z"/></svg></span>
    <p class="error-code">404</p>
    <h1>Questa pagina non c'è.</h1>
    <p class="error-lead">Forse il link è vecchio o l'indirizzo è scritto male. Torna alla home e scegli un laboratorio.</p>
    <p class="error-lead" lang="en"><strong>Page not found.</strong> The link may be old or mistyped. Go back home and choose a laboratory.</p>
    <div class="hero-actions error-actions">
      <a class="btn btn-primary" href="/">Torna alla home</a>
      <a class="btn btn-ghost" href="/en/" lang="en">English home</a>
    </div>
  </main>
  <script src="/assets/app.js?v=11" defer></script>
</body>
</html>
'''


def main():
    (ROOT / "app").mkdir(exist_ok=True)
    (ROOT / "en" / "app").mkdir(parents=True, exist_ok=True)

    written = []
    for lang in ("it", "en"):
        path = ROOT / ("index.html" if lang == "it" else "en/index.html")
        path.write_text(hub_page(lang), encoding="utf-8")
        written.append(path)

        for app in APPS:
            app_path = ROOT / ("app" if lang == "it" else "en/app") / ("%s.html" % app["slug"])
            app_path.write_text(app_page(lang, app), encoding="utf-8")
            written.append(app_path)

    (ROOT / "sitemap.xml").write_text(sitemap_xml(), encoding="utf-8")
    (ROOT / "404.html").write_text(NOT_FOUND, encoding="utf-8")

    print("Scritti %d file:" % len(written))
    for path in written:
        print("  " + str(path.relative_to(ROOT)))
    print("  sitemap.xml")
    print("  404.html")


if __name__ == "__main__":
    main()
