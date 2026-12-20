import os
import logging
import urllib.parse
from pathlib import Path
from proxies import IMAGE_PROXIES


''' Загрузка и удаление изображений'''


MAX_IMAGES_PER_FOLDER = 200 # < -- Сколько хранить изображений в папках


def cleanup_old_images(save_dir: Path):
    if not save_dir.exists():
        return

    images = [f for f in save_dir.iterdir() if f.suffix.lower() in ('.jpg', '.jpeg', '.png')]
    if len(images) <= MAX_IMAGES_PER_FOLDER:
        return

    images.sort(key=lambda x: x.stat().st_mtime)
    files_to_delete = len(images) - MAX_IMAGES_PER_FOLDER
    logging.info(f"[{save_dir.name}] Превышен лимит ({MAX_IMAGES_PER_FOLDER}). Удаляем {files_to_delete} старых фото...")

    for i in range(files_to_delete):
        try:
            images[i].unlink()
        except OSError:
            pass


def download_image(session, url, dest_path):
    temp_path = dest_path.with_suffix(".tmp")
    clean_url = url.replace("https://", "").replace("http://", "")
    encoded_url = urllib.parse.quote(url, safe='')

    for proxy in IMAGE_PROXIES:
        if "wsrv.nl" in proxy or "weserv.nl" in proxy:
            formatted_url = proxy.format(clean_url)
        else:
            formatted_url = proxy.format(encoded_url)

        try:
            response = session.get(formatted_url, timeout=(15, 30))
            response.raise_for_status()
            if response.headers.get("Content-Type", "").startswith("image/"):
                with open(temp_path, "wb") as f:
                    f.write(response.content)
                os.replace(temp_path, dest_path)
                return True
        except Exception:
            pass

    if temp_path.exists():
        temp_path.unlink()
    logging.error(f"Все прокси не сработали для: {url}")
    return False