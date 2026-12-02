"""Template HTML condivisi. I segnaposto sono nella forma {{NOME}}."""

BRAND_SVG = '''<svg class="brand-mark" viewBox="0 0 64 64" aria-hidden="true" focusable="false">
        <rect width="64" height="64" rx="15" fill="#1f5c4a"/>
        <path d="M13 21.5c6.3-2.8 12.7-1.9 19 2.2v20.6c-6.3-4.1-12.7-5-19-2.2V21.5Z" fill="#f6f1e7"/>
        <path d="M51 21.5c-6.3-2.8-12.7-1.9-19 2.2v20.6c6.3-4.1 12.7-5 19-2.2V21.5Z" fill="#f6f1e7" opacity=".9"/>
        <path d="M32 23.7v20.6" stroke="#1f5c4a" stroke-width="2.2" stroke-linecap="round"/>
        <circle cx="47" cy="17" r="4.5" fill="#e8b64c"/>
      </svg>'''

ARROW_SVG = '''<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M7 17 17 7M9 7h8v8"/></svg>'''

ARROW_DOWN = '''<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 5v14m-6-6 6 6 6-6"/></svg>'''

DOODLES = '''<span class="doodle doodle-star" aria-hidden="true"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.5l2.6 5.6 6.1.8-4.5 4.2 1.2 6-5.4-3-5.4 3 1.2-6L3.3 8.9l6.1-.8L12 2.5z"/></svg></span>
            <span class="doodle doodle-ring" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><circle cx="12" cy="12" r="8"/></svg></span>
            <span class="doodle doodle-squiggle" aria-hidden="true"><svg viewBox="0 0 70 36" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round"><path d="M4 26c8-20 16 10 24-6s14 12 22-4 10 2 16 0"/></svg></span>
            <span class="doodle doodle-plus" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round"><path d="M12 4v16M4 12h16"/></svg></span>
            <span class="doodle doodle-heart" aria-hidden="true"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 21s-7.5-4.6-9.3-9A5.2 5.2 0 0 1 12 6.2 5.2 5.2 0 0 1 21.3 12c-1.8 4.4-9.3 9-9.3 9z"/></svg></span>'''

PRINCIPLE_ICONS = [
    '''<svg viewBox="0 0 24 24" focusable="false"><path d="M12 3v11m0 0 4-4m-4 4-4-4"/><path d="M5 16v2a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-2"/></svg>''',
    '''<svg viewBox="0 0 24 24" focusable="false"><circle cx="12" cy="5" r="2.2"/><path d="M12 8v6m0 0-3 6m3-6 3 6M6.5 10H12h5.5"/></svg>''',
    '''<svg viewBox="0 0 24 24" focusable="false"><path d="M12 3 5 6v5c0 4.5 2.9 8.4 7 10 4.1-1.6 7-5.5 7-10V6l-7-3Z"/><path d="m9 12 2 2 4-4"/></svg>''',
    '''<svg viewBox="0 0 24 24" focusable="false"><path d="m8 7-5 5 5 5M16 7l5 5-5 5M13.5 4l-3 16"/></svg>''',
]

OS_ICONS = {
    "windows": '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="3" y="4" width="8" height="7" rx="1"/><rect x="13" y="4" width="8" height="7" rx="1"/><rect x="3" y="13" width="8" height="7" rx="1"/><rect x="13" y="13" width="8" height="7" rx="1"/></svg>',
    "macos": '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/></svg>',
    "linux": '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="m7 9 3 3-3 3M13 15h4"/></svg>',
    "ios": '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/></svg>',
    "android": '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="6" y="7" width="12" height="13" rx="2"/><path d="M8 4l2 3M16 4l-2 3M9 11h.01M15 11h.01"/></svg>',
    "caa": '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/></svg>',
}

