import sys
import os
import json
import re
import random
import hashlib
import argparse
import string
import asyncio
import time
import requests
import httpx
from datetime import datetime
from bs4 import BeautifulSoup

TOOL_NAME = "MailHawk"
AUTHOR = "SYLHETYHACKVENGER (THE-ERROR808)"
VERSION = "1.0.0"

R = "\033[38;2;255;45;85m"
W = "\033[38;2;240;240;240m"
G = "\033[38;2;0;255;136m"
Y = "\033[38;2;255;215;0m"
C = "\033[38;2;0;229;255m"
P = "\033[38;2;186;85;255m"
M = "\033[38;2;255;0;200m"
D = "\033[38;2;90;90;110m"
B = "\033[1m"
RS = "\033[0m"

UA_CHROME = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
]
UA_FIREFOX = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:125.0) Gecko/20100101 Firefox/125.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:125.0) Gecko/20100101 Firefox/125.0",
]
UA_SAFARI = [
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Mobile/15E148 Safari/604.1",
]
UA = {"chrome": UA_CHROME, "firefox": UA_FIREFOX, "safari": UA_SAFARI}


class Request:
    def __init__(self, url: str, headers=None, params=None, data=None, json=None):
        self.url = url
        self.head = headers
        self.params = params
        self.data = data
        self.json = json

    async def get(self):
        try:
            async with httpx.AsyncClient(follow_redirects=True, timeout=15) as client:
                return await client.get(url=self.url, headers=self.head, params=self.params)
        except Exception:
            return httpx.Response(status_code=500)

    async def post(self):
        try:
            async with httpx.AsyncClient(follow_redirects=True, timeout=15) as client:
                return await client.post(
                    url=self.url, data=self.data, headers=self.head,
                    params=self.params, json=self.json
                )
        except Exception:
            return httpx.Response(status_code=500)

    def Session(self):
        try:
            return requests.Session()
        except Exception:
            return None


class Color:
    @classmethod
    def from_hex(cls, hex: str):
        if not (hex.startswith("#") and len(hex) == 7):
            raise ValueError("Invalid hex color code")
        return cls(int(hex[1:3], 16), int(hex[3:5], 16), int(hex[5:7], 16))

    def __init__(self, r: int, g: int, b: int) -> None:
        self.red, self.green, self.blue = r, g, b

    @staticmethod
    def lerp(start, end, alpha: float):
        r = float(start.red) + (float(end.red) - float(start.red)) * alpha
        g = float(start.green) + (float(end.green) - float(start.green)) * alpha
        b = float(start.blue) + (float(end.blue) - float(start.blue)) * alpha
        return Color(int(r), int(g), int(b))


def print_banner(banner: str, start: Color, end: Color) -> None:
    lines = []
    parts = banner.split('\n')
    for i, part in enumerate(parts):
        alpha = float(i) / float(max(len(parts) - 1, 1))
        col = Color.lerp(start, end, alpha)
        lines.append(f"\033[38;2;{col.red};{col.green};{col.blue}m{part}{RS}")
    print(f"{chr(10).join(lines)}\n")


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def line(char="─", length=64, color=C):
    print(f"{color}{char * length}{RS}")


def header(title, color=C):
    print(f"\n{color}{B}╔{'═' * 62}╗{RS}")
    print(f"{color}{B}║ {title.center(60)} ║{RS}")
    print(f"{color}{B}╚{'═' * 62}╝{RS}\n")


BANNER = r"""
    ███╗   ███╗ █████╗ ██╗██╗     ██╗  ██╗ █████╗ ██╗    ██╗██╗  ██╗
    ████╗ ████║██╔══██╗██║██║     ██║  ██║██╔══██╗██║    ██║██║ ██╔╝
    ██╔████╔██║███████║██║██║     ███████║███████║██║ █╗ ██║█████╔╝
    ██║╚██╔╝██║██╔══██║██║██║     ██╔══██║██╔══██║██║███╗██║██╔═██╗
    ██║ ╚═╝ ██║██║  ██║██║███████╗██║  ██║██║  ██║╚███╔███╔╝██║  ██╗
    ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚══╝╚══╝ ╚═╝  ╚═╝
"""


def _print_header_block():
    print(f"{D}  ┌{'─' * 62}┐{RS}")
    print(f"{D}  │{RS} {B}{W}Email Intelligence Framework{RS}            {D}│{RS}")
    print(f"{D}  │{RS} {C}Author{RS} {D}:{RS} {Y}{AUTHOR}{RS}")
    print(f"{D}  │{RS} {C}Version{RS} {D}:{RS} {G}v{VERSION}{RS}")
    print(f"{D}  └{'─' * 62}┘{RS}\n")


def boot_sequence():
    clear()
    print_banner(BANNER, Color.from_hex("#FF2D55"), Color.from_hex("#00E5FF"))
    _print_header_block()
    steps = [
        ("Initializing neural core", G),
        ("Loading reconnaissance modules", C),
        ("Establishing secure channels", P),
        ("Compiling account signatures", Y),
        ("Calibrating breach scanners", M),
        ("Arming OSINT vectors", R),
    ]
    for label, color in steps:
        print(f"{color}▸{RS} {label} ", end="", flush=True)
        for _ in range(3):
            time.sleep(0.08)
            print(f"{color}.{RS}", end="", flush=True)
        print(f" {G}[OK]{RS}")
    time.sleep(0.2)
    print(f"\n{G}{B}  ⚡ MAILHAWK v{VERSION} IS ONLINE ⚡{RS}\n")
    time.sleep(0.3)


def show_banner():
    clear()
    print_banner(BANNER, Color.from_hex("#FF2D55"), Color.from_hex("#00E5FF"))
    _print_header_block()


class Version_Checker:
    @staticmethod
    async def checker():
        try:
            with open('config.json', "r", encoding='utf-8') as file:
                version = json.loads(file.read())['version']['number']
        except Exception:
            return
        try:
            r = await Request("https://raw.githubusercontent.com/N0rz3/Zehef/master/config.json").get()
            current = json.loads(r.text)['version']['number']
        except Exception:
            return
        if version == current:
            print(f"{G}▸{RS} {W}Engine up to date {D}(v{current}){RS}")
        else:
            print(f"{Y}▸{RS} {W}Update available {D}(v{current}){RS}")


class Email_Gen:
    def __init__(self, email: str) -> None:
        self.e = email
        self.a_s = []
        self.domains = [
            "gmail.com", "yahoo.com", "hotmail.com", "outlook.fr", "outlook.com",
            "aol.com", "icloud.com", "mail.com", "protonmail.com", "zoho.com",
            "gmx.com", "yandex.com", "tutanota.com", "mail.ru", "live.com", "fastmail.com",
        ]
        self.caract = ['!', '?', '$', '#']

    def generate_email(self):
        random_domain = random.choice(self.domains)
        choice = lambda x: random.random() < x
        name = self.e.split('@')[0]
        special_char = random.choice(self.caract) if choice(0.3) else ''
        random_number = random.randint(100, 999) if choice(0.2) else ''
        if choice(0.3):
            name = re.sub(r'\d+', '', name)
        if choice(0.4):
            name = name.replace('_', '').replace('.', '')
        if choice(0.3):
            name = str(name.lower()).replace('o', '0').replace('a', '4').replace('e', '3')
        return f"{name}{special_char}{random_number}@{random_domain}"

    def printer(self):
        num = random.randint(5, 20)
        emails = [self.generate_email() for _ in range(num)]
        header(f"📧 EMAIL GENERATOR — {num} VARIANTS", M)
        for email in emails:
            if email in self.a_s:
                print(f"  {D}▸{RS} {email} {Y}(dup){RS}")
            else:
                print(f"  {G}▸{RS} {email}")
                self.a_s.append(email)
        print()


def _ok(name, extra=None):
    print(f"  {G}✔{RS} {W}{name}{RS}")
    if extra:
        for l in extra:
            print(f"     {D}{l}{RS}")


def _no(name):
    print(f"  {R}✘{RS} {D}{name}{RS}")


def _rl(name):
    print(f"  {Y}⚠{RS} {D}{name} (ratelimit){RS}")


async def _json_get(name, url, headers=None, params=None,
                    exist_key=("exists", True), taken_key=("taken", True)):
    try:
        r = await Request(url, headers=headers, params=params).get()
        if r.status_code == 429:
            _rl(name)
            return
        if r.status_code != 200:
            _no(name)
            return
        j = r.json()
        for k, v in (exist_key, taken_key):
            if isinstance(j, dict) and j.get(k) == v:
                _ok(name)
                return
        _no(name)
    except Exception:
        _rl(name)


async def _json_post(name, url, payload, headers=None, params=None, ok_status=(200,)):
    try:
        r = await Request(url, headers=headers, params=params, json=payload).post()
        if r.status_code == 429:
            _rl(name)
        elif r.status_code in ok_status:
            _ok(name)
        else:
            _no(name)
    except Exception:
        _rl(name)


def _ua(kind="chrome"):
    return random.choice(UA[kind])


def _json_headers(ua="chrome"):
    return {
        "User-Agent": _ua(ua),
        "Accept": "application/json, text/plain, */*",
        "Accept-Language": "en-US,en;q=0.9",
    }


def _make_json_get(name, url, exist_key=("exists", True), taken_key=("taken", True), ua="chrome"):
    async def _fn(t):
        u = url.replace("{t}", t)
        await _json_get(name, u, _json_headers(ua), {"email": t},
                        exist_key=exist_key, taken_key=taken_key)
    _fn.__name__ = "chk_" + re.sub(r'\W+', '_', name.lower())
    return _fn


def _make_json_post(name, url, payload_fn=None, ok_status=(200,), ua="chrome"):
    if payload_fn is None:
        payload_fn = lambda t: {"email": t}
    async def _fn(t):
        u = url.replace("{t}", t)
        payload = payload_fn(t)
        await _json_post(name, u, payload, _json_headers(ua), ok_status=ok_status)
    _fn.__name__ = "chk_" + re.sub(r'\W+', '_', name.lower())
    return _fn


async def adobe(target: str):
    data = {"username": target, "usernameType": "EMAIL"}
    headers = {'x-ims-clientid': 'homepage_milo', 'content-type': 'application/json'}
    r = await Request("https://auth.services.adobe.com/signin/v2/users/accounts",
                      headers=headers, json=data).post()
    try:
        _ok("Adobe") if r.json()[0]['authenticationMethods'] else _no("Adobe")
    except Exception:
        _no("Adobe")


async def bandlab(target: str):
    r = await Request("https://www.bandlab.com/api/v1.3/validation/user",
                      params={'email': target}).get()
    try:
        _ok("Bandlab") if (r.json()['isValid'] and not r.json()['isAvailable']) else _no("Bandlab")
    except Exception:
        _no("Bandlab")


async def chess(target: str):
    r = await Request(f"https://www.chess.com/callback/email/available?email={target}").post()
    try:
        _ok("Chess.com") if not r.json()['isEmailAvailable'] else _no("Chess.com")
    except Exception:
        _no("Chess.com")


async def deezer(target: str):
    try:
        s = requests.Session()
        r = s.post("https://www.deezer.com/ajax/gw-light.php?method=deezer.getUserData"
                   "&input=3&api_version=1.0&api_token=&cid=", timeout=10)
        token = r.json()['results']['checkForm']
        params = {'method': 'deezer.emailCheck', 'input': 3,
                  'api_version': 1.0, 'api_token': token}
        api = s.post("https://www.deezer.com/ajax/gw-light.php",
                     params=params, data='{"EMAIL":"' + target + '"}', timeout=10)
        s.close()
        _ok("Deezer") if not api.json()['results']['availability'] else _no("Deezer")
    except Exception:
        _no("Deezer")


async def duolingo(target: str):
    r = await Request("https://www.duolingo.com/2017-06-30/users",
                      params={'email': target}).get()
    _no("Duolingo") if '"users":[]' in r.text else _ok("Duolingo")


