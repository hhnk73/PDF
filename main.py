from config import INPUT_PDF, OUTPUT_XLSX
from reader import extract_pages_with_format
from parser import parse_pages
from writer import write_to_excel


def main():
    pages = extract_pages_with_format(INPUT_PDF)

    if not pages:
        print("PDF пустой или данные не найдены.")
        return

    parsed_data = parse_pages(pages)

    if not parsed_data:
        print("Не удалось подготовить данные для Excel.")
        return

    write_to_excel(parsed_data, OUTPUT_XLSX)
    print(f"Готово. Excel файл сохранён: {OUTPUT_XLSX}")


if __name__ == "__main__":
    main()