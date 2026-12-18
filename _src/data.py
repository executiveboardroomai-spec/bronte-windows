"""Bronte Windows & Doors: facts, prices and content. Every claim here was on the site Chris approved in November 2026."""
C = dict(
    brand="Bronte Windows & Doors", short="Bronte", domain="https://www.brontewindows.co.uk",
    phone="01274 265984", phoneHref="+441274265984", wa="441274265984", email="info@brontewindows.co.uk",
    office="Ebor House, 1-3 Kipping Lane, Thornton, Bradford, BD13 3EH", hours="Monday to Friday, 9am to 5pm",
    facebook="https://www.facebook.com/share/1FTrukL8cQ/?mibextid=wwXIfr",
    legal="Bronte Windows Limited", number="16326612", reg="Central Place, Clayton, Bradford, BD14 6AZ",
    live=False,  # True at launch: removes noindex and the preview strip
    leadApi="https://bronte-os.vercel.app/api/public/lead", visApi="/api/visualise",
    ads=dict(awId="AW-18642903256", leadLabel="D9SRCPX1uc8dENjB0LlF", ga4=""),
)
PRICING = {
  "frame": {"base": 27.5, "perM2": 74.4, "colour": 63.0, "opener": 47.5, "pane": 46.8},
  "bay": {"cost": 600, "frames": 3}, "fitWindow": 90, "fitDoor": 130, "markup": 0.40, "spread": [0.94, 1.08],
  "sizes": [
    {"id": "small", "label": "Small, about 60 x 100cm", "w": 630, "h": 1030},
    {"id": "medium", "label": "Medium, about 120 x 110cm", "w": 1200, "h": 1100},
    {"id": "large", "label": "Large, about 180 x 120cm", "w": 1800, "h": 1200},
    {"id": "xl", "label": "Extra large, about 240 x 130cm", "w": 2400, "h": 1300}],
  "styles": [
    {"id": "fixed", "label": "No opener", "op": 0, "panes": 1, "svg": ""},
    {"id": "single", "label": "One opener", "op": 1, "panes": 1, "svg": "M4 4L20 16L4 28"},
    {"id": "side", "label": "Opener and fixed pane", "op": 1, "panes": 2, "svg": "M18 4V28M4 4L18 16L4 28"},
    {"id": "double", "label": "Two openers, fixed centre", "op": 2, "panes": 3, "svg": "M15 4V28M33 4V28M4 4L15 16L4 28M44 4L33 16L44 28"},
    {"id": "tops", "label": "Side and top openers", "op": 4, "panes": 5, "svg": "M15 4V28M33 4V28M4 12H15M33 12H44M4 4L9.5 12L15 4M33 4L38.5 12L44 4M4 12L15 20L4 28M44 12L33 20L44 28"}],
  "rows": [{"size": "small", "style": "single", "n": 1}, {"size": "medium", "style": "side", "n": 4}, {"size": "large", "style": "double", "n": 1}],
  "door": {"cost": 600, "options": [
    {"id": "colour", "label": "Coloured outside (grey, green, black and more)", "price": 150},
    {"id": "glass", "label": "Feature glass", "price": 100},
    {"id": "knocker", "label": "Door knocker", "price": 30}]}
}
REAR = {"none": {"label": "No garden doors", "lo": 0, "hi": 0},
        "french": {"label": "French doors", "lo": 1800, "hi": 2600},
        "sliding": {"label": "Sliding patio doors", "lo": 2500, "hi": 3800},
        "bifold": {"label": "uPVC bifold doors", "lo": 3800, "hi": 5600},
        "alubifold": {"label": "Aluminium bifold doors", "lo": 5200, "hi": 7800}}

P = PRICING
def _by(l, i): return next(x for x in l if x["id"] == i)
def win(size, style, col=False):
    F = P["frame"]; z = _by(P["sizes"], size); y = _by(P["styles"], style)
    return (F["base"] + F["perM2"] * z["w"] * z["h"] / 1e6 + F["opener"] * y["op"] + F["pane"] * (y["panes"] - 1) + (F["colour"] if col else 0) + P["fitWindow"]) * (1 + P["markup"])
