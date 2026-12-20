import time
import logging
import requests
from config import STATIC_DIR
from utils import cleanup_old_images, download_image
from nasa_api import get_rover_photos, get_library_photos

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(message)s")


def process_images(session, folder_name, image_data_list):
    save_dir = STATIC_DIR / folder_name
    save_dir.mkdir(parents=True, exist_ok=True)

    new_photos_count = 0
    for photo_id, img_url in image_data_list:
        filename = f"{folder_name}_{photo_id}.jpg"
        dest_path = save_dir / filename

        if not dest_path.exists():
            logging.info(f"[{folder_name}] Скачиваем новое фото {filename}...")
            if download_image(session, img_url, dest_path):
                new_photos_count += 1
                time.sleep(1)

    logging.info(f"[{folder_name}] Успешно скачано новых фото: {new_photos_count}")
    cleanup_old_images(save_dir)


def get_images_Rover():
    logging.info("Фоновый загрузчик фото запущен.")
    with requests.Session() as session:
        session.headers.update(
            {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            }
        )
        while True:
            try:
                process_images(
                    session, "Curiosity", get_rover_photos(session, "Curiosity")
                )
                process_images(
                    session, "Perseverance", get_rover_photos(session, "Perseverance")
                )

                process_images(
                    session, "DeepSpace", get_library_photos(session, "hubble")
                )
                process_images(
                    session, "SolarSystem", get_library_photos(session, "saturn")
                )

                logging.info("Цикл обновления завершен. Спим 4 часа...")
                time.sleep(14400)
            except Exception as e:
                logging.error(f"Критическая ошибка в цикле загрузки: {e}")
                time.sleep(300)