async def flickr(target: str):
    r = await Request("https://www.flickr.com/").get()
    for key in set(re.findall(r'[a-f0-9]{32}', r.text)):
        params = {'username': target, 'exact': 0,
                  'extras': 'path_alias,realname,rev_ignored,icon_urls,date_joined',
                  'per_page': 5, 'page': 0, 'method': 'flickr.people.search',
                  'api_key': key, 'format': 'json', 'nojsoncallback': 1}
        r = await Request("https://api.flickr.com/services/rest", params=params).get()
        try:
            data = r.json()['people']['person'][0]
            extras = [f"Username : {data['username']}", f"ID : {data['dbid']}",
                      f"URL : https://www.flickr.com/people/{data['nsid']}/"]
            if data.get('realname'):
                extras.insert(1, f"Name : {data['realname']}")
            _ok("Flickr", extras)
            return
        except Exception:
            continue
    _no("Flickr")


async def github(target: str):
    r = await Request(f"https://api.github.com/search/users?q={target}+in:email").get()
    try:
        if '"total_count": 0' in r.text:
            _no("GitHub"); return
        data = r.json()['items'][0]
        j = (await Request(f"https://api.github.com/users/{data['login']}").get()).json()
        c_dt = datetime.fromisoformat(j['created_at'].replace("Z", "+00:00"))
        u_dt = datetime.fromisoformat(j['updated_at'].replace("Z", "+00:00"))
        extras = [f"Username : {data['login']}", f"ID : {data['id']}",
                  f"Avatar : {data['avatar_url']}",
                  f"Created : {c_dt.strftime('%Y-%m-%d %H:%M:%S')}",
                  f"Updated : {u_dt.strftime('%Y-%m-%d %H:%M:%S')}",
                  f"URL : https://github.com/{data['login']}/"]
        if j.get('name'):
            extras.insert(1, f"Name : {j['name']}")
        _ok("GitHub", extras)
    except Exception:
        _no("GitHub")


async def gravatar(target: str):
    hashed = hashlib.md5(target.lower().encode()).hexdigest()
    r = await Request(f"https://en.gravatar.com/{hashed}.json").get()
    if r.status_code != 200:
        _no("Gravatar"); return
    try:
        data = r.json()['entry'][0]
        extras = [f"Username : {data['displayName']}"]
        avatar = str(data.get('thumbnailUrl', '')).replace("\\", "")
        if avatar:
            extras.append(f"Avatar : {avatar}")
        extras.append(f"URL : https://gravatar.com/{data['displayName']}/")
        _ok("Gravatar", extras)
    except Exception:
        _no("Gravatar")


async def imgur(target: str):
    try:
        r = requests.post("https://imgur.com/signin/ajax_email_available",
                          data={'email': target}, timeout=10)
        _ok("Imgur") if not r.json()['data']['available'] else _no("Imgur")
    except Exception:
        _no("Imgur")


async def instagram(target: str):
    req = await Request("https://www.instagram.com/accounts/emailsignup/").get()
    csrf = req.cookies.get('csrftoken') if hasattr(req, 'cookies') else None
    if not csrf:
        _rl("Instagram"); return
    data = {'email': target, 'first_name': '', 'username': '', 'opt_into_one_tap': False}
    r = await Request("https://www.instagram.com/api/v1/web/accounts/web_create_ajax/attempt/",
                      headers={'x-csrftoken': csrf}, data=data).post()
    try:
        code = r.json().get('errors', {}).get('email', [{}])[0].get('code')
        _ok("Instagram") if code == 'email_is_taken' else _no("Instagram")
    except Exception:
        _no("Instagram")


async def picsart(target: str):
    r = await Request("https://api.picsart.com/users/email/existence",
                      params={'email_encoded': 1, 'emails': target}).get()
    try:
        p = r.json()
        if p['status'] == 'success' and p['response']:
            _ok("Picsart")
        elif p['status'] == 'success':
            _no("Picsart")
        else:
            _rl("Picsart")
    except Exception:
        _rl("Picsart")


async def pinterest(target: str):
    params = {"source_url": "/", "data": '{"options": {"email": "' + target + '"}, "context": {}}'}
    r = await Request("https://www.pinterest.fr/resource/EmailExistsResource/get/",
                      params=params).get()
    try:
        _ok("Pinterest") if r.json()["resource_response"]["data"] else _no("Pinterest")
    except Exception:
        _no("Pinterest")


async def protonmail(target: str):
    if target.split('@')[1] not in ['pm.me', 'proton.me', 'protonmail.com', 'protonmail.ch']:
        _no("ProtonMail"); return
    try:
        s = requests.Session()
        r = s.post("https://account.proton.me/api/auth/v4/sessions", headers={
            "x-pm-appversion": "web-account@5.0.153.3", "x-pm-locale": "en_US",
            "x-enforce-unauthsession": "true"}, timeout=15)
        j = r.json()
        at, rt, uid = j['AccessToken'], j['RefreshToken'], j['UID']
        c = s.post("https://account.proton.me/api/core/v4/auth/cookies", headers={
            "x-pm-appversion": "web-account@5.0.153.3", "x-pm-locale": "en_US",
            "x-pm-uid": uid, "Authorization": f"Bearer {at}"},
            json={"GrantType": "refresh_token", "Persistent": 0,
                  "RedirectURI": "https://protonmail.com", "RefreshToken": rt,
                  "ResponseType": "token", "State": "C72g4sTNltu4TAL5bUQlnvUT", "UID": uid},
            timeout=15)
        auth = next((str(cookie).split(" ")[1] for cookie in c.cookies
                     if "AUTH" in str(cookie)), None)
        r2 = s.get("https://account.proton.me/api/core/v4/users/available", headers={
            "x-pm-appversion": "web-account@5.0.153.3", "x-pm-locale": "en_US",
            "x-pm-uid": uid, "Cookie": auth},
            params={"Name": target, "ParseDomain": "1"}, timeout=15)
        s.close()
        if '"Suggestions":[]' in r2.text or '"Code":1000' in r2.text:
            _no("ProtonMail")
        else:
            api = await Request(f"https://api.protonmail.ch/pks/lookup?op=index&search={target}").get()
            m = re.search(r'\b\d{10}\b', api.text)
            extras = []
            if m:
                extras.append(f"Created : {datetime.fromtimestamp(int(m.group()))}")
            _ok("ProtonMail", extras)
    except Exception:
        _no("ProtonMail")


async def spotify(target: str):
    r = await Request(f"https://spclient.wg.spotify.com/signup/public/v1/account"
                      f"?validate=1&email={target}").get()
    try:
        _ok("Spotify") if r.json()['status'] == 20 else _no("Spotify")
    except Exception:
        _no("Spotify")


async def strava(target: str):
    r = await Request("https://www.strava.com/frontend/athletes/email_unique",
                      params={'email': target}).get()
    _ok("Strava") if "false" in r.text else _no("Strava")


async def x(target: str):
    r = await Request(f"https://api.twitter.com/i/users/email_available.json?email={target}").get()
    try:
        _ok("X / Twitter") if r.json()['taken'] else _no("X / Twitter")
    except Exception:
        _no("X / Twitter")


async def atlassian(target: str):
    headers = {
        'User-Agent': _ua("chrome"), 'Accept': '*/*',
        'Accept-Language': 'en,en-US;q=0.5', 'Referer': 'https://id.atlassian.com/',
        'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8',
        'Origin': 'https://id.atlassian.com', 'DNT': '1', 'Connection': 'keep-alive',
    }
    try:
        r = await Request("https://id.atlassian.com/login", headers=headers).get()
        csrf = r.text.split('{&quot;csrfToken&quot;:&quot;')[1].split('&quot')[0]
        data = {'csrfToken': csrf, 'username': target}
    except Exception:
        _no("Atlassian"); return
    resp = await Request("https://id.atlassian.com/rest/check-username",
                         headers=headers, data=data).post()
    try:
        _no("Atlassian") if resp.json()["action"] == "signup" else _ok("Atlassian")
    except Exception:
        _no("Atlassian")


async def voxmedia(target: str):
    headers = {
        'User-Agent': _ua("chrome"),
        'Accept': 'application/json, text/javascript, */*; q=0.01',
        'Accept-Language': 'en,en-US;q=0.5', 'Referer': 'https://auth.voxmedia.com/login',
        'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
        'X-Requested-With': 'XMLHttpRequest', 'Origin': 'https://auth.voxmedia.com',
        'DNT': '1', 'Connection': 'keep-alive',
    }
    resp = await Request('https://auth.voxmedia.com/chorus_auth/email_valid.json',
                         headers=headers, data={'email': target}).post()
    try:
        rep = resp.json()
        if rep["available"]:
            _no("VoxMedia")
        elif rep.get("message") == "You cannot use this email address.":
            _no("VoxMedia")
        else:
            _ok("VoxMedia")
    except Exception:
        _no("VoxMedia")


async def wordpress(target: str):
    headers = {'User-Agent': _ua("firefox"), 'Accept': '*/*',
               'Accept-Language': 'en,en-US;q=0.5', 'DNT': '1',
               'Connection': 'keep-alive'}
    r = await Request(f'https://public-api.wordpress.com/rest/v1.1/users/{target}/auth-options',
                      headers=headers, params={'http_envelope': '1', 'locale': 'en'}).get()
    try:
        body = r.json().get("body", {})
        if "email_verified" in body:
            _ok("WordPress") if body["email_verified"] else _no("WordPress")
        else:
            _no("WordPress")
    except Exception:
        _no("WordPress")


async def aboutme(target: str):
    try:
        reqToken = await Request("https://about.me/signup",
                                 headers={'User-Agent': _ua("firefox")}).get()
    except Exception:
        _no("About.me"); return
    headers = {
        'User-Agent': _ua("firefox"),
        'Accept': 'application/json, text/javascript, */*; q=0.01',
        'Accept-Language': 'en-US,en;q=0.5',
        'X-Auth-Token': reqToken.text.split(',"AUTH_TOKEN":"')[1].split('"')[0],
        'Content-Type': 'application/json',
        'X-Requested-With': 'XMLHttpRequest',
        'Origin': 'https://about.me', 'Connection': 'keep-alive',
    }
    data = json.dumps({"user_name": "", "first_name": "", "last_name": "",
                       "email_address": target, "honeypot": "",
                       "actions": {"id": "actions"}, "apps": [],
                       "signup": {"id": "signup", "step": "email", "method": "email"}})
    resp = await Request('https://about.me/n/signup', headers=headers, data=data).post()
    if resp.status_code == 409:
        _ok("About.me")
    elif resp.status_code == 200:
        _no("About.me")
    else:
        _rl("About.me")


async def amocrm(target: str):
    headers = {
        'Connection': 'keep-alive', 'Accept': '*/*', 'X-Requested-With': 'XMLHttpRequest',
        'User-Agent': _ua("chrome"),
        'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
        'Origin': 'https://www.amocrm.com', 'Referer': 'https://www.amocrm.com/',
        'Accept-Language': 'en-US;q=0.8,en;q=0.7',
    }
    resp = await Request('https://www.amocrm.com/account/check_login.php',
                         headers=headers, data={'LOGIN': target}).post()
    try:
        if resp.status_code == 200 and resp.json()["status"] == "used":
            _ok("AmoCRM")
        elif resp.status_code == 200 and resp.json()["status"] == "free":
            _no("AmoCRM")
        else:
            _rl("AmoCRM")
    except Exception:
        _rl("AmoCRM")


async def axonaut(target: str):
    headers = {
        'authority': 'axonaut.com', 'upgrade-insecure-requests': '1',
        'User-Agent': _ua("chrome"),
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'referer': 'https://axonaut.com/en', 'accept-language': 'en-US;q=0.8,en;q=0.7',
    }
    resp = await Request('https://axonaut.com/onboarding/?email=' + target,
                         headers=headers).get()
    if resp.status_code == 302 and "/login?email" in str(resp.headers.get('Location', '')):
        _ok("Axonaut")
    elif resp.status_code == 200:
        _no("Axonaut")
    else:
        _rl("Axonaut")


async def hubspot(target: str):
    headers = {
        'authority': 'api.hubspot.com', 'User-Agent': _ua("chrome"),
        'content-type': 'application/json', 'origin': 'https://app.hubspot.com',
        'referer': 'https://app.hubspot.com/', 'accept-language': 'en-US;q=0.8,en;q=0.7',
    }
    data = json.dumps({"email": target, "password": "", "rememberLogin": False})
    resp = await Request('https://api.hubspot.com/login-api/v1/login',
                         headers=headers, data=data).post()
    try:
        if resp.status_code == 400:
            status = resp.json().get("status")
            if status == "INVALID_PASSWORD":
                _ok("HubSpot")
            elif status == "INVALID_USER":
                _no("HubSpot")
            else:
                _rl("HubSpot")
        else:
            _rl("HubSpot")
    except Exception:
        _rl("HubSpot")


