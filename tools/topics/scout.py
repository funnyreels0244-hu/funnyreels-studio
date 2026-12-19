#!/usr/bin/env python3
"""Country Court topic scout (free, keyless, official/public endpoints only).

Picks "who invented X / who did it first" topics that have PROOF of interest, so the
nightly factory stops guessing. Writes tools/ops/topic_ideas.json (top 25).

Signals (each one fails soft: if a source is down/blocked we say so in the output):
  a) Wikipedia Pageviews REST API (wikimedia.org, no key) for the English article and the
     article in both countries' languages (titles found with the public langlinks API).
     Last 30 days vs the 30 days before. Uses mwviews (MIT, mediawiki-utilities/python-mwviews)
     when installed, falls back to plain requests.
  b) Reddit public JSON (top of month + origin searches) with a real User-Agent. Reddit often
     blocks cloud IPs; then the signal is marked "blocked" and its weight is skipped.
  c) YouTube public RSS feeds of countryball / food-history channels. A video is an outlier when
     its views are >= 3x that channel's median in the feed (channel-relative idea borrowed from
     aixisstudio/Outlyr, MIT). No YouTube API key.
  d) Seasonal calendar: events in the next 14 days (smaller bonus up to 30 days for lead time).

Score = interest + rivalry heat + twist + timeliness + proof bonuses - penalties.
Penalties: "named after a place" (our proven flop pattern), already covered in eps/*.json,
too close to a covered episode, flashpoint pairs (hard excluded).

Hooks/twists are leads, not verified script facts: run them through the history-fact-check
skill (2 sources) before a script is written.
"""
import datetime as dt
import json
import math
import os
import re
import statistics
import sys
import time
import urllib.parse
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

import requests

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "tools", "ops", "topic_ideas.json")
UA = "funnyreels-topic-scout/1.0 (+https://github.com/funnyreels0244-hu/funnyreels-studio; free research script)"
S = requests.Session()
S.headers["User-Agent"] = UA
NOW = dt.datetime.now(dt.timezone.utc)
TODAY = dt.date.fromisoformat(os.environ["SCOUT_DATE"]) if os.environ.get("SCOUT_DATE") else NOW.date()

FLASHPOINTS = [{"greece", "turkey"}, {"armenia", "azerbaijan"}, {"india", "pakistan"},
               {"israel", "palestine"}, {"china", "taiwan"}, {"russia", "ukraine"}, {"serbia", "kosovo"}]

LANG = {"italy": "it", "china": "zh", "france": "fr", "austria": "de", "germany": "de", "japan": "ja",
        "uk": "en", "england": "en", "scotland": "en", "usa": "en", "canada": "en", "netherlands": "nl",
        "poland": "pl", "russia": "ru", "belgium": "fr", "georgia": "ka", "iraq": "ar", "mexico": "es",
        "spain": "es", "portugal": "pt", "india": "hi", "turkey": "tr", "bulgaria": "bg", "korea": "ko",
        "peru": "es", "chile": "es", "ireland": "en", "argentina": "es", "uruguay": "es", "nigeria": "en",
        "ghana": "en", "senegal": "fr", "morocco": "ar", "algeria": "ar", "lebanon": "ar", "thailand": "th",
        "vietnam": "vi", "finland": "fi", "sweden": "sv", "latvia": "lv", "estonia": "et", "greece": "el",
        "switzerland": "de", "norway": "no", "madagascar": "fr", "denmark": "da", "hungary": "hu",
        "czechia": "cs", "egypt": "ar", "persia": "fa", "iran": "fa", "australia": "en", "ukraine": "uk"}

