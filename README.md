![Banner 1](assets/file_0000000047ec82119a9536e166ed49da.png.png)

<div align="center">

# 🦅 MailHAWK

### EMAIL INTELLIGENCE & OSINT FRAMEWORK

<img src="https://img.shields.io/badge/MAILHAWK-INTELLIGENCE%20ENGINE-111827?style=for-the-badge&logo=python&logoColor=white" alt="MailHAWK">
<img src="https://img.shields.io/badge/VERSION-1.0.0-2563EB?style=for-the-badge" alt="Version">
<img src="https://img.shields.io/badge/PYTHON-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/ACCOUNT-ENUMERATION-8B5CF6?style=flat-square" alt="Account Enumeration">
<img src="https://img.shields.io/badge/EMAIL-PUBLIC%20METADATA-0891B2?style=flat-square" alt="Public Metadata">
<img src="https://img.shields.io/badge/BREACH-INTELLIGENCE-DC2626?style=flat-square" alt="Breach Intelligence">
<img src="https://img.shields.io/badge/PASTE-LEAK%20MONITORING-F97316?style=flat-square" alt="Paste Monitoring">
<img src="https://img.shields.io/badge/PLATFORM-RECONNAISSANCE-2563EB?style=flat-square" alt="Platform Reconnaissance">
<img src="https://img.shields.io/badge/EMAIL-VARIANT%20GENERATOR-7C3AED?style=flat-square" alt="Email Variant Generator">
<img src="https://img.shields.io/badge/ASYNC-HTTP%20ENGINE-06B6D4?style=flat-square" alt="Async HTTP">
<img src="https://img.shields.io/badge/CLI-INTERFACE-475569?style=flat-square" alt="CLI">
<img src="https://img.shields.io/badge/BREACH-SOURCES%207-991B1B?style=flat-square" alt="Seven Breach Sources">
<img src="https://img.shields.io/badge/ARCHITECTURE-MODULAR-9333EA?style=flat-square" alt="Modular Architecture">
<img src="https://img.shields.io/badge/HTTPX-REQUESTS-0284C7?style=flat-square" alt="HTTPX and Requests">
<img src="https://img.shields.io/badge/USAGE-AUTHORIZED%20ONLY-B91C1C?style=flat-square" alt="Authorized Use">
<img src="https://img.shields.io/github/stars/sylhetyhackvenger/MailHAWK?style=for-the-badge&logo=github&color=F59E0B" alt="GitHub Stars">
<img src="https://img.shields.io/github/forks/sylhetyhackvenger/MailHAWK?style=for-the-badge&logo=github&color=8B5CF6" alt="GitHub Forks">
<img src="https://img.shields.io/github/issues/sylhetyhackvenger/MailHAWK?style=for-the-badge&color=EF4444" alt="GitHub Issues">
<img src="https://img.shields.io/github/last-commit/sylhetyhackvenger/MailHAWK?style=for-the-badge&color=06B6D4" alt="Last Commit">
<img src="https://img.shields.io/github/repo-size/sylhetyhackvenger/MailHAWK?style=for-the-badge&color=475569" alt="Repository Size">

<br><br>

<strong>DISCOVER • ENUMERATE • ANALYZE • INTELLIGENCE</strong>

<p>
A modular Python-based Email Intelligence & OSINT Framework
for authorized security research, penetration testing,
red-team engagements, and bug bounty reconnaissance.
</p>

<br>

<sub>EMAIL OSINT • BREACH INTELLIGENCE • PLATFORM DISCOVERY • SECURITY RESEARCH</sub>

</div>
---

Table of Contents

1. Overview
2. What MailHawk Does
3. Architecture Deep Dive
4. Module Reference
5. Breach Intelligence Layer
6. Platform Enumeration Engine
7. Email Variant Generator
8. Installation
9. Configuration
10. Usage
11. Environment Variables
12. Output Interpretation
13. Technical Implementation Notes
14. Detection & Rate-Limit Handling
15. Legal & Ethical Considerations
16. Limitations
17. Roadmap
18. Credits
19. Disclaimer

---

Overview

