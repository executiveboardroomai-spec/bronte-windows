import json, os, re, html, shutil, datetime
from data import *
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = ROOT + "/site"
E = html.escape
WAL = f"https://wa.me/{C['wa']}?text=" + "Hi%20Bronte%2C%20I%27d%20like%20a%20price%20for%20new%20windows%20or%20doors."
def svg(p, vb="0 0 24 24", extra=""): return f'<svg viewBox="{vb}" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{extra}>{p}</svg>'
I = dict(
 tel=svg('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>'),
 wa='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>',
 ar=svg('<path d="M5 12h14M13 6l6 6-6 6"/>', extra=' class="ar"'),
 tick=svg('<path d="M4 12.5l5 5L20 6.5"/>'),
 shield=svg('<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>'),
 pound=svg('<path d="M16 6.5A4 4 0 0 0 8.5 8v12M6 13h8M6 20h12"/>'),
 clock=svg('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
 leaf=svg('<path d="M5 19c8 0 14-6 14-15-9 0-15 6-15 14M5 19l7-7"/>'),
 bank=svg('<path d="M3 10l9-6 9 6M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 20h18"/>'),
 card=svg('<rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="M2.5 10h19M6 15h4"/>'),
 cal=svg('<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 9h17M8 2.5v4M16 2.5v4M8 13h3M8 16.5h6"/>'),
 up=svg('<path d="M12 16V4M7 9l5-5 5 5M4 16v3a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-3"/>'),
 pin=svg('<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>'),
 mail=svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6.5L12 13l8.5-6.5"/>'),
 home=svg('<path d="M3 11l9-7 9 7M5 9.5V20h14V9.5"/>'),
 ruler=svg('<path d="M3 17L17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/>'),
 lock=svg('<rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>'),
)
LOGO = '<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M7 38V18.5a13 13 0 0 1 26 0V38z" fill="currentColor"/><path d="M20 8v30M11 23.5h18" stroke="#cbb68c" stroke-width="1.7"/></svg>'
def logo(cls=""): return f'<a class="logo {cls}" href="index.html" aria-label="Bronte Windows and Doors, home">{LOGO}<span><b>Bronte</b><small>Windows &amp; Doors</small></span></a>'
NAV = [("windows.html", "Windows"), ("composite-doors.html", "Doors"), ("garden-doors.html", "Garden doors"), ("prices.html", "Prices"), ("visualiser.html", "Visualiser"), ("our-work.html", "Our work"), ("about.html", "About")]
def wa(label="WhatsApp us", cls="", loc=""): return f'<a class="btn wa {cls}" href="{WAL}" data-loc="{loc}" target="_blank" rel="noopener">{I["wa"]}{label}</a>'
def callbtn(cls="line", loc=""): return f'<a class="btn {cls}" href="tel:{C["phoneHref"]}" data-loc="{loc}">{I["tel"]}{C["phone"]}</a>'
def cta(label="Get my price", href="prices.html#calc", cls=""): return f'<a class="btn {cls}" href="{href}">{label}{I["ar"]}</a>'

def header(cur, lp=False):
    if lp:
        return f'<header class="hd"><div class="wrap">{logo()}<div class="hd-cta" style="margin-left:auto"><a class="tel" href="tel:{C["phoneHref"]}" data-loc="header" style="display:inline">{C["phone"]}</a>{wa("WhatsApp","","header")}</div></div></header>'
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == cur else ""}>{t}</a>' for h, t in NAV)
    mnav = "".join(f'<a class="m" href="{h}">{t}</a>' for h, t in NAV + [("questions.html", "Questions"), ("book.html", "Book a survey")])
    return (f'<header class="hd"><div class="wrap">{logo()}<nav class="nav" aria-label="Main">{nav}</nav><div class="hd-cta"><a class="tel" href="tel:{C["phoneHref"]}" data-loc="header">{C["phone"]}</a>{cta("Get my price")}</div>'
            f'<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="menu"><i></i></button></div></header>'
            f'<div class="menu" id="menu">{mnav}<div class="row">{cta("Get my price")}{wa("WhatsApp us","","menu")}</div><p style="margin-top:22px">Or call <a class="tel" href="tel:{C["phoneHref"]}">{C["phone"]}</a>, {C["hours"]}.</p></div>')

