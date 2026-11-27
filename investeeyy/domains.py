"""The business domains Investeeyy can predict.

Each domain has a short description written in plain words. The matcher
embeds these descriptions and compares them with the startup pitch, so the
wording here directly affects which domain wins.

This is the single source of truth: investor data may only use names from
this dict (the data loader checks it).
"""

DOMAINS: dict[str, str] = {
    "FinTech": (
        "Financial technology: digital banking, payments, UPI and wallets, lending and credit "
        "scoring, personal finance, stock trading and investing apps, insurance, fraud detection."
    ),
    "EdTech": (
        "Education technology: online courses, e-learning platforms, tutoring, exam preparation, "
        "school and college software, skill development for students and teachers."
    ),
    "Web3 & Crypto": (
        "Blockchain and cryptocurrency: smart contracts, DeFi, tokens, NFTs, crypto wallets and "
        "exchanges, DAOs, decentralized apps on Ethereum and other chains."
    ),
    "Healthcare": (
        "Healthcare and health tech: hospitals, doctors and patients, telemedicine, diagnostics, "
        "medical records, remote patient monitoring, pharmacies, mental health and fitness."
    ),
    "BioTech": (
        "Biotechnology and life sciences: drug discovery, genomics, gene therapy, CRISPR, "
        "bioinformatics, lab research, diagnostics kits and biomanufacturing."
    ),
    "AgriTech": (
        "Agriculture technology: farming, crops, soil and irrigation monitoring, yield prediction, "
        "farm equipment, tools for farmers, agri marketplaces and dairy."
    ),
    "Cybersecurity": (
        "Cybersecurity: protecting systems from hackers, malware and phishing, network security, "
        "encryption, identity and access management, threat detection, surveillance and biometrics."
    ),
    "IoT": (
        "Internet of Things: connected devices and sensors, smart homes, wearables, industrial "
        "IoT, edge computing, device monitoring and automation over the network."
    ),
    "AI & ML": (
        "Artificial intelligence and machine learning platforms: AI models, LLMs, computer vision, "
        "NLP, MLOps, data science tooling and AI infrastructure for developers."
    ),
    "Robotics": (
        "Robotics: industrial robots and robotic arms, warehouse robots, drones, autonomous "
        "machines, humanoid robots and robot control software."
    ),
    "AR/VR & Metaverse": (
        "Augmented and virtual reality: VR headsets, AR apps, 3D immersive experiences, virtual "
        "worlds, avatars, digital twins and the metaverse."
    ),
    "EnergyTech": (
        "Energy and climate tech: solar and wind power, batteries and energy storage, smart grids, "
        "EV charging, energy efficiency, carbon tracking and sustainability."
    ),
    "LegalTech": (
        "Legal technology: tools for lawyers and law firms, contract review, legal research, "
        "compliance and regulation tracking, case management and legal documents."
    ),
    "GovTech": (
        "Government technology: digital public services, e-governance, citizen services, "
        "municipal and smart city software, public records and policy tools."
    ),
    "Supply Chain & Logistics": (
        "Supply chain and logistics: shipping and freight, trucking, warehousing, inventory "
        "management, last-mile delivery, fleet tracking and demand forecasting."
    ),
    "Media & Entertainment": (
        "Media and entertainment: video and music streaming, gaming, content creators, social "
        "media, podcasts, film production and content recommendation."
    ),
    "MarTech": (
        "Marketing technology: digital marketing, advertising, CRM, email campaigns, SEO, social "
        "media marketing, influencer marketing and customer analytics."
    ),
    "FoodTech": (
        "Food technology: food delivery, cloud kitchens, restaurant software, nutrition and diet "
        "planning, plant-based and alternative food, grocery and recipes."
    ),
    "E-commerce & Retail": (
        "E-commerce and retail: online stores, marketplaces, D2C brands, product recommendations, "
        "checkout, retail store software, point of sale and quick commerce."
    ),
    "Fashion": (
        "Fashion technology: clothing and apparel, fashion design, virtual try-on, sustainable "
        "fashion, textiles, styling and fashion resale."
    ),
    "PropTech": (
        "Property technology: real estate buying, selling and renting, property management, home "
        "loans, property valuation, co-living and construction tech."
    ),
    "Mobility & Automotive": (
        "Mobility and automotive: electric vehicles, ride-hailing, car rental, two-wheelers, "
        "self-driving cars, connected cars and vehicle maintenance."
    ),
    "TravelTech": (
        "Travel technology: flight and hotel booking, trip planning and itineraries, tourism, "
        "travel agents, holiday packages and travel experiences."
    ),
    "EventTech": (
        "Event technology: event management, ticketing, virtual and hybrid events, conferences, "
        "weddings and concerts, attendee engagement."
    ),
    "SpaceTech": (
        "Space technology: satellites, rockets and launch vehicles, satellite imagery and earth "
        "observation, space communication and orbital services."
    ),
    "Enterprise SaaS": (
        "Enterprise software as a service: B2B tools for companies, HR and payroll software, "
        "accounting, workflow automation, team collaboration and developer tools."
    ),
}

DOMAIN_NAMES: list[str] = list(DOMAINS)
