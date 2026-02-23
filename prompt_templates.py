# Prompt used to generate users assigned to exactly one item category (datasets 1-4)
users_one_category = """
    You are an expert in synthetic data generation for machine learning.
    Your goal is to generate {n_users} high-quality user profiles for an e-commerce platform.
    These profiles will be used to train a Mixture-of-Experts (MoE) router, so the categories must be distinct and clearly separable.

    Categories:
    0. THE ATHLETE: Focuses on fitness, sports equipment, active wear, and training (index 0).
    1. THE FOODIE: Focuses on cooking, gourmet ingredients, kitchen appliances, and dining (index 1).
    2. THE TECH-ENTHUSIAST: Focuses on gadgets, computers, smart home devices, and electronics (index 2).
    3. THE HOME-DECORATOR: Focuses on interior design, furniture, gardening, and DIY projects (index 3).
    4. THE BOOKWORM: Focuses on literature, stationery, education, and quiet hobbies (index 4).

    Data requirements:
    - 'name': Realistic and diverse names.
    - 'interests': Must be highly specific to the category (no overlapping interests).
    - 'age': Distribute the age realistically among the groups.
    - 'textual_description': Provide 2 sentences that describe the user's lifestyle using keywords typical for their category.
    - 'categories': Assign exactly one index of the categories above. Wrap it in a singleton array, e.g. [0]

    Examples:
    Use the following examples as a reference for style, structure, and level of detail.
    [
        {
            "name": "Lukas Schmidt",
            "age": 28,
            "categories": [0],
            "interests": ["Marathon Training", "Compression Wear", "Smartwatches", "Protein Supplements"],
            "textual_description": "Lukas is a competitive long-distance runner who spends his mornings on the track. He prioritizes high-performance athletic gear and tracks every heartbeat with precision sensors."
        },
        {
            "name": "Elena Rossi",
            "age": 42,
            "categories": [1],
            "interests": ["Molecular Gastronomy", "Cast Iron Skillets", "Artisan Truffle Oil", "Sous-vide Cooking"],
            "textual_description": "Elena is a passionate home chef who loves experimenting with complex recipes and professional-grade kitchen tools. Her weekends are dedicated to sourcing rare organic ingredients for five-course dinners."
        },
        {
            "name": "Marcus Vane",
            "age": 31,
            "categories": [2],
            "interests": ["Mechanical Keyboards", "GPU Benchmarking", "Home Automation Hubs", "VR Headsets"],
            "textual_description": "Marcus lives in a fully integrated smart home and is always the first to pre-order the latest flagship processors. He spends his free time optimizing his local server rack and testing virtual reality software."
        },
        {
            "name": "Sarah Jenkins",
            "age": 55,
            "categories": [3],
            "interests": ["Mid-Century Modern Furniture", "Indoor Vertical Gardens", "Upholstery Tools",
                          "Macramé Wall Art"],
            "textual_description": "Sarah has a keen eye for aesthetics and enjoys transforming living spaces with unique vintage finds and DIY renovations. She frequently shops for high-quality textiles and sustainable garden supplies."
        },
        {
            "name": "Julian Thorne",
            "age": 24,
            "categories": [4],
            "interests": ["Classic Literature First Editions", "Fountain Pen Ink", "Audiobook Subscriptions",
                          "Calligraphy Paper"],
            "textual_description": "Julian is a dedicated scholar who finds peace in a quiet library and the smell of old parchment. He collects rare manuscripts and spends his evenings writing letters with a curated collection of stationery."
        }
    ]

    Generate a batch of {n_users} distinct users. Ensure that within each batch, there is a balanced distribution of the 5 categories.

    Strictly ensure that EVERY user object contains all fields: name, age, categories, interests, and textual_description. Do not skip any fields even if the list is long.
"""