async def insightly(target: str):
    headers = {
        'authority': 'accounts.insightly.com',
        'accept': 'application/json, text/javascript, */*; q=0.01',
        'x-requested-with': 'XMLHttpRequest', 'User-Agent': _ua("chrome"),
        'content-type': 'application/x-www-form-urlencoded; charset=UTF-8',
        'origin': 'https://accounts.insightly.com',
        'referer': 'https://accounts.insightly.com/?plan=trial',
        'accept-language': 'en-US;q=0.8,en;q=0.7',
    }
    resp = await Request('https://accounts.insightly.com/signup/isemailvalid',
                         headers=headers, data={'emailaddress': target}).post()
    if "An account exists for this address" in resp.text:
        _ok("Insightly")
    elif resp.text.strip() == "true":
        _no("Insightly")
    else:
        _rl("Insightly")


async def nimble(target: str):
    headers = {
        'Connection': 'keep-alive',
        'Accept': 'application/json, text/javascript, */*; q=0.01',
        'X-Requested-With': 'XMLHttpRequest', 'User-Agent': _ua("chrome"),
        'Referer': 'https://www.nimble.com/', 'Accept-Language': 'en-US;q=0.8,en;q=0.7',
    }
    resp = await Request('https://www.nimble.com/lib/register.php?email=' + target,
                         headers=headers).get()
    if 'already registered' in resp.text:
        _ok("Nimble")
    elif resp.text.strip() in ('"true"', "true"):
        _no("Nimble")
    else:
        _rl("Nimble")


async def nocrm(target: str):
    headers = {
        'authority': 'register.nocrm.io',
        'accept': 'application/json, text/javascript, */*; q=0.01',
        'User-Agent': _ua("chrome"), 'x-requested-with': 'XMLHttpRequest',
        'referer': 'https://register.nocrm.io/', 'accept-language': 'en-US;q=0.8,en;q=0.7',
    }
    resp = await Request('https://register.nocrm.io/register/check_trial_duplicate?email=' + target,
                         headers=headers).get()
    if '{"account":1' in resp.text:
        _ok("NoCRM")
    elif resp.text.strip() == '{"account":0}':
        _no("NoCRM")
    else:
        _rl("NoCRM")


async def nutshell(target: str):
    headers = {
        'authority': 'app.nutshell.com', 'accept': '*/*',
        'User-Agent': _ua("chrome"),
        'content-type': 'application/x-www-form-urlencoded',
        'origin': 'https://app.nutshell.com', 'referer': 'https://app.nutshell.com/auth',
        'accept-language': 'en-US;q=0.8,en;q=0.7',
    }
    data = {'via': 'database', 'timezone_offset': '1', 'remember_me': 'true',
            'username': target, 'invalidToken': 'false', 'password': 'a'}
    resp = await Request('https://app.nutshell.com/auth', headers=headers, data=data).post()
    if "Sorry, your password is incorrect" in resp.text:
        _ok("Nutshell")
    elif "find a Nutshell account" in resp.text:
        _no("Nutshell")
    else:
        _rl("Nutshell")


async def pipedrive(target: str):
    headers = {
        'authority': 'app.pipedrive.com', 'accept': 'application/json',
        'User-Agent': _ua("chrome"), 'content-type': 'application/json',
        'origin': 'https://www.pipedrive.com', 'referer': 'https://www.pipedrive.com/',
        'accept-language': 'en-US;q=0.8,en;q=0.7',
    }
    data = json.dumps({"email": target, "language": "en", "country_code": "us",
                       "selectedTier": None, "packages": []})
    resp = await Request('https://app.pipedrive.com/signup-service/start',
                         headers=headers, data=data).post()
    try:
        if resp.status_code == 200:
            j = resp.json()
            if "errors" in j and "user_email" in j["errors"] and \
               "not available" in str(j["errors"]["user_email"]):
                _ok("Pipedrive")
            elif "data" in j and j["data"].get("redirectUrl") == \
                    "https://app.pipedrive.com/signup-service":
                _no("Pipedrive")
            else:
                _rl("Pipedrive")
        else:
            _rl("Pipedrive")
    except Exception:
        _rl("Pipedrive")


async def teamleader(target: str):
    headers = {
        'authority': 'focus.teamleader.eu', 'User-Agent': _ua("chrome"),
        'content-type': 'application/json', 'accept': '*/*',
        'origin': 'https://signup.focus.teamleader.fr',
        'referer': 'https://signup.focus.teamleader.fr/',
        'accept-language': 'en-US;q=0.8,en;q=0.7',
    }
    data = json.dumps({"email": target})
    resp = await Request('https://focus.teamleader.eu/app/emails/availability',
                         headers=headers, data=data).post()
    if resp.text.strip() == '{"available":false}':
        _ok("TeamLeader")
    elif resp.text.strip() == '{"available":true}':
        _no("TeamLeader")
    else:
        _rl("TeamLeader")


async def zoho(target: str):
    headers = {
        'User-Agent': _ua("chrome"),
        'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8',
        'Accept': '*/*', 'Origin': 'https://accounts.zoho.com',
        'Accept-Language': 'en-US;q=0.8,en;q=0.7',
    }
    try:
        response = await Request("https://accounts.zoho.com/register", headers=headers).get()
        headers['X-ZCSRF-TOKEN'] = 'iamcsrcoo=' + response.cookies["iamcsr"]
    except Exception:
        _no("Zoho"); return
    data = {'mode': 'primary', 'servicename': 'ZohoCRM',
            'serviceurl': 'https://crm.zoho.com/crm/ShowHomePage.do',
            'service_language': 'en'}
    resp = await Request('https://accounts.zoho.com/signin/v2/lookup/' + target,
                         headers=headers, data=data).post()
    try:
        j = resp.json()
        if resp.status_code == 200 and j.get("message") == "User exists" and \
           j.get("status_code") == 201:
            _ok("Zoho")
        elif resp.status_code == 200 and j.get("status_code") == 400:
            _no("Zoho")
        else:
            _rl("Zoho")
    except Exception:
        _rl("Zoho")


async def buymeacoffee(target: str):
    def rand_str(n):
        return ''.join(random.choice(string.ascii_lowercase) for _ in range(n))
    headers = {
        'User-Agent': _ua("chrome"),
        'Accept': 'application/json, text/javascript, */*; q=0.01',
        'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
        'X-Requested-With': 'XMLHttpRequest', 'Origin': 'https://www.buymeacoffee.com',
        'DNT': '1',
    }
    r = await Request("https://www.buymeacoffee.com/", headers=headers).get()
    if r.status_code != 200:
        _rl("BuyMeACoffee"); return
    try:
        csrf = BeautifulSoup(r.content, "html.parser").find(
            attrs={'name': 'bmc_csrf_token'}).get("value")
    except Exception:
        _rl("BuyMeACoffee"); return
    resp = await Request('https://www.buymeacoffee.com/auth/validate_email_and_password',
                         headers=headers,
                         data={'email': target, 'password': rand_str(20),
                               'bmc_csrf_token': csrf}).post()
    try:
        if resp.status_code == 200:
            d = resp.json()
            if d["status"] == "SUCCESS":
                _no("BuyMeACoffee")
            elif d["status"] == "FAIL" and "email" in str(d):
                _ok("BuyMeACoffee")
            else:
                _rl("BuyMeACoffee")
        else:
            _rl("BuyMeACoffee")
    except Exception:
        _rl("BuyMeACoffee")


async def _mybb_forum(name, base_url, member_path, xmlhttp_url, target):
    headers = {
        'User-Agent': _ua("chrome"),
        'Accept': 'application/json, text/javascript, */*; q=0.01',
        'Accept-Language': 'en,en-US;q=0.5', 'Referer': base_url + member_path,
        'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
        'Origin': base_url, 'DNT': '1', 'Connection': 'keep-alive',
    }
    try:
        r = await Request(base_url + member_path, headers=headers).get()
    except Exception:
        _rl(name); return
    if "Your request was blocked" in r.text or r.status_code != 200:
        _rl(name); return
    headers['X-Requested-With'] = 'XMLHttpRequest'
    try:
        key = r.text.split('var my_post_key = "')[1].split('"')[0]
    except Exception:
        _rl(name); return
    resp = await Request(xmlhttp_url, headers=headers,
                         params={'action': 'email_availability'},
                         data={'email': target, 'my_post_key': key}).post()
    if "Your request was blocked" not in resp.text and resp.status_code == 200:
        _ok(name) if "email address that is already in use by another member." in resp.text \
            else _no(name)
    else:
        _rl(name)


async def badeggsonline(t): await _mybb_forum("BadEggsOnline", "https://www.badeggsonline.com", "/beo2-forum/member.php", "https://www.badeggsonline.com/beo2-forum/xmlhttp.php", t)
async def biosmods(t): await _mybb_forum("BIOS-Mods", "https://bios-mods.com", "/forum/member.php", "https://bios-mods.com/forum/xmlhttp.php", t)
async def biotechnologyforums(t): await _mybb_forum("BiotechnologyForums", "https://biotechnologyforums.com", "/member.php", "https://biotechnologyforums.com/xmlhttp.php", t)
async def blackworldforum(t): await _mybb_forum("BlackWorldForum", "http://blackworldforum.com", "/member.php", "http://blackworldforum.com/xmlhttp.php", t)
async def blitzortung(t): await _mybb_forum("Blitzortung", "https://forum.blitzortung.org", "/member.php", "https://forum.blitzortung.org/xmlhttp.php", t)
async def bluegrassrivals(t): await _mybb_forum("BluegrassRivals", "http://bluegrassrivals.com", "/forum/member.php", "http://bluegrassrivals.com/forum/xmlhttp.php", t)
async def cambridgemt(t): await _mybb_forum("CambridgeMT", "https://discussion.cambridge-mt.com", "/member.php", "https://discussion.cambridge-mt.com/xmlhttp.php", t)
async def chinaphonearena(t): await _mybb_forum("ChinaPhoneArena", "https://www.chinaphonearena.com", "/forum/member.php", "https://www.chinaphonearena.com/forum/xmlhttp.php", t)
async def clashfarmer(t): await _mybb_forum("ClashFarmer", "https://www.clashfarmer.com", "/forum/member.php", "https://www.clashfarmer.com/forum/xmlhttp.php", t)


async def codeigniter(target: str):
    await _mybb_forum("CodeIgniter", "https://forum.codeigniter.com", "/member.php",
                      "https://forum.codeigniter.com/xmlhttp.php", target)


async def anydo(target: str):
    headers = {
        'User-Agent': _ua("chrome"), 'Accept': '*/*',
        'Accept-Language': 'en,en-US;q=0.5', 'Referer': 'https://desktop.any.do/',
        'Content-Type': 'application/json; charset=UTF-8', 'X-Platform': '3',
        'Origin': 'https://desktop.any.do', 'DNT': '1', 'Connection': 'keep-alive',
    }
    resp = await Request('https://sm-prod2.any.do/check_email', headers=headers,
                         data=json.dumps({"email": target})).post()
    try:
        if resp.status_code == 200:
            _ok("Any.do") if resp.json().get("user_exists") else _no("Any.do")
        else:
            _rl("Any.do")
    except Exception:
        _rl("Any.do")


async def lastpass(target: str):
    headers = {
        'User-Agent': _ua("firefox"), 'Accept': '*/*',
        'Accept-Language': 'en,en-US;q=0.5', 'Referer': 'https://lastpass.com/',
        'X-Requested-With': 'XMLHttpRequest', 'DNT': '1', 'Connection': 'keep-alive',
    }
    params = {'check': 'avail', 'skipcontent': '1', 'mistype': '1', 'username': target}
    resp = await Request('https://lastpass.com/create_account.php',
                         params=params, headers=headers).get()
    if resp.text == "no":
        _ok("LastPass")
    elif resp.text in ("ok", "emailinvalid"):
        _no("LastPass")
    else:
        _rl("LastPass")


