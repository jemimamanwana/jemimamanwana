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
}

# hub positions on the board (plane units): related domains sit next to each other
HUBS = {
    "ai": (-90, -600), "security": (700, -460), "health": (-720, -380),
    "fintech": (740, 90), "market": (0, 60), "web": (-760, 220),
    "mobile": (380, 470),
}

# key, display name, main domain, other domains it belongs to, result (winners only)
PROJECTS = [
    ("GeneShield", "GeneShield", "health", ["ai"], "1st place · Cavista Hackathon 2026"),
    ("SurgicalMiniHospital", "Surgical Mini Hospital", "health", ["web", "security"], None),

    ("AgriHer", "AgriHer", "fintech", ["market"], "Winner · Absa GirlCode Hackathon"),
    ("TaxGuard", "TaxGuard", "fintech", ["ai"], "3rd of 14 teams · RSL Taxathon 2026"),

    ("Tirelomate", "Tirelomate", "market", ["ai"], None),
    ("GApp", "G App", "market", ["mobile"], None),

    ("BanknoteGuard", "Banknote Guard", "ai", [], None),
    ("EconDashboard", "SADC Economic Intelligence", "ai", ["web"], None),

    ("gas-remote", "Gas Remote", "mobile", [], None),

    ("HairByNeo", "Hair by Neo", "web", [], None),
    ("CookingWithJay", "Cooking with Jay", "web", [], None),
    ("CalcaginoHamilton", "Calcagino Hamilton", "web", [], None),

    ("Isokan", "Isokan ZK circuits", "security", ["ai"], None),
]

# Where a click on each project goes. Projects without a public link are not clickable.
LINKS = {
    "GeneShield": "https://genesheild.vercel.app",
    "SurgicalMiniHospital": "https://thesurgicalminihospital.com",
    "Tirelomate": "https://tirelomate.vercel.app",
    "gas-remote": "https://github.com/jemimamanwana/gas-remote",
    "CookingWithJay": "https://cooking-with-jay.vercel.app",
    "CalcaginoHamilton": "https://calcagino-hamilton-classy-version.vercel.app",
}

# One-line captions shown when hovering a project.
CAPTIONS = {
    "GeneShield": "Genetic-risk health platform, built as team lead in my final semester while playing college basketball.",
    "SurgicalMiniHospital": "Live consultation booking and staff dashboard for a Maseru surgical clinic: Node.js, Express, PostgreSQL, role-based access, OWASP Top 10 controls and an audit trail.",
    "AgriHer": "Digital platform for women agripreneurs in Botswana: market intelligence, a buyer marketplace, working capital and a unified wallet.",
    "TaxGuard": "Flags multinational tax evasion and refund abuse for Revenue Services Lesotho, built with an economist teammate.",
    "Tirelomate": "My startup: a gig-economy marketplace connecting Botswana youth to paid services, with AI matching. Selected for the MASA Innovation Fund.",
    "GApp": "Flutter app for ordering cooking gas: cylinder ordering, real-time tracking and rider contact.",
    "BanknoteGuard": "PyTorch MobileNetV3-Small model that recognises Lesotho Loti banknotes, trained on a dataset I collected by webcam.",
    "EconDashboard": "Botswana, South Africa and Lesotho across GDP, inflation, unemployment, exchange rates and population growth, with an AI analyst panel.",
    "gas-remote": "React Native (Expo) client app with Blue Flame, a design system I built: tokens, Sora + Inter type, glass cards.",
    "HairByNeo": "Salon booking web app on Vercel with Supabase.",
    "CookingWithJay": "Recipe and cooking site.",
    "CalcaginoHamilton": "Client website.",
    "Isokan": "Zero-knowledge proof circuit integration for an AI agent governance platform, on a 3-person team (volunteer, 2025-2026).",
}