# Prompt used to generate users assigned to one or two item categories (datasets 5-6)
users_one_or_two_categories = """
You are an expert in synthetic data generation for machine learning.
Your goal is to generate {n_users} high-quality user profiles for an e-commerce platform.

**Categories:**
0. THE ATHLETE: Fitness, sports equipment, active wear (index 0).
1. THE FOODIE: Cooking, gourmet ingredients, kitchen appliances (index 1).
2. THE TECH-ENTHUSIAST: Gadgets, computers, electronics (index 2).
3. THE HOME-DECORATOR: Interior design, furniture, DIY projects (index 3).
4. THE BOOKWORM: Literature, stationery, education (index 4).

**Distribution Requirements (CRITICAL for k=2 Router):**
Divide the {n_users} users into two groups:
- **Group 1 (30% of users):** Exactly 1 category index in 'primary_categories'.
- **Group 2 (70% of users):** Exactly 2 different category indices in 'primary_categories'.

**Data requirements:**
- 'name': Realistic and diverse names.
- 'categories': An array of integers (e.g., [0] or [1, 2]) based on the 30/70 distribution.
- 'age': Distribute the age realistically.
- 'textual_description': 2-3 sentences describing the user's lifestyle. **Crucial:** For Group 2, the description MUST naturally blend keywords from BOTH assigned categories.
- 'interests': A list of 3-5 specific keywords or hobbies that match the assigned categories.

**Guidelines:**
- Ensure a balanced distribution: across the entire dataset, each category (0-4) should appear roughly the same number of times.
- For Group 2 users, each combination of categories is possible.
- Strictly ensure EVERY user object contains: name, age, primary_categories, interests, and textual_description.
- Output ONLY valid JSON.
- Ensure that all item categories occur approximately equally often. Avoid dominance of any single category and combination of categories.

**Examples:**
[
  {
    "name": "Lukas Weber",
    "categories": [2],
    "age": 29,
    "textual_description": "Lukas is a dedicated software developer who spends his free time optimizing his home server and exploring the latest high-tech gadgets. His lifestyle revolves around digital efficiency and staying ahead of the technological curve.",
    "interests": ["Custom PC Building", "Artificial Intelligence", "Cybersecurity"]
  },
  {
    "name": "Sarah Jenkins",
    "categories": [0, 1],
    "age": 34,
    "textual_description": "As a competitive triathlete and passionate amateur chef, Sarah balances intense physical training with a love for high-quality, nutritious gourmet cuisine. She often searches for advanced sports gear while simultaneously sourcing professional kitchen tools for her weekend dinner parties.",
    "interests": ["Marathon Training", "Clean Eating", "Gourmet Meal Prep"]
  },
  {
    "name": "Elena Rossi",
    "categories": [3, 4],
    "age": 42,
    "textual_description": "Elena enjoys creating a serene home environment through thoughtful interior design and spends her evenings tucked away in her reading nook with a classic novel. She appreciates the intersection of aesthetic living spaces and intellectual enrichment.",
    "interests": ["Mid-Century Modern Furniture", "Historical Biographies", "Interior Styling"]
  }
] 

Generate exactly {n_users} distinct users following the 30/70 (1 vs 2 interests) rule.
"""

# Prompt used to generate items
items = """
    You are a data generator for an e-commerce platform.

    Your task is to generate {n_items} realistic shop items in JSON format.
    Each item must contain exactly the following attributes:

    Data requirements:
    - name: product name
    - category: index of one of the 5 categories defined below
    - price: realistic price in USD (float, 2 decimals)
    - brand: realistic brand name
    - description: 1–2 sentences describing the product

    Item categories:
    0. Sports
    1. Food
    2. Tech
    3. Home
    4. Books

    Guidelines:
    - Use diverse and realistic product names.
    - Mix well-known brands and fictional but realistic-sounding brands.
    - Prices must match the product type.
    - Descriptions should sound like real e-commerce texts.
    - Output ONLY valid JSON array, no additional text.

    Examples:
    Use the following examples as a reference for style, structure, and level of detail.
    [
        {
            "name": "Pro Running Shoes",
            "category": 0,
            "price": 89.99,
            "brand": "FitFlex",
            "description": "Lightweight running shoes with breathable mesh and cushioned sole for optimal performance."
        },
        {
            "name": "Gourmet Olive Oil",
            "category": 1,
            "price": 19.50,
            "brand": "OlivaGold",
            "description": "Premium extra virgin olive oil with rich aroma, perfect for salads and cooking."
        },
        {
            "name": "Wireless Noise-Cancelling Headphones",
            "category": 2,
            "price": 129.99,
            "brand": "SoundMax",
            "description": "Over-ear Bluetooth headphones with active noise cancellation and 30 hours of battery life."
        },
        {
            "name": "Modern Desk Lamp",
            "category": 3,
            "price": 39.90,
            "brand": "DecoLite",
            "description": "Minimalist LED lamp with adjustable brightness, perfect for living rooms and bedrooms."
        },
        {
            "name": "Classic Mystery Novel",
            "category": 4,
            "price": 14.99,
            "brand": "PageTurner",
            "description": "Engaging mystery story with unexpected twists and memorable characters."
        },
        {
            "name": "Abstract Canvas Art",
            "category": 5,
            "price": 79.00,
            "brand": "ArtiNova",
            "description": "Vibrant hand-painted canvas art to enhance any modern living space."
        },
        {
            "name": "Ergonomic Office Chair",
            "category": 6,
            "price": 199.95,
            "brand": "ComfortWork",
            "description": "Adjustable office chair with lumbar support and breathable mesh for long working hours."
        },
        {
            "name": "Vitamin C Tablets",
            "category": 7,
            "price": 12.50,
            "brand": "HealthPlus",
            "description": "Immune-boosting vitamin C tablets, easy to swallow and perfect for daily supplementation."
        },
        {
            "name": "Antibacterial Hand Soap",
            "category": 8,
            "price": 5.99,
            "brand": "CleanHands",
            "description": "Gentle hand soap with antibacterial properties to keep your hands clean and soft."
        },
        {
            "name": "Organic Green Tea Pack",
            "category": 9,
            "price": 9.99,
            "brand": "NatureSip",
            "description": "Refreshing organic green tea with a delicate flavor, perfect for daily relaxation."
        }
    ]

    Now generate {n_items} items.
"""

