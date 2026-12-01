"""Build the sub-pages of njtunacharters.com (trip pages and privacy page).

Run:  python3 tools/build_pages.py
It rewrites trips/<slug>/index.html and privacy/index.html from the content
below, using the same header, footer, styles (assets/site.css) and script
(assets/site.js) as the home page. Edit the content here, not the HTML.

House rules: never show prices (link to the Over Under rates page), never
name a captain, NJ trips only, departure is Avalon Marine Center.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://njtunacharters.com"
RATES = "https://overundercharters.com/fishing-charters/daily-rates/"
BOOK_OFF = "https://api.leadconnectorhq.com/widget/bookings/half_day_bookingj2hmmt"
BOOK_IN = "https://api.leadconnectorhq.com/widget/bookings/half_day_booking"
SMS = "sms:+16097809890?&amp;body=Hi%2C%20I%27m%20interested%20in%20a%20NJ%20tuna%20trip.%20Dates%3A%20%20Group%20size%3A%20"
TEL = "tel:+18666828862"
ADDRESS = "Avalon Marine Center, 701 Old Avalon Blvd, Avalon, NJ 08202"

ICON_SMS = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H8l-4 4V6a2 2 0 0 1 2-2z"/></svg>'
ICON_TEL = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1L6.6 10.8z"/></svg>'
ICON_ASK = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm1 15h-2v-2h2v2zm1.6-6.4-.9.9c-.7.7-1.2 1.3-1.2 2.5h-2v-.5c0-1.1.5-2.1 1.2-2.8l1.2-1.3c.4-.4.6-.9.6-1.4a2 2 0 0 0-4 0H7.5a4.5 4.5 0 0 1 9 0c0 .9-.4 1.8-1 2.6z"/></svg>'

CONSENT = ('By texting us or sending the form, you agree to receive text messages from Over Under Charters '
           'about your inquiry and trip. Message frequency varies. Msg &amp; data rates may apply. '
           'Reply STOP to opt out, HELP for help. See our <a href="/privacy/">Privacy Policy &amp; SMS Terms</a>.')


def head(title, desc, path, image="/img/share.jpg", noindex=False):
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}<link rel="canonical" href="{SITE}{path}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E%F0%9F%8E%A3%3C/text%3E%3C/svg%3E">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:site_name" content="NJ Tuna Charters">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Archivo:wght@400;600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>

<header id="hdr"><div class="wrap">
  <a class="logo" href="/">NJ <span>TUNA</span> CHARTERS</a>
  <nav><a href="/#trips">Trips</a><a href="/#fleet">The fleet</a><a href="/#catch">The catch</a><a href="/#faq">FAQ</a><a href="/#book">Book</a></nav>
  <div class="hcta">
    <a class="btn ghost js-ask" href="/#book">Ask a question</a>
    <a class="btn ghost" href="{SMS}">Text us</a>
    <a class="btn" href="{TEL}">Call 866-682-8862</a>
  </div>
</div></header>
"""


def foot(schemas=()):
    blocks = "".join(f'<script type="application/ld+json">\n{json.dumps(s, indent=1)}\n</script>\n' for s in schemas)
    return f"""
<nav class="mbar" aria-label="Quick contact">
  <a href="{TEL}">{ICON_TEL}Call</a>
  <a href="{SMS}">{ICON_SMS}Text</a>
  <a class="js-ask" href="/#book">{ICON_ASK}Ask</a>
  <a class="hot" href="{BOOK_OFF}" target="_blank" rel="noopener">Book</a>
</nav>

<footer><div class="wrap">
  <span>&copy; <span id="yr">2026</span> Over Under Charters &middot; NJ Tuna Charters &middot; {ADDRESS}</span>
  <span class="footlinks"><a href="/trips/12-hour-tuna-trip/">12-hour trip</a> &middot; <a href="/trips/15-hour-canyon-trip/">15-hour canyon</a> &middot; <a href="/trips/22-hour-overnight-tuna-trip/">22-hour overnight</a> &middot; <a href="/privacy/">Privacy</a></span>
  <span><a href="https://www.overundercharters.com">overundercharters.com</a> &middot; <a href="https://www.facebook.com/fishOverUnder" rel="noopener" target="_blank">Facebook</a> &middot; <a href="https://www.instagram.com/fishoverunder/" rel="noopener" target="_blank">Instagram</a></span>
</div></footer>
{blocks}<script src="/assets/site.js"></script>
<script src="https://widgets.leadconnectorhq.com/loader.js" data-resources-url="https://widgets.leadconnectorhq.com/chat-widget/loader.js" data-widget-id="686254b581758b27dd3bfa13"></script>
</body>
</html>
"""


