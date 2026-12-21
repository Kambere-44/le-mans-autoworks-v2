"""Content for the Le Mans Autoworks site. Edit here, then run build.py."""

PHONE = "+256 708 898912"
PHONE_LINK = "+256708898912"
WA = "256708898912"
EMAIL = "info@le-mans.co.ug"
ADDRESS = "3B Lugogo Close, opposite UMA Showgrounds main gate, Coronation Avenue, Kampala"
MAPS = "https://www.google.com/maps/search/?api=1&query=Le+Mans+Autoworks+3B+Lugogo+Close+Kampala"
MAP_EMBED = "https://www.google.com/maps?q=3B+Lugogo+Close,+Kampala,+Uganda&output=embed"
SLOGAN = ("Driven by precision.", "Powered by passion.")
SOCIAL = {
    "instagram": "https://www.instagram.com/lemans.autoworksug/",
    "tiktok": "https://www.tiktok.com/@lemansautoworks",
    "x": "https://x.com/LeMansAutoworks",
}


def u(pid, w=1200):
    """Unsplash photo (free Unsplash License) at a given width."""
    return f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w={w}&q=70"


CATS = {
    "mech": "Mechanical & electrical",
    "body": "Body & paint",
    "care": "Wash, detailing & parts",
}

# slug, name, cat, icon, photo id, caption, one-liner, intro, includes, technicians
SERVICES = [
    dict(slug="engine-repair", name="Engine repair", cat="mech", icon="wrench", img="1771340012319-0b4fca008b54",
         short="Misfires, overheating, oil leaks, loss of power and full engine work.",
         intro="When an engine runs rough, smokes, overheats or loses power, we find the cause before we replace anything. Peter's team handles everything from leaking gaskets to timing and full engine work, on petrol and diesel engines.",
         includes=["Fault finding with a diagnostic scan", "Timing belts and chains", "Gaskets, seals and oil leaks", "Cooling system and overheating", "Petrol and diesel engines", "Written quote before work starts"],
         techs=["peter"]),
    dict(slug="diagnostics", name="Computer diagnostics", cat="mech", icon="scan-line", img="1625047509248-ec889cbff17f",
         short="Warning lights read and explained, with a clear plan for the fix.",
         intro="A warning light is the car telling you something. We plug in a diagnostic scanner, read the fault codes, check the live data and then tell you in plain language what is wrong, how urgent it is and what it will cost to fix.",
         includes=["Engine, gearbox and ABS fault codes", "Airbag and dashboard warning lights", "Live sensor data checks", "Clearing codes after repair", "Report you can keep", "Works across the brands we service"],
         techs=["tony", "asiraf"]),
    dict(slug="maintenance", name="Oil & routine servicing", cat="mech", icon="droplets", img="1487754180451-c456f719a1fc",
         short="Oil, filters and fluids on schedule, with the 20-point check included.",
         intro="Regular servicing is the cheapest way to keep a car reliable. We change the oil and filters to the manufacturer's schedule, top up every fluid and run the free 20-point health check so small problems are caught early.",
         includes=["Engine oil and oil filter", "Air and cabin filters", "Fuel filter where due", "Fluid levels topped up", "Service book stamped", "Free 20-point health check"],
         techs=["peter"]),
    dict(slug="suspension", name="Suspension & steering", cat="mech", icon="cog", img="1727893304219-063d142ce6f3",
         short="Knocks, pulls and a bumpy ride fixed for Kampala roads.",
         intro="Potholes and speed bumps are hard on suspension. If your car knocks, leans, pulls to one side or feels loose at the wheel, we inspect shocks, bushes, ball joints and steering parts and replace only what is worn.",
         includes=["Shock absorbers and struts", "Bushes and ball joints", "Steering racks and tie rods", "Coil and leaf springs", "4WD and 4x4 suspension", "Alignment after the repair"],
         techs=["peter"]),
    dict(slug="brake-service", name="Brakes", cat="mech", icon="disc-3", img="1760317890322-364a810cd4da",
         short="Pads, discs, fluid and ABS checks for confident stopping.",
         intro="Squealing, grinding or a soft pedal all mean your brakes need attention. We measure pads and discs, check the fluid and hoses, and show you what needs replacing before we start.",
         includes=["Brake pads and shoes", "Discs and drums", "Brake fluid change", "Callipers and hoses", "ABS warning light checks", "Road test after the work"],
         techs=["peter"]),
    dict(slug="electrical", name="Battery & electrical", cat="mech", icon="battery-charging", img="1781751420178-1d8467d81ff4",
         short="Starting problems, charging faults, wiring and lights.",
         intro="Flat batteries, dead dashboards and lights that flicker usually trace back to the battery, the alternator or the wiring. Tony and Asiraf test the whole charging system and fix the fault at its source.",
         includes=["Battery testing and replacement", "Alternator and starter motor", "Wiring faults and short circuits", "Lights and indicators", "Central locking and windows", "Sensor and ECU faults"],
         techs=["tony", "asiraf"]),
    dict(slug="air-conditioning", name="Air conditioning", cat="mech", icon="snowflake", img="1605437241278-c1806d14a4d9",
         short="Cold air again: gas refill, leak checks and compressor repair.",
         intro="If your AC blows warm, smells or makes noise, Ssali finds out why. We check pressures, look for leaks, refill the gas and repair compressors, fans and cabin filters so the car stays cool in Kampala traffic.",
         includes=["AC performance check", "Gas refill", "Leak detection", "Compressor and condenser repair", "Cabin filter replacement", "Bad smells cleared"],
         techs=["ssali", "adriko"]),
    dict(slug="wheel-alignment", name="Wheel alignment & balancing", cat="mech", icon="circle-gauge", img="1593699199342-59b40e08f0ac",
         short="Straight steering and even tyre wear, measured on the alignment bay.",
         intro="A car that pulls, a steering wheel that sits crooked or tyres wearing on one edge all point to alignment. Adriko James sets the angles to the manufacturer's figures and balances the wheels to stop vibration.",
         includes=["Computerised wheel alignment", "Wheel balancing", "Steering wheel centring", "Before and after readings", "Vibration diagnosis", "Tyre wear inspection"],
         techs=["adriko"]),
    dict(slug="tyres", name="Tyres", cat="mech", icon="life-buoy", img="1675034743372-672c3c3f8377",
         short="Fitting, repairs, rotation and pressure checks.",
         intro="Tyres are the only part of the car touching the road. We check tread depth and pressures, repair punctures that can be safely repaired, rotate tyres to even out wear and fit new ones when they are due.",
         includes=["Tyre fitting", "Puncture repair", "Tyre rotation", "Pressure and tread checks", "Valve replacement", "Balancing after fitting"],
         techs=["adriko"]),
    dict(slug="body-shop", name="Panel beating & body repair", cat="body", icon="hammer", img="1786489785506-9c527aaf908d",
         short="Dents, scrapes and accident damage put right.",
         intro="From a car park dent to serious accident damage, Alphonse straightens and repairs panels so they line up properly again, then Kevin matches the paint. We can work with your insurer on accident repairs.",
         includes=["Dent and scratch repair", "Accident damage repair", "Panel replacement", "Bumper repair", "Insurance repair support", "Paint matching by our spray painter"],
         techs=["alphonse", "kevin"]),
    dict(slug="painting", name="Spray painting", cat="body", icon="spray-can", img="1786489785778-a163f38b7c87",
         short="Panel resprays and full colour changes, matched to your car.",
         intro="Kevin prepares, primes and sprays panels so the new paint matches the rest of the car. We do single-panel resprays after repairs as well as full resprays and colour changes.",
         includes=["Surface preparation and sanding", "Colour matching", "Single-panel respray", "Full respray", "Clear coat and finishing", "Bumper and trim painting"],
         techs=["kevin"]),
    dict(slug="modifications", name="Modifications", cat="body", icon="settings-2", img="1731552392409-d0a8ecd58579",
         short="Body kits, styling and custom work done properly.",
         intro="Want your car to look different? Our body shop fits and finishes body kits, spoilers and styling parts, and paints them to match, so modifications look factory-built rather than bolted on.",
         includes=["Body kits and spoilers", "Custom paint work", "Grille and trim changes", "Light upgrades", "Fitting and finishing", "Advice on what suits your car"],
         techs=["alphonse", "kevin"]),
    dict(slug="car-wash", name="Car wash", cat="care", icon="car-front", img="1761312834150-4beefff097a7",
         short="A proper hand wash, inside and out, while you wait.",
         intro="Every car is washed by hand, inside and out. Add a wash to any service, or come in just for the wash and wait in comfort while we do it.",
         includes=["Hand wash and rinse", "Wheels and tyres cleaned", "Interior vacuum", "Windows inside and out", "Dashboard wipe down", "Tyre shine"],
         techs=[]),
    dict(slug="engine-steaming", name="Engine & interior steaming", cat="care", icon="sparkles", img="1771491237218-cbd4a707497e",
         short="Steam cleaning for the engine bay, seats and carpets.",
         intro="Steam lifts grease from the engine bay without soaking the electrics, and deep-cleans seats, carpets and headlining inside. It is the quickest way to make an older car feel fresh again.",
         includes=["Engine bay degreasing", "Seat and carpet steaming", "Headlining cleaning", "Stain treatment", "Odour removal", "Door shuts and boot"],
         techs=[]),
    dict(slug="detailing", name="Detailing & polishing", cat="care", icon="sparkle", img="1780558852670-3f49298ecc1f",
         short="Machine polishing that removes swirls and brings the shine back.",
         intro="Detailing goes further than a wash. We machine-polish the paint to remove swirl marks and light scratches, then seal it so the shine lasts. Headlights and trim are restored too.",
         includes=["Machine polishing", "Swirl and scratch removal", "Wax and paint sealing", "Headlight restoration", "Trim and plastics restored", "Full interior detail"],
         techs=["kevin"]),
    dict(slug="spare-parts", name="Spare parts", cat="care", icon="package", img="1767341372150-b9521fec39a3",
         short="Genuine and quality-checked parts, sourced and fitted for you.",
         intro="We source the right part for your car's make, model and year, genuine or quality-checked alternatives, and tell you the difference in price and life before you choose. Parts we fit are fitted by our technicians.",
         includes=["Genuine parts on request", "Quality-checked alternatives", "Service parts in stock", "Sourcing for hard-to-find parts", "Price options explained", "Fitted by our technicians"],
         techs=[]),
]
SVC = {s["slug"]: s for s in SERVICES}

