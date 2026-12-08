import re
"""Builds the Whataboutisms site pages into ../public.

Every page shares the same header and footer, defined once below.
Run:  python3 _build/build.py
You only need this to change the header/footer or the fixed pages.
To add or edit EVENTS, edit public/events.json instead (no build needed).
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "public"
NEWSLETTER = "https://www.sowhataboutisms.com/embed"
EMAIL = "info@whataboutisms.org"

NAV = [("About", "/about"), ("Events", "/events"), ("Partner", "/partner"),
       ("Blog", "/blog"), ("Join us", "/join-us")]


def signup_form(extra_class=""):
    """Substack's own sign-up box for SoWhat: people subscribe in one step, right on the page."""
    return f'''<div class="signup-embed {extra_class}">
          <iframe class="lazy-embed" data-src="{NEWSLETTER}" title="Subscribe to SoWhat, the Whataboutisms newsletter" scrolling="no"></iframe>
        </div>'''


ICON_LINKEDIN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.5 9h-3v10h3V9zm-1.5-1.4a1.7 1.7 0 1 0 0-3.4 1.7 1.7 0 0 0 0 3.4zM20.5 13.3c0-2.9-1.6-4.5-3.9-4.5-1.7 0-2.6 1-3 1.6V9h-3v10h3v-5.3c0-1.4.6-2.4 1.8-2.4 1.1 0 1.6.8 1.6 2.4V19h3v-5.7z"/></svg>'
ICON_INSTAGRAM = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="4.5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="3.6" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="16.8" cy="7.2" r="1.1" fill="currentColor"/></svg>'


def page(path, title, body, active="", description="", scripts="", body_class=""):
    nav = "\n".join(
        f'        <a href="{href}"{" class=\"active\"" if href == active else ""}'
        f'{" target=\"_blank\" rel=\"noopener\"" if href.startswith("http") else ""}>{label}</a>'
        for label, href in NAV)
    desc = description or "Whataboutisms: platforming the next generation of media and communications."
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Whataboutisms">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="https://whataboutisms.org{path if path != '/' else ''}">
  <meta property="og:image" content="https://whataboutisms.org/images/share.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100,700;100,800;125,400;125,700;125,800&family=Archivo+Narrow:wght@400;500;600;700&family=DM+Sans:wght@400;500;700&family=Poppins:ital,wght@0,400;0,500;0,600;1,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/style.css">
</head>
<body{f' class="{body_class}"' if body_class else ""}>
  <header class="site">
    <div class="wrap">
      <a href="/"><img src="/images/logo.png" alt="Whataboutisms home"></a>
      <nav>
{nav}
      </nav>
    </div>
  </header>

  <main>
{body}
  </main>

  <footer class="site">
    <div class="wrap">
      <div class="footer-grid">
        <div class="footer-signup">
          <h2>Would you like to stay in touch?</h2>
          <p>Sign up with your email address to receive news and monthly updates.</p>
          {signup_form()}
          <p class="privacy">We value and respect your privacy.</p>
        </div>
        <div class="footer-col">
          <h4>LEARN</h4>
          <a href="/about">ABOUT</a>
          <a href="/events">EVENTS</a>
          <a href="/blog">BLOG</a>
        </div>
        <div class="footer-col">
          <h4>CONTACT US</h4>
          <a href="mailto:{EMAIL}">GET INVOLVED</a>
        </div>
        <div class="footer-col">
          <h4>CONNECT</h4>
          <div class="socials">
            <a href="https://www.linkedin.com/company/whataboutismsevents" target="_blank" rel="noopener" aria-label="LinkedIn">{ICON_LINKEDIN}</a>
            <a href="https://www.instagram.com/whataboutismsevents/" target="_blank" rel="noopener" aria-label="Instagram">{ICON_INSTAGRAM}</a>
          </div>
        </div>
      </div>
      <img class="wordmark" src="/images/wordmark.png" alt="whataboutisms">
      <p class="small">© <span id="year"></span> Whataboutisms · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
  </footer>
  <script>document.getElementById("year").textContent = new Date().getFullYear();</script>
  <script src="/embeds.js"></script>
{scripts}
</body>
</html>
"""
    target = OUT / (path.strip("/") or "index")
    target = target.with_suffix(".html")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")
    print("built", target.relative_to(OUT))


def subscribe(heading="Would you like to stay in touch?",
              text="Sign up with your email address to receive news and monthly updates."):
    return f"""        <div class="subscribe-box">
          <h3>{heading}</h3>
          <p style="margin:0 0 10px">{text}</p>
          <iframe class="lazy-embed" data-src="{NEWSLETTER}" scrolling="no" title="Subscribe to SoWhat, the Whataboutisms newsletter"></iframe>
          <p style="margin:6px 0 0;font-size:.85rem;color:#666">We value and respect your privacy.</p>
        </div>"""


# ---------------------------------------------------------------- HOLDING PAGE
# Shown on whataboutisms.org while COMING_SOON is true in src/index.js.
(OUT / "coming-soon.html").write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Whataboutisms | We'll be back soon</title>
  <meta name="robots" content="noindex">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@125,400;125,800&family=Poppins:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/style.css">
</head>
<body class="holding">
  <main class="holding-main">
    <img class="holding-logo" src="/images/logo.png" alt="wai">
    <p class="eyebrow">So, whataboutisms?</p>
    <h1>We'll be back soon.</h1>
    <p class="holding-text">Our new website is on its way. In the meantime, sign up to hear about our next events, or say hello at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    <div class="holding-signup">
      <iframe class="lazy-embed" data-src="{NEWSLETTER}" title="Subscribe to SoWhat, the Whataboutisms newsletter" scrolling="no"></iframe>
    </div>
    <div class="socials holding-socials">
      <a href="https://www.linkedin.com/company/whataboutismsevents" target="_blank" rel="noopener" aria-label="LinkedIn">{ICON_LINKEDIN}</a>
      <a href="https://www.instagram.com/whataboutismsevents/" target="_blank" rel="noopener" aria-label="Instagram">{ICON_INSTAGRAM}</a>
    </div>
  </main>
  <img class="holding-wordmark" src="/images/wordmark.png" alt="whataboutisms">
  <script src="/embeds.js"></script>
</body>
</html>
""", encoding="utf-8")
print("built coming-soon.html")