def bay(col=False): return (P["bay"]["cost"] + (P["frame"]["colour"] * 3 if col else 0) + P["fitWindow"] * 3) * (1 + P["markup"])
DOOR = (P["door"]["cost"] + P["fitDoor"]) * (1 + P["markup"])
def r10(n): return int(round(n / 10.0) * 10)
def rng(t): return r10(t * P["spread"][0]), r10(t * P["spread"][1])
def gbp(n): return "£{:,}".format(int(n))
def rs(t): a, b = rng(t); return f"{gbp(a)} to {gbp(b)}"
FROM_WINDOW = rng(win("small", "single"))[0]
FROM_DOOR = rng(DOOR)[0]
DOOR_TOP = rng(DOOR + sum(o["price"] for o in P["door"]["options"]))[1]
def house(rows, col=False, bays=0, door=False, rear="none"):
    t = sum(win(s, y, col) * n for s, y, n in rows) + bay(col) * bays + (DOOR if door else 0)
    a, b = rng(t); return a + REAR[rear]["lo"], b + REAR[rear]["hi"]
EXAMPLES = [
  ("Two bed terrace", "Four windows in white", house([("medium", "side", 2), ("small", "single", 2)])),
  ("Three bed semi", "Six windows in white, the house set up in the calculator", house([("small", "single", 1), ("medium", "side", 4), ("large", "double", 1)])),
  ("Three bed semi with a new front door", "Six windows in Anthracite Grey and a composite door with every extra", house([("small", "single", 1), ("medium", "side", 4), ("large", "double", 1)], col=True, door=True)),
  ("Four bed detached", "Nine windows and a bay in white, with French doors to the garden", house([("small", "single", 2), ("medium", "side", 5), ("large", "double", 2)], bays=1, rear="french")),
]
WIN_TABLE = [
  ("Small window, one opener", "About 60 x 100cm, bathroom or landing", rs(win("small", "single")), rs(win("small", "single", True))),
  ("Medium window, opener and fixed pane", "About 120 x 110cm, the most common bedroom window", rs(win("medium", "side")), rs(win("medium", "side", True))),
  ("Large window, two openers", "About 180 x 120cm, living rooms", rs(win("large", "double")), rs(win("large", "double", True))),
  ("Extra large window, side and top openers", "About 240 x 130cm, wide front rooms", rs(win("xl", "tops")), rs(win("xl", "tops", True))),
  ("Bay window", "Three sections, priced as one bay", rs(bay()), rs(bay(True))),
]

COLOURS = [("White", "#f4f4f1", ""), ("Cream White", "#ece4cf", "Woodgrain"), ("Agate Grey", "#b9b9b1", ""), ("Pebble Grey", "#a9a59b", ""),
  ("Moondust Grey", "#8d9196", ""), ("Slate Grey", "#5f656b", "Smooth or woodgrain"), ("Anthracite Grey", "#3a3f44", "Smooth or woodgrain"),
  ("Black Ash", "#2b2622", "Woodgrain"), ("Chartwell Green", "#9fb39b", ""), ("Irish Oak", "#7a4e2c", "Woodgrain"), ("Golden Oak", "#a9682f", "Woodgrain"), ("Rosewood", "#5b2b22", "Woodgrain")]

GUARANTEES = [("10 years", "on window and uPVC door frames"), ("5 years", "on the sealed glass units"), ("A++", "energy rating available on every window"), ("25%", "deposit, the rest once you are happy")]