# heat: 3 = big online rivalry both sides care about, 2 = solid, 1 = mild.
# place: True = the hook leans on "named after a place" (our flop pattern).
# near: covered episode it overlaps with (smaller penalty).
SEEDS = [
    dict(topic="Kimchi", a="korea", b="china", twist="Chili peppers only reached Korea in the 1500s, from the Americas, so the first kimchi wasn't even red",
         hook="In 2020 Korea and China had a full online fight over kimchi after China's pickled-veg 'pao cai' got an ISO standard", wiki="Kimchi", keys=["kimchi"], heat=3, cat="food"),
    dict(topic="Pizza", a="italy", b="usa", twist="Ancient flatbreads with toppings were around long before Naples, and the tomato is from the Americas",
         hook="Order 'peperoni' in Italy and you get bell peppers. Pepperoni is Italian-American", wiki="Pizza", keys=["pizza"], ckeys=["invented pizza"], heat=3, cat="food", near="hawaiian"),
    dict(topic="Ice cream", a="italy", b="china", twist="Persia was chilling sweet drinks with snow ages ago",
         hook="The 'Marco Polo brought ice cream from China' story? Historians call it a myth", wiki="Ice_cream", keys=["ice cream", "gelato"], heat=2, cat="food"),
    dict(topic="Dumplings", a="china", b="japan", twist="Central Asia's manti line is just as old a claim",
         hook="Japan's 'gyoza' is literally the Chinese word 'jiaozi' said a different way", wiki="Dumpling", keys=["dumpling", "gyoza", "jiaozi"], heat=2, cat="food", season=["lunar_new_year"]),
    dict(topic="Ramen", a="japan", b="china", twist="Ramen boomed after WWII thanks to cheap American wheat",
         hook="Japan sold ramen for decades under the name 'shina soba' - basically 'Chinese noodles'", wiki="Ramen", keys=["ramen"], heat=2, cat="food", near="noodles"),
    dict(topic="Sushi", a="japan", b="china", twist="It started as fermented fish in rice along the Mekong, in Southeast Asia",
         hook="The first sushi was fish fermented in rice for months - and people threw the rice away", wiki="Sushi", keys=["sushi"], heat=2, cat="food"),
    dict(topic="Tea", a="china", b="uk", twist="India's Assam tea plant was growing wild the whole time",
         hook="Britain got so hooked on Chinese tea it sent a botanist to sneak tea plants out of China", wiki="Tea", keys=[" tea ", "tea's"], heat=2, cat="food"),
    dict(topic="Gin", a="netherlands", b="england", twist="Italian monks were making juniper tonics centuries earlier",
         hook="The word 'gin' comes from Dutch 'jenever' - England just shortened it", wiki="Gin", keys=["gin ", "jenever"], heat=2, cat="drink"),
    dict(topic="Vodka", a="poland", b="russia", twist="The distilling know-how came from Arab and Persian alchemists",
         hook="Poland points to court records from the 1400s that use the word for vodka", wiki="Vodka", keys=["vodka"], heat=3, cat="drink"),
    dict(topic="Champagne (sparkling wine)", a="france", b="england", twist="Monks in Limoux, southern France, claim bubbly before Champagne did",
         hook="An Englishman described adding sugar to make wine sparkle in 1662, before Dom Perignon's famous years", wiki="Champagne_(wine)", keys=["champagne"], heat=2, cat="drink", place=True, season=["new_year"]),
    dict(topic="Beer", a="germany", b="belgium", twist="Ancient Mesopotamia (today's Iraq) beat both by thousands of years",
         hook="One of the oldest beer recipes is hidden inside a 3,800-year-old Sumerian hymn to a beer goddess", wiki="Beer", keys=["beer"], heat=2, cat="drink"),
    dict(topic="Wine", a="france", b="italy", twist="Georgia has wine jars around 8,000 years old",
         hook="France and Italy fight over wine but Georgia has 8,000-year-old wine jars", wiki="Wine", keys=["wine"], heat=2, cat="drink"),
    dict(topic="Doner kebab", a="turkey", b="germany", twist="Turkey's Bursa had vertical-spit Iskender kebab in the 1800s",
         hook="The doner sandwich as most of Europe knows it is usually credited to Berlin in the 1970s", wiki="Doner_kebab", keys=["doner", "döner", "kebab"], heat=3, cat="food"),
    dict(topic="Curry", a="india", b="uk", twist="Japan got its curry from the British navy, not from India",
         hook="The word 'curry' was mostly spread by the British - India mostly doesn't call its dishes that", wiki="Curry", keys=["curry"], heat=3, cat="food", near="tikka"),
    dict(topic="Fish and chips", a="uk", b="portugal", twist="Belgium and France still claim the chips part",
         hook="Britain's fried fish came with Portuguese Jewish immigrants", wiki="Fish_and_chips", keys=["fish and chips"], heat=2, cat="food", near="fries"),
    dict(topic="Tacos al pastor", a="mexico", b="lebanon", twist="The spit itself goes back to Ottoman doner",
         hook="Mexico's tacos al pastor were inspired by Lebanese immigrants' shawarma", wiki="Al_pastor", keys=["al pastor"], heat=2, cat="food"),
    dict(topic="Cappuccino", a="italy", b="austria", twist="Both are named after the brown robes of Capuchin monks",
         hook="Vienna was drinking a 'Kapuziner' coffee in the 1700s, before Italy's cappuccino", wiki="Cappuccino", keys=["cappuccino"], heat=2, cat="drink", near="coffee"),
    dict(topic="Christmas tree", a="latvia", b="estonia", twist="Germany made it a thing, and Queen Victoria made it global",
         hook="Latvia and Estonia have argued for years over which one had the first Christmas tree", wiki="Christmas_tree", keys=["christmas tree"], heat=2, cat="tradition", season=["christmas"]),
    dict(topic="Santa Claus", a="turkey", b="finland", twist="The Dutch Sinterklaas gave America the name",
         hook="The real Saint Nicholas lived in what's now Turkey - nowhere near the North Pole", wiki="Santa_Claus", keys=["santa", "saint nicholas"], heat=3, cat="tradition", season=["christmas"]),
    dict(topic="Gingerbread", a="germany", b="uk", twist="Spice routes from the Middle East made it possible",
         hook="Queen Elizabeth I is credited with the first gingerbread men, made to look like her guests", wiki="Gingerbread", keys=["gingerbread"], heat=2, cat="food", season=["christmas"]),
    dict(topic="Eggnog", a="uk", b="usa", twist="It comes from a medieval British drink called posset",
         hook="Americans think eggnog is theirs, but it grew out of a medieval British drink called posset", wiki="Eggnog", keys=["eggnog"], heat=1, cat="drink", season=["christmas"]),
    dict(topic="Mulled wine", a="germany", b="sweden", twist="Romans were heating spiced wine 2,000 years ago",
         hook="Germany's Gluehwein vs Sweden's glogg - the Romans were heating spiced wine first", wiki="Mulled_wine", keys=["mulled wine", "glühwein", "glogg", "glögg"], heat=2, cat="drink", season=["christmas"]),
    dict(topic="Fireworks", a="china", b="italy", twist="The colors came much later, in the 1800s",
         hook="China invented fireworks, but Italians get credit for adding the colors in the 1830s", wiki="Fireworks", keys=["firework"], heat=2, cat="invention", season=["new_year"]),
    dict(topic="King cake", a="france", b="spain", twist="The hidden-bean trick goes back to Roman Saturnalia",
         hook="France's galette des rois vs Spain's roscon de reyes - and the hidden-bean trick goes back to the Romans", wiki="King_cake", keys=["king cake", "galette des rois", "roscón", "roscon"], heat=2, cat="food", season=["epiphany"]),
    dict(topic="Haggis", a="scotland", b="england", twist="Ancient Greeks wrote about stuffed stomach dishes",
         hook="One of the earliest known haggis recipes comes from an English cookbook, around 1430", wiki="Haggis", keys=["haggis"], heat=3, cat="food", season=["burns_night"]),
    dict(topic="Yogurt", a="turkey", b="bulgaria", twist="Central Asian nomads were fermenting milk long before either",
         hook="The bacteria in yogurt is literally named after Bulgaria - Lactobacillus bulgaricus", wiki="Yogurt", keys=["yogurt", "yoghurt"], heat=3, cat="food"),
    dict(topic="Schnitzel", a="austria", b="italy", twist="Breaded fried meat shows up in Byzantine and Spanish cooking too",
         hook="The 'Austria stole schnitzel from Milan' story is probably a 19th-century myth", wiki="Schnitzel", keys=["schnitzel", "cotoletta"], heat=3, cat="food"),
    dict(topic="Tennis", a="france", b="uk", twist="Modern lawn tennis was patented by a British major in 1874",
         hook="'Tennis' likely comes from the French 'tenez!' - 'here, take this!'", wiki="Tennis", keys=["tennis"], heat=2, cat="sport"),
    dict(topic="Table tennis", a="uk", b="china", twist="Victorians played it with books as nets and champagne corks as balls",
         hook="China owns ping pong now, but it started as an after-dinner game in Victorian England", wiki="Table_tennis", keys=["ping pong", "table tennis"], heat=2, cat="sport"),
    dict(topic="Ice hockey", a="canada", b="netherlands", twist="Britain had bandy-style ice games too",
         hook="Dutch paintings from the 1600s show people hitting balls on ice with sticks", wiki="Ice_hockey", keys=["hockey"], heat=2, cat="sport"),
    dict(topic="Sauna", a="finland", b="russia", twist="Korea and Turkey have ancient sweat-bath traditions",
         hook="'Sauna' is one of the very few Finnish words the whole world uses", wiki="Sauna", keys=["sauna"], heat=2, cat="tradition"),
    dict(topic="Potato", a="peru", b="ireland", twist="Chile's Chiloe island claims potatoes too",
         hook="Ireland's most famous food comes from Peru, which has thousands of potato varieties", wiki="Potato", keys=["potato"], heat=2, cat="food"),
    dict(topic="Tomato sauce", a="italy", b="mexico", twist="Some Europeans thought tomatoes were poisonous at first",
         hook="Italian food had no tomatoes until they came over from the Americas", wiki="Tomato", keys=["tomato"], heat=3, cat="food"),
    dict(topic="Chili pepper", a="mexico", b="thailand", twist="Portuguese traders carried them across Asia",
         hook="Spicy Thai and Indian food had zero chili peppers before the 1500s", wiki="Chili_pepper", keys=["chili", "chilli"], heat=2, cat="food"),
    dict(topic="Vanilla", a="mexico", b="madagascar", twist="A 12-year-old enslaved boy on Reunion island cracked hand-pollination in 1841",
         hook="Madagascar grows most of the world's vanilla, but vanilla is from Mexico", wiki="Vanilla", keys=["vanilla"], heat=2, cat="food"),
    dict(topic="Peanut butter", a="usa", b="canada", twist="The Aztecs were grinding peanuts into paste centuries ago",
         hook="A Canadian patented peanut paste in 1884, before Americans made it famous", wiki="Peanut_butter", keys=["peanut butter"], heat=2, cat="food"),
    dict(topic="Jollof rice", a="nigeria", b="ghana", twist="It's named after the Wolof empire, in Senegal",
         hook="Nigeria and Ghana fight over jollof, but the name points to Senegal", wiki="Jollof_rice", keys=["jollof"], heat=3, cat="food"),
    dict(topic="Couscous", a="morocco", b="algeria", twist="Four countries put it on UNESCO's list together in 2020",
         hook="Morocco, Algeria, Tunisia and Mauritania put couscous on UNESCO's list together", wiki="Couscous", keys=["couscous"], heat=3, cat="food"),
    dict(topic="Pisco", a="peru", b="chile", twist="Spanish settlers brought the grapes",
         hook="Peru and Chile have fought in court over who gets to call their brandy 'pisco'", wiki="Pisco", keys=["pisco"], heat=3, cat="drink", place=True),
    dict(topic="Tango", a="argentina", b="uruguay", twist="African rhythms like candombe helped shape it",
         hook="Argentina and Uruguay had to put tango on UNESCO's list together in 2009", wiki="Tango", keys=["tango"], heat=3, cat="tradition"),
    dict(topic="Pad thai", a="thailand", b="china", twist="The Thai government pushed it as a national dish",
         hook="Pad thai was promoted by the Thai government in the 1930s-40s, using stir-fried noodles from China", wiki="Pad_thai", keys=["pad thai"], heat=2, cat="food"),
    dict(topic="Pho", a="vietnam", b="france", twist="Chinese rice noodles are in there too",
         hook="One theory says the name pho comes from French 'pot-au-feu'", wiki="Pho", keys=["pho "], heat=2, cat="food"),
    dict(topic="Churros", a="spain", b="portugal", twist="A popular theory links them to China's youtiao",
         hook="One theory says Portuguese sailors got the churro idea from Chinese fried dough", wiki="Churro", keys=["churro"], heat=2, cat="food"),
    dict(topic="Radio", a="italy", b="usa", twist="Russia celebrates its own inventor, Popov, every year on Radio Day",
         hook="In 1943 the US Supreme Court struck down key Marconi radio patents", wiki="Invention_of_radio", keys=["radio"], heat=2, cat="invention"),
    dict(topic="Television", a="uk", b="usa", twist="Japan's Takayanagi showed an electronic TV image in 1926",
         hook="Britain's Baird showed TV in 1926 but America's Farnsworth built the electronic kind we kept", wiki="History_of_television", keys=["television"], heat=2, cat="invention"),
    dict(topic="Computer", a="uk", b="usa", twist="Germany's Zuse had a working programmable computer in 1941",
         hook="Germany had a working programmable computer, the Z3, in 1941", wiki="Z3_(computer)", keys=["computer"], heat=2, cat="invention"),
    dict(topic="Car", a="germany", b="france", twist="A French steam wagon rolled in 1769",
         hook="Germany says Benz 1886, but a French steam wagon was rolling in 1769", wiki="Car", keys=[" car ", "automobile"], heat=2, cat="invention"),
    dict(topic="World Wide Web", a="usa", b="uk", twist="It was built in Switzerland, at CERN",
         hook="The web was invented in Switzerland - by a Brit", wiki="World_Wide_Web", keys=["world wide web", "internet"], heat=2, cat="invention"),
    dict(topic="Bicycle", a="germany", b="france", twist="Scotland has a pedal claim too",
         hook="The first two-wheeler, from Germany in 1817, had no pedals - you pushed with your feet", wiki="Bicycle", keys=["bicycle"], heat=2, cat="invention"),
    dict(topic="Olympics", a="greece", b="france", twist="England's Much Wenlock games inspired the reboot",
         hook="The modern Olympics were restarted by a Frenchman, not a Greek", wiki="Olympic_Games", keys=["olympic"], heat=2, cat="sport"),
    dict(topic="Cheesecake", a="usa", b="greece", twist="Romans spread it across Europe",
         hook="Ancient Greeks reportedly served cheesecake to Olympic athletes", wiki="Cheesecake", keys=["cheesecake"], heat=2, cat="food"),
    dict(topic="Pendulum clock", a="netherlands", b="italy", twist="Galileo designed one but never built it",
         hook="Galileo designed a pendulum clock but a Dutchman, Huygens, actually built it in 1656", wiki="Pendulum_clock", keys=["pendulum"], heat=1, cat="invention"),
    # These exist to prove the filters work (expected to be penalized / excluded):
    dict(topic="Baklava", a="turkey", b="greece", twist="", hook="", wiki="Baklava", keys=["baklava"], heat=3, cat="food"),
    dict(topic="Borscht", a="ukraine", b="russia", twist="", hook="", wiki="Borscht", keys=["borscht"], heat=3, cat="food"),
    dict(topic="Hamburger", a="usa", b="germany", twist="Named after Hamburg", hook="It's named after Hamburg", wiki="Hamburger", keys=["hamburger"], heat=2, cat="food", place=True),
    dict(topic="Hot dog (frankfurter)", a="germany", b="austria", twist="", hook="Frankfurt vs Vienna (wiener)", wiki="Hot_dog", keys=["hot dog", "frankfurter"], heat=2, cat="food", place=True),
    dict(topic="Mayonnaise", a="france", b="spain", twist="", hook="Maybe named after Mahon, Menorca", wiki="Mayonnaise", keys=["mayonnaise"], heat=2, cat="food", place=True),
]

