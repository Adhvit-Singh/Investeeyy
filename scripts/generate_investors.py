"""Generate the fictional investor dataset in data/investors.json.

Every firm, person, startup and email here is made up. Emails use the
reserved ".example" domain so they can never reach a real inbox. Any
resemblance to real firms or people is a coincidence.

Run:  python scripts/generate_investors.py
The seed is fixed, so the output is the same every time.
"""

from __future__ import annotations

import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from investeeyy.domains import DOMAINS  # noqa: E402

SEED = 7
N_INVESTORS = 60

# One investment-thesis sentence per domain.
THESIS = {
    "FinTech": "We back teams rebuilding how India saves, borrows and pays, from UPI-first apps to credit for small businesses.",
    "EdTech": "We invest in learning products that measurably improve outcomes for students, teachers and working professionals.",
    "Web3 & Crypto": "We fund builders of open blockchain infrastructure, wallets and decentralized applications with real users.",
    "Healthcare": "We support companies making quality care cheaper and closer to patients, from telemedicine to remote monitoring.",
    "BioTech": "We partner with scientists turning lab breakthroughs in genomics and drug discovery into companies.",
    "AgriTech": "We back products that raise farmer incomes through better data, inputs and access to markets.",
    "Cybersecurity": "We invest in security companies that protect businesses and people from breaches, fraud and identity theft.",
    "IoT": "We fund connected hardware and sensor platforms that turn physical operations into real-time data.",
    "AI & ML": "We invest in AI-native companies and the infrastructure, models and tooling that developers build on.",
    "Robotics": "We back robotics teams automating physical work in factories, warehouses and fields.",
    "AR/VR & Metaverse": "We invest in immersive computing: AR, VR, 3D content and virtual worlds people actually return to.",
    "EnergyTech": "We fund climate and energy companies cutting emissions through solar, storage, EV charging and efficiency.",
    "LegalTech": "We back software that makes legal work and compliance faster, cheaper and easier to understand.",
    "GovTech": "We invest in technology that helps governments deliver public services to citizens digitally.",
    "Supply Chain & Logistics": "We fund companies moving goods faster and cheaper, from freight marketplaces to last-mile delivery.",
    "Media & Entertainment": "We invest in creators, streaming, gaming and the tools behind the next generation of entertainment.",
    "MarTech": "We back marketing and growth software that helps brands find, convert and keep customers.",
    "FoodTech": "We invest across the food chain: delivery, cloud kitchens, nutrition and alternative proteins.",
    "E-commerce & Retail": "We fund D2C brands, marketplaces and retail software that change how people shop online and offline.",
    "Fashion": "We back fashion brands and platforms using technology for design, fit, resale and sustainability.",
    "PropTech": "We invest in software and marketplaces for buying, renting, building and managing real estate.",
    "Mobility & Automotive": "We fund electric and shared mobility: EVs, two-wheelers, ride-hailing and vehicle software.",
    "TravelTech": "We back travel companies that make planning, booking and experiencing trips simpler.",
    "EventTech": "We invest in platforms for running, ticketing and engaging audiences at live and virtual events.",
    "SpaceTech": "We fund the new space economy: small satellites, launch, and products built on satellite data.",
    "Enterprise SaaS": "We back B2B software companies that automate core workflows for finance, HR and operations teams.",
}

