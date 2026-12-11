"""Generate preview sites for each lead in leads.py into the client-sites repo."""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(HERE, "leads.json")))
OUT = os.path.dirname(HERE)
E = html.escape

SERVICES = {
 "boilers": ("Boiler installation", "New and replacement boilers, sized for your home."),
 "servicing": ("Boiler servicing", "Annual servicing to keep your boiler safe and your warranty valid."),
 "repairs": ("Breakdown repairs", "No heating or hot water? We'll find the fault and fix it."),
 "central": ("Central heating", "Radiators, controls and full system upgrades."),
 "plumbing": ("Plumbing", "Leaks, taps, toilets and pipework, big jobs and small."),
 "bathroomsheat": ("Bathrooms", "Bathroom plumbing and full bathroom installations."),
 "careplans": ("Care plans", "Regular servicing and cover so you're not caught out."),
 "electricsmall": ("Electrical work", "Electrical jobs alongside your heating work."),
 "ev": ("EV chargers", "A home charge point fitted on your drive or garage wall."),
 "evbusiness": ("Workplace charging", "Charge points for businesses, car parks and fleets."),
 "solar": ("Solar and batteries", "Panels and battery storage to cut your energy bills."),
 "rewires": ("Rewires", "Full and part rewires, planned around your home."),
 "fuseboards": ("Fuse board upgrades", "Old fuse boxes replaced with a modern consumer unit."),
 "faults": ("Fault finding", "Tripping switches and dead sockets traced and fixed."),
 "lighting": ("Lighting", "Indoor, outdoor and LED lighting, fitted neatly."),
 "eicr": ("Electrical testing", "EICRs and safety certificates for homes and landlords."),
 "commercial": ("Commercial electrical", "Installation and maintenance for businesses."),
 "roofrepairs": ("Roof repairs", "Slipped tiles, leaks and storm damage put right."),
 "newroofs": ("New roofs", "Pitched roofs stripped and replaced."),
 "flatroofs": ("Flat roofing", "Flat roofs for extensions, garages and dormers."),
 "roofline": ("Fascias, soffits and guttering", "Roofline replaced and gutters cleared."),
 "scaffolding": ("Scaffolding", "Scaffolding for roofing and building work."),
 "landscaping": ("Landscaping", "Gardens, fencing and outdoor work."),
 "cladding": ("Cladding", "Wall and roof cladding for homes and commercial buildings."),
 "conservatoryroofs": ("Conservatory roof replacement", "Swap a cold glass or polycarbonate roof for a solid, insulated one."),
 "extensions": ("Extensions", "Single and double storey extensions, start to finish."),
 "renovations": ("Renovations", "Refurbishments and alterations to existing homes."),
 "newbuild": ("New builds", "New homes built to your plans."),
 "structural": ("Structural work", "Knock-throughs, steels and structural alterations."),
 "lofts": ("Loft conversions", "Turn unused loft space into a bedroom or office."),
 "dormers": ("Dormer conversions", "Dormers that add head height and floor space."),
 "design": ("Design and planning", "Help with drawings and plans before work starts."),
 "maintenance": ("Property maintenance", "Repairs and upkeep for homes and landlords."),
 "plumbingsmall": ("Plumbing repairs", "Leaks, taps and small plumbing jobs."),
 "electricalsmall": ("Electrical repairs", "Sockets, lights and small electrical jobs."),
 "decorating": ("Decorating", "Painting and decorating, inside and out."),
 "driveways": ("Driveways", "New driveways laid to last."),
 "insulation": ("Insulation", "Loft, wall and floor insulation to keep heat in."),
 "retrofit": ("Retrofit projects", "Energy upgrades planned and delivered for whole homes."),
 "surveys": ("Energy surveys", "Surveys that show where your home is losing heat."),
 "conservatories": ("Conservatories", "Conservatories and orangeries built and refurbished."),
 "windows": ("Windows", "Energy-efficient windows, made to measure and fitted."),
 "doors": ("Doors", "Front, back and patio doors that look good and lock tight."),
 "aluminium": ("Aluminium glazing", "Slim aluminium windows and bifold doors."),
 "glassroofs": ("Glass roofs", "Glass roofs and lanterns to bring in light."),
 "kitchens": ("Kitchens", "Kitchens designed, supplied and fitted."),
 "bathrooms": ("Bathrooms", "Bathrooms and wet rooms fitted from start to finish."),
 "bedrooms": ("Fitted bedrooms", "Wardrobes and storage built to fit your room."),
 "fitting": ("Fitting only", "Already chosen your kitchen? We'll fit it."),
 "walkinbaths": ("Walk-in baths", "Baths with a door, so there's no climbing over the side."),
 "walkinshowers": ("Walk-in showers", "Level-access showers that are easy and safe to use."),
 "accessible": ("Accessible bathrooms", "Bathrooms adapted for independent living."),
 "mossroof": ("Moss removal", "Moss cleared from roofs safely, without damaging tiles."),
 "roofclean": ("Roof cleaning", "Roofs cleaned and treated to keep moss away."),
 "drivewayclean": ("Driveway cleaning", "Driveways and patios cleaned and re-sanded."),
 "gutters": ("Gutter clearing", "Blocked gutters cleared so water runs away."),
 "patios": ("Patios", "Patios laid in slabs, stone or porcelain."),
 "walls": ("Garden walls", "Brick and stone walls built to last."),
 "drainage": ("Drainage", "Drainage that stops puddles and flooding."),
 "renovationsk": ("Home renovations", "Whole-home renovation work."),
 "lockouts": ("Emergency lockouts", "Locked out? We'll get you back in."),
 "lockchange": ("Lock changes", "Locks changed after a move or lost keys."),
 "upvclocks": ("uPVC door locks", "uPVC locks and mechanisms repaired or replaced."),
 "security": ("Home security", "Upgraded locks and security checks for your home."),
}