TRIPS = [
    {
        "slug": "12-hour-tuna-trip",
        "hrs": "12",
        "name": "12-Hour Tuna Trip",
        "title": "12-Hour Tuna Charter from Avalon, NJ | NJ Tuna Charters",
        "desc": "Private 12-hour offshore tuna charter from Avalon, NJ for up to 6. Run 40 to 60 miles out for bluefin and yellowfin and be back the same afternoon.",
        "h1": "12-hour <em>tuna</em> trip",
        "lede": "The classic South Jersey tuna run. Leave Avalon before dawn, fish the offshore grounds all morning and be back at the dock that afternoon.",
        "img": "nj-tuna-offshore", "alt": "Two anglers holding tuna on a 12-hour NJ tuna trip",
        "facts": [("Trip length", "About 12 hours"), ("Departs", "2 to 4 AM, Avalon"), ("Run offshore", "40 to 60 miles"),
                  ("Target", "Bluefin &amp; yellowfin"), ("Group", "Private, up to 6"), ("Back at the dock", "3 to 5 PM")],
        "intro": [
            "Our 12-hour trip is the one most groups start with. It gets you well offshore to the lumps, ridges and temperature breaks where bluefin and yellowfin feed in 30 to 50 fathoms of water, without the longer run to the canyons.",
            "Depending on what the fish are doing, the crew will troll spreaders and ballyhoo, chunk butterfish, or drop jigs and poppers to marked fish. You get to try it all, and every rod, reel, bait and lure is on the boat.",
        ],
        "timeline": [("2 to 4 AM", "Meet the crew at Avalon Marine Center and head out the inlet in the dark."),
                     ("Sunrise", "A 2 to 3 hour run puts you on the grounds 40 to 60 miles out as the sun comes up."),
                     ("Morning to midday", "Troll, chunk or jig, moving with the fish and the bait. This is where the action happens."),
                     ("Early afternoon", "Lines up and run home while the crew cleans your catch."),
                     ("3 to 5 PM", "Back at the dock with fillets for the cooler.")],
        "species": ["Bluefin tuna", "Yellowfin tuna", "Mahi-mahi", "Sharks"],
        "fit": [
            "First offshore trip, or bringing teenagers or newer anglers who'd rather not do a full canyon day.",
            "Groups who want serious tuna fishing and still be home for dinner.",
            "Mid-season, when tuna are holding closer to shore and the long run isn't needed.",
        ],
        "season": "Offshore tuna fishing out of Avalon usually gets going in late June and runs into the fall. NJ bookings open June 1.",
        "faq": [
            ("How far offshore is the 12-hour trip?", "Usually 40 to 60 miles, a 2 to 3 hour run each way depending on where the fish are."),
            ("Is the 12-hour trip good for beginners?", "Yes. It's the most popular first offshore trip. The crew handles the rigging and coaches everyone through hooking and fighting fish."),
            ("What's the difference between the 12-hour and 15-hour trips?", "The 15-hour trip runs farther, 70 to 85 miles to the canyon edge, for a better shot at yellowfin, bigeye, mahi and marlin. The 12-hour trip fishes closer grounds and gets you home earlier."),
        ],
    },
    {
        "slug": "15-hour-canyon-trip",
        "hrs": "15",
        "name": "15-Hour Canyon Trip",
        "title": "15-Hour Canyon Tuna Charter from Avalon, NJ | NJ Tuna Charters",
        "desc": "Private 15-hour canyon tuna charter from Avalon, NJ for up to 6. Troll the Wilmington, Baltimore and nearby canyons for yellowfin, bigeye, mahi and marlin.",
        "h1": "15-hour <em>canyon</em> trip",
        "lede": "A full day on the canyon edge. Leave in the middle of the night, hit the canyons at first light and troll the most productive water off South Jersey until mid-afternoon.",
        "img": "white-marlin", "alt": "White marlin caught on a 15-hour canyon trip",
        "facts": [("Trip length", "About 15 hours"), ("Departs", "Around 2 AM, Avalon"), ("Run offshore", "70 to 85 miles"),
                  ("Target", "Yellowfin, bigeye, mahi"), ("Group", "Private, up to 6"), ("Back at the dock", "Around 5 PM")],
        "intro": [
            "The underwater canyons off South Jersey are where the deep ocean meets the edge of the continental shelf, and they hold the biggest variety of fish in the Mid-Atlantic. On a 15-hour trip we run 70 to 85 miles to fish them, from the Lindenkohl down through the Wilmington and Baltimore canyons to Poormans, wherever the water and the fish line up that week.",
            "The day is mostly trolling: a spread of ballyhoo, spreader bars and lures worked along the edge and over temperature breaks. When the fish show up it can be several rods going off at once.",
        ],
        "timeline": [("Around 2 AM", "Meet at Avalon Marine Center. Grab a nap in the air-conditioned cabin on the 3 to 4 hour run."),
                     ("Daybreak", "Lines in on the canyon edge as the sun comes up, often the hottest bite of the day."),
                     ("All day", "Troll the edge and the breaks for tuna, mahi and billfish, adjusting to the conditions."),
                     ("Early afternoon", "Head for home while the crew cleans and bags your catch."),
                     ("Around 5 PM", "Back in Avalon.")],
        "species": ["Yellowfin tuna", "Bigeye tuna", "Mahi-mahi", "Wahoo", "White marlin", "Blue marlin"],
        "fit": [
            "Anglers who want the canyon experience and the widest mix of species in one day.",
            "Groups chasing a bigeye or a marlin release.",
            "Anyone who has done a 12-hour trip and wants the next step up.",
        ],
        "season": "Canyon fishing is best from mid-summer into the fall, when warm Gulf Stream water pushes in. NJ bookings open June 1.",
        "faq": [
            ("Which canyons do you fish?", "It depends on water temperature and where the fish are that week. Most days we're somewhere between the Lindenkohl and Poormans, including the Wilmington and Baltimore canyons."),
            ("Can I sleep on the way out?", "Yes. Both boats have an air-conditioned cabin with couches, and most guests nap on the run out."),
            ("Do you release marlin?", "Yes. Billfish are released, and the crew will help you get photos before letting them go."),
        ],
    },
    {
        "slug": "22-hour-overnight-tuna-trip",
        "hrs": "22",
        "name": "22-Hour Overnight Canyon Trip",
        "title": "22-Hour Overnight Tuna Charter from Avalon, NJ | NJ Tuna Charters",
        "desc": "Private 22-hour overnight canyon tuna charter from Avalon, NJ for up to 6. Troll the edge, chunk through the night bite and fish the sunrise for bigeye, yellowfin and swordfish.",
        "h1": "22-hour <em>overnight</em> trip",
        "lede": "The ultimate NJ tuna trip. Troll the canyon edge in the afternoon, fish through the night and be there for the sunrise bite. It's often the best shot at big bigeye, yellowfin and bluefin.",
        "img": "swordfish-night", "alt": "Swordfish caught at night on a 22-hour overnight canyon trip",
        "facts": [("Trip length", "About 22 hours"), ("Departs", "Around noon, Avalon"), ("Run offshore", "70 to 85 miles"),
                  ("Target", "Bigeye, yellowfin, swordfish"), ("Group", "Private, up to 6"), ("Back at the dock", "Next morning")],
        "intro": [
            "Tuna feed hardest in low light, and the overnight trip puts you on the canyon edge for both dusk and dawn. We leave around midday, troll the afternoon, then set up for the night: chunking and live-baiting under the lights, with baits deep for swordfish.",
            "At first light we're right where the fish are for the morning bite before running home. Both boats have air-conditioned cabins and sleeping space, so the crew can rotate who's fishing and who's resting.",
        ],
        "timeline": [("Around noon", "Leave Avalon Marine Center and run 3 to 4 hours to the canyons."),
                     ("Afternoon", "Troll the edge for tuna, mahi and billfish."),
                     ("Dusk to dawn", "Set up for the night: chunk and live-bait for tuna, drop deep baits for swordfish. Rest in shifts."),
                     ("Sunrise", "Fish the morning bite, often the best of the trip."),
                     ("Mid-morning", "Run home with the catch cleaned and iced.")],
        "species": ["Bigeye tuna", "Yellowfin tuna", "Bluefin tuna", "Swordfish", "Mako and other sharks", "Mahi-mahi"],
        "fit": [
            "Serious anglers after a trophy bigeye or a swordfish.",
            "Groups who want the full offshore adventure: sunset, a night on the ocean and sunrise in the canyon.",
            "Anyone who'd rather have more hours with lines in the water than in transit.",
        ],
        "season": "Overnight canyon trips run through the summer and into the fall. NJ bookings open June 1, and overnight dates go first, so book early.",
        "faq": [
            ("Where do we sleep on an overnight trip?", "Both boats have an air-conditioned cabin and sleeping space. Bring a pillow or light blanket if you like your own."),
            ("What should I bring for an overnight?", "Everything on our usual list (food, drinks, layers, rain jacket, sunscreen), plus extra food, a warm layer for the night and a change of clothes."),
            ("Do you fish for swordfish at night?", "Yes, when conditions allow. We'll put baits deep for swordfish while chunking for tuna."),
        ],
    },
]


