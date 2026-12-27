# Protocol Facility Services website

Static HTML site on Vercel (protocolcommercialcleaning.com). Owner: Brenna Kerrigan.

## Keep the page list PDF current
`docs/site-pages.pdf` lists every page, what it's for, and whether it needs a password.
Whenever a change adds, removes or renames a page, or changes its title, description,
noindex or login protection, run:

    python3 tools/site_pages_pdf.py

then commit the updated PDF with the change and send Brenna the new PDF.

## Employee portal
- /team is protected by middleware.js (per-employee logins stored in Upstash Redis under `pfs:` keys).
- /team-admin is Brenna's page for adding, resetting and removing employees (ADMIN_PASSWORD in Vercel).
- Never put alarm codes, pay rates, SSNs or other private data in the portal pages.
