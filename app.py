import os
import sys
import json
import time
import random
import string
import hashlib
import hmac
import threading
import subprocess
import base64
import codecs
import re
import uuid
from datetime import datetime
from urllib.parse import unquote

try:
    from cfonts import render
    CFONTS = True
except:
    CFONTS = False

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import requests
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Enable ANSI colors on Windows
os.system('')

CLR_R = '\033[1;31m'    # Bold Red
CLR_G = '\033[1;32m'    # Bold Green
CLR_Y = '\033[1;33m'    # Bold Yellow
CLR_B = '\033[1;34m'    # Bold Blue
CLR_M = '\033[1;35m'    # Bold Magenta
CLR_C = '\033[1;36m'    # Bold Cyan
CLR_W = '\033[1;37m'    # Bold White
CLR_DIM = '\033[2m'     # Dim
CLR_RESET = '\033[0m'   # Reset

ReGiOn = "BD"
NiCkNaMe = "G100BD"
PaSsWoRd = "G100BD"
ToTaL = 10
ThReAdS = 10
GhOsT = False
AuToAcT = True

aEsKeY = bytes([89,103,38,116,99,37,68,69,117,104,54,37,90,99,94,56])
aEsIv = bytes([54,111,121,90,68,114,50,50,69,51,121,99,104,106,77,37])
cLiEnTsEcReT = "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3"

CLIENT_VERSION = "2.132.21"
RELEASE_VERSION = "OB55"
MSDK_USER_AGENT = "GarenaMSDK/4.0.44(SM-S9180 ;Android 14;en;US;app 2.132.21 2019118525;)"
UNITY_USER_AGENT = "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)"
OKHTTP_DATADOME_UA = "okhttp/4.12.0"
VERSION_CONFIG_URL = "https://version.ggwhitehawk.com/live/ver.php"
VERSION_REFRESH_SECONDS = 30 * 60

DEFAULT_HEADERS = {
    'User-Agent': UNITY_USER_AGENT,
    'Connection': 'Keep-Alive',
    'Accept-Encoding': 'deflate, gzip',
    'Content-Type': 'application/x-www-form-urlencoded',
    'Expect': '100-continue',
    'X-Unity-Version': '2018.4.12f1',
    'X-GA-SV': '1795167952',
    'X-GA': 'v1 1',
    'ReleaseVersion': RELEASE_VERSION
}

GGRE_TOKEN = bytes.fromhex(
    "47475245010101007102000053F496BBCEE3DAF60402931DCE0150E8340D60871B1355EE2EBEF80910A0681CE861B4605FDF5DA2E361883C6952C9B996891B96EB27BF50A6D6CC3015F67544C62D937AA434A9E4B7A6F3CCFE9421196CDF7E19368588D10D08F7401FE2970BF4C5FDBB0930ED917FBF3167DD793D85366E320BBD045F09A0D4AC01E995049F1C3C73372C069304B771ADE079890FF5C83B60B05C727E2F52883D45EB1DE902E969D76BBC38627ACFC00E1CEA33943F9DDD5DEC475301FDAD9803C9D73F9C0F81BAD032DACA3DFDB2AB851B8A971460B0B8861ADF8DEE0226684997544EB41A00BB95CB1D19F5207AF20DBE4ACB96605042FDED0794B45201603584890F1C00EC70350FF09727A92DB55BDACE1E9D258D2610EBC7940E7CE9DB12AE9B985C338F146C882B3310A8A2269CEA9A284431996F7730A6E72165506F68889DA632E2C04AF803727A9354A44E51B587D2D42323F99A0142778EA8AE7C756B181DB5BE2593BBE6758DA8E4BFB7CFAB3A1EE5D192154684FC8B1C9E6D3A7DD4AA7E11AB58FF8634502B6076147FC22113562F56F556952E670162E9FFA5B859E0F621B7FDD50935379D179CE4B040A7FA9C439EF4655A7B24A1A935582C01036D3FDF90E4BE1916499A679FA84F0A553A1E179567BEE59ECD496448DD59B240A8DF7AF1F19F6160751726B89FD9677E3A0AF6B5B4334F350C7C9B4C326D0D1AD37A80106F2B2E2F7AFC5CCE2323BA512E8731110BD7FE85C29B5C9092FBD1BD331143AAA2222A9BD1CE665B89F43A68C46B55B5CAB87F5D714B974215C84B322815AAF7E154005C239F98A07174B44D129D1AF86AC27852C306D25EC039A804B73C832E2E2CB17D2A6DD84DF7CEADE6025B79464C3AC2671CAE504D331671886A793C60873E022AC7BD7F51363E3CF3B0EDC936B4D06E1D7EF138E462"
)

rEgIoNlAnG = {
    "ME": "ar", "IND": "hi", "ID": "id", "VN": "vi", "TH": "th",
    "BD": "bn", "PK": "ur", "TW": "zh", "EUROPE": "fr", "RU": "ru",
    "NA": "na", "SAC": "es", "BR": "pt", "SG": "ms", "US": "us"
}
rEgIoNlIsT = ["BD", "IND", "PK", "SG", "ID", "ME", "VN", "TH", "BR", "US", "EUROPE", "RU", "TW", "SAC", "NA"]

REGION_DISPLAY = [
    ("BD", "Bangladesh"),
    ("IND", "India"),
    ("PK", "Pakistan"),
    ("SG", "Singapore"),
    ("ID", "Indonesia"),
    ("ME", "Middle East"),
    ("VN", "Vietnam"),
    ("TH", "Thailand"),
    ("BR", "Brazil"),
    ("US", "United States"),
    ("EUROPE", "Europe"),
    ("RU", "Russia"),
    ("TW", "Taiwan"),
    ("SAC", "South America"),
    ("NA", "North America")
]

nIcKXoR = b'1e5898ccb8dfdd921f9bdea848768b64a201'

cOnSeCuTiVe = 0
pRiNtLoCk = threading.Lock()
iPlOcK = threading.Lock()
gUeStReGiStErLoCk = threading.Lock()
gUeStReGiStErNeXtAt = 0.0
gUeStReGiStErMiNiNtErVaL = 1.0
gUeStReGiStErCoOlDoWn = 30.0


class GuestRegisterRateLimitError(Exception):
    pass


def wait_for_guest_register_slot():
    global gUeStReGiStErNeXtAt
    with gUeStReGiStErLoCk:
        now = time.monotonic()
        delay = max(0.0, gUeStReGiStErNeXtAt - now)
        if delay:
            time.sleep(delay)
        gUeStReGiStErNeXtAt = time.monotonic() + gUeStReGiStErMiNiNtErVaL


def apply_guest_register_cooldown(retry_after=None):
    global gUeStReGiStErNeXtAt
    try:
        delay = max(1.0, float(retry_after))
    except (TypeError, ValueError):
        delay = gUeStReGiStErCoOlDoWn
    with gUeStReGiStErLoCk:
        gUeStReGiStErNeXtAt = max(
            gUeStReGiStErNeXtAt,
            time.monotonic() + delay
        )

def log_raw_error(step_name, url, status_code, raw_data, note=None):
    with pRiNtLoCk:
        print("\n" + "=" * 68)
        print(f"❌ [REAL-TIME ERROR] STEP: {step_name}")
        if url:
            print(f"🔗 URL                 : {url}")
        print(f"📡 Status Code         : {status_code}")
        if note:
            print(f"⚠️  Note                : {note}")
        print("📥 Raw Server Response :")
        if isinstance(raw_data, bytes):
            try:
                text = raw_data.decode('utf-8')
                print(text)
            except Exception:
                hex_str = raw_data.hex()
                chunked_hex = ' '.join(hex_str[i:i+2] for i in range(0, min(len(hex_str), 200), 2))
                print(f"[HEX Preview]: {chunked_hex} ... ({len(raw_data)} bytes total)")
                printable = "".join(chr(b) if 32 <= b <= 126 else "." for b in raw_data[:200])
                print(f"[ASCII Preview]: {printable}")
        else:
            print(str(raw_data))
        print("=" * 68 + "\n", flush=True)

INDIAN_CARRIERS = [
    "Jio", "Airtel", "Vodafone Idea", "BSNL", "MTNL", 
    "Reliance Jio", "Bharti Airtel", "Vi", "Idea Cellular"
]

INDIAN_CITIES = [
    "Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai", 
    "Kolkata", "Pune", "Ahmedabad", "Jaipur", "Lucknow", 
    "Kanpur", "Nagpur", "Indore", "Bhopal", "Visakhapatnam",
    "Patna", "Vadodara", "Surat", "Rajkot", "Chandigarh"
]

INDIAN_DEVICES = [
    "samsung SM-S9280", "Samsung SM-G998B", "OnePlus 9 Pro", 
    "Xiaomi Mi 11", "Google Pixel 6", "Realme GT", "Vivo X70 Pro",
    "Oppo Find X3", "Motorola Edge 20", "Samsung SM-M515F",
    "Samsung SM-A525F", "Redmi Note 10", "OnePlus Nord 2"
]

tor_process = None
IP_ROTATION_INTERVAL = 15
ACCOUNT_COUNTER_FOR_IP_ROTATION = 0
AUTO_RESTART_SECONDS = 30 * 60

def start_auto_restart(interval_seconds=AUTO_RESTART_SECONDS):
    """Restart the current Python process after the configured interval."""
    interval_seconds = max(1, int(interval_seconds))

    def restart_worker():
        time.sleep(interval_seconds)
        print(
            f"\n{CLR_Y}🔄 [AUTO-RESTART] 30 minutes elapsed. Restarting the server...{CLR_RESET}",
            flush=True
        )
        os.execv(sys.executable, [sys.executable] + sys.argv)

    restart_thread = threading.Thread(
        target=restart_worker,
        name="AutoRestart",
        daemon=True
    )
    restart_thread.start()
    print(
        f"{CLR_C}⏱️  Auto-restart enabled: every {interval_seconds // 60} minutes{CLR_RESET}",
        flush=True
    )


def refresh_version_config():
    global CLIENT_VERSION, RELEASE_VERSION, MSDK_USER_AGENT

    params = {
        "version": CLIENT_VERSION,
        "lang": "en",
        "device": "android",
        "channel": "android",
        "appstore": "googleplay",
        "region": ReGiOn,
        "release_version": RELEASE_VERSION,
        "whitelist_version": "1.8.1",
        "whitelist_sp_version": "1.0.0",
        "device_name": "samsung SM-S9180",
        "device_CPU": "x86-64 SSE3 SSE4.1 SSE4.2 AVX",
        "device_GPU": "Adreno (TM) 750",
        "device_mem": "5944"
    }
    try:
        response = requests.get(
            VERSION_CONFIG_URL,
            params=params,
            headers={
                "Accept": "*/*",
                "Accept-Encoding": "deflate, gzip",
                "Content-Type": "application/x-www-form-urlencoded",
                "User-Agent": UNITY_USER_AGENT,
                "X-GA-SV": "1797322073",
                "X-Unity-Version": "2018.4.12f1"
            },
            timeout=10,
            verify=False
        )
        response.raise_for_status()
        data = response.json()
        remote_version = str(data.get("remote_version", "")).strip()
        latest_release = str(data.get("latest_release_version", "")).strip()
        if not remote_version or not latest_release:
            raise ValueError("Version response is missing remote_version or latest_release_version")

        changed = remote_version != CLIENT_VERSION or latest_release != RELEASE_VERSION
        CLIENT_VERSION = remote_version
        RELEASE_VERSION = latest_release
        MSDK_USER_AGENT = (
            "GarenaMSDK/4.0.44(SM-S9180 ;Android 14;en;US;"
            f"app {CLIENT_VERSION} 2019118525;)"
        )
        DEFAULT_HEADERS["ReleaseVersion"] = RELEASE_VERSION
        if changed:
            print(
                f"{CLR_G}[AUTO-UPDATE] Version updated: "
                f"{remote_version} / {latest_release}{CLR_RESET}",
                flush=True
            )
        return True
    except Exception as e:
        print(f"{CLR_Y}[AUTO-UPDATE] Version check failed: {e}{CLR_RESET}", flush=True)
        return False


def start_version_auto_update(interval_seconds=VERSION_REFRESH_SECONDS):
    interval_seconds = max(60, int(interval_seconds))

    def update_worker():
        while True:
            time.sleep(interval_seconds)
            refresh_version_config()

    refresh_version_config()
    update_thread = threading.Thread(
        target=update_worker,
        name="VersionAutoUpdate",
        daemon=True
    )
    update_thread.start()
    print(
        f"{CLR_C}⏱️  Version auto-update enabled: every "
        f"{interval_seconds // 60} minutes{CLR_RESET}",
        flush=True
    )

def is_tor_running():
    try:
        import socket
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        res = s.connect_ex(('127.0.0.1', 9050))
        s.close()
        return res == 0
    except:
        return False

def start_tor():
    global tor_process
    try:
        if is_tor_running():
            return True
        if os.name == 'nt':
            tor_check = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq tor.exe'], capture_output=True, text=True, check=False)
            if 'tor.exe' in tor_check.stdout:
                return True
            try:
                tor_process = subprocess.Popen(['tor.exe'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                time.sleep(1)
                return True
            except:
                return False
        else:
            subprocess.run(['pkill', '-9', 'tor'], capture_output=True, check=False)
            time.sleep(0.5)
            tor_process = subprocess.Popen(
                ['tor'],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True
            )
            for i in range(10):
                time.sleep(0.5)
                result = subprocess.run(['pgrep', '-x', 'tor'], capture_output=True)
                if result.returncode == 0:
                    return True
            return False
    except:
        return False

def renew_tor_ip():
    try:
        import socket
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2)
        s.connect(('127.0.0.1', 9051))
        s.send(b'AUTHENTICATE ""\r\n')
        s.send(b'SIGNAL NEWNYM\r\n')
        s.send(b'QUIT\r\n')
        s.close()
        time.sleep(1)
        return True
    except:
        return False

def get_proxies():
    if is_tor_running():
        return {
            'http': 'socks5h://127.0.0.1:9050',
            'https': 'socks5h://127.0.0.1:9050'
        }
    return {}

REALISTIC_DEVICE_PROFILES = [
    {
        "model": "samsung SM-S918B",
        "os": "Android OS 14 / API-34 (UP1A.231005.007/S918BXXU3BWJM)",
        "cpu": "ARMv8 Kryo | 8",
        "gpu": "Adreno (TM) 740",
        "gpu_ver": "OpenGL ES 3.2 v1@615.0",
        "dpi": "320",
        "mem": 7650
    },
    {
        "model": "samsung SM-S928B",
        "os": "Android OS 14 / API-34 (UP1A.231005.007/S928BXXU1AXB5)",
        "cpu": "ARMv8 Kryo | 8",
        "gpu": "Adreno (TM) 750",
        "gpu_ver": "OpenGL ES 3.2 v1@700.0",
        "dpi": "320",
        "mem": 11420
    },
    {
        "model": "Xiaomi 23122PCD1G",
        "os": "Android OS 14 / API-34 (UKQ1.230917.001)",
        "cpu": "ARMv8 Kryo | 8",
        "gpu": "Adreno (TM) 735",
        "gpu_ver": "OpenGL ES 3.2 v1@615.0",
        "dpi": "280",
        "mem": 7580
    },
    {
        "model": "OnePlus CPH2573",
        "os": "Android OS 14 / API-34 (U.17ba780-3cb8-4f27)",
        "cpu": "ARMv8 Kryo | 8",
        "gpu": "Adreno (TM) 750",
        "gpu_ver": "OpenGL ES 3.2 v1@700.0",
        "dpi": "320",
        "mem": 11520
    }
]

def gen_install_paths(package="com.dts.freefiremax"):
    t1 = base64.b64encode(os.urandom(16)).decode('ascii').rstrip('=').replace('/', '_').replace('+', '-')
    t2 = base64.b64encode(os.urandom(16)).decode('ascii').rstrip('=').replace('/', '_').replace('+', '-')
    base_dir = f"/data/app/~~{t1}==/{package}-{t2}=="
    lib_path = f"{base_dir}/lib/arm64"
    apk_hash = hashlib.md5(os.urandom(32)).hexdigest()
    apk_token = f"{apk_hash}|{base_dir}/base.apk"
    return lib_path, apk_token

def get_session_device(region="BD"):
    template = random.choice(REALISTIC_DEVICE_PROFILES)
    lib_path, apk_token = gen_install_paths("com.dts.freefiremax")
    mem_jitter = template["mem"] + random.randint(-60, 60)
    dev_id = f"Google|{str(uuid.uuid4())}"
    carrier = random.choice(INDIAN_CARRIERS) if region.upper() == "IND" else "Verizon"
    return {
        "device_id": dev_id,
        "model": template["model"],
        "os": template["os"],
        "cpu": template["cpu"],
        "gpu": template["gpu"],
        "gpu_ver": template["gpu_ver"],
        "dpi": template["dpi"],
        "mem": mem_jitter,
        "width": 1334,
        "height": 750,
        "carrier": carrier,
        "lib_path": lib_path,
        "apk_token": apk_token
    }

session_pool = []

def init_session_pool(pool_size=10):
    global session_pool
    session_pool = []
    proxies = get_proxies()
    for _ in range(max(1, pool_size)):
        session = requests.Session()
        if proxies:
            session.proxies.update(proxies)
        session.verify = False
        session.timeout = 10
        session_pool.append(session)

def get_pool_session():
    if not session_pool:
        session = requests.Session()
        proxies = get_proxies()
        if proxies:
            session.proxies.update(proxies)
        session.verify = False
        session.timeout = 10
        return session
    return random.choice(session_pool)

def FF(value):
    out = []
    while True:
        b = value & 0x7F
        value >>= 7
        if value:
            out.append(b | 0x80)
        else:
            out.append(b)
            break
    return bytes(out)

def GayRena(field_num, value):
    field_num = int(field_num)
    if isinstance(value, int):
        tag = (field_num << 3) | 0
        return FF(tag) + FF(value)
    elif isinstance(value, str):
        data = value.encode('utf-8')
        tag = (field_num << 3) | 2
        return FF(tag) + FF(len(data)) + data
    elif isinstance(value, bytes):
        tag = (field_num << 3) | 2
        return FF(tag) + FF(len(value)) + value
    elif isinstance(value, dict):
        sub_payload = xPro(value)
        tag = (field_num << 3) | 2
        return FF(tag) + FF(len(sub_payload)) + sub_payload
    else:
        raise TypeError(f"Unsupported type for field {field_num}: {type(value)}")

def xPro(fields_dict):
    payload = b''
    for key, value in fields_dict.items():
        field_num = int(key)
        if isinstance(value, list):
            if value and all(isinstance(v, int) for v in value):
                packed = b''.join(FF(v) for v in value)
                tag = (field_num << 3) | 2
                payload += FF(tag) + FF(len(packed)) + packed
            else:
                for elem in value:
                    payload += GayRena(field_num, elem)
        else:
            payload += GayRena(field_num, value)
    return payload

def Noob(packet):
    cipher = AES.new(aEsKeY, AES.MODE_CBC, aEsIv)
    pad_len = 16 - (len(packet) % 16)
    if pad_len == 0:
        pad_len = 16
    plaintext_padded = packet + bytes([pad_len]) * pad_len
    return cipher.encrypt(plaintext_padded)

def Pro(data):
    try:
        from google.protobuf.internal.decoder import _DecodeVarint, _DecodeVarint32
    except ImportError:
        def _DecodeVarint(buf, pos):
            res = 0
            shift = 0
            while True:
                b = buf[pos]
                pos += 1
                res |= (b & 0x7f) << shift
                shift += 7
                if not (b & 0x80):
                    return res, pos
        _DecodeVarint32 = _DecodeVarint

    pos = 0
    length = len(data)
    fields = {}
    while pos < length:
        key, pos = _DecodeVarint(data, pos)
        field_num = key >> 3
        wire_type = key & 7
        if wire_type == 0:
            value, pos = _DecodeVarint(data, pos)
        elif wire_type == 2:
            size, pos = _DecodeVarint32(data, pos)
            raw = data[pos:pos+size]
            pos += size
            try:
                decoded_str = raw.decode('utf-8')
                if decoded_str and all(c.isprintable() or c in '\r\n\t' for c in decoded_str):
                    value = decoded_str
                else:
                    value = Pro(raw)
            except Exception:
                try:
                    value = Pro(raw)
                except Exception:
                    value = raw.hex()
        elif wire_type == 5:
            value = int.from_bytes(data[pos:pos+4], "little")
            pos += 4
        elif wire_type == 1:
            value = int.from_bytes(data[pos:pos+8], "little")
            pos += 8
        else:
            break
        if field_num in fields:
            if not isinstance(fields[field_num], list):
                fields[field_num] = [fields[field_num]]
            fields[field_num].append(value)
        else:
            fields[field_num] = value
    return fields

def get_datadome_cookie(session):
    url = "https://api-sdk.datadome.co/sdk/"
    headers = {
        "Accept-Encoding": "gzip",
        "Connection": "Keep-Alive",
        "Content-Type": "application/x-www-form-urlencoded",
        "Host": "api-sdk.datadome.co",
        "User-Agent": OKHTTP_DATADOME_UA
    }
    now_ms = int(time.time() * 1000)
    data = (
        "cid=&ddv=1.13.9&ddvc=4.0.44&ddk=AE3F04AD3F0D3A462481A337485081"
        "&request=https%3A%2F%2Fffmconnect.ppmainecoonghj.com%2Fapi%2Fv2%2Foauth%2Fguest%3Aregister"
        "&os=Android&osr=14&osn=UPSIDE_DOWN_CAKE&osv=34"
        "&ua=GarenaMSDK%2F4.0.44%28SM-S918B%3BAndroid%2014%3Ben%3BUS%3Bapp%202.132.21%202019118525%3B%29"
        "&screen_x=1334&screen_y=750&screen_d=320"
        f"&events=%5B%7B%22id%22%3A1%2C%20%22message%22%3A%22response%20validation%22%2C%20%22source%22%3A%22sdk%22%2C%20%22date%22%3A{now_ms}%7D%5D"
        "&camera=%7B%22auth%22%3A%22false%22%2C%20%22info%22%3A%22%7B%7D%22%7D"
        "&mdl=SM-S918B&prd=dm3qxeea&mnf=samsung&dev=dm3q&hrd=qcom"
        "&fgp=samsung%2Fdm3qxeea%2Fdm3q%3A14%2FUP1A.231005.007%2FS918BXXU3BWJM%3Auser%2Frelease-keys"
        "&tgs=release-keys&inte=android-java-okhttp"
    )
    try:
        resp = session.post(url, headers=headers, data=data, timeout=10)
        if resp.status_code == 200:
            res_json = resp.json()
            cookie_str = res_json.get("cookie", "")
            match = re.search(r'datadome=([^;]+)', cookie_str)
            if match:
                dd_cookie = match.group(1)
                session.cookies.set("datadome", dd_cookie, domain=".ppmainecoonghj.com")
                return dd_cookie
    except Exception:
        pass
    return None

def RoFl(session, password):
    payload = {"app_id": 100067, "client_type": 2, "password": password, "source": 2}
    json_body = json.dumps(payload, separators=(',', ':'))
    signature = hmac.new(cLiEnTsEcReT.encode('utf-8'), json_body.encode('utf-8'), hashlib.sha256).hexdigest()
    
    endpoints = [
        "https://ffmconnect.ppmainecoonghj.com/api/v2/oauth/guest:register",
        "https://100067.connect.garena.com/api/v2/oauth/guest:register",
        "https://connect.garena.com/api/v2/oauth/guest:register"
    ]
    
    last_err = None
    
    for url in endpoints:
        wait_for_guest_register_slot()
        headers = {
            "Accept": "application/json",
            "Accept-Encoding": "gzip",
            "Authorization": f"Signature {signature}",
            "Connection": "Keep-Alive",
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": MSDK_USER_AGENT
        }
        if "ffmconnect" in url:
            headers["Host"] = "ffmconnect.ppmainecoonghj.com"
            get_datadome_cookie(session)
        try:
            resp = session.post(url, data=json_body, headers=headers, timeout=10)
            if resp.status_code == 200:
                data = resp.json()
                if data.get("code") == 0 and "data" in data and "uid" in data["data"]:
                    return str(data["data"]["uid"])
                else:
                    last_err = f"Register failed: {data}"
            elif resp.status_code == 429:
                retry_after = resp.headers.get("Retry-After")
                apply_guest_register_cooldown(retry_after)
                last_err = "429 Too Many Requests (Rate limited)"
                if retry_after:
                    last_err += f"; retry after {retry_after} seconds"
            else:
                last_err = f"HTTP {resp.status_code}: {resp.text}"
        except Exception as e:
            last_err = str(e)
            
    log_raw_error("GuestRegister", "All Endpoints Failed", "Error", last_err, note="Failed across all guest endpoints")
    raise Exception(f"Guest register failed across all endpoints: {last_err}")

def yEet(length=6, chars=string.ascii_uppercase + string.digits + "-_."):
    return ''.join(random.choice(chars) for _ in range(length))

def pWe(session=None):
    if session:
        try:
            res = session.get('https://api.ipify.org', timeout=3)
            if res.status_code == 200 and res.text.strip():
                return res.text.strip()
        except:
            pass
    try:
        res = requests.get('https://api.ipify.org', timeout=3)
        if res.status_code == 200 and res.text.strip():
            return res.text.strip()
    except:
        pass
    # Avoid returning "0.0.0.0" which is an immediate bot flag
    return f"{random.randint(103, 118)}.{random.randint(20, 240)}.{random.randint(10, 250)}.{random.randint(10, 250)}"

def sUs():
    return MSDK_USER_AGENT

def bRuH():
    return UNITY_USER_AGENT

def fInE(original):
    keystream = [0x30,0x30,0x30,0x32,0x30,0x31,0x37,0x30,0x30,0x30,0x30,0x30,0x32,0x30,0x31,0x37,
                 0x30,0x30,0x30,0x30,0x30,0x32,0x30,0x31,0x37,0x30,0x30,0x30,0x30,0x30,0x32,0x30]
    encoded = ""
    for i in range(len(original)):
        orig_byte = ord(original[i])
        key_byte = keystream[i % len(keystream)]
        result_byte = orig_byte ^ key_byte
        encoded += chr(result_byte)
    return encoded

def yAy(s):
    return ''.join(c if 32 <= ord(c) <= 126 else f'\\u{ord(c):04x}' for c in s)

def nOp(nick_b64):
    if not nick_b64:
        return ""
    try:
        decoded_bytes = base64.b64decode(nick_b64)
        key_len = len(nIcKXoR)
        xored = bytes([decoded_bytes[i] ^ nIcKXoR[i % key_len] for i in range(len(decoded_bytes))])
        return xored.decode('utf-8', errors='ignore')
    except:
        return nick_b64

def wOw(func, session, *args, max_retries=3, **kwargs):
    for attempt in range(max_retries):
        try:
            return func(session, *args, **kwargs)
        except Exception as e:
            if attempt == max_retries - 1:
                raise
            with pRiNtLoCk:
                print(f"🔄 [Retry {attempt+1}/{max_retries}] Step '{func.__name__}' encountered error: {e}. Retrying in 1s...")
            time.sleep(1.0)
    return None

def hAhA(session, password):
    return RoFl(session, password)


def gEnNiCkNaMe(session, language="en"):
    url = "https://loginbp.ppmainecoonghj.com/GenerateNickname"
    request_fields = {
        "1": str(language or "en"),
        "2": uuid.uuid4().hex
    }
    headers = {
        "Accept": "*/*",
        "Accept-Encoding": "deflate, gzip",
        "Authorization": "Bearer",
        "Content-Type": "application/x-www-form-urlencoded",
        "Host": "loginbp.ppmainecoonghj.com",
        "ReleaseVersion": RELEASE_VERSION,
        "User-Agent": UNITY_USER_AGENT,
        "X-GA": "v1 1",
        "X-GA-SV": "1797320727",
        "X-Unity-Version": "2018.4.12f1"
    }
    response = session.post(
        url,
        headers=headers,
        data=Noob(xPro(request_fields)),
        timeout=10
    )
    if response.status_code != 200:
        log_raw_error(
            "GenerateNickname",
            url,
            response.status_code,
            response.content,
            note="GenerateNickname HTTP error"
        )
        raise Exception(f"GenerateNickname failed with HTTP {response.status_code}")

    decoded = Pro(response.content)
    nickname = decoded.get(1)
    if isinstance(nickname, bytes):
        nickname = nickname.decode("utf-8", errors="ignore")
    if not isinstance(nickname, str):
        raise Exception(f"GenerateNickname returned no nickname: {decoded}")

    nickname = nickname.strip()
    if not re.fullmatch(r"[A-Za-z0-9_-]{3,12}", nickname):
        raise Exception(f"GenerateNickname returned invalid nickname: {nickname}")
    return nickname


def lMaO(session, uid, password):
    url = "https://100067.connect.garena.com/oauth/guest/token/grant"
    hdrs = {
        "Host": "100067.connect.garena.com",
        "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 12; SM-G998B Build/SP1A.210812.016)",
        "Content-Type": "application/x-www-form-urlencoded",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "Keep-Alive"
    }
    data = {
        "uid": str(uid),
        "password": str(password),
        "response_type": "token",
        "client_type": "2",
        "client_secret": cLiEnTsEcReT,
        "client_id": "100067"
    }
    try:
        resp = session.post(url, headers=hdrs, data=data, timeout=10)
        if resp.status_code == 200:
            rd = resp.json()
            open_id = rd.get("open_id") or (rd.get("data", {}).get("open_id") if isinstance(rd.get("data"), dict) else None)
            access_token = rd.get("access_token") or (rd.get("data", {}).get("access_token") if isinstance(rd.get("data"), dict) else None)
            if open_id and access_token:
                return access_token, open_id
            else:
                log_raw_error("TokenGrant_v1", url, resp.status_code, resp.text, note="Missing open_id or access_token in JSON")
        else:
            log_raw_error("TokenGrant_v1", url, resp.status_code, resp.text, note="HTTP error on TokenGrant v1")
    except Exception as e:
        log_raw_error("TokenGrant_v1", url, "Exception", str(e), note="Network exception on TokenGrant v1")

    # Fallback to api/v2/oauth/guest/token:grant
    url2 = "https://100067.connect.garena.com/api/v2/oauth/guest/token:grant"
    payload2 = {
        "client_id": 100067, "client_secret": cLiEnTsEcReT, "client_type": 2,
        "password": password, "response_type": "token", "uid": uid
    }
    headers2 = {"User-Agent": sUs(), "Content-Type": "application/json"}
    try:
        resp2 = session.post(url2, json=payload2, headers=headers2, timeout=10)
        if resp2.status_code != 200:
            log_raw_error("TokenGrant_v2", url2, resp2.status_code, resp2.text, note="TokenGrant v2 HTTP error")
            resp2.raise_for_status()
        data2 = resp2.json()
        if data2.get("code") != 0 and "data" not in data2:
            log_raw_error("TokenGrant_v2", url2, resp2.status_code, resp2.text, note=f"code != 0: {data2}")
            raise Exception(f"Token grant failed: {data2}")
        d = data2.get("data", data2)
        return d["access_token"], d["open_id"]
    except Exception as e:
        log_raw_error("TokenGrant_v2", url2, "Exception", str(e), note="TokenGrant v2 exception")
        raise

def gG(session, name, access_token, open_id, region, is_ghost=False, use_generated_name=False):
    global cOnSeCuTiVe
    url = "https://loginbp.ppmainecoonghj.com/MajorRegister"
    host = "loginbp.ppmainecoonghj.com"
    if not use_generated_name:
        clean_name = name[:7]
        if any(banned in clean_name.lower() for banned in ["garen", "freefire", "admin", "moderator", "hack", "cheat", "official"]):
            clean_name = f"P{yEet(5)}"
        if len(clean_name) < 3:
            clean_name = f"{clean_name}{yEet(3 - len(clean_name))}"

        suffix = str(random.randint(100, 9999))
        if len(clean_name) + len(suffix) + 1 <= 12:
            name = f"{clean_name}_{suffix}"
        else:
            name = f"{clean_name[:8]}{suffix[:4]}"
    lang_code = "pt" if is_ghost else rEgIoNlAnG.get(region.upper(), "en")
    encoded_result = fInE(open_id)
    field_unicode = yAy(encoded_result)
    field_bytes = codecs.decode(field_unicode, 'unicode_escape').encode('latin1')
    fields_dict = {
        "1": name,
        "2": access_token,
        "3": open_id,
        "5": 102000007,
        "6": 4,
        "7": 1,
        "13": 1,
        "14": field_bytes,
        "15": lang_code,
        "17": 2,
        "18": 2019118525,
        "20": 0,
        "21": CLIENT_VERSION,
        "22": "OB55"
    }
    plaintext = xPro(fields_dict)
    encrypted_payload = Noob(plaintext)
    headers = {
        "Accept": "*/*",
        "Accept-Encoding": "deflate, gzip",
        "Authorization": "Bearer",
        "Connection": "Keep-Alive",
        "Content-Type": "application/x-www-form-urlencoded",
        "Expect": "100-continue",
        "Host": host,
        "ReleaseVersion": RELEASE_VERSION,
        "User-Agent": UNITY_USER_AGENT,
        "X-GA": "v1 1",
        "X-GA-SV": "1795167952",
        "X-Unity-Version": "2018.4.12f1"
    }
    try:
        resp = session.post(url, headers=headers, data=encrypted_payload, timeout=15)
        if resp.status_code != 200:
            log_raw_error("MajorRegister", url, resp.status_code, resp.content, note="MajorRegister HTTP error")
            resp.raise_for_status()
        with iPlOcK:
            cOnSeCuTiVe = 0
        decoded_res = Pro(resp.content)
        # If server suggested another name (field 9), retry with suggested name
        if not decoded_res.get(3):
            sugg_name = None
            val9 = decoded_res.get(9)
            if isinstance(val9, str) and val9.strip():
                sugg_name = val9.strip()
            elif isinstance(val9, bytes):
                sugg_name = val9.decode('utf-8', errors='ignore').strip()
            
            # Robust fallback: extract field 9 string directly from raw bytes if needed
            if not sugg_name or not isinstance(sugg_name, str):
                match = re.search(rb'\x4a([\x01-\x7f])([a-zA-Z0-9_\-\#@!$%^&*()+=]{3,30})', resp.content)
                if match:
                    sugg_name = match.group(2).decode('utf-8', errors='ignore').strip()

            if sugg_name and isinstance(sugg_name, str) and len(sugg_name) >= 3:
                with pRiNtLoCk:
                    print(f"ℹ️ [MajorRegister] Name '{name}' triggered rename suggestion -> using '{sugg_name}'")
                fields_dict["1"] = sugg_name
                plaintext2 = xPro(fields_dict)
                encrypted_payload2 = Noob(plaintext2)
                resp2 = session.post(url, headers=headers, data=encrypted_payload2, timeout=15)
                if resp2.status_code == 200:
                    decoded_res2 = Pro(resp2.content)
                    if decoded_res2.get(3):
                        decoded_res = decoded_res2
                else:
                    log_raw_error("MajorRegister_SuggestedName", url, resp2.status_code, resp2.content, note="Retry with suggested name failed")
            
            # If still no account_id, retry with clean random alphanumeric name
            if not decoded_res.get(3):
                fallback_name = f"G{yEet(7)}"
                with pRiNtLoCk:
                    print(f"ℹ️ [MajorRegister] Retrying with clean random name '{fallback_name}'...")
                fields_dict["1"] = fallback_name
                plaintext3 = xPro(fields_dict)
                encrypted_payload3 = Noob(plaintext3)
                resp3 = session.post(url, headers=headers, data=encrypted_payload3, timeout=15)
                if resp3.status_code == 200:
                    decoded_res3 = Pro(resp3.content)
                    if decoded_res3.get(3):
                        decoded_res = decoded_res3
        if not decoded_res.get(3):
            log_raw_error("MajorRegister", url, resp.status_code, resp.content, note=f"account_id (field 3) missing. Decoded fields: {decoded_res}")
        return decoded_res
    except Exception as e:
        log_raw_error("MajorRegister", url, "Exception", str(e), note="MajorRegister request exception")
        with iPlOcK:
            cOnSeCuTiVe += 1
            if cOnSeCuTiVe >= 10:
                renew_tor_ip()
                time.sleep(1)
                cOnSeCuTiVe = 0
        raise

def nIcE(session, access_token, open_id, region, lang_code, platform="4", dev=None):
    if not dev:
        dev = get_session_device(region)
    url = "https://loginbp.ppmainecoonghj.com/MajorLogin"
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ip = pWe(session)
    device_model = dev["model"]
    carrier = dev["carrier"]
    gpu = dev["gpu"]
    
    fields = {
        3: now_str,
        4: "free fire",
        5: 1,
        7: CLIENT_VERSION,
        8: dev["os"],
        9: "Handheld",
        10: carrier,
        11: "WIFI",
        12: dev["width"],
        13: dev["height"],
        14: dev["dpi"],
        15: dev["cpu"],
        16: dev["mem"],
        17: gpu,
        18: dev["gpu_ver"],
        19: dev["device_id"],
        20: ip,
        21: lang_code,
        22: open_id,
        23: str(platform),
        24: "Handheld",
        25: device_model,
        26: region.upper(),
        29: access_token,
        30: 1,
        41: carrier,
        42: "WIFI",
        57: "1ac4b80ecf0478a44203bf8fac6120f5",
        60: 54817,
        61: 47782,
        62: 2519,
        63: 69,
        64: 24083,
        65: 28107,
        66: 50187,
        67: 54817,
        73: 2,
        74: dev["lib_path"],
        76: 2,
        77: dev["apk_token"],
        78: 2,
        79: 2,
        81: "64",
        83: "2019118525",
        85: 3,
        86: "OpenGLES3",
        87: 8191,
        88: int(platform),
        92: 13286,
        93: "android_max",
        94: "KqsHT9MWmRFol2HwS7jmKGtFGJdBmsQlnwCZdLy61lH1LAgqh+4lGAm35OZp4Luuauz5tnojnsd7LgZ7xqV0EUi5kcK+BfCRi2hjF9hG7yptRbcc",
        95: 111207,
        96: '{"cur_rate":null,"support_etc2":true}',
        97: 1,
        98: 1,
        99: str(platform),
        100: str(platform),
        102: b"",
        104: 19289,
        105: 1,
        106: "https://dl-bs.ggpolarbear.com/live/ABHotUpdates/|https://core-bs.ggpolarbear.com/live/ABHotUpdates/|ac2c27398b1d5d95a4b6b6e04fa94066",
        107: "1.7808b26c4b1c200c"
    }
    
    encrypted = Noob(xPro(fields))
    headers = {
        "Accept": "*/*",
        "Accept-Encoding": "deflate, gzip", 
        "Connection": "Keep-Alive",
        "Content-Type": "application/x-www-form-urlencoded", 
        "Expect": "100-continue",
        "Host": "loginbp.ppmainecoonghj.com",
        "ReleaseVersion": RELEASE_VERSION, 
        "User-Agent": UNITY_USER_AGENT,
        "X-GA": "v1 1", 
        "X-GA-SV": "1795167952",
        "X-Unity-Version": "2018.4.12f1"
    }
    try:
        resp = session.post(url, headers=headers, data=encrypted, timeout=15)
        if resp.status_code != 200:
            log_raw_error("MajorLogin", url, resp.status_code, resp.content, note="MajorLogin HTTP error / packet rejected by server")
            resp.raise_for_status()
        
        jwt_token = None
        match = re.search(rb'(eyJ[a-zA-Z0-9_\-]+\.eyJ[a-zA-Z0-9_\-]+\.[a-zA-Z0-9_\-]{43})', resp.content)
        if match:
            jwt_token = match.group(1).decode('utf-8')
        else:
            log_raw_error("MajorLogin", url, resp.status_code, resp.content, note="HTTP 200 OK, but no valid JWT token found in response!")
            
        try:
            decoded = Pro(resp.content)
        except Exception:
            decoded = {}
            
        return decoded, jwt_token
    except Exception as e:
        log_raw_error("MajorLogin", url, "Exception", str(e), note="MajorLogin exception")
        raise

def dUdE(session, region_code, jwt_token):
    url = "https://loginbp.ppmainecoonghj.com/ChooseRegion"
    if region_code.upper() == "CIS":
        region_code = "ru"
    else:
        region_code = region_code.upper()
    fields_dict = {"1": region_code}
    plaintext = xPro(fields_dict)
    encrypted_payload = Noob(plaintext)
    headers = {
        "Accept": "*/*",
        "Accept-Encoding": "deflate, gzip",
        "Authorization": f"Bearer {jwt_token}",
        "Connection": "Keep-Alive",
        "Content-Type": "application/x-www-form-urlencoded",
        "Expect": "100-continue",
        "Host": "loginbp.ppmainecoonghj.com",
        "ReleaseVersion": RELEASE_VERSION,
        "User-Agent": UNITY_USER_AGENT,
        "X-GA": "v1 1",
        "X-GA-SV": "1795167952",
        "X-Unity-Version": "2018.4.12f1"
    }
    try:
        resp = session.post(url, headers=headers, data=encrypted_payload, timeout=10)
        if resp.status_code != 200:
            log_raw_error("ChooseRegion", url, resp.status_code, resp.content, note=f"Failed to lock region to {region_code}")
            return False
        return True
    except Exception as e:
        log_raw_error("ChooseRegion", url, "Exception", str(e), note=f"ChooseRegion exception for {region_code}")
        return False

def bYe(session, jwt_token, client_url, open_id=None, region="BD", lang_code="bn", platform="4", dev=None):
    if not dev:
        dev = get_session_device(region)
    if not client_url:
        client_url = "clientbp.ppmainecoonghj.com"
    elif client_url.startswith("https://"):
        client_url = client_url[8:]
    elif client_url.startswith("http://"):
        client_url = client_url[7:]
    client_url = client_url.rstrip('/')
    url = f"https://{client_url}/GetLoginData"
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ip = pWe(session)
    device_model = dev["model"]
    carrier = dev["carrier"]
    city = random.choice(INDIAN_CITIES) if region.upper() == "IND" else "Dhaka"
    gpu = dev["gpu"]
    target_open_id = str(open_id) if open_id else "3abb1dd1786003ad53e72eac52ac774c"
    
    fields = {
        3: now_str,
        4: "free fire",
        5: 1,
        7: CLIENT_VERSION,
        8: dev["os"],
        9: "Handheld",
        10: carrier,
        11: "WIFI",
        12: dev["width"],
        13: dev["height"],
        14: dev["dpi"],
        15: dev["cpu"],
        16: dev["mem"],
        17: gpu,
        18: dev["gpu_ver"],
        19: dev["device_id"],
        20: ip,
        21: lang_code if lang_code else "en",
        22: target_open_id,
        23: str(platform),
        24: "Handheld",
        25: device_model,
        26: region.upper(),
        29: jwt_token,
        30: 1,
        41: carrier,
        42: "WIFI",
        57: "1ac4b80ecf0478a44203bf8fac6120f5",
        60: 54817,
        61: 47782,
        62: 2519,
        63: 69,
        64: 24083,
        65: 28107,
        66: 50187,
        67: 54817,
        73: 2,
        74: dev["lib_path"],
        76: 2,
        77: dev["apk_token"],
        78: 2,
        79: 2,
        81: "64",
        83: "2019118525",
        85: 3,
        86: "OpenGLES3",
        87: 8191,
        88: int(platform),
        90: city,
        91: "C",
        92: 13286,
        93: "android_max",
        94: "KqsHT9MWmRFol2HwS7jmKGtFGJdBmsQlnwCZdLy61lH1LAgqh+4lGAm35OZp4Luuauz5tnojnsd7LgZ7xqV0EUi5kcK+BfCRi2hjF9hG7yptRbcc",
        95: 111207,
        96: '{"cur_rate":null,"support_etc2":true}',
        97: 1,
        98: 1,
        99: "0",
        100: str(platform),
        102: b"",
        103: 1,
        104: 19289,
        105: 1,
        106: "https://dl-bs.ggpolarbear.com/live/ABHotUpdates/|https://core-bs.ggpolarbear.com/live/ABHotUpdates/|ac2c27398b1d5d95a4b6b6e04fa94066",
        107: "1.7808b26c4b1c200c"
    }
    
    plaintext = xPro(fields)
    encrypted_payload = Noob(plaintext)
    
    headers = {
        'Accept': "*/*",
        'Accept-Encoding': "deflate, gzip",
        'Authorization': f"Bearer {jwt_token}",
        'Connection': "Keep-Alive",
        'Content-Type': "application/x-www-form-urlencoded",
        'Host': client_url,
        'ReleaseVersion': RELEASE_VERSION,
        'User-Agent': UNITY_USER_AGENT,
        "X-GA": "v1 1",
        "X-GA-SV": "1795167953",
        'X-Unity-Version': "2018.4.12f1"
    }
    
    try:
        resp = session.post(url, headers=headers, data=encrypted_payload, timeout=10)
        if resp.status_code != 200:
            log_raw_error("GetLoginData", url, resp.status_code, resp.content, note="Account activation / GetLoginData returned non-200")
            return False
        return True
    except Exception as e:
        log_raw_error("GetLoginData", url, "Exception", str(e), note="GetLoginData connection exception")
        return False

def hElLo(jwt_token):
    try:
        parts = jwt_token.split('.')
        if len(parts) != 3:
            return None, None
        payload = parts[1]
        payload += '=' * (4 - len(payload) % 4)
        data = json.loads(base64.b64decode(payload))
        lock_region = data.get("lock_region") or data.get("noti_region")
        raw_nick = data.get("nickname")
        if raw_nick:
            nickname = nOp(raw_nick)
        else:
            nickname = ""
        return lock_region, nickname
    except:
        return None, None

class AcCoUnTcReAtOr:
    def __init__(self, region, nickname_prefix, password_prefix, password_mode, auto_activate, total_target, threads=10, ghost=False):
        self.region = region.upper()
        self.nickname_prefix = nickname_prefix[:7]
        self.password_prefix = password_prefix.upper()
        self.password_mode = password_mode
        self.auto_activate = auto_activate
        self.total_target = max(1, total_target)
        self.threads = max(1, min(threads, self.total_target))
        self.ghost = ghost
        self.results = []
        self.lock = threading.Lock()
        self.created_count = 0
        self.fail_counter = 0
        self.ip_blocked = False
        self.stop = False
        self.results_lock = threading.Lock()
        self.saved_uids = set()
        self.file_lock = threading.Lock()

    def load_existing_uids(self):
        if self.ghost:
            folder = "GEN/GHOST"
        else:
            folder = f"GEN/{self.region}"
        txt_path = os.path.join(folder, f"Accounts-{self.region}.txt")
        json_path = os.path.join(folder, f"Accounts-{self.region}.json")
        try:
            if os.path.exists(txt_path):
                with open(txt_path, 'r', encoding='utf-8', errors='ignore') as f:
                    for line in f:
                        match = re.search(r'UiD = (\d+)', line)
                        if match:
                            self.saved_uids.add(match.group(1))
            if os.path.exists(json_path):
                with open(json_path, 'r', encoding='utf-8') as f:
                    content = f.read().strip()
                    if content:
                        j_data = json.loads(content)
                        if isinstance(j_data, list):
                            for item in j_data:
                                if isinstance(item, dict) and "uid" in item:
                                    self.saved_uids.add(str(item["uid"]))
        except:
            pass

    def gEnPaSs(self):
        r1 = yEet(6)
        r2 = yEet(6)
        plain = f"{self.password_prefix}_{r1}-VAIBHAV{r2}"
        api_pass = hashlib.sha256(plain.encode('utf-8')).hexdigest().upper()
        if self.password_mode == "hash":
            return api_pass, api_pass
        return plain, api_pass

    def save_single_account(self, acc):
        if self.ghost:
            folder = "GEN/GHOST"
        else:
            folder = f"GEN/{self.region}"
        try:
            os.makedirs(folder, exist_ok=True)
        except:
            folder = "."
        txt_path = os.path.join(folder, f"Accounts-{self.region}.txt")
        json_path = os.path.join(folder, f"Accounts-{self.region}.json")
        
        with self.file_lock:
            try:
                uid = str(acc.get('uid', ''))
                saved = False
                
                # --- 1. SAVE TO TXT ---
                existing_uids = set()
                if os.path.exists(txt_path):
                    with open(txt_path, 'r', encoding='utf-8', errors='ignore') as f:
                        for line in f:
                            match = re.search(r'UiD = (\d+)', line)
                            if match:
                                existing_uids.add(match.group(1))
                
                if uid not in existing_uids:
                    with open(txt_path, 'a', encoding='utf-8') as f:
                        line = f"BOT = {acc.get('game_uid', '')} | UiD = {uid} | PassWord = {acc.get('password', '')} | NamE = {acc.get('nickname', '')} | ReGioN = {acc.get('region', '')}\n"
                        f.write(line)
                    saved = True
                
                # --- 2. SAVE TO JSON ---
                json_data = []
                if os.path.exists(json_path):
                    try:
                        with open(json_path, 'r', encoding='utf-8') as jf:
                            content = jf.read().strip()
                            if content:
                                loaded = json.loads(content)
                                if isinstance(loaded, list):
                                    json_data = loaded
                    except Exception:
                        json_data = []
                
                existing_json_uids = {str(item.get("uid")) for item in json_data if isinstance(item, dict)}
                if uid not in existing_json_uids:
                    json_entry = {
                        "region": acc.get("region", self.region),
                        "GameUid": str(acc.get("game_uid", "")),
                        "GameName": acc.get("nickname", ""),
                        "uid": uid,
                        "password": acc.get("password", ""),
                        "plain_password": acc.get("plain_password", ""),
                        "activated": acc.get("activated", False),
                        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }
                    json_data.append(json_entry)
                    temp_json = json_path + ".tmp"
                    with open(temp_json, 'w', encoding='utf-8') as jf:
                        json.dump(json_data, jf, indent=2, ensure_ascii=False)
                    os.replace(temp_json, json_path)
                    saved = True
                
                if saved:
                    with self.results_lock:
                        self.saved_uids.add(uid)
                    return True
            except Exception as e:
                pass
        return False

    def cReAtE(self, thread_id):
        if self.stop or self.ip_blocked:
            return None
        session = get_pool_session()
        dev = get_session_device(self.region)
        try:
            store_pass, api_pass = self.gEnPaSs()
            uid = wOw(hAhA, session, api_pass)
            if not uid:
                return None
            
            with self.results_lock:
                if uid in self.saved_uids:
                    return None
            
            access_token, open_id = wOw(lMaO, session, uid, api_pass)
            language = "pt" if self.ghost else rEgIoNlAnG.get(self.region, "en")
            try:
                generated_name = wOw(gEnNiCkNaMe, session, language)
            except Exception as e:
                with pRiNtLoCk:
                    print(
                        f"⚠️ [Thread-{thread_id}] GenerateNickname failed; "
                        f"using local name: {e}",
                        flush=True
                    )
                generated_name = self.nickname_prefix
            reg_resp = wOw(
                gG,
                session,
                generated_name,
                access_token,
                open_id,
                self.region,
                self.ghost,
                use_generated_name=True
            )
            account_id = reg_resp.get(3)
            if not account_id:
                raise Exception("No account_id")
            account_id = str(account_id)
            lang_code = rEgIoNlAnG.get(self.region, "en") if not self.ghost else "pt"
            login_resp, jwt_token = wOw(nIcE, session, access_token, open_id, self.region, lang_code, "4", dev)
            if not jwt_token:
                raise Exception("No JWT")
            lock_region, nickname = hElLo(jwt_token)
            if not nickname:
                nickname = self.nickname_prefix
            need_lock = False
            final_jwt = jwt_token
            client_url = None
            if not self.ghost:
                if lock_region and lock_region not in (None, 'None', '..', ''):
                    if lock_region != self.region.upper():
                        need_lock = True
                else:
                    need_lock = True
                if need_lock:
                    dUdE(session, self.region, jwt_token)
                    login_resp2, jwt_token2 = wOw(nIcE, session, access_token, open_id, self.region, lang_code, "4", dev)
                    if jwt_token2:
                        final_jwt = jwt_token2
                        lock_region2, nickname2 = hElLo(jwt_token2)
                        if nickname2:
                            nickname = nickname2
                        lock_region = lock_region2
                    else:
                        lock_region = None
                last_resp = login_resp2 if need_lock and 'login_resp2' in locals() else login_resp
                client_url_raw = last_resp.get(10)
                if isinstance(client_url_raw, str):
                    client_url = client_url_raw
                elif isinstance(client_url_raw, list):
                    client_url = client_url_raw[0] if client_url_raw else None
                if client_url and client_url.startswith("https://"):
                    client_url = client_url[8:]
                if not client_url:
                    if self.region.upper() == "IND":
                        client_url = "client.ind.freefiremobile.com"
                    elif self.region.upper() in ["BR","US","NA","SAC"]:
                        client_url = "client.us.freefiremobile.com"
                    else:
                        client_url = "clientbp.ppmainecoonghj.com"
            else:
                client_url = "clientbp.ppmainecoonghj.com"
                lock_region = "GHOST"
            activated = False
            if self.auto_activate and final_jwt and client_url and not self.ghost:
                try:
                    activated = wOw(bYe, session, final_jwt, client_url, open_id, self.region, lang_code, "4", dev)
                except Exception:
                    activated = False
            final_region = lock_region if lock_region and not self.ghost else "GHOST"
            stored_password = api_pass
            
            acc = {
                "nickname": nickname,
                "game_uid": account_id,
                "region": final_region,
                "uid": str(uid),
                "password": stored_password,
                "plain_password": store_pass,
                "activated": activated
            }
            
            with self.results_lock:
                self.saved_uids.add(uid)
            
            return acc
        except Exception as e:
            with pRiNtLoCk:
                print(f"⚠️ [Thread-{thread_id}] Pipeline aborted for this attempt: {e}", flush=True)
            return None

    def wOrKeR(self, thread_id):
        global ACCOUNT_COUNTER_FOR_IP_ROTATION
        threading.current_thread().name = f"T{thread_id}"
        while not self.stop:
            if self.created_count >= self.total_target:
                break
            with iPlOcK:
                ACCOUNT_COUNTER_FOR_IP_ROTATION += 1
                if ACCOUNT_COUNTER_FOR_IP_ROTATION >= IP_ROTATION_INTERVAL:
                    ACCOUNT_COUNTER_FOR_IP_ROTATION = 0
                    renew_tor_ip()
                    time.sleep(0.5)
            acc = self.cReAtE(thread_id)
            if acc:
                with self.lock:
                    self.created_count += 1
                    self.results.append(acc)
                self.save_single_account(acc)
                output_line = (
                    f"{CLR_G}[{self.created_count}/{self.total_target}]{CLR_RESET} "
                    f"{CLR_C}BOT{CLR_RESET} = {CLR_W}{acc.get('game_uid', '')}{CLR_RESET} | "
                    f"{CLR_Y}UiD{CLR_RESET} = {CLR_W}{acc.get('uid', '')}{CLR_RESET} | "
                    f"{CLR_M}PassWord{CLR_RESET} = {CLR_W}{acc.get('password', '')}{CLR_RESET} | "
                    f"{CLR_G}NamE{CLR_RESET} = {CLR_C}{acc.get('nickname', '')}{CLR_RESET} | "
                    f"{CLR_R}ReGioN{CLR_RESET} = {CLR_G}{acc.get('region', '')}{CLR_RESET}"
                )
                print(output_line, flush=True)
                time.sleep(random.uniform(0.6, 1.2))
            else:
                time.sleep(random.uniform(0.5, 1.0))
        if self.created_count >= self.total_target:
            self.stop = True

    def rUn(self):
        self.load_existing_uids()
        start_tor()
        time.sleep(0.5)
        init_session_pool(self.threads)
        
        workers_count = min(self.threads, self.total_target)
        print(f"{CLR_C}[*] Starting {workers_count} thread(s) to generate {self.total_target} account(s) for region [{CLR_G}{self.region}{CLR_C}]...{CLR_RESET}\n")
        
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=workers_count) as executor:
            futures = []
            for i in range(workers_count):
                futures.append(executor.submit(self.wOrKeR, i+1))
            
            while self.created_count < self.total_target and not self.stop:
                time.sleep(0.5)
            
            self.stop = True
            for future in futures:
                try:
                    future.cancel()
                except:
                    pass
        print(f"\n{CLR_G}[+] Finished! Successfully generated {self.created_count}/{self.total_target} account(s).{CLR_RESET}")
        folder = "GEN/GHOST" if self.ghost else f"GEN/{self.region}"
        print(f"{CLR_C}[+] Output files:{CLR_RESET}")
        print(f"    📄 TXT  : {CLR_W}{folder}/Accounts-{self.region}.txt{CLR_RESET}")
        print(f"    📋 JSON : {CLR_W}{folder}/Accounts-{self.region}.json{CLR_RESET}")
        return self.results

def normalize_region(val):
    if not val:
        return "BD"
    val = str(val).strip().upper()
    if val.isdigit():
        idx = int(val)
        if 1 <= idx <= len(REGION_DISPLAY):
            return REGION_DISPLAY[idx - 1][0]
    for code, name in REGION_DISPLAY:
        if val == code.upper():
            return code
    return val if val in rEgIoNlIsT else "BD"

def create_accounts_api(region="BD", count=1, nickname_prefix=None):
    region = normalize_region(region)
    count = max(1, min(int(count), 20))
    if not nickname_prefix:
        nickname_prefix = f"G100{region[:2]}"[:7]
    creator = AcCoUnTcReAtOr(
        region=region,
        nickname_prefix=nickname_prefix,
        password_prefix=PaSsWoRd,
        password_mode="hash",
        auto_activate=AuToAcT,
        total_target=count,
        threads=min(count, 5),
        ghost=GhOsT
    )
    return creator.rUn()

def bAnNeR():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\n")
    if CFONTS:
        try:
            print(render('GARENA', font='block', colors=['red', 'yellow'], align='center'))
            print(render('100 BD', font='block', colors=['cyan', 'yellow'], align='center'))
        except Exception:
            pass
    else:
        print(f"""{CLR_R}
             ██████╗   █████╗  ██████╗  ███████╗ ███╗   ██╗  █████╗  
            ██╔════╝  ██╔══██╗ ██╔══██╗ ██╔════╝ ████╗  ██║ ██╔══██╗ 
            ██║  ███╗ ███████║ ██████╔╝ █████╗   ██╔██╗ ██║ ███████║ 
            ██║   ██║ ██╔══██║ ██╔══██╗ ██╔══╝   ██║╚██╗██║ ██╔══██║ 
            ╚██████╔╝ ██║  ██║ ██║  ██║ ███████╗ ██║ ╚████║ ██║  ██║ 
             ╚═════╝  ╚═╝  ╚═╝ ╚═╝  ╚═╝ ╚══════╝ ╚═╝  ╚═══╝ ╚═╝  ╚═╝ 
{CLR_C}
                  ██╗  ██████╗   ██████╗      ██████╗  ██████╗  
                 ███║ ██╔═████╗ ██╔═████╗     ██╔══██╗ ██╔══██╗ 
                 ╚██║ ██║██╔██║ ██║██╔██║     ██████╔╝ ██║  ██║ 
                  ██║ ████╔╝██║ ████╔╝██║     ██╔══██╗ ██║  ██║ 
                  ██║ ╚██████╔╝ ╚██████╔╝     ██████╔╝ ██████╔╝ 
                  ╚═╝  ╚═════╝   ╚═════╝      ╚═════╝  ╚═════╝  
{CLR_RESET}""")
    print(f"{CLR_C}" + "═══ [ OB55 GUEST GENERATOR ] ═══".center(60) + f"{CLR_RESET}")
    print(f"{CLR_Y}" + "★ POWERED BY GARENA100BD ★".center(60) + f"{CLR_RESET}\n")

def select_region():
    print(f"{CLR_C}┌─────────────────────────────────────────────────────┐{CLR_RESET}")
    print(f"{CLR_C}│{CLR_Y}             SELECT SERVER REGION                    {CLR_C}│{CLR_RESET}")
    print(f"{CLR_C}├─────────────────────────────────────────────────────┤{CLR_RESET}")
    for idx, (code, name) in enumerate(REGION_DISPLAY, start=1):
        print(f"{CLR_C}│{CLR_G}  [{idx:2d}]{CLR_W} {code:<8}{CLR_DIM} - {CLR_C}{name:<35}{CLR_C}│{CLR_RESET}")
    print(f"{CLR_C}└─────────────────────────────────────────────────────┘{CLR_RESET}")
    
    while True:
        try:
            choice = input(f"\n{CLR_Y}👉 Select Region (number 1-15 or code) [{CLR_G}Default: 1 / BD{CLR_Y}]: {CLR_RESET}").strip().upper()
            if not choice:
                return "BD"
            if choice.isdigit():
                idx = int(choice)
                if 1 <= idx <= len(REGION_DISPLAY):
                    return REGION_DISPLAY[idx - 1][0]
                else:
                    print(f"{CLR_R}❌ Invalid selection. Please enter a number between 1 and {len(REGION_DISPLAY)}.{CLR_RESET}")
                    continue
            for code, name in REGION_DISPLAY:
                if choice == code:
                    return code
            print(f"{CLR_R}❌ Unknown region code '{choice}'. Please pick from the list above.{CLR_RESET}")
        except (KeyboardInterrupt, EOFError):
            print(f"\n{CLR_R}Exiting...{CLR_RESET}")
            sys.exit(0)

def select_total():
    while True:
        try:
            val = input(f"{CLR_Y}👉 How many accounts/IDs to create? [{CLR_G}Default: 10{CLR_Y}]: {CLR_RESET}").strip()
            if not val:
                return 10
            if val.isdigit() and int(val) > 0:
                return int(val)
            print(f"{CLR_R}❌ Please enter a positive number (e.g. 5, 10, 50).{CLR_RESET}")
        except (KeyboardInterrupt, EOFError):
            print(f"\n{CLR_R}Exiting...{CLR_RESET}")
            sys.exit(0)

def select_nickname():
    try:
        val = input(f"{CLR_Y}👉 Enter Nickname prefix (max 7 chars) [{CLR_G}Default: G100BD{CLR_Y}]: {CLR_RESET}").strip()
        if not val:
            return "G100BD"
        if any(banned in val.lower() for banned in ["garen", "freefire", "admin", "moderator", "hack", "cheat", "official"]):
            print(f"{CLR_Y}⚠️  Notice: Direct 'Garena'/'FreeFire'/admin names are blocked by game server rules.{CLR_RESET}")
            print(f"{CLR_G}👉 Using 'G100BD' so account creation succeeds.{CLR_RESET}")
            return "G100BD"
        return val[:7]
    except (KeyboardInterrupt, EOFError):
        print(f"\n{CLR_R}Exiting...{CLR_RESET}")
        sys.exit(0)

def select_threads(total):
    default_th = min(10, total)
    while True:
        try:
            val = input(f"{CLR_Y}👉 Enter Thread count [{CLR_G}Default: {default_th}{CLR_Y}]: {CLR_RESET}").strip()
            if not val:
                return default_th
            if val.isdigit() and int(val) > 0:
                th = int(val)
                return min(th, 50)
            print(f"{CLR_R}❌ Please enter a valid thread number between 1 and 50.{CLR_RESET}")
        except (KeyboardInterrupt, EOFError):
            print(f"\n{CLR_R}Exiting...{CLR_RESET}")
            sys.exit(0)

def mAiN():
    start_version_auto_update()
    bAnNeR()
    region = select_region()
    total = select_total()
    nickname = select_nickname()
    threads = select_threads(total)
    
    print(f"\n{CLR_M}======================================================={CLR_RESET}")
    print(f"  {CLR_R}📌 {CLR_W}Server Region  : {CLR_G}{region}{CLR_RESET}")
    print(f"  {CLR_R}📌 {CLR_W}Total Accounts : {CLR_Y}{total}{CLR_RESET}")
    print(f"  {CLR_R}📌 {CLR_W}Nickname       : {CLR_C}{nickname}{CLR_RESET}")
    print(f"  {CLR_R}📌 {CLR_W}Threads        : {CLR_M}{threads}{CLR_RESET}")
    print(f"{CLR_M}======================================================={CLR_RESET}\n")
    
    creator = AcCoUnTcReAtOr(
        region=region,
        nickname_prefix=nickname,
        password_prefix=PaSsWoRd,
        password_mode="hash",
        auto_activate=AuToAcT,
        total_target=total,
        threads=threads,
        ghost=GhOsT
    )
    creator.rUn()
    try:
        input(f"\n{CLR_DIM}Press Enter to exit...{CLR_RESET}")
    except (KeyboardInterrupt, EOFError):
        pass

if __name__ == "__main__":
    if "--api" in sys.argv:
        from main import run_api
        run_api()
    else:
        mAiN()
