"""Shared content used by both document writers and by the text comparison."""
from __future__ import annotations

import re
from collections import Counter

PLACEHOLDERS = (
    "candidate name", "replace with", "lorem ipsum", "todo", "[[", "]]",
    "target positioning line", "skill 1", "role title", "tt.mm.jjjj", "[firmenname]", "[vorname]",
)


def contact_text(item):
    url = (item.get("url") or "").strip()
    if url.lower().startswith("mailto:"):
        return url.split(":", 1)[1].split("?", 1)[0].strip() or item["text"]
    return item["text"].strip()


def letter_details(data):
    cover = data["cover_letter"]
    identity = data["role"]["identity"]
    german = data["document_settings"].get("language", "en").lower().startswith("de")
    subject = cover.get("subject") or ("Bewerbung als " if german else "Re: ") + identity["title"]
    recipient = (cover.get("recipient") or "").strip()
    if identity["company"].casefold() not in recipient.casefold():
        recipient = "\n".join(filter(None, (identity["company"], recipient)))
    return recipient, subject


def cv_lines(data):
    person = data["candidate"]
    yield person["name"]
    yield person.get("headline")
    for item in person["contact"]:
        yield contact_text(item)
    for section in data["cv"]["sections"]:
        yield section["heading"]
        for item in section["items"]:
            if section["type"] == "experience":
                for entry in (item, *item.get("projects", [])):
                    for key in ("company", "title", "role", "dates", "location"):
                        yield entry.get(key)
                    for bullet in entry["bullets"]:
                        yield "• " + bullet["text"]
            else:
                yield ("• " if section["type"] == "bullets" else "") + item["text"]
                if section["type"] == "qualifications":
                    yield item["dates"]
                    yield item["institution"]


def letter_lines(data):
    cover = data["cover_letter"]
    yield data["candidate"]["name"]
    yield from letter_details(data)
    for key in ("date", "reference", "salutation"):
        yield cover.get(key)
    for item in cover["paragraphs"]:
        yield item["text"]
    yield cover["closing"]
    yield cover["signature"]


def missing_text(lines, actual):
    """Check all substantive fragments, including repeated ones, across line wraps."""
    def compact(value):
        return re.sub(r"\s+", "", value).casefold()

    text = compact(actual)
    required = Counter(compact(line.removeprefix("• ")) for line in lines if line)
    return [value for value, count in required.items() if text.count(value) < count]