THEMES = {
 "heat": dict(font="Manrope:wght@400;600;800", fam="Manrope", bg="#F5F7FA", dark="#0F2E57", accent="#E8A33D", accent_ink="#0B1A2E", line="#DDE3EB", muted="#4B5A6E", radius="12px",
              h1="Heating and plumbing you can rely on in {town}.", sub="Boilers, heating and plumbing for homes and businesses in {town} and the surrounding area."),
 "electric": dict(font="Sora:wght@400;600;800", fam="Sora", bg="#14213D", dark="#14213D", accent="#FFC300", accent_ink="#14213D", line="#2E4372", muted="#4A5568", radius="8px",
              h1="Electrical work in {town}, done properly.", sub="From one socket to a full rewire, for homes and businesses in {town} and nearby."),
 "roof": dict(font="Bricolage+Grotesque:opsz,wght@12..96,400;12..96,600;12..96,800", fam="Bricolage Grotesque", bg="#DCEBF3", dark="#2F3A44", accent="#2F3A44", accent_ink="#FFFFFF", line="#C6D6E0", muted="#4E5C68", radius="999px",
              h1="Roofing in {town} you can stop worrying about.", sub="Repairs, replacements and roofline work across {town} and the surrounding area."),
 "build": dict(font="Barlow+Condensed:wght@600;800&family=Barlow:wght@400;600", fam="Barlow", hfam="Barlow Condensed", bg="#E6E3DD", dark="#22282A", accent="#E8590C", accent_ink="#FFFFFF", line="#CFCAC1", muted="#555D60", radius="4px",
              h1="Building work in {town}, planned and finished properly.", sub="Extensions, renovations and building projects for homes in {town} and nearby."),
 "interiors": dict(font="DM+Serif+Display&family=DM+Sans:wght@400;600;700", fam="DM Sans", hfam="DM Serif Display", bg="#EEF2EC", dark="#3B2F4A", accent="#3B2F4A", accent_ink="#FFFFFF", line="#D5DDD2", muted="#5A5563", radius="10px",
              h1="Better rooms, made to fit your home.", sub="Designed, supplied and fitted for homes in {town} and the surrounding area."),
 "outdoor": dict(font="Outfit:wght@400;600;800", fam="Outfit", bg="#EDEAE3", dark="#1F2A1A", accent="#3F6B2A", accent_ink="#FFFFFF", line="#D8D2C6", muted="#52594C", radius="6px",
              h1="Outside spaces in {town}, looking their best.", sub="Driveways, patios and exterior work for homes in {town} and nearby."),
 "lock": dict(font="Space+Grotesk:wght@400;600;700", fam="Space Grotesk", bg="#1E2328", dark="#1E2328", accent="#0FA3A3", accent_ink="#FFFFFF", line="#38414A", muted="#4B5560", radius="8px",
              h1="Locked out in {town}? Call us.", sub="Locksmith services for homes and businesses in {town} and the surrounding area."),
}

