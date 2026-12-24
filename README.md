# Jashn Moments

A responsive event-planning website for Indian weddings, engagements, birthdays, anniversaries, corporate events and private celebrations. The project includes a React frontend (served from `index.html`) and a FastAPI backend for enquiries, bookings and the protected admin area.

## Included

- Existing visual identity, supplied photography, page layouts and interactions retained.
- Home, about, services, service detail, portfolio, packages, contact, booking, FAQ, terms, privacy and admin views.
- Gallery filters/lightbox, theme toggle, mobile navigation and enquiry forms.
- FastAPI endpoints for enquiries, booking requests, admin login and enquiry management.
- Page-specific title, meta description, Open Graph and Twitter metadata updated on navigation.
- Organization and WebSite structured data without invented address, telephone or social profile information.
- Descriptive image alternative text, semantic main landmark, keyboard skip link and crawler directives.

## Run locally

### Backend (Windows PowerShell)

```powershell
cd backend
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# Set a unique SECRET_KEY and strong ADMIN_PASSWORD in .env
uvicorn app.main:app --reload
```

### Backend (macOS/Linux)

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Set a unique SECRET_KEY and strong ADMIN_PASSWORD in .env
uvicorn app.main:app --reload
```

### Frontend

From the project root, serve the folder (do not open `index.html` using `file://`):

```bash
python -m http.server 5500
```

Open `http://127.0.0.1:5500`. The local frontend uses `http://127.0.0.1:8000/api` by default. In production, the frontend uses same-origin `/api` unless an API URL is explicitly set in browser local storage:

```js
localStorage.setItem('jm_api', 'https://YOUR-BACKEND-DOMAIN/api')
```

## Production deployment

1. Deploy the `backend/` directory as a Python service. Start with `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.
2. Provision PostgreSQL and set `DATABASE_URL` to a `postgresql+psycopg://...` connection string.
3. Set a cryptographically random `SECRET_KEY`, unique strong `ADMIN_PASSWORD`, `ADMIN_USERNAME`, and `FRONTEND_ORIGIN` to the exact production frontend origin(s).
4. Serve `index.html` and `assets/` over HTTPS. Either proxy `/api` to the backend or set `jm_api` to the deployed backend URL.
5. Configure a verified business email, telephone/WhatsApp number and official social profile URLs in the `CONFIG` object in `index.html` before enabling those public links.
6. Test contact and booking submissions end-to-end against the deployed API; confirm admin login, database persistence, backups and error monitoring.
7. Connect the production domain to Google Search Console and Bing Webmaster Tools. Submit a domain-specific XML sitemap once the final canonical domain and public URL structure are fixed.

## Public contact configuration

No phone number, WhatsApp number, email address, street address, map pin, opening hours or social profile URL is invented in this release. Public contact links are shown only when verified values are added to `CONFIG` in `index.html`. The contact and booking forms remain available. Add only details that the business controls and can respond to.

## SEO notes

- The document includes descriptive page titles and meta descriptions; these update when the user navigates between the app's hash-routed views.
- Open Graph and Twitter metadata are updated on client-side navigation.
- Organization and WebSite JSON-LD are included. LocalBusiness schema is intentionally not added because a verified address, phone number and public business location were not supplied.
- This is a single-page React application. Hash-based views do not provide the same crawlability as separate server-rendered URLs. For stronger organic search coverage, the next technical SEO step is pre-rendering or migrating public content views to crawlable routes while retaining the same visual design.
- Add the final domain, canonical URLs, XML sitemap and verified business details after deployment. Do not publish a sitemap containing a placeholder domain.
- Rankings cannot be guaranteed by metadata alone; local SEO, genuine reviews, relevant content, backlinks, page performance and Search Console monitoring also matter.

## API endpoints

- `POST /api/enquiries` — create a contact enquiry
- `POST /api/bookings` — create a booking enquiry
- `POST /api/auth/login` — obtain an admin JWT
- `GET /api/admin/dashboard` — protected dashboard metrics
- `GET /api/admin/enquiries` — protected enquiry list
- `PATCH /api/admin/enquiries/{id}` — protected status update
- `DELETE /api/admin/enquiries/{id}` — protected delete
- `GET /health` — health check

## Before going live

- Rotate all sample secrets in `.env`; never commit a real `.env` file.
- Configure production database, CORS, HTTPS, backups and monitoring.
- Configure a verified public contact channel and official social profiles.
- Have the terms and privacy policy reviewed for the business's actual legal entity, jurisdiction, retention practices, vendor sharing and applicable privacy law.
- Configure transactional email if email notifications are required; SMTP settings are not currently wired to send messages.
- Add rate limiting, spam/bot protection, audit logging and a retention/deletion process before accepting significant public traffic.
- Run accessibility, mobile, browser and real-device checks after deployment.

## Photography and dependencies

All supplied image files are retained unchanged and are referenced locally from `assets/images/`. React and ReactDOM load from the unpkg CDN, so visitors need internet access for those libraries.
