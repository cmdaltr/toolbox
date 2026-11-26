#!/usr/bin/env python3
import argparse
import itertools
import socket
import time
import json
import re

# --- Load Homoglyph Map ---
HOMOGLYPHS = {}
GLYPH_DESCRIPTIONS = (
    {}
)  # maps alternate char -> exact description (e.g. 'ο' -> "Greek omicron")


def parse_glyphs_file(path="glyphs"):
    """Parse glyphs file mapping Latin chars to homoglyphs + their exact descriptions."""
    with open(path, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line or ":" not in line:
                continue

            # Split into definition and comment
            if "#" in line:
                left, comment = line.split("#", 1)
                comment = comment.strip()
            else:
                left, comment = line, ""

            latin_part, alts_part = left.split(":", 1)
            latin_char = latin_part.strip().strip('"').strip("'")
            alts_json = alts_part.strip().rstrip(",").strip()

            # Parse alternate glyphs
            try:
                altchars = json.loads(alts_json.replace("'", '"'))
            except Exception:
                m = re.search(r"\[(.*)\]", alts_json)
                if not m:
                    altchars = []
                else:
                    altchars = [
                        s.strip().strip('"').strip("'") for s in m.group(1).split(",")
                    ]

            # Parse comment into per-alt descriptions
            desc_parts = []
            if comment:
                desc_parts = [
                    p.strip() for p in comment.lstrip("#").split(",") if p.strip()
                ]

            mapped_descs = []
            if desc_parts and len(desc_parts) >= len(altchars):
                mapped_descs = desc_parts[: len(altchars)]
            elif desc_parts and 0 < len(desc_parts) < len(altchars):
                for i in range(len(altchars)):
                    mapped_descs.append(
                        desc_parts[i] if i < len(desc_parts) else desc_parts[0]
                    )
            else:
                mapped_descs = [f"alternate '{alt}'" for alt in altchars]

            HOMOGLYPHS[latin_char] = altchars
            for alt, desc in zip(altchars, mapped_descs):
                desc = desc.strip()
                # Remove outer quotes only if the entire string is quoted
                if (desc.startswith('"') and desc.endswith('"')) or (
                    desc.startswith("'") and desc.endswith("'")
                ):
                    desc = desc[1:-1]
                GLYPH_DESCRIPTIONS[alt] = desc


# Parse glyphs file on load
parse_glyphs_file("glyphs")


def generate_homoglyph_variants(domain):
    """Generate all possible homoglyph variations of a domain."""
    if "." not in domain:
        raise ValueError("Domain must include a TLD (e.g., example.com)")
    name, tld = domain.split(".", 1)
    glyph_options = []
    for ch in name:
        glyph_options.append([ch] + HOMOGLYPHS.get(ch, []))
    variants = set(
        "".join(candidate) + "." + tld
        for candidate in itertools.product(*glyph_options)
    )
    variants.discard(domain)
    return variants


def describe_variant_exact(variant, original):
    """Return a concise indexed glyph description string like: [1] Greek omicron; [5] Cyrillic 'e'"""
    name_v = variant.split(".", 1)[0]
    indexed = []
    for i, (o_ch, v_ch) in enumerate(zip(original, name_v)):
        if o_ch != v_ch:
            desc = GLYPH_DESCRIPTIONS.get(v_ch, f"unknown glyph '{v_ch}'")
            indexed.append(f"[{i}] {desc}")
    return "; ".join(indexed)


def is_domain_active(domain):
    """Check if a domain is active by attempting DNS resolution."""
    try:
        socket.gethostbyname(domain)
        return True
    except socket.gaierror:
        return False


def main():
    parser = argparse.ArgumentParser(
        description="Generate and optionally check homoglyph domain variants."
    )
    parser.add_argument("domain", help="Domain to analyze (e.g., example.com)")
    parser.add_argument(
        "--check-active",
        action="store_true",
        help="Check if each homoglyph domain is active (DNS resolution).",
    )
    args = parser.parse_args()

    # Normalize domain
    domain = args.domain.lower()
    domain = re.sub(r"^(https?://)?(www\.)?", "", domain).rstrip("/")

    print(f"[+] Generating homoglyph domains for: {domain}")
    variants = generate_homoglyph_variants(domain)
    print(f"[+] Generated {len(variants)} possible domains.\n")

    original_name = domain.split(".", 1)[0]

    if args.check_active:
        print("[+] Checking domain activity...\n")

    for v in sorted(variants):
        indexed_desc = describe_variant_exact(v, original_name)
        if args.check_active:
            active = is_domain_active(v)
            if active:
                print(f"\n✅ [ACTIVE]\t{v} → {indexed_desc}\n")
                time.sleep(8)  # to avoid hammering DNS
            else:
                print(f"❌ [INACTIVE]\t{v}")
        else:
            # When not checking DNS, just show variant + description
            print(f"{v} → {indexed_desc}")


if __name__ == "__main__":
    main()