EVENTS_FIXED = [((12, 25), "christmas", "Christmas"), ((12, 31), "new_year", "New Year's Eve"),
                ((1, 6), "epiphany", "Epiphany / Three Kings"), ((1, 7), "christmas", "Orthodox Christmas"),
                ((1, 25), "burns_night", "Burns Night"), ((2, 14), "valentines", "Valentine's Day"),
                ((3, 17), "st_patricks", "St Patrick's Day"), ((3, 20), "nowruz", "Nowruz")]
EVENTS_VARIABLE = {"lunar_new_year": ["2026-02-17", "2027-02-06", "2028-01-26"]}

YT_CHANNELS = {  # channel IDs resolved from public channel pages on 2026-12-19
    "MrSpherical": "UCfhc7xi7-ZDfpVsjIaFjkgw", "Canvas CountryBalls": "UCtO8SnxiUNGljZlqAKsPHQA",
    "Animated History": "UCXRG7M9iRt-zjHI5G5otZSg", "Polandball": "UCS5MPQV_Aq-5t1amRCfZ4Rw",
    "History Matters": "UC22BdTgxefuvUivrjesETjg", "Tasting History": "UCsaGKqPZnGp_7N80hcHySGQ",
    "Weird History Food": "UCNaq5Jh4SQ1oBAjhQ0KPhoA", "History Hit": "UCZwU2G-KVl-P-O-B35chZOQ",
    "OverSimplified": "UCNIuvl7V8zACPpTmmNIqP2A",
}
MIN_MEDIAN = 1000  # ignore tiny channels: 10 views vs a median of 1 is not a signal
REDDIT_FEEDS = ["todayilearned/top.json?t=month&limit=100",
                "todayilearned/search.json?q=invented+OR+originated+OR+%22actually+from%22+OR+%22first+made%22&restrict_sr=1&sort=top&t=year&limit=100",
                "AskHistorians/top.json?t=month&limit=50", "etymology/top.json?t=month&limit=50",
                "food/search.json?q=origin+OR+invented&restrict_sr=1&sort=top&t=year&limit=50",
                "2westerneurope4u/top.json?t=month&limit=100", "europe/top.json?t=month&limit=50"]
