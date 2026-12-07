# Preview site builder

`build.py` turns entries in `leads.json` into preview sites at `/<slug>/index.html` (plus `brief.md`).

```
python3 _tools/build.py               # rebuild every site
python3 _tools/build.py slug-a slug-b # build only these
```

## Adding a lead

Append an object to `leads.json`:

| Field | Meaning |
|---|---|
| `slug` | lowercase-hyphenated name, unique, becomes the URL path |
| `name` | short display name |
| `legal` | full registered name (shown in footer) |
| `co` | Companies House number, or `""` |
| `phone` | as it should display, e.g. `"01902 475007"` |
| `email` | public business email |
| `town` | town or `"Area, Town"`; first part is used in headlines |
| `t` | theme: `heat`, `electric`, `roof`, `build`, `interiors`, `outdoor`, `lock` |
| `s` | 3-6 service keys from `SERVICES` in `build.py` |
| `flaw` | one or two sentences on real, checked problems with their current site (omit when `nosite`) |
| `nosite` | `true` if no website was found |

Theme guide: heating/plumbing/gas = `heat`; electricians/EV/solar = `electric`; roofing/cladding/conservatory roofs = `roof`; builders/lofts/extensions/maintenance/insulation = `build`; kitchens/bathrooms/windows/doors = `interiors`; driveways/paving/cleaning/landscaping = `outdoor`; locksmiths = `lock`.

Headline overrides for unusual businesses go in `OVR` in `build.py`.

## Rules

- Never invent reviews, accreditations, prices or years in business. Placeholders cover those.
- Flaws must be things actually seen on the business's site.
- Previews are `noindex`; `robots.txt` blocks crawlers.
