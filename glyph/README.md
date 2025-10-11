# Homoglyph Domain Detector

A Python tool that generates and optionally checks **homoglyph variants** of a given domain name — useful for detecting phishing or impersonation domains that use visually similar characters from different scripts (e.g., Cyrillic, Greek).

<br>

## 🚀 Features

- Generates **all homoglyph variants** of a given domain (e.g., `google.com` → `gοοgle.com`)
- Detects **lookalike Unicode characters** (Greek, Cyrillic, etc.)
- Optionally checks if variants are **active** via DNS resolution
- Provides **per-character glyph mapping** (e.g., `[1] Greek omicron; [5] Cyrillic 'e'`)
- Uses a customizable `glyphs` mapping file for maximum flexibility

<br>

## 🧰 Requirements

- Python 3.7+
- No external dependencies (uses only the Python standard library)

<br>

## 📦 Installation

```bash
git clone https://github.com/yourusername/homoglyph-detector.git
cd homoglyph-detector
chmod +x detect_homoglyphs.py
```
<br>

## 🧪 Usage

```bash
python detect_homoglyphs.py example.com [--check-active]
```
<br>

## 📄 Example output

```bash
✅ [ACTIVE]     goοglе.com → [1] Greek omicron; [5] Cyrillic 'e'
❌ [INACTIVE]   gооglɛ.com
❌ [INACTIVE]   gɵοglе.com
```
<br>

## 🧠 How It Works

The script reads a glyphs mapping file that defines known homoglyph substitutions for Latin characters.
It generates all possible permutations using these substitutions, removes duplicates and the original domain, and optionally checks which variants are active by resolving their DNS records.

<br>

## 🔒 Ethical Use Disclaimer

This tool is provided for security research and defensive purposes only, such as:
	•	Identifying potential phishing or typo-squatting domains targeting your brand
	•	Testing homoglyph detection systems

Do *NOT* use it for malicious or unauthorized activities.