ORIGIN_RE = re.compile(r"\b(invent\w*|originat\w*|actually (from|came)|first (made|created)|named after|comes? from|origin of|credited)\b", re.I)


def log(*a):
    print(*a, file=sys.stderr, flush=True)


def get(url, **kw):
    for i in range(3):
        try:
            r = S.get(url, timeout=25, **kw)
            if r.status_code == 429:
                time.sleep(5 * (i + 1)); continue
            return r
        except requests.RequestException as e:
            log("net", url[:80], e); time.sleep(2)
    return None


# ---------- a) Wikipedia ----------
_LL = {}


def langlink(title, lang):
    """Canonical title of the English article (redirects followed) or its interlanguage twin."""
    key = (title, lang)
    if key in _LL:
        return _LL[key]
    params = {"action": "query", "titles": title.replace("_", " "), "redirects": 1, "format": "json", "formatversion": 2}
    if lang != "en":
        params.update(prop="langlinks", lllang=lang)
    r = get("https://en.wikipedia.org/w/api.php", params=params)
    out = None
    try:
        page = r.json()["query"]["pages"][0]
        if lang == "en":
            out = None if page.get("missing") else page["title"].replace(" ", "_")
        else:
            lls = page.get("langlinks", [])
            out = lls[0]["title"].replace(" ", "_") if lls else None
    except Exception as e:
        log("langlink", title, lang, e)
    _LL[key] = out
    return out