# ---------------------------------------------------------------- HOME
FRIENDS = [("partner-milltown.png", "Milltown Partners"), ("partner-hoffman.png", "The Hoffman Agency"),
           ("partner-hope-and-glory.png", "Hope&amp;Glory"), ("partner-iabc.png", "IABC UK &amp; Ireland"),
           ("partner-prca.png", "PRCA"), ("partner-golin.png", "Golin"),
           ("partner-bt-group.png", "BT Group"), ("partner-whataboutisms.png", "Whataboutisms")]
friends_html = "\n".join(f'          <img src="/images/{f}" alt="{a}" loading="lazy">' for f, a in FRIENDS)

FAQS = [
    ("Are we just all about debates?",
     "No way! We love our debates but we are more. Think of us as a playground for critical thinking where upcoming communication pros can discuss and challenge ideas in a safe space. We've got workshops, networking events, and tons of opportunities to flex creative thinking."),
    ("How can I get involved if I'm just starting out?",
     "Oh, you're EXACTLY who we're here for. Get in here if you're a junior comms or media pro, and this includes students and interns. Basically, anyone with under 4 years in marketing, media, comms or creative roles."),
    ("I'm not a 'junior'. Is Whataboutisms for me?",
     "We are also interested in hearing from people who care about shaping the next generation of communicators, so get in touch if that's you!"),
    ("Are you affiliated with any agency or company?",
     f'We\'re like that cool friend who\'s friends with everyone but tied down to no one. While we\'re not affiliated with any specific agency or organisation, we collaborate with amazing host partners. Interested in partnering? We\'re all ears! Drop us an email at <a href="mailto:{EMAIL}">{EMAIL}</a>, and let\'s chat!'),
    ("What if my Q is not FA'ed?",
     f'Drop us a line at <a href="mailto:{EMAIL}">{EMAIL}</a> and we\'ll reply to you directly!'),
]
faq_html = "\n".join(f"""        <details>
          <summary>{q}</summary>
          <p>{a}</p>
        </details>""" for q, a in FAQS)

FRIEND_GRID = [
    ("partner-milltown.png", "Milltown Partners"), ("partner-kcl.svg", "King's College London"), ("partner-hoffman.png", "The Hoffman Agency"),
    ("partner-prca.png", "PRCA"), "TITLE", ("partner-iabc.png", "IABC UK &amp; Ireland"),
    ("partner-golin-ketchum.svg", "Golin Ketchum"), ("partner-bt-group.png", "BT Group"), ("partner-hope-and-glory.png", "Hope&amp;Glory"),
    None, ("partner-taylor-bennett.png", "Taylor Bennett Foundation"), None]
friend_cells = "\n".join(
    '          <h2 class="friends-title">Our friends</h2>' if c == "TITLE" else
    '          <div></div>' if c is None else
    f'          <img src="/images/{c[0]}" alt="{c[1]}" loading="lazy">' for c in FRIEND_GRID)

page("/", "Whataboutisms", f"""    <section class="wai-hero">
      <img class="wai-hero-glow" src="/images/hero-glow.png" alt="">
      <div class="wrap wai-hero-inner">
        <h1 class="wai-hero-title">what about<br><span class="wai-qline"><span class="wai-word" id="wai-word">IMC</span>?</span></h1>
        <p class="wai-hero-lead">Whataboutisms is a platform for emerging communicators,<br class="wide-only"> and the questions the industry needs to ask</p>
        <div class="wai-hero-actions">
          <a href="/events" class="wai-btn wai-btn-green">What's on next</a>
          <a href="https://docs.google.com/forms/d/e/1FAIpQLScSdCRpPosnh3us3HCdiN7HjkOE65L5J93ZZ-u3DrrkjHGkWQ/viewform" target="_blank" rel="noopener" class="wai-btn wai-btn-outline">Take the mic</a>
        </div>
      </div>
    </section>

    <section class="light impact">
      <div class="wrap">
        <p class="eyebrow">Hosting conversation and community</p>
        <h2 class="big-title">New ideas, real impact</h2>
        <p class="intro">Since July 2024, we've partnered with agencies and in-house teams to amplify the voices of emerging communicators, including junior professionals and students, to share opinions on issues they truly care about</p>
        <div class="stats">
          <div class="stat"><b>9</b><span>Events delivered</span></div>
          <div class="stat"><b>50+</b><span>Given a platform</span></div>
          <div class="stat"><b>400+</b><span>Attendees</span></div>
          <div class="stat"><b>11+</b><span>Partner organisations</span></div>
        </div>
      </div>
    </section>

    <section class="redbg friends-section">
      <div class="wrap">
        <div class="friends-grid">
{friend_cells}
        </div>
      </div>
    </section>

    <section class="ask" id="ask">
      <img class="ask-glow" src="/images/hero-glow.png" alt="">
      <div class="wrap ask-inner">
        <h2 class="ask-title">what about <span class="ask-blank" aria-hidden="true"></span>?</h2>
        <p class="ask-lead">Finish the sentence. If enough people ask the same thing, it becomes an event.</p>
        <form class="ask-form" id="ask-form">
          <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
          <label for="ask-q" class="sr-only">Your question</label>
          <input id="ask-q" name="question" type="text" placeholder="your question" required maxlength="200">
          <label for="ask-email" class="sr-only">Your email (optional)</label>
          <input id="ask-email" class="ask-email" name="email" type="email" placeholder="your email (optional)">
          <button type="submit" class="wai-btn wai-btn-green">Send it</button>
        </form>
        <p class="ask-note">Optional: your email, if you want to know when we tackle it.</p>
      </div>
    </section>""", active="/", body_class="home", scripts="""  <script src="/forms.js"></script>
  <script>
    // Rotates the word in "what about ___?" every 2.4 seconds.
    (function () {
      var words = ["IMC", "introverts", "the job market", "AI", "newspapers", "office politics"];
      var el = document.getElementById("wai-word"), i = 0;
      if (!el || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      setInterval(function () {
        el.classList.add("out");
        setTimeout(function () { i = (i + 1) % words.length; el.textContent = words[i]; el.classList.remove("out"); }, 220);
      }, 2400);
    })();

    // "Finish the sentence": sends the question straight to info@whataboutisms.org.
    document.getElementById("ask-form").addEventListener("submit", function (e) {
      e.preventDefault();
      var q = document.getElementById("ask-q").value.trim().replace(/[?]+$/, "");
      var em = document.getElementById("ask-email").value.trim();
      if (!q) return;
      waiSend(e.target, "What about " + q + "?", { "Question": "What about " + q + "?", "Email (optional)": em }, em,
        "Got it. If enough people ask, it becomes an event.");
    });
  </script>""")


