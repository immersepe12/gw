"""Nine Pillars of Wellness: the one source of truth for the homepage section, /nine-pillars/, the
Wellness Education Center and the "How this service supports your wellness" block on service pages.

Pillars, services and goals are as approved by Genevieve Bautista, RN (WhatsApp, 2026-12-11).
Services that have a page link to it and show its live status (available / planned). Programs with no page
yet (orthopedics, corporate wellness, telehealth, ...) are shown with a planned label (labels per Genevieve, 11 Dec), never as bookable.
"""

# Brand identity (Genevieve, HBOT website group, 13 and 15 Dec 2026). One place to swap wording.
PURPOSE = "No Family Left Behind"
PHILOSOPHY = "Nine Pillars of Wellness"
MOVEMENT = "Live the Nine"
COMMUNITY = "The GW Wellness Circle"
TAGLINE = "Live Well. Age Well. Thrive Together."
PHILOSOPHY_LINE = "Nine Pillars. One Life. Every Generation."
# Genevieve's suggested credit (15 Dec). Still needs Dr. Bahia's approval: change it here only.
BAHIA_CREDIT = ("Generations Wellness's Nine Pillars of Wellness framework was developed under the leadership of "
                "Dr. Rajwinder Singh Bahia.")
# Community commitment only: no outreach assistance or eligibility is described until programs are confirmed.
PURPOSE_NOTE = ("No Family Left Behind is our community commitment. Details of any community programs will be "
                "shared once those programs are confirmed.")

# service keys match build_pages.SERVICES
SERVICE_URL = {
    "hbot": "/hyperbaric-oxygen-therapy/", "physical-therapy": "/physical-therapy/", "wound-care": "/wound-care/",
    "pain-management": "/pain-management/", "iv-therapy": "/iv-therapy/", "counseling": "/counseling/",
    "pediatric-speech-therapy": "/pediatric-speech-therapy/", "occupational-therapy": "/occupational-therapy/",
    "hearing-screening": "/hearing-screening/", "vision-screening": "/vision-screening/",
    "pediatric-therapy": "/pediatric-therapy/", "weight-management": "/weight-management/",
}

I = 'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"'
ICONS = {
    "physical": f'<svg {I}><path d="M3 12h4l3-8 4 16 3-8h4"/></svg>',
    "emotional": f'<svg {I}><path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/></svg>',
    "intellectual": f'<svg {I}><path d="M3 5h6a3 3 0 0 1 3 3v12a2 2 0 0 0-2-2H3z"/><path d="M21 5h-6a3 3 0 0 0-3 3v12a2 2 0 0 1 2-2h7z"/></svg>',
    "social": f'<svg {I}><circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.5"/><path d="M15.5 14.6A5 5 0 0 1 21 20"/></svg>',
    "spiritual": f'<svg {I}><path d="M12 3c3 4 5 6.5 5 10a5 5 0 0 1-10 0c0-3.5 2-6 5-10z"/><path d="M12 13v5"/></svg>',
    "occupational": f'<svg {I}><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5h6v2M3 13h18"/></svg>',
    "environmental": f'<svg {I}><path d="M3 11l9-7 9 7v9H3z"/><path d="M9 20v-6h6v6"/></svg>',
    "financial": f'<svg {I}><circle cx="12" cy="12" r="9"/><path d="M15 9h-4a2 2 0 0 0 0 4h2a2 2 0 0 1 0 4H9M12 6.5V9M12 17v1.5"/></svg>',
    "nutritional": f'<svg {I}><path d="M5 19c0-9 6-14 15-14 0 9-5 15-14 15z"/><path d="M5 19l8-8"/></svg>',
}

