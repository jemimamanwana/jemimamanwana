"""Single source of truth for the profile: domains, projects, memberships, results."""

# key: (label, colour)
CLUSTERS = {
    "ai":       ("AI & machine learning", "#22d3ee"),
    "health":   ("Health tech", "#fb923c"),
    "fintech":  ("Fintech & GovTech", "#34d399"),
    "market":   ("Marketplaces", "#a78bfa"),
    "mobile":   ("Mobile apps", "#fbbf24"),
    "web":      ("Web & client work", "#60a5fa"),
    "security": ("Security & ZK", "#f472b6"),
    "edu":      ("Education", "#a3e635"),
    "games":    ("Games", "#f87171"),
}

# hub positions on the board (plane units): related domains sit next to each other
HUBS = {
    "ai": (-90, -600), "security": (700, -460), "health": (-720, -380),
    "fintech": (740, 90), "market": (0, 60), "web": (-760, 220),
    "mobile": (380, 470), "edu": (360, -190), "games": (-330, 520),
}

# key, display name, main domain, other domains it belongs to, result (winners only)
PROJECTS = [
    ("GeneShield", "GeneShield", "health", ["ai"], "1st place · Cavista Hackathon 2026"),
    ("CHWPlatform", "CHW DHIS2 Platform", "health", ["mobile", "security"], None),
    ("AdhereMedicine", "Adhere Medicine", "health", [], None),

    ("AgriHer", "AgriHer", "fintech", ["market"], "Winner · Absa Bank Hackathon 2025"),
    ("TaxGuard", "TaxGuard", "fintech", ["ai"], "3rd of 14 teams · RSL Taxathon 2026"),
    ("KgotlaCapital", "Kgotla Capital", "fintech", ["web"], None),

    ("Tirelomate", "Tirelomate", "market", ["ai"], None),
    ("GApp", "G App", "market", ["mobile"], None),
    ("Eclat", "Eclat", "market", [], None),
    ("CalcaginoHamilton", "Calcagino Hamilton", "market", ["web"], None),

    ("BanknoteGuard", "Banknote Guard", "ai", [], None),
    ("EconDashboard", "SADC Economic Intelligence", "ai", ["web"], None),
    ("PacmanSearch", "Pac-Man AI Search", "ai", [], None),

    ("gas-remote", "Gas Remote", "mobile", [], None),

    ("HairByNeo", "Hair by Neo", "web", [], None),
    ("CookingWithJay", "Cooking with Jay", "web", [], None),
    ("GraceGlamour", "Grace & Glamour", "web", [], None),
    ("AuraHaven", "Aura Haven", "web", [], None),
    ("ReliableCleaning", "Reliable Cleaning", "web", [], None),
    ("Structura", "Structura Action Tracker", "web", [], None),

    ("GidmasPrime", "Gidmas Prime", "edu", [], None),

    ("BeatBuster", "BEATBLASTER", "games", [], None),

    ("Isokan", "Isokan ZK circuits", "security", ["ai"], None),
]

# Where a click on each project goes. Projects without a public link are not clickable.
LINKS = {
    "GeneShield": "https://genesheild.vercel.app",
    "Tirelomate": "https://tirelomate.vercel.app",
    "gas-remote": "https://github.com/jemimamanwana/gas-remote",
    "CookingWithJay": "https://cooking-with-jay.vercel.app",
    "CalcaginoHamilton": "https://calcagino-hamilton-classy-version.vercel.app",
    "CHWPlatform": "https://github.com/jemimamanwana/chw-dhis2-platform",
    "KgotlaCapital": "https://kgotla-capital.vercel.app",
    "BeatBuster": "https://beat-buster-game.vercel.app",
    "GidmasPrime": "https://gidmas-prime.vercel.app",
    "AdhereMedicine": "https://adhere-medicine-blue.vercel.app",
    "Eclat": "https://github.com/jemimamanwana/Eclat",
    "GraceGlamour": "https://eclat-french-luxury.vercel.app",
    "AuraHaven": "https://aura-haven-rho.vercel.app",
    "ReliableCleaning": "https://reliable-cleaning.vercel.app",
    "Structura": "https://github.com/jemimamanwana/structura-client-action-tracker",
    "PacmanSearch": "https://github.com/jemimamanwana/csi344-pacman-search",
}

# One-line captions shown when hovering a project.
CAPTIONS = {
    "GeneShield": "Genetic-risk health platform, built as team lead in my final semester while playing college basketball.",
    "AgriHer": "Digital platform for women agripreneurs in Botswana: market intelligence, a buyer marketplace, working capital and a unified wallet.",
    "TaxGuard": "Flags multinational tax evasion and refund abuse for Revenue Services Lesotho, built with an economist teammate.",
    "Tirelomate": "My startup: a gig-economy marketplace connecting Botswana youth to paid services, with AI matching. Selected for the MASA Innovation Fund.",
    "GApp": "Flutter app for ordering cooking gas: cylinder ordering, real-time tracking and rider contact.",
    "BanknoteGuard": "PyTorch MobileNetV3-Small model that recognises Lesotho Loti banknotes, trained on a dataset I collected by webcam.",
    "EconDashboard": "Botswana, South Africa and Lesotho across GDP, inflation, unemployment, exchange rates and population growth, with an AI analyst panel.",
    "gas-remote": "React Native (Expo) client app with Blue Flame, a design system I built: tokens, Sora + Inter type, glass cards.",
    "HairByNeo": "Salon booking web app on Vercel with Supabase.",
    "CookingWithJay": "Recipe and cooking site.",
    "CalcaginoHamilton": "Housing website for classy homes, helping people find their luxury dream house.",
    "CHWPlatform": "Community health worker platform: an offline-first React Native field app, a React dashboard, a .NET API and a Python service that syncs visits into DHIS2, secured with Keycloak sign-in.",
    "KgotlaCapital": "Connects Botswana SMEs with institutional capital through bond securitisation, with KYC checks, role-based access and automated financial ratios, on Supabase.",
    "BeatBuster": "Rhythm runner game: dodge obstacles and shoot targets to the beat of your own music, as a web app and a Pygame desktop app.",
    "GidmasPrime": "Homeschooling website that helps students learn online, using AI.",
    "AdhereMedicine": "Website that spreads awareness about diabetes.",
    "Eclat": "Luxury marketplace where women shop a French brand online, with a Node.js API for private appointments and newsletter sign-ups.",
    "GraceGlamour": "Shop site for Grace & Glamour jewellery and wigs: filterable galleries and Enquire buttons that open WhatsApp.",
    "AuraHaven": "Luxury website for tourists.",
    "ReliableCleaning": "Website for Reliable Cleaning Service.",
    "Structura": "Full-stack TypeScript tool for tracking client action items: view, filter, create and update them.",
    "PacmanSearch": "Teaches Pac-Man to plan his route with AI search algorithms, in Python with a Tkinter view (CSI344 project).",
    "Isokan": "Zero-knowledge proof circuit integration for an AI agent governance platform, on a 3-person team (volunteer, 2025-2026).",
}