# ---------------------------------------------------------------- ABOUT
TEAM = [("eyimofe.png", "Eyimofe Okuwoga", "Founder"),
        ("salma.jpg", "Salma Ali", "Partnerships"),
        ("tofunmi.png", "Tofunmi Akinde", "Online and social"),
        ("patrick.png", "Patrick Cooney", "Marketing")]


def people(lst):
    # A person without a photo yet (None) gets an empty placeholder box.
    return "\n".join(
        (f"""          <div class="person"><img src="/images/team/{f}" alt="{n}" loading="lazy"><b>{n}</b><span>{r}</span></div>""" if f else
         f"""          <div class="person"><div class="photo-placeholder" aria-hidden="true"></div><b>{n}</b><span>{r}</span></div>""")
        for f, n, r in lst)


page("/about", "About | Whataboutisms", f"""    <section class="about-intro">
      <div class="wrap about-intro-text">
        <h1>We hear enough <span class="cyan">senior leadership talk</span></h1>
        <p>Whataboutisms platforms young communicators — students, interns, apprentices, trainees and junior professionals — to voice their opinions on the issues they actually care about, in the ways they actually care about.</p>
      </div>
      <img class="about-photo" src="/images/about-hero.jpg" alt="Eyimofe Okuwoga speaking with the panel at a Whataboutisms event">
    </section>

    <section class="about-people">
      <div class="wrap">
        <p class="about-label">OUR PEOPLE</p>
        <h2 class="about-people-title">Communication pros by day, WAI team by night</h2>
        <div class="about-team">
{people(TEAM)}
        </div>
      </div>
    </section>

    <section class="light faq-section" id="faqs">
      <div class="wrap faq-wrap">
        <h2 class="faq-title">FAQs</h2>
{faq_html}
      </div>
    </section>""", active="/about", description="Meet the Whataboutisms team and advisory board.")


# ---------------------------------------------------------------- EVENTS
page("/events", "Events | Whataboutisms", f"""    <section class="events-hero" style="background-image:url('/images/events-hero.jpg')">
      <div class="wrap">
        <blockquote>“Holy hell was it good!”</blockquote>
        <p>Richard Fogg, Co-MD, The Hoffman Agency UK</p>
      </div>
    </section>

    <section class="events-upcoming">
      <div class="wrap">
        <h2 class="events-heading">Upcoming events</h2>
        <div id="upcoming" class="events-grid"><p class="empty">Loading events…</p></div>
      </div>
    </section>

    <section class="light events-past">
      <h2 class="events-heading">Past events</h2>
      <div class="carousel">
        <button class="carousel-btn prev" type="button" aria-label="Previous events">&larr;</button>
        <div id="past" class="carousel-track"></div>
        <button class="carousel-btn next" type="button" aria-label="More events">&rarr;</button>
      </div>
    </section>""", active="/events", description="Upcoming and past Whataboutisms debates and events.",
     scripts='  <script src="/events.js"></script>')