MailHawk is a modular, asynchronous email intelligence (OSINT) framework written in Python. It is designed to help security researchers, penetration testers, red teamers, and bug bounty hunters perform comprehensive reconnaissance on email addresses by querying a large collection of public-facing services, breach databases, and social platforms.

The framework operates on a single input — an email address — and produces a structured report covering:

· Account existence across hundreds of online services
· Public profile metadata (usernames, IDs, avatars, creation dates)
· Breach exposure from multiple third-party intelligence sources
· Paste leak evidence via search-engine dorking
· Email variant generation for engagement testing and password-spray preparation

MailHawk is not a credential-stuffing tool, does not attempt authentication, and does not brute-force anything. It only checks whether an email is registered on a platform by leveraging the platform's own public registration-validation endpoints — the same endpoints used by their signup forms.

---

What MailHawk Does

At a high level, MailHawk performs five classes of operations:

Class Description Example
Account Enumeration Checks if an email is registered on a platform via signup/validation endpoints Instagram, Spotify, GitHub
Metadata Retrieval Pulls public profile data associated with the email Gravatar, Flickr, GitHub
Breach Lookup Queries breach intelligence APIs for compromise records HudsonRock, LeakCheck, Snusbase
Paste Monitoring Uses search dorks to find leaked pastes containing the target Pastebin dorks
Variant Generation Produces plausible email aliases for the same mailbox owner gmail.com, yahoo.com variants

Each operation is dispatched asynchronously, allowing dozens of parallel requests without blocking the terminal UI.

---

Architecture Deep Dive

MailHawk is built around a clean, layered architecture:

```
┌─────────────────────────────────────────────────────────────┐
│                       CLI / Parser Layer                    │
│                (argparse, banner, prompt_target)            │
└───────────────────────────┬─────────────────────────────────┘
                            │
┌───────────────────────────▼─────────────────────────────────┐
│                    Orchestration Layer                      │
│        (run_modules, MODULE_GROUPS, BULK_CHECKS)            │
└───────────────────────────┬─────────────────────────────────┘
                            │
┌───────────────────────────▼─────────────────────────────────┐
│                       Check Layer                           │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │  Handlers   │  │  Generated  │  │  Breach Intelligence│  │
│  │  (async fn) │  │  (closure)  │  │  (HudsonRock, etc.) │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
└───────────────────────────┬─────────────────────────────────┘
                            │
┌───────────────────────────▼─────────────────────────────────┐
│                       Transport Layer                       │
│   Request (httpx AsyncClient)  │  requests.Session (sync)   │
└─────────────────────────────────────────────────────────────┘
```

Component Breakdown

1. Request — Transport Abstraction

A thin wrapper around httpx.AsyncClient and requests.Session. It provides:

· get() / post() — async HTTP calls with 15s timeouts and redirect following
· Session() — synchronous session factory for endpoints requiring cookie persistence
· Graceful failure — returns a synthetic 500 response on exception rather than raising

2. Color / print_banner — Terminal Presentation

A small color utility that supports:

· Hex-to-RGB conversion
· Linear interpolation (lerp) between two colors
· Gradient rendering of the ASCII banner (pink → cyan)

3. Email_Gen — Variant Engine

Generates plausible aliases by mutating the local-part of the target email:

