# Putting bcyds.ca live (GoDaddy DNS)

Hosting: **GitHub Pages** from this repository's `website/` folder (free, HTTPS included). Email and CRM: **Zoho**.

## 1. Turn on GitHub Pages
1. GitHub → this repository → **Settings → Pages** → Source: **GitHub Actions**.
2. Same page → **Custom domain**: `bcyds.ca` → Save. Tick **Enforce HTTPS** once it becomes available (after DNS works, up to a few hours).
3. Recommended: GitHub → your profile **Settings → Pages → Add a domain** → `bcyds.ca`. GitHub shows a `TXT` record to add (name starts with `_github-pages-challenge-`). This stops anyone else from claiming the domain on GitHub.
4. The "Publish website" workflow deploys on every change to `website/`. **It is switched off until launch** (Dec 29, 2026: nothing goes live without the society's go-ahead). At launch, turn it back on: GitHub → this repository → **Actions → Publish website → Enable workflow**, then **Run workflow**.

## 2. GoDaddy: website records
GoDaddy → My Products → **bcyds.ca → DNS**. First delete GoDaddy's default **A record "Parked"** for `@` and any domain forwarding. Then add:

| Type | Name | Value | TTL |
|---|---|---|---|
| A | @ | 185.199.108.153 | 1 hour |
| A | @ | 185.199.109.153 | 1 hour |
| A | @ | 185.199.110.153 | 1 hour |
| A | @ | 185.199.111.153 | 1 hour |
| CNAME | www | `<github-username>.github.io` | 1 hour |
| TXT | `_github-pages-challenge-<github-username>` | value shown by GitHub (step 1.3) | 1 hour |

These are GitHub's published Pages addresses. `www.bcyds.ca` then redirects to `bcyds.ca`.

## 3. GoDaddy: Zoho Mail records
In Zoho Mail **Admin Console → Domains → bcyds.ca**, Zoho shows the exact values; copy them from there. Choose the **Canada data centre** when signing up if you want email stored in Canada; the values then end in `zohocloud.ca` instead of `zoho.com`.

| Type | Name | Value (typical, US data centre) | Priority |
|---|---|---|---|
| TXT | @ | `zoho-verification=…` (from Zoho, to prove you own the domain) | |
| MX | @ | mx.zoho.com | 10 |
| MX | @ | mx2.zoho.com | 20 |
| MX | @ | mx3.zoho.com | 50 |
| TXT | @ | `v=spf1 include:zohomail.com ~all` | |
| TXT | `<selector>._domainkey` | DKIM key from Zoho (Email Authentication → DKIM) | |
| TXT | _dmarc | `v=DMARC1; p=none; rua=mailto:info@bcyds.ca` | |

- Delete GoDaddy's own MX records first, if any.
- Keep **one** SPF record. If another service (for example Zoho CRM campaigns or a newsletter tool) needs sending rights later, add its `include:` to the same record.
- After 2–4 weeks with no problems in the DMARC reports, change `p=none` to `p=quarantine`.
- Create the mailboxes `info@bcyds.ca` (public contact) and `portal@bcyds.ca` (portal emails; needs a plan with SMTP access and an app-specific password).

## 4. Before launch
- [ ] `info@bcyds.ca` receives mail (send a test from a personal account).
- [ ] Photo consents and partner approvals on file (confirmed Dec 2026).
- [ ] Society name approved, or accept the provisional name on the live site.
- [ ] Open https://bcyds.ca on a phone and a computer; share the link once to check the preview image.