TECHNICIANS = [
    dict(slug="peter", name="Peter", role="Senior mechanic", dept="Mechanical",
         skills=["Engine repair", "Suspension & steering", "Brakes", "Routine servicing"],
         services=["engine-repair", "maintenance", "suspension", "brake-service", "health-check"]),
    dict(slug="adriko", name="Adriko James", role="Alignment, balancing & AC gas", dept="Mechanical",
         skills=["Wheel alignment", "Wheel balancing", "AC gas refill", "Tyres"],
         services=["wheel-alignment", "tyres", "air-conditioning", "health-check"]),
    dict(slug="tony", name="Tony", role="Electrical & diagnostics", dept="Electrical & diagnostics",
         skills=["Computer diagnostics", "Wiring faults", "Battery & charging", "Lights & sensors"],
         services=["diagnostics", "electrical", "health-check"]),
    dict(slug="asiraf", name="Asiraf", role="Electrical & diagnostics", dept="Electrical & diagnostics",
         skills=["Computer diagnostics", "Wiring faults", "Battery & charging", "Central locking"],
         services=["diagnostics", "electrical", "health-check"]),
    dict(slug="ssali", name="Ssali", role="Air conditioning technician", dept="Air conditioning",
         skills=["AC diagnosis", "Gas refill", "Compressors", "Leak detection"],
         services=["air-conditioning"]),
    dict(slug="kevin", name="Kevin", role="Spray painter", dept="Body shop",
         skills=["Spray painting", "Colour matching", "Polishing", "Custom paint"],
         services=["painting", "detailing", "modifications", "body-shop"]),
    dict(slug="alphonse", name="Alphonse", role="Panel beater", dept="Body shop",
         skills=["Panel beating", "Accident repair", "Dent removal", "Body modifications"],
         services=["body-shop", "modifications"]),
]
TECH = {t["slug"]: t for t in TECHNICIANS}
DEPTS = ["Mechanical", "Electrical & diagnostics", "Air conditioning", "Body shop"]

BRANDS = [  # slug, display name, logo file in assets/brands
    ("toyota", "Toyota", "toyota.svg"), ("mercedes", "Mercedes-Benz", "mercedes.svg"), ("bmw", "BMW", "bmw.svg"),
    ("volkswagen", "Volkswagen", "volkswagen.svg"), ("audi", "Audi", "audi.svg"), ("landrover", "Land Rover", "landrover.svg"),
    ("lexus", "Lexus", "lexus.png"), ("nissan", "Nissan", "nissan.svg"), ("mitsubishi", "Mitsubishi", "mitsubishi.svg"),
    ("subaru", "Subaru", "subaru.svg"), ("suzuki", "Suzuki", "suzuki.svg"), ("isuzu", "Isuzu", "isuzu.png"),
    ("honda", "Honda", "honda.svg"), ("mazda", "Mazda", "mazda.svg"), ("hyundai", "Hyundai", "hyundai.svg"),
    ("kia", "Kia", "kia.svg"), ("ford", "Ford", "ford.svg"), ("jeep", "Jeep", "jeep.svg"),
    ("peugeot", "Peugeot", "peugeot.svg"), ("renault", "Renault", "renault.svg"), ("dacia", "Dacia", "dacia.svg"),
    ("fiat", "Fiat", "fiat.svg"), ("tata", "Tata", "tata.svg"), ("rollsroyce", "Rolls-Royce", "rollsroyce.svg"),
]