FAQ = {
 "price": ("Is the online price a real price?", "Yes. It is worked out the same way your written quote is: the cost of your frames from Eurocell, a fixed fitting charge per window or door, and the same margin for every customer. Your surveyor measures every opening and confirms the exact figure in writing. If the size or style is different from what you picked, the price moves by the same rules, so there are no surprises."),
 "sales": ("Will a salesman come round?", "No. The person who visits measures up, shows you real frame and colour samples, and confirms your price. There is no three hour sales pitch, no manager on the phone with a special offer and no pressure to sign on the night. Our best price is the first one."),
 "quote": ("I already have a quote. Can you beat it?", "Send it over with the measurements and designs, or some photos and rough sizes, and we will quote within 24 hours. We price fairly first time, so we do not run scrappage schemes, today only deals or made up discounts."),
 "pay": ("How do I pay?", "You pay a 25% deposit when you go ahead. The rest is only due once we have been round every window and door with you and you are happy with the work. You can pay by bank transfer, credit or debit card, or spread the cost with finance, subject to status."),
 "guar": ("What guarantees do I get?", "On windows and uPVC doors: ten years on the frames, five years on the sealed glass units and at least two years on the hardware. Composite doors with an Ultion lock also carry Ultion's £5,000 guarantee if a burglar snaps the cylinder, which is free to activate."),
 "long": ("How long does fitting take?", "Most houses are done in one or two days. Your surveyor gives you a realistic time for your job, and your house is never left open overnight."),
 "old": ("Do you take away the old windows?", "Yes. Taking out and disposing of the old frames and glass is included in every price."),
 "cert": ("Will I get a certificate?", "Yes. Replacement windows and doors must meet Building Regulations, and every installation is registered so you receive a certificate for your records and for when you sell."),
 "plan": ("Do I need planning permission?", "Replacing windows and doors with similar ones usually does not need planning permission. Listed buildings, conservation areas and flats can have extra rules, and we check this with you before you order."),
 "area": ("Which areas do you cover?", "We fit across West and North Yorkshire, including Bradford, Leeds, Halifax, Huddersfield, Wakefield, Harrogate and York. Not sure if we reach you? Send us your postcode and we will tell you the same day."),
 "vis": ("Is the visualiser accurate?", "It shows the colour and style on your own house, which is the hard part to picture. Exact sightlines, glazing bars and handles are confirmed at your survey, where you can see real frame samples."),
 "photo": ("What happens to my photo?", "We use it to create your design and to prepare for your survey. It is stored securely and deleted after 30 days unless you go ahead."),
 "cond": ("Why is there condensation on my glass?", "If it wipes off the inside or outside, it is normal moisture from cooking, showers and drying clothes, and airing the room helps. If it is between the two panes, the sealed unit has failed and is covered by your five year glass guarantee."),
 "care": ("How do I look after my new windows and doors?", "Wipe the frames with warm soapy water every three months, or every month if you live near a busy road. Keep the drainage slots clear and put a drop of light oil on the hinges and locks once a year. Never use bleach, solvents, scourers or a pressure washer. We leave you a care guide when we finish."),
 "colour": ("Can I have a colour inside and white outside?", "Every frame is white inside as standard, or you can have the colour on both sides. Anthracite Grey also comes on a grey base, so the frame stays grey even with the window open."),
 "doorcol": ("How many colours do the composite doors come in?", "Door-Stop composite doors come in 19 colours, and you can have a different colour inside if you like. Your surveyor brings real samples."),
 "bifold": ("How wide can bifold doors go?", "Eurocell Aspect bifolds go up to 6 metres wide, opening in or out, with a low threshold for easy access. Sliding patio doors go up to 3.5 metres."),
}