ART = {
 "heat": '<svg class="art" viewBox="0 0 160 200" aria-hidden="true"><path d="M80 6C92 46 140 66 140 126a60 60 0 0 1-120 0c0-34 22-48 30-74 12 18 16 30 16 44 14-22 22-52 14-90z" fill="#2563EB"/><path d="M80 110c10 14 26 22 26 44a26 26 0 0 1-52 0c0-14 10-22 14-36 4 8 8 12 12-8z" fill="#E8A33D"/></svg>',
 "roof": '<svg class="art wide" viewBox="0 0 1200 160" preserveAspectRatio="none" aria-hidden="true"><defs><pattern id="tl" width="40" height="22" patternUnits="userSpaceOnUse"><rect width="40" height="22" fill="#2F3A44"/><path d="M0 22 Q20 8 40 22" fill="#3B4855"/></pattern></defs><path d="M0 160 L600 10 L1200 160 Z" fill="url(#tl)"/><rect x="820" y="40" width="60" height="70" fill="#5B6873"/><rect x="812" y="32" width="76" height="12" fill="#46525D"/></svg>',
 "build": '<svg class="art" viewBox="0 0 240 200" aria-hidden="true"><g stroke="#22282A" stroke-width="2" fill="none"><path d="M20 180h200M40 180V90l80-60 80 60v90"/><path d="M90 180v-50h60v50"/><path d="M60 110h30v25H60zM150 110h30v25h-30z"/></g><g stroke="#E8590C" stroke-width="2" stroke-dasharray="6 6"><path d="M10 30h220M10 60h220"/></g></svg>',
 "interiors": '<svg class="art" viewBox="0 0 200 240" aria-hidden="true"><path d="M20 230V100a80 80 0 0 1 160 0v130z" fill="#3B2F4A"/><path d="M36 214V102a64 64 0 0 1 128 0v112z" fill="#DDE5DA"/><path d="M100 38v176M36 130h128" stroke="#3B2F4A" stroke-width="6"/></svg>',
 "outdoor": '<svg class="art wide" viewBox="0 0 1200 120" preserveAspectRatio="none" aria-hidden="true"><defs><pattern id="pv" width="60" height="30" patternUnits="userSpaceOnUse"><rect width="60" height="30" fill="#BDB5A6"/><rect x="2" y="2" width="56" height="12" fill="#CFC8BA"/><rect x="2" y="16" width="26" height="12" fill="#C6BEAF"/><rect x="32" y="16" width="26" height="12" fill="#D6D0C3"/></pattern></defs><rect width="1200" height="120" fill="url(#pv)"/><rect width="1200" height="10" fill="#3F6B2A"/></svg>',
 "lock": '<svg class="art" viewBox="0 0 160 200" aria-hidden="true"><path d="M40 90V60a40 40 0 0 1 80 0v30" stroke="#0FA3A3" stroke-width="14" fill="none"/><rect x="20" y="88" width="120" height="100" rx="14" fill="#0FA3A3"/><circle cx="80" cy="130" r="12" fill="#1E2328"/><rect x="74" y="136" width="12" height="28" fill="#1E2328"/></svg>',
}