# ---------------------------------------------------------------- JOIN US
page("/join-us", "Join us | Whataboutisms", f"""    <section class="ju">
      <div class="wrap ju-wrap">
        <h1 class="ju-title">Want to join the WAI community?</h1>
        <div class="ju-grid">
          <form class="ju-form" id="join-form">
            <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="ju-label">Name</p>
            <div class="ju-two">
              <label>First Name <em>(required)</em><input type="text" name="first" required></label>
              <label>Last Name <em>(required)</em><input type="text" name="last" required></label>
            </div>
            <label class="ju-field">Email <em>(required)</em><input type="email" name="email" required></label>
            <label class="ju-field">Phone (to join the WAI Whatsapp group) <em>(required)</em><input type="tel" name="phone" required></label>
            <fieldset class="ju-field">
              <legend>What industry do you work in or want to work in?</legend>
              <div class="ju-chips">
              <label class="ju-chip"><input type="checkbox" name="industry" value="Advertising"><span>Advertising</span></label>
              <label class="ju-chip"><input type="checkbox" name="industry" value="Internal Comms"><span>Internal Comms</span></label>
              <label class="ju-chip"><input type="checkbox" name="industry" value="External Comms"><span>External Comms</span></label>
              <label class="ju-chip"><input type="checkbox" name="industry" value="Marketing"><span>Marketing</span></label>
              <label class="ju-chip"><input type="checkbox" name="industry" value="Digital Media"><span>Digital Media</span></label>
              <label class="ju-chip"><input type="checkbox" name="industry" value="Public Affairs"><span>Public Affairs</span></label>
              <label class="ju-chip"><input type="checkbox" name="industry" value="Other"><span>Other</span></label>
              </div>
            </fieldset>
            <label class="ju-field">What is your role (if applicable)<textarea name="role" rows="4"></textarea></label>
            <fieldset class="ju-field">
              <legend>Years of experience</legend>
              <div class="ju-chips">
              <label class="ju-chip"><input type="radio" name="years" value="0 - 1 years"><span>0 - 1 years</span></label>
              <label class="ju-chip"><input type="radio" name="years" value="2 - 3 years"><span>2 - 3 years</span></label>
              <label class="ju-chip"><input type="radio" name="years" value="3 - 4 years"><span>3 - 4 years</span></label>
              <label class="ju-chip"><input type="radio" name="years" value="5 years +"><span>5 years +</span></label>
              </div>
            </fieldset>
            <button type="submit" class="ju-submit">Submit</button>
          </form>
          <div class="ju-welcome">
            <h2>Welcome to Wai &amp; Friends</h2>
            <p>Starting out in communications can feel isolating. You're building your career, learning the ropes, and trying to find your people in an industry that can feel cliquey and hard to break into. It's tough when everyone around you seems further ahead, or when you just want to meet someone who's navigating the same challenges as you.</p>
            <p>That's where we come in.</p>
            <p>Wai &amp; Friends is a casual community for young professionals in communications who are figuring it out, building their careers, and looking for people who get it. No hierarchies, no awkward networking scripts, just real connections with people at the same stage as you.</p>
            <p><strong>What We Offer:</strong></p>
            <ul>
              <li>A space to meet like-minded professionals in your field</li>
              <li>Exclusive training sessions, workshops, and events</li>
              <li>A community that actually feels like community</li>
            </ul>
            <p>Whether you're in PR, social media, branding, or still figuring out which corner of comms feels right, you're welcome here. Come for the insights, stay for the friendships.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="ju-social">
      <div class="wrap ju-wrap">
        <div class="ju-social-head">
          <h2>Follow Us on Social</h2>
          <div class="ju-icons">
            <a href="https://www.linkedin.com/company/whataboutismsevents" target="_blank" rel="noopener" aria-label="LinkedIn">{ICON_LINKEDIN}</a>
            <a href="https://www.instagram.com/whataboutismsevents/" target="_blank" rel="noopener" aria-label="Instagram">{ICON_INSTAGRAM}</a>
          </div>
        </div>
        <div class="ju-photos">
          <img src="/images/join-1.jpg" alt="The Whataboutisms team" loading="lazy">
          <img src="/images/join-2.jpg" alt="Audience applauding at a Whataboutisms event" loading="lazy">
          <img src="/images/join-3.jpg" alt="Panellists at a Whataboutisms event" loading="lazy">
        </div>
      </div>
    </section>""", active="/join-us", description="Join Wai & Friends, the Whataboutisms community for emerging communicators.",
     scripts="""  <script src="/forms.js"></script>
  <script>
    // Sends the sign-up straight to info@whataboutisms.org.
    document.getElementById("join-form").addEventListener("submit", function (e) {
      e.preventDefault();
      var f = e.target;
      var industries = Array.prototype.map.call(f.querySelectorAll('input[name="industry"]:checked'), function (x) { return x.value; }).join(", ");
      var years = (f.querySelector('input[name="years"]:checked') || {}).value || "";
      var name = f.first.value.trim() + " " + f.last.value.trim();
      waiSend(f, "Join Wai & Friends: " + name, {
        "Name": name, "Email": f.email.value.trim(), "Phone (WhatsApp group)": f.phone.value.trim(),
        "Industry": industries, "Role": f.role.value.trim(), "Years of experience": years
      }, f.email.value.trim(), "Thanks for joining Wai & Friends! We'll be in touch soon.");
    });
  </script>""")


# ---------------------------------------------------------------- CONTACT
page("/contact", "Contact | Whataboutisms", f"""    <section class="light">
      <div class="wrap contact-grid">
        <div>
          <h1 class="section-title" style="font-size:clamp(2.4rem,6vw,4.2rem)">Contact us.</h1>
          <p class="intro">Interested in working together or just finding out more? Drop us an email and we will be in touch shortly. We can't wait to hear from you!</p>
          <p style="margin-top:28px"><a class="btn dark" href="mailto:{EMAIL}">{EMAIL}</a></p>
        </div>
        <img src="/images/contact.jpg" alt="Whataboutisms event" loading="lazy">
      </div>
    </section>""", active="/contact", description="Get in touch with Whataboutisms.")


# ---------------------------------------------------------------- RECAPS
def recap(path, title, meta, img, paras, extra=""):
    body = "\n".join(f"        <p>{p}</p>" for p in paras)
    page(path, f"{title} | Whataboutisms", f"""    <section class="article light">
      <div class="wrap narrow">
        <a class="back" href="/events">← Back to all events</a>
        <h1>{re.sub(r"(?<=[a-z])(?=[A-Z])", "<wbr>", title)}</h1>
        <p class="meta">{meta}</p>
        <img class="cover" src="/images/events/{img}" alt="{title}">
{body}
{extra}
      </div>
    </section>
    <section class="redbg">
      <div class="wrap">
{subscribe("Never miss an event", "Sign up to hear about our next events first.")}
      </div>
    </section>""", active="/events")


recap("/whataboutaievent", "#WhatAboutAI", "11th July, 2024 · CCGroup Offices, London, UK", "recap-ai.jpg", [
    "An engaging and thought-provoking evening tailored specifically for young communications professionals. This event featured a dynamic debate on the rapid advancements in Artificial Intelligence and their implications globally and for our industry.",
    "Following the debate, there was an opportunity to network with peers, industry leaders, and AI experts at the offices of B2B tech PR &amp; Marketing agency CCGroup."])

recap("/what-about-newspapers", "#WhatAboutNewspapers", "20th November, 2024 · Milltown Partners, London, UK", "recap-newspapers.jpg", [
    "This year, The Evening Standard printed its final paper ahead of a move to weekly-only editions and a rebrand. This is undoubtedly tied to the rise of social media. According to research from Press Gazette on where Britons get their news, social media (33%) was found to have a larger share than printed publications (15%).",
    "But is this a bad thing or just a natural evolution? In collaboration with global reputation and policy advisory firm Milltown Partners, we discussed the current and future state of newspapers."])

