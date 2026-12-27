"""Verify the pinned source passages supporting the bibliographic verdict."""
from hashlib import sha256
from html import unescape
import json
from pathlib import Path
import re
import sys
from urllib.request import Request, urlopen

import fitz  # PyMuPDF


def read_data_page(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def fetch(url):
    request = Request(url, headers={"User-Agent": "SourceCheck/1.0 research verification"})
    with urlopen(request, timeout=45) as response:
        return response.read()


def require(test, message):
    if not test:
        raise ValueError(message)


def verify_record(data, message):
    require(message["DOI"] == data["doi"], "Different DOI")
    require(message["title"] == [data["title"]], "Different title")
    author, = message["author"]
    require([author["given"], author["family"]] == data["author"], "Different author")
    require(message["created"]["date-time"] == data["created_utc"], "Different creation date")
    text = unescape(re.sub(r"<[^>]+>", "", message["abstract"]))
    text = " ".join(text.split())
    require(data["excerpt"] in text, "Quoted result missing")
    sentences = re.split(r"(?<=\.) +", text)
    fingerprints = {sha256(s.encode()).hexdigest() for s in sentences}
    for label, digest in data["sentence_sha256"].items():
        require(digest in fingerprints, "Missing source sentence: " + label)


def main():
    data = read_data_page(sys.argv[-1])
    message = json.loads(fetch(data["record_url"]))["message"]
    verify_record(data, message)
    print("Matched publisher record, including both bidding conventions and the finite-user bound.")
    # The quoted multi-bid clause alone must not pass the single-bid check.
    text = " ".join(unescape(re.sub(r"<[^>]+>", "", message["abstract"])).split())
    single_bid_digest = data["sentence_sha256"]["single bid and finite population bound"]
    retained = [s for s in re.split(r"(?<=\.) +", text)
                if sha256(s.encode()).hexdigest() != single_bid_digest]
    degraded = dict(message, abstract=" ".join(retained))
    try:
        verify_record(data, degraded)
    except ValueError:
        pass
    else:
        raise ValueError("Checker accepted a record missing the single-bid result")

    paper = fetch(data["question_pdf"])
    require(sha256(paper).hexdigest() == data["question_pdf_sha256"], "PDF bytes changed")
    with fitz.open(stream=paper, filetype="pdf") as document:
        page = document[data["question_page"] - 1].get_text()
        page = " ".join(re.sub(r"(?<=\w)-\s*\n(?=\w)", "", page).split())
        require(data["question"] in page, "Open-question phrase missing at specified page")
    print("Matched the open question on PDF page 27. SOURCE CHECK PASSED")


if __name__ == "__main__":
    main()