OVR = {
 "2020-solar-pv": ("Solar panels and batteries in Worcestershire, fitted properly.", "Solar PV, battery storage and EV charging for homes and businesses."),
 "mr24hourplumber": ("Plumbers in Worcester, day or night.", "Emergency plumbing, leaks, repairs and drainage across Worcester."),
 "genren-uk": ("Solar, batteries and EV charging in Shropshire.", "Clean energy for homes and businesses, designed and installed properly."),
 "life-quality-bathing": ("Safe, easy bathing in Tamworth and the Midlands.", "Walk-in baths, walk-in showers and accessible bathrooms, with a showroom near Tamworth."),
 "easy2bathe": ("Bathing made easy and safe again.", "Walk-in baths, walk-in showers and accessible bathrooms, fitted across Dudley and the West Midlands."),
 "smart-energy-west-midlands": ("Warmer homes in Brierley Hill, with lower bills.", "Insulation, energy surveys and retrofit work for homes across the West Midlands."),
 "asterisk-maintenance": ("Property maintenance in Birmingham, sorted.", "Repairs, plumbing, electrics and kitchens for homes and landlords across Birmingham."),
 "moss-monster": ("Roofs and driveways in Bilston, clean again.", "Moss removal, roof cleaning and driveway cleaning across Bilston and the Black Country."),
 "cord-ev": ("EV charging, installed properly.", "Home and workplace charge points fitted across Birmingham and beyond."),
 "ensign-conservatory-roofs": ("A conservatory you can use all year.", "Solid, insulated conservatory roof replacements across Redditch and the West Midlands."),
 "alvaston-loft-conversions": ("Loft conversions in Walsall, start to finish.", "Turn unused loft space into a bedroom, office or bathroom."),
 "ace-solar-energy": ("Solar panels in Wolverhampton, designed and fitted properly.", "Solar PV for homes and businesses across Wolverhampton and the West Midlands."),
 "charles-grosvenor": ("Loft conversions and building work in Redditch.", "Lofts, extensions and renovations, planned and finished properly."),
}

# Per-lead variation so previews in the same trade don't look identical.
# Each lead's position within its theme picks a unique mix of these.
ALT = {  # theme: (accents [(accent, ink)], alt font (google spec, body family, heading family or None))
 "heat": ([("#E8A33D","#0B1A2E"),("#C9472A","#FFFFFF"),("#1F7F78","#FFFFFF")], ("Plus+Jakarta+Sans:wght@400;600;800","Plus Jakarta Sans",None)),
 "electric": ([("#FFC300","#14213D"),("#4CC9F0","#14213D"),("#FF7A45","#14213D")], ("Archivo:wght@400;600;800","Archivo",None)),
 "roof": ([("#2F3A44","#FFFFFF"),("#B3412E","#FFFFFF"),("#1F5C7A","#FFFFFF")], ("Rubik:wght@400;600;800","Rubik",None)),
 "build": ([("#E8590C","#FFFFFF"),("#B03A2E","#FFFFFF"),("#D4A017","#22282A")], ("Oswald:wght@500;700&family=Inter:wght@400;600","Inter","Oswald")),
 "interiors": ([("#3B2F4A","#FFFFFF"),("#7A4E2D","#FFFFFF"),("#2E5E4E","#FFFFFF")], ("Fraunces:opsz,wght@9..144,600;9..144,800&family=DM+Sans:wght@400;600;700","DM Sans","Fraunces")),
 "outdoor": ([("#3F6B2A","#FFFFFF"),("#8A5A2B","#FFFFFF"),("#2F5D62","#FFFFFF")], ("Figtree:wght@400;600;800","Figtree",None)),
 "lock": ([("#0FA3A3","#FFFFFF"),("#E0B83E","#1E2328"),("#E5484D","#FFFFFF")], ("Chivo:wght@400;600;800","Chivo",None)),
}
H1ALT = {
 "heat": ["Heating and plumbing you can rely on in {town}.", "Warm homes and working boilers across {town}.", "Boilers, heating and plumbing in {town}, sorted."],
 "electric": ["Electrical work in {town}, done properly.", "Safe, tidy electrical work across {town}.", "Electricians for homes and businesses in {town}."],
 "roof": ["Roofing in {town} you can stop worrying about.", "A sound roof over your head in {town}.", "Roof repairs and replacements across {town}."],
 "build": ["Building work in {town}, planned and finished properly.", "Extensions and renovations across {town}.", "Building projects in {town}, from plans to finish."],
 "interiors": ["Better rooms, made to fit your home.", "Rooms you'll love using, fitted properly.", "Designed around your home, fitted with care."],
 "outdoor": ["Outside spaces in {town}, looking their best.", "Driveways and patios across {town}, done right.", "Make the outside of your home in {town} look new."],
 "lock": ["Locked out in {town}? Call us."],
}
COPY = {
 "svc_h": ["What we do", "Our services", "How we can help", "Services"],
 "svc_p": ["Get in touch with what you need and we'll talk you through the options.",
           "Here's the work we take on. Not sure if your job fits? Just ask.",
           "Tell us about the job and we'll let you know how we can help.",
           "A quick look at the work we do. Ask if you don't see your job listed."],
 "con_h": ["Get in touch", "Talk to us", "Ask us about your job", "Contact us"],
}