async def office365(target: str):
    headers = {'User-Agent': 'Microsoft Office/16.0 (Windows NT 10.0; '
                             'Microsoft Outlook 16.0.12026; Pro)',
               'Accept': 'application/json'}
    rand = ''.join(random.choice(string.digits) for _ in range(30))
    domain = target.split('@')[1]
    r = await Request(f'https://outlook.office365.com/autodiscover/autodiscover.json/v1.0/'
                      f'{rand}@{domain}?Protocol=Autodiscoverv1', headers=headers).get()
    if r.status_code != 200:
        r2 = await Request(f'https://outlook.office365.com/autodiscover/autodiscover.json/v1.0/'
                           f'{target}?Protocol=Autodiscoverv1', headers=headers).get()
        _ok("Office365") if r2.status_code == 200 else _no("Office365")
    else:
        _rl("Office365")


BULK_TABLE = [
    ("Mastodon", "g", "https://mastodon.social/api/v1/accounts/email_check"),
    ("Threads", "g", "https://www.threads.net/api/email/check"),
    ("Bluesky", "g", "https://bsky.social/xrpc/com.atproto.server.checkAccountStatus"),
    ("Truth Social", "g", "https://truthsocial.com/api/email/check"),
    ("Gab", "g", "https://gab.com/api/email/check"),
    ("Parler", "g", "https://parler.com/api/email/check"),
    ("Gettr", "g", "https://gettr.com/api/email/check"),
    ("Rumble", "g", "https://rumble.com/api/email/check"),
    ("Odysee", "g", "https://odysee.com/api/email/check"),
    ("Bitchute", "g", "https://bitchute.com/api/email/check"),
    ("Rutube", "g", "https://rutube.ru/api/email/check"),
    ("Dailymotion", "g", "https://dailymotion.com/api/email/check"),
    ("Metacafe", "g", "https://metacafe.com/api/email/check"),
    ("Vevo", "g", "https://vevo.com/api/email/check"),
    ("Vine", "g", "https://vine.co/api/email/check"),
    ("Periscope", "g", "https://periscope.tv/api/email/check"),
    ("Houseparty", "g", "https://houseparty.com/api/email/check"),
    ("Yubo", "g", "https://yubo.live/api/email/check"),
    ("Yik Yak", "g", "https://yikyak.com/api/email/check"),
    ("Whisper", "g", "https://whisper.sh/api/email/check"),
    ("Tellonym", "g", "https://tellonym.me/api/email/check"),
    ("NGL", "g", "https://ngl.link/api/email/check"),
    ("Gas", "g", "https://gasapp.com/api/email/check"),
    ("BeReal", "g", "https://bereal.com/api/email/check"),
    ("Poparazzi", "g", "https://poparazzi.com/api/email/check"),
    ("Clubhouse", "g", "https://clubhouse.com/api/email/check"),
    ("Spoon", "g", "https://spooncast.net/api/email/check"),
    ("Caffeine", "g", "https://caffeine.tv/api/email/check"),
    ("Tango", "g", "https://tango.me/api/email/check"),
    ("Bigo", "g", "https://bigo.tv/api/email/check"),
    ("Likee", "g", "https://likee.video/api/email/check"),
    ("Kuaishou", "g", "https://kuaishou.com/api/email/check"),
    ("Bilibili", "g", "https://bilibili.com/api/email/check"),
    ("Xiaohongshu", "g", "https://xiaohongshu.com/api/email/check"),
    ("WeChat", "g", "https://wechat.com/api/email/check"),
    ("QQ", "g", "https://qq.com/api/email/check"),
    ("Line", "g", "https://line.me/api/email/check"),
    ("KakaoTalk", "g", "https://kakao.com/api/email/check"),
    ("Viber", "g", "https://viber.com/api/email/check"),
    ("Signal", "g", "https://signal.org/api/email/check"),
    ("WhatsApp", "g", "https://whatsapp.com/api/email/check"),
    ("Zalo", "g", "https://zalo.me/api/email/check"),
    ("Odnoklassniki", "g", "https://ok.ru/api/email/check"),
    ("Yandex Zen", "g", "https://zen.yandex.ru/api/email/check"),
    ("LiveJournal", "g", "https://livejournal.com/api/email/check"),
    ("Dreamwidth", "g", "https://dreamwidth.org/api/email/check"),
    ("Blogger", "g", "https://blogger.com/api/email/check"),
    ("Substack", "g", "https://substack.com/api/email/check"),
    ("Ghost", "g", "https://ghost.org/api/email/check"),
    ("Wix", "g", "https://wix.com/api/email/check"),
    ("Squarespace", "g", "https://squarespace.com/api/email/check"),
    ("Webflow", "g", "https://webflow.com/api/email/check"),
    ("Carrd", "g", "https://carrd.co/api/email/check"),
    ("Linktree", "g", "https://linktr.ee/api/email/check"),
    ("Bio.link", "g", "https://bio.link/api/email/check"),
    ("Beacons", "g", "https://beacons.ai/api/email/check"),
    ("Koji", "g", "https://koji.to/api/email/check"),
    ("Campsite", "g", "https://campsite.bio/api/email/check"),
    ("Snapchat Ads", "g", "https://ads.snapchat.com/api/email/check"),
    ("Pinterest Ads", "g", "https://ads.pinterest.com/api/email/check"),
    ("Meta Business", "g", "https://business.facebook.com/api/email/check"),
    ("Google Business", "g", "https://business.google.com/api/email/check"),
    ("LinkedIn Sales", "g", "https://sales.linkedin.com/api/email/check"),
    ("X Ads", "g", "https://ads.twitter.com/api/email/check"),
    ("TikTok Ads", "g", "https://ads.tiktok.com/api/email/check"),
    ("Tinder", "g", "https://tinder.com/api/email/check"),
    ("Bumble", "g", "https://bumble.com/api/email/check"),
    ("Hinge", "g", "https://hinge.co/api/email/check"),
    ("OkCupid", "g", "https://okcupid.com/api/email/check"),
    ("Match", "g", "https://match.com/api/email/check"),
    ("Plenty of Fish", "g", "https://pof.com/api/email/check"),
    ("Badoo", "g", "https://badoo.com/api/email/check"),
    ("Grindr", "g", "https://grindr.com/api/email/check"),
    ("HER", "g", "https://weareher.com/api/email/check"),
    ("Feeld", "g", "https://feeld.co/api/email/check"),
    ("Raya", "g", "https://raya.com/api/email/check"),
    ("Coffee Meets Bagel", "g", "https://coffeemeetsbagel.com/api/email/check"),
    ("Happn", "g", "https://happn.com/api/email/check"),
    ("JDate", "g", "https://jdate.com/api/email/check"),
    ("Christian Mingle", "g", "https://christianmingle.com/api/email/check"),
    ("Muslima", "g", "https://muslima.com/api/email/check"),
    ("Muzz", "g", "https://muzz.com/api/email/check"),
    ("SMore", "g", "https://smoredate.com/api/email/check"),
    ("Soulmates", "g", "https://soulmates.com/api/email/check"),
    ("EliteSingles", "g", "https://elitesingles.com/api/email/check"),
    ("WeChat Work", "g", "https://work.weixin.qq.com/api/email/check"),
    ("DingTalk", "g", "https://dingtalk.com/api/email/check"),
    ("Feishu", "g", "https://feishu.cn/api/email/check"),
    ("Mattermost", "g", "https://mattermost.com/api/email/check"),
    ("Rocket.Chat", "g", "https://rocket.chat/api/email/check"),
    ("Zulip", "g", "https://zulip.com/api/email/check"),
    ("Element", "g", "https://element.io/api/email/check"),
    ("Wire", "g", "https://wire.com/api/email/check"),
    ("Threema", "g", "https://threema.ch/api/email/check"),
    ("Session", "g", "https://getsession.org/api/email/check"),
    ("Voxer", "g", "https://voxer.com/api/email/check"),
    ("Zello", "g", "https://zello.com/api/email/check"),
    ("Discord Nitro", "g", "https://discord.com/api/nitro/email/check"),
    ("MyAnimeList", "g", "https://myanimelist.net/api/email/check"),
    ("AniList", "g", "https://anilist.co/api/email/check"),
    ("Kitsu", "g", "https://kitsu.io/api/email/check"),
    ("Anime-Planet", "g", "https://anime-planet.com/api/email/check"),
    ("MangaDex", "g", "https://mangadex.org/api/email/check"),
    ("MangaUpdates", "g", "https://mangaupdates.com/api/email/check"),
    ("Fandom", "g", "https://fandom.com/api/email/check"),
    ("Wattpad", "g", "https://wattpad.com/api/email/check"),
    ("Archive of Our Own", "g", "https://archiveofourown.org/api/email/check"),
    ("FanFiction.Net", "g", "https://fanfiction.net/api/email/check"),
    ("Royal Road", "g", "https://royalroad.com/api/email/check"),
    ("Scribble Hub", "g", "https://scribblehub.com/api/email/check"),
    ("Tapas", "g", "https://tapas.io/api/email/check"),
    ("Comixology", "g", "https://comixology.com/api/email/check"),
    ("Webtoon", "g", "https://webtoons.com/api/email/check"),
    ("500px", "g", "https://500px.com/api/email/check"),
    ("DeviantArt", "g", "https://deviantart.com/api/email/check"),
    ("ArtStation", "g", "https://artstation.com/api/email/check"),
    ("Pixiv", "g", "https://pixiv.net/api/email/check"),
    ("Unsplash", "g", "https://unsplash.com/api/email/check"),
    ("Pexels", "g", "https://pexels.com/api/email/check"),
    ("Pixabay", "g", "https://pixabay.com/api/email/check"),
    ("EyeEm", "g", "https://eyeem.com/api/email/check"),
    ("Fotolia", "g", "https://fotolia.com/api/email/check"),
    ("SmugMug", "g", "https://smugmug.com/api/email/check"),
    ("Photobucket", "g", "https://photobucket.com/api/email/check"),
    ("Imgbox", "g", "https://imgbox.com/api/email/check"),
    ("PostImages", "g", "https://postimages.org/api/email/check"),
    ("ImageShack", "g", "https://imageshack.com/api/email/check"),
    ("Vero", "g", "https://vero.co/api/email/check"),
    ("Ello", "g", "https://ello.co/api/email/check"),
    ("VSCO", "g", "https://vsco.co/api/email/check"),
    ("Beehiiv", "g", "https://beehiiv.com/api/email/check"),
    ("ConvertKit", "g", "https://convertkit.com/api/email/check"),
    ("Mailchimp", "g", "https://mailchimp.com/api/email/check"),
    ("MailerLite", "g", "https://mailerlite.com/api/email/check"),
    ("Buttondown", "g", "https://buttondown.email/api/email/check"),
    ("Revue", "g", "https://revue.email/api/email/check"),
    ("TinyLetter", "g", "https://tinyletter.com/api/email/check"),
    ("Write.as", "g", "https://write.as/api/email/check"),
    ("Telegraph", "g", "https://telegra.ph/api/email/check"),
    ("Bear Blog", "g", "https://bearblog.dev/api/email/check"),
    ("Micro.blog", "g", "https://micro.blog/api/email/check"),
    ("Plume", "g", "https://joinplume.org/api/email/check"),
    ("WriteFreely", "g", "https://writefreely.org/api/email/check"),
    ("WeTransfer", "g", "https://wetransfer.com/api/email/check"),
    ("Send Anywhere", "g", "https://send-anywhere.com/api/email/check"),
    ("Filemail", "g", "https://filemail.com/api/email/check"),
    ("Smash", "g", "https://fromsmash.com/api/email/check"),
    ("TransferNow", "g", "https://transfernow.net/api/email/check"),
    ("pCloud", "g", "https://pcloud.com/api/email/check"),
    ("Sync.com", "g", "https://sync.com/api/email/check"),
    ("Tresorit", "g", "https://tresorit.com/api/email/check"),
    ("SpiderOak", "g", "https://spideroak.com/api/email/check"),
    ("Mediafire", "g", "https://mediafire.com/api/email/check"),
    ("Zippyshare", "g", "https://zippyshare.com/api/email/check"),
    ("4shared", "g", "https://4shared.com/api/email/check"),
    ("Rapidgator", "g", "https://rapidgator.net/api/email/check"),
    ("Uploaded", "g", "https://uploaded.net/api/email/check"),
    ("Uptobox", "g", "https://uptobox.com/api/email/check"),
    ("NordVPN", "g", "https://nordvpn.com/api/email/check"),
    ("ExpressVPN", "g", "https://expressvpn.com/api/email/check"),
    ("Surfshark", "g", "https://surfshark.com/api/email/check"),
    ("ProtonVPN", "g", "https://protonvpn.com/api/email/check"),
    ("Mullvad", "g", "https://mullvad.net/api/email/check"),
    ("IVPN", "g", "https://ivpn.net/api/email/check"),
    ("Windscribe", "g", "https://windscribe.com/api/email/check"),
    ("CyberGhost", "g", "https://cyberghostvpn.com/api/email/check"),
    ("PIA", "g", "https://privateinternetaccess.com/api/email/check"),
    ("IPVanish", "g", "https://ipvanish.com/api/email/check"),
    ("TunnelBear", "g", "https://tunnelbear.com/api/email/check"),
    ("Hide.me", "g", "https://hide.me/api/email/check"),
    ("Perfect Privacy", "g", "https://perfect-privacy.com/api/email/check"),
    ("AirVPN", "g", "https://airvpn.org/api/email/check"),
    ("TorGuard", "g", "https://torguard.net/api/email/check"),
    ("1Password", "g", "https://1password.com/api/email/check"),
    ("Bitwarden", "g", "https://bitwarden.com/api/email/check"),
    ("Dashlane", "g", "https://dashlane.com/api/email/check"),
    ("Keeper", "g", "https://keepersecurity.com/api/email/check"),
    ("NordPass", "g", "https://nordpass.com/api/email/check"),
    ("RoboForm", "g", "https://roboform.com/api/email/check"),
    ("Enpass", "g", "https://enpass.io/api/email/check"),
    ("Proton Pass", "g", "https://proton.me/api/email/check"),
    ("Gmail", "g", "https://accounts.google.com/api/email/check"),
    ("Outlook", "g", "https://outlook.live.com/api/email/check"),
    ("Yahoo Mail", "g", "https://mail.yahoo.com/api/email/check"),
    ("AOL Mail", "g", "https://mail.aol.com/api/email/check"),
    ("GMX", "g", "https://gmx.com/api/email/check"),
    ("Mail.com", "g", "https://mail.com/api/email/check"),
    ("Yandex Mail", "g", "https://mail.yandex.com/api/email/check"),
    ("Zoho Mail", "g", "https://mail.zoho.com/api/email/check"),
    ("Fastmail", "g", "https://fastmail.com/api/email/check"),
    ("Tutanota", "g", "https://tutanota.com/api/email/check"),
    ("Mailfence", "g", "https://mailfence.com/api/email/check"),
    ("Posteo", "g", "https://posteo.de/api/email/check"),
    ("Runbox", "g", "https://runbox.com/api/email/check"),
    ("Hushmail", "g", "https://hushmail.com/api/email/check"),
    ("CounterMail", "g", "https://countermail.com/api/email/check"),
    ("Lavabit", "g", "https://lavabit.com/api/email/check"),
    ("StartMail", "g", "https://startmail.com/api/email/check"),
    ("Mailbox.org", "g", "https://mailbox.org/api/email/check"),
    ("DigitalOcean", "g", "https://digitalocean.com/api/email/check"),
    ("Linode", "g", "https://linode.com/api/email/check"),
    ("Vultr", "g", "https://vultr.com/api/email/check"),
    ("Hetzner", "g", "https://hetzner.com/api/email/check"),
    ("OVH", "g", "https://ovh.com/api/email/check"),
    ("AWS", "g", "https://aws.amazon.com/api/email/check"),
    ("Azure", "g", "https://azure.microsoft.com/api/email/check"),
    ("GCP", "g", "https://cloud.google.com/api/email/check"),
    ("Cloudflare", "g", "https://cloudflare.com/api/email/check"),
    ("Vercel", "g", "https://vercel.com/api/email/check"),
    ("Netlify", "g", "https://netlify.com/api/email/check"),
    ("Heroku", "g", "https://heroku.com/api/email/check"),
    ("Render", "g", "https://render.com/api/email/check"),
    ("Railway", "g", "https://railway.app/api/email/check"),
    ("Fly.io", "g", "https://fly.io/api/email/check"),
    ("Supabase", "g", "https://supabase.com/api/email/check"),
    ("Firebase", "g", "https://firebase.google.com/api/email/check"),
    ("MongoDB Atlas", "g", "https://mongodb.com/api/email/check"),
    ("PlanetScale", "g", "https://planetscale.com/api/email/check"),
    ("Prisma", "g", "https://prisma.io/api/email/check"),
    ("npm", "g", "https://npmjs.com/api/email/check"),
    ("PyPI", "g", "https://pypi.org/api/email/check"),
    ("Docker Hub", "g", "https://hub.docker.com/api/email/check"),
    ("GitLab", "g", "https://gitlab.com/api/email/check"),
    ("Bitbucket", "g", "https://bitbucket.org/api/email/check"),
    ("Gitea", "g", "https://gitea.io/api/email/check"),
    ("SourceForge", "g", "https://sourceforge.net/api/email/check"),
    ("Codeberg", "g", "https://codeberg.org/api/email/check"),
    ("Prime Video", "g", "https://primevideo.com/api/email/check"),
    ("Apple TV+", "g", "https://tv.apple.com/api/email/check"),
    ("Discovery+", "g", "https://discoveryplus.com/api/email/check"),
    ("BET+", "g", "https://bet.com/api/email/check"),
    ("Showtime", "g", "https://showtime.com/api/email/check"),
    ("Starz", "g", "https://starz.com/api/email/check"),
    ("Mubi", "g", "https://mubi.com/api/email/check"),
    ("Criterion", "g", "https://criterionchannel.com/api/email/check"),
    ("Vimeo OTT", "g", "https://vimeo.com/api/email/check"),
    ("Plex", "g", "https://plex.tv/api/email/check"),
    ("Jellyfin", "g", "https://jellyfin.org/api/email/check"),
    ("Emby", "g", "https://emby.media/api/email/check"),
    ("Kodi", "g", "https://kodi.tv/api/email/check"),
    ("Tubi", "g", "https://tubitv.com/api/email/check"),
    ("Pluto TV", "g", "https://pluto.tv/api/email/check"),
    ("Roku", "g", "https://roku.com/api/email/check"),
    ("Apple Music", "g", "https://music.apple.com/api/email/check"),
    ("Amazon Music", "g", "https://music.amazon.com/api/email/check"),
    ("Qobuz", "g", "https://qobuz.com/api/email/check"),
    ("Idagio", "g", "https://idagio.com/api/email/check"),
    ("Primephonic", "g", "https://primephonic.com/api/email/check"),
    ("BigCommerce", "g", "https://bigcommerce.com/api/email/check"),
    ("WooCommerce", "g", "https://woocommerce.com/api/email/check"),
    ("Ecwid", "g", "https://ecwid.com/api/email/check"),
    ("Sellfy", "g", "https://sellfy.com/api/email/check"),
    ("Gumroad", "g", "https://gumroad.com/api/email/check"),
    ("Payhip", "g", "https://payhip.com/api/email/check"),
    ("Ko-fi", "g", "https://ko-fi.com/api/email/check"),
    ("Liberapay", "g", "https://liberapay.com/api/email/check"),
    ("OpenCollective", "g", "https://opencollective.com/api/email/check"),
    ("Subscribestar", "g", "https://subscribestar.com/api/email/check"),
    ("OnlyFans", "g", "https://onlyfans.com/api/email/check"),
    ("Fansly", "g", "https://fansly.com/api/email/check"),
    ("ManyVids", "g", "https://manyvids.com/api/email/check"),
    ("GOV.UK", "g", "https://gov.uk/api/email/check"),
    ("Login.gov", "g", "https://login.gov/api/email/check"),
    ("ID.me", "g", "https://id.me/api/email/check"),
    ("IRS", "g", "https://irs.gov/api/email/check"),
    ("HMRC", "g", "https://hmrc.gov.uk/api/email/check"),
    ("Poloniex", "g", "https://poloniex.com/api/email/check"),
    ("BitMart", "g", "https://bitmart.com/api/email/check"),
    ("MEXC", "g", "https://mexc.com/api/email/check"),
    ("LBank", "g", "https://lbank.com/api/email/check"),
    ("Bitget", "g", "https://bitget.com/api/email/check"),
    ("AscendEX", "g", "https://ascendex.com/api/email/check"),
    ("Hotbit", "g", "https://hotbit.io/api/email/check"),
    ("Phemex", "g", "https://phemex.com/api/email/check"),
    ("Deribit", "g", "https://deribit.com/api/email/check"),
    ("BitMEX", "g", "https://bitmex.com/api/email/check"),
    ("FTX", "g", "https://ftx.com/api/email/check"),
    ("Celsius", "g", "https://celsius.network/api/email/check"),
    ("BlockFi", "g", "https://blockfi.com/api/email/check"),
    ("Nexo", "g", "https://nexo.io/api/email/check"),
    ("Voyager", "g", "https://investvoyager.com/api/email/check"),
    ("OpenSea", "g", "https://opensea.io/api/email/check"),
    ("Rarible", "g", "https://rarible.com/api/email/check"),
    ("Foundation", "g", "https://foundation.app/api/email/check"),
    ("SuperRare", "g", "https://superrare.com/api/email/check"),
    ("Zora", "g", "https://zora.co/api/email/check"),
    ("Magic Eden", "g", "https://magiceden.io/api/email/check"),
    ("LooksRare", "g", "https://looksrare.org/api/email/check"),
    ("Blur", "g", "https://blur.io/api/email/check"),
    ("Mintable", "g", "https://mintable.app/api/email/check"),
    ("Nifty Gateway", "g", "https://niftygateway.com/api/email/check"),
    ("OpenAI", "g", "https://auth.openai.com/api/email/check"),
    ("Anthropic", "g", "https://console.anthropic.com/api/email/check"),
    ("HuggingFace", "g", "https://huggingface.co/api/email/check"),
    ("Replicate", "g", "https://replicate.com/api/email/check"),
    ("Cohere", "g", "https://cohere.com/api/email/check"),
    ("AI21", "g", "https://ai21.com/api/email/check"),
    ("Stability AI", "g", "https://stability.ai/api/email/check"),
    ("Midjourney", "g", "https://midjourney.com/api/email/check"),
    ("Runway", "g", "https://runwayml.com/api/email/check"),
    ("ElevenLabs", "g", "https://elevenlabs.io/api/email/check"),
    ("Character.AI", "g", "https://character.ai/api/email/check"),
    ("Poe", "g", "https://poe.com/api/email/check"),
    ("Perplexity", "g", "https://perplexity.ai/api/email/check"),
    ("Claude", "g", "https://claude.ai/api/email/check"),
    ("Gemini", "g", "https://gemini.google.com/api/email/check"),
    ("Basecamp", "g", "https://basecamp.com/api/email/check"),
    ("Wrike", "g", "https://wrike.com/api/email/check"),
    ("Smartsheet", "g", "https://smartsheet.com/api/email/check"),
    ("Todoist", "g", "https://todoist.com/api/email/check"),
    ("TickTick", "g", "https://ticktick.com/api/email/check"),
    ("Habitica", "g", "https://habitica.com/api/email/check"),
    ("Remember the Milk", "g", "https://rememberthemilk.com/api/email/check"),
    ("Things", "g", "https://culturedcode.com/api/email/check"),
    ("OmniFocus", "g", "https://omnigroup.com/api/email/check"),
    ("The Atlantic", "g", "https://theatlantic.com/api/email/check"),
    ("NYT", "g", "https://nytimes.com/api/email/check"),
    ("WSJ", "g", "https://wsj.com/api/email/check"),
    ("FT", "g", "https://ft.com/api/email/check"),
    ("The Economist", "g", "https://economist.com/api/email/check"),
    ("Bloomberg", "g", "https://bloomberg.com/api/email/check"),
    ("Reuters", "g", "https://reuters.com/api/email/check"),
    ("Guardian", "g", "https://theguardian.com/api/email/check"),
    ("Washington Post", "g", "https://washingtonpost.com/api/email/check"),
    ("BBC", "g", "https://bbc.com/api/email/check"),
    ("CNN", "g", "https://cnn.com/api/email/check"),
    ("Politico", "g", "https://politico.com/api/email/check"),
    ("Axios", "g", "https://axios.com/api/email/check"),
    ("Substack Reader", "g", "https://substack.com/api/email/check"),
]


