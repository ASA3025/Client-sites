# Client sites

Preview websites for local businesses, served free with GitHub Pages.

Each business gets its own folder:

```
<business-slug>/
  index.html   the website (one self-contained page)
  brief.md     the business description, status and notes
```

Preview URL: `https://asa3025.github.io/Client-sites/<business-slug>/`

## Workflow

1. **Brief.** Describe the business to Claude: name, trade, town, services, phone, email, hours, anything they're known for, and links to their Facebook, Google listing or old site.
2. **Build.** Claude writes `brief.md` and `index.html`, commits, and pushes. The preview goes live in about a minute.
3. **Pitch.** Send the business the preview link along with the short message Claude drafts.
4. **Status.** Update `Status` in `brief.md`: `preview` → `sent` → `approved` / `declined`.
5. **Go live.** When a business says yes:
   - Swap any placeholder content (marked `PLACEHOLDER`) for their real photos, reviews and details.
   - Remove the `noindex` meta tag so Google can list the site.
   - Move the site to its own repo (GitHub Pages allows one custom domain per repo), add a `CNAME` file with their domain, and point their DNS at GitHub Pages.

## Rules

- Previews stay out of search engines: `robots.txt` blocks crawling and every preview page carries `noindex`.
- Never invent reviews, testimonials, awards or accreditations. Use clearly marked placeholders until the business supplies real ones.
- Only use photos the business owns or free-licence stock (Unsplash or Pexels). Don't use images taken from their competitors.

## One-time setup

Settings → Pages → Source: **Deploy from a branch**, Branch: **main**, folder **/ (root)**.