recap("/whataboutdei", "#WhatAboutDE&amp;I", "30th April, 2025 · Golin Offices, London, UK", "recap-dei.jpg", [
    "At Golin's London offices, we cut straight to one of the most provocative questions in our industry: was corporate DEI ever more than a PR stunt?",
    "The room was alive with candid perspectives as speakers and attendees traced the rise of DEI commitments in 2020 and examined what their rollback today really means. Far from a simple yes-or-no debate, the evening opened space for bold, sometimes uncomfortable conversations, and a chance for everyone present to test their own views alongside those of peers and industry leaders."])

recap("/whataboutimc", "#WhatAboutIMC", "24th July, 2025 · BT Group Offices, London, UK", "recap-imc.jpg", [
    "Hosted at BT Group HQ, this #Whataboutisms event marked a new chapter with the launch of the WAI Spotlight: a series of concise, 5-minute talks that gave emerging voices the chance to provoke, challenge, and inspire before the main debate.",
    "The central question of the evening (are we witnessing the end of specialist agencies, or the rise of a smarter, more integrated future?) sparked sharp exchanges and fresh perspectives from across PR, advertising, digital, and beyond. The panel and Spotlight speakers kept the discussion honest and lively, reflecting the real tensions shaping the future of communications agencies.",
    "With a packed room, diverse viewpoints, and conversations that spilled well beyond the stage, the event showed just how much appetite there is for debating what comes next. Huge thanks to our panelists, Spotlight speakers, and BT Group for hosting us so generously."])

recap("/whataboutthejobmarket", "#WhataboutTheJobMarket", "16th September, 2026 · The Hoffman Agency, London, UK", "recap-jobmarket.jpg", [
    "This #Whataboutisms event brought together people from across the communications industry to confront a question many are quietly asking: what is it really like trying to find a job in comms in 2026? Against a backdrop of competitive entry-level roles, changing expectations around hybrid work and the rise of AI, the discussion explored why finding your place in the industry can feel like a job in itself.",
    "The evening began with our WAI Spotlight speakers, Amelie Abass, Ridhka Kakkar and Shuprima Guha, who each took to the stage to share a short talk on a subject that mattered to them. Their varied perspectives set the tone for an evening of open conversation, fresh ideas and emerging voices.",
    "The main panel brought together Graduate Account Executive Tehreem Fatima; Satchit Srikanth, Recruitment Consultant at The Outliers; Oris Ikomi, Senior Programme Manager at the Taylor Bennett Foundation; and Aimee Waving, Senior Account Director at The Hoffman Agency. Moderated by Whataboutisms' Amber Ellis, the discussion explored what employers are looking for, the pressure to stand out and the realities of navigating applications, interviews, rejection and new opportunities.",
    "With candid conversation, practical advice and plenty of shared experiences, the event offered a valuable look at how the communications job market is changing, and how candidates can navigate it."])


