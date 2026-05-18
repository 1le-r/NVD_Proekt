import requests
from bs4 import BeautifulSoup
import json
import os
import re
import time
from urllib.parse import urljoin, urlparse, unquote
from pathlib import Path

BASE_URL = "https://mktickets.mk"
LISTING_PAGES = [
    "/en/all-events/",
    "/en/",
    "/en/category/event-en/",
]

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Cache-Control": "no-cache",
}

IMG_HEADERS = {
    "User-Agent": HEADERS["User-Agent"],
    "Accept": "image/webp,image/apng,image/*,*/*;q=0.8",
    "Referer": "https://mktickets.mk/",
}

CITIES = [
    "Skopje", "Ohrid", "Bitola", "Strumica", "Tetovo",
    "Stip", "Kumanovo", "Veles", "Gostivar", "Kavadarci",
    "Struga", "Gevgelija", "Debar",
]

session = requests.Session()
session.headers.update(HEADERS)


# ─── helpers ──────────────────────────────────────────────────────────────────

def fetch(url: str, retries=3) -> requests.Response | None:
    for attempt in range(retries):
        try:
            r = session.get(url, timeout=15, allow_redirects=True)
            if r.status_code == 200:
                return r
        except Exception as e:
            if attempt == retries - 1:
                return None
        time.sleep(0.5)
    return None


def make_filename(image_url: str, slug: str) -> str:
    parsed = urlparse(image_url)
    basename = os.path.basename(parsed.path)
    safe_slug = re.sub(r"[^a-z0-9-]", "-", slug.lower())[:40]
    return f"{safe_slug}_{basename}"


def download_image(image_url: str, dest: Path, log) -> bool:
    try:
        r = session.get(image_url, headers=IMG_HEADERS, timeout=20, stream=True)
        if r.status_code != 200:
            return False
        ct = r.headers.get("content-type", "")
        if "image" not in ct and "octet" not in ct:
            return False
        with open(dest, "wb") as f:
            for chunk in r.iter_content(8192):
                f.write(chunk)
        return True
    except Exception as e:
        log(f"  Image download error: {e}")
        return False


# ─── parsing ──────────────────────────────────────────────────────────────────

def extract_event_links(html: str) -> set:
    links = set()
    soup = BeautifulSoup(html, "lxml")
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if "/en/event-en/" in href:
            full = href if href.startswith("http") else urljoin(BASE_URL, href)
            full = full.rstrip("/") + "/"
            links.add(full)
    return links


def extract_pagination_links(html: str, base: str) -> list:
    links = []
    soup = BeautifulSoup(html, "lxml")
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if re.search(r"/page/\d+", href):
            full = href if href.startswith("http") else urljoin(base, href)
            if full not in links:
                links.append(full)
    return links


