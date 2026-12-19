import argparse
import csv
import json
import re
import sys
from datetime import datetime

REMOTE = {"yes": "remote", "y": "remote", "true": "remote", "remote": "remote",
          "no": "onsite", "n": "onsite", "false": "onsite", "hybrid": "hybrid"}
DATE_FORMATS = ("%Y-%m-%d", "%Y/%m/%d", "%m/%d/%Y", "%b %d, %Y", "%B %d, %Y")
MONEY = re.compile(r"(\d[\d,]*(?:\.\d+)?)\s*(k)?", re.IGNORECASE)


class JobPost:
    def __init__(self, title, company, location, salary_min, salary_max,
                 currency, salary_period, remote, posted, url):
        self.title = title
        self.company = company
        self.location = location
        self.salary_min = salary_min
        self.salary_max = salary_max
        self.currency = currency
        self.salary_period = salary_period
        self.remote = remote
        self.posted = posted
        self.url = url

    def key(self):
        return (self.title.lower(), self.company.lower())

    def to_dict(self):
        d = vars(self).copy()
        d["posted"] = self.posted.isoformat() if self.posted else None
        return d


def clean_text(value):
    return " ".join((value or "").split())


def parse_salary(raw):
    text = clean_text(raw).lower()
    if not text:
        return None, None, None, None
    currency = "USD" if "usd" in text else "CAD"
    period = "hour" if "/hr" in text or "hour" in text else "year"
    amounts = []
    for number, k in MONEY.findall(text):
        value = float(number.replace(",", ""))
        amounts.append(int(value * 1000 if k else value))
    if not amounts:
        return None, None, None, None
    return amounts[0], amounts[-1], currency, period


def parse_remote(raw):
    return REMOTE.get(clean_text(raw).lower())


def parse_date(raw):
    text = clean_text(raw)
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    return None


def clean_row(row):
    title = clean_text(row.get("title"))
    company = clean_text(row.get("company"))
    if not title or not company:
        raise ValueError("missing title or company")
    salary_min, salary_max, currency, period = parse_salary(row.get("salary"))
    return JobPost(
        title=title,
        company=company,
        location=clean_text(row.get("location").replace(",", " ").replace(" - ", " ")),
        salary_min=salary_min,
        salary_max=salary_max,
        currency=currency,
        salary_period=period,
        remote=parse_remote(row.get("remote")),
        posted=parse_date(row.get("posted")),
        url=clean_text(row.get("url")) or None,
    )


def clean_file(input_path):
    jobs, skipped, seen = [], [], set()
    with open(input_path, newline="", encoding="utf-8") as f:
        for line_no, row in enumerate(csv.DictReader(f), start=2):
            try:
                job = clean_row(row)
            except ValueError as e:
                skipped.append({"line": line_no, "reason": str(e)})
                continue
            if job.key() in seen:
                skipped.append({"line": line_no, "reason": "duplicate"})
                continue
            seen.add(job.key())
            jobs.append(job)
    return jobs, skipped


def main():
    parser = argparse.ArgumentParser(description="Clean a messy CSV of job posts into JSON.")
    parser.add_argument("input", help="path to the CSV file")
    parser.add_argument("-o", "--out", default="jobs.json", help="output JSON path")
    args = parser.parse_args()

    try:
        jobs, skipped = clean_file(args.input)
    except FileNotFoundError:
        sys.exit(f"File not found: {args.input}")

    with open(args.out, "w", encoding="utf-8") as f:
        json.dump([j.to_dict() for j in jobs], f, indent=2)

    print(f"Wrote {len(jobs)} jobs to {args.out}, skipped {len(skipped)}")
    for s in skipped:
        print(f"  line {s['line']}: {s['reason']}", file=sys.stderr)


if __name__ == "__main__":
    main()