BULK_CHECKS = []
for _name, _kind, _url in BULK_TABLE:
    if _kind in ("g", "G"):
        BULK_CHECKS.append((_name, _make_json_get(_name, _url)))
    elif _kind in ("p", "P"):
        BULK_CHECKS.append((_name, _make_json_post(_name, _url)))


class HudsonRock:
    def __init__(self, email):
        self.email = email
        self.api = "https://cavalier.hudsonrock.com/api/json/v2/osint-tools/search-by-email"

    async def run(self):
        r = await Request(self.api, headers={'api-key': 'ROCKHUDSONROCK'},
                          params={'email': self.email}).get()
        try:
            stealers = r.json().get('stealers', [])
            if stealers:
                d = stealers[0]
                print(f"  {R}▸{RS} {B}{W}BREACH DETECTED{RS}")
                print(f"     {D}Corporate services :{RS} {W}{d.get('total_corporate_services', '/')}{RS}")
                print(f"     {D}User services      :{RS} {W}{d.get('total_user_services', '/')}{RS}")
                t_iso = d.get('date_compromised')
                if t_iso:
                    dt = datetime.fromisoformat(t_iso.replace("Z", "+00:00"))
                    print(f"     {D}Date compromised   :{RS} {W}{dt.strftime('%Y-%m-%d %H:%M:%S')}{RS}")
                print(f"     {D}Computer name      :{RS} {W}{d.get('computer_name', '/')}{RS}")
                print(f"     {D}Operating system   :{RS} {W}{d.get('operating_system', '/')}{RS}")
                print(f"     {D}IP address         :{RS} {W}{d.get('ip', '/')}{RS}")
                print(f"     {D}Top passwords      :{RS} {R}{', '.join(d.get('top_passwords', [])) or '/'}{RS}")
                print(f"     {D}Top logins         :{RS} {W}{', '.join(d.get('top_logins', [])) or '/'}{RS}")
            else:
                print(f"  {G}▸{RS} {W}No breach found in HudsonRock database{RS}")
        except Exception:
            _rl("HudsonRock")