# (slug, name, goal, goal_short_for_finder, services, other_programs, extra_links, guide_urls)
#   services: service keys (linked, with live status)
#   other: (label, tag) programs without a page
#   links: (label, url, tag) non-service pages (pricing, education)
#   guides: hand-picked education articles in addition to the services' own guides
PILLARS = [
    ("physical", "Physical Wellness", "Recovery, mobility, strength and physical function",
     "Recover, move better and get stronger",
     ["hbot", "physical-therapy", "wound-care", "pain-management", "iv-therapy"],
     [("Orthopedics", "Planned Service")], [], []),
    ("emotional", "Emotional Wellness", "Emotional resilience, stress management and coping skills",
     "Manage stress and build coping skills",
     ["counseling", "pain-management"],
     [], [], ["/counseling/chronic-illness-and-pain/", "/counseling/stress/"]),
    ("intellectual", "Intellectual Wellness", "Communication, learning and informed health decisions",
     "Communicate, learn and make informed health decisions",
     ["pediatric-speech-therapy", "occupational-therapy", "hearing-screening", "vision-screening"],
     [], [("Patient education", "/wellness-education/", "Available")], []),
    ("social", "Social Wellness", "Meaningful relationships, communication and community participation",
     "Strengthen relationships and take part in community life",
     ["counseling", "pediatric-therapy"],
     [("Family education", "Planned program"), ("Corporate wellness", "Planned Program")], [],
     ["/counseling/teens-and-children/"]),
    ("spiritual", "Spiritual Wellness", "Purpose, personal values, hope and meaning",
     "Find purpose, hope and meaning",
     ["counseling"],
     [("Compassionate care", "Our approach"), ("Individualized goal setting", "Our approach")], [],
     ["/counseling/grief-and-life-transitions/"]),
    ("occupational", "Occupational Wellness", "Independence, productivity and return to daily activities",
     "Get back to work and daily activities",
     ["physical-therapy", "occupational-therapy", "pain-management"],
     [("Orthopedics", "Planned Service"), ("Corporate wellness", "Planned Program")], [], []),
    ("environmental", "Environmental Wellness", "Safer, more accessible living and working environments",
     "Make home and work safer and easier to get around",
     ["occupational-therapy"],
     [("Home safety guidance", "Planned program"), ("Telehealth", "Planned Virtual Care")],
     [("Fall-prevention education", "/physical-therapy/balance-and-fall-prevention/", "Guide")],
     ["/physical-therapy/balance-and-fall-prevention/"]),
    ("financial", "Financial Wellness", "Understanding healthcare expenses and making informed financial decisions",
     "Understand costs before care",
     [],
     [("Self-pay packages", "Call for details"), ("Insurance participation", "Planned"),
      ("Membership options", "Membership Program in Development")],
     [("Transparent self-pay pricing", "/self-pay-pricing/", "Guide"), ("Cost estimates", "/cost/", "Guide"),
      ("Insurance questions", "/insurance-and-payment/", "Guide")],
     ["/self-pay-pricing/", "/cost/", "/insurance-and-payment/", "/physical-therapy/cost/"]),
    ("nutritional", "Nutritional Wellness", "Sustainable eating habits and individualized weight-management goals",
     "Build sustainable eating habits and reach a healthy weight",
     ["weight-management"],
     [("Nutrition education", "Planned program"), ("Lifestyle counseling", "Planned program")], [], []),
]

DISCLAIMER = ("The nine pillars describe how we think about whole-person care. They are not a diagnosis, a treatment "
              "plan or a promise of results. Services marked planned are not yet accepting appointments. Whether a "
              "service is right for you is decided with a licensed clinician. In an emergency, call 911.")


def _tag(cls, text):
    return f'<span class="status-tag status-tag--{cls}">{text}</span>'


def _service_items(p, names, status_of, track=True):
    slug, _, _, _, services, other, links, _ = p
    out = []
    for k in services:
        st = status_of(k)
        cls = "available" if st == "available" else "planned"
        label = "Now Accepting Appointments" if st == "available" else "Planned Service"
        out.append(f'<li><a href="{SERVICE_URL[k]}" data-track="pillar_service" data-pillar="{slug}">{names[k]}</a> '
                   f'{_tag(cls, label)}</li>')
    for label, url, tag in links:
        out.append(f'<li><a href="{url}" data-track="pillar_service" data-pillar="{slug}">{label}</a> '
                   f'{_tag("info", tag)}</li>')
    for label, tag in other:
        out.append(f'<li>{label} {_tag("info" if tag == "Our approach" else "planned", tag)}</li>')
    return "\n".join("              " + x for x in out)


