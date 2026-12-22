# -*- coding: utf-8 -*-
"""Seasonal landing page — Christmas & New Year Couscous Nights.

A one-off festive campaign page, reusing the site's shared layout (fonts,
header, footer) and existing CSS components (subhero, features, split, note,
book). Linked by direct URL / social, not added to the main navigation.
"""

import os, json
from urllib.parse import quote
import _layout as L
import _journal

SLUG = "couscous-nights-koh-phangan.html"
CANONICAL = f"{L.SITE_URL}/{SLUG}"
# Page first published with the festive campaign; dateModified tracks the last
# git commit of this generator (freshness), never earlier than the published date.
PUBLISHED = "2026-12-15"
HERO = "assets/uploads/moroccan-couscous-vegetables-dar-mansour-koh-phangan.jpg"
HERO_ALT = ("Moroccan couscous with slow-cooked vegetables, chickpeas and Tfaya "
            "served in a traditional dish at Dar Mansour, Koh Phangan")

_WA_MSG = ("Hello Dar Mansour! I'd like to reserve and pre-order for a Couscous "
           "Night (Christmas Eve, Dec 24 / New Year's Eve, Dec 31).")


def _events_jsonld():
    """Two Event objects (real, dated evenings at a known venue). No prices are
    published, so no offers are claimed."""
    place = {
        "@type": "Restaurant",
        "name": "Dar Mansour - Morocco's Kitchen",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Hin Kong Road, Sri Thanu area",
            "addressLocality": "Koh Phangan",
            "addressRegion": "Surat Thani",
            "postalCode": "84280",
            "addressCountry": "TH",
        },
    }
    organizer = {"@type": "Organization", "name": "Dar Mansour - Morocco's Kitchen",
                 "url": f"{L.SITE_URL}/"}
    img = f"{L.SITE_URL}/{HERO}"

    def ev(name, start, end, desc):
        return {
            "@context": "https://schema.org", "@type": "FoodEvent",
            # endDate = the venue's normal dinner close (19:00–22:30), so the
            # event has a defined window. performer and offers are intentionally
            # omitted: there is no live act, and no fixed price is published
            # (pre-order via WhatsApp) — Google lists them as optional only.
            "name": name, "startDate": start, "endDate": end,
            "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
            "eventStatus": "https://schema.org/EventScheduled",
            "location": place, "organizer": organizer, "image": img,
            "description": desc,
        }

    import json
    e1 = ev("Christmas Eve Couscous Night",
            "2026-12-24T19:00:00+07:00", "2026-12-24T22:30:00+07:00",
            "A warm and relaxed Christmas Eve inspired by Moroccan hospitality — "
            "generous flavours, sharing and time spent with family and friends.")
    e2 = ev("New Year's Eve Couscous Night",
            "2026-12-31T19:00:00+07:00", "2026-12-31T22:30:00+07:00",
            "One last Moroccan feast before welcoming 2027 — an evening of "
            "couscous, sharing and good company at Dar Mansour.")
    return (f'<script type="application/ld+json">{json.dumps(e1, ensure_ascii=False)}</script>'
            f'<script type="application/ld+json">{json.dumps(e2, ensure_ascii=False)}</script>')