# ---------------------------------------------------------------- BLOG
POSTS = [
    ("/blog/the-why-of-wai-reflecting-on-one-year-of-whataboutisms",
     "The why of WAI: reflecting on one year of Whataboutisms", "Eyimofe Okuwoga", "28 July 2025", "blog/why-of-wai.jpg",
     "Founder Eyimofe Okuwoga looks back on how Whataboutisms started and what its first year taught us.", [
        "There are often things you attribute to hard work and others, undoubtedly, to good fortune. Whataboutisms was founded on the thinnest miracle: Elizabeth Bannuka, founder of BME PR Pros, would deliver a DEI workshop at my employer, CCGroup, and I would hijack her after the session to talk about this idea I'd had. The idea itself wasn't revolutionary; it was a debate of comms people, by comms people, for comms people. But the name? I outdid myself, I thought at the time. For context, Whataboutism is the technique or practice of responding to an accusation or difficult question by making a counter-accusation or raising a different issue.",
        "Apart from a self-proclaimed (now confirmed by some others) single-use genius on this issue, I had no other direction. Elizabeth asked me to put a call in her diary. Led by her, we ended the call with a clear idea of what Whataboutisms would be: a platform focused on young (now 'emerging', as newness is sometimes divisible from age) communication pros. The concept of senior agency leadership arguing about anything would either be good comedy or an economic disaster, or both; in any case, it offers the least altruistic value.",
        "CCGroup, a Hoffman Agency, was the natural home for our first event, having co-opted fellow CCGroupies Richard Fogg, then CEO (who has assumed a co-MD title post-acquisition), as an advisory board member, and Amber Ellis (events/partnerships) and Patrick Cooney (marketing) as team members. It was titled WhataboutAI. I'm just as proud of the 'Whatabout' naming system as I am of the name itself.",
        "We discussed AI and its implications for comms people, especially 'young' comms professionals. On the debate panel: Khairat Shaaban and Benjamin Burwell, both very early in their careers. Then, Saint Adams and Yasir Guerziz, who were still university students. The audience came to support young people and left with arguments, counter-arguments, passion and brilliance, as I said at the time.",
        "Our first judges (although we would now call them 'mentors') were journalists Chikamso Chukwuenyem and Habiba Katsha. Then, Burson Creative's Greg Double and, of course, fellow CCGroupie and Head of Telecoms Anaïs Merlin (who's now enjoying a career break). The line-up was ridiculous for a first event. Joy Anike Ilenreh, our final team member (at the time), responsible for social media, single-handedly brought in the journalist judges and university debaters. This is important information because we had over thirty responses to our latest speaker submissions call-out. For our first event, we had zero.",
        "Within the past year, we've hosted several events with IABC UK&amp;I, Milltown Partners, and Golin. We've platformed a (very) senior comms director at Zalando and an account executive at Hope and Glory PR on the same stage. In the same way, we've discussed DEI with the director of comms at Oracle and a junior account executive at CCGroup, sharing a stage. The idea is that your ideas (as a junior comms or media professional) matter just as much as anyone else who has been in the industry for however long. This is our mantra.",
        "Our anniversary event, hosted by BT Group on July 24, featured our largest speaker lineup ever: eight speakers, two sessions, one evening. Although there is no precedent for a failed event, we can still say, as the kids do, that we cooked with this one.",
        "Some months ago, I asked former Whataboutisms panellists for a testimonial. One of them said:",
        "<blockquote class=\"quote\">Whataboutisms gave me an opportunity that I truly never thought I'd have so early on in my career. Being asked to be a part of the debate at the IABC Turbocharge conference not only boosted my confidence but also made me realise that opportunities that I thought were only for more seasoned professionals were available to me too. Since speaking at the conference, I've been able to grow my professional network and my profile as a whole, which has allowed me to access further opportunities like chairing the International Women's Day panel at Cirkle.</blockquote>",
        "On some days, when I have to juggle work with other personal projects, and frankly, just life itself, I think about quitting. But words like these keep me going, and are the only reason I still lead Whataboutisms (now a team of five; Tofunmi Akinde being the newest and most energetic of us). If, one day, I find out its vision serves no one, I will have to stop. But of course, there's an eternal supply of emerging professionals who haven't discovered WAI, and I want them to, for all our sakes.",
     ]),
    ("/blog/prca-whataboutisms-cpd-partnership",
     "Embracing New Perspectives: Whataboutisms and PRCA's CPD Partnership", "Amber Ellis", "13 November 2024", "blog/prca-cpd.png",
     "We're thrilled to announce our latest partnership with PRCA UK, offering a unique opportunity for development and growth.", [
        "As the communication landscape evolves, it's crucial for professionals, both seasoned and emerging, to engage in meaningful dialogue and continuous learning. This is where the partnership between Whataboutisms (WAI) and the Public Relations and Communications Association (PRCA) comes into play, offering a unique opportunity for development and growth within our industry.",
        "At WAI, we believe in the power of young communicators to reshape the future of our industry. Our mission is to platform voices studying and in junior-level roles (interns, apprentices, and trainees), allowing them to express their opinions and share ideas on topics they are passionate about. By doing so, we foster critical thinking and cultivate intellectual discourse among emerging talents.",
        "<h2>A recap of our first event</h2>",
        "In July, we hosted our inaugural Whataboutisms event, in partnership with tech PR and marketing agency CCGroup, which was met with remarkable enthusiasm and support. This gathering brought together a diverse group of young professionals and industry veterans, sparking conversations that challenged the status quo. Our incredible panellists of juniors and students were eloquent, prepared and passionate when debating the topic \"are we moving too fast with AI in communications?\". It was a vibrant atmosphere for learning and networking.",
        "Our judging panel was made up of notable industry figures: journalist Habiba Katsha, Head of Telecoms at CCGroup Anaïs Merlin, journalist Chikamso Chukwuenyem and Creative Director at Burson Greg Double, who gave in-depth feedback for each panellist, allowing opportunities for growth early on in the panellists' careers.",
        "<h2>Upcoming event: save the date!</h2>",
        "As part of our collaboration with the PRCA, we are excited to inform you that attendance at any WAI event qualifies for PRCA Continuing Professional Development (CPD) points. This integration emphasises the value of continuous learning and professional growth, encouraging attendees to not only engage with fresh ideas but also advance their careers.",
        "We are thrilled to announce our next event on November 20th, 2024, hosted by global reputation and policy advisory firm Milltown Partners. This evening promises to be filled with thought-provoking discussions and industry insights. It aligns perfectly with our mission to create a safe space for young communication professionals, encouraging them to share their perspectives and contribute to the ongoing dialogue within our field. Join us in their Holborn offices for an evening of discussion and networking.",
        "In a time where the voice of young communicators is often underrepresented, WAI's commitment is to amplify these voices. Through our partnership with the PRCA, we are not just promoting events; we are fostering an ecosystem of learning, innovation, and collaboration within the communications industry.",
        "Together, we can make a significant impact. Join us on this journey, and let's shape the future together!",
        "<em>First published in a PRCA CPD newsletter.</em>",
     ]),
]

cards = []
for path, title, author, date, img, summary, paras in POSTS:
    body = "\n".join(p if p.startswith("<h2") or p.startswith("<blockquote") else f"        <p>{p}</p>" for p in paras)
    page(path, f"{title} | Whataboutisms", f"""    <section class="article light">
      <div class="wrap narrow">
        <a class="back" href="/blog">← Back to the blog</a>
        <h1>{title}</h1>
        <p class="meta">By {author} · {date}</p>
        <img class="cover" src="/images/{img}" alt="">
{body}
      </div>
    </section>""", active="/blog", description=summary)
    cards.append(f"""          <a class="post" href="{path}">
            <img src="/images/{img}" alt="" loading="lazy">
            <div class="body">
              <div class="meta">{author} · {date}</div>
              <h3>{title}</h3>
              <p>{summary}</p>
              <span class="more">Read more →</span>
            </div>
          </a>""")

page("/blog", "Blog | Whataboutisms", f"""    <section class="light">
      <div class="wrap">
        <p class="eyebrow">Blog</p>
        <h1 class="section-title" style="font-size:clamp(2.2rem,5vw,3.6rem)">From the WAI team</h1>
        <div class="posts">
{chr(10).join(cards)}
        </div>
        <p style="margin-top:50px" class="intro">For more stories on marketing, communications and culture, read <a href="https://www.sowhataboutisms.com/" target="_blank" rel="noopener"><b>SoWhat</b></a>, our magazine.</p>
      </div>
    </section>""", active="/blog", description="News and reflections from the Whataboutisms team.")

