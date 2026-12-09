# Language-neutral price data
OAI = [
    ("gpt-5.4", "—", "0.75/2.50", "4.50/15.00", "-", "0.075/0.25"),
    ("gpt-5.4-mini", "—", "0.225/0.75", "1.35/4.50", "-", "0.0225/0.075"),
    ("gpt-5.5", "≤272K", "1.50/5.00", "9.00/30.00", "-", "0.15/0.50"),
    ("gpt-5.5", ">272K", "3.00/10.00", "18.00/60.00", "-", "0.30/1.00"),
    ("gpt-5.6-luna / gpt-5.6-terra", "≤272K", "0.60/2.00", "3.60/12.00", "0.75/2.50", "0.06/0.20"),
    ("gpt-5.6-luna / gpt-5.6-terra", ">272K", "1.20/4.00", "7.20/24.00", "1.50/5.00", "0.12/0.40"),
    ("gpt-5.6-sol", "≤272K", "1.50/5.00", "9.00/30.00", "1.875/6.25", "0.15/0.50"),
    ("gpt-5.6-sol", ">272K", "3.00/10.00", "13.50/45.00", "3.75/12.50", "0.30/1.00"),
    ("gpt-6-astra", "≤272K", "3.00/10.00", "15.00/50.00", "3.75/12.50", "0.30/1.00"),
    ("gpt-6-astra", ">272K", "6.00/20.00", "22.50/75.00", "7.50/25.00", "0.60/2.00"),
    ("gpt-6-sol", "≤272K", "0.60/2.00", "3.00/10.00", "0.75/2.50", "0.06/0.20"),
    ("gpt-6-sol", ">272K", "1.20/4.00", "6.00/20.00", "1.50/5.00", "0.12/0.40"),
    ("gpt-6.1-sol / gpt-6.2-sol", "≤272K", "0.60/2.00", "3.00/10.00", "0.75/2.50", "0.03/0.10"),
    ("gpt-6.1-sol / gpt-6.2-sol", ">272K", "1.20/4.00", "4.50/15.00", "1.50/5.00", "0.06/0.20"),
    ("gpt-6.1-terra", "—", "0.30/1.00", "1.50/5.00", "0.375/1.25", "0.015/0.05"),
    ("gpt-6.2-astra", "≤272K", "2.40/8.00", "12.00/40.00", "3.00/10.00", "0.12/0.40"),
    ("gpt-6.2-astra", ">272K", "4.80/16.00", "18.00/60.00", "6.00/20.00", "0.24/0.80"),
]

CLAUDE = [
    ("claude-fable-5-2", "—", "12.00/8.00", "60.00/40.00", "15.00/10.00", "0.30/0.20"),
    ("claude-fable-5-1", "—", "15.00/10.00", "75.00/50.00", "18.75/12.50", "0.375/0.25"),
    ("claude-fable-5", "—", "15.00/10.00", "75.00/50.00", "18.75/12.50", "1.50/1.00"),
    ("claude-opus-5-5", "—", "6.00/4.00", "30.00/20.00", "7.50/5.00", "0.30/0.20"),
    ("claude-opus-4-6", "claude-opus-4-7 / 4-8 / 5", "7.50/5.00", "37.50/25.00", "9.375/6.25", "0.75/0.50"),
    ("claude-sonnet-5-5", "—", "3.00/2.00", "15.00/10.00", "3.75/2.50", "0.15/0.10"),
    ("claude-sonnet-5", "—", "3.00/2.00", "15.00/10.00", "3.75/2.50", "0.30/0.20"),
    ("claude-sonnet-4-5", "claude-sonnet-4-6", "4.50/3.00", "22.50/15.00", "5.625/3.75", "0.45/0.30"),
    ("claude-haiku-5-5", "—", "0.15/0.10", "0.75/0.50", "0.1875/0.125", "0.015/0.01"),
    ("claude-haiku-4-5", "claude-haiku-4-6", "0.375/0.25", "1.875/1.25", "0.45/0.30", "0.045/0.03"),
]