def _article_jsonld():
    """Article schema for the festive landing page (house-published editorial),
    with machine-readable dates. Clears the 'missing Article schema' / 'missing
    machine-readable dates' audit flags and strengthens AI discoverability."""
    site = L.SITE_URL
    mod = _journal._git_mod_date(os.path.abspath(__file__)) or PUBLISHED
    if mod < PUBLISHED:
        mod = PUBLISHED
    org = {
        "@type": "Organization",
        "@id": f"{site}/#organization",
        "name": "Dar Mansour - Morocco's Kitchen",
        "url": f"{site}/",
        "logo": {"@type": "ImageObject",
                 "url": f"{site}/assets/logo/dar-mansour-logo-green.png"},
        "sameAs": _journal.SAME_AS,
    }
    data = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": "Christmas & New Year Couscous Nights in Koh Phangan",
        "description": ("Two festive Couscous Nights at Dar Mansour, Koh Phangan "
                        "— Christmas Eve and New Year's Eve."),
        "image": f"{site}/{HERO}",
        "datePublished": f"{PUBLISHED}T09:00:00+07:00",
        "dateModified": f"{mod}T09:00:00+07:00",
        "author": org,
        "publisher": org,
        "mainEntityOfPage": CANONICAL,
        "articleSection": "Festive Season",
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def render():
    wa_href = f"{L.WA}?text={quote(_WA_MSG)}"
    A = L.ARROW

    body = L.subhero(
        "Festive Season · Koh Phangan",
        "Christmas &amp; New Year Couscous Nights in Koh Phangan",
        "Two special evenings. One Moroccan tradition.",
        HERO, HERO_ALT)

    # Intro
    body += '''
<section class="section">
  <div class="wrap wrap--narrow center reveal">
    <div class="divider"><span>◇◇◇</span></div>
    <p class="lead" style="margin-top:1.4rem;">Spending the festive season in Koh Phangan?</p>
    <p>This year, Dar Mansour &ndash; Morocco&rsquo;s Kitchen in Hin Kong, Koh Phangan is adding two special Couscous Nights to celebrate Christmas Eve and New Year&rsquo;s Eve through the warmth of Moroccan hospitality.</p>
  </div>
</section>'''

    # The two evenings — dark festive band
    body += '''
<section class="section band-dark">
  <div class="wrap">
    <div class="center reveal" style="margin-bottom:2.6rem;">
      <span class="eyebrow">Two Festive Evenings</span>
      <h2 style="margin-top:.8rem;">Save the Dates</h2>
    </div>
    <div class="features">
      <div class="feature reveal">
        <span class="feature__num">Thursday, December 24</span>
        <h3>Christmas Eve</h3>
        <p>A warm and relaxed Christmas Eve inspired by Moroccan hospitality &mdash; generous flavours, sharing and time spent with family and friends.</p>
      </div>
      <div class="feature reveal" data-delay="1">
        <span class="feature__num">Thursday, December 31</span>
        <h3>New Year&rsquo;s Eve</h3>
        <p>One last Moroccan feast before welcoming 2027 &mdash; an evening of couscous, sharing and good company at Dar Mansour.</p>
      </div>
    </div>
    <div class="center reveal" style="margin-top:2.8rem;">
      <a class="btn btn--light" href="''' + wa_href + '''" target="_blank" rel="noopener">''' + L.WA_ICON + ''' Reserve &amp; Pre-order My Evening</a>
    </div>
  </div>
</section>'''

    # Choose your couscous
    body += '''
<section class="section">
  <div class="wrap">
    <div class="center reveal" style="margin-bottom:2.6rem;">
      <span class="eyebrow">On the Table</span>
      <h2 style="margin-top:.8rem;">Choose Your Couscous</h2>
    </div>
    <div class="features">
      <div class="feature reveal">
        <h3>Couscous Beldi</h3>
        <span class="festive-price" style="display:block;color:var(--green);font-weight:700;letter-spacing:.02em;margin:.15rem 0 .7rem;">&#3647;540 <span style="color:var(--muted);font-weight:400;font-size:.9em;">per guest</span></span>
        <p>Tender chuck roll beef slow-cooked for over 5 hours, served with six vegetables over light hand-rolled couscous, with chickpeas, warm spiced broth and homemade Tfaya &mdash; slow-caramelised onions and raisins with cinnamon and honey.</p>
      </div>
      <div class="feature reveal" data-delay="1">
        <h3>Couscous Darna</h3>
        <span class="festive-price" style="display:block;color:var(--green);font-weight:700;letter-spacing:.02em;margin:.15rem 0 .7rem;">&#3647;480 <span style="color:var(--muted);font-weight:400;font-size:.9em;">per guest</span></span>
        <p>Six vegetables, each cooked separately in its own pot and spice blend, served over light hand-rolled couscous with chickpeas, warm broth and homemade Tfaya.</p>
      </div>
    </div>
    <div class="wrap--narrow note reveal" style="margin:2.6rem auto 0;">
      <p>Our couscous is hand-rolled and steamed four times in a traditional couscoussi&egrave;re, following the slow preparation at the heart of Moroccan couscous tradition.</p>
    </div>
  </div>
</section>'''

    # A table made for sharing — split with the couscous photo
    body += f'''
<section class="section" style="padding-top:0;">
  <div class="wrap">
    <div class="split reveal">
      <div class="split__media">
        <img src="{L._webp(HERO)}" alt="{HERO_ALT}" loading="lazy">
        <span class="tag">Dar Mansour &middot; Hin Kong</span>
      </div>
      <div class="split__text">
        <span class="eyebrow">Moroccan Hospitality</span>
        <h2>A Table Made for Sharing</h2>
        <p>Whether you&rsquo;re celebrating with family, friends or travelling companions, these two evenings are about what Moroccan hospitality does best: bringing people together through warmth, generosity and the pleasure of sharing.</p>
        <a class="textlink" href="moroccan-menu-koh-phangan.html">Discover the menu {A}</a>
      </div>
    </div>
  </div>
</section>'''

    # Reservations CTA (festive, with event dates — not the standard hours line)
    body += f'''
<section class="section book">
  <div class="wrap wrap--narrow reveal">
    <span class="eyebrow">Reservations &amp; Pre-orders</span>
    <h2>Christmas Eve &amp; New Year&rsquo;s Eve at Dar Mansour</h2>
    <p class="lead">December 24 &amp; December 31. Reserve your table and pre-order your couscous via WhatsApp.</p>
    <div class="book__actions">
      <a class="btn btn--primary" href="{wa_href}" target="_blank" rel="noopener">{L.WA_ICON} Reserve via WhatsApp</a>
      <a class="btn btn--ghost" href="https://share.google/Rp8YllnPe9Z9E9Va0" target="_blank" rel="noopener">Get Directions</a>
    </div>
    <p class="book__meta">Dar Mansour &ndash; Morocco&rsquo;s Kitchen &middot; Moroccan restaurant in Hin Kong, Koh Phangan &middot; Reservations &amp; pre-orders via WhatsApp: +66 82 276 7757</p>
  </div>
</section>'''

    body += _events_jsonld() + _article_jsonld()

    return L.page(
        "Christmas &amp; New Year Couscous Nights | Dar Mansour Koh Phangan",
        "Two festive Couscous Nights at Dar Mansour, Koh Phangan — Christmas Eve &amp; New Year's Eve. Slow-cooked couscous, Beldi or Darna. Reserve via WhatsApp.",
        SLUG, body, og_image=HERO, body_class="festive")