HEAD = '''<!doctype html>
<html lang="{{LANG}}" class="no-js" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light">
  <meta name="theme-color" content="#f6f1e7">
  <title>{{TITLE}}</title>
  <meta name="description" content="{{DESC}}">
  <link rel="canonical" href="{{CANONICAL}}">
  <link rel="alternate" hreflang="it" href="{{ALT_IT}}">
  <link rel="alternate" hreflang="en" href="{{ALT_EN}}">
  <link rel="alternate" hreflang="x-default" href="{{ALT_DEFAULT}}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="{{OG_LOCALE}}">
  <meta property="og:locale:alternate" content="{{OG_ALT}}">
  <meta property="og:site_name" content="Maestro Livio">
  <meta property="og:title" content="{{OG_TITLE}}">
  <meta property="og:description" content="{{OG_DESC}}">
  <meta property="og:url" content="{{CANONICAL}}">
  <meta property="og:image" content="{{OG_IMAGE}}">
  <meta property="og:image:alt" content="{{OG_IMAGE_ALT}}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{{BASE}}assets/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="{{BASE}}assets/icons/apple-touch-icon.png">
  <link rel="manifest" href="{{BASE}}manifest.webmanifest">
  <script>
  (function () {
    var root = document.documentElement;
    root.classList.remove("no-js");
    root.classList.add("js");
    try {
      if (/bot|crawl|spider|slurp|bingpreview|lighthouse/i.test(navigator.userAgent || "")) return;
      var q = new URLSearchParams(location.search);
      var pref = q.get("lang");
      if (pref === "it" || pref === "en") localStorage.setItem("ml-lang", pref);
      else pref = localStorage.getItem("ml-lang");
      var langs = navigator.languages || [];
      var primary = langs[0] || navigator.language || "en";
      var italian = /^it(-|$)/i.test(primary);
      var want = pref || (italian ? "it" : "en");
      if (want !== "{{LANG}}") location.replace("{{ALT_PATH}}" + (location.hash || ""));
    } catch (e) {}
  })();
  </script>
  <link rel="stylesheet" href="{{BASE}}assets/styles.css?v={{ASSET_V}}">
  <link rel="stylesheet" href="{{BASE}}assets/motion.css?v={{ASSET_V}}">
  {{JSONLD}}
</head>'''

HEADER = '''<a class="skip" href="#main">{{SKIP}}</a>

<header class="site-header" id="top">
  <div class="wrap header-inner">
    <a class="brand" href="{{HOME}}#top" aria-label="{{BRAND_ARIA}}">
      {{BRAND_SVG}}
      <span class="brand-text">
        <strong>Maestro Livio</strong>
        <span>{{BRAND_SUB}}</span>
      </span>
    </a>

    <nav class="site-nav" aria-label="{{NAV_ARIA}}">
      <a href="{{HOME}}#app">{{NAV_APPS}}</a>
      <a href="{{HOME}}#download">{{NAV_DOWNLOAD}}</a>
      <a href="{{HOME}}#principles">{{NAV_PRINCIPLES}}</a>
      <a href="{{HOME}}#install">{{NAV_INSTALL}}</a>
      <a href="{{HOME}}#projects">{{NAV_PROJECTS}}</a>
      <a class="nav-github" href="https://github.com/MaestroLivio" target="_blank" rel="noopener">
        GitHub
        {{ARROW_SVG}}
        <span class="sr-only">{{OPENS_NEW}}</span>
      </a>
    </nav>

    <div class="header-tools">
      <a class="lang-switch" href="{{LANG_HREF}}" data-set-lang="{{LANG_TARGET}}" hreflang="{{LANG_TARGET}}" lang="{{LANG_TARGET}}" aria-label="{{LANG_ARIA}}">{{LANG_LABEL}}</a>
    </div>
  </div>
</header>'''

FOOTER = '''<footer class="site-footer">
  <div class="wrap footer-grid">
    <div class="footer-brand">
      <p class="footer-title">Maestro Livio</p>
      <p>{{FOOTER_TEXT}}</p>
    </div>

    <nav aria-label="{{FOOTER_APPS_ARIA}}">
      <h2>{{FOOTER_APPS}}</h2>
      {{FOOTER_APP_LINKS}}
    </nav>

    <div class="footer-col">
      <h2>{{FOOTER_PROJECT}}</h2>
      <a href="{{HOME}}#principles">{{FOOTER_PRINCIPLES}}</a>
      <a href="{{HOME}}#install">{{FOOTER_INSTALL}}</a>
      <a href="{{HOME}}#projects">{{FOOTER_PROJECTS}}</a>
      <a href="https://github.com/MaestroLivio" target="_blank" rel="noopener">GitHub<span class="sr-only"> {{OPENS_NEW}}</span></a>
    </div>
  </div>

  <div class="wrap footer-bottom">
    <p>© <span id="year">2026</span> Livio Luppino. {{RIGHTS}}</p>
    <p>{{PRIVACY}}</p>
    <button class="motion-toggle" type="button" aria-pressed="false" data-motion-toggle data-label-pause="{{MOTION_PAUSE}}" data-label-play="{{MOTION_PLAY}}">{{MOTION_PAUSE}}</button>
  </div>
</footer>'''