def views_requests(project, title, start, end):
    url = ("https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/%s/all-access/user/%s/daily/%s/%s"
           % (project, urllib.parse.quote(title, safe=""), start.strftime("%Y%m%d"), end.strftime("%Y%m%d")))
    r = get(url)
    if r is None or r.status_code != 200:
        return None
    return {it["timestamp"][:8]: it["views"] for it in r.json().get("items", [])}


try:
    from mwviews.api import PageviewsClient  # MIT, mediawiki-utilities/python-mwviews
    MW = PageviewsClient(user_agent=UA, parallelism=4)
except Exception:
    MW = None
MW_FALLBACKS = []


def views(project, title, start, end):
    if MW is not None:
        try:
            d = MW.article_views(project, [title], access="all-access", agent="user", granularity="daily", start=start.strftime("%Y%m%d"), end=end.strftime("%Y%m%d"))
            out = {}
            for day, row in d.items():
                v = list(row.values())[0] if row else None
                if v is not None:
                    out[day.strftime("%Y%m%d")] = v
            if out:
                return out
        except Exception as e:
            MW_FALLBACKS.append(f"{project}:{title}")
    return views_requests(project, title, start, end)


def wiki_signal(seed):
    end = TODAY - dt.timedelta(days=1)
    start = end - dt.timedelta(days=59)
    mid = (end - dt.timedelta(days=29)).strftime("%Y%m%d")
    langs = []
    for c in (seed["a"], seed["b"]):
        l = LANG.get(c, "en")
        if l not in langs:
            langs.append(l)
    if "en" not in langs:
        langs.insert(0, "en")
    res = {}
    for l in langs:
        t = langlink(seed["wiki"], l)
        if not t:
            continue
        d = views(f"{l}.wikipedia", t, start, end)
        if not d:
            continue
        last = sum(v for k, v in d.items() if k >= mid)
        prev = sum(v for k, v in d.items() if k < mid)
        res[l] = {"title": t, "last30": last, "prev30": prev,
                  "link": f"https://pageviews.wmcloud.org/?project={l}.wikipedia.org&pages={urllib.parse.quote(t)}&range=latest-60"}
    return res