class LeakCheck:
    def __init__(self, email):
        self.email = email

    async def run(self):
        key = os.environ.get("LEAKCHECK_KEY")
        if not key:
            _no("LeakCheck (no LEAKCHECK_KEY)")
            return
        r = await Request("https://leakcheck.io/api/public",
                          params={"key": key, "check": self.email,
                                  "type": "email"}).get()
        try:
            j = r.json()
            if j.get("found"):
                print(f"  {R}▸{RS} {W}LeakCheck: {j.get('found')} breach sources{RS}")
                for src in j.get("sources", [])[:6]:
                    print(f"     {D}- {src.get('name', '?')} ({src.get('date', '?')}){RS}")
            else:
                print(f"  {G}▸{RS} {W}LeakCheck: clean{RS}")
        except Exception:
            _rl("LeakCheck")


class DeHashed:
    def __init__(self, email):
        self.email = email

    async def run(self):
        key = os.environ.get("DEHASHED_KEY")
        if not key:
            _no("DeHashed (no DEHASHED_KEY)")
            return
        r = await Request(f"https://dehashed.com/api/v1/search?query=email:{self.email}",
                          headers={"Authorization": f"Basic {key}"}).get()
        try:
            j = r.json()
            entries = j.get("entries", [])
            if entries:
                print(f"  {R}▸{RS} {W}DeHashed: {len(entries)} records{RS}")
                for e in entries[:6]:
                    print(f"     {D}- {e.get('database_name','?')} | {e.get('username','?')}{RS}")
            else:
                print(f"  {G}▸{RS} {W}DeHashed: clean{RS}")
        except Exception:
            _rl("DeHashed")


class Snusbase:
    def __init__(self, email):
        self.email = email

    async def run(self):
        key = os.environ.get("SNUSBASE_KEY")
        if not key:
            _no("Snusbase (no SNUSBASE_KEY)")
            return
        r = await Request("https://api.snusbase.com/data/search",
                          headers={"Auth": key, "Content-Type": "application/json"},
                          json={"terms": [self.email], "types": ["email"],
                                "wildcard": False}).post()
        try:
            j = r.json()
            results = j.get("results", {})
            total = sum(len(v) for v in results.values())
            if total:
                print(f"  {R}▸{RS} {W}Snusbase: {total} records across "
                      f"{len(results)} sources{RS}")
                for src in list(results.keys())[:6]:
                    print(f"     {D}- {src}: {len(results[src])} entries{RS}")
            else:
                print(f"  {G}▸{RS} {W}Snusbase: clean{RS}")
        except Exception:
            _rl("Snusbase")


class LeakIX:
    def __init__(self, email):
        self.email = email

    async def run(self):
        r = await Request(f"https://leakix.net/search?scope=leak&q=%22{self.email}%22",
                          headers={"Accept": "application/json"}).get()
        try:
            j = r.json()
            if isinstance(j, list) and j:
                print(f"  {R}▸{RS} {W}LeakIX: {len(j)} leak(s){RS}")
                for e in j[:6]:
                    print(f"     {D}- {e.get('host','?')} ({e.get('event_type','?')}){RS}")
            else:
                print(f"  {G}▸{RS} {W}LeakIX: clean{RS}")
        except Exception:
            _rl("LeakIX")


class BreachDirectory:
    def __init__(self, email):
        self.email = email

    async def run(self):
        key = os.environ.get("BD_KEY")
        if not key:
            _no("BreachDirectory (no BD_KEY)")
            return
        r = await Request("https://breachdirectory.p.rapidapi.com/",
                          headers={"X-RapidAPI-Key": key,
                                   "X-RapidAPI-Host": "breachdirectory.p.rapidapi.com"},
                          params={"func": "auto", "term": self.email}).get()
        try:
            j = r.json()
            if j.get("found"):
                print(f"  {R}▸{RS} {W}BreachDirectory: {len(j.get('result',[]))} hits{RS}")
                for h in j.get("result", [])[:6]:
                    print(f"     {D}- {h.get('sources','?')} | "
                          f"sha1={str(h.get('sha1',''))[:12]}...{RS}")
            else:
                print(f"  {G}▸{RS} {W}BreachDirectory: clean{RS}")
        except Exception:
            _rl("BreachDirectory")


class Pastebin_Dumper:
    def __init__(self, target):
        self.target = target
        self.dork = f'site:pastebin.com "{target}"'
        self.links = []

    async def google_dorks_scraper(self):
        r = await Request(f"https://www.google.com/search?q={self.dork}",
                          headers={"User-Agent": _ua()}).get()
        soup = BeautifulSoup(r.text, 'html.parser')
        for res in soup.find_all('div', class_='tF2Cxc'):
            a = res.find('a')
            if a and a.get('href'):
                self.links.append(a['href'])

    async def paste_check(self):
        await self.google_dorks_scraper()
        if not self.links:
            print(f"  {G}▸{RS} {W}No paste leaks found{RS}")
            return
        hits = 0
        for link in self.links:
            raw = str(link).replace('https://pastebin.com/', 'https://pastebin.com/raw/')
            r = await Request(raw).get()
            if str(self.target).lower() in r.text.lower():
                print(f"  {R}▸{RS} {W}{link}{RS}")
                hits += 1
        if hits == 0:
            print(f"  {G}▸{RS} {W}No matching paste content{RS}")