TOWNS = [
 ("bradford", "Bradford", "BD", "From stone terraces in Thornton and Clayton to semis in Wibsey, Idle and Eccleshill, Bradford houses take a battering from the weather on the hills. Our office is in Thornton, so most Bradford surveys can be booked within the week.", ["Thornton", "Clayton", "Queensbury", "Wibsey", "Idle", "Eccleshill", "Heaton", "Allerton", "Wyke"]),
 ("leeds", "Leeds", "LS", "Leeds has every kind of house, from red brick terraces in Armley and Headingley to the semis and detached homes of Horsforth, Roundhay and Garforth. Whatever the house, the price is worked out the same way.", ["Horsforth", "Headingley", "Roundhay", "Armley", "Bramley", "Garforth", "Morley", "Rothwell", "Alwoodley"]),
 ("halifax", "Halifax", "HX", "Calder Valley weather finds every gap in an old frame. In Halifax, Sowerby Bridge and Elland we fit a lot of stone terraces, where a flush or ovolo frame keeps the look of the street.", ["Sowerby Bridge", "Elland", "Illingworth", "Southowram", "Northowram", "Hipperholme", "Luddenden", "Ovenden"]),
 ("huddersfield", "Huddersfield", "HD", "From Lindley and Marsh to the stone houses of Holmfirth and Honley, Huddersfield homes suit both crisp white frames and woodgrain. Bring us your street and we will show you what works.", ["Lindley", "Marsh", "Holmfirth", "Honley", "Almondbury", "Kirkburton", "Golcar", "Slaithwaite"]),
 ("wakefield", "Wakefield", "WF", "Across Wakefield, Sandal, Ossett and Horbury we fit everything from bungalow windows to wide bifolds on new extensions, with the same fixed fitting charge on every frame.", ["Sandal", "Ossett", "Horbury", "Outwood", "Stanley", "Crigglestone", "Normanton", "Pontefract"]),
 ("harrogate", "Harrogate", "HG", "Harrogate's Victorian villas and stone semis often sit in conservation areas, so we check the rules for your street before you order and suggest frames that suit the house.", ["Knaresborough", "Pannal", "Starbeck", "Bilton", "Killinghall", "Ripon", "Pateley Bridge"]),
 ("york", "York", "YO", "Inside the walls, listed buildings and conservation areas have their own rules for windows. Outside them, in Acomb, Clifton, Haxby and Dunnington, we fit modern uPVC and composite doors every week. Either way, we check before you order.", ["Acomb", "Clifton", "Haxby", "Huntington", "Dunnington", "Fulford", "Bishopthorpe", "Poppleton"]),
 ("keighley", "Keighley", "BD", "Keighley, Haworth, Oakworth and Silsden: stone houses on the edge of the moors, where wind and rain test every frame. A good seal and A++ glass make a big difference to a cold house up here.", ["Haworth", "Oakworth", "Silsden", "Steeton", "Cross Hills", "Riddlesden", "Cowling"]),
 ("shipley", "Shipley", "BD", "Shipley, Baildon and Bingley are full of stone semis and terraces. Saltaire has its own rules for windows and doors, so if you live there we check what is allowed before anything is ordered.", ["Baildon", "Saltaire", "Bingley", "Cottingley", "Windhill", "Wrose", "Esholt"]),
 ("ilkley", "Ilkley", "LS", "In Ilkley, Ben Rhydding and Burley in Wharfedale, period houses suit flush frames and woodgrain finishes. Parts of the town are conservation areas, and we check the rules for your street first.", ["Ben Rhydding", "Burley in Wharfedale", "Menston", "Addingham", "Otley", "Pool in Wharfedale"]),
 ("dewsbury", "Dewsbury", "WF", "Dewsbury, Batley and Mirfield have a mix of stone terraces, red brick semis and newer estates. Price your windows online, then we confirm it after measuring up.", ["Batley", "Mirfield", "Thornhill", "Ravensthorpe", "Heckmondwike", "Birstall", "Cleckheaton"]),
 ("skipton", "Skipton", "BD", "Skipton and the villages towards the Dales: Embsay, Gargrave, Carleton. Homes inside the national park can need permission for changes, and we check that with you before you order.", ["Embsay", "Gargrave", "Carleton", "Cononley", "Hellifield", "Grassington"]),
]
MORE_AREAS = ["Pudsey", "Brighouse", "Castleford", "Wetherby", "Otley", "Bingley", "Batley", "Knaresborough", "Ripon", "Mirfield", "Cleckheaton", "Garforth", "Morley", "Holmfirth", "Haworth", "Baildon", "Sowerby Bridge", "Elland"]
JOBS = [(f"job-{i:02d}", a) for i, a in enumerate([
 "White casement windows on a brick semi", "New white composite front door with side panels", "The same doorway before, with the old uPVC door",
 "White windows across the front of a semi", "Large white window with Yorkshire stone reflected in the glass", "White windows on a stone bungalow with a dormer",
 "Anthracite composite door with a round glazed panel", "Golden Oak windows and front door on a brick semi", "Anthracite windows on a stone bungalow",
 "Anthracite windows and grey cladding on a bungalow gable", "Chartwell Green window with Georgian bars in stone", "Chartwell Green windows, door and garage door on a terrace",
 "Wide anthracite window in a stone wall", "Stone detached house with white windows and a pale blue door", "Anthracite windows and black door on a semi",
 "Old white window in an arched opening, before", "White windows and French doors at the back of a stone house", "White bay window with Georgian bars",
 "White windows on a rendered house", "Chartwell Green windows and door on a white cottage", "Chartwell Green window in an arched opening, after",
 "White windows and door on a whitewashed cottage", "Anthracite door and white windows on a brick house", "Anthracite composite door with three diamond panels",
 "White door with a diamond panel in a stone wall", "Stone detached house with white windows and a bay"], start=1)]