# ---------- b) Reddit ----------
def reddit_auth():
    """Optional: Reddit's official free app-only OAuth. Anonymous JSON is 403 from cloud IPs (GitHub Actions).
    Set repo secrets REDDIT_CLIENT_ID / REDDIT_CLIENT_SECRET (free 'script' app at reddit.com/prefs/apps)."""
    cid, sec = os.environ.get("REDDIT_CLIENT_ID"), os.environ.get("REDDIT_CLIENT_SECRET")
    if not (cid and sec):
        return "https://www.reddit.com/r/", {}, "anonymous"
    r = None
    try:
        r = S.post("https://www.reddit.com/api/v1/access_token", auth=(cid, sec),
                   data={"grant_type": "client_credentials"}, timeout=25)
        tok = r.json().get("access_token") if r.status_code == 200 else None
    except Exception:
        tok = None
    if not tok:
        return "https://www.reddit.com/r/", {}, f"oauth failed (HTTP {getattr(r, 'status_code', '?')}), anonymous"
    return "https://oauth.reddit.com/r/", {"Authorization": "bearer " + tok}, "oauth app-only"


def reddit_posts():
    posts, status = [], {}
    base, auth, mode = reddit_auth()
    status["_mode"] = mode
    for feed in REDDIT_FEEDS:
        r = get(base + feed, headers={"Accept": "application/json", **auth})
        code = r.status_code if r is not None else "error"
        status[feed.split("?")[0]] = code
        if r is not None and r.status_code == 200:
            try:
                for ch in r.json()["data"]["children"]:
                    d = ch["data"]
                    posts.append({"title": d.get("title", ""), "score": d.get("score", 0), "sub": d.get("subreddit"),
                                  "link": "https://www.reddit.com" + d.get("permalink", "")})
            except Exception as e:
                status[feed.split("?")[0]] = f"parse error {e}"
        time.sleep(2)
    return posts, status