def trip_page(t):
    path = f"/trips/{t['slug']}/"
    others = [o for o in TRIPS if o is not t]
    facts = "".join(f"<div><span>{k}</span><b>{v}</b></div>" for k, v in t["facts"])
    intro = "".join(f"<p>{p}</p>" for p in t["intro"])
    tl = "".join(f"<li><b>{a}</b>{b}</li>" for a, b in t["timeline"])
    chips = "".join(f"<li>{s}</li>" for s in t["species"])
    fit = "".join(f"<li>{f}</li>" for f in t["fit"])
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    other_cards = "".join(
        f'<a class="trip rv" href="/trips/{o["slug"]}/"><img src="/img/{o["img"]}.webp" alt="{o["alt"]}" loading="lazy">'
        f'<span class="hrs">{o["hrs"]}<small>HRS</small></span><h3>{o["name"]}</h3><p>{o["lede"].split(". ")[0]}.</p>'
        f'<span class="go">See this trip &rarr;</span></a>' for o in others)
    schemas = [
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "NJ Tuna Charters", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": t["name"], "item": SITE + path}]},
        {"@context": "https://schema.org", "@type": "TouristTrip", "name": t["name"] + " from Avalon, NJ",
         "description": t["desc"], "url": SITE + path, "image": f"{SITE}/img/{t['img']}.webp",
         "touristType": "Sport fishing",
         "provider": {"@id": SITE + "/#business"},
         "offers": {"@type": "Offer", "url": RATES, "availability": "https://schema.org/InStock"}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]},
    ]
    body = f"""
<section class="subhero">
  <img class="bg" src="/img/{t['img']}.webp" alt="{t['alt']}" fetchpriority="high">
  <div class="wrap">
    <div class="crumbs"><a href="/">NJ Tuna Charters</a> &rsaquo; {t['name']}</div>
    <h1>{t['h1']}</h1>
    <p>{t['lede']}</p>
    <div class="cta">
      <a class="btn" href="{BOOK_OFF}" target="_blank" rel="noopener">Check dates &amp; book</a>
      <a class="btn ghost" href="{SMS}">{ICON_SMS}Text us now</a>
    </div>
  </div>
</section>

<section class="band"><div class="wrap">
  <div class="facts rv">{facts}</div>
  <div class="prose">
    <h2 class="rv">The trip</h2>
    {intro}
    <h2 class="rv">How the day goes</h2>
    <ol class="timeline">{tl}</ol>
    <h2 class="rv">What you'll catch</h2>
    <ul class="chips">{chips}</ul>
    <p>{t['season']}</p>
    <h2 class="rv">Is this the trip for you?</h2>
    <ul>{fit}</ul>
    <p>Every trip is a private charter for your group of up to 6, on OVER UNDER (54' Bertram) or LOW PROFILE (55' Custom Carolina). All captains are USCG-licensed and the charters are commercially insured. Trips depart {ADDRESS}.</p>
    <h2 class="rv">Good to know</h2>
    <div class="faq">{faq}
      <details><summary>How much does it cost?</summary><p>Current rates for every trip are always on our <a href="{RATES}">rates page</a>.</p></details>
      <details><summary>How does the deposit work?</summary><p>A $500 non-refundable deposit reserves your date when you book online. If we have to cancel because of weather, we'll offer you another date or refund your deposit.</p></details>
    </div>
    <p style="margin-top:22px">More questions? See the <a href="/#faq">full FAQ</a> or ask our AI, 24/7.</p>
  </div>

  <div class="ctaband rv">
    <span class="eyebrow">Dates fill fast in summer</span>
    <h2>Book your {t['name'].lower()}</h2>
    <p class="lede">Pick a date and pay the deposit online, or text us your dates and group size and we'll get right back to you.</p>
    <div class="bookbtns">
      <a class="btn" href="{BOOK_OFF}" target="_blank" rel="noopener">Check dates &amp; book</a>
      <a class="btn ghost" href="{SMS}">{ICON_SMS}Text 609-780-9890</a>
      <a class="btn ask js-ask" href="/#book">Ask our AI</a>
    </div>
    <p style="margin:6px 0 0"><a class="ratelink" href="{RATES}">See current rates</a> &middot; Call <a class="ratelink" href="{TEL}">866-682-8862</a></p>
    <p class="consent">{CONSENT}</p>
  </div>

  <h2 class="rv" style="margin-top:64px">Other ways to chase tuna</h2>
  <div class="others">{other_cards}</div>
</div></section>
"""
    return head(t["title"], t["desc"], path, image=f"/img/{t['img']}.webp") + body + foot(schemas)