# ---------------------------------------------------------------- PARTNER
# From the Whataboutisms website design ("Partner page" board), without "How to get involved".
WHATS_IN = [("Reach emerging talent first", "Build relationships with the people who'll shape this industry, before everyone else does."),
            ("Demonstrate industry leadership", "Put your organisation at the centre of the conversations the industry is actually having."),
            ("Build your reputation", "Show a real commitment to opening up opportunities and backing new voices."),
            ("Share your expertise", "Give your team a platform to speak, mentor, participate and exchange ideas."),
            ("Create relationships that last", "Meet people and develop networks that continue well beyond the event itself.")]
whats_in_html = "\n".join(f"""          <div class="p-row"><p class="p-num">{i:02d}</p><div><h3>{t}</h3><p>{d}</p></div></div>""" for i, (t, d) in enumerate(WHATS_IN, 1))
ARROW_R = '<svg width="72" height="26" viewBox="0 0 72 26" aria-hidden="true"><path d="M0 13h58M46 3l12 10-12 10" stroke="#00A85E" stroke-width="3" fill="none"></path></svg>'
ARROW_L = '<svg width="72" height="26" viewBox="0 0 72 26" aria-hidden="true"><path d="M72 13H14M26 3L14 13l12 10" stroke="#00A85E" stroke-width="3" fill="none"></path></svg>'

page("/partner", "Partner with us | Whataboutisms", f"""    <section class="p-hero">
      <img class="p-glow" src="/images/hero-glow.png" alt="">
      <div class="wrap p-wrap">
        <p class="p-eb green">Partner with us</p>
        <h1><span class="p-h1-small">You can tell us the next generation matters.</span> Or you can hand them a microphone.</h1>
        <p class="p-lead">Whataboutisms works with agencies, in-house teams, industry bodies, universities and venues to build the rooms where emerging communicators actually get heard.</p>
        <div class="p-actions">
          <a href="#enquire" class="wai-btn wai-btn-green">Start a conversation</a>
          <a href="#enquire" class="wai-btn wai-btn-outline">Download the prospectus</a>
        </div>
      </div>
    </section>

    <section class="p-stats">
      <div class="wrap p-wrap p-stat-grid">
        <div class="p-stat"><b>9</b><span>events delivered</span></div>
        <div class="p-stat"><b>50+</b><span>given a platform</span></div>
        <div class="p-stat"><b>400+</b><span>attendees</span></div>
        <div class="p-stat"><b>11+</b><span>partner organisations</span></div>
      </div>
    </section>

    <section class="p-cream">
      <div class="wrap p-wrap">
        <p class="p-eb dkgreen">Who you'd be reaching</p>
        <h2>Two groups who need each other.</h2>
        <div class="p-groups">
          <div class="p-card">
            <p class="p-eb dkgreen">Our primary audience</p>
            <h3>Emerging communicators</h3>
            <p>Fewer than four years' experience across marketing, media, communications and creative roles: students, interns, apprentices, trainees and junior executives.</p>
            <p><strong>They gain:</strong> access, visibility, relationships and the confidence to contribute.</p>
          </div>
          <div class="p-both">{ARROW_R}<p class="p-eb dkgreen">Both ways</p>{ARROW_L}</div>
          <div class="p-card">
            <p class="p-eb dkgreen">Our partners</p>
            <h3>Established professionals</h3>
            <p>Agencies, in-house teams, industry bodies and universities who want an active role in developing the next generation.</p>
            <p><strong>They gain:</strong> fresh perspective, early sight of new talent and a genuine read on how the next generation thinks.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="p-white">
      <div class="wrap p-wrap">
        <p class="p-eb dkgreen">The value to you</p>
        <div class="p-rows">
{whats_in_html}
        </div>
      </div>
    </section>

    <section class="p-green">
      <div class="wrap p-wrap">
        <p class="p-eb">How it starts</p>
        <h2>Partnering with Whataboutisms is not a logo on a slide.</h2>
        <div class="p-steps">
          <div><p class="p-step-num">1</p><h3>Tell us what matters to you</h3><p>What conversations does your organisation want to be part of?</p></div>
          <div><p class="p-step-num">2</p><h3>We shape an idea together</h3><p>We find where your interests and our purpose genuinely intersect — not a template.</p></div>
          <div><p class="p-step-num">3</p><h3>We keep building</h3><p>The best partnerships are a foundation for what comes next, not a one-off.</p></div>
        </div>
      </div>
    </section>

    <section class="p-enquire" id="enquire">
      <div class="wrap p-wrap p-enquire-grid">
        <div>
          <h2>Start a conversation.</h2>
          <p class="p-enquire-email"><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        </div>
        <form class="p-form" id="partner-form">
          <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
          <label for="p-name">Your name</label>
          <input id="p-name" type="text" required>
          <label for="p-org">Organisation</label>
          <input id="p-org" type="text">
          <label for="p-email">Email</label>
          <input id="p-email" type="email" required>
          <label for="p-what">Message</label>
          <textarea id="p-what" rows="4"></textarea>
          <button type="submit" class="wai-btn wai-btn-green">Send it</button>
        </form>
      </div>
    </section>""", active="/partner", body_class="home", description="Partner with Whataboutisms: build the rooms where emerging communicators actually get heard.",
     scripts="""  <script src="/forms.js"></script>
  <script>
    // Sends the enquiry straight to info@whataboutisms.org.
    document.getElementById("partner-form").addEventListener("submit", function (e) {
      e.preventDefault();
      var v = function (id) { return document.getElementById(id).value.trim(); };
      waiSend(e.target, "Partnership enquiry" + (v("p-org") ? " from " + v("p-org") : ""), {
        "Name": v("p-name"), "Organisation": v("p-org"), "Email": v("p-email"), "Message": v("p-what")
      }, v("p-email"), "Thanks! Your message is with the Whataboutisms team. We'll reply soon.");
    });
  </script>""")

