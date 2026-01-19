import re
from docx import Document
import os
import asyncio
from database.db import DataBase
from database.models import Apartment

db = DataBase()


def extract_between(text, start, end_marker=None):
    start_idx = text.find(start)
    if start_idx == -1:
        return None
    start_idx += len(start)
    if end_marker:
        end_idx = text.find(end_marker, start_idx)
        if end_idx == -1:
            # если \n не найден, берём до конца текста
            return text[start_idx:].strip()
        return text[start_idx:end_idx].strip()
    else:
        return text[start_idx:].strip()


def parse_price(price_str: str | None) -> float | None:
    """
    Убирает 'р', 'руб', пробелы и возвращает float.
    Примеры:
        '2 390р' → 2390.0
        '1,990 руб.' → 1990.0
    """
    if not price_str:
        return None
    # убираем все кроме цифр и точки/запятой
    cleaned = re.sub(r"[^\d,\.]", "", price_str)
    cleaned = cleaned.replace(",", ".")
    try:
        return float(cleaned)
    except ValueError:
        return None


async def parse_apartments(base_path: str):
    for folder in os.listdir(base_path):
        folder_path = os.path.join(base_path, folder)
        if not os.path.isdir(folder_path):
            continue

        short_name = folder.split(" ")[-1]
        possible_paths = [
            os.path.join(folder_path, f"{short_name}.docx"),
            os.path.join(folder_path, f"{folder}.docx"),
        ]

        docx_path = next((p for p in possible_paths if os.path.exists(p)), None)
        if not docx_path:
            print(f"Файл не найден в: {folder_path}")
            continue

        doc = Document(docx_path)
        text = "\n".join(p.text.strip() for p in doc.paragraphs if p.text.strip())

        price_str = extract_between(text, "Цена суток:", "\n")
        price = parse_price(price_str)

        district = extract_between(text, "Район:", "\n")
        link_realty = extract_between(text, "Ссылка рилти:", "\n")
        link_avito = extract_between(text, "Ссылка авито:", None)

        print(f"{short_name} — обновление данных (цена={price})")
        try:
            await db.update_db(
                Apartment,
                filters={"title": short_name},
                update_data={
                    "district": district,
                    "price_per_day": price,  # теперь float
                    "url_realty": link_realty,
                    "url_avito": link_avito,
                },
            )
            print(f"✅ Добавлено: {folder}")
        except Exception as e:
            print(f"❌ Ошибка при обновлении {folder}: {e}")


if __name__ == "__main__":
    base_path = r"C:\Users\developer\Downloads\Апартаменты KA_Home"
    asyncio.run(parse_apartments(base_path))