def privacy_page():
    path = "/privacy/"
    body = f"""
<section class="band" style="padding-top:140px"><div class="wrap prose">
  <div class="crumbs"><a href="/">NJ Tuna Charters</a> &rsaquo; Privacy Policy &amp; SMS Terms</div>
  <h1 style="font-size:clamp(40px,6vw,76px)">Privacy Policy &amp; SMS Terms</h1>
  <p>Last updated: December 1, 2026</p>
  <p>NJ Tuna Charters (njtunacharters.com) is operated by Over Under Holdings LLC, doing business as Over Under Charters ("we", "us"). This page explains what information we collect, how we use it, and the terms for our text messages.</p>

  <h2>Information we collect</h2>
  <ul>
    <li><b>Information you give us:</b> your name, phone number, email address, trip dates, group size and anything else you send through our forms, booking calendar, chat, text messages, email or phone calls.</li>
    <li><b>Booking and payment:</b> when you book online, deposits are processed by our payment processor (Square). We do not see or store your full card number.</li>
    <li><b>Website usage:</b> like most websites, our site and the services it uses (such as our chat and booking tools and Google Fonts) may collect basic technical information like your IP address, browser type and pages visited, and may use cookies to make chat and booking work.</li>
  </ul>

  <h2>How we use it</h2>
  <ul>
    <li>To answer your questions, book and confirm your trip, and contact you about it (including weather updates and schedule changes).</li>
    <li>To process deposits and payments.</li>
    <li>To send occasional updates about trips and availability if you have agreed to receive them. You can opt out at any time.</li>
    <li>To run and improve our website and customer service.</li>
  </ul>

  <h2>How we share it</h2>
  <p>We do not sell your personal information. We share it only with the service providers that help us run our business, such as our customer messaging and booking platform, our payment processor and our email provider, and only so they can provide those services to us. We may also disclose information if required by law.</p>
  <p><b>No mobile information will be shared with third parties or affiliates for marketing or promotional purposes.</b> Text messaging opt-in data and consent are not shared with any third parties.</p>

  <h2>SMS / text message terms</h2>
  <ul>
    <li><b>Program:</b> Over Under Charters sends text messages about your inquiry, bookings, trip details, reminders, weather updates and, if you opt in, occasional offers.</li>
    <li><b>How you opt in:</b> by texting us, by checking the consent box or submitting a form on our site, or by giving us your number and agreeing to receive texts.</li>
    <li><b>Message frequency</b> varies based on your inquiry and bookings.</li>
    <li><b>Message and data rates may apply.</b></li>
    <li><b>To opt out,</b> reply STOP to any message. You'll get one confirmation and no further texts unless you opt in again.</li>
    <li><b>For help,</b> reply HELP or contact us at 866-682-8862 or info@overundercharters.com.</li>
    <li>Carriers are not liable for delayed or undelivered messages.</li>
  </ul>

  <h2>Keeping your information safe</h2>
  <p>We use reputable service providers and reasonable safeguards to protect your information, and we keep it only as long as we need it for the purposes above or as required by law.</p>

  <h2>Your choices</h2>
  <p>You can ask us to see, correct or delete the personal information we hold about you, or to stop sending you messages, by contacting us below.</p>

  <h2>Children</h2>
  <p>Our website is not directed to children under 13, and we do not knowingly collect their personal information.</p>

  <h2>Changes</h2>
  <p>We may update this page from time to time. The date at the top shows when it was last changed.</p>

  <h2>Contact us</h2>
  <p>Over Under Charters (Over Under Holdings LLC)<br>
  Trips depart {ADDRESS}<br>
  Phone: <a href="{TEL}">866-682-8862</a> &middot; Text: 609-780-9890<br>
  Email: <a href="mailto:info@overundercharters.com">info@overundercharters.com</a></p>
</div></section>
"""
    return head("Privacy Policy & SMS Terms | NJ Tuna Charters",
                "How NJ Tuna Charters (Over Under Charters) collects and uses your information, and the terms for our text messages.",
                path) + body + foot()


def main():
    for t in TRIPS:
        out = ROOT / "trips" / t["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(trip_page(t))
    out = ROOT / "privacy" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(privacy_page())
    print("built", len(TRIPS), "trip pages + privacy")


if __name__ == "__main__":
    main()