AVAILABLE_CTA = {"physical-therapy": ("Adult Physical Therapy", "Call to Schedule"),
                 "hbot": ("Hyperbaric Oxygen Therapy", "Call to Schedule")}
FINDER_NOTE = ("This tool is for education only. It does not diagnose a condition or recommend a treatment. "
               "A licensed clinician decides whether a treatment is appropriate for you. Your choices stay on this page; nothing is saved or sent.")


def finder_html(names, status_of, kicker="Start With You"):
    """'What Are Your Wellness Goals?' chips plus one result card per pillar (available vs planned split)."""
    goals = "\n".join(f'''          <label class="goal-chip"><input type="checkbox" name="goal" value="{s}" data-track="goal_select" data-pillar="{s}"><span>{gs}</span></label>'''
                      for s, n, g, gs, *_r in PILLARS)
    cards = []
    for p in PILLARS:
        slug, name, goal, _, services, other, links, _ = p
        avail = [k for k in services if status_of(k) == "available"]
        planned = [k for k in services if status_of(k) != "available"]
        av_li = []
        for k in avail:
            label, cta = AVAILABLE_CTA.get(k, (names[k], "Call to Schedule"))
            av_li.append(f'<li><a href="{SERVICE_URL[k]}">{label}</a> — <a href="tel:+13692220979" data-track="finder_request" data-pillar="{slug}">{cta}</a></li>')
        if not av_li:
            av_li.append("<li>None of the services for this goal are accepting appointments yet.</li>")
        pl_li = [f'<li><a href="{SERVICE_URL[k]}">{names[k]}</a></li>' for k in planned]
        pl_li += [f"<li>{lbl}</li>" for lbl, tag in other if tag != "Our approach"]
        res = "".join(f'<li><a href="{u}">{l}</a></li>' for l, u, _t in links)
        res_block = f'\n          <p class="gr-label">Helpful resources</p>\n          <ul>{res}</ul>' if res else ""
        pl_block = (f'\n          <p class="gr-label">Explore our planned services.</p>\n          <ul>{"".join(pl_li)}</ul>' if pl_li else "")
        cards.append(f'''        <article class="goal-result" data-pillar="{slug}" aria-label="{name}">
          <p class="kicker">Your Wellness Goals</p>
          <h3>{goal}</h3>
          <p class="small">{name}</p>
          <p class="gr-label">Explore our available services.</p>
          <ul>{"".join(av_li)}</ul>{res_block}{pl_block}
          <div class="gr-actions">
            <a class="btn btn--primary btn--sm" href="tel:+13692220979" data-track="finder_callback" data-pillar="{slug}">Call to Schedule</a>
            <a class="btn btn--secondary btn--sm" href="tel:+13692220979" data-track="finder_opening" data-pillar="{slug}">Call to Join the Opening List</a>
          </div>
        </article>''')
    return f'''
    <section class="section" id="goals" aria-labelledby="goals-h" data-finder>
      <div class="container">
        <div class="section-head">
          <p class="kicker">{kicker}</p>
          <h2 id="goals-h">What Are Your Wellness Goals?</h2>
          <span class="gold-rule"></span>
        </div>
        <p>Choose one or more goals to see the services that support them.</p>
        <fieldset class="goal-finder" data-goal-finder>
          <legend class="visually-hidden">Wellness goals</legend>
{goals}
        </fieldset>
        <p class="goal-status small" role="status" aria-live="polite" data-goal-status>Showing services for all nine goals.</p>
        <button type="button" class="btn btn--secondary btn--sm" data-goal-reset hidden>Clear my goals</button>
        <div class="goal-results" data-goal-results>
{chr(10).join(cards)}
        </div>
        <p class="small disclaimer finder-note">{FINDER_NOTE}</p>
      </div>
    </section>
'''