# ---------------------------------------------------------------- SPEAKERS
# From the Whataboutisms website design ("Voices index" board).
# Each speaker: (photo or None, name, role, tag line, category, link or "").
# Categories: spotlight, panellist, contributor, advisory.
SPEAKERS = [
    ("/images/speakers/siarah-khan.jpg", "Siarah Khan", "Trust &amp; Confidence Coach", "#WhatAboutOfficePolitics", "panellist", ""),
    ("/images/speakers/fuad-busoir.jpg", "Fuad Busoir", "Junior Creative, Taylor Herring", "#WhatAboutOfficePolitics", "panellist", ""),
    ("/images/speakers/nicole-walters.jpg", "Nicole Walters", "Influencer Account Manager", "#WhatAboutOfficePolitics", "panellist", ""),
    ("/images/speakers/ose-ojigbede.jpg", "Ose Ojigbede", "Account Manager, MSL UK", "#WhatAboutTheJobMarket", "panellist", "/whataboutthejobmarket"),
    "ANITA",
    ("/images/speakers/spotlight-nov-2026.jpg", "Spotlight, Nov 2026", "Five minutes before the panel", "#WhatAboutOfficePolitics", "spotlight", ""),
    ("/images/team/greg.jpg", "Greg Double", "Creative Director, Burson", "Advisory board", "advisory", ""),
    ("/images/team/richard.png", "Richard Fogg", "Co-MD, The Hoffman Agency UK", "Advisory board", "advisory", ""),
    "CTA",
    ("/images/team/michael.jpg", "Michael Bartley", "Practice Director, Brands2Life", "Advisory board", "advisory", ""),
    ("/images/team/shanice.jpg", "Shanice Mears", "Co-Founder, The Elephant Room", "Advisory board", "advisory", ""),
    "MORE",
]


def speaker_card(sp):
    if sp == "ANITA":
        return """          <div class="sp-card sp-dark" data-cat="spotlight"><p class="p-eb green">Spotlight</p><div><h3>Anita Paradzayi</h3><p class="sp-role-dark">Communications Professional, Edelman Smithfield</p><p class="sp-tag-dark">#WhatAboutOfficePolitics</p></div></div>"""
    if sp == "CTA":
        return """          <div class="sp-card sp-green" data-cat="always"><p class="p-eb">Your turn</p><div><h3>Fancy doing this?</h3><p>Most Spotlight speakers had never spoken at an industry event before.</p><a href="/#ask">Pitch your five minutes →</a></div></div>"""
    if sp == "MORE":
        return """          <div class="sp-card sp-more" data-cat="all-only"><p>+ 42 more<br>across nine questions</p></div>"""
    img, name, role, tag, cat, link = sp
    inner = f"""<img src="{img}" alt="{name}" loading="lazy" class="sp-pic"><p class="sp-name">{name}</p><p class="sp-role">{role}</p><p class="sp-tag">{tag}</p>"""
    return (f"""          <a class="sp-person" href="{link}" data-cat="{cat}">{inner}</a>""" if link
            else f"""          <div class="sp-person" data-cat="{cat}">{inner}</div>""")


speakers_html = "\n".join(speaker_card(sp) for sp in SPEAKERS)

page("/speakers", "Speakers | Whataboutisms", f"""    <section class="sp-intro">
      <div class="wrap p-wrap">
        <p class="p-eb dkgreen">Voices</p>
        <h1>Fifty-odd people have stood up at a Whataboutisms event. These are them.</h1>
        <p class="sp-lead">Some were three months into their first job. Some run agencies. We put them on the same stage on purpose, and we think that's the whole trick.</p>
        <div class="sp-filters" role="group" aria-label="Filter speakers">
          <button class="sp-pill active" data-filter="all" type="button">All</button>
          <button class="sp-pill" data-filter="spotlight" type="button">Spotlight speakers</button>
          <button class="sp-pill" data-filter="panellist" type="button">Panellists</button>
          <button class="sp-pill" data-filter="contributor" type="button">Contributors</button>
          <button class="sp-pill" data-filter="advisory" type="button">Advisory board</button>
        </div>
      </div>
    </section>

    <section class="sp-grid-section">
      <div class="wrap p-wrap sp-grid" id="sp-grid">
{speakers_html}
      </div>
    </section>""", active="/speakers", description="Fifty-odd people have stood up at a Whataboutisms event. Meet them.",
     scripts="""  <script>
    // Filter buttons: show only speakers in the chosen group.
    (function () {
      var pills = document.querySelectorAll(".sp-pill");
      var cards = document.querySelectorAll("#sp-grid > [data-cat]");
      pills.forEach(function (pill) {
        pill.addEventListener("click", function () {
          var f = pill.getAttribute("data-filter");
          pills.forEach(function (p) { p.classList.toggle("active", p === pill); });
          cards.forEach(function (c) {
            var cat = c.getAttribute("data-cat");
            var show = f === "all" || cat === "always" || cat === f;
            if (cat === "all-only") show = f === "all";
            c.hidden = !show;
          });
        });
      });
    })();
  </script>""")


# ---------------------------------------------------------------- 404, ROBOTS, SITEMAP
page("/404", "Page not found | Whataboutisms", """    <section class="article light">
      <div class="wrap narrow" style="padding:80px 0 120px">
        <h1>what about this page?</h1>
        <p>We couldn't find it. It may have moved when we rebuilt the site.</p>
        <p style="margin-top:28px"><a class="btn dark" href="/">Go to the home page</a> &nbsp; <a class="btn dark" href="/events">See our events</a></p>
      </div>
    </section>""")

SITEMAP_PATHS = ["/", "/about", "/events", "/partner", "/blog", "/join-us",
                 "/whataboutaievent", "/what-about-newspapers", "/whataboutdei", "/whataboutimc", "/whataboutthejobmarket",
                 "/blog/prca-whataboutisms-cpd-partnership", "/blog/the-why-of-wai-reflecting-on-one-year-of-whataboutisms"]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>https://whataboutisms.org{p}</loc></url>\n" for p in SITEMAP_PATHS) + "</urlset>\n", encoding="utf-8")
(OUT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://whataboutisms.org/sitemap.xml\n", encoding="utf-8")
