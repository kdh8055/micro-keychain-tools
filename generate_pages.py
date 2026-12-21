import os

BASE_URL = "https://micro-keychain-tools.kdh8055.workers.dev"

PRESETS = [
    ("motel-keychain-blank-svg", "Vintage Motel Keychain Blank SVG Generator", "motel", "ROOM 204", "THE GRAND HOTEL", 90, 45, 4, "Generate vintage diamond motel keychain SVG blanks for acrylic laser cutting."),
    ("circle-acrylic-keychain-svg", "Circle Acrylic Keychain Blank SVG Generator", "circle", "YOUR NAME", "EST. 2026", 50, 50, 3.5, "Create round 2-inch acrylic keychain blank SVG files with exact ring hole placement."),
    ("pill-capsule-keychain-svg", "Capsule Pill Keychain SVG Generator", "capsule", "STUDIO A", "KEY #03", 75, 30, 4, "Modern pill-shaped capsule keychain and luggage tag SVG maker."),
    ("pet-id-tag-svg-free", "Pet ID Name Tag SVG Generator", "capsule", "BUDDY", "010-1234-5678", 50, 25, 3, "Laser cut dog and cat pet ID name tag SVG templates."),
    ("luggage-tag-blank-svg", "Luggage Tag Blank SVG Generator", "rounded", "TRAVEL TAG", "CONTACT INSIDE", 95, 55, 5, "Custom suitcase and luggage tag SVG blueprint generator."),
    ("hotel-key-fob-svg-maker", "Hotel Room Key Fob SVG Generator", "motel", "SUITE 101", "DROP IN MAILBOX", 85, 42, 4, "Retro hotel and Airbnb room key fob SVG maker for Glowforge and xTool."),
    ("rounded-rect-keychain-svg", "Rounded Rectangle Keychain SVG Maker", "rounded", "BRAND LOGO", "HANDMADE", 65, 32, 4, "Standard rounded rectangle keychain blank SVG template generator."),
    ("bag-name-tag-svg-generator", "Backpack & Bag Name Tag SVG Generator", "rounded", "ALEX KIM", "CLASS 3-B", 80, 35, 4.5, "Kids backpack and gym bag name tag SVG cut files."),
    ("mini-disc-keychain-35mm", "Mini 35mm Disc Keychain SVG Template", "circle", "LUCKY", "CHARM", 35, 35, 3, "Compact 35mm circular charm and keychain blank SVG blueprint."),
    ("large-motel-fob-100mm", "Large Motel Key Fob 100mm SVG", "motel", "CABIN 07", "PINE RIDGE", 100, 50, 4.5, "Oversized 4-inch motel key fob SVG file for laser engraving."),
    ("wooden-keychain-blank-svg", "Wooden Keychain Blank SVG Generator", "rounded", "HOME SWEET", "HOME", 60, 30, 3.5, "Clean wooden keychain blank SVG template for plywood engraving."),
    ("leather-key-fob-pattern-svg", "Leather Key Fob Tag SVG Template", "capsule", "CUSTOM", "LEATHER", 70, 28, 4, "Leather and faux-leather keychain tag cut pattern SVG."),
    ("dog-collar-tag-round-svg", "Round Dog Collar Tag SVG Generator", "circle", "MAX", "CALL OWNER", 32, 32, 3, "Small round dog collar ID tag SVG generator with top hole."),
    ("office-key-tag-numbered-svg", "Office Key Tag SVG Generator", "rounded", "STORAGE", "KEY #12", 55, 25, 3.5, "Numbered office and warehouse key tag SVG templates."),
    ("airbnb-keychain-tag-svg", "Airbnb Guest Keychain SVG Maker", "motel", "WELCOME", "GUEST HOUSE", 85, 42, 4, "Custom Airbnb guest key fob SVG with return notice text."),
    ("acrylic-ornament-disc-75mm", "75mm Acrylic Ornament Disc SVG", "circle", "2026", "MEMORIES", 75, 75, 4, "3-inch round acrylic ornament blank SVG with hanging hole."),
    ("gym-locker-key-tag-svg", "Gym Locker Key Tag SVG Maker", "capsule", "LOCKER 08", "MEMBER PASS", 65, 26, 3.5, "Slim capsule locker room key tag SVG cut file."),
    ("valet-key-tag-blank-svg", "Valet Key Tag Blank SVG Generator", "rounded", "VALET", "BAY 04", 70, 35, 4, "Parking and valet key tag blank SVG generator."),
    ("square-corner-keychain-svg", "Compact Keychain Tag 45x45mm SVG", "circle", "VIP", "ACCESS", 45, 45, 3.5, "Compact disc keychain blank SVG file for UV print and laser cut."),
    ("gift-tag-blank-rounded-svg", "Printable Gift & Favor Tag SVG", "rounded", "THANK YOU", "FOR COMING", 70, 40, 4, "Rounded favor and product gift tag SVG cut template."),
]

os.makedirs("templates", exist_ok=True)
with open("index.html", "r", encoding="utf-8") as f:
    base_html = f.read()

urls = [f"{BASE_URL}/"]

for slug, title, shape, t1, t2, w, h, hole, desc in PRESETS:
    page = base_html
    page = page.replace("<title>Free Custom Keychain &amp; Name Tag SVG Generator (Laser Cut)</title>", f"<title>Free {title}</title>")
    page = page.replace('content="Generate custom acrylic keychain blanks, pet name tags, and luggage tag SVGs in mm or inches with exact key ring hole placement. 100% browser-based for Glowforge, xTool, and LightBurn."', f'content="{desc}"')
    page = page.replace("<h1>Custom Keychain &amp; Name Tag SVG Generator</h1>", f"<h1>{title}</h1>")
    page = page.replace(f'<option value="{shape}">', f'<option value="{shape}" selected>')
    page = page.replace('id="labelText" type="text" value="ROOM 204"', f'id="labelText" type="text" value="{t1}"')
    page = page.replace('id="subText" type="text" value="STUDIO KEYS"', f'id="subText" type="text" value="{t2}"')
    page = page.replace('id="width" type="number" step="any" value="70"', f'id="width" type="number" step="any" value="{w}"')
    page = page.replace('id="height" type="number" step="any" value="35"', f'id="height" type="number" step="any" value="{h}"')
    page = page.replace('id="holeDia" type="number" step="any" value="4"', f'id="holeDia" type="number" step="any" value="{hole}"')

    links_html = '<div style="margin-top:24px;font-size:12px;line-height:1.8;color:#9aa3b2;"><strong>More Keychain &amp; Tag SVGs:</strong> '
    links_html += " · ".join([f'<a href="/templates/{s}.html" style="color:#38bdf8;text-decoration:none;">{t.replace("Free ","").replace(" Generator","")}</a>' for s, t, *_ in PRESETS])
    links_html += '</div>'
    page = page.replace("<!-- Future AdSense / Gumroad slot -->", links_html + "\n    <!-- Future AdSense / Gumroad slot -->")

    with open(f"templates/{slug}.html", "w", encoding="utf-8") as out:
        out.write(page)
    urls.append(f"{BASE_URL}/templates/{slug}.html")

sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    sitemap += f"  <url><loc>{u}</loc></url>\n"
sitemap += "</urlset>\n"

with open("sitemap.xml", "w", encoding="utf-8") as f:
    f.write(sitemap)
print(f"Generated {len(PRESETS)} Keychain & Tag SEO pages.")