GEMINI = [
    ("gemini-3.8-flash", "0.60/0.75", "3.00/3.75", "0.06/0.075"),
    ("gemini-4-argon", "3.20/4.00", "16.00/20.00", "0.16/0.20"),
    ("gemini-4-carbon", "3.20/4.00", "16.00/20.00", "0.16/0.20"),
    ("gemini-4-hydrogen", "1.20/1.50", "6.00/7.50", "0.06/0.075"),
    ("gemini-4-neon", "2.40/3.00", "12.00/15.00", "0.12/0.15"),
]

# Chinese models are priced in CNY: 1 CNY = 1 USD of credit, so no exchange-rate gap. The discount is
# list price / the vendor's official CNY price (OFFICIAL_CNY below).
# Cache write is the vendor group's price; the "CN access point" group has no cache write.

# (model, same-price aliases or None, weekday peak x2, in, out, cache write, cache read)
DEEPSEEK = [
    ("deepseek-v4-pro", "deepseek-v4-pro-ga-260813", False, "6.30", "18.90", "6.30", "0.21"),
    ("deepseek-v4-1-flash-261017", "deepseek-v4.1-flash, deepseek-v4.1-flash-1017, deepseek/deepseek-flash",
     True, "0.70", "2.80", "0.70", "0.014"),
    ("hy4", None, False, "3.00", "9.00", "3.00", "0.15"),
    ("minimax-m4", None, False, "5.25", "21.00", "5.25", "0.315"),
    ("step-5", None, False, "5.60", "16.00", "5.60", "0.56"),
]

# (model, cond key: lt / ge / None, in, out, cache write, cache read)
GLM = [
    ("glm-5", "lt", "4.00", "18.00", "-", "1.00"),
    ("glm-5", "ge", "6.00", "22.00", "-", "1.50"),
    ("glm-5-turbo", "lt", "5.00", "22.00", "-", "1.20"),
    ("glm-5-turbo", "ge", "7.00", "26.00", "-", "1.80"),
    ("glm-5.3", None, "6.40", "22.40", "6.40", "1.60"),
    ("glm-5.3-flash", None, "0.64", "2.24", "0.64", "0.184"),
    ("glm-5.4", None, "7.20", "25.20", "7.20", "1.80"),
]

# (model, in, out, cache write, 1-hour cache write, cache read)
KIMI = [
    ("kimi-k3", "19.00", "95.00", "19.00", "38.00", "1.90"),
    ("kimi-k3.1-pro", "13.00", "68.00", "13.00", "26.00", "1.30"),
]

# (model, same-price aliases or None, in, out, cache write, 1-hour cache write or None, cache read)
QWEN = [
    ("qwen3.8-flash", None, "0.72", "2.43", "1.125", None, "0.09"),
    ("qwen3.8-max", "qwen3.8-max-0902", "10.80", "32.40", "13.50", None, "1.35"),
    ("qwen4-max", None, "9.00", "27.00", "11.25", "18.00", "0.45"),
]

# (model, same-price aliases or None, in, out, cache write, cache read)
DOUBAO = [
    ("doubao-seed-2-1-pro", "doubao-seed-2-1-pro-260915", "5.40", "27.00", "5.40", "1.08"),
]

# Vendor official CNY prices per 1M tokens: (in, out, cache read or None if unknown).
# DeepSeek defines its off-peak price as half the weekday-peak price, so the peak one is the standard price.
# Store the official price for whichever window our own listed price sits in: the flash row is listed off-peak
# (and doubles at peak like the vendor), so it takes the official off-peak price; deepseek-v4-pro is listed flat,
# so it takes the official standard (peak) price. Both then come out at 70%.
# hy4: list price (vendor runs 50% off until 2026-12-31).
OFFICIAL_AS_OF = "2026-11"
OFFICIAL_CNY = {
    ("deepseek-v4-pro", None): ("9.00", "27.00", "0.30"),  # standard (peak) price; we list a flat price
    ("deepseek-v4-1-flash-261017", None): ("1.00", "4.00", "0.02"),
    ("hy4", None): ("6.00", "18.00", "0.30"),
    ("minimax-m4", None): ("5.00", "20.00", "0.30"),
    ("step-5", None): ("7.00", "20.00", "0.70"),
    ("glm-5", "lt"): ("4.00", "18.00", "1.00"),
    ("glm-5", "ge"): ("6.00", "22.00", "1.50"),
    ("glm-5-turbo", "lt"): ("5.00", "22.00", None),
    ("glm-5-turbo", "ge"): ("7.00", "26.00", None),
    ("glm-5.3", None): ("8.00", "28.00", "2.00"),
    ("glm-5.3-flash", None): ("0.80", "2.80", "0.23"),
    ("glm-5.4", None): ("8.00", "28.00", "2.00"),
    ("qwen3.8-flash", None): ("0.80", "2.70", "0.10"),
    ("qwen3.8-max", None): ("12.00", "36.00", "1.50"),
    ("qwen4-max", None): ("10.00", "30.00", None),  # cache read not published in CNY
    ("kimi-k3", None): ("20.00", "100.00", "2.00"),
    ("kimi-k3.1-pro", None): ("13.00", "68.00", "1.30"),
    ("doubao-seed-2-1-pro", None): ("6.00", "30.00", "1.20"),
}