# Fictional portfolio startups: (name, one-line description).
STARTUPS = {
    "FinTech": [
        ("Paisaloop", "A UPI app that rounds up every payment and invests the spare change in mutual funds."),
        ("Khatabolt", "Digital ledger and working-capital loans for kirana shop owners."),
        ("Credora Labs", "Credit scoring for first-time borrowers using alternative data."),
        ("Ledgerly", "Expense cards and automated bookkeeping for small companies."),
    ],
    "EdTech": [
        ("Vidyaverse", "Live online coding classes for school students in regional languages."),
        ("Quizzard", "Adaptive practice tests for engineering and medical entrance exams."),
        ("Skillcraft", "Short job-ready courses with mentor reviews for working professionals."),
        ("ClassNest", "Attendance, homework and fee software for small schools."),
    ],
    "Web3 & Crypto": [
        ("Chainpost", "Developer APIs to deploy and monitor smart contracts across chains."),
        ("Mintwell", "A self-custody crypto wallet with social recovery."),
        ("Stakehive", "A DeFi protocol for pooled staking with transparent on-chain rewards."),
        ("Tokenframe", "Tools for creators to launch NFT memberships for their fans."),
    ],
    "Healthcare": [
        ("CareCircle", "Video consultations with doctors for patients in small towns."),
        ("Pulsewise", "Remote monitoring of heart patients with alerts for their cardiologist."),
        ("MedRecord One", "A personal health record app that collects lab reports in one place."),
        ("Mindharbor", "Therapy sessions and mood tracking for mental health."),
    ],
    "BioTech": [
        ("Genomica Tide", "Low-cost genome sequencing analysis for rare disease diagnosis."),
        ("Moleculeaf", "Machine learning to screen molecules for new antibiotics."),
        ("Cellforge", "Contract biomanufacturing of enzymes and proteins."),
        ("Assaypoint", "Rapid paper-based test kits for infectious diseases."),
    ],
    "AgriTech": [
        ("Fasalmitra", "Soil sensors and an app that tell farmers when to irrigate and fertilise."),
        ("Mandimate", "A marketplace connecting farmers directly with wholesale buyers."),
        ("Cropcast", "Satellite and weather data to predict crop yield for each farm."),
        ("Dairydash", "Milk collection and payment software for dairy cooperatives."),
    ],
    "Cybersecurity": [
        ("Shieldnest", "Phishing detection for company email inboxes."),
        ("Keyward", "Passwordless login and identity management for enterprises."),
        ("Breachbeacon", "Continuous scanning of cloud accounts for misconfigurations."),
        ("Sentrysight", "AI video analytics for CCTV surveillance and intrusion alerts."),
    ],
    "IoT": [
        ("Sensorly", "Wireless sensors that monitor temperature in cold storage warehouses."),
        ("Homegrid", "A hub that connects and automates smart home devices."),
        ("Machinepulse", "Vibration sensors that predict when factory machines will fail."),
        ("Wearwell", "A fitness band platform for corporate wellness programs."),
    ],
    "AI & ML": [
        ("Promptforge", "An LLM platform for companies to build chatbots on their own documents."),
        ("Visionstack", "Computer vision APIs for detecting defects in product images."),
        ("Modelmesh", "MLOps tooling to deploy, version and monitor machine learning models."),
        ("Tokentide", "Fine-tuning and evaluation service for open-source language models."),
    ],
    "Robotics": [
        ("Armature", "Low-cost robotic arms for small manufacturing units."),
        ("Pickbot", "Warehouse robots that pick and sort parcels."),
        ("Skyreap", "Agricultural drones that spray crops precisely."),
        ("Botbrain", "Software to program industrial robots without code."),
    ],
    "AR/VR & Metaverse": [
        ("Holoroom", "VR training simulations for factory safety."),
        ("Lenslight", "AR furniture previews that place products in your room."),
        ("Avatarium", "A virtual world where brands host 3D events with avatars."),
        ("Twinspace", "Digital twins of buildings viewable in VR headsets."),
    ],
    "EnergyTech": [
        ("Suncraft", "Rooftop solar installation with monthly subscription pricing."),
        ("Voltbank", "Battery energy storage systems for commercial buildings."),
        ("Chargeway", "A network of fast EV charging stations on highways."),
        ("Carbonly", "Software that tracks and reports a company's carbon emissions."),
    ],
    "LegalTech": [
        ("Clausewise", "AI contract review that flags risky clauses for lawyers."),
        ("Casetrack", "Case management and hearing reminders for law firms."),
        ("Complyo", "Compliance calendars that track regulatory deadlines for startups."),
        ("Nyaya Search", "Legal research search engine over court judgments."),
    ],
    "GovTech": [
        ("Civicdesk", "A citizen app to report potholes and track municipal complaints."),
        ("Recordsafe", "Digitising land and property records for state governments."),
        ("Permitly", "Online building permits and approvals for city corporations."),
        ("Policylens", "Dashboards that help officials track public scheme delivery."),
    ],
    "Supply Chain & Logistics": [
        ("Freightflow", "A marketplace matching shippers with available trucks."),
        ("Lastmile Labs", "Route optimisation for last-mile delivery fleets."),
        ("Stockroom", "Inventory and warehouse management software for distributors."),
        ("Fleetsight", "GPS tracking and fuel monitoring for truck fleets."),
    ],
    "Media & Entertainment": [
        ("Reelroot", "A short video streaming app for regional language creators."),
        ("Beatbazaar", "A music streaming and licensing platform for independent artists."),
        ("Playnest", "Casual mobile games with multiplayer tournaments."),
        ("Podcrew", "Tools to record, edit and monetise podcasts."),
    ],
    "MarTech": [
        ("Adlytic", "Analytics that show which ads actually bring paying customers."),
        ("Influencr", "A platform to find and pay influencers for brand campaigns."),
        ("Mailmuse", "Email and WhatsApp marketing automation for D2C brands."),
        ("Rankrise", "SEO content planning software for marketing teams."),
    ],
    "FoodTech": [
        ("Tiffinly", "Home-cooked meal subscriptions delivered to offices."),
        ("Kitchenhub", "Cloud kitchens that run multiple delivery-only restaurant brands."),
        ("Greenplate", "Plant-based meat alternatives made from local ingredients."),
        ("Nutrimind", "Personalised diet plans and meal tracking from a nutritionist."),
    ],
    "E-commerce & Retail": [
        ("Cartcraft", "A store builder that lets small sellers launch an online shop in minutes."),
        ("Quickbasket", "Ten-minute grocery delivery from dark stores."),
        ("Shelfsense", "Point of sale and billing software for retail stores."),
        ("Brandloom", "A D2C home decor brand selling online."),
    ],
    "Fashion": [
        ("Fitmirror", "Virtual try-on of clothes using your phone camera."),
        ("Rewear", "A resale marketplace for pre-owned designer clothing."),
        ("Loomlogic", "Software that helps fashion brands design and plan collections."),
        ("Ecothread", "Sustainable apparel made from recycled fabric."),
    ],
    "PropTech": [
        ("Nestfinder", "A rental platform with verified listings and no broker fees."),
        ("Buildbook", "Project management software for construction companies."),
        ("Valuhome", "Instant property valuation from recent sale data."),
        ("Colive Collective", "Managed co-living homes for students and young professionals."),
    ],
    "Mobility & Automotive": [
        ("Zipwheel", "Electric scooter rentals for daily commuters."),
        ("Rideshare Rani", "Ride-hailing with women drivers for women passengers."),
        ("Autocare Plus", "Doorstep car servicing and repair booking."),
        ("Drivemind", "Driver assistance software for commercial vehicles."),
    ],
    "TravelTech": [
        ("Tripweave", "An AI trip planner that builds day-by-day itineraries."),
        ("Staybook", "Booking software for homestays and small hotels."),
        ("Wanderpass", "Curated weekend travel experiences near your city."),
        ("Flyfare", "Flight price alerts and booking for budget travellers."),
    ],
    "EventTech": [
        ("Ticketrail", "Ticketing and entry scanning for concerts and festivals."),
        ("Summitcast", "A platform for hosting virtual and hybrid conferences."),
        ("Shaadiplan", "Wedding planning, vendor booking and guest management."),
        ("Crowdpulse", "Live polls and Q&A to engage event audiences."),
    ],
    "SpaceTech": [
        ("Orbitly", "Small satellites for internet-of-things connectivity."),
        ("Launchwala", "Small rockets that launch payloads to low earth orbit."),
        ("Terrascope", "Satellite imagery analytics for agriculture and insurance."),
        ("Groundlink", "Ground station as a service for satellite operators."),
    ],
    "Enterprise SaaS": [
        ("Payrollpal", "Payroll and HR software for growing companies."),
        ("Flowdesk", "Workflow automation for finance approvals."),
        ("Teamtable", "Project tracking and collaboration for remote teams."),
        ("Bookwise", "Cloud accounting and GST filing for SMEs."),
    ],
}