def home_section():
    cards = "\n".join(f'''          <li>
            <a class="pillar-card" href="/nine-pillars/#{s}" data-track="pillar_click" data-pillar="{s}">
              <span class="pillar-num" aria-hidden="true">{i:02d}</span>
              <span class="pillar-icon">{ICONS[s]}</span>
              <strong>{n}</strong>
              <span class="pillar-goal">{g}</span>
            </a>
          </li>''' for i, (s, n, g, *_rest) in enumerate(PILLARS, 1))
    return f'''<!-- pillars -->
    <section class="section section--card-bg pillars-home" id="nine-pillars" aria-labelledby="pillars-h">
      <div class="container">
        <div class="section-head">
          <img class="pillars-logo" src="/assets/img/logo-gw-160.webp" alt="" width="72" height="72" loading="lazy">
          <p class="kicker">Nine Pillars. One Integrated Approach to Wellness.</p>
          <h2 id="pillars-h">Our Nine Pillars of Wellness</h2>
          <span class="gold-rule"></span>
        </div>
        <div class="prose">
          <p class="pillars-credit"><strong>{BAHIA_CREDIT}</strong></p>
          <p>At Generations Wellness, we believe that true wellness extends beyond physical health. It encompasses how you feel, think, move, connect, work, and live.</p>
          <p>Our approach is guided by nine interconnected pillars of wellness, bringing together physician-led medical care, rehabilitation, preventive health, and supportive wellness services under one roof as our programs expand.</p>
          <p>From childhood development to adulthood, recovery, and healthy aging, our commitment is to understand your individual needs and help you pursue a healthier, more independent, and fulfilling life.</p>
        </div>
        <ul class="pillars-grid pillars-grid--cards" role="list">
{cards}
        </ul>
        <p class="pillars-tagline">{PHILOSOPHY_LINE}</p>
        <div class="hero-actions pillars-actions">
          <a class="btn btn--primary" href="/nine-pillars/" data-track="pillar_cta">Explore Our 9 Pillars</a>
          <a class="btn btn--secondary" href="/live-the-nine/" data-track="pillar_cta">Live the Nine</a>
          <a class="btn btn--secondary" href="/contact/" data-track="pillar_cta">Contact Our Team</a>
        </div>
      </div>
    </section>
    <!-- /pillars -->'''


def pillars_page(names, status_of):
    blocks = []
    for i, p in enumerate(PILLARS, 1):
        s, n, g = p[0], p[1], p[2]
        blocks.append(f'''      <article class="pillar-block" id="{s}" data-pillar="{s}" aria-labelledby="{s}-h">
        <div class="pillar-head">
          <span class="pillar-icon">{ICONS[s]}</span>
          <div>
            <p class="kicker">Pillar {i:02d}</p>
            <h3 id="{s}-h">{n}</h3>
            <p class="pillar-goal"><strong>Goal:</strong> {g}</p>
          </div>
        </div>
        <p class="small"><strong>Services and programs that support it</strong></p>
        <ul class="pillar-services">
{_service_items(p, names, status_of)}
        </ul>
      </article>''')
    return f'''
{finder_html(names, status_of)}
    <section class="section section--card-bg" id="pillars" aria-label="The nine pillars">
      <div class="container pillar-list">
{chr(10).join(blocks)}
      </div>
    </section>

    <section class="section">
      <div class="container prose">
        <p class="small disclaimer"><strong>Please note:</strong> {DISCLAIMER}</p>
      </div>
    </section>
'''


def service_section(key, name, names, status_of):
    rel = [p for p in PILLARS if key in p[4]]
    if not rel:
        return ""
    items = "\n".join(f'''          <li>
            <a class="pillar-mini" href="/nine-pillars/#{p[0]}" data-track="pillar_click" data-pillar="{p[0]}">
              <span class="pillar-icon">{ICONS[p[0]]}</span>
              <span><strong>{p[1]}</strong><br><span class="pillar-goal">{p[2]}</span></span>
            </a>
          </li>''' for p in rel)
    planned = "" if status_of(key) == "available" else (
        f' {name} is a planned service and is not yet accepting appointments.')
    return f'''
    <section class="section pillars-service" aria-labelledby="pw-h">
      <div class="container">
        <p class="kicker">Our 9 Pillars of Wellness</p>
        <h2 id="pw-h">How {name} Supports Your Wellness</h2>
        <p>{name} is part of our whole-person approach. It supports these pillars of wellness, and works alongside our other services when your care involves more than one.{planned}</p>
        <ul class="pillars-mini" role="list">
{items}
        </ul>
        <p class="small"><a href="/nine-pillars/">See all nine pillars</a></p>
      </div>
    </section>
'''