# ---------- c) YouTube RSS ----------
NS = {"a": "http://www.w3.org/2005/Atom", "media": "http://search.yahoo.com/mrss/"}


def yt_channel(item):
    name, cid = item
    r = get(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}")
    if r is None or r.status_code != 200:
        return name, None, f"HTTP {getattr(r, 'status_code', 'error')}"
    try:
        root = ET.fromstring(r.content)
    except ET.ParseError as e:
        return name, None, f"parse {e}"
    vids = []
    for e in root.findall("a:entry", NS):
        st = e.find(".//media:statistics", NS)
        vids.append({"title": e.findtext("a:title", "", NS), "views": int(st.get("views")) if st is not None else 0,
                     "published": (e.findtext("a:published", "", NS) or "")[:10], "link": e.find("a:link", NS).get("href")})
    return name, vids, "ok" if vids else "empty feed"


def yt_outliers():
    with ThreadPoolExecutor(5) as ex:
        rows = list(ex.map(yt_channel, YT_CHANNELS.items()))
    all_vids, outliers, status = [], [], {}
    for name, vids, st in rows:
        status[name] = st
        if not vids:
            continue
        med = statistics.median([v["views"] for v in vids]) or 1
        for v in vids:
            v.update(channel=name, channel_median=int(med), ratio=round(v["views"] / med, 2))
            all_vids.append(v)
            if len(vids) >= 5 and med >= MIN_MEDIAN and v["ratio"] >= 3:
                outliers.append(v)
    outliers.sort(key=lambda v: -v["ratio"])
    return all_vids, outliers, status


# ---------- d) calendar ----------
def upcoming_events():
    ev = []
    for (m, d), tag, name in EVENTS_FIXED:
        for y in (TODAY.year, TODAY.year + 1):
            day = dt.date(y, m, d)
            delta = (day - TODAY).days
            if 0 <= delta <= 30:
                ev.append({"tag": tag, "name": name, "date": day.isoformat(), "days_away": delta})
    for tag, days in EVENTS_VARIABLE.items():
        for s in days:
            delta = (dt.date.fromisoformat(s) - TODAY).days
            if 0 <= delta <= 30:
                ev.append({"tag": tag, "name": tag.replace("_", " ").title(), "date": s, "days_away": delta})
    return sorted(ev, key=lambda e: e["days_away"])


# ---------- covered episodes ----------
def covered_text():
    import glob
    txt = []
    for f in glob.glob(os.path.join(ROOT, "eps", "*.json")):
        txt.append(os.path.basename(f)[:-5])
        try:
            d = json.load(open(f))
            txt.append(str(d.get("title", "")).replace("\n", " "))
        except Exception:
            pass
    return " ".join(txt).lower()


def matches(text, keys):
    """Word-start match; keys written with surrounding spaces (' tea ') must match a whole word (plural ok)."""
    t = text.lower()
    for k in keys:
        strict = k != k.strip()
        pat = r"\b" + re.escape(k.strip().lower()) + (r"s?\b" if strict else "")
        if re.search(pat, t):
            return True
    return False