def footer(lp=False, calc=False):
    towns = "".join(f'<li><a href="windows-{s}.html">{n}</a></li>' for s, n, *_ in TOWNS[:8])
    return f'''<footer class="ft"><div class="wrap"><div class="cols4">
<div>{logo()}<p>Windows, composite doors and garden doors, supplied and fitted across Yorkshire, with prices you can see before anyone visits.</p>
<p><a href="tel:{C["phoneHref"]}" data-loc="footer">{C["phone"]}</a><br><a href="mailto:{C["email"]}">{C["email"]}</a><br>{C["hours"]}</p></div>
<div><h4>Products</h4><ul><li><a href="windows.html">Replacement windows</a></li><li><a href="composite-doors.html">Composite front doors</a></li><li><a href="garden-doors.html">Bifold, French and patio doors</a></li><li><a href="prices.html">Prices</a></li><li><a href="visualiser.html">Home visualiser</a></li></ul></div>
<div><h4>Areas</h4><ul>{towns}</ul></div>
<div><h4>Help</h4><ul><li><a href="our-work.html">Our work</a></li><li><a href="about.html">About Bronte</a></li><li><a href="questions.html">Questions</a></li><li><a href="book.html">Book a survey</a></li><li><a href="{C["facebook"]}" rel="noopener" target="_blank">Facebook</a></li></ul></div></div>
<div class="marks"><span><b>Eurocell</b> frames, made and recycled in the UK</span><span><b>Door-Stop</b> composite doors</span><span><b>Ultion</b> locks</span><span>Tested to <b>PAS 24</b> and <b>Secured by Design</b></span><span>Energy ratings up to <b>A++</b></span></div>
<p class="legal">© {datetime.date.today().year} {C["legal"]}, trading as {C["brand"]}. Registered in England and Wales, company number {C["number"]}. Registered office: {C["reg"]}.<br>
<a href="privacy.html">Privacy policy</a> · <a href="cookies.html">Cookie policy</a> · <a href="terms.html">Terms</a> · <a href="accessibility.html">Accessibility</a> · <button type="button" data-cc-open>Cookie settings</button> · Secure connection (HTTPS) · Photography: Bronte jobs and Unsplash</p></div></footer>
<nav class="mbar" aria-label="Contact us"><a href="tel:{C["phoneHref"]}" data-loc="bar">{I["tel"]}Call</a><a class="w" href="{WAL}" data-loc="bar" target="_blank" rel="noopener">{I["wa"]}WhatsApp</a><a class="p" href="{"#book" if lp else ("#calc" if calc else "prices.html#calc")}">{"Free survey" if lp else "Get my price"}</a></nav>
<div class="cc" role="dialog" aria-label="Cookies"><p>We use cookies to see which pages and adverts help people, only if you say yes. <a href="cookies.html">Cookie policy</a></p><div class="row"><button class="btn" data-cc="all">Accept all</button><button class="btn line" data-cc="essential">Essential only</button></div></div>'''

def page(fn, title, desc, body, cur=None, ld=(), lp=False, noindex=False, canonical=None, preload=None):
    robots = '<meta name="robots" content="noindex,nofollow">' if (not C["live"] or noindex) else ""
    can = canonical or ("" if fn == "index.html" else fn)
    br = dict(wa=C["wa"], pricing=SELL, rear=REAR, leadApi=C["leadApi"], visApi=C["visApi"], ads=C["ads"], preview=not C["live"])
    gtag = ""
    if C["ads"]["awId"] or C["ads"]["ga4"]:
        ids = [x for x in (C["ads"]["awId"], C["ads"]["ga4"]) if x]
        gtag = f'<script async src="https://www.googletagmanager.com/gtag/js?id={ids[0]}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("consent","default",{{ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied",analytics_storage:"denied",wait_for_update:500}});gtag("js",new Date());{"".join(f"gtag(\"config\",\"{i}\");" for i in ids)}</script>'
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (BIZ,) + tuple(ld))
    pre = f'<link rel="preload" as="image" href="{preload[0]}" media="{preload[1]}" fetchpriority="high">' if preload else ""
    strip = '' if C["live"] else '<div class="preview">Preview site. Forms do not send yet.</div>'
    doc = f'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">{robots}<link rel="canonical" href="{C["domain"]}/{can}">