# Each adult PT article sits under exactly one pillar in the Education Center (Genevieve, round 5).
PT_PILLAR = {"sports-injuries": "occupational", "balance-and-fall-prevention": "environmental",
             "cost": "financial", "no-referral-direct-access": "intellectual"}  # all others: physical


def edu_center(pages, names, esc, strip_tags):
    by_url = {p["url"]: p for p in pages}
    def kids(hub):
        return sorted([p for p in pages if p["url"] != hub and p["url"].startswith(hub)
                       and p["url"][len(hub):].strip("/").count("/") == 0 and p.get("lang") != "es"],
                      key=lambda p: p["url"])
    learn = [p for p in pages if p["url"].startswith("/learn/") and p["url"] != "/learn/"]
    sections = []
    for i, p in enumerate(PILLARS, 1):
        s, n, g, _, services, _, _, guides = p
        groups = []
        for k in services:
            hub = SERVICE_URL[k]
            ks = kids(hub) if k != "hbot" else sorted(learn, key=lambda p: p["url"])
            if k == "physical-therapy":
                ks = [x for x in ks if PT_PILLAR.get(x["url"].strip("/").split("/")[-1], "physical") == s]
                if not ks:
                    continue
            else:
                ks = [x for x in ks if x["url"] not in guides and not x["url"].startswith("/physical-therapy/")][:6]
            li = "\n".join(f'              <li><a href="{x["url"]}">{esc(x.get("card_title") or strip_tags(x["h1"]))}</a></li>' for x in ks)
            more = f'              <li><a class="more" href="{hub if k != "hbot" else "/learn/"}">{names[k]}: all guides</a></li>'
            groups.append(f'''          <div class="edu-group">
            <p class="edu-group-title">{names[k]}</p>
            <ul>
{li}
{more}
            </ul>
          </div>''')
        guides = guides + [f"/physical-therapy/{a}/" for a, ps in PT_PILLAR.items() if ps == s
                           and f"/physical-therapy/{a}/" not in guides and "physical-therapy" not in services]
        picked = [by_url[u] for u in guides if u in by_url]
        if picked:
            li = "\n".join(f'              <li><a href="{x["url"]}">{esc(x.get("card_title") or strip_tags(x["h1"]))}</a></li>' for x in picked)
            groups.insert(0, f'''          <div class="edu-group">
            <p class="edu-group-title">Start here</p>
            <ul>
{li}
            </ul>
          </div>''')
        sections.append(f'''      <section class="edu-pillar" id="{s}" aria-labelledby="edu-{s}-h">
        <div class="pillar-head">
          <span class="pillar-icon">{ICONS[s]}</span>
          <div>
            <p class="kicker">Pillar {i:02d}</p>
            <h2 id="edu-{s}-h">{n}</h2>
            <p class="pillar-goal">{g}. <a href="/nine-pillars/#{s}">Services for this pillar</a></p>
          </div>
        </div>
        <div class="edu-groups">
{chr(10).join(groups)}
        </div>
      </section>''')
    jump = "\n".join(f'          <li><a href="#{p[0]}">{p[1]}</a></li>' for p in PILLARS)
    return f'''
    <section class="section">
      <div class="container">
        <nav class="pillar-jump" aria-label="Jump to a pillar">
          <ul>
{jump}
          </ul>
        </nav>
      </div>
    </section>
    <section class="section section--card-bg">
      <div class="container edu-list">
{chr(10).join(sections)}
      </div>
    </section>
    <section class="section">
      <div class="container prose">
        <p class="small disclaimer"><strong>Please note:</strong> These guides are general education, not medical advice. {DISCLAIMER}</p>
      </div>
    </section>
'''


# ---------------------------------------------------------------- brand round (Genevieve, 13-15 Dec 2026)
def tbc(text="To be confirmed"):
    return f'<span class="tbc">{text}</span>'