HUB_BODY = '''<body>
  {{HEADER}}

  <main id="main">
    <section class="hero">
      <span class="hero-blob b1" aria-hidden="true"></span>
      <span class="hero-blob b2" aria-hidden="true"></span>
      <div class="wrap hero-grid">
        <div class="hero-copy">
          <p class="eyebrow"><span aria-hidden="true"></span> {{HERO_EYEBROW}}</p>
          <h1>{{HERO_H1}}</h1>
          <p class="lead">{{HERO_LEAD}}</p>
          <div class="hero-actions">
            <a class="btn btn-primary" href="#download" data-confetti>
              {{CTA_APPS}}
              {{ARROW_DOWN}}
            </a>
            <a class="btn btn-ghost" href="https://github.com/MaestroLivio" target="_blank" rel="noopener">
              {{CTA_GITHUB}}
              {{ARROW_SVG}}
              <span class="sr-only">{{OPENS_NEW}}</span>
            </a>
          </div>
          <ul class="hero-facts">
            {{FACTS}}
          </ul>
        </div>

        <div class="hero-art">
          <div class="playground">
            {{DOODLES}}
            <div class="stage">
              <span class="badge badge-1" aria-hidden="true">PWA</span>
              <span class="badge badge-2" aria-hidden="true">{{BADGE_OFFLINE}}</span>
              <span class="badge badge-3" aria-hidden="true">{{BADGE_ACCESSIBLE}}</span>
              {{STAGE_TILES}}
            </div>
          </div>
        </div>
      </div>
    </section>

    {{MARQUEE}}

    <section class="section apps" id="app">
      <div class="wrap">
        <header class="section-head">
          <p class="eyebrow"><span aria-hidden="true"></span> {{APPS_EYEBROW}}</p>
          <h2>{{APPS_H2}}</h2>
          <p class="section-lead">{{APPS_LEAD}}</p>
        </header>

        <section class="download-section" id="download" aria-labelledby="download-title">
          <header class="section-head download-head">
            <p class="eyebrow"><span aria-hidden="true"></span> {{DOWNLOAD_EYEBROW}}</p>
            <h2 id="download-title">{{DOWNLOAD_H2}}</h2>
            <p class="section-lead">{{DOWNLOAD_LEAD}}</p>
          </header>

          {{DEV_WARNING}}

          {{OS_PICKER}}

          <div class="dl-grid">
            {{DOWNLOAD_CARDS}}
          </div>

          <p class="download-note">{{DOWNLOAD_NOTE}} <a class="link-quiet" href="#install">{{PWA_LINK}}</a></p>
        </section>

        <div class="app-grid">
          {{APP_CARDS}}
        </div>

        <p class="source-note">{{SOURCE_NOTE}}</p>
      </div>
    </section>

    <section class="section principles" id="principles">
      <div class="wrap">
        <header class="section-head">
          <p class="eyebrow"><span aria-hidden="true"></span> {{PRINCIPLES_EYEBROW}}</p>
          <h2>{{PRINCIPLES_H2}}</h2>
          <p class="section-lead">{{PRINCIPLES_LEAD}}</p>
        </header>
        <ul class="principles-grid">
          {{PRINCIPLES}}
        </ul>
      </div>
    </section>

    <section class="section install" id="install">
      <div class="wrap">
        <div class="install-panel reveal">
          <div class="install-copy">
            <p class="eyebrow"><span aria-hidden="true"></span> {{INSTALL_EYEBROW}}</p>
            <h2>{{INSTALL_H2}}</h2>
            <p>{{INSTALL_LEAD}}</p>
          </div>
          <ol class="steps">
            {{INSTALL_STEPS}}
          </ol>
        </div>
      </div>
    </section>

    <section class="section projects" id="projects">
      <div class="wrap">
        <header class="section-head">
          <p class="eyebrow"><span aria-hidden="true"></span> {{PROJECTS_EYEBROW}}</p>
          <h2>{{PROJECTS_H2}}</h2>
          <p class="section-lead">{{PROJECTS_LEAD}}</p>
        </header>
        <ul class="project-list">
          {{PROJECTS}}
        </ul>
      </div>
    </section>

    <section class="section cta-section">
      <div class="wrap">
        <div class="cta-band reveal">
          <div>
            <h2>{{CTA_H2}}</h2>
            <p>{{CTA_P}}</p>
          </div>
          <a class="btn btn-ghost" href="#app" data-confetti>{{CTA_BTN}} {{ARROW_DOWN}}</a>
        </div>
      </div>
    </section>
  </main>

  {{FOOTER}}

  <script src="{{BASE}}assets/app.js?v={{ASSET_V}}" defer></script>
</body>
</html>'''