<meta name="theme-color" content="#212528"><link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="img/icon-180.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="{C["brand"]}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:image" content="{C["domain"]}/img/share.jpg"><meta property="og:locale" content="en_GB"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="fonts/fraunces-latin-opsz-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="fonts/instrument-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>{pre}
<link rel="stylesheet" href="css/site.css?v={VER}">{gtag}{lds}</head><body><a class="skip" href="#main">Skip to content</a>{strip}{header(cur, lp)}<main id="main">{body}</main>{footer(lp, 'id="calc"' in body)}
<script>window.BR={json.dumps(br)}</script><script src="js/site.js?v={VER}" defer></script></body></html>'''
    doc = re.sub(r"\n\s*\n", "\n", doc)
    open(OUT + "/" + fn, "w").write(doc); PAGES.append((fn, noindex or lp))

BIZ = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": C["domain"] + "/#business", "name": C["brand"], "legalName": C["legal"],
  "url": C["domain"] + "/", "telephone": "+44 1274 265984", "email": C["email"], "image": C["domain"] + "/img/share.jpg", "priceRange": "££",
  "address": {"@type": "PostalAddress", "streetAddress": "Ebor House, 1-3 Kipping Lane, Thornton", "addressLocality": "Bradford", "postalCode": "BD13 3EH", "addressCountry": "GB"},
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:00", "closes": "17:00"}],
  "areaServed": [{"@type": "City", "name": n} for _, n, *_ in TOWNS], "sameAs": [C["facebook"]]}
def faqld(keys): return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": FAQ[k][0], "acceptedAnswer": {"@type": "Answer", "text": FAQ[k][1]}} for k in keys]}
def crumbld(items): return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": C["domain"] + "/" + h} for i, (h, n) in enumerate(items)]}
def svcld(name, desc, lo, hi): return {"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc, "provider": {"@id": C["domain"] + "/#business"}, "areaServed": "Yorkshire", "offers": {"@type": "AggregateOffer", "priceCurrency": "GBP", "lowPrice": lo, "highPrice": hi}}
def crumbs(items): return '<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / ' + " / ".join(f'<a href="{h}">{n}</a>' if h else n for h, n in items) + "</nav>"

# ---------- blocks ----------
def img(src, alt, w, h, cls="", lazy=True, sizes=None, extra=""):
    return f'<img src="{src}" alt="{E(alt)}" width="{w}" height="{h}"{" loading=lazy decoding=async" if lazy else ""}{f" class={cls}" if cls else ""}{f" sizes=\"{sizes}\"" if sizes else ""}{extra}>'
def band():
    items = [(I["shield"], "10 years", "on window and uPVC door frames, 5 on the glass"), (I["pound"], "25% deposit", "the rest once every window is signed off with you"), (I["clock"], "Most homes in a day", "never left open overnight"), (I["leaf"], "Up to A++", "U-values as low as 0.9 W/m²K")]
    return '<section class="band" aria-label="Our promises"><div class="wrap"><ul>' + "".join(f"<li>{i}<div><b>{a}</b>{b}</div></li>" for i, a, b in items) + "</ul></div></section>"

def calculator(preset="home", heading=True, h2="Your price, <em>worked out in the open.</em>", lede=None, sec_cls="sec"):
    lede = lede or "Every price is worked out the same way: what your frames cost us from Eurocell, a fixed fitting charge, and the same fair margin for every customer. No haggling and no made up discounts. Your surveyor confirms the figure in writing after measuring."
    ex = EXAMPLES[1][2]
    exl = f'<p class="example">Example: a three bed semi with six windows comes to <b>{gbp(ex[0])} to {gbp(ex[1])}</b>, supplied and fitted. That house is already set up below, so change it to match yours. You do not need to give us your number to see a price.</p>' if preset == "home" else '<p class="example">You do not need to give us your number to see a price.</p>'
    head = f'<div class="head2"><h2>{h2}</h2><div><p class="lede">{lede}</p>{exl}</div></div>' if heading else ""
    return f'''<section class="{sec_cls}" id="price"><div class="wrap">{head}<div class="calc" id="calc" data-preset="{preset}"><div class="panel"><div id="calcForm"><noscript><p>The price calculator needs JavaScript. Call {C["phone"]} or WhatsApp us and we will price it for you.</p></noscript></div></div>