# Pre-launch (Dec 2026): photo, video, caption and transcript placeholders are hidden. Set True to show them.
SHOW_PLACEHOLDERS = False


def photo_slot(label, who):
    """Placeholder for an approved photo. Nothing is shown until the clinic supplies an authorized image."""
    if not SHOW_PLACEHOLDERS:
        return ""
    return (f'<div class="photo-slot" role="img" aria-label="Photo placeholder: {label} of {who}, coming soon">'
            f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>'
            f'{tbc(label.capitalize() + " coming soon")}</div>')


def video_slot(slug, title, presenter):
    """A planned video: frame, caption line and transcript, all placeholders until the video is approved."""
    if not SHOW_PLACEHOLDERS:
        return ""
    return f'''<figure class="video-slot" id="video-{slug}" aria-labelledby="video-{slug}-t">
            <div class="video-frame" role="img" aria-label="Video placeholder: {title}, coming soon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M10 8.5v7l6-3.5z"/></svg>
              {tbc("Video coming soon")}
            </div>
            <figcaption>
              <strong id="video-{slug}-t">{title}</strong>
              <span>Presented by {presenter}. Closed captions: {tbc("Coming soon")}</span>
            </figcaption>
            <details class="transcript">
              <summary>Read the transcript</summary>
              <p>{tbc("Coming soon")} A full transcript will be posted here with the video.</p>
            </details>
          </figure>'''


# The section text is Genevieve's (13 Dec 2026), word for word. ORIGIN_ROLE is kept separate so it can
# be swapped together with BAHIA_CREDIT once Dr. Bahia approves the wording.
ORIGIN_ROLE = "Medical Director &amp; Originator of the Nine Pillars of Wellness"


def inspiration_section():
    return f'''
    <section class="section section--card-bg" id="inspiration" aria-labelledby="inspiration-h">
      <div class="container">
        <div class="section-head">
          <p class="kicker">The Origin of Our Philosophy</p>
          <h2 id="inspiration-h">The Inspiration Behind Our Nine Pillars</h2>
          <span class="gold-rule"></span>
        </div>
        <div class="inspiration-grid">
          <div class="inspiration-person">
            {photo_slot("authorized headshot", "Dr. Rajwinder Singh Bahia")}
            <p class="inspiration-name"><strong>Dr. Rajwinder Singh Bahia</strong></p>
            <p class="small">{ORIGIN_ROLE}</p>
          </div>
          <div class="prose">
            <p>Our Nine Pillars philosophy originated from Dr. Bahia's belief that wellness extends beyond physical health and encompasses the interconnected dimensions of life.</p>
            <p>His concept serves as the philosophical foundation of the Generations Wellness Movement, inspiring our approach to whole-person wellness, education and community engagement.</p>
            <p class="pillars-credit">{BAHIA_CREDIT}</p>
            {video_slot("bahia-intro", "An Introduction to the Nine Pillars of Wellness", "Dr. Rajwinder Singh Bahia")}
          </div>
        </div>
      </div>
    </section>
'''


def live_band():
    """Homepage band before the closing statement: Live the Nine / GW Wellness Circle."""
    return f'''<!-- live-band -->
    <section class="section live-band depth" id="live-the-nine" aria-labelledby="live-band-h">
      <div class="container live-band-inner">
        <div>
          <p class="kicker kicker--on-dark">{PHILOSOPHY_LINE}</p>
          <h2 id="live-band-h">{MOVEMENT} <em class="text-gold-gradient">with Us</em></h2>
          <p>{MOVEMENT} brings the {PHILOSOPHY} into everyday life for every generation in the family. {COMMUNITY} is our voluntary community list for education, community events once they are scheduled, and updates when new services open.</p>
        </div>
        <div class="hero-actions">
          <a class="btn btn--primary" href="/live-the-nine/">Discover {MOVEMENT}</a>
          <a class="btn btn--secondary-on-dark" href="/wellness-circle/">Join {COMMUNITY}</a>
        </div>
      </div>
    </section>
    <!-- /live-band -->'''