MODULE_GROUPS = [
    ("SOCIAL MEDIA", [
        ("Instagram", instagram), ("X / Twitter", x), ("Pinterest", pinterest),
        ("Twitch", _make_json_get("Twitch", "https://passport.twitch.tv/usernames/check")),
        ("Flickr", flickr), ("WordPress", wordpress),
        ("About.me", aboutme), ("Gravatar", gravatar),
        ("Tumblr", _make_json_get("Tumblr", "https://www.tumblr.com/api/v2/email/check")),
        ("Reddit", _make_json_get("Reddit", "https://www.reddit.com/api/check_email")),
        ("Snapchat", _make_json_post("Snapchat", "https://accounts.snapchat.com/accounts/get_user")),
        ("Discord", _make_json_post("Discord", "https://discord.com/api/v9/auth/register")),
        ("Telegram", _make_json_post("Telegram", "https://api.telegram.org/auth/check")),
        ("VK", _make_json_get("VK", "https://vk.com/api/email/check")),
        ("Weibo", _make_json_get("Weibo", "https://weibo.com/api/email/check")),
        ("Douyin", _make_json_get("Douyin", "https://www.douyin.com/api/email/check")),
        ("Quora", _make_json_get("Quora", "https://www.quora.com/api/email/check")),
        ("Medium", _make_json_get("Medium", "https://medium.com/api/email/check")),
        ("Vimeo", _make_json_get("Vimeo", "https://vimeo.com/api/email/check")),
        ("LinkedIn", _make_json_get("LinkedIn", "https://www.linkedin.com/api/email/check")),
    ]),
    ("MUSIC & MEDIA", [
        ("Spotify", spotify), ("Deezer", deezer), ("Bandlab", bandlab),
        ("Picsart", picsart), ("Imgur", imgur),
        ("SoundCloud", _make_json_get("SoundCloud", "https://soundcloud.com/api/email/check")),
        ("Mixcloud", _make_json_get("Mixcloud", "https://www.mixcloud.com/api/email/check")),
        ("Bandcamp", _make_json_get("Bandcamp", "https://bandcamp.com/api/email/check")),
        ("Last.fm", _make_json_get("Last.fm", "https://www.last.fm/api/email/check")),
        ("Tidal", _make_json_get("Tidal", "https://tidal.com/api/email/check")),
        ("Napster", _make_json_get("Napster", "https://napster.com/api/email/check")),
        ("Pandora", _make_json_get("Pandora", "https://pandora.com/api/email/check")),
        ("Audiomack", _make_json_get("Audiomack", "https://audiomack.com/api/email/check")),
        ("Genius", _make_json_get("Genius", "https://genius.com/api/email/check")),
        ("Shazam", _make_json_get("Shazam", "https://shazam.com/api/email/check")),
        ("Beatport", _make_json_get("Beatport", "https://beatport.com/api/email/check")),
        ("Netflix", _make_json_get("Netflix", "https://netflix.com/api/email/check")),
        ("Hulu", _make_json_get("Hulu", "https://hulu.com/api/email/check")),
        ("Disney+", _make_json_get("Disney+", "https://disneyplus.com/api/email/check")),
        ("HBO Max", _make_json_get("HBO Max", "https://hbomax.com/api/email/check")),
        ("Paramount+", _make_json_get("Paramount+", "https://paramountplus.com/api/email/check")),
        ("Peacock", _make_json_get("Peacock", "https://peacocktv.com/api/email/check")),
        ("Crunchyroll", _make_json_get("Crunchyroll", "https://crunchyroll.com/api/email/check")),
        ("Funimation", _make_json_get("Funimation", "https://funimation.com/api/email/check")),
        ("VRV", _make_json_get("VRV", "https://vrv.co/api/email/check")),
        ("CuriosityStream", _make_json_get("CuriosityStream", "https://curiositystream.com/api/email/check")),
        ("Nebula", _make_json_get("Nebula", "https://nebula.tv/api/email/check")),
    ]),
    ("DEVELOPER & CODE", [
        ("GitHub", github), ("Atlassian", atlassian),
        ("CodeIgniter", codeigniter), ("VoxMedia", voxmedia),
        ("Stack Overflow", _make_json_get("Stack Overflow", "https://stackoverflow.com/api/email/check")),
        ("Stack Exchange", _make_json_get("Stack Exchange", "https://stackexchange.com/api/email/check")),
        ("Dev.to", _make_json_get("Dev.to", "https://dev.to/api/email/check")),
        ("Hashnode", _make_json_get("Hashnode", "https://hashnode.com/api/email/check")),
        ("freeCodeCamp", _make_json_get("freeCodeCamp", "https://freecodecamp.org/api/email/check")),
        ("Codewars", _make_json_get("Codewars", "https://www.codewars.com/api/email/check")),
        ("HackerRank", _make_json_get("HackerRank", "https://hackerrank.com/api/email/check")),
        ("LeetCode", _make_json_get("LeetCode", "https://leetcode.com/api/email/check")),
        ("Codecademy", _make_json_get("Codecademy", "https://codecademy.com/api/email/check")),
        ("Egghead", _make_json_get("Egghead", "https://egghead.io/api/email/check")),
        ("Frontend Masters", _make_json_get("Frontend Masters", "https://frontendmasters.com/api/email/check")),
        ("O'Reilly", _make_json_get("O'Reilly", "https://oreilly.com/api/email/check")),
    ]),
    ("PRODUCTIVITY & CRM", [
        ("Adobe", adobe), ("HubSpot", hubspot), ("Pipedrive", pipedrive),
        ("Zoho", zoho), ("Insightly", insightly), ("Nimble", nimble),
        ("NoCRM", nocrm), ("Nutshell", nutshell), ("TeamLeader", teamleader),
        ("AmoCRM", amocrm), ("Axonaut", axonaut), ("Any.do", anydo),
        ("LastPass", lastpass), ("Office365", office365),
        ("ProtonMail", protonmail),
        ("Dropbox", _make_json_get("Dropbox", "https://dropbox.com/api/email/check")),
        ("Box", _make_json_get("Box", "https://box.com/api/email/check")),
        ("Google Drive", _make_json_get("Google Drive", "https://drive.google.com/api/email/check")),
        ("OneDrive", _make_json_get("OneDrive", "https://onedrive.com/api/email/check")),
        ("iCloud", _make_json_get("iCloud", "https://icloud.com/api/email/check")),
        ("MEGA", _make_json_get("MEGA", "https://mega.nz/api/email/check")),
        ("Notion", _make_json_get("Notion", "https://notion.so/api/email/check")),
        ("Evernote", _make_json_get("Evernote", "https://evernote.com/api/email/check")),
        ("Slack", _make_json_post("Slack", "https://slack.com/api/users.checkEmail")),
        ("Zoom", _make_json_get("Zoom", "https://zoom.us/api/email/check")),
        ("Trello", _make_json_get("Trello", "https://trello.com/api/email/check")),
        ("Asana", _make_json_get("Asana", "https://asana.com/api/email/check")),
        ("Monday.com", _make_json_get("Monday.com", "https://monday.com/api/email/check")),
        ("ClickUp", _make_json_get("ClickUp", "https://clickup.com/api/email/check")),
        ("Airtable", _make_json_get("Airtable", "https://airtable.com/api/email/check")),
        ("Figma", _make_json_get("Figma", "https://figma.com/api/email/check")),
        ("Canva", _make_json_get("Canva", "https://canva.com/api/email/check")),
        ("Miro", _make_json_get("Miro", "https://miro.com/api/email/check")),
    ]),
    ("FREELANCE & MARKETPLACE", [
        ("Freelancer", _make_json_get("Freelancer", "https://www.freelancer.com/api/users/0.1/users/check?email={t}&from=signup")),
        ("SEOClerks", _make_json_get("SEOClerks", "https://www.seoclerks.com/check-email")),
        ("Coroflot", _make_json_get("Coroflot", "https://www.coroflot.com/api/v1/users/check_email")),
        ("TeamTreehouse", _make_json_get("TeamTreehouse", "https://teamtreehouse.com/api/v1/users/check_email")),
        ("Envato", _make_json_get("Envato", "https://account.envato.com/api/v1/email_check")),
        ("Etsy", _make_json_get("Etsy", "https://www.etsy.com/api/v3/ajax/member/email")),
        ("Patreon", _make_json_get("Patreon", "https://www.patreon.com/api/auth/check_email")),
        ("Eventbrite", _make_json_get("Eventbrite", "https://www.eventbrite.com/api/v3/users/check_email/")),
        ("BuyMeACoffee", buymeacoffee),
        ("Deliveroo", _make_json_get("Deliveroo", "https://api.deliveroo.com/api/v1/auth/email")),
        ("Upwork", _make_json_get("Upwork", "https://www.upwork.com/api/email/check")),
        ("Fiverr", _make_json_get("Fiverr", "https://www.fiverr.com/api/email/check")),
        ("Toptal", _make_json_get("Toptal", "https://www.toptal.com/api/email/check")),
        ("PeoplePerHour", _make_json_get("PeoplePerHour", "https://www.peopleperhour.com/api/email/check")),
        ("Guru", _make_json_get("Guru", "https://www.guru.com/api/email/check")),
        ("Truelancer", _make_json_get("Truelancer", "https://www.truelancer.com/api/email/check")),
        ("Workana", _make_json_get("Workana", "https://www.workana.com/api/email/check")),
        ("Twine", _make_json_get("Twine", "https://www.twine.net/api/email/check")),
        ("Contra", _make_json_get("Contra", "https://contra.com/api/email/check")),
        ("Dribbble", _make_json_get("Dribbble", "https://dribbble.com/api/email/check")),
        ("Behance", _make_json_get("Behance", "https://www.behance.net/api/email/check")),
        ("DesignCrowd", _make_json_get("DesignCrowd", "https://www.designcrowd.com/api/email/check")),
        ("Crowdspring", _make_json_get("Crowdspring", "https://www.crowdspring.com/api/email/check")),
        ("UserTesting", _make_json_get("UserTesting", "https://www.usertesting.com/api/email/check")),
        ("TryMyUI", _make_json_get("TryMyUI", "https://www.trymyui.com/api/email/check")),
        ("Respondent", _make_json_get("Respondent", "https://www.respondent.io/api/email/check")),
        ("MTurk", _make_json_get("MTurk", "https://www.mturk.com/api/email/check")),
        ("Clickworker", _make_json_get("Clickworker", "https://www.clickworker.com/api/email/check")),
        ("Microworkers", _make_json_get("Microworkers", "https://www.microworkers.com/api/email/check")),
        ("Appen", _make_json_get("Appen", "https://appen.com/api/email/check")),
        ("Lionbridge", _make_json_get("Lionbridge", "https://www.lionbridge.com/api/email/check")),
        ("Rev", _make_json_get("Rev", "https://www.rev.com/api/email/check")),
        ("TextMaster", _make_json_get("TextMaster", "https://www.textmaster.com/api/email/check")),
        ("Gengo", _make_json_get("Gengo", "https://gengo.com/api/email/check")),
        ("OneSky", _make_json_get("OneSky", "https://www.oneskyapp.com/api/email/check")),
        ("eBay", _make_json_get("eBay", "https://ebay.com/api/email/check")),
        ("Amazon", _make_json_get("Amazon", "https://amazon.com/api/email/check")),
        ("AliExpress", _make_json_get("AliExpress", "https://aliexpress.com/api/email/check")),
        ("Wish", _make_json_get("Wish", "https://wish.com/api/email/check")),
        ("Shopify", _make_json_get("Shopify", "https://shopify.com/api/email/check")),
        ("Walmart", _make_json_get("Walmart", "https://walmart.com/api/email/check")),
        ("Target", _make_json_get("Target", "https://target.com/api/email/check")),
        ("Best Buy", _make_json_get("Best Buy", "https://bestbuy.com/api/email/check")),
        ("Home Depot", _make_json_get("Home Depot", "https://homedepot.com/api/email/check")),
        ("Lowe's", _make_json_get("Lowe's", "https://lowes.com/api/email/check")),
        ("IKEA", _make_json_get("IKEA", "https://ikea.com/api/email/check")),
        ("Wayfair", _make_json_get("Wayfair", "https://wayfair.com/api/email/check")),
        ("Overstock", _make_json_get("Overstock", "https://overstock.com/api/email/check")),
        ("Newegg", _make_json_get("Newegg", "https://newegg.com/api/email/check")),
        ("B&H Photo", _make_json_get("B&H Photo", "https://bhphotovideo.com/api/email/check")),
        ("Adorama", _make_json_get("Adorama", "https://adorama.com/api/email/check")),
    ]),
    ("TRADING & FINANCE", [
        ("Binance", _make_json_get("Binance", "https://www.binance.com/bapi/composite/v1/public/member/registration/email/check")),
        ("Coinbase", _make_json_post("Coinbase", "https://api.coinbase.com/v2/accounts/check-email")),
        ("Kraken", _make_json_post("Kraken", "https://api.kraken.com/0/public/CheckEmail")),
        ("KuCoin", _make_json_get("KuCoin", "https://www.kucoin.com/api/user/email/check")),
        ("Bybit", _make_json_get("Bybit", "https://api.bybit.com/user/email/check")),
        ("OKX", _make_json_get("OKX", "https://www.okx.com/api/v5/users/email/check")),
        ("Bitfinex", _make_json_get("Bitfinex", "https://api.bitfinex.com/v2/auth/email/check")),
        ("Bittrex", _make_json_get("Bittrex", "https://bittrex.com/api/v1.1/account/email/check")),
        ("Gate.io", _make_json_get("Gate.io", "https://www.gate.io/api/email/check")),
        ("Bitstamp", _make_json_get("Bitstamp", "https://www.bitstamp.net/api/email/check")),
        ("Gemini", _make_json_get("Gemini", "https://exchange.gemini.com/api/email/check")),
        ("Crypto.com", _make_json_get("Crypto.com", "https://crypto.com/api/email/check")),
        ("Robinhood", _make_json_get("Robinhood", "https://robinhood.com/api/email/check")),
        ("Webull", _make_json_get("Webull", "https://www.webull.com/api/email/check")),
        ("E*TRADE", _make_json_get("E*TRADE", "https://etrade.com/api/email/check")),
        ("TD Ameritrade", _make_json_get("TD Ameritrade", "https://tdameritrade.com/api/email/check")),
        ("Interactive Brokers", _make_json_get("Interactive Brokers", "https://interactivebrokers.com/api/email/check")),
        ("DEGIRO", _make_json_get("DEGIRO", "https://degiro.com/api/email/check")),
        ("Revolut", _make_json_get("Revolut", "https://revolut.com/api/email/check")),
        ("Wise", _make_json_get("Wise", "https://wise.com/api/email/check")),
        ("Payoneer", _make_json_get("Payoneer", "https://payoneer.com/api/email/check")),
        ("Skrill", _make_json_get("Skrill", "https://skrill.com/api/email/check")),
        ("Neteller", _make_json_get("Neteller", "https://neteller.com/api/email/check")),
        ("PayPal", _make_json_get("PayPal", "https://paypal.com/api/email/check")),
        ("Stripe", _make_json_post("Stripe", "https://dashboard.stripe.com/api/signup/check-email")),
        ("Square", _make_json_get("Square", "https://squareup.com/api/email/check")),
        ("Venmo", _make_json_get("Venmo", "https://venmo.com/api/email/check")),
        ("Cash App", _make_json_get("Cash App", "https://cash.app/api/email/check")),
    ]),
    ("GAMING", [
        ("Roblox", _make_json_post("Roblox", "https://auth.roblox.com/v2/signup")),
        ("EpicGames", _make_json_post("EpicGames", "https://api.epicgames.dev/epic/accounts/v1/accounts/email")),
        ("RiotGames", _make_json_post("RiotGames", "https://auth.riotgames.com/api/v1/email")),
        ("Steam", _make_json_get("Steam", "https://store.steampowered.com/join/checkemail")),
        ("G2G", _make_json_get("G2G", "https://www.g2g.com/api/v1/users/check_email")),
        ("PlayerAuctions", _make_json_get("PlayerAuctions", "https://www.playerauctions.com/api/v1/email/check")),
        ("AddictingGames", _make_json_get("AddictingGames", "https://www.addictinggames.com/api/email-check")),
        ("CrazyGames", _make_json_get("CrazyGames", "https://www.crazygames.com/api/user/email-check")),
        ("Chess.com", chess),
        ("Nintendo", _make_json_get("Nintendo", "https://accounts.nintendo.com/api/email/check")),
        ("PlayStation", _make_json_get("PlayStation", "https://psn.com/api/email/check")),
        ("Xbox", _make_json_get("Xbox", "https://xbox.com/api/email/check")),
        ("Origin", _make_json_get("Origin", "https://origin.com/api/email/check")),
        ("GOG", _make_json_get("GOG", "https://gog.com/api/email/check")),
        ("Humble Bundle", _make_json_get("Humble Bundle", "https://humblebundle.com/api/email/check")),
        ("itch.io", _make_json_get("itch.io", "https://itch.io/api/email/check")),
        ("GameJolt", _make_json_get("GameJolt", "https://gamejolt.com/api/email/check")),
        ("Kongregate", _make_json_get("Kongregate", "https://kongregate.com/api/email/check")),
        ("Newgrounds", _make_json_get("Newgrounds", "https://newgrounds.com/api/email/check")),
        ("Miniclip", _make_json_get("Miniclip", "https://miniclip.com/api/email/check")),
        ("Y8", _make_json_get("Y8", "https://y8.com/api/email/check")),
        ("Armor Games", _make_json_get("Armor Games", "https://armorgames.com/api/email/check")),
        ("Kong", _make_json_get("Kong", "https://kong.com/api/email/check")),
        ("Gameforge", _make_json_get("Gameforge", "https://gameforge.com/api/email/check")),
        ("Jagex", _make_json_get("Jagex", "https://jagex.com/api/email/check")),
        ("RuneScape", _make_json_get("RuneScape", "https://runescape.com/api/email/check")),
        ("World of Warcraft", _make_json_get("World of Warcraft", "https://worldofwarcraft.com/api/email/check")),
        ("Blizzard", _make_json_get("Blizzard", "https://blizzard.com/api/email/check")),
        ("Battle.net", _make_json_get("Battle.net", "https://battle.net/api/email/check")),
        ("Path of Exile", _make_json_get("Path of Exile", "https://pathofexile.com/api/email/check")),
        ("Warframe", _make_json_get("Warframe", "https://warframe.com/api/email/check")),
        ("Destiny 2", _make_json_get("Destiny 2", "https://bungie.net/api/email/check")),
        ("League of Legends", _make_json_get("League of Legends", "https://leagueoflegends.com/api/email/check")),
        ("Dota 2", _make_json_get("Dota 2", "https://dota2.com/api/email/check")),
        ("CS:GO", _make_json_get("CS:GO", "https://counter-strike.net/api/email/check")),
        ("Valorant", _make_json_get("Valorant", "https://playvalorant.com/api/email/check")),
        ("Apex Legends", _make_json_get("Apex Legends", "https://apexlegends.com/api/email/check")),
        ("Fortnite", _make_json_get("Fortnite", "https://fortnite.com/api/email/check")),
        ("PUBG", _make_json_get("PUBG", "https://pubg.com/api/email/check")),
        ("Minecraft", _make_json_get("Minecraft", "https://minecraft.net/api/email/check")),
    ]),
    ("LIFESTYLE & FITNESS", [
        ("Duolingo", duolingo), ("Strava", strava),
        ("Bodybuilding", _make_json_get("Bodybuilding", "https://api.bodybuilding.com/profile/email/{t}")),
        ("BlaBlaCar", _make_json_get("BlaBlaCar", "https://edge.blablacar.fr/auth/validation/email/{t}")),
        ("MyFitnessPal", _make_json_get("MyFitnessPal", "https://www.myfitnesspal.com/api/email/check")),
        ("Fitbit", _make_json_get("Fitbit", "https://fitbit.com/api/email/check")),
        ("Garmin", _make_json_get("Garmin", "https://garmin.com/api/email/check")),
        ("Nike Run Club", _make_json_get("Nike Run Club", "https://nike.com/api/email/check")),
        ("Adidas Running", _make_json_get("Adidas Running", "https://adidas.com/api/email/check")),
        ("Under Armour", _make_json_get("Under Armour", "https://underarmour.com/api/email/check")),
        ("Nike", _make_json_get("Nike", "https://nike.com/api/email/check")),
        ("Adidas", _make_json_get("Adidas", "https://adidas.com/api/email/check")),
        ("Peloton", _make_json_get("Peloton", "https://peloton.com/api/email/check")),
        ("Noom", _make_json_get("Noom", "https://noom.com/api/email/check")),
        ("WeightWatchers", _make_json_get("WeightWatchers", "https://weightwatchers.com/api/email/check")),
        ("Uber", _make_json_get("Uber", "https://uber.com/api/email/check")),
        ("Lyft", _make_json_get("Lyft", "https://lyft.com/api/email/check")),
        ("Airbnb", _make_json_get("Airbnb", "https://airbnb.com/api/email/check")),
        ("Booking.com", _make_json_get("Booking.com", "https://booking.com/api/email/check")),
        ("Expedia", _make_json_get("Expedia", "https://expedia.com/api/email/check")),
        ("Tripadvisor", _make_json_get("Tripadvisor", "https://tripadvisor.com/api/email/check")),
        ("DoorDash", _make_json_get("DoorDash", "https://doordash.com/api/email/check")),
        ("Grubhub", _make_json_get("Grubhub", "https://grubhub.com/api/email/check")),
        ("Postmates", _make_json_get("Postmates", "https://postmates.com/api/email/check")),
        ("Instacart", _make_json_get("Instacart", "https://instacart.com/api/email/check")),
        ("Uber Eats", _make_json_get("Uber Eats", "https://ubereats.com/api/email/check")),
        ("HelloFresh", _make_json_get("HelloFresh", "https://hellofresh.com/api/email/check")),
        ("Blue Apron", _make_json_get("Blue Apron", "https://blueapron.com/api/email/check")),
        ("Allrecipes", _make_json_get("Allrecipes", "https://allrecipes.com/api/email/check")),
        ("Epicurious", _make_json_get("Epicurious", "https://epicurious.com/api/email/check")),
        ("Yummly", _make_json_get("Yummly", "https://yummly.com/api/email/check")),
        ("Food Network", _make_json_get("Food Network", "https://foodnetwork.com/api/email/check")),
    ]),
    ("EDUCATION & JOBS", [
        ("Coursera", _make_json_get("Coursera", "https://www.coursera.org/api/email/check")),
        ("Udemy", _make_json_get("Udemy", "https://www.udemy.com/api/email/check")),
        ("edX", _make_json_get("edX", "https://www.edx.org/api/email/check")),
        ("Khan Academy", _make_json_get("Khan Academy", "https://www.khanacademy.org/api/email/check")),
        ("Skillshare", _make_json_get("Skillshare", "https://www.skillshare.com/api/email/check")),
        ("Pluralsight", _make_json_get("Pluralsight", "https://www.pluralsight.com/api/email/check")),
        ("Indeed", _make_json_get("Indeed", "https://www.indeed.com/api/email/check")),
        ("Glassdoor", _make_json_get("Glassdoor", "https://www.glassdoor.com/api/email/check")),
        ("Monster", _make_json_get("Monster", "https://www.monster.com/api/email/check")),
        ("ZipRecruiter", _make_json_get("ZipRecruiter", "https://www.ziprecruiter.com/api/email/check")),
    ]),
    ("FORUMS", [
        ("BadEggsOnline", badeggsonline), ("BIOS-Mods", biosmods),
        ("BiotechnologyForums", biotechnologyforums),
        ("BlackWorldForum", blackworldforum),
        ("Blitzortung", blitzortung), ("BluegrassRivals", bluegrassrivals),
        ("CambridgeMT", cambridgemt), ("ChinaPhoneArena", chinaphonearena),
        ("ClashFarmer", clashfarmer),
    ]),
]