<aside class="out" aria-live="polite"><p class="k">Your guide price, supplied and fitted</p><p class="tot" id="priceOut">£0</p><p class="inc">Includes taking out and disposing of the old frames.</p><ul id="priceLines"></ul>
<a class="btn light" href="#book">Book my free survey{I["ar"]}</a><div class="row">{wa("Send it on WhatsApp","full","calc")}</div><p class="pay">25% deposit to go ahead. The rest once we have been round every window with you and you are happy. Bank transfer, card or finance.</p></aside></div></div></section>'''

def range_cards():
    cards = [("windows.html", "img/jobs/job-26.webp", 1050, 1400, "Stone detached house with new white windows and a bay", "Windows", "Casement, flush sash and bay windows, made to measure in white, grey or woodgrain.", f"From {gbp(FROM_WINDOW)} a window"),
             ("composite-doors.html", "img/door-ivy.webp", 1100, 1648, "Anthracite grey front door framed by ivy", "Front doors", "Door-Stop composite doors in 19 colours, with Ultion locks.", f"From {gbp(FROM_DOOR)} fitted"),
             ("garden-doors.html", "img/garden-sliding.webp", 1800, 1201, "Wide anthracite sliding doors opening on to a garden", "Garden doors", "Bifolds up to 6 metres, sliding patio doors and French doors.", f"From {gbp(REAR['french']['lo'])}")]
    return '<div class="range">' + "".join(f'<a class="card rv" href="{h}">{img(s, a, w, hh, sizes="(max-width:980px) 100vw, 40vw")}<div class="in"><h3>{t}</h3><p>{d}</p><div class="from"><b>{f}</b>{I["ar"]}</div></div></a>' for h, s, w, hh, a, t, d, f in cards) + "</div>"

def ba_block(h2="One tired window, <em>made new.</em>", lede="A rendered cottage with a dated white window in an arched opening. We fitted a Chartwell Green flush frame with Georgian bars, made to the curve of the arch. Drag the line to compare.", dark=False):
    spec = [("Frame", "Eurocell, Chartwell Green"), ("Style", "Flush, with Georgian bars"), ("Opening", "Arched head, made to measure"), ("Fitted", "In a day")]
    return f'''<section class="sec{" dark" if dark else ""}"><div class="wrap ba-wrap"><div class="ba clip" style="--p:50%">{img("img/ba-before.webp","The window before, old white uPVC",1050,1140)}<div class="aft">{img("img/ba-after.webp","The same window after, Chartwell Green with Georgian bars",1050,1140)}</div><span class="bar"></span><span class="knob">{svg('<path d="M9 6l-6 6 6 6M15 6l6 6-6 6"/>')}</span><span class="t l">Before</span><span class="t r">After</span><input type="range" min="0" max="100" value="50" aria-label="Drag to compare before and after"></div>
<div><h2>{h2}</h2><p class="lede" style="margin-top:22px">{lede}</p><ul class="spec">{"".join(f"<li><span>{a}</span><span>{b}</span></li>" for a, b in spec)}</ul><div class="row" style="margin-top:30px">{cta("See more of our work","our-work.html","line")}</div></div></div></section>'''

def colours(h2="Your colour, <em>inside and out.</em>"):
    sw = "".join(f'<div class="sw"><i style="background:{c}"{" class=wood" if "ood" in n else ""}></i><b>{n}</b><span>{t or "Smooth"}</span></div>' for n, c, t in COLOURS)
    return f'''<section class="sec"><div class="wrap"><div class="head2"><h2>{h2}</h2><p class="lede">Every frame is white inside as standard, or you can have the colour on both sides. These are the most popular. There are over 30 more made to order, and your surveyor brings real samples to your home.</p></div><div class="swatches rv">{sw}</div>
