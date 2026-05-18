# MKTickets Event Browser

Full-stack event browser: Python scraper + Flask API + Vue 3 frontend.

## Stack

| Layer    | Tech                              |
|----------|-----------------------------------|
| Scraper  | Python · requests · BeautifulSoup |
| API      | Python · Flask · Flask-CORS       |
| Frontend | Vue 3 · Vite · Pinia · Vue Router |

## Quick start (Windows)

Double-click **start.bat** — it starts everything automatically.

## Manual start

### 1. Backend (Python)
```bash
cd backend
pip install -r requirements.txt
python server.py
# → API running at http://localhost:3000
```

### 2. Frontend (Vue)
```bash
cd frontend
npm install
npm run dev
# → App running at http://localhost:5173
```

### 3. Scrape
Open http://localhost:5173/scrape and click **Run scraper**.

## Features

- **Events grid & list view** — toggle between card grid and compact list
- **Event detail page** — full image, description, venue, related events
- **Category pill filters** — Sports, Concerts, Festivals, Theater etc.
- **Search + city filter + sort** — all reactive, instant
- **Image downloading** — poster images saved locally to `/backend/images/`
- **Live scrape log** — real-time output with color-coded lines
- **CSV export** — download all events as CSV
- **Pinia store** — centralized reactive state
- **Vue Router** — home `/`, event detail `/event/:id`, scraper `/scrape`

## Project structure

```
mktickets/
├── backend/
│   ├── scraper.py        # Python scraper (requests + BeautifulSoup)
│   ├── server.py         # Flask API server
│   ├── requirements.txt
│   ├── events.json       # cached events (created after first scrape)
│   └── images/           # downloaded poster images
├── frontend/
│   ├── src/
│   │   ├── views/
│   │   │   ├── HomeView.vue    # events listing
│   │   │   ├── EventView.vue   # event detail
│   │   │   └── ScrapeView.vue  # scraper control
│   │   ├── components/
│   │   │   ├── AppNav.vue
│   │   │   ├── EventCard.vue
│   │   │   ├── EventRow.vue
│   │   │   ├── FilterBar.vue
│   │   │   ├── CategoryBar.vue
│   │   │   └── StatsBar.vue
│   │   ├── stores/events.js    # Pinia store
│   │   ├── composables/useCategory.js
│   │   └── router/index.js
│   ├── index.html
│   ├── vite.config.js
│   └── package.json
└── start.bat
```
