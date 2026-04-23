import re


HEADER_PATTERN = re.compile(r"^\d+$")
SUBHEADER_PATTERN = re.compile(r"^\d+(?:\.\d+)+$")


def group_words_into_lines(words: list[dict], top_tolerance: float = 2.0) -> list[dict]:
    if not words:
        return []

    sorted_words = sorted(words, key=lambda x: (x["top"]))
    lines = []

    current_line = {
        "top": sorted_words[0]["top"],
        "words": [sorted_words[0]]
    }

    for word in sorted_words[1:]:
        if abs(word["top"] - current_line["top"]) <= top_tolerance:
            current_line["words"].append(word)
        else:
            lines.append(current_line)
            current_line = {
                "top": word["top"],
                "words": [word]
            }

    lines.append(current_line)

    result = []
    for line in lines:
        line_words = line["words"]
        text = " ".join(w["text"] for w in line_words).strip()
        max_size = max((w["size"] for w in line_words), default=0.0)

        result.append({
            "text": text,
            "font_size": max_size
        })

    return result


def is_header_line(text: str) -> bool:
    parts = text.strip().split(maxsplit=1)
    if not parts:
        return False
    return bool(HEADER_PATTERN.match(parts[0]))


def is_subheader_line(text: str) -> bool:
    parts = text.strip().split(maxsplit=1)
    if not parts:
        return False
    return bool(SUBHEADER_PATTERN.match(parts[0]))


def parse_pages(pages: list[dict]) -> list[dict]:
    result = []

    for page in pages:
        page_number = page["page_number"]
        lines = group_words_into_lines(page["words"])
        non_empty_lines = [line for line in lines if line["text"]]

        if not non_empty_lines:
            result.append({
                "page_number": page_number,
                "title": "",
                "main_text": ""
            })
            continue

        base_font_size = min((line["font_size"] for line in non_empty_lines if line["font_size"] > 0), default=0.0)

        title = ""
        main_lines = []

        for index, line in enumerate(non_empty_lines):
            text = line["text"]
            font_size = line["font_size"]

            if (
                    index == 0
                    and is_header_line(text)
                    and font_size > base_font_size
            ):
                title = text
                continue

            if is_subheader_line(text):
                main_lines.append("")
                main_lines.append(text)
                continue

            main_lines.append(text)

        main_text = "\n".join(line for line in main_lines).strip()

        result.append({
            "page_number": page_number,
            "title": title,
            "main_text": main_text
        })

    return result