def main():
    log("scout date", TODAY)
    events = upcoming_events()
    covered = covered_text()
    posts, reddit_status = reddit_posts()
    reddit_ok = bool(posts)
    all_vids, outliers, yt_status = yt_outliers()
    with ThreadPoolExecutor(6) as ex:
        wikis = list(ex.map(wiki_signal, SEEDS))

    ideas, excluded = [], []
    for seed, wk in zip(SEEDS, wikis):
        pair = {seed["a"], seed["b"]}
        flags, score, parts = [], 0.0, {}
        if pair in FLASHPOINTS:
            excluded.append({"topic": seed["topic"], "why": "flashpoint pair"}); continue
        if matches(covered, seed.get("ckeys", seed["keys"])):
            excluded.append({"topic": seed["topic"], "why": "already covered in eps/"}); continue
        en = wk.get("en", {})
        total = sum(v["last30"] for v in wk.values())
        prev = sum(v["prev30"] for v in wk.values())
        parts["interest_wiki"] = round(min(30.0, max(0.0, (math.log10(total + 1) - 3) * 12)), 1)  # 1k=0, ~316k=30
        rp = [p for p in posts if matches(p["title"], seed["keys"])]
        rp.sort(key=lambda p: -p["score"])
        parts["interest_reddit"] = round(min(10.0, math.log10(sum(p["score"] for p in rp) + 1) * 2.5), 1) if rp else 0.0
        local = [wk[l]["last30"] for l in wk if l != "en"]
        both_care = min(local) if len(local) >= 2 else (local[0] if local else en.get("last30", 0) // 10)
        parts["rivalry"] = round(seed["heat"] * 5 + min(5.0, max(0.0, math.log10(both_care + 1) - 2) * 2), 1)
        parts["twist"] = 10.0 if seed.get("twist") else 0.0
        growth = (total / prev) if prev else 1.0
        parts["rising"] = round(max(0.0, min(10.0, (growth - 1.0) * 25)), 1)
        ev_hit = [e for e in events if e["tag"] in seed.get("season", [])]
        parts["season"] = (15.0 if ev_hit[0]["days_away"] <= 14 else 7.0) if ev_hit else 0.0
        if ev_hit:  # a seasonal spike is already paid for by the season bonus; don't count it twice
            parts["rising"] = round(parts["rising"] / 2, 1)
        yt_hit = [v for v in outliers if matches(v["title"], seed["keys"])]
        yt_any = [v for v in all_vids if matches(v["title"], seed["keys"])]
        parts["yt_proof"] = 10.0 if yt_hit else (3.0 if yt_any else 0.0)
        parts["format_fit"] = 5.0 if seed["cat"] in ("food", "drink") else 2.0  # past winners were all food/drink
        pen = 0.0
        if seed.get("place"):
            pen += 25; flags.append("named-after-a-place (flop pattern)")
        if seed.get("near"):
            pen += 8; flags.append(f"close to covered ep '{seed['near']}'")
        if not seed.get("hook"):
            pen += 10; flags.append("no hook yet")
        parts["penalty"] = -pen
        score = round(sum(parts.values()), 1)
        evidence = {"wikipedia": {l: {k: v[k] for k in ("title", "last30", "prev30", "link")} for l, v in wk.items()},
                    "wiki_total_last30": total, "wiki_growth_vs_prev30": round(growth, 2),
                    "reddit": [{k: p[k] for k in ("title", "score", "sub", "link")} for p in rp[:3]],
                    "youtube_outliers": [{k: v[k] for k in ("channel", "title", "views", "channel_median", "ratio", "link")} for v in yt_hit[:3]],
                    "youtube_mentions": len(yt_any), "upcoming_event": ev_hit[0] if ev_hit else None}
        ideas.append({"topic": seed["topic"], "countries": [seed["a"].upper(), seed["b"].upper()], "hook": seed["hook"],
                      "twist": seed["twist"], "category": seed["cat"], "evidence": evidence, "score": score,
                      "score_parts": parts, "flags": flags, "fact_check": "REQUIRED - hook/twist are leads; verify with 2 sources before scripting"})
    ideas.sort(key=lambda x: -x["score"])

    seed_keys = [k for s in SEEDS for k in s["keys"]]
    leads = [p for p in posts if ORIGIN_RE.search(p["title"]) and not matches(p["title"], seed_keys)]
    leads.sort(key=lambda p: -p["score"])
    out = {
        "generated_utc": NOW.strftime("%Y-%m-%dT%H:%M:%SZ"), "scout_date": TODAY.isoformat(),
        "how_to_use": "Pick from 'ideas' top-down. Skip anything with flags unless the evidence is huge. Fact-check hook+twist first.",
        "sources_status": {"wikipedia": f"{sum(1 for w in wikis if w)}/{len(SEEDS)} topics got pageviews",
                           "wikipedia_client": ("mwviews" if MW else "requests") + (f" (plain-requests fallback for {len(MW_FALLBACKS)} titles)" if MW_FALLBACKS else ""),
                           "reddit": "ok" if reddit_ok else "blocked/unavailable (signal skipped, weight 0)", "reddit_feeds": reddit_status,
                           "youtube_rss": yt_status},
        "upcoming_events": events,
        "ideas": ideas[:25],
        "format_outliers": [{k: v[k] for k in ("channel", "title", "views", "channel_median", "ratio", "published", "link")} for v in outliers[:15]],
        "new_leads_from_reddit": [{k: p[k] for k in ("title", "score", "sub", "link")} for p in leads[:15]],
        "excluded": excluded,
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    log("wrote", OUT, "ideas:", len(out["ideas"]), "reddit:", out["sources_status"]["reddit"])
    for i in out["ideas"][:10]:
        log(f"{i['score']:6.1f}  {i['topic']}  {i['countries']}")
    if not any(w for w in wikis):
        log("::error::no Wikipedia data at all - refusing to call this a good run"); sys.exit(1)


if __name__ == "__main__":
    main()