<div class="profiles"><div><b>Chamfered</b><p>A clean, straight edge. The modern favourite on semis and new builds.</p></div><div><b>Ovolo</b><p>A softer, sculpted edge that suits older and period homes.</p></div><div><b>Flush sash</b><p>Sits flat in the frame like traditional timber, without the painting or the rot.</p></div></div></div></section>'''

def rail(ids=None):
    ids = ids or [26, 14, 12, 24, 18, 11, 8, 7, 9, 21, 2, 17]
    figs = "".join(f'<figure>{img(f"img/jobs/job-{i:02d}-s.webp", JOBS[i-1][1], 420, 560)}</figure>' for i in ids)
    return f'''<section class="sec tint"><div class="wrap"><div class="head2"><h2>Real Bronte jobs, <em>on Yorkshire houses.</em></h2><div><p class="lede">These are windows and doors our own team has fitted, with house numbers blurred to keep our customers' homes private.</p><div class="row" style="margin-top:22px">{cta("See all our work","our-work.html","line")}</div></div></div><div class="rail" tabindex="0" aria-label="Recent jobs, scroll sideways">{figs}</div></div></section>'''

def steps():
    s = [("Price it online", "Get a guide price in a minute, and try colours on a photo of your own house if you like."),
         ("Free home survey", "We measure every opening, bring real frame and colour samples, and confirm your price in writing. Nobody pushes you to sign."),
         ("Made to measure", "Your windows and doors are made to those exact sizes, so they fit the openings first time."),
         ("Fitted and signed off", "Our own fitters take out the old frames, fit the new ones and clear up. You pay the balance once we have checked every window with you.")]
    return '<ol class="steps">' + "".join(f'<li class="rv"><span class="n">0{i+1}</span><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(s)) + "</ol>"

def how_sec(dark=False):
    return f'''<section class="sec{" dark" if dark else ""}" id="how"><div class="wrap"><div class="head2"><h2>No salesman. <em>No sales night.</em></h2><p class="lede">Most of our customers come to us holding a quote from someone else, after a three hour visit and a "today only" discount. We do it differently. The price you see online is worked out from the same rules as your written quote, and our best price is the first one.</p></div>{steps()}</div></section>'''

def ways():
    w = [(I["bank"], "Bank transfer", "Pay straight from your bank account, with no fees and nothing to sign up to."), (I["card"], "Credit or debit card", "Pay securely online with the link on your quote, or by card on the day."), (I["cal"], "Finance", "Spread the cost with monthly payments. Subject to status, and we can talk you through the options.")]
    return f'''<section class="sec tint" id="pay"><div class="wrap"><div class="head2"><h2>Three easy <em>ways to pay.</em></h2><p class="lede">Pay a 25% deposit when you go ahead. The rest is only due once we have been round every window and door with you and you are happy with the work.</p></div><div class="ways">''' + "".join(f'<div class="way rv">{i}<b>{a}</b><p>{b}</p></div>' for i, a, b in w) + "</div></div></section>"

def energy():
    return f'''<section class="sec dark" style="position:relative;isolation:isolate;overflow:hidden">{img("img/window-seat.webp","Window seat with cushions looking out over a garden",1400,1167,extra=' style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2;opacity:.28"')}<div class="wrap"><div class="head2" style="margin-bottom:10px"><h2>Warmer rooms, <em>lower bills,</em> a quieter house.</h2><p class="lede">Our windows can be built to any energy rating up to A++, with U-values as low as 0.9 W/m²K against the 1.4 that Building Regulations ask for. Your surveyor recommends the glass for each room.</p></div>
<div class="savings"><div><b>£114</b><span>a year, terraced house</span></div><div><b>£166</b><span>a year, semi-detached</span></div><div><b>£208</b><span>a year, detached house</span></div></div><p class="src">Estimated yearly savings from replacing pre-2002 double glazing with A++ rated windows in a gas heated home. Source: GGF Energy Savings Calculator, November 2026. Your own saving depends on your house and how you heat it.</p></div></section>'''

def visualiser(full=False):
    frames = [("White", "#f4f4f1"), ("Cream White", "#ece4cf"), ("Agate Grey", "#b9b9b1"), ("Anthracite Grey", "#3a3f44"), ("Black Ash", "#2b2622"), ("Chartwell Green", "#9fb39b"), ("Slate Grey", "#5f656b"), ("Golden Oak", "#a9682f"), ("Irish Oak", "#7a4e2c"), ("Rosewood", "#5b2b22"), ("Moondust Grey", "#8d9196"), ("Pebble Grey", "#a9a59b")]
    doors = [("Anthracite Grey", "#3a3f44"), ("Black", "#1d1f21"), ("Chartwell Green", "#9fb39b"), ("Duck Egg Blue", "#9db3b5"), ("Red", "#7d1f1c"), ("White", "#f4f4f1"), ("Racing Green", "#24402f"), ("Golden Oak", "#a9682f")]
    fb = "".join(f'<button type="button" data-vf="{n}" style="background:{c}" aria-label="{n}" aria-pressed="{str(n=="Anthracite Grey").lower()}"></button>' for n, c in frames)
    db = "".join(f'<button type="button" data-vd="{n}" style="background:{c}" aria-label="{n}" aria-pressed="{str(n=="Anthracite Grey").lower()}"></button>' for n, c in doors)
    st = "".join(f'<button type="button" class="chip" data-vs="{s}" aria-pressed="{str(i==0).lower()}">{s}</button>' for i, s in enumerate(["Keep my style", "Georgian bars", "Flush sash"]))
    return f'''<section class="sec dark" id="vis"><div class="wrap"><div class="head2"><h2>See it on <em>your house</em> first.</h2><p class="lede">Take a photo of the front of your house and choose your colours. Only the windows and doors change: the brickwork, roof, garden and street stay as they are in your photo.</p></div>
<div class="vis"><div><label class="stage" for="visFile"><div class="drop">{I["up"]}<b>Add a photo of your house</b><span>Stand across the road, get the whole front in, and take it in daylight. Tap here to choose a photo.</span></div><div class="busy"><div><div class="spin"></div>Fitting your new windows. This takes about 30 seconds.</div></div></label><input id="visFile" type="file" accept="image/*" class="sr"></div>
<div class="vpanel"><div class="grp"><span class="lab">Window frames: <span id="vfName">Anthracite Grey</span></span><div class="cols">{fb}</div></div><div class="grp"><span class="lab">Front door: <span id="vdName">Anthracite Grey</span></span><div class="cols">{db}</div></div><div class="grp"><span class="lab">Style</span><div class="chips">{st}</div></div>
<button class="btn light full" id="visGo" type="button">Show my house{I["ar"]}</button><p class="vnote" id="visMsg">Your photo is only used to make your design, and is deleted after 30 days unless you go ahead.</p></div></div></div></section>'''

def faq_block(keys, h2="Questions people <em>ask us.</em>", sec="sec"):
    q = "".join(f'<details><summary>{FAQ[k][0]}</summary><div class="a"><p>{FAQ[k][1]}</p></div></details>' for k in keys)
    return f'<section class="{sec}" id="faq"><div class="wrap faq-grid"><div><h2>{h2}</h2><p class="lede" style="margin-top:22px">Anything else, ask us on WhatsApp or call {C["phone"]}. We answer the same working day.</p><div class="row" style="margin-top:26px">{wa("Ask on WhatsApp","","faq")}</div></div><div class="faq">{q}</div></div></section>'

def form(title="Book your free survey", need="", dark_note=True, fid="survey"):
    opts = [("windows", "Windows"), ("door", "Front door"), ("both", "Windows and a door"), ("garden", "Bifold or patio doors"), ("unsure", "Not sure yet")]
    ch = "".join(f'<button type="button" class="chip" data-v="{v}" aria-pressed="{str(v==need).lower()}">{t}</button>' for v, t in opts)
    return f'''<form class="form" data-form="{fid}" novalidate><div class="design-tag"></div><div class="fail" role="alert">Sorry, that did not send. Please call {C["phone"]} or message us on WhatsApp and we will sort it straight away.</div>
<div class="f"><label for="n-{fid}">Your name</label><input id="n-{fid}" name="name" autocomplete="name" data-need placeholder="First name and surname"><p class="err">Please give your first name and surname.</p></div>
<div class="two"><div class="f"><label for="p-{fid}">Mobile number</label><input id="p-{fid}" name="phone" type="tel" autocomplete="tel" inputmode="tel" data-need><p class="err">Please check your number.</p></div>
<div class="f"><label for="pc-{fid}">Postcode</label><input id="pc-{fid}" name="postcode" autocomplete="postal-code" data-need autocapitalize="characters"><p class="err">Please check your postcode.</p></div></div>
<div class="f"><label id="w-{fid}">What do you need?</label><div class="chips" data-name="need" role="group" aria-labelledby="w-{fid}">{ch}</div><input type="hidden" name="need" value="{need}"></div>
<div class="f"><label for="e-{fid}">Email <span class="opt-l">(optional)</span></label><input id="e-{fid}" name="email" type="email" autocomplete="email"><p class="err">Please check your email, or leave it blank.</p></div>
<div class="f"><label for="m-{fid}">Anything else <span class="opt-l">(optional)</span></label><textarea id="m-{fid}" name="message" placeholder="How many windows, the best time to visit, or anything we should know"></textarea></div>
<input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
<button class="btn moss full" type="submit">{title}{I["ar"]}</button><p class="fine">We reply the same working day to arrange a time. We only use your details for your survey. <a href="privacy.html">Privacy policy</a>.</p></form>'''

def book_sec(h2="Book your <em>free survey.</em>", need="", sec="sec tint", lede=None, fid="survey"):
    lede = lede or "Tell us a little about the job and we will come back to you the same working day to arrange a time that suits you. Your guide price and any visualiser design come with you."
    contacts = f'''<ul class="contact-list"><li>{I["wa"]}<div><b>Prefer WhatsApp?</b>Send a photo of your house and a rough idea of what you want. We reply with a guide price. <a href="{WAL}" data-loc="book" target="_blank" rel="noopener">Message us on WhatsApp</a></div></li>
<li>{I["tel"]}<div><b>Call us</b><a class="tel" href="tel:{C["phoneHref"]}" data-loc="book">{C["phone"]}</a>, {C["hours"]}</div></li>
<li>{I["mail"]}<div><b>Already have a quote?</b>Email it with the measurements to <a href="mailto:{C["email"]}">{C["email"]}</a> and we will quote within 24 hours.</div></li></ul>'''
    return f'<section class="{sec}" id="book"><div class="wrap book"><div class="book-l"><h2>{h2}</h2><p class="lede" style="margin-top:22px">{lede}</p>{contacts}</div>{form(need=need, fid=fid)}</div></section>'

def final(h2="New windows, <em>without the sales night.</em>", lede="Price it now, see it on your house, and only pay the balance when every window is signed off with you."):
    return f'''<section class="sec final">{img("img/cottage-door.webp","Stone cottage with a Chartwell Green front door and potted conifers",1100,1467,extra=' style="object-position:50% 60%"')}<div class="wrap"><h2>{h2}</h2><p class="lede">{lede}</p><div class="row">{cta("Get my price","prices.html#calc","light")}{wa("WhatsApp us","","final")}</div></div></section>'''

def areas_sec(sec="sec"):
    t = "".join(f'<li><a href="windows-{s}.html">{n}</a></li>' for s, n, *_ in TOWNS) + "".join(f"<li><span>{n}</span></li>" for n in MORE_AREAS)
    return f'<section class="{sec}"><div class="wrap"><div class="head2"><h2>Fitting across <em>Yorkshire.</em></h2><p class="lede">From the Calder Valley to the Vale of York. Not sure if we cover you? Send us your postcode and we will tell you the same day.</p></div><ul class="areas">{t}</ul></div></section>'

def _sell():
    import copy; m = 1 + PRICING["markup"]; q = copy.deepcopy(PRICING)
    q["frame"] = {k: round(v * m, 2) for k, v in q["frame"].items()}
    q["fitWindow"] = round(q["fitWindow"] * m, 2); q["fitDoor"] = round(q["fitDoor"] * m, 2)
    q["bay"]["cost"] = round(q["bay"]["cost"] * m, 2); q["door"]["cost"] = round(q["door"]["cost"] * m, 2); q["markup"] = 0
    q["rate"] = q.pop("frame"); q["bay"]["base"] = q["bay"].pop("cost"); q["door"]["base"] = q["door"].pop("cost"); q.pop("markup")
    return q
SELL = _sell()
VER = datetime.datetime.now().strftime("%m%d%H%M")
PAGES = []
