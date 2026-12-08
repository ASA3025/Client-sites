# Client onboarding: personalised details form

When a business says yes, Arun tells Claude "<business> said yes". Claude then:

1. Reads `<slug>/brief.md` and the `PLACEHOLDER` comments in `<slug>/index.html`.
2. Builds a Tally form just for that business (workspace "My workspace"), titled
   "<Business>: your website details", asking ONLY for what the site is missing:
   - every placeholder on their preview (reviews, accreditations, photos, phone/email...)
   - confirmation of anything we guessed (services, hours, areas covered)
   - their logo and domain (if they have one)
   Optional questions stay optional; phone defaults to GB; photo upload allows many files.
   Thank-you page: "Arun will update your website and send you the new version to check."
3. Publishes it and gives Arun the link to send.
4. Notes the form link in `<slug>/brief.md` under "Onboarding form".

When the answers come in, Claude reads the submissions with Tally's fetch_submissions,
fills the placeholders, removes the preview banner, and builds the full 5-6 page site.
Never invent reviews, accreditations or prices: if they didn't give it, leave it off.

## Forms so far
- sandhu-costsaver: https://tally.so/r/Nq6BVG (form Nq6BVG)