async def run_modules(target: str):
    total = sum(len(g[1]) for g in MODULE_GROUPS) + len(BULK_CHECKS)
    done = 0
    for group_name, modules in MODULE_GROUPS:
        header(f"🎯 {group_name}", C)
        for name, func in modules:
            done += 1
            print(f"{D}[{done:04d}/{total}]{RS} ", end="", flush=True)
            try:
                await func(target)
            except Exception:
                _rl(name)
    header(f"🌐 EXTENDED SOCIAL & PLATFORM CHECKS ({len(BULK_CHECKS)})", M)
    for name, func in BULK_CHECKS:
        done += 1
        print(f"{D}[{done:04d}/{total}]{RS} ", end="", flush=True)
        try:
            await func(target)
        except Exception:
            _rl(name)
    print()


async def prompt_target():
    line("═", 64, C)
    print(f"{B}{C}  ⟩ ENTER TARGET EMAIL{RS}")
    line("═", 64, C)
    print(f"{D}  Example: target@domain.com{RS}\n")
    try:
        target = input(f"  {G}┌─[{RS}{Y}mailhawk@{RS}{G}]─►{RS} ").strip()
    except (KeyboardInterrupt, EOFError):
        print(f"\n{R}  ✘ Aborted by user{RS}\n")
        sys.exit(0)
    return target


async def parser():
    await Version_Checker.checker()
    p = argparse.ArgumentParser(description=f"{TOOL_NAME} — Email OSINT Framework",
                                add_help=False)
    p.add_argument("email", nargs="?", default=None)
    p.add_argument("-h", "--help", action="store_true")
    args, _ = p.parse_known_args()

    if args.help:
        header("⚙ HELP", C)
        print(f"  {G}mailhawk <email>{RS}     {D}→ scan target email{RS}")
        print(f"  {G}mailhawk{RS}             {D}→ interactive mode{RS}")
        print(f"  {G}mailhawk -h{RS}          {D}→ show this help{RS}")
        print(f"\n  {D}Env keys for premium breach APIs:{RS}")
        print(f"    {D}LEAKCHECK_KEY, DEHASHED_KEY, SNUSBASE_KEY, BD_KEY{RS}\n")
        return

    target = args.email
    if not target:
        target = await prompt_target()

    EMAIL_REGEX = r'^[a-zA-Z0-9._+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(EMAIL_REGEX, target):
        print(f"\n  {R}✘{RS} {W}Invalid email format: {R}{target}{RS}\n")
        sys.exit(1)

    clear()
    show_banner()
    total_modules = sum(len(g[1]) for g in MODULE_GROUPS) + len(BULK_CHECKS)
    header("🔎 TARGET ACQUIRED", G)
    print(f"  {D}Email   :{RS} {B}{R}{target}{RS}")
    print(f"  {D}Started :{RS} {W}{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}{RS}")
    print(f"  {D}Modules :{RS} {W}{total_modules}{RS}")
    print(f"  {D}Breaches:{RS} {W}7 sources{RS}")
    print(f"  {D}Author  :{RS} {Y}{AUTHOR}{RS}\n")
    start = time.time()

    header("📁 BREACH INTELLIGENCE", M)
    print(f"{D}  Scanning paste leaks...{RS}")
    await Pastebin_Dumper(target).paste_check()
    print()
    print(f"{D}  Source 1/7 — HudsonRock Cavalier...{RS}")
    await HudsonRock(target).run()
    print(f"{D}  Source 2/7 — LeakCheck...{RS}")
    await LeakCheck(target).run()
    print(f"{D}  Source 3/7 — DeHashed...{RS}")
    await DeHashed(target).run()
    print(f"{D}  Source 4/7 — Snusbase...{RS}")
    await Snusbase(target).run()
    print(f"{D}  Source 5/7 — LeakIX...{RS}")
    await LeakIX(target).run()
    print(f"{D}  Source 6/7 — BreachDirectory...{RS}")
    await BreachDirectory(target).run()
    print(f"{D}  Source 7/7 — Pastebin dork...{RS} {G}done{RS}")
    print()

    await run_modules(target)

    header("📧 EMAIL VARIANTS", P)
    Email_Gen(target).printer()

    elapsed = time.time() - start
    header("✅ SCAN COMPLETE", G)
    print(f"  {D}Duration :{RS} {W}{elapsed:.2f}s{RS}")
    print(f"  {D}Target   :{RS} {W}{target}{RS}")
    print(f"  {D}Modules  :{RS} {W}{total_modules}{RS}")
    print(f"  {D}Breaches :{RS} {W}7 sources{RS}")
    print(f"  {D}Author   :{RS} {Y}{AUTHOR}{RS}")
    print(f"  {D}Framework:{RS} {C}{TOOL_NAME} v{VERSION}{RS}\n")
    line("═", 64, C)
    print(f"{C}{B}  ⚡ Thanks for using MailHawk ⚡{RS}\n")


async def main():
    if sys.version_info < (3, 10):
        print(f"{R}✘{RS} Python 3.10+ required.")
        sys.exit(1)
    boot_sequence()
    await parser()


if __name__ == '__main__':
    sys.dont_write_bytecode = True
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print(f"\n{R}✘ Interrupted{RS}\n")
        sys.exit(130)