def parse_event(html: str, url: str) -> dict | None:
    soup = BeautifulSoup(html, "lxml")

    # Title
    title = ""
    h1 = soup.find("h1")
    if h1:
        title = h1.get_text(strip=True)
    if not title:
        og = soup.find("meta", property="og:title")
        if og:
            title = re.sub(r"\s*[-|]\s*MKTickets.*", "", og.get("content", ""), flags=re.I).strip()
    if not title:
        return None

    # Image — target wp-content/uploads
    image_url = ""
    og_img = soup.find("meta", property="og:image")
    if og_img and og_img.get("content"):
        image_url = og_img["content"].strip()

    # If not a wp-content URL, scan all img tags
    if not image_url or "/wp-content/uploads/" not in image_url:
        wp_re = re.compile(
            r"https?://mktickets\.mk/wp-content/uploads/[\w/.\-_%]+\.(?:jpg|jpeg|png|webp|gif)",
            re.I,
        )
        all_wp = wp_re.findall(html)
        # prefer full-size (no -NNNxNNN suffix)
        full_size = [u for u in all_wp if not re.search(r"-\d+x\d+\.\w+$", u, re.I)]
        if full_size:
            image_url = full_size[0]
        elif all_wp:
            image_url = all_wp[0]

    # Description
    description = ""
    og_desc = soup.find("meta", property="og:description")
    if og_desc:
        description = og_desc.get("content", "").strip()

    # Date — JSON-LD first
    date = ""
    venue = ""
    city = ""
    for script in soup.find_all("script", type="application/ld+json"):
        try:
            data = json.loads(script.string or "")
            items = data if isinstance(data, list) else [data]
            for item in items:
                if not date and item.get("startDate"):
                    date = item["startDate"][:10]
                loc = item.get("location") or item.get("place")
                if loc and not venue:
                    venue = loc.get("name", "")
                    addr = loc.get("address", {})
                    city = addr.get("addressLocality") or addr.get("addressRegion", "")
        except Exception:
            pass

    # Date fallback — scan raw text
    if not date:
        for pat in [
            r"\b(\d{2}-\d{2}-\d{4})\b",
            r"\b(\d{2}\.\d{2}\.\d{4})\b",
            r"\b(\d{4}-\d{2}-\d{2})\b",
        ]:
            m = re.search(pat, html)
            if m:
                date = m.group(1)
                break

    # City fallback
    if not city:
        for c in CITIES:
            if c in html:
                city = c
                break

    # Category
    url_l = url.lower()
    text_l = html.lower()
    if "sport" in url_l or "basketball" in text_l or "handball" in text_l or "football" in text_l:
        category = "Sports"
    elif "opera" in url_l or "ballet" in url_l:
        category = "Opera / Ballet"
    elif "theater" in url_l or "theatre" in url_l or "theatre" in text_l:
        category = "Theater"
    elif "festival" in url_l or "festival" in text_l:
        category = "Festival"
    elif "comedy" in url_l or "stand-up" in text_l:
        category = "Comedy"
    elif "concert" in text_l or "live music" in text_l:
        category = "Concert / Music"
    else:
        category = "Event"

    # Price
    price = ""
    m = re.search(r"([\d\s.,]+)\s*(MKD|ден|denar)", html, re.I)
    if m:
        price = m.group(1).strip() + " " + m.group(2)

    return {
        "url": url,
        "title": title,
        "date": date,
        "venue": venue,
        "city": city,
        "category": category,
        "description": description,
        "imageUrl": image_url,
        "localImage": "",
        "price": price,
    }


# ─── main ─────────────────────────────────────────────────────────────────────

def scrape(log=print, base_dir: str = "."):
    images_dir = Path(base_dir) / "images"
    images_dir.mkdir(parents=True, exist_ok=True)

    log("🎟️  MKTickets scraper starting...")
    log(f"📁 Saving images to: {images_dir.resolve()}")

    # Step 1: collect event URLs
    all_urls: set = set()
    for page in LISTING_PAGES:
        url = BASE_URL + page
        log(f"Fetching listing: {url}")
        r = fetch(url)
        if not r:
            log(f"  → failed")
            continue
        log(f"  → {r.status_code} ({len(r.text)} bytes)")
        links = extract_event_links(r.text)
        all_urls.update(links)
        log(f"  → {len(links)} event links")

        for p_url in extract_pagination_links(r.text, url)[:15]:
            time.sleep(0.4)
            pr = fetch(p_url)
            if pr:
                pl = extract_event_links(pr.text)
                all_urls.update(pl)
                log(f"  Paginated {p_url} → {len(pl)} more")
        time.sleep(0.8)

    log(f"📋 Total unique events: {len(all_urls)}")

    # Step 2: scrape each event + download image
    events = []
    url_list = sorted(all_urls)

    for i, url in enumerate(url_list, 1):
        slug = url.rstrip("/").split("/")[-1] or f"event-{i}"
        tag = f"[{i}/{len(url_list)}]"

        r = fetch(url)
        if not r:
            log(f"{tag} failed: {url}")
            continue

        ev = parse_event(r.text, url)
        if not ev:
            log(f"{tag} (no title) {slug}")
            continue

        # Download image
        if ev["imageUrl"]:
            filename = make_filename(ev["imageUrl"], slug)
            dest = images_dir / filename
            if dest.exists():
                ev["localImage"] = f"/images/{filename}"
                log(f"{tag} ✓ {ev['title'][:52]} [cached]")
            else:
                ok = download_image(ev["imageUrl"], dest, log)
                if ok:
                    ev["localImage"] = f"/images/{filename}"
                    log(f"{tag} ✓ {ev['title'][:52]} [img ✓]")
                else:
                    log(f"{tag} ✓ {ev['title'][:52]} [img ✗]")
        else:
            log(f"{tag} ✓ {ev['title'][:52]} [no img]")

        events.append(ev)
        time.sleep(0.5)

    log(f"✅ Done — {len(events)} events scraped")
    return events


if __name__ == "__main__":
    events = scrape()
    out = Path(__file__).parent / "events.json"
    out.write_text(json.dumps(events, ensure_ascii=False, indent=2))
    print(f"💾 Saved {len(events)} events to {out}")
