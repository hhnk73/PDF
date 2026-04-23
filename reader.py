import pdfplumber


def extract_pages_with_format(pdf_path: str) -> list[dict]:
    pages = []

    with pdfplumber.open(pdf_path) as pdf:
        for page_number, page in enumerate(pdf.pages, start=1):
            words = page.extract_words(
                extra_attrs=["size"],
                use_text_flow=True,
                keep_blank_chars=False
            )

            normalized_words = []
            for word in words:
                normalized_words.append({
                    "text": word["text"].strip(),
                    "size": float(word["size"]) if word.get("size") else 0.0,
                    "top": round(float(word["top"]), 1)
                })

            pages.append({
                "page_number": page_number,
                "words": normalized_words
            })

    return pages