CLIENTS = [  # slug, name, sub-line, logo aspect ratio, visual scale. Logos live in assets/images/clients/<slug>.png
    ('lato-milk', 'Lato Milk', '', 1.455, 1.0),
    ('uganda-safari-company', 'The Uganda Safari Company', '', 1.86, 1.15),
    ('megha-group', 'Megha Group', 'Royal Foam', 2.006, 1.25),
    ('wild-places', 'Wild Places', '', 3.58, 1.0),
    ('crowe', 'Crowe', 'Uganda', 3.538, 1.05),
    ('madhvani', 'Madhvani Group', '', 1.047, 0.95),
    ('mweya', 'Mweya Safari Lodge', '', 1.772, 1.0),
    ('paraa', 'Paraa Safari Lodge', '', 4.918, 0.9),
    ('national-cement', 'National Cement', '', 2.528, 1.2),
    ('tata-uganda', 'Tata', 'Uganda', 1.142, 0.95),
    ('copycat', 'Copy Cat Group', '', 0.911, 0.95),
    ('kcl-group', 'KCL Group', 'Metal & Wood', 3.097, 1.0),
    ('tyre-xpress', 'Tyre Xpress', '', 3.555, 1.0),
    ('cable-corporation', 'Cable Corporation', '', 4.642, 1.1),
    ('agri-exim', 'Agri Exim', '', 4.018, 0.95),
    ('apa-insurance', 'APA Insurance', '', 1.458, 1.0),
    ('trans-africa-assurance', 'Trans Africa Assurance', '', 3.214, 1.0),
    ('trans-africa-brokers', 'Trans Africa Insurance Brokers', '', 1.106, 1.0),
]

# Placeholder reviews: replace names, words and photos with real customer reviews before launch.
REVIEWS = [
    dict(name="Brian Mugisha", car="Toyota Land Cruiser Prado", svc="Full service", img="1522529599102-193c0d76b5b6",
         text="They showed me the worn brake pads before replacing them and the quote matched the bill exactly. The free health check also caught a leaking radiator hose I had no idea about."),
    dict(name="Grace Namubiru", car="Mercedes-Benz C200", svc="Air conditioning", img="1589156191108-c762ff4b96ab",
         text="Two other garages refilled my AC and it was warm again within a month. Ssali found the leak, fixed it properly and it has been cold ever since."),
    dict(name="Daniel Okello", car="Fleet of 14 vehicles", svc="Corporate fleet", img="1616805765352-beedbad46b2a",
         text="We moved our pickups and staff vans to Le Mans last year. Every vehicle is serviced on schedule and I get one clear statement at the end of the month."),
    dict(name="Sarah Atim", car="Honda Fit", svc="Panel beating & paint", img="1628144029346-8a98676311b6",
         text="After a small accident the door and bumper looked brand new. You honestly cannot tell where the new paint starts."),
    dict(name="Ronald Kato", car="Subaru Forester", svc="Wheel alignment", img="1546525848-3ce03ca516f6",
         text="My car pulled to the left for months. Adriko showed me the readings before and after, and it drives straight now."),
    dict(name="Aisha Nakato", car="Toyota Harrier", svc="Detailing & polishing", img="1523297736436-356615162cc8",
         text="The polish took out years of swirl marks. Friends asked if I had bought a new car."),
    dict(name="Moses Ssempijja", car="Isuzu D-Max", svc="Computer diagnostics", img="1570158268183-d296b2892211",
         text="The engine light kept coming back. Tony traced it to a wiring fault instead of just replacing sensors, which saved me money."),
    dict(name="Patricia Akello", car="Nissan X-Trail", svc="Brakes", img="1559563628-42bc585dee3e",
         text="Booked on WhatsApp in the morning, collected the car the same afternoon. Clear explanation and fair price."),
]

HEALTH = [
    ("Under the bonnet", ["Engine oil level and condition", "Coolant level and condition", "Brake fluid", "Power-steering fluid",
                          "Drive belts", "Radiator and hoses", "Air filter", "Battery and charging test"]),
    ("Wheels & brakes", ["Tyre tread depth", "Tyre pressures", "Brake pads and discs", "Wheel alignment check",
                         "Shock absorbers and suspension", "Steering joints and linkages"]),
    ("Electrical", ["Diagnostic scan for fault codes", "Lights and indicators", "Wipers and washers", "Air conditioning output"]),
    ("Underneath", ["Exhaust system", "Oil and fluid leaks"]),
]

