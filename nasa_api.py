import logging
import urllib.parse
from proxies import API_PROXIES


'''Запрашивает изображения у NASA и парсит их'''


def get_rover_photos(session, rover_name):
    category_map = {"Curiosity": "msl", "Perseverance": "mars2020"}
    category = category_map.get(rover_name)
    if not category:
        return []

    url = f"https://mars.nasa.gov/rss/api/?feed=raw_images&category={category}&feedtype=json&num=40&page=0&order=sol+desc"
    logging.info(f"[{rover_name}] Запрос к NASA Raw Images API...")
    try:
        response = session.get(url, timeout=30)
        response.raise_for_status()
        data = response.json()
    except Exception as e:
        logging.error(f"[{rover_name}] Ошибка API: {e}")
        return []

    photos = data.get("images", [])
    logging.info(f"[{rover_name}] NASA вернула {len(photos)} записей.")
    
    results = []
    for photo in reversed(photos):
        photo_id = photo.get("imageid")
        img_files = photo.get("image_files", {})
        img_url = img_files.get("medium") or img_files.get("small") or photo.get("url")
        if photo_id and img_url:
            results.append((photo_id, img_url))
    return results


def get_library_photos(session, search_query):
    original_url = f"https://images-api.nasa.gov/search?q={search_query}&media_type=image&page_size=20"
    encoded_url = urllib.parse.quote(original_url, safe="")

    data = None
    for i, proxy in enumerate(API_PROXIES, 1):
        logging.info(f"[{search_query}] Запрос к NASA (прокси {i}/{len(API_PROXIES)})...")
        formatted_url = proxy.format(encoded_url)
        try:
            response = session.get(formatted_url, timeout=30)
            response.raise_for_status()
            data = response.json()
            break
        except Exception:
            pass

    if not data:
        logging.error(f"[{search_query}] Все прокси-серверы не сработали.")
        return []

    items = data.get("collection", {}).get("items", [])
    logging.info(f"[{search_query}] Библиотека вернула {len(items)} записей.")
    
    results = []
    for item in reversed(items):
        photo_data = item.get("data", [{}])[0]
        photo_id = photo_data.get("nasa_id", "")
        links = item.get("links", [])
        img_url = links[0].get("href", "") if links else ""
        if photo_id and img_url:
            results.append((photo_id, img_url))
    return results