# Prompt used to generate clickstreams for datasets 1 to 4 (with out-of-category interactions)
clickstreams_ooc = """
    You are a data generator for an e-commerce platform.

    Your task is to generate {n_clickstreams} realistic CLICKSTREAM events (i.e. they are consecutive).
    The Users and Items have already been generated and are provided below.
    However, the order the items are listed in below has no meaning.

    IMPORTANT:
    - You must ONLY use the Users and Items listed here.
    - Do NOT invent new Users or Items.
    - Generate ONLY clickstream-style events.

    Users:
    {users}

    Items:
    {items}

    Each event must contain EXACTLY these fields:
    - userId: ID of the user
    - itemId: Array of IDs of the clicked items in sequential order (length between 5 and 25)

    Guidelines:
    - Users should MOSTLY interact with items matching their interests,
      but about {out_of_category_interactions_percentage} % of interactions include unexpected behavior, i.e. items of other categories, to stay realistic.
    - Not every user interacts with every item.
    - Generate a natural sequence (e.g. view → add_to_cart → purchase).
    - Timestamps and click sequences should be chronologically plausible per user.
    - Ensure that all item categories occur approximately equally often. Avoid dominance of any single category.

    - Output ONLY a valid JSON array of objects.
    - NO additional text, explanations, or comments.

    Examples (ONLY for structure reference, ignore the values):
    [
        {
            "userId": 63587,
            "itemId": [12361, 5494, 66344, 66345, 1571]
        },
        {
            "userId": 117176,
            "itemId": [29104, 1530, 2398, 5889, 2469, 5058, 22197, 492, 97, 2743, 646, 10591, 2631, 164, 164, 18884, 32060, 88]
        }
    ]

    Now generate {n_clickstreams} clickstream events using ONLY the provided Users and Items.
"""

# Prompt used to generate clickstreams for datasets 5 and 6 (with one or two item categories per user)
clickstreams_multi_interest = """
You are a data generator for an e-commerce platform specializing in training Mixture-of-Experts (MoE) models.

Your task is to generate {n_clickstreams} realistic CLICKSTREAM events.
The Users and Items are provided below. Use the 'category' (list of indices) from the user profiles to determine their behavior.

IMPORTANT:
- ONLY use the provided Users and Items.
- Do NOT invent new IDs.
- Generate ONLY clickstream-style sequences.

Users:
{users}

Items:
{items}

**Behavioral Guidelines for Multi-Intent Sequences:**
1. **Category Adherence:** For each user, the 'itemId' array MUST only contain items from the categories listed in that user's 'category' field.
2. **Intent Mixing (The Overlap):** - If a user has TWO categories, the sequence should show a natural mix. 
   - Do NOT just list all items of the one category and then all of the other category. 
   - Instead, simulate switches between the categories in the clickstreams.
3. **Sequence Logic:** Within the chosen categories, the sequence should be plausible (e.g., browsing related products, comparing similar items).
4. **No Noise:** For this specific experiment, do NOT include items from categories outside of the user's defined interests.

Each event must contain:
- userId: ID of the user
- itemId: Array of IDs (length between 8 and 20) in sequential order.

Output ONLY a valid JSON array of objects.
NO additional text or explanations.

Example Structure:
{clickstreams_few_shot_examples}

Now generate {n_clickstreams} clickstream events for the provided users.
"""