# Vendor official prices for the per-second video table, as (currency, {resolution: price per second}),
# verified against each vendor's own pricing page (2026-12). CNY vendors compare directly, because 1 CNY buys
# 1 USD of credit; a USD-priced upstream (Sand AI, Google) must be multiplied by RATE first. Rows absent here
# have no comparable official price: the per-second Seedance variants (the vendor only bills Seedance by token
# and publishes per-second figures as worked examples for one clip length), auto-video-hd (a router, priced at
# a nominal $0.0001), minimax-h3 (768p comes out at 14% of official and 1080p is not an official tier) and
# veo3.1 (Google prints the unit as "/ 1 count", not per second).
OFFICIAL_VIDEO_SEC = {
    "happywan-time": ("CNY", {"480p": "0.30", "720p": "0.60", "1080p": "1.20"}),
    "happywan-prime-time": ("CNY", {"480p": "0.45", "720p": "0.90", "1080p": "1.80"}),
    "kling-2.5-time": ("CNY", {"720p": "0.30", "1080p": "0.50"}),
    "kling-3.0-time": ("CNY", {"720p": "0.60", "1080p": "0.80"}),
    "kling-3.0-audio-time": ("CNY", {"720p": "0.90", "1080p": "1.20"}),
    "kling-4.0-time": ("CNY", {"720p": "1.00", "1080p": "1.50"}),
    "wan-3.0-time": ("CNY", {"480p": "0.30", "720p": "0.60", "1080p": "1.20"}),
    "wan-3.0-prime-time": ("CNY", {"480p": "0.45", "720p": "0.90", "1080p": "1.80"}),
    "magi-2-time": ("USD", {"1080p": "0.08"}),
}

# Same for the per-token table: official CNY per 1M tokens as (input with video, input without video),
# matching our own (list, no-reference) pair. The vendor lists no "Pro" model, so those two rows are
# compared with the same-generation base model. The official 4K per-token rate really is below 1080p.
OFFICIAL_VIDEO_TOK = {
    "seedance-2.0-token": {"480p": ("28", "46"), "720p": ("28", "46"), "1080p": ("31", "51"), "4k": ("16", "26")},
    "seedance-2.0-fast-token": {"480p": ("22", "37"), "720p": ("22", "37")},
    "seedance-2.0-mini-token": {"480p": ("14", "23"), "720p": ("14", "23")},
    "seedance-2.5-token": {"480p": ("42", "70"), "720p": ("42", "70"), "1080p": ("46", "77"), "4k": ("19", "31")},
    "seedance-2.0-pro-token": {"480p": ("28", "46"), "720p": ("28", "46"), "1080p": ("31", "51"), "4k": ("16", "26")},
    "seedance-2.5-pro-token": {"720p": ("42", "70"), "1080p": ("46", "77")},
}

