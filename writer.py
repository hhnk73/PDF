from openpyxl import Workbook
from openpyxl.styles import Alignment, Font


def write_to_excel(data: list[dict], output_path: str) -> None:
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "PDF Data"

    sheet.append(["Номер страницы", "Заголовок", "Основной текст"])

    for row in data:
        sheet.append([
            row["page_number"],
            row["title"],
            row["main_text"]
        ])

    sheet.column_dimensions["A"].width = 18
    sheet.column_dimensions["B"].width = 40
    sheet.column_dimensions["C"].width = 110

    for cell in sheet[1]:
        cell.font = Font(bold=True)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

    for row in sheet.iter_rows(min_row=2, max_row=sheet.max_row):
        row[0].alignment = Alignment(horizontal="center", vertical="top")
        row[1].alignment = Alignment(vertical="top", wrap_text=True)
        row[2].alignment = Alignment(vertical="top", wrap_text=True)

    workbook.save(output_path)