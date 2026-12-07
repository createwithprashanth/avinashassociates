#!/usr/bin/env python3
"""
Build the service landing pages for www.avinashassociates.com.

    python3 tools/build_services.py

Writes one <slug>.html per service into the site root (served at /<slug>
via "cleanUrls" in vercel.json). Content lives in tools/services_content.py;
this file holds only the page template and the JSON-LD.

Edit the content file, re-run this script and commit the generated HTML.
"""
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from services_content import SERVICES, UPDATED_ISO, UPDATED_HUMAN  # noqa: E402

SITE = "https://www.avinashassociates.com"
PHONE_E164 = "+919100130773"
PHONE_HUMAN = "+91 91001 30773"
WA = "https://wa.me/919100130773"
EMAIL = "avinashca153@gmail.com"
ORG_ID = SITE + "/#organization"

BY_SLUG = {s["slug"]: s for s in SERVICES}


def text(fragment: str) -> str:
    """HTML fragment -> plain text for JSON-LD."""
    t = re.sub(r"<[^>]+>", "", fragment)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def inr(n: int) -> str:
    s = str(n)
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:])
        head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts) + "," + tail


def schema(svc: dict) -> str:
    url = f"{SITE}/{svc['slug']}"
    service = {
        "@type": "Service",
        "@id": url + "#service",
        "name": svc["name"],
        "serviceType": svc["service_type"],
        "description": text(svc["answer"]),
        "url": url,
        "provider": {"@id": ORG_ID},
        "areaServed": svc.get("area_served", [
            {"@type": "City", "name": "Hyderabad"},
            {"@type": "AdministrativeArea", "name": "Telangana"},
            {"@type": "Country", "name": "India"},
        ]),
        "availableChannel": [
            {"@type": "ServiceChannel", "serviceLocation": {"@id": ORG_ID}},
            {"@type": "ServiceChannel", "serviceUrl": url, "servicePhone": PHONE_E164},
        ],
    }
    if svc.get("offers"):
        service["offers"] = [{
            "@type": "Offer",
            "name": o["name"],
            "priceCurrency": "INR",
            "priceSpecification": {
                "@type": "PriceSpecification", "priceCurrency": "INR",
                "minPrice": o["min"], "maxPrice": o["max"],
            },
        } for o in svc["offers"]]

    graph = [
        {
            "@type": "WebPage",
            "@id": url + "#webpage",
            "url": url,
            "name": svc["title"],
            "description": svc["meta"],
            "inLanguage": "en-IN",
            "isPartOf": {"@id": SITE + "/#website"},
            "about": {"@id": url + "#service"},
            "publisher": {"@id": ORG_ID},
            "datePublished": svc.get("published_iso", UPDATED_ISO),
            "dateModified": svc.get("updated_iso", UPDATED_ISO),
            "breadcrumb": {"@id": url + "#breadcrumb"},
            "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".sp-h1", ".sp-answer"]},
        },
        {
            "@type": "BreadcrumbList",
            "@id": url + "#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE + "/#services"},
                {"@type": "ListItem", "position": 3, "name": svc["name"], "item": url},
            ],
        },
        service,
        {
            "@type": "FAQPage",
            "@id": url + "#faq",
            "mainEntity": [{
                "@type": "Question", "name": text(q),
                "acceptedAnswer": {"@type": "Answer", "text": text(a)},
            } for q, a in svc["faqs"]],
        },
    ]
    body = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)
    return body.replace("</", "<\\/")


def wa_link(msg: str) -> str:
    return f"{WA}?text={quote(msg)}"


WA_ICON = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.7-.8-2-.9-.3-.1-.5-.1-.7.1-.2.3-.8.9-.9 1.1-.2.2-.3.2-.6.1-.3-.1-1.2-.5-2.3-1.4-.9-.8-1.4-1.7-1.6-2-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.7-.7 2-1.4.2-.7.2-1.2.2-1.4-.1-.1-.3-.2-.6-.3zM12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2z"/></svg>')


def nav() -> str:
    links = [("/#home", "Home"), ("/#services", "Services"), ("/#about", "About"),
             ("/#why-us", "Why Us"), ("/#process", "Process"), ("/#contact", "Contact"), ("/guides", "Guides")]
    desk = "\n".join(f'        <li><a href="{h}" class="nav-link">{t}</a></li>' for h, t in links)
    mob = "\n".join(f'      <li><a href="{h}" class="mobile-nav-link" style="--i:{i}">{t}</a></li>'
                    for i, (h, t) in enumerate(links))
    return f'''  <nav id="navbar" class="navbar scrolled" role="navigation" aria-label="Main navigation">
    <div class="nav-inner">
      <div class="nav-logo">
        <a href="/" class="nav-logo-link">
          <span class="nav-firm-name">M Avinash &amp; Associates</span>
          <span class="nav-firm-type">Chartered Accountants</span>
        </a>
      </div>
      <ul class="nav-links" role="list">
{desk}
        <li><a href="/tax-calculator" class="nav-link nav-link-calc">Tax Calculator</a></li>
      </ul>
      <div class="nav-right">
        <a href="/#contact" class="btn-consultation">Free Consultation</a>
        <button class="hamburger" id="hamburger" aria-label="Toggle navigation menu" aria-expanded="false" aria-controls="mobile-menu">
          <span class="ham-line"></span>
          <span class="ham-line"></span>
          <span class="ham-line"></span>
        </button>
      </div>
    </div>
  </nav>

  <div id="mobile-menu" class="mobile-menu" role="dialog" aria-label="Mobile navigation" aria-hidden="true">
    <ul class="mobile-nav-links" role="list">
{mob}
      <li><a href="/tax-calculator" class="mobile-nav-link" style="--i:7">Tax Calculator</a></li>
    </ul>
    <a href="/#contact" class="mobile-cta-btn">Free Consultation</a>
  </div>'''


def footer(current: str) -> str:
    cur = ' aria-current="page"'
    svc_links = "\n".join(
        f'            <li><a href="/{s["slug"]}"{cur if s["slug"] == current else ""}>{s["short"]}</a></li>'
        for s in SERVICES)
    return f'''  <footer class="sp-footer">
    <div class="sp-wrap">
      <div class="sp-footer-grid">
        <div>
          <p class="sp-footer-brand">M Avinash &amp; Associates</p>
          <p>ICAI-registered Chartered Accountants in Punjagutta, Hyderabad — serving individuals, startups, SMEs, companies and NRIs across India and abroad.</p>
        </div>
        <div>
          <h2>Services</h2>
          <ul>
{svc_links}
            <li><a href="/tax-calculator">Income Tax Calculator</a></li>
            <li><a href="/guides">Tax &amp; GST Guides</a></li>
          </ul>
        </div>
        <div>
          <h2>Visit or call</h2>
          <address>
            4th Floor, 401, Maruti Grandeur Building,<br>
            6-3-456/A/20, Dwarakapuri, Punjagutta,<br>
            Hyderabad, Telangana 500082<br>
            <a href="tel:{PHONE_E164}">{PHONE_HUMAN}</a><br>
            <a href="mailto:{EMAIL}">{EMAIL}</a><br>
            Mon–Sat, 11:00 AM – 5:30 PM IST
          </address>
        </div>
      </div>
      <div class="sp-footer-bottom">
        <p>This page gives general information, current as of {BY_SLUG[current].get("updated_human", UPDATED_HUMAN) if current in BY_SLUG else UPDATED_HUMAN}. Tax and company law change often — please consult a Chartered Accountant before acting on it.</p>
        <p>&copy; 2026 M Avinash &amp; Associates. All rights reserved.</p>
      </div>
    </div>
  </footer>'''


def render(svc: dict) -> str:
    url = f"{SITE}/{svc['slug']}"
    wa = wa_link(svc["wa_text"])
    facts = "\n".join(
        f'          <div class="sp-fact"><dt>{k}</dt><dd>{v}</dd></div>' for k, v in svc["facts"])
    sections = "\n\n".join(
        f'''          <section class="sp-section" id="{sid}">
            <h2>{h}</h2>
{body}
          </section>''' for sid, h, body in svc["sections"])
    faqs = "\n".join(
        f'''            <details>
              <summary>{q}</summary>
              <div><p>{a}</p></div>
            </details>''' for q, a in svc["faqs"])
    related = "\n".join(
        f'              <li><a href="/{r}">{BY_SLUG[r]["short"]} →</a></li>' for r in svc["related"])
    price = svc["price_box"]

    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <!-- Generated by tools/build_services.py — edit tools/services_content.py, not this file. -->
  <link rel="icon" type="image/png" sizes="48x48" href="/images/favicon-48.png">
  <link rel="apple-touch-icon" sizes="180x180" href="/images/apple-touch-icon.png">
  <script defer src="/_vercel/insights/script.js"></script>
  <title>{svc["title"]}</title>
  <meta name="description" content="{svc["meta"]}">
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="article">
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="M Avinash &amp; Associates">
  <meta property="og:locale" content="en_IN">
  <meta property="og:title" content="{svc["title"]}">
  <meta property="og:description" content="{svc["meta"]}">
  <meta property="og:image" content="{SITE}/images/og-image.jpg">
  <meta property="article:modified_time" content="{svc.get("updated_iso", UPDATED_ISO)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{svc["title"]}">
  <meta name="twitter:description" content="{svc["meta"]}">
  <meta name="twitter:image" content="{SITE}/images/og-image.jpg">
  <meta name="theme-color" content="#064E3B">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Raleway:wght@700;800&amp;family=Inter:wght@400;500;600;700&amp;display=swap" onload="this.onload=null;this.rel='stylesheet'">
  <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Raleway:wght@700;800&amp;family=Inter:wght@400;500;600;700&amp;display=swap"></noscript>
  <link rel="stylesheet" href="/css/variables.css">
  <link rel="stylesheet" href="/css/base.css">
  <link rel="stylesheet" href="/css/nav.css">
  <link rel="stylesheet" href="/css/responsive.css">
  <link rel="stylesheet" href="/css/service.css">
  <script type="application/ld+json">
{schema(svc)}
  </script>
</head>
<body class="sp-page">
  <a href="#main" class="skip-link">Skip to main content</a>

{nav()}

  <main id="main">
    <header class="sp-hero">
      <div class="sp-wrap">
        <nav class="sp-crumbs" aria-label="Breadcrumb">
          <ol>
            <li><a href="/">Home</a></li>
            <li><a href="/#services">Services</a></li>
            <li aria-current="page">{svc["short"]}</li>
          </ol>
        </nav>
        <p class="sp-eyebrow">{svc["eyebrow"]}</p>
        <h1 class="sp-h1">{svc["h1"]}</h1>
        <p class="sp-answer">{svc["answer"]}</p>
        <div class="sp-ctas">
          <a href="/#contact" class="sp-btn sp-btn-gold">Book a free consultation</a>
          <a href="{wa}" class="sp-btn sp-btn-wa" target="_blank" rel="noopener noreferrer">{WA_ICON} WhatsApp a CA</a>
        </div>
        <dl class="sp-facts">
{facts}
        </dl>
      </div>
    </header>

    <div class="sp-body">
      <div class="sp-wrap sp-grid">
        <article>
{sections}

          <section class="sp-section sp-faq" id="faq">
            <h2>Frequently asked questions</h2>
{faqs}
          </section>

          <p class="sp-meta">Last updated {svc.get("updated_human", UPDATED_HUMAN)} by the team at M Avinash &amp; Associates, Chartered Accountants, Punjagutta, Hyderabad. Fees shown are indicative professional fees; government fees, stamp duty and taxes are extra unless stated.</p>
        </article>

        <aside class="sp-aside" aria-label="Contact and related services">
          <div class="sp-card">
            <h2>{price["label"]}</h2>
            <p class="sp-price">{price["value"]}</p>
            <p>{price["note"]}</p>
            <a href="/#contact" class="sp-btn sp-btn-gold">Get an exact quote</a>
            <a href="{wa}" class="sp-btn sp-btn-wa" target="_blank" rel="noopener noreferrer">{WA_ICON} WhatsApp us</a>
            <a href="tel:{PHONE_E164}" class="sp-btn sp-btn-ghost">Call {PHONE_HUMAN}</a>
          </div>
          <div class="sp-card">
            <h2>Our office</h2>
            <address>
              M Avinash &amp; Associates<br>
              4th Floor, 401, Maruti Grandeur Building, Dwarakapuri, Punjagutta, Hyderabad 500082<br>
              Mon–Sat, 11 AM – 5:30 PM · Online across India
            </address>
          </div>
          <div class="sp-card">
            <h2>Related services</h2>
            <ul class="sp-related">
{related}
            </ul>
          </div>
        </aside>
      </div>
    </div>

    <section class="sp-band">
      <div class="sp-wrap">
        <h2>{svc["band_title"]}</h2>
        <p>Book a free 30-minute consultation with our CA team. We'll tell you exactly what's needed, what it costs and how long it takes — before you commit to anything.</p>
        <div class="sp-ctas">
          <a href="/#contact" class="sp-btn sp-btn-gold">Book a free consultation</a>
          <a href="{wa}" class="sp-btn sp-btn-wa" target="_blank" rel="noopener noreferrer">{WA_ICON} WhatsApp a CA</a>
        </div>
      </div>
    </section>
  </main>

{footer(svc["slug"])}

  <a href="{wa}" class="sp-float-wa" target="_blank" rel="noopener noreferrer" aria-label="Chat on WhatsApp">{WA_ICON.replace('width="18" height="18"', 'width="28" height="28"')}</a>

  <script src="/js/utils.js" defer></script>
  <script src="/js/nav.js" defer></script>
  <script src="/js/track.js" defer></script>
</body>
</html>
'''


def main() -> None:
    for svc in SERVICES:
        for r in svc["related"]:
            assert r in BY_SLUG, f"{svc['slug']}: unknown related slug {r}"
        out = ROOT / f"{svc['slug']}.html"
        out.write_text(render(svc), encoding="utf-8")
        words = len(text(render(svc).split("<main", 1)[1].split("</main>", 1)[0]).split())
        print(f"wrote {out.name:42s} ~{words} words")


if __name__ == "__main__":
    main()
