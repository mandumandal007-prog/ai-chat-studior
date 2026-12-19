"""
50 additional, safe, dependency-free MCP tools.

Integration:
    from fastmcp import FastMCP
    from extra_mcp_tools import register_tools

    mcp = FastMCP("my-server")
    # Keep your existing 4 tools as they are.
    register_tools(mcp)

    if __name__ == "__main__":
        mcp.run()

If your existing project already creates `mcp`, just import and call
`register_tools(mcp)` after that object is created and before `mcp.run()`.
"""

import base64
import csv
import hashlib
import html
import io
import json
import math
import random
import re
import statistics
import uuid
from datetime import date, datetime, timedelta, timezone
from urllib.parse import quote, unquote, urlparse


def register_tools(mcp):
    """Register 50 extra tools on an existing FastMCP server."""

    # 1
    @mcp.tool()
    def text_uppercase(text: str) -> str:
        """Convert text to uppercase."""
        return text.upper()

    # 2
    @mcp.tool()
    def text_lowercase(text: str) -> str:
        """Convert text to lowercase."""
        return text.lower()

    # 3
    @mcp.tool()
    def text_title_case(text: str) -> str:
        """Convert text to title case."""
        return text.title()

    # 4
    @mcp.tool()
    def trim_text(text: str) -> str:
        """Remove whitespace from the beginning and end of text."""
        return text.strip()

    # 5
    @mcp.tool()
    def remove_duplicate_lines(text: str) -> str:
        """Remove duplicate lines while preserving their first-seen order."""
        return "\n".join(dict.fromkeys(text.splitlines()))

    # 6
    @mcp.tool()
    def count_characters(text: str) -> dict:
        """Count total characters, excluding spaces, and including spaces."""
        return {
            "characters_including_spaces": len(text),
            "characters_excluding_whitespace": sum(not c.isspace() for c in text),
        }

    # 7
    @mcp.tool()
    def count_words_advanced(text: str) -> dict:
        """Count words, sentences, and paragraphs in text."""
        words = re.findall(r"\b[\w'-]+\b", text, flags=re.UNICODE)
        sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
        paragraphs = [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
        return {
            "words": len(words),
            "sentences": len(sentences),
            "paragraphs": len(paragraphs),
        }

    # 8
    @mcp.tool()
    def extract_emails(text: str) -> list:
        """Find email-like addresses in supplied text."""
        return list(dict.fromkeys(re.findall(
            r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", text
        )))

    # 9
    @mcp.tool()
    def extract_urls(text: str) -> list:
        """Find HTTP and HTTPS URLs in supplied text."""
        return list(dict.fromkeys(re.findall(r"https?://[^\s<>\"']+", text)))

    # 10
    @mcp.tool()
    def make_slug(text: str) -> str:
        """Convert text into a simple lowercase URL slug."""
        value = re.sub(r"[^\w\s-]", "", text.lower(), flags=re.UNICODE)
        return re.sub(r"[-\s]+", "-", value).strip("-")

    # 11
    @mcp.tool()
    def replace_text(text: str, old: str, new: str) -> str:
        """Replace every occurrence of a substring."""
        if old == "":
            raise ValueError("The old substring cannot be empty.")
        return text.replace(old, new)

    # 12
    @mcp.tool()
    def split_text(text: str, separator: str = "\n") -> list:
        """Split text using a separator; defaults to newline."""
        if separator == "":
            raise ValueError("Separator cannot be empty.")
        return text.split(separator)

    # 13
    @mcp.tool()
    def join_text(items: list, separator: str = ", ") -> str:
        """Join a list of values into one string."""
        return separator.join(str(item) for item in items)

    # 14
    @mcp.tool()
    def sort_lines(text: str, reverse: bool = False) -> str:
        """Sort lines alphabetically, optionally in reverse order."""
        return "\n".join(sorted(text.splitlines(), key=str.casefold, reverse=reverse))

    # 15
    @mcp.tool()
    def unique_words(text: str) -> list:
        """Return unique words in first-seen order, ignoring case."""
        words = re.findall(r"\b[\w'-]+\b", text, flags=re.UNICODE)
        seen = set()
        result = []
        for word in words:
            key = word.casefold()
            if key not in seen:
                seen.add(key)
                result.append(word)
        return result

    # 16
    @mcp.tool()
    def check_palindrome(text: str) -> dict:
        """Check whether text is a palindrome, ignoring spaces and punctuation."""
        cleaned = "".join(c.casefold() for c in text if c.isalnum())
        return {"is_palindrome": cleaned == cleaned[::-1], "normalized_text": cleaned}

    # 17
    @mcp.tool()
    def calculate_percentage(part: float, whole: float) -> float:
        """Calculate what percentage `part` is of `whole`."""
        if whole == 0:
            raise ValueError("whole cannot be zero.")
        return (part / whole) * 100

    # 18
    @mcp.tool()
    def calculate_average(numbers: list) -> float:
        """Calculate the arithmetic mean of a list of numbers."""
        if not numbers:
            raise ValueError("Provide at least one number.")
        return statistics.mean(float(n) for n in numbers)

    # 19
    @mcp.tool()
    def calculate_median(numbers: list) -> float:
        """Calculate the median of a list of numbers."""
        if not numbers:
            raise ValueError("Provide at least one number.")
        return float(statistics.median(float(n) for n in numbers))

    # 20
    @mcp.tool()
    def calculate_min_max(numbers: list) -> dict:
        """Return the minimum, maximum, and range of numbers."""
        if not numbers:
            raise ValueError("Provide at least one number.")
        values = [float(n) for n in numbers]
        low, high = min(values), max(values)
        return {"minimum": low, "maximum": high, "range": high - low}

    # 21
    @mcp.tool()
    def calculate_factorial(number: int) -> int:
        """Calculate factorial for an integer from 0 through 500."""
        if not isinstance(number, int) or number < 0 or number > 500:
            raise ValueError("number must be an integer between 0 and 500.")
        return math.factorial(number)

    # 22
    @mcp.tool()
    def check_prime(number: int) -> bool:
        """Check whether an integer is prime."""
        if number < 2:
            return False
        if number % 2 == 0:
            return number == 2
        divisor = 3
        while divisor * divisor <= number:
            if number % divisor == 0:
                return False
            divisor += 2
        return True

    # 23
    @mcp.tool()
    def generate_fibonacci(count: int) -> list:
        """Generate up to 100 Fibonacci numbers."""
        if count < 0 or count > 100:
            raise ValueError("count must be between 0 and 100.")
        result = []
        a, b = 0, 1
        for _ in range(count):
            result.append(a)
            a, b = b, a + b
        return result

    # 24
    @mcp.tool()
    def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
        """Convert temperature between C, F, and K."""
        units = {"c", "f", "k"}
        source, target = from_unit.lower(), to_unit.lower()
        if source not in units or target not in units:
            raise ValueError("Units must be C, F, or K.")
        celsius = (
            value if source == "c" else
            (value - 32) * 5 / 9 if source == "f" else
            value - 273.15
        )
        if celsius < -273.15:
            raise ValueError("Temperature is below absolute zero.")
        return (
            celsius if target == "c" else
            celsius * 9 / 5 + 32 if target == "f" else
            celsius + 273.15
        )

    # 25
    @mcp.tool()
    def bytes_to_readable(number_of_bytes: int) -> str:
        """Convert a byte count into a readable binary size."""
        if number_of_bytes < 0:
            raise ValueError("Byte count cannot be negative.")
        value = float(number_of_bytes)
        for unit in ("B", "KiB", "MiB", "GiB", "TiB"):
            if value < 1024 or unit == "TiB":
                return f"{value:.2f} {unit}"
            value /= 1024

    # 26
    @mcp.tool()
    def seconds_to_duration(seconds: int) -> dict:
        """Convert seconds into days, hours, minutes, and seconds."""
        if seconds < 0:
            raise ValueError("Seconds cannot be negative.")
        days, remainder = divmod(seconds, 86400)
        hours, remainder = divmod(remainder, 3600)
        minutes, secs = divmod(remainder, 60)
        return {"days": days, "hours": hours, "minutes": minutes, "seconds": secs}

    # 27
    @mcp.tool()
    def date_difference(start_date: str, end_date: str) -> dict:
        """Get the difference between two YYYY-MM-DD dates."""
        start = date.fromisoformat(start_date)
        end = date.fromisoformat(end_date)
        delta = end - start
        return {"days": delta.days, "absolute_days": abs(delta.days)}

    # 28
    @mcp.tool()
    def add_days_to_date(input_date: str, days: int) -> str:
        """Add or subtract days from a YYYY-MM-DD date."""
        result = date.fromisoformat(input_date) + timedelta(days=days)
        return result.isoformat()

    # 29
    @mcp.tool()
    def get_weekday(input_date: str) -> str:
        """Return the weekday name for a YYYY-MM-DD date."""
        return date.fromisoformat(input_date).strftime("%A")

    # 30
    @mcp.tool()
    def get_utc_timestamp() -> str:
        """Return the current UTC date and time in ISO 8601 format."""
        return datetime.now(timezone.utc).isoformat()

    # 31
    @mcp.tool()
    def json_pretty_print(json_text: str) -> str:
        """Validate and pretty-print JSON text."""
        return json.dumps(json.loads(json_text), ensure_ascii=False, indent=2)

    # 32
    @mcp.tool()
    def validate_json(json_text: str) -> dict:
        """Check whether supplied text is valid JSON."""
        try:
            parsed = json.loads(json_text)
            return {"valid": True, "top_level_type": type(parsed).__name__}
        except json.JSONDecodeError as exc:
            return {"valid": False, "error": exc.msg, "line": exc.lineno, "column": exc.colno}

    # 33
    @mcp.tool()
    def get_json_keys(json_text: str) -> list:
        """Return top-level keys from a JSON object."""
        parsed = json.loads(json_text)
        if not isinstance(parsed, dict):
            raise ValueError("The JSON top level must be an object.")
        return list(parsed.keys())

    # 34
    @mcp.tool()
    def json_to_csv(json_text: str) -> str:
        """Convert a JSON array of objects into CSV text."""
        rows = json.loads(json_text)
        if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
            raise ValueError("Expected a JSON array containing objects.")
        if not rows:
            return ""
        output = io.StringIO()
        fieldnames = list(dict.fromkeys(key for row in rows for key in row.keys()))
        writer = csv.DictWriter(output, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
        return output.getvalue()

    # 35
    @mcp.tool()
    def csv_to_json(csv_text: str) -> str:
        """Convert CSV text with a header row into a JSON array."""
        reader = csv.DictReader(io.StringIO(csv_text))
        return json.dumps(list(reader), ensure_ascii=False, indent=2)

    # 36
    @mcp.tool()
    def base64_encode_text(text: str) -> str:
        """Encode UTF-8 text as Base64."""
        return base64.b64encode(text.encode("utf-8")).decode("ascii")

    # 37
    @mcp.tool()
    def base64_decode_text(encoded_text: str) -> str:
        """Decode Base64 text as UTF-8."""
        try:
            raw = base64.b64decode(encoded_text, validate=True)
            return raw.decode("utf-8")
        except Exception as exc:
            raise ValueError("Input is not valid Base64-encoded UTF-8 text.") from exc

    # 38
    @mcp.tool()
    def url_encode_text(text: str) -> str:
        """Percent-encode text for use in a URL component."""
        return quote(text, safe="")

    # 39
    @mcp.tool()
    def url_decode_text(text: str) -> str:
        """Decode percent-encoded URL text."""
        return unquote(text)

    # 40
    @mcp.tool()
    def sha256_text(text: str) -> str:
        """Return the SHA-256 hash of supplied text."""
        return hashlib.sha256(text.encode("utf-8")).hexdigest()

    # 41
    @mcp.tool()
    def generate_uuid() -> str:
        """Generate a random UUID version 4."""
        return str(uuid.uuid4())

    # 42
    @mcp.tool()
    def random_integer(minimum: int, maximum: int) -> int:
        """Generate a random integer within the inclusive bounds."""
        if minimum > maximum:
            raise ValueError("minimum cannot be greater than maximum.")
        if maximum - minimum > 10**12:
            raise ValueError("Requested range is too large.")
        return random.SystemRandom().randint(minimum, maximum)

    # 43
    @mcp.tool()
    def markdown_table(headers: list, rows: list) -> str:
        """Create a Markdown table from headers and rows."""
        if not headers:
            raise ValueError("At least one header is required.")
        def cell(value):
            return str(value).replace("|", r"\|").replace("\n", " ")
        lines = [
            "| " + " | ".join(cell(x) for x in headers) + " |",
            "| " + " | ".join("---" for _ in headers) + " |",
        ]
        for row in rows:
            if len(row) != len(headers):
                raise ValueError("Every row must have the same number of cells as headers.")
            lines.append("| " + " | ".join(cell(x) for x in row) + " |")
        return "\n".join(lines)

    # 44
    @mcp.tool()
    def html_escape_text(text: str) -> str:
        """Escape HTML special characters in text."""
        return html.escape(text, quote=True)

    # 45
    @mcp.tool()
    def html_unescape_text(text: str) -> str:
        """Convert HTML entities back into ordinary characters."""
        return html.unescape(text)

    # 46
    @mcp.tool()
    def word_frequency(text: str, limit: int = 20) -> list:
        """Return the most frequent words, with a maximum result limit of 100."""
        if limit < 1 or limit > 100:
            raise ValueError("limit must be between 1 and 100.")
        words = re.findall(r"\b[\w'-]+\b", text.casefold(), flags=re.UNICODE)
        counts = {}
        for word in words:
            counts[word] = counts.get(word, 0) + 1
        return [
            {"word": word, "count": count}
            for word, count in sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:limit]
        ]

    # 47
    @mcp.tool()
    def get_initials(full_name: str) -> str:
        """Return initials from a person's supplied name."""
        parts = full_name.split()
        return "".join(part[0].upper() for part in parts if part)

    # 48
    @mcp.tool()
    def format_number(number: float, decimals: int = 2) -> str:
        """Format a number with thousands separators and chosen decimal places."""
        if decimals < 0 or decimals > 10:
            raise ValueError("decimals must be between 0 and 10.")
        return f"{number:,.{decimals}f}"

    # 49
    @mcp.tool()
    def is_valid_email(email: str) -> bool:
        """Perform a basic format check for an email address; not mailbox verification."""
        return bool(re.fullmatch(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", email.strip()
        ))

    # 50
    @mcp.tool()
    def is_valid_http_url(url: str) -> bool:
        """Check whether a string has an HTTP or HTTPS URL structure."""
        try:
            parsed = urlparse(url.strip())
            return (
                parsed.scheme in ("http", "https")
                and bool(parsed.netloc)
                and "." in parsed.netloc
                and " " not in parsed.netloc
            )
        except Exception:
            return False
