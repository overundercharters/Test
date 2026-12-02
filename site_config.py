"""Site settings and content for njtunacharters.com.

To make a new feeder site: copy this repo, then edit ONLY this file (plus
index.html and img/), and run:  python3 tools/build_pages.py
House rules: never show prices (link to the rates page), never name a captain.
"""
DOMAIN = "njtunacharters.com"
SITE = "https://" + DOMAIN
SITE_NAME = "NJ Tuna Charters"
LOGO_HTML = 'NJ <span>TUNA</span> CHARTERS'
NAV = [("/#trips", "Trips"), ("/#fleet", "The fleet"), ("/#catch", "The catch"), ("/#faq", "FAQ"), ("/#book", "Book")]
SMS_BODY = "Hi%2C%20I%27m%20interested%20in%20a%20NJ%20tuna%20trip.%20Dates%3A%20%20Group%20size%3A%20"
OTHERS_HEADING = "Other ways to chase tuna"
LOCATION_SUFFIX = "from Avalon, NJ"   # used in trip schema names
DEFAULT_BOOK = "offshore"             # trip type for the mobile-bar Book button
BOATS_LINE = ("Every trip is a private charter for your group of up to 6, on OVER UNDER (54' Bertram) or "
              "LOW PROFILE (55' Custom Carolina). All captains are USCG-licensed and the charters are commercially insured.")
DEPOSIT = {"offshore": "$500", "inshore": "$150", "bahamas": "$500"}

# Shared business details (same on every Over Under site)
RATES = "https://overundercharters.com/fishing-charters/daily-rates/"
BOOK_BASE = "https://book.overundercharters.com/"
TEL = "tel:+18666828862"
TEL_SHOW = "866-682-8862"
SMS_NUMBER = "+16097809890"
SMS_SHOW = "609-780-9890"
ADDRESS = "Avalon Marine Center, 701 Old Avalon Blvd, Avalon, NJ 08202"
GHL_CHAT_WIDGET = "686254b581758b27dd3bfa13"
SOCIAL = [("https://www.overundercharters.com", "overundercharters.com"),
          ("https://www.facebook.com/fishOverUnder", "Facebook"),
          ("https://www.instagram.com/fishoverunder/", "Instagram")]
PRIVACY_UPDATED = "December 1, 2026"

# Trip pages. "book" = offshore | inshore | bahamas; "short" = footer link text.
TRIPS = [
    {
        "slug": "12-hour-tuna-trip",
        "short": "12-hour trip", "book": "offshore",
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
        "short": "15-hour canyon", "book": "offshore",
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
        "short": "22-hour overnight", "book": "offshore",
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