· Random domain substitution from a curated list
· Optional digit stripping / insertion
· Optional special-character insertion (!, ?, $, #)
· Optional leetspeak substitution (o→0, a→4, e→3)

4. Check Functions

Two families of checks exist:

· Hand-written handlers — adobe(), github(), protonmail(), deezer(), office365() — these implement bespoke logic for platforms whose APIs don't fit a generic pattern.
· Closure-generated checks — _make_json_get() / _make_json_post() — factories that produce check functions for platforms with consistent JSON response shapes.

5. Orchestration — run_modules()

Iterates through MODULE_GROUPS (categorized platform lists) and BULK_CHECKS (the auto-generated extended list), displaying a live progress counter [####/total].

6. Breach Intelligence Classes

Each breach source is implemented as a class with a run() method:

· HudsonRock — stealer-log intelligence (free)
· LeakCheck — requires LEAKCHECK_KEY
· DeHashed — requires DEHASHED_KEY
· Snusbase — requires SNUSBASE_KEY
· LeakIX — open leak index (free)
· BreachDirectory — requires BD_KEY (RapidAPI)
· Pastebin_Dumper — Google-dork-driven paste search

---

Module Reference

MailHawk organizes its checks into thematic groups. The following table summarizes each group and its purpose.

Social Media

Checks the target's registration status across major social platforms. Where available, retrieves public metadata.

Platform Method Endpoint
Instagram POST with CSRF instagram.com/api/v1/web/accounts/web_create_ajax/attempt/
X / Twitter GET api.twitter.com/i/users/email_available.json
Pinterest GET pinterest.fr/resource/EmailExistsResource/get/
Flickr GET + API key scraping api.flickr.com/services/rest
WordPress GET public-api.wordpress.com/rest/v1.1/users/{email}/auth-options
About.me POST about.me/n/signup
Gravatar GET en.gravatar.com/{md5}.json

Music & Media

Platform Method Notes
Spotify GET spclient.wg.spotify.com/signup/public/v1/account
Deezer POST (session) Requires a checkForm token from deezer.getUserData
Bandlab GET bandlab.com/api/v1.3/validation/user
Picsart GET api.picsart.com/users/email/existence
Imgur POST imgur.com/signin/ajax_email_available

Developer & Code

Platform Method Notes
GitHub GET Email search + full user profile enrichment
Atlassian GET + POST CSRF token extraction from login page
CodeIgniter MyBB forum helper forum.codeigniter.com
VoxMedia POST auth.voxmedia.com/chorus_auth/email_valid.json

Productivity & CRM

Platform Method Notes
Adobe POST auth.services.adobe.com/signin/v2/users/accounts
HubSpot POST Differentiates INVALID_PASSWORD vs INVALID_USER
Pipedrive POST app.pipedrive.com/signup-service/start
Zoho GET + POST CSRF via iamcsr cookie
Insightly POST accounts.insightly.com/signup/isemailvalid
Nimble GET nimble.com/lib/register.php
NoCRM GET register.nocrm.io/register/check_trial_duplicate
Nutshell POST Password-error-based detection
TeamLeader POST focus.teamleader.eu/app/emails/availability
AmoCRM POST amocrm.com/account/check_login.php
Axonaut GET Redirect-based detection
Any.do POST sm-prod2.any.do/check_email
LastPass GET lastpass.com/create_account.php?check=avail
Office365 GET Autodiscover protocol check
ProtonMail Multi-step session Requires session bootstrap + AUTH cookie

Freelance & Marketplace

Checks registration on freelance platforms, marketplaces, and creator-economy services. Includes BuyMeACoffee with CSRF token extraction.

Trading & Finance

Covers crypto exchanges, brokerages, and payment processors. Note: These endpoints are highly volatile and frequently rate-limited or removed.

Gaming

Platform Method Notes
Roblox POST auth.roblox.com/v2/signup
EpicGames POST api.epicgames.dev/epic/accounts/v1/accounts/email
RiotGames POST auth.riotgames.com/api/v1/email
Steam GET store.steampowered.com/join/checkemail
Chess.com POST chess.com/callback/email/available

Lifestyle & Fitness

Covers fitness trackers, food delivery, travel, and ride-sharing platforms.

Education & Jobs

Coursera, Udemy, edX, Khan Academy, Indeed, Glassdoor, Monster, ZipRecruiter — plus generic closure-based checks for dozens more.

Forums (MyBB)

A specialized helper _mybb_forum() handles MyBB-based forums, which require:

1. Fetching the registration page
2. Extracting my_post_key
3. POSTing to xmlhttp.php?action=email_availability

Forums covered: BadEggsOnline, BIOS-Mods, BiotechnologyForums, BlackWorldForum, Blitzortung, BluegrassRivals, CambridgeMT, ChinaPhoneArena, ClashFarmer.

---

Breach Intelligence Layer

MailHawk integrates seven breach intelligence sources. Each is optional but recommended for full coverage.

1. HudsonRock Cavalier (Free)

Queries cavalier.hudsonrock.com/api/json/v2/osint-tools/search-by-email with a static API key. Returns stealer-log records including:

· Total corporate / user services compromised
· Date of compromise
· Computer name and operating system
· IP address
· Top passwords and logins

2. LeakCheck (Requires LEAKCHECK_KEY)

Queries leakcheck.io/api/public. Returns breach source names and dates.

3. DeHashed (Requires DEHASHED_KEY)

Queries dehashed.com/api/v1/search?query=email:{target}. Returns database names and usernames.

4. Snusbase (Requires SNUSBASE_KEY)

POSTs to api.snusbase.com/data/search with JSON body. Aggregates results across sources.

5. LeakIX (Free)

GETs leakix.net/search?scope=leak&q="{email}". Returns host and event-type pairs for public leaks.

6. BreachDirectory (Requires BD_KEY)

Uses RapidAPI to query breachdirectory.p.rapidapi.com. Returns hashed password fragments and source names.

7. Pastebin Dumper (Free)

Uses Google dork site:pastebin.com "{email}" to find pastes. For each result, fetches the raw paste and confirms the email appears in the body.

---

Platform Enumeration Engine

The enumeration engine is split into two subsystems:

A. Curated Module Groups (MODULE_GROUPS)

Hand-curated lists of (name, async_function) tuples organized by category. Each function is either:

· A bespoke handler (e.g., instagram, protonmail)
· A closure produced by _make_json_get() or _make_json_post()

B. Bulk Checks (BULK_CHECKS)

A large table (BULK_TABLE) of (name, kind, url) tuples. At import time, MailHawk compiles these into callable checks:

```python
BULK_CHECKS = []
for _name, _kind, _url in BULK_TABLE:
    if _kind in ("g", "G"):
        BULK_CHECKS.append((_name, _make_json_get(_name, _url)))
    elif _kind in ("p", "P"):
        BULK_CHECKS.append((_name, _make_json_post(_name, _url)))
```

Closure Factories

```python
def _make_json_get(name, url, exist_key=("exists", True), taken_key=("taken", True), ua="chrome"):
    async def _fn(t):
        u = url.replace("{t}", t)
        await _json_get(name, u, _json_headers(ua), {"email": t},
                        exist_key=exist_key, taken_key=taken_key)
    _fn.__name__ = "chk_" + re.sub(r'\W+', '_', name.lower())
    return _fn
```

The factory approach keeps the code DRY while allowing per-platform customization of the URL template, HTTP method, and response key used for detection.

---

Email Variant Generator

The Email_Gen class produces 5–20 plausible aliases based on the target email. The generation logic:

```python
def generate_email(self):
    random_domain = random.choice(self.domains)              # 16 domains
    special_char = random.choice(self.caract) if random() < 0.3 else ''
    random_number = random.randint(100, 999) if random() < 0.2 else ''
    if random() < 0.3: name = re.sub(r'\d+', '', name)       # strip digits
    if random() < 0.4: name = name.replace('_','').replace('.','')
    if random() < 0.3: name = name.replace('o','0').replace('a','4').replace('e','3')
    return f"{name}{special_char}{random_number}@{random_domain}"
```

Use cases:

· Preparing engagement tests against alternative mailboxes
· Understanding naming-convention leakage
· Populating test corpora for detection engineering

Note: This is a defensive/research feature. It is not intended for sending mail to generated addresses.

---

Installation

Prerequisites

· Python 3.10+ (enforced at runtime)
· pip and venv
· Internet access to the platforms being queried

Steps

```bash
# 1. Clone
git clone https://github.com/<your-org>/mailhawk.git
cd mailhawk

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate     # Linux/macOS
# or: venv\Scripts\activate  # Windows

# 3. Install dependencies
pip install httpx requests beautifulsoup4

# 4. (Optional) Place a config.json for version checking
echo '{"version":{"number":"1.0.0"}}' > config.json

# 5. Run
python3 mail_hawk.py target@example.com
```

Dependencies

Package Purpose
httpx Async HTTP client
requests Sync HTTP client (session-based endpoints)
beautifulsoup4 HTML parsing (BuyMeACoffee, Google dorks)

Standard library modules used: sys, os, json, re, random, hashlib, argparse, string, asyncio, time, datetime.

---

Configuration

MailHawk optionally reads a config.json at startup for version-checking:

```json
{
  "version": {
    "number": "1.0.0"
  }
}
```

If absent, the version checker silently exits. If present, it compares against a remote config.json and prints an "update available" notice when versions differ.

---

Usage

Interactive Mode

```bash
python3 mail_hawk.py
```

Prompts:

```
  ┌─[mailhawk@]─► target@example.com
```

Non-Interactive Mode

```bash
python3 mail_hawk.py target@example.com
```

Help

```bash
python3 mail_hawk.py -h
```

Sample Output (abridged)

```
╔══════════════════════════════════════════════════════════════╗
║                        🔎 TARGET ACQUIRED                    ║
╚══════════════════════════════════════════════════════════════╝

  Email   : target@example.com
  Started : 2025-01-15 14:22:01
  Modules : 412
  Breaches: 7 sources
  Author  : SYLHETYHACKVENGER (THE-ERROR808)

╔══════════════════════════════════════════════════════════════╗
║                     📁 BREACH INTELLIGENCE                   ║
╚══════════════════════════════════════════════════════════════╝

  Scanning paste leaks...
  ▸ https://pastebin.com/raw/abc123
  Source 1/7 — HudsonRock Cavalier...
  ▸ BREACH DETECTED
     Corporate services : 3
     User services      : 11
     Date compromised   : 2023-07-14 09:03:22
     ...
```

---

Environment Variables

Premium breach sources require API keys. Export them before running:

```bash
export LEAKCHECK_KEY="your_key_here"
export DEHASHED_KEY="your_key_here"
export SNUSBASE_KEY="your_key_here"
export BD_KEY="your_rapidapi_key"
```

If a key is missing, the corresponding check prints:

```
  ✘ LeakCheck (no LEAKCHECK_KEY)
```

and the scan continues without interruption.

---

Output Interpretation

MailHawk uses consistent symbols and colors:

Symbol Color Meaning
✔ Green Registered / exists / found
✘ Red Not registered / not found
⚠ Yellow Rate-limited or transient error
▸ Cyan Progress / informational
BREACH DETECTED Red Stealer-log hit in HudsonRock

Metadata Enrichment

When a platform returns metadata, MailHawk prints indented lines below the check:

```
  ✔ GitHub
     Name : John Doe
     Username : johndoe
     ID : 12345678
     Avatar : https://avatars.githubusercontent.com/u/12345678
     Created : 2015-04-12 08:14:00
     Updated : 2024-11-03 19:22:11
     URL : https://github.com/johndoe/
```

Progress Counter

During module execution, each line is prefixed with:

```
[0042/412] ✔ Twitter
```

This allows the operator to estimate remaining time and identify stalls.

---

Technical Implementation Notes

Async Concurrency

Each platform check is an async def. The orchestrator awaits them sequentially to avoid overwhelming any single target's rate limits and to keep the terminal output stable. Parallelization can be introduced by wrapping run_modules in asyncio.gather — but this is left to the operator.

Graceful Failure

The Request class catches all exceptions and returns httpx.Response(status_code=500). This means a DNS failure, timeout, or TLS error is treated identically to a server error, and the check prints ✘ instead of crashing the framework.

CSRF Handling

Several platforms require CSRF tokens:

· Atlassian — extracted from inline JSON in the login page ({&quot;csrfToken&quot;:&quot;...)
· Zoho — read from the iamcsr cookie
· Instagram — read from the csrftoken cookie
· BuyMeACoffee — parsed from HTML via BeautifulSoup

MailHawk includes a bespoke handler for each.

Session-Based Flows

Some endpoints require a persistent session:

· Deezer — needs deezer.getUserData to obtain checkForm
· ProtonMail — needs session bootstrap → AUTH cookie → availability lookup
· Imgur — uses requests.post directly

These are implemented synchronously using requests.Session for cookie persistence.

MD5 Hashing

Gravatar lookups hash the email (hashlib.md5(email.lower().encode()).hexdigest()) — the standard Gravatar algorithm.

---

Detection & Rate-Limit Handling

MailHawk is designed to fail soft:

· HTTP 429 → prints ⚠ name (ratelimit)
· Non-200 → prints ✘ name
· JSON parsing failure → prints ⚠ name (ratelimit)

This prevents a single flaky endpoint from aborting the scan.

Recommendations

· Run scans from a residential IP or rotating proxy pool to reduce blocks.
· Avoid running the same target more than once per 24 hours against the same platform.
· Expect some endpoints (especially crypto exchanges) to be permanently blocked from datacenter IPs.

---

Legal & Ethical Considerations

MailHawk is published for authorized security testing and educational research only.

Acceptable Use

· Testing your own email addresses
· Authorized red team engagements with written scope
· Bug bounty reconnaissance within program rules
· Academic research on registration-validation leakage

Unacceptable Use

· Enumerating accounts of individuals without consent
· Harassment, doxxing, or stalking
· Credential stuffing or password spraying
· Any use that violates CFAA, GDPR, UK Computer Misuse Act, or local law

Why This Matters

The techniques used by MailHawk — querying signup-validation endpoints — are not inherently illegal, but they can be misused. Many platforms consider automated enumeration a Terms of Service violation and may respond with IP bans or legal action.

You are responsible for your own actions. The author assumes no liability for misuse.

---

Limitations

Limitation Impact
Sequential execution Long runtimes (3–8 minutes typical)
Endpoint volatility Many bulk-check URLs are speculative and may return ✘ even when the account exists
API key requirements Premium breach sources disabled without keys
Rate limiting Some platforms block after 1–2 requests
Datacenter IP blocks Crypto exchanges frequently block cloud IPs
No CAPTCHA solving Platforms with CAPTCHA-gated signup will fail
No proxy rotation Users must configure their own proxies

Note on Bulk Checks

The BULK_TABLE contains many endpoints that are plausible but unverified. The framework intentionally includes them to demonstrate the pattern of email enumeration across a large surface. Operators should validate each endpoint before relying on its output.

---

Roadmap

Planned improvements:

☐ Proxy support — HTTP/SOCKS5 pool with rotation
☐ Parallel execution — bounded asyncio.gather with concurrency limits
☐ JSON/CSV export — structured output for downstream tooling
☐ Endpoint validation harness — auto-detect dead endpoints
☐ Plugin system — drop-in .py files in plugins/
☐ Confidence scoring — label each hit as certain / likely / speculative
☐ Breach deduplication — merge records across sources
☐ Web UI — lightweight FastAPI dashboard
☐ Docker image — reproducible runtime

---

Credits

· Author: SYLHETYHACKVENGER (THE-ERROR808)
· Framework name: MailHawk
· Version: 1.0.0
· Inspiration: Zehef by N0rz3 (version-check reference)
· Breach data: HudsonRock, LeakCheck, DeHashed, Snusbase, LeakIX, BreachDirectory
· HTTP stack: httpx, requests, BeautifulSoup

---

Disclaimer

```
MailHawk is provided "as is", without warranty of any kind, express or implied,
including but not limited to the warranties of merchantability, fitness for a
particular purpose, and noninfringement. In no event shall the author be liable
for any claim, damages, or other liability, whether in an action of contract,
tort, or otherwise, arising from, out of, or in connection with the software or
the use or other dealings in the software.

This tool is intended for AUTHORIZED security research and educational use only.
Using MailHawk against individuals or organizations without explicit written
consent may violate local, national, or international law. The author does not
condone, encourage, or support any illegal or unethical use of this software.

By using MailHawk, you agree that you are solely responsible for your actions and
that you will comply with all applicable laws and regulations.
```

---

<div align="center">

⚡ MailHawk — Email Intelligence Framework ⚡

Built for researchers. Used responsibly.

https://img.shields.io/badge/Made%20with-Python-3776AB?style=for-the-badge&logo=python&logoColor=white

</div>