# Parts shown on the interactive 3D wheel (keys match wheel3d.js)
WHEEL_PARTS = [
    ("brakes", "Brake pads & discs", "We measure pad thickness and check the discs for scoring, cracks and warping. Worn brakes are shown to you before anything is replaced.", "peter"),
    ("tread", "Tyre tread depth", "Tread is measured across the width of the tyre. Uneven wear tells us about alignment and suspension problems too.", "adriko"),
    ("pressure", "Tyre pressures", "All four tyres and the spare are set to the pressure on your door sticker, which saves fuel and tyre wear.", "adriko"),
    ("alignment", "Wheel alignment", "We look for a pulling car, an off-centre steering wheel and edge wear, then measure the angles on the alignment bay if needed.", "adriko"),
    ("suspension", "Shocks & suspension", "Shocks, springs, bushes and joints are checked for leaks, play and wear, which matters on Kampala roads.", "peter"),
]

REASONS = [
    ("clipboard-check", "Free 20-point health check", "Every car that comes in gets checked from oil to exhaust, at no cost, so you know its condition before you leave."),
    ("user-check", "Choose your technician", "Book the specialist for the job: alignment with Adriko James, electrics with Tony or Asiraf, paint with Kevin."),
    ("receipt", "Quote first, then work", "We explain what we found and what it costs. Nothing is done without your go-ahead, and the bill matches the quote."),
    ("scan-line", "Diagnostics for 24 brands", "From Toyota and Isuzu to Mercedes-Benz and Rolls-Royce, we read the fault codes rather than guess."),
    ("package", "Parts you can trust", "Genuine or quality-checked parts, with the price difference explained so you can choose."),
    ("building-2", "Everything in one place", "Mechanical, electrical, AC, body, paint, wash and detailing under one roof in Lugogo."),
]

ZONES = [
    ("handover", "Reception & handover", "Where your car is checked in and handed back", "1625047509252-ab38fb5c7343", "We record your concerns, note the mileage and walk round the car with you. When the work is done, the technician explains what was found and what was changed.", "user-check"),
    ("mechanical", "Mechanical bays", "Engine, suspension, brakes and servicing", "1727893119356-1702fe921cf9", "Lift-equipped bays where Peter's team handles servicing, engine work, suspension and brakes on standard cars and 4WD vehicles.", "wrench"),
    ("diagnostics", "Diagnostics & electrical", "Scanners, wiring and charging tests", "1625047509248-ec889cbff17f", "Tony and Asiraf read fault codes, test batteries and alternators and trace wiring faults with diagnostic scanners and meters.", "scan-line"),
    ("alignment", "Alignment & tyre bay", "Wheel alignment, balancing and tyres", "1786489623872-2ebdfe51297c", "Adriko James sets alignment angles to the manufacturer's figures, balances wheels and fits and repairs tyres.", "circle-gauge"),
    ("body", "Body & paint shop", "Panel beating, spray painting, modifications", "1786489785506-9c527aaf908d", "Alphonse straightens and repairs panels, Kevin prepares, sprays and finishes them, so repairs match the rest of the car.", "spray-can"),
    ("wash", "Wash & detailing bay", "Hand wash, steaming and polishing", "1694678505383-676d78ea3b96", "Hand washing, engine and interior steaming and machine polishing, available on its own or added to any service.", "sparkles"),
    ("parts", "Parts store", "Service parts and sourcing", "1767341372150-b9521fec39a3", "Common service parts are kept on hand, and hard-to-find parts are sourced for your exact make, model and year.", "package"),
]

GALLERY = [
    ("1727893119356-1702fe921cf9", "Cars on lifts in a bright workshop"),
    ("1711386689622-1cda23e10217", "Technician working on a car"),
    ("1760310936486-4dd450aab2a8", "Workshop tool wall and bench"),
    ("1625047509168-a7026f36de04", "SUV in the workshop"),
    ("1767681092416-bccf9410bda4", "Cars being repaired in the workshop"),
    ("1615906655593-ad0386982a0f", "Mechanic working on an engine"),
]


# Background videos (assets/video2/<name>-hd.mp4, -sd.mp4 for phones, -poster.jpg)
HERO_CHAPTERS = [  # video, chapter label
    ("night", "Precision"),
    ("road", "On the road"),
    ("sunset", "Every make"),
    ("pov", "Behind the wheel"),
]
