# toolbox

Small standalone DFIR, pentest and threat-intel tools I wrote between 2020 and 2025. Each one used to be its own repo; they are collected here with their full commit history, one folder per tool.

None of them is actively maintained. Rowanholt (`@cmdaltr/rowanholt`) does what most of them did, and more.

| Tool | What it does | Language |
|---|---|---|
| [`bruce`](bruce/) | Output PCAPs as JSON and extract attachments from the traffic stream | Python |
| [`configmykali`](configmykali/) | Setup scripts for a fresh Kali install, including Parallels Tools | Bash |
| [`cuaca`](cuaca/) | Anomali API script for querying indicators of compromise (the script was never committed: README only) | — |
| [`evt2json`](evt2json/) | Convert EVT and EVTX files to JSON for SIEM ingestion | Python |
| [`glyph`](glyph/) | Generate homoglyph (lookalike Unicode) variants of a domain, and optionally check which resolve | Python |
| [`loland`](loland/) | Build a consolidated list of Living off the Land drivers (LOLDrivers) | Python |
| [`orionsbelt`](orionsbelt/) | Parse Tanium databases to CSV | Python |
| [`otter841`](otter841/) | Export a VMware Fusion VM to an OVA with ovftool | Bash |
| [`snapmap`](snapmap/) | The quickest comprehensive nmap scan against a subnet range | Python |
| [`theredactor`](theredactor/) | Redact personally identifiable information from common file types (GUI) | Python |
| [`zeekpeek`](zeekpeek/) | Parse Zeek logs to CSV | Python |

Each tool's own README in its folder still describes how to run it. Paths in those READMEs are relative to the tool's folder, so `cd` into it first.

## Licence

MIT. Each tool keeps its original `LICENSE` file in its folder.