def variant(b):
    same = [x["slug"] for x in L if x["t"] == b["t"]]
    i = same.index(b["slug"])
    return dict(h1=(i // 3) % 3, layout=i % 3, accent=(i % 9) // 3, font=(i // 9) % 2, svc=(i + 1) % 3, copy=i % 4, pill=(i // 2) % 2)

def tel(p):
    d = re.sub(r"\D", "", p)
    return "+44" + d[1:] if d.startswith("0") else "+" + d

def services_html(keys, theme):
    items = [SERVICES[k] for k in keys]
    if theme == "electric":
        return "".join(f'<div class="svc"><span class="brk"></span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in items)
    return "".join(f'<div class="svc"><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in items)

def page(b):
    th = dict(THEMES[b["t"]])
    v = variant(b)
    acc, alt = ALT[b["t"]]
    th["accent"], th["accent_ink"] = acc[v["accent"]]
    if v["font"]:
        th["font"], th["fam"] = alt[0], alt[1]
        if alt[2]: th["hfam"] = alt[2]
        else: th.pop("hfam", None)
    town = b["town"]
    t0 = town.split(",")[0]
    opts = H1ALT[b["t"]]
    h1 = opts[v["h1"] % len(opts)].format(town=t0)
    sub = th["sub"].format(town=t0)
    if "windows" in b["s"] and b["t"] == "interiors":
        h1 = f"Windows and doors in {t0}, made to measure."
        sub = f"Windows, doors and home improvements, supplied and fitted across {t0} and nearby."
    h1, sub = OVR.get(b["slug"], (h1, sub))
    hfam = th.get("hfam", th["fam"])
    phone, email = b["phone"], b["email"]
    dark_hero = b["t"] in ("electric", "lock")
    hero_fg = "#FFFFFF" if dark_hero else th["dark"]
    hero_sub = "#C9D5EA" if dark_hero else th["muted"]
    art = ART.get(b["t"], "")
    wide = 'class="art wide"' in art
    hero_art = "" if wide else art
    hero_bottom = art if wide else ""
    if b["t"] == "electric":
        hero_art = '<div class="cu" aria-hidden="true">' + "".join(f'<div class="bk"><span></span>{E(SERVICES[k][0])}</div>' for k in b["s"][:6]) + "</div>"
    co = f", company no. {b['co']}" if b.get("co") else ""
    jsonld = json.dumps({"@context": "https://schema.org", "@type": "LocalBusiness", "name": b["legal"], "telephone": tel(phone), "email": email,
                         "areaServed": town, "address": {"@type": "PostalAddress", "addressLocality": town, "addressCountry": "GB"}})
    mail = f"mailto:{email}?subject=Enquiry"
    css = []
    if v["layout"] == 1 and not wide:
        css.append(".hero .wrap{grid-template-columns:minmax(0,.7fr) minmax(0,1.3fr)}.hero .wrap>.art,.hero .wrap>.cu{order:-1}")
    elif v["layout"] in (1, 2):
        css.append(".hero .wrap{grid-template-columns:minmax(0,1fr);text-align:center;justify-items:center}.hero p{margin-left:auto;margin-right:auto}.hero h1{max-width:20ch;margin-left:auto;margin-right:auto}.hero .wrap>.art{max-width:150px;order:-1}.hero .wrap>.cu{order:-1;width:100%;max-width:520px}.btn{margin:0 .3rem .6rem}")
    if v["svc"] == 1:
        css.append(".svc{background:#F7F8FA;border-radius:var(--r);padding:1.2rem 1.3rem;border-left:4px solid var(--accent)}.svc h3{border-top:0;padding-top:0}")
    elif v["svc"] == 2:
        css.append(".grid{gap:0 2.5rem}.svc{border-bottom:1px solid #E3E6EA;padding:1.1rem 0}.svc h3{border-top:0;padding-top:0;display:flex;gap:.6rem;align-items:baseline}.svc h3::before{content:'';flex:none;width:.7rem;height:.7rem;border-radius:50%;background:var(--accent);transform:translateY(-.1rem)}")
    if v["pill"]:
        css.append(".btn,.top-call,.callbar a{border-radius:999px}.callbar a{border-radius:0}")
    extra_css = "".join(css)
    svc_h, svc_p, con_h = COPY["svc_h"][v["copy"]], COPY["svc_p"][v["copy"]], COPY["con_h"][v["copy"]]
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{E(b['name'])} | {E(town)}</title>
<meta name="description" content="{E(b['name'])}: {E(sub)}">
<meta property="og:title" content="{E(b['name'])}">
<meta property="og:description" content="{E(sub)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family={th['font']}&display=swap" rel="stylesheet">
<script type="application/ld+json">{jsonld}</script>
<style>
:root{{--bg:{th['bg']};--dark:{th['dark']};--accent:{th['accent']};--accent-ink:{th['accent_ink']};--line:{th['line']};--muted:{th['muted']};--r:{th['radius']}}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:"{th['fam']}",system-ui,sans-serif;color:#141A22;background:#fff;line-height:1.6;font-size:1.0625rem}}
a{{color:inherit}}
:focus-visible{{outline:3px solid var(--accent);outline-offset:3px}}
.wrap{{max-width:1100px;margin:0 auto;padding:0 1.5rem}}
h1,h2,h3{{font-family:"{hfam}","{th['fam']}",system-ui,sans-serif}}
.top{{background:var(--bg);color:{hero_fg}}}
.top .wrap{{display:flex;justify-content:space-between;align-items:center;padding-top:1.1rem;padding-bottom:1.1rem;gap:1rem}}
.brand{{font-weight:800;text-decoration:none;font-size:1.15rem;line-height:1.2}}
.top-call{{font-weight:700;text-decoration:none;white-space:nowrap;background:var(--accent);color:var(--accent-ink);padding:.55rem 1rem;border-radius:var(--r)}}
.hero{{background:var(--bg);color:{hero_fg};padding:3rem 0 {'0' if hero_bottom else '4rem'}}}
.hero .wrap{{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:3rem;align-items:center}}
.hero h1{{font-size:clamp(2.2rem,5.6vw,4.2rem);line-height:1.04;margin:0 0 1.1rem;letter-spacing:-.02em;font-weight:800}}
.hero p{{font-size:1.18rem;color:{hero_sub};max-width:32rem;margin:0 0 1.8rem}}
.btn{{display:inline-block;font-weight:700;text-decoration:none;padding:.9rem 1.4rem;border-radius:var(--r);margin:0 .5rem .6rem 0}}
.btn-main{{background:var(--accent);color:var(--accent-ink)}}
.btn-alt{{border:2px solid currentColor}}
.art{{width:100%;max-width:240px;justify-self:center;display:block}}
.art.wide{{max-width:none;height:auto;margin-top:2.5rem}}
.cu{{display:grid;grid-template-columns:repeat(3,1fr);gap:.55rem;background:#E9ECF1;padding:.8rem;border-radius:12px}}
.bk{{background:#fff;border-radius:6px;padding:.7rem .4rem;text-align:center;font-size:.78rem;font-weight:600;color:#14213D;line-height:1.25;display:flex;flex-direction:column;align-items:center;gap:.45rem}}
.bk span{{width:20px;height:30px;border-radius:4px;background:#14213D;box-shadow:inset 0 10px 0 2px #FFC300}}
section{{padding:4.5rem 0}}
h2{{font-size:clamp(1.8rem,3.6vw,2.6rem);line-height:1.1;margin:0 0 1rem;color:var(--dark);letter-spacing:-.01em}}
.lead{{color:var(--muted);max-width:40rem;margin:0 0 2.5rem}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:2rem 2.5rem}}
.svc h3{{margin:0 0 .3rem;font-size:1.2rem;padding-top:.9rem;border-top:3px solid var(--accent);color:var(--dark)}}
.svc p{{margin:0;color:var(--muted)}}
.band{{background:#F6F6F4}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:2rem}}
.ph{{border:2px dashed #B7791F;background:#FFFBEB;border-radius:10px;padding:1.4rem;color:#744210}}
.ph b{{display:block;margin-bottom:.25rem}}
.contact{{background:var(--dark);color:#fff}}
.contact h2{{color:#fff}}
.contact .lead{{color:#D3D9E0}}
.contact dt{{color:#AEB8C4;font-size:.95rem;margin-top:1rem}}
.contact dd{{margin:0;font-weight:700;font-size:1.3rem;overflow-wrap:anywhere}}
.contact dd a{{text-decoration:none}}
footer{{background:#0E1218;color:#99A3AF;font-size:.88rem;padding:1.5rem 0 5rem}}
.pv{{background:#FFF3CD;color:#5C4500;font-size:.85rem;text-align:center;padding:.45rem 1rem}}
.callbar{{display:none}}
{extra_css}
@media (max-width:820px){{
 .hero .wrap,.two{{grid-template-columns:1fr}}
 .art{{max-width:150px;justify-self:start}}
 .cu{{max-width:340px}}
 .top-call{{display:none}}
 .callbar{{display:flex;position:fixed;bottom:0;left:0;right:0;z-index:10}}
 .callbar a{{flex:1;padding:1rem;text-align:center;font-weight:700;text-decoration:none;background:var(--accent);color:var(--accent-ink)}}
 .callbar a+a{{background:#0E1218;color:#fff}}
}}
</style>
</head>
<body>
<div class="pv">Preview design made for {E(b['name'])} by Forgewell Digital. This is not {E(b['name'])}'s official website.</div>
<header class="top"><div class="wrap">
 <a class="brand" href="#">{E(b['name'])}</a>
 <a class="top-call" href="tel:{tel(phone)}">{E(phone)}</a>
</div></header>
<section class="hero"><div class="wrap">
 <div>
  <h1>{E(h1)}</h1>
  <p>{E(sub)}</p>
  <a class="btn btn-main" href="tel:{tel(phone)}">Call {E(phone)}</a>
  <a class="btn btn-alt" href="{mail}">Email us</a>
 </div>
 {hero_art}
</div>{hero_bottom}</section>
<section id="services"><div class="wrap">
 <h2>{E(svc_h)}</h2>
 <p class="lead">{E(svc_p)}</p>
 <div class="grid">{services_html(b['s'], b['t'])}</div>
</div></section>
<section class="band"><div class="wrap two">
 <!-- PLACEHOLDER: real reviews -->
 <div class="ph"><b>PLACEHOLDER: customer reviews</b>Your best real reviews go here, so visitors see them straight away.</div>
 <!-- PLACEHOLDER: accreditations -->
 <div class="ph"><b>PLACEHOLDER: accreditations and insurance</b>Your trade memberships, registrations and insurance details go here.</div>
</div><div class="wrap" style="margin-top:2rem">
 <!-- PLACEHOLDER: photos -->
 <div class="ph"><b>PLACEHOLDER: photos of your work</b>A few photos of recent jobs go here.</div>
</div></section>
<section class="contact" id="contact"><div class="wrap two">
 <div><h2>{E(con_h)}</h2><p class="lead">Tell us what you need and where you are, and we'll get back to you.</p></div>
 <dl>
  <dt>Phone</dt><dd><a href="tel:{tel(phone)}">{E(phone)}</a></dd>
  <dt>Email</dt><dd><a href="mailto:{email}">{E(email)}</a></dd>
  <dt>Area</dt><dd style="font-weight:400">{E(town)} and surrounding areas</dd>
 </dl>
</div></section>
<footer><div class="wrap">{E(b['legal'])}{co}. Preview site, not yet published.</div></footer>
<nav class="callbar" aria-label="Quick contact"><a href="tel:{tel(phone)}">Call</a><a href="{mail}">Email</a></nav>
</body>
</html>
"""

def brief(b):
    return f"""# {b['legal']}
Status: preview
Created: 2026-12-07
Contact: {b['phone']} / {b['email']}
Preview: https://forgewell.uk/{b['slug']}/

## Description (as given)
Lead from Which? Trusted Traders / own website audit. {'No website found; Which? listing shows a free email address.' if b.get('nosite') else 'Current site issues: ' + b.get('flaw','')}

## Placeholders to replace
- Customer reviews
- Accreditations and insurance
- Photos of work
- Services are inferred from the trade listing: confirm with the business

## Notes
No reviews, accreditations or prices invented.
"""

if __name__ == "__main__":
    assert len(L) == len({b["slug"] for b in L})
    only = set(sys.argv[1:])  # optional: slugs to build; default all
    for b in L:
        if only and b["slug"] not in only:
            continue
        assert all(k in SERVICES for k in b["s"]), b["slug"]
        d = os.path.join(OUT, b["slug"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(page(b))
        open(os.path.join(d, "brief.md"), "w").write(brief(b))
    print("built", len(only) if only else len(L), "sites")