# Domains that often go together, used to give some investors a second focus.
RELATED = {
    "FinTech": ["Web3 & Crypto", "Enterprise SaaS"], "EdTech": ["AI & ML", "Media & Entertainment"],
    "Web3 & Crypto": ["FinTech"], "Healthcare": ["BioTech", "AI & ML"], "BioTech": ["Healthcare"],
    "AgriTech": ["Supply Chain & Logistics", "IoT"], "Cybersecurity": ["Enterprise SaaS", "AI & ML"],
    "IoT": ["Robotics", "EnergyTech"], "AI & ML": ["Enterprise SaaS", "Robotics"],
    "Robotics": ["IoT", "AI & ML"], "AR/VR & Metaverse": ["Media & Entertainment"],
    "EnergyTech": ["Mobility & Automotive"], "LegalTech": ["Enterprise SaaS"], "GovTech": ["LegalTech"],
    "Supply Chain & Logistics": ["E-commerce & Retail"], "Media & Entertainment": ["MarTech"],
    "MarTech": ["E-commerce & Retail"], "FoodTech": ["E-commerce & Retail"],
    "E-commerce & Retail": ["Fashion", "MarTech"], "Fashion": ["E-commerce & Retail"],
    "PropTech": ["FinTech"], "Mobility & Automotive": ["EnergyTech"], "TravelTech": ["EventTech"],
    "EventTech": ["TravelTech", "Media & Entertainment"], "SpaceTech": ["AgriTech"],
    "Enterprise SaaS": ["AI & ML"],
}