APP_BODY = '''<body>
  {{HEADER}}

  <main id="main">
    <section class="hero app-hero">
      <span class="hero-blob b1" aria-hidden="true"></span>
      <div class="wrap hero-grid">
        <div class="hero-copy">
          <p class="eyebrow"><span aria-hidden="true"></span> {{TAGLINE}}</p>
          <h1>{{NAME}}</h1>
          <p class="lead">{{LEAD}}</p>
          <div class="hero-actions">
            <a class="btn btn-primary" href="#download">
              {{HERO_DOWNLOAD}} {{ARROW_DOWN}}
            </a>
            <a class="btn btn-ghost" href="{{LIVE}}" target="_blank" rel="noopener">
              {{OPEN_APP}} {{ARROW_SVG}} <span class="sr-only">{{OPENS_NEW}}</span>
            </a>
          </div>
          <ul class="hero-facts">{{FACTS}}</ul>
        </div>

        <div class="hero-art">
          <div class="playground app-playground">
            {{DOODLES}}
            <figure class="app-hero-media">
              <img src="{{BASE}}assets/apps/{{SLUG}}/preview.jpg" alt="{{IMG_ALT}}" width="1200" height="900">
            </figure>
            <span class="floating-icon" aria-hidden="true">
              <img src="{{BASE}}assets/apps/{{SLUG}}/{{ICON}}" alt="" width="64" height="64">
            </span>
          </div>
        </div>
      </div>
    </section>

    <section class="section app-download" id="download" aria-labelledby="app-download-title">
      <div class="wrap">
        <div class="dl-panel reveal" style="--accent:{{ACCENT}}; --accent-soft:{{SOFT}}">
          <header class="section-head download-head">
            <p class="eyebrow"><span aria-hidden="true"></span> {{DOWNLOAD_EYEBROW}}</p>
            <h2 id="app-download-title">{{DOWNLOAD_H2}}</h2>
            <p class="section-lead">{{DOWNLOAD_LEAD}}</p>
          </header>
          {{DEV_WARNING}}
          {{OS_PICKER}}
          {{DOWNLOAD_CARD}}
          <p class="download-note">{{DOWNLOAD_NOTE}} <a class="link-quiet" href="{{PWA_HREF}}">{{PWA_LINK}}</a></p>
        </div>
      </div>
    </section>

    <section class="section app-detail" id="learn">
      <div class="wrap">
        <header class="section-head">
          <p class="eyebrow"><span aria-hidden="true"></span> {{LEARN_EYEBROW}}</p>
          <h2>{{LEARN_H2}}</h2>
        </header>

        <ul class="chips app-chips" style="--accent:{{ACCENT}}; --accent-soft:{{SOFT}}" aria-label="{{NAME}} — {{SUMMARY}}">{{CHIPS}}</ul>

        <ul class="feature-grid">
          {{FEATURES}}
        </ul>
      </div>
    </section>

    <section class="section app-detail" id="how-it-works">
      <div class="wrap">
        <header class="section-head">
          <p class="eyebrow"><span aria-hidden="true"></span> {{HOW_EYEBROW}}</p>
          <h2>{{HOW_H2}}</h2>
        </header>
        <ol class="steps-custom">{{STEPS}}</ol>
      </div>
    </section>

    <section class="section app-detail" id="specs">
      <div class="wrap">
        <header class="section-head">
          <p class="eyebrow"><span aria-hidden="true"></span> {{SPECS_EYEBROW}}</p>
          <h2>{{SPECS_H2}}</h2>
        </header>
        <dl class="app-specs">{{SPECS}}</dl>
        <p class="source-note">{{SOURCE_NOTE}}</p>
      </div>
    </section>

    <section class="section cta-section">
      <div class="wrap">
        <div class="cta-band reveal">
          <div>
            <h2>{{CTA_H2}}</h2>
            <p>{{CTA_P}}</p>
          </div>
          <div class="cta-actions">
            <a class="btn btn-ghost" href="{{LIVE}}" target="_blank" rel="noopener">{{OPEN_APP}} {{ARROW_SVG}}</a>
            <a class="btn btn-ghost" href="{{REPO}}" target="_blank" rel="noopener">{{REPOSITORY}} {{ARROW_SVG}}</a>
          </div>
        </div>
      </div>
    </section>
  </main>

  {{FOOTER}}

  <script src="{{BASE}}assets/app.js?v={{ASSET_V}}" defer></script>
</body>
</html>'''
