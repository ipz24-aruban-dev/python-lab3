import json
import os
import re
from my_package.google_mod import TransLate, LangDetect, CodeLang

def load_config(config_file="config.json"):
    """Завантажує налаштування з JSON файлу."""
    with open(config_file, 'r', encoding='utf-8') as f:
        return json.load(f)

def read_file(filename):
    """Читає текст з файлу."""
    if not os.path.exists(filename):
        print(f"Файл {filename} не знайдено!")
        return None
    with open(filename, 'r', encoding='utf-8') as f:
        return f.read()

def count_sentences(text):
    """Рахує кількість речень (по крапках, знаках оклику, питання)."""
    sentences = re.split(r'[.!?]+', text)
    # Фільтруємо порожні рядки, які можуть з'явитися в кінці
    return len([s for s in sentences if s.strip()])

def apply_limits(text, limits):
    """Обрізає текст згідно з лімітами."""
    max_chars = limits.get("max_chars", float('inf'))
    max_words = limits.get("max_words", float('inf'))
    max_sentences = limits.get("max_sentences", float('inf'))

    current_text = text

    # Ліміт по символах
    if len(current_text) > max_chars:
        current_text = current_text[:max_chars]

    # Ліміт по словах
    words = current_text.split()
    if len(words) > max_words:
        current_text = " ".join(words[:max_words])

    # Ліміт по реченнях
    sentences = re.split(r'([.!?]+)', current_text)
    # re.split з дужками зберігає розділювачі. Об'єднуємо їх назад.
    reconstructed = []
    sentence_count = 0
    
    # Проста логіка для збирання речень до ліміту
    temp_sentences = re.split(r'[.!?]+', current_text)
    if len(temp_sentences) > max_sentences:
         # Якщо речень більше ніж треба, грубо обрізаємо текст
         count = 0
         end_pos = 0
         for match in re.finditer(r'[.!?]+', current_text):
             count += 1
             if count == max_sentences:
                 end_pos = match.end()
                 break
         if end_pos > 0:
             current_text = current_text[:end_pos]

    return current_text

def main():
    # 1. Завантаження конфігурації
    try:
        config = load_config()
    except Exception as e:
        print(f"Помилка читання config.json: {e}")
        return

    filename = config.get("filename")
    target_lang = config.get("target_lang")
    output_type = config.get("output")
    limits = config.get("limits", {})

    # 2. Читання файлу
    text = read_file(filename)
    if text is None:
        return

    # 3. Статистика
    file_size = os.path.getsize(filename)
    num_chars = len(text)
    num_words = len(text.split())
    num_sentences = count_sentences(text)
    lang_info = LangDetect(text, set="lang")

    print(f"--- Статистика файлу {filename} ---")
    print(f"Розмір файлу: {file_size} байт")
    print(f"Кількість символів: {num_chars}")
    print(f"Кількість слів: {num_words}")
    print(f"Кількість речень: {num_sentences}")
    print(f"Мова тексту: {lang_info}")
    print("-" * 30)

    # 4. Обрізка тексту
    processed_text = apply_limits(text, limits)
    print(f"Текст обрізано до {len(processed_text)} символів згідно з лімітами.")

    # 5. Переклад
    print(f"Переклад на мову: {target_lang}...")
    translated_text = TransLate(processed_text, src=lang_info, dest=target_lang)

    # 6. Вивід
    if output_type == "screen":
        print("\n--- Переклад ---")
        print(translated_text)
    elif output_type == "file":
        base_name = os.path.splitext(filename)[0]
        new_filename = f"{base_name}_{target_lang}.txt"
        try:
            with open(new_filename, 'w', encoding='utf-8') as f:
                f.write(translated_text)
            print(f"Переклад успішно збережено у файл: {new_filename}")
        except Exception as e:
            print(f"Помилка запису у файл: {e}")
    else:
        print("Невідомий тип виводу в конфігурації (має бути 'screen' або 'file').")

if __name__ == "__main__":
    main()