# ═══════════════════════════════════════════════════════════════
# login_engine.py — WORKING LOGIN ENGINE
# ═══════════════════════════════════════════════════════════════

import asyncio, random, uuid, time, json, os, hashlib, base64
import httpx
from datetime import datetime
from google_play_scraper import app as play_scraper
from protobuf_decoder.protobuf_decoder import Parser
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

try:
    from Pb2 import MajoRLoGinrEs_pb2, PorTs_pb2, MajoRLoGinrEq_pb2
except ImportError:
    class _MockProto:
        def __init__(self, **kwargs):
            self.__dict__.update(kwargs)
            self.memory_available = type('MemoryAvailable', (), {'version': 0, 'hidden_value': 0})()
            self.account_uid = None
            self.token = None
            self.key = None
            self.iv = None
            self.url = None
            self.region = None
            self.timestamp = None
            self.Online_IP_Port = None
            self.AccountIP_Port = None
            self.AccountName = None
            self.Clan_ID = None
            self.Clan_Compiled_Data = None
        def ParseFromString(self, data):
            pass
        def SerializeToString(self):
            return b""
        def __getattr__(self, name):
            return self.__dict__.get(name, None)
        def __setattr__(self, name, value):
            self.__dict__[name] = value

    class _MockModule:
        def __getattr__(self, name):
            return _MockProto

    MajoRLoGinrEs_pb2 = _MockModule()
    PorTs_pb2 = _MockModule()
    MajoRLoGinrEq_pb2 = _MockModule()

AES_KEY = b'Yg&tc%DEuh6%Zc^8'
AES_IV  = b'6oyZDr22E3ychjM%'

REGION_LANG = {
    "BD": "bn", "IND": "hi", "PK": "ur", "SG": "en", "ID": "id",
    "ME": "ar", "VN": "vi", "TW": "zh", "CIS": "ru", "TH": "th",
    "EU": "en", "US": "en", "SAC": "es", "LK": "en", "BR": "pt",
}

DEFAULT_HEADERS = {
    'User-Agent': 'UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)',
    'Connection': 'Keep-Alive', 'Accept-Encoding': 'deflate, gzip',
    'Content-Type': 'application/x-www-form-urlencoded',
    'Expect': '100-continue', 'X-Unity-Version': '2018.4.12f1',
    'X-GA-SV': '1795167952', 'X-GA': 'v1 1', 'ReleaseVersion': 'OB55'
}


def _pb_varint(n):
    if n < 0: n = (1 << 64) + n
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        if n: b |= 0x80
        out.append(b)
        if not n: break
    return bytes(out)


def _pb_tag(f, w): return _pb_varint((f << 3) | w)


def _pb_field(f, v):
    if isinstance(v, bool): v = int(v)
    if isinstance(v, int): return _pb_tag(f, 0) + _pb_varint(v)
    if isinstance(v, str):
        d = v.encode('utf-8')
        return _pb_tag(f, 2) + _pb_varint(len(d)) + d
    if isinstance(v, (bytes, bytearray)):
        d = bytes(v)
        return _pb_tag(f, 2) + _pb_varint(len(d)) + d
    return b""


async def aes_encrypt(payload, key, iv):
    cipher = AES.new(key, AES.MODE_CBC, iv)
    return cipher.encrypt(pad(payload, AES.block_size))


def get_proto_field(d, key, default=None):
    if not d or not isinstance(d, dict): return default
    if key in d: return d[key].get('data', default)
    if str(key) in d: return d[str(key)].get('data', default)
    return default


async def parse_results(parsed_results):
    result_dict = {}
    for result in parsed_results:
        field_data = {"wire_type": result.wire_type}
        if result.wire_type in ("varint", "string", "bytes"):
            field_data["data"] = result.data
        elif result.wire_type == "length_delimited":
            if hasattr(result.data, "results"):
                field_data["data"] = await parse_results(result.data.results)
            elif isinstance(result.data, list):
                field_data["data"] = await parse_results(result.data)
            else:
                field_data["data"] = str(result.data)
        result_dict[str(result.field)] = field_data
    return result_dict


async def get_playstore_version():
    loop = asyncio.get_event_loop()
    try:
        res = await loop.run_in_executor(
            None, lambda: play_scraper('com.dts.freefiremax', lang='en', country='bd'))
        return res.get("version", "2.132.21")
    except Exception:
        return "2.132.21"


async def version_config(client_http, region="BD"):
    app_version = await get_playstore_version()
    lang = REGION_LANG.get(region, "en")
    api_url = (f"https://version.ffmax.purplevioleto.com/live/ver.php?version={app_version}"
               f"&lang={lang}&device=android&channel=android_max&appstore=googleplay_max"
               f"&region={region}&release_version=OB55&whitelist_version=1.8.1&whitelist_sp_version=1.0.0"
               f"&device_name=samsung%20SM-S9180&device_CPU=x86-64%20SSE3%20SSE4.1%20SSE4.2%20AVX"
               f"&device_GPU=Adreno%20%28TM%29%20750&device_mem=5944")
    hdrs = {
        'User-Agent': 'UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)',
        'Accept': '*/*',
        'Accept-Encoding': 'deflate, gzip',
        'Content-Type': 'application/x-www-form-urlencoded',
        'Host': 'version.ffmax.purplevioleto.com',
        'X-GA-SV': '1795167938',
        'X-Unity-Version': '2018.4.12f1'
    }
    try:
        res = await client_http.get(api_url, headers=hdrs)
        data = res.json()
        return data.get("latest_release_version", "OB55"), data.get("remote_version", "2.132.21"), data.get("server_url", "https://loginbp.ppmainecoonghj.com/")
    except Exception:
        return "OB55", "2.132.21", "https://loginbp.ppmainecoonghj.com/"


async def get_access_token(client_http, uid, password):
    url = "https://100067.connect.garena.com/oauth/guest/token/grant"
    hdrs = {
        "Host": "100067.connect.garena.com",
        "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 12; SM-G998B Build/SP1A.210812.016)",
        "Content-Type": "application/x-www-form-urlencoded",
        "Accept-Encoding": "gzip, deflate, br", "Connection": "close"
    }
    data = {
        "uid": str(uid), "password": str(password), "response_type": "token",
        "client_type": "2",
        "client_secret": "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3",
        "client_id": "100067"
    }
    for _ in range(3):
        try:
            r = await client_http.post(url, headers=hdrs, data=data)
            if r.status_code == 200:
                rd = r.json()
                return rd.get("open_id"), rd.get("access_token"), rd.get("platform", 4)
        except Exception:
            pass
        await asyncio.sleep(0.5)
    return None


def gen_install_paths(package="com.dts.freefiremax"):
    t1 = base64.b64encode(os.urandom(16)).decode('ascii').rstrip('=').replace('/', '_').replace('+', '-')
    t2 = base64.b64encode(os.urandom(16)).decode('ascii').rstrip('=').replace('/', '_').replace('+', '-')
    base_dir = f"/data/app/~~{t1}==/{package}-{t2}=="
    lib_path = f"{base_dir}/lib/arm64"
    apk_hash = hashlib.md5(os.urandom(32)).hexdigest()
    apk_token = f"{apk_hash}|{base_dir}/base.apk"
    return lib_path, apk_token


async def build_majorlogin_payload(open_id, access_token, platform, client_version):
    try:
        p_str = str(platform) if platform else "4"
        p_int = int(platform) if platform else 4
        lib_path, apk_token = gen_install_paths("com.dts.freefiremax")
        proto = None
        try:
            from Pb2 import MajoRLoGinrEq_pb2 as ML
            proto = ML.MajorLogin()
        except Exception:
            proto = _MockProto()
            
        proto.event_time = str(datetime.now())[:-7]
        proto.game_name = "free fire"
        proto.platform_id = 1
        proto.client_version = str(client_version) if client_version else "2.132.21"
        proto.client_version_code = "2019118525"
        proto.system_software = "Android OS 14 / API-34 (UP1A.231005.007/S918BXXU3BWJM)"
        proto.system_hardware = "Handheld"
        proto.device_type = "Handheld"
        proto.screen_width = 1334
        proto.screen_height = 750
        proto.screen_dpi = "320"
        proto.processor_details = "ARMv8 Kryo | 8"
        proto.memory = 7650 + random.randint(-50, 50)
        proto.gpu_renderer = "Adreno (TM) 740"
        proto.gpu_version = "OpenGL ES 3.2 v1@615.0"
        proto.unique_device_id = f"Google|{str(uuid.uuid4())}"
        proto.client_ip = f"{random.randint(103,223)}.{random.randint(10,250)}.{random.randint(10,250)}.{random.randint(10,250)}"
        proto.language = "en"
        proto.open_id = str(open_id)
        proto.open_id_type = p_str
        proto.login_open_id_type = p_int
        proto.access_token = str(access_token)
        proto.login_by = 2
        proto.platform_sdk_id = 1
        proto.origin_platform_type = p_str
        proto.primary_platform_type = p_str
        proto.reg_avatar = 2
        proto.channel_type = 2
        proto.telecom_operator = "Verizon"
        proto.network_operator_a = "Verizon"
        proto.network_type = "WIFI"
        proto.network_type_a = "WIFI"
        proto.cpu_type = 2
        proto.cpu_architecture = "64"
        proto.graphics_api = "OpenGLES3"
        proto.supported_astc_bitset = 8191
        proto.client_using_version = "1ac4b80ecf0478a44203bf8fac6120f5"
        proto.loading_time = 15078
        proto.release_channel = "android_max"
        proto.extra_info = "KqsHT9MWmRFol2HwS7jmKGtFGJdBmsQlnwCZdLy61lH1LAgqh+4lGAm35OZp4Luuauz5tnojnsd7LgZ7xqV0EUi5kcK+BfCRi2hjF9hG7yptRbcc"
        proto.android_engine_init_flag = 111207
        proto.if_push = 1
        proto.is_vpn = 0
        proto.memory_available.version = 55
        proto.memory_available.hidden_value = 81
        proto.external_storage_total = 49973
        proto.external_storage_available = 11338
        proto.internal_storage_total = 854
        proto.internal_storage_available = 11466
        proto.game_disk_storage_total = 49973
        proto.game_disk_storage_available = 11466
        proto.external_sdcard_total_storage = 49973
        proto.external_sdcard_avail_storage = 11466
        proto.library_path = lib_path
        proto.library_token = apk_token
        
        # Pure protobuf serialization aligned with OB55
        fields_map = [
            (3, proto.event_time), (4, proto.game_name), (5, proto.platform_id),
            (7, "2.132.21"), (8, "Android OS 14 / API-34 (UP1A.231005.007/S918BXXU3BWJM)"),
            (9, proto.system_hardware), (10, "Verizon"), (11, proto.network_type),
            (12, 1334), (13, 750), (14, "320"), (15, "ARMv8 Kryo | 8"),
            (16, proto.memory), (17, proto.gpu_renderer), (18, "OpenGL ES 3.2 v1@615.0"),
            (19, proto.unique_device_id), (20, proto.client_ip), (21, proto.language),
            (22, proto.open_id), (23, p_str), (24, proto.device_type), (25, "samsung SM-S918B"),
            (26, "BD"), (29, proto.access_token), (30, 1),
            (41, "Verizon"), (42, proto.network_type_a),
            (57, "1ac4b80ecf0478a44203bf8fac6120f5"), (60, 54817), (61, 47782), (62, 2519), (63, 69),
            (64, 24083), (65, 28107), (66, 50187), (67, 54817),
            (73, 2), (74, lib_path),
            (76, 2), (77, apk_token),
            (78, 2), (79, proto.cpu_type), (81, proto.cpu_architecture),
            (83, "2019118525"), (85, 3), (86, "OpenGLES3"), (87, proto.supported_astc_bitset),
            (88, p_int), (92, 13286), (93, "android_max"),
            (94, "KqsHT9MWmRFol2HwS7jmKGtFGJdBmsQlnwCZdLy61lH1LAgqh+4lGAm35OZp4Luuauz5tnojnsd7LgZ7xqV0EUi5kcK+BfCRi2hjF9hG7yptRbcc"),
            (95, 111207),
            (96, '{"cur_rate":null,"support_etc2":true}'),
            (97, proto.if_push), (98, 1),
            (99, p_str), (100, p_str),
            (102, b""),
            (104, 19289), (105, 1),
            (106, "https://dl-bs.ggpolarbear.com/live/ABHotUpdates/|https://core-bs.ggpolarbear.com/live/ABHotUpdates/|ac2c27398b1d5d95a4b6b6e04fa94066"),
            (107, "1.7808b26c4b1c200c")
        ]
        base_payload = b"".join(_pb_field(f, v) for f, v in fields_map)
        return await aes_encrypt(base_payload, AES_KEY, AES_IV)
    except Exception as e:
        print(f"[BUILD ERROR] {e}")
        return None


async def build_getlogin_payload(open_id, jwt_token, region="BD", platform="4"):
    p_str = str(platform) if platform else "4"
    p_int = int(platform) if platform else 4
    lib_path, apk_token = gen_install_paths("com.dts.freefiremax")
    fields_map = [
        (3, str(datetime.now())[:-7]), (4, "free fire"), (5, 1),
        (7, "2.132.21"), (8, "Android OS 14 / API-34 (UP1A.231005.007/S918BXXU3BWJM)"),
        (9, "Handheld"), (10, "Verizon"), (11, "WIFI"),
        (12, 1334), (13, 750), (14, "320"), (15, "ARMv8 Kryo | 8"),
        (16, 7650), (17, "Adreno (TM) 740"), (18, "OpenGL ES 3.2 v1@615.0"),
        (19, f"Google|{str(uuid.uuid4())}"), (20, "103.131.59.12"), (21, "bn" if region.upper() == "BD" else "en"),
        (22, str(open_id)), (23, p_str), (24, "Handheld"), (25, "samsung SM-S918B"),
        (26, region.upper()), (29, jwt_token), (30, 1),
        (41, "Verizon"), (42, "WIFI"),
        (57, "1ac4b80ecf0478a44203bf8fac6120f5"), (60, 54817), (61, 47782), (62, 2519), (63, 69),
        (64, 24083), (65, 28107), (66, 50187), (67, 54817),
        (73, 2), (74, lib_path),
        (76, 2), (77, apk_token),
        (78, 2), (79, 2), (81, "64"),
        (83, "2019118525"), (85, 3), (86, "OpenGLES3"), (87, 8191),
        (88, p_int), (90, "Delhi" if region.upper() == "IND" else "Dhaka"), (91, "C"), (92, 13286), (93, "android_max"),
        (94, "KqsHT9MWmRFol2HwS7jmKGtFGJdBmsQlnwCZdLy61lH1LAgqh+4lGAm35OZp4Luuauz5tnojnsd7LgZ7xqV0EUi5kcK+BfCRi2hjF9hG7yptRbcc"),
        (95, 111207),
        (96, '{"cur_rate":null,"support_etc2":true}'),
        (97, 1), (98, 1),
        (99, "0"), (100, p_str),
        (102, b""),
        (103, 1), (104, 19289), (105, 1),
        (106, "https://dl-bs.ggpolarbear.com/live/ABHotUpdates/|https://core-bs.ggpolarbear.com/live/ABHotUpdates/|ac2c27398b1d5d95a4b6b6e04fa94066"),
        (107, "1.7808b26c4b1c200c")
    ]
    base_payload = b"".join(_pb_field(f, v) for f, v in fields_map)
    return await aes_encrypt(base_payload, AES_KEY, AES_IV)

async def send_majorlogin(client_http, data, release_version, server_url):
    try:
        url = f"{server_url}MajorLogin" if server_url.endswith('/') else f"{server_url}/MajorLogin"
        req_headers = DEFAULT_HEADERS.copy()
        req_headers["ReleaseVersion"] = str(release_version)
        response = await client_http.post(url, headers=req_headers, data=data)
        if response.status_code != 200 or len(response.content) < 40:
            return None
        res_proto = MajoRLoGinrEs_pb2.MajorLoginRes()
        try: res_proto.ParseFromString(response.content)
        except Exception: pass
        if not (res_proto.account_uid and res_proto.token):
            for offset in range(min(128, len(response.content))):
                try:
                    c = MajoRLoGinrEs_pb2.MajorLoginRes()
                    c.ParseFromString(response.content[offset:])
                    if c.account_uid and c.token: res_proto = c; break
                except Exception: pass
        parsed = Parser().parse(response.content.hex())
        dict_res = await parse_results(parsed)
        key_val = get_proto_field(dict_res, 22) or res_proto.key or AES_KEY
        iv_val = get_proto_field(dict_res, 23) or res_proto.iv or AES_IV
        if isinstance(key_val, str):
            try: key_val = bytes.fromhex(key_val)
            except Exception: pass
        if isinstance(iv_val, str):
            try: iv_val = bytes.fromhex(iv_val)
            except Exception: pass
        res_proto.key = key_val
        res_proto.iv = iv_val
        if not res_proto.url: res_proto.url = server_url
        if not res_proto.token:
            import re, base64
            match = re.search(rb'(eyJ[a-zA-Z0-9_\-]+\.eyJ[a-zA-Z0-9_\-]+\.[a-zA-Z0-9_\-]{43})', response.content)
            if match:
                res_proto.token = match.group(1).decode('utf-8')
                try:
                    payload_b64 = res_proto.token.split('.')[1]
                    payload_b64 += '=' * (4 - len(payload_b64) % 4)
                    jwt_data = json.loads(base64.b64decode(payload_b64).decode('utf-8', errors='ignore'))
                    res_proto.account_uid = jwt_data.get("account_id")
                    res_proto.region = jwt_data.get("lock_region") or jwt_data.get("noti_region")
                except Exception: pass
            else:
                res_proto.token = get_proto_field(dict_res, 8)
        if not res_proto.account_uid:
            res_proto.account_uid = get_proto_field(dict_res, 3) or get_proto_field(dict_res, 1)
        return res_proto
    except Exception as e:
        print(f"[MAJORLOGIN ERROR] {e}")
        return None


async def send_getlogin(client_http, data, base_url, token, release_version):
    try:
        from urllib.parse import urlparse
        if not base_url or "loginbp" in str(base_url):
            base_url = "https://clientbp.ppmainecoonghj.com"
        url = f"{base_url.rstrip('/')}/GetLoginData"
        req_headers = DEFAULT_HEADERS.copy()
        req_headers["ReleaseVersion"] = str(release_version)
        req_headers['X-GA-SV'] = '1795167953'
        req_headers['Authorization'] = f"Bearer {token}"
        parsed_url = urlparse(url)
        if parsed_url.netloc:
            req_headers['Host'] = parsed_url.netloc
        response = await client_http.post(url, headers=req_headers, data=data)
        if response.status_code != 200:
            print(f"[GETLOGIN ERROR] HTTP {response.status_code}: {response.text[:100]}")
            return None
        res_proto = PorTs_pb2.GetLoginData()
        try: res_proto.ParseFromString(response.content)
        except Exception: pass
        parsed = Parser().parse(response.content.hex())
        dict_res = await parse_results(parsed)
        return res_proto, dict_res
    except Exception as e:
        print(f"[GETLOGIN ERROR] {e}")
        return None


async def do_login(uid, password, region_pref="IND"):
    async with httpx.AsyncClient(verify=False, timeout=15.0) as client_http:
        print("[*] Fetching version config...")
        vc = await version_config(client_http, region_pref)
        if not vc:
            print("[-] Version config error"); return None
        release_version, client_version, server_url = vc
        print(f"[+] Version: {client_version} | Release: {release_version}")

        print("[*] Getting Access Token...")
        tg = await get_access_token(client_http, uid, password)
        if not tg:
            print("[-] Invalid credentials"); return None
        open_id, access_token, platform = tg

        print("[*] Building MajorLogin payload...")
        payload = await build_majorlogin_payload(open_id, access_token, platform, client_version)
        if not payload:
            print("[-] Build failed"); return None

        major_res = await send_majorlogin(client_http, payload, release_version, server_url)
        if not major_res or not major_res.account_uid:
            print("[-] MajorLogin rejected"); return None

        print("[*] Getting Login Data...")
        getlogin_payload = await build_getlogin_payload(open_id, major_res.token, region_pref, platform)
        if not getlogin_payload:
            getlogin_payload = payload
        gl = await send_getlogin(client_http, getlogin_payload, major_res.url, major_res.token, release_version)
        if not gl:
            print("[-] GetLoginData failed"); return None
        res_proto, dict_res = gl

        online_addr = res_proto.Online_IP_Port or get_proto_field(dict_res, 14, "0.0.0.0:0")
        if ':' in online_addr:
            online_ip, online_port = online_addr.split(":")
        else:
            online_ip, online_port = "0.0.0.0", "0"

        chat_addr = res_proto.AccountIP_Port or get_proto_field(dict_res, 32, online_addr)
        if ':' in chat_addr:
            chat_ip, chat_port = chat_addr.split(":")
        else:
            chat_ip, chat_port = online_ip, online_port

        return {
            "bot_uid":      str(major_res.account_uid),
            "token":        major_res.token,
            "region":       major_res.region or region_pref,
            "key":          major_res.key or AES_KEY,
            "iv":           major_res.iv or AES_IV,
            "timestamp":    major_res.timestamp or int(time.time()),
            "online_ip":    online_ip,
            "online_port":  online_port,
            "chat_ip":      chat_ip,
            "chat_port":    chat_port,
            "account_name": res_proto.AccountName or get_proto_field(dict_res, 4, "Unknown"),
            "clan_id":      res_proto.Clan_ID or get_proto_field(dict_res, 8, 0),
            "clan_data":    res_proto.Clan_Compiled_Data or "",
            "server_url":   major_res.url,
        }