FIRST = ["Aarav", "Ananya", "Rohan", "Ishita", "Kabir", "Meera", "Vikram", "Sana", "Arjun", "Nisha",
         "Dev", "Tara", "Karan", "Zoya", "Rahul", "Aditi", "Nikhil", "Riya", "Samar", "Leela",
         "Omar", "Priya", "Yash", "Kavya", "Farhan", "Neha", "Siddharth", "Anika", "Manav", "Diya"]
LAST = ["Menon", "Kapoor", "Iyer", "Bose", "Reddy", "Chawla", "Nair", "Gill", "Rao", "Sethi",
        "Pillai", "Ahuja", "Das", "Varma", "Khanna", "Joshi", "Bhat", "Mehta", "Kulkarni", "Sen"]
FIRM_A = ["Banyan", "Monsoon", "Saffron", "Lotus", "Peacock", "Indigo", "Teak", "Coral", "Granite",
          "Comet", "Harbor", "Lantern", "Meadow", "Ember", "Orchid", "Tidal", "Quartz", "Juniper"]
FIRM_B = ["Peak", "Bridge", "Field", "Stone", "Arc", "Grove", "Wave", "Spark", "Trail", "Gate"]
FIRM_C = ["Capital", "Ventures", "Partners", "Fund", "Angels"]
CITIES = ["Bengaluru", "Mumbai", "Delhi NCR", "Chennai", "Hyderabad", "Pune", "Singapore", "Dubai"]
CHECKS = {
    "Pre-seed": ["$25K-$100K", "$50K-$150K"],
    "Seed": ["$100K-$500K", "$250K-$1M"],
    "Series A": ["$1M-$5M", "$2M-$8M"],
    "Series B": ["$5M-$20M", "$10M-$30M"],
}
STAGE_ORDER = ["Pre-seed", "Seed", "Series A", "Series B"]


def build(rng: random.Random) -> list[dict]:
    assert set(THESIS) == set(DOMAINS) == set(STARTUPS) == set(RELATED), "domain lists out of sync"
    domain_cycle = list(DOMAINS)
    firms: set[str] = set()
    people: set[str] = set()
    investors = []
    for i in range(N_INVESTORS):
        primary = domain_cycle[i % len(domain_cycle)]  # every domain gets >= 2 investors
        domains = [primary]
        if rng.random() < 0.5:
            domains.append(rng.choice(RELATED[primary]))

        while True:
            firm = f"{rng.choice(FIRM_A)} {rng.choice(FIRM_B)} {rng.choice(FIRM_C)}"
            if firm not in firms:
                firms.add(firm)
                break
        while True:
            first, last = rng.choice(FIRST), rng.choice(LAST)
            if f"{first} {last}" not in people:
                people.add(f"{first} {last}")
                break

        start = rng.randrange(len(STAGE_ORDER) - 1)
        stages = STAGE_ORDER[start : start + rng.choice([1, 2])]
        check = rng.choice(CHECKS[stages[0]])
        years = rng.randint(2, 18)
        deals = max(3, int(years * rng.uniform(1.5, 4)))

        pool = [(n, d, dom) for dom in domains for (n, d) in STARTUPS[dom]]
        picks = rng.sample(pool, k=min(len(pool), rng.randint(2, 4)))
        thesis = " ".join(THESIS[d] for d in domains)
        if stages[0] in ("Pre-seed", "Seed"):
            thesis += " We like to be the first cheque, often before revenue."
        else:
            thesis += " We lead rounds once there is clear product-market fit."

        slug = firm.lower().replace(" ", "")
        investors.append({
            "id": f"inv-{i + 1:03d}",
            "name": f"{first} {last}",
            "firm": firm,
            "location": rng.choice(CITIES),
            "email": f"{first.lower()}@{slug}.example",
            "domains": domains,
            "stages": stages,
            "check_size": check,
            "years_investing": years,
            "deals": deals,
            "thesis": thesis,
            "portfolio": [{"name": n, "description": d, "domain": dom} for (n, d, dom) in picks],
        })
    return investors


def main() -> None:
    investors = build(random.Random(SEED))
    out = ROOT / "data" / "investors.json"
    out.parent.mkdir(exist_ok=True)
    payload = {
        "note": "All investors, firms, startups and emails in this file are fictional.",
        "investors": investors,
    }
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {len(investors)} fictional investors to {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