# (name, model id, default, 480p, 720p, 768p, 1080p, 2k, 4k)
VIDEO_SEC = [
    ("auto-video-hd", "auto-video-hd, ll2-auto-hd", "-", "-", "0.0001", "-", "0.0001", "0.0001", "-"),
    ("HappyWan Prime", "happywan-prime-time", "-", "0.45", "0.90", "-", "1.80", "-", "-"),
    ("HappyWan", "happywan-time", "-", "0.30", "0.60", "-", "1.20", "-", "-"),
    ("H-Seedance 2.0 Lite", "hseedance-2.0-lite-time", "-", "0.297", "-", "0.375", "0.50", "0.625", "0.75"),
    ("H-Seedance 2.0 Pro Fast", "hseedance-2.0-pro-fast-time", "-", "0.335", "0.645", "0.645", "1.40", "1.54", "1.694"),
    ("H-Seedance 2.0 Pro Mini", "hseedance-2.0-pro-mini-time", "-", "0.209", "0.412", "0.412", "0.90", "0.99", "1.089"),
    ("H-Seedance 2.0 Pro", "hseedance-2.0-pro-time", "-", "0.416", "0.795", "0.795", "1.73", "4.30", "4.90"),
    ("H-Seedance 2.5 Pro", "hseedance-2.5-pro-time", "-", "0.606", "1.188", "1.188", "2.587", "6.37", "7.007"),
    ("Kling 2.5", "kling-2.5-time", "-", "-", "0.30", "-", "0.50", "-", "-"),
    ("Kling 3.0 有声", "kling-3.0-audio-time", "-", "-", "0.90", "-", "1.20", "-", "-"),
    ("Kling 3.0", "kling-3.0-time", "-", "-", "0.60", "-", "0.80", "-", "-"),
    ("Kling 4.0", "kling-4.0-time", "-", "-", "1.00", "-", "1.50", "-", "-"),
    ("MAGI-2", "magi-2-time", "-", "-", "-", "-", "0.50", "-", "-"),
    ("MH-Seedance 2.0 Fast", "mhseedance-2.0-fast-time", "-", "0.273", "0.325", "-", "-", "-", "-"),
    ("MH-Seedance 2.0 Mini", "mhseedance-2.0-mini-time", "-", "0.195", "0.195", "-", "-", "-", "-"),
    ("MH-Seedance 2.0", "mhseedance-2.0-time", "-", "0.455", "0.455", "-", "1.56", "-", "3.25"),
    ("MH-Seedance 2.5 Flash", "mhseedance-2.5-flash-time", "-", "0.286", "0.481", "-", "-", "-", "-"),
    ("MH-Seedance 2.5", "mhseedance-2.5-time", "-", "0.468", "0.507", "-", "1.625", "-", "-"),
    ("MiniMax H3", "minimax-h3-time", "-", "-", "-", "0.07", "0.08", "-", "-"),
    ("MZ-Seedance 2.0 Fast", "mzseedance-2.0-fast-time", "-", "0.40", "0.80", "-", "-", "-", "-"),
    ("MZ-Seedance 2.0 Mini", "mzseedance-2.0-mini-time", "-", "0.30", "0.50", "-", "-", "-", "-"),
    ("Seedance 2.0 Fast / Seedance 2.0", "seedance-2.0-fast-time", "-", "0.45", "0.59", "-", "0.70", "-", "-"),
    ("Veo 3.1", "veo3.1-time", "0.14", "-", "-", "-", "-", "-", "-"),
    ("Wan 3.0 Video Prime", "wan-3.0-prime-time", "-", "0.2925", "0.585", "-", "1.17", "-", "-"),
    ("Wan 3.0 Video", "wan-3.0-time", "-", "0.165", "0.33", "-", "0.66", "-", "-"),
]

# (name, model id, 480p, 720p, 1080p, 4k) each "ref/noref"
VIDEO_TOK = [
    ("Seedance 2.0 Mini", "seedance-2.0-mini-token", "12.60/20.70", "12.60/20.70", "13.95/22.95", "-"),
    ("Seedance 2.0 Fast", "seedance-2.0-fast-token", "19.80/33.30", "19.80/33.30", "22.05/37.80", "-"),
    ("Seedance 2.0 Pro", "seedance-2.0-pro-token", "25.20/41.40", "25.20/41.40", "27.90/45.90", "14.40/23.40"),
    ("Seedance 2.0", "seedance-2.0-token", "28.00/46.00", "28.00/46.00", "31.00/51.00", "16.00/26.00"),
    ("Seedance 2.5 Pro", "seedance-2.5-pro-token", "-", "37.80/63.00", "41.85/69.30", "-"),
    ("Seedance 2.5", "seedance-2.5-token", "42.00/70.00", "42.00/70.00", "33.12/55.44", "-"),
]
