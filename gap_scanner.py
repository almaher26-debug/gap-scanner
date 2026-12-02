# ===== بوت الشورت (Short bot) =====
# فيه الأقسام الشغالة بس (الأقسام المطفية انحذفت من الملف - 9 نوفمبر 2026)
# 19 نوفمبر 2026: انحذف ماسح السيولة (2) والزخم (4د) والأخبار (7) وذروة البيع (13) ودلتا الحجم CVD (14)
# 2 ديسمبر 2026: انحذفت أقسام البني ستوك: الشورت صفر (4ج) ونزول الشورت (4ج-2) وخوارزميات التقطيع (6) والبني ستوك (6ج)
# التشغيل على Railway: python short_bot.py  (المتغيرات: TELEGRAM_TOKEN + ALPACAAPIKEY + ALPACASECRETKEY)
"""
بوت التنبيهات - يشتغل على Railway ويرسل على تيليجرام
=====================================================

(1) الإنفيرجن IFVG - فريم ساعة و4 ساعات - قائمة المراقبة (WATCH_SYMBOLS)
    - 🟢 صعودي: قاع الشمعة الأولى فوق قمة الثالثة (جاب)، الثانية تغطيه، والرابعة تقفل فوق أعلى الجاب
    - 🔴 هبوطي: نفس الشي بالعكس، والرابعة تقفل تحت أسفل الجاب | لون الشموع ما يهم
    - الجلسة الممتدة بدون الليلي (4 الفجر - 8 بالليل نيويورك)، شموع 4 ساعات: 4-8، 8-12، 12-4، 4-8
    - حجم الجاب: 50 سنت وفوق (ساعة) و1$ وفوق (4 ساعات)، والتنبيه بعد إغلاق الشمعة بدقيقة
    - ENABLE_IFVG = False يطفيه (أو ENABLE_IFVG_1H / ENABLE_IFVG_4H لكل فريم)

(4ب) التجزئة العكسية - أسهم ناسداك
    - كل يوم سوق (بعد 10 الصبح نيويورك): الأسهم اللي سوت تجزئة عكسية جديدة بس
    - كل جمعة: قائمة بتجزئات آخر 7 أيام
    - ENABLE_RSPLIT_SHORT = False يطفيه

(6ب) خوارزميات الأسهم الكبيرة - قائمة المراقبة (WATCH_SYMBOLS) - من ألباكا
    - 300 صفقة أو أكثر ورا بعض بحجم سهم واحد بالضبط، وما بينها ولا صفقة بحجم ثاني، والفاصل 5 ثواني أو أقل
    - ينبه بس لو "شراء كامل" أو "بيع كامل" (الجهة وحدة 90% وفوق) - وقت السوق الرسمي بس
    - ALGO_BIG=0 في Railway يطفيه (أو ALGO_BIG_SYMBOLS لقائمة ثانية)

(6د) الآيس بيرغ - نفس أسهم (6ب) ونفس الصفقات (ما يزيد طلبات على ألباكا)
    - 500 صفقة أو أكثر ورا بعض بنفس الحجم ونفس السعر بالضبط (من سهم إلى 10 أسهم)، والفاصل ثانيتين أو أقل
    - تحديث عند 1000 ثم 2000 ... | ALGO_ICE=0 في Railway يطفيه

(1ك-2) سحب سيولة دعم ومقاومة الأسبوع السابق - فريم 4 ساعات - قائمة المراقبة (WATCH_SYMBOLS)
    - الدعم: شمعة 4 ساعات ذيلها بس نزل تحت قاع الأسبوع السابق، وافتتاحها وإغلاقها فوقه → كول
    - المقاومة: ذيلها بس طلع فوق قمة الأسبوع السابق، وافتتاحها وإغلاقها تحتها → بوت
    - شموع 4 ساعات بدون الجلسة الليلية (4-8 بري، 8-12، 12-4، 4-8 أفتر نيويورك)
    - تنبيه واحد لكل سهم بالأسبوع لكل جهة، يفحص كل 5 دقايق
    - ENABLE_PWL_4H / ENABLE_PWH_4H = False يطفي الدعم / المقاومة | PW4H_WICK_ONLY = False يرجع شرط الإغلاق بس

(1ي) سحب سيولة دعم ومقاومة اليوم السابق - فريم ساعة - قائمة المراقبة (WATCH_SYMBOLS)
    - الدعم: شمعة ساعة ذيلها بس نزل تحت قاع اليوم السابق، وافتتاحها وإغلاقها فوقه → كول
    - المقاومة: ذيلها بس طلع فوق قمة اليوم السابق، وافتتاحها وإغلاقها تحتها → بوت
    - قمة وقاع اليوم السابق من 4 الفجر لين 8 بالليل نيويورك (بدون الليلي)، تنبيه واحد لكل سهم باليوم لكل جهة
    - ENABLE_PDL_1H / ENABLE_PDH_1H = False يطفي الدعم / المقاومة

(1ي-2) قائمة سحب قمة أمس وقاع أمس - إغلاق يومي - قائمة المراقبة (WATCH_SYMBOLS)
    - الشمعة اليومية (9:30-4 نيويورك) ذيلها نزل تحت قاع أمس وقفلت فوقه → كول | طلع فوق قمة أمس وقفلت تحتها → بوت
    - قائمة وحدة مجمعة كل يوم سوق 4:20 العصر نيويورك (12:20 بالليل الرياض بالشتاء)
    - وأول ما يشتغل البوت: قائمة آخر شمعة يومية مقفلة (مرة وحدة لكل PD1D_START_ID)
    - ENABLE_PD1D = False يطفيه | python short_bot.py --pd1dnow [--send] تجربة حقيقية

(16) قائمة الاثنين - سحب قمة الجمعة وإغلاق يومي تحتها - الأسهم الأمريكية 2 مليار وفوق وسعرها فوق 25$
    - كل اثنين بعد الإغلاق (4:20 العصر نيويورك): شمعة الاثنين اليومية طلع ذيلها فوق قمة الجمعة وقفلت تحتها → بوت
    - قائمة وحدة مرتبة من الأعمق سحب | ENABLE_FRIHI = False يطفيه

(11) سحب قمة الجمعة يوم الاثنين ثم سحب دعم الأسبوع السابق (فريم 4 ساعات) → كول
    - الاثنين: السعر يسحب قمة الجمعة ويرجع يختبرها وما يخترقها
    - بعدها ينزل لقاع الأسبوع السابق ويسحب السيولة (ذيل تحت الدعم وإغلاق فوقه)
    - التنبيه: كول مع الأهداف والوقف وعقد كول مدته أسبوعين
    - الأسهم: قائمة المراقبة اللي سعرها 100$-400$ | ENABLE_FRIMON = False يطفيه

(12) سحب السيولة الأسبوعي - فريم 4 ساعات + العقد - قائمة المراقبة اللي سعرها 100$-350$
    - نفس شمعة (1ك-2): سحب دعم الأسبوع السابق → كول | سحب مقاومة الأسبوع السابق → بوت
    - تنبيه واحد بس لكل سهم بالأسبوع (أول سحب، دعم أو مقاومة)
    - العقد: أكثر من 10 أيام، حجم تداول فوق 500، عقود مفتوحة فوق 1000، دلتا فوق 0.1200
    - الأسهم برا 100$-350$ تكمل على (1ك-2) بدون عقد | ENABLE_WKOPT = False يطفيه

(15) تقرير القاما اليومي - قائمة GEX_SYMBOLS (فاضية = قائمة المراقبة) - من سلسلة عقود ياهو
    - كل يوم سوق 8:30 الصبح نيويورك (4:30 العصر الرياض بالشتاء)، رسالة مجمعة
    - لكل سهم: جدار الكول، جدار البوت، نقطة الانقلاب، صافي القاما، أكثر سترايك عقود مفتوحة، أكثر سترايك فوليوم
    - ENABLE_GEX_DAILY = False يطفيه | python short_bot.py --gexnow [--send] [NVDA ...] تجربة حقيقية

(17) صفقات الأوبشن الكبيرة - قائمة FLOW_SYMBOLS - بث ألباكا اللحظي (OPRA)
    - كل صفقة أوبشن بريميومها 500 ألف$ وفوق (FLOW_MIN_PREMIUM) على الأسهم المختارة
    - تنفيذات نفس العقد خلال ثانية = صفقة وحدة: بلوك / سبليت / سويب (أكثر من بورصة)
    - بالتنبيه: العقد، العدد والسعر، البريميوم، بيد/أسك، سعر السهم، داخل/خارج المال، العقود المفتوحة
    - وقت السوق بس (9:25 - 4:15 نيويورك) | ENABLE_FLOW = False يطفيه | --flowtest تجربة بدون نت

(19) موجات إليوت - فريم يومي و4 ساعات - الأسهم الأمريكية 2 مليار وفوق
    - دافعة (Impulse) أو مثلث نهائي (Diagonal) | قائمة بعد كل فحص: الموجة 4 الحين / بدأت الموجة 5 / وصلت الهدف
    - مع أهداف الموجة 5 والإلغاء | ENABLE_ELLIOTT = False يطفيه | --elliotttest | --elliottnow [--4h] [--send] [MSTR]

(18) CISD مع سحب سيولة وفير فاليو قاب - فريم 15 دقيقة - قائمة المراقبة (WATCH_SYMBOLS)
    - 🟢 شمعتين حمراء أو أكثر، سحب تحت قاع الشموع اللي قبلها، صعود فيه FVG، وإغلاق فوق افتتاح أول حمراء
    - 🔴 نفس الشي بالعكس | وقت السوق الرسمي بس | التنبيه بعد إغلاق الشمعة بأقل من دقيقة (ألباكا SIP)
    - يكتب لو السحب عند دعم/مقاومة اليوم السابق أو الأسبوع السابق أو دعم/مقاومة يومي
    - ENABLE_CISD = False يطفيه | --cisdtest تجربة بدون نت | --cisdnow [--send] [AMZN ...] على بيانات اليوم

التشغيل:
  pip install yfinance pandas requests lxml matplotlib
  python short_bot.py               # يشتغل باستمرار
  python short_bot.py --once        # فحص مرة وحدة بس
  python short_bot.py --algotest    # يجرب كشف خوارزميات التقطيع (بدون نت)
  python short_bot.py --pwltest     # يجرب سحب الأسبوع السابق (بدون نت)
  python short_bot.py --pw4hnow [--send]   # سحب الأسبوع السابق 4 ساعات على بيانات حقيقية
  python short_bot.py --frimontest  # يجرب سحب الجمعة/الاثنين (بدون نت)
  python short_bot.py --wkopttest   # يجرب اختيار العقد للسحب الأسبوعي (بدون نت)
  python short_bot.py --ifvgtest    # يجرب الإنفيرجن (بدون نت)
  python short_bot.py --frihitest   # يجرب قائمة الاثنين (بدون نت)
  python short_bot.py --frihinow [--send]   # قائمة الاثنين على آخر اثنين (بيانات حقيقية)
"""

import gc
import io
import json
import logging
import os
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
import csv
import math
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Optional, Dict, List, Tuple
from zoneinfo import ZoneInfo

import pandas as pd
import requests

# ================== الإعدادات ==================
# على السيرفر تنحط كمتغيرات (Variables) عشان ما تنكشف في جيتهب
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN", "ضع_توكن_البوت_هنا")      # من @BotFather
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "ضع_رقم_المحادثة_هنا")  # من @userinfobot
# تقدر تحط أكثر من رقم بينهم فاصلة، مثال:  123456789,-1001234567890
# وأي قروب أو قناة تضيف لها البوت، يلقط رقمها لحاله ويرسل لها التنبيهات
AUTO_ADD_GROUPS = True
CHATS_FILE = "chats.txt"     # يحفظ فيه أرقام القروبات اللي لقطها

LOOP_SLEEP_SEC = 20          # كل كم ثانية يشيك هل جا وقت فحص
NY = "America/New_York"
LOCAL_TZ = "Asia/Riyadh"     # توقيتك المحلي

# ---- الجلسات وبيانات الشموع (تستخدمها أقسام الشموع: سحب الأسبوع السابق 4 ساعات + سحب الجمعة/الاثنين) ----
GAP_EXTENDED = True              # يشمل ما قبل الفتح وبعد الإغلاق (4 الفجر - 8 بالليل نيويورك)

# الجلسة الليلية (8 بالليل - 4 الفجر نيويورك) = إعداد الـ24 ساعة في تريدنج فيو
# ياهو ما يعطيها، فتجي من Tiingo: حط المفتاح كمتغير TIINGO_TOKEN على Railway
TIINGO_TOKEN = os.environ.get("TIINGO_TOKEN", "")
GAP_OVERNIGHT = bool(TIINGO_TOKEN)   # يتفعل لحاله لو حطيت المفتاح

# ⭐ قائمتك الموحدة (قائمة المراقبة) - عليها سحب الأسبوع السابق 4 ساعات وسحب الجمعة/الاثنين
TEST_ON_START = True             # True = يرسل رسالة اختبار كل ما البوت يشتغل | False = بدون
ONE_LIST = False  # True = كل الأقسام على القائمة هذي | False = كل قسم يرجع لأسهمه القديمة
WATCH_SYMBOLS = [
    # 2 ديسمبر 2026: 29 سهم + QQQ + SPY
    # (سحب السيولة الشهري والأسبوعي واليومي + الإنفيرجن + CISD + قائمة سحب أمس + خوارزميات الكبيرة والآيس بيرغ)
    "NVDA", "AVGO", "META", "TSLA", "SPCX", "AMD", "LITE", "AAPL",
    "UNH", "MU", "LLY", "GOOGL", "GOOG", "MSFT", "MSTR",
    "AMZN", "PLTR", "ORCL",
    "SNDK", "STX", "WDC", "SKHY", "CRWD", "DELL",
    "NBIS", "BE", "DDOG", "ARM", "VRT",
    # صناديق
    "QQQ", "SPY",
]
# المؤشرات ما لها صفقات ولا بيانات في ألباكا، فتنشال من أقسام ألباكا (الخوارزميات، الزخم، الجلسة الليلية)
INDEX_SYMBOLS = {"^GSPC", "^NDX"}
INDEX_NAMES = {"^GSPC": "سباكس S&P 500", "^NDX": "ناسداك 100"}


def stocks_only(syms):
    """القائمة بدون المؤشرات - للأقسام اللي تعتمد على ألباكا."""
    return [x for x in syms if x not in INDEX_SYMBOLS]


GAP_BASE_MIN = 15                # البيانات تنحمّل بشموع 15 دقيقة، وكل الفريمات تنبني منها
GAP_SCAN_AFTER_CLOSE_MIN = (1, 5, 12)   # يفحص بعد الإغلاق بكذا دقيقة (الأولى هي الأساسية)
GAP_SENT_FILE = os.path.join(os.environ.get("RAILWAY_VOLUME_MOUNT_PATH", "."), "gap_sent.txt")   # في /data عشان ما يعيد نفس التنبيه بعد إعادة التشغيل أو الرفع

# ---- (1ك-2) سحب سيولة دعم ومقاومة الأسبوع السابق - فريم 4 ساعات - قائمة المراقبة ----
PWL_EVERY_MIN = 5                # كل كم دقيقة يفحص وقت السوق
PWL_MAX_ALERT_DELAY_MIN = 30     # ما ينبه على شمعة قفلت من أكثر من كذا دقيقة
#   الدعم: شمعة 4 ساعات (من هالأسبوع) ذيلها نزل تحت قاع الأسبوع السابق وجسمها كامل فوقه
#   المقاومة: شمعة 4 ساعات ذيلها طلع فوق قمة الأسبوع السابق وجسمها كامل تحتها
#   الشموع بدون الجلسة الليلية: 4-8 بري، 8-12، 12-4 ماركت، 4-8 أفتر (نيويورك)
#   قمة وقاع الأسبوع السابق محسوبة من بري + ماركت + أفتر (4 الفجر - 8 بالليل) بدون الليلي
#   تنبيه واحد لكل سهم بالأسبوع لكل جهة (دعم / مقاومة)
ENABLE_PWL_4H = True  # الدعم: True = شغال | False = مطفي
ENABLE_PWH_4H = True  # المقاومة: True = شغال | False = مطفي
PW4H_WICK_ONLY = True  # True = الذيل بس يكسر المستوى، الافتتاح والإغلاق كلهم بجهته | False = الإغلاق بس

# ---- (1ي) سحب سيولة دعم ومقاومة اليوم السابق - فريم ساعة - قائمة المراقبة ----
#   الدعم: شمعة ساعة (من اليوم) ذيلها بس نزل تحت قاع اليوم السابق، وافتتاحها وإغلاقها فوقه → كول
#   المقاومة: شمعة ساعة ذيلها بس طلع فوق قمة اليوم السابق، وافتتاحها وإغلاقها تحتها → بوت
#   قمة وقاع اليوم السابق من بري + ماركت + أفتر (4 الفجر - 8 بالليل نيويورك) بدون الليلي
#   شموع الساعة من 4 الفجر لين 8 بالليل | تنبيه واحد لكل سهم باليوم لكل جهة | يفحص مع (1ك-2) كل 5 دقايق
ENABLE_PDL_1H = True   # الدعم: True = شغال | False = مطفي
ENABLE_PDH_1H = True   # المقاومة: True = شغال | False = مطفي
PD1H_WICK_ONLY = True  # True = الذيل بس يكسر المستوى (الافتتاح والإغلاق بجهته) | False = الإغلاق بس

# ---- شروط سحب السيولة (2 ديسمبر 2026) - (1ك-2) الأسبوعي و(1ي) اليومي ----
#   1) أول سحب: لو السهم سحب المستوى أكثر من مرة نعتمد على أول شمعة سحب (أول قمة / أول قاع)
#   2) التنبيه ما يطلع على شمعة السحب، يطلع على الكسر بإغلاق:
#      🔴 مقاومة: إغلاق تحت قاع الحركة اللي سحبت المقاومة → بوت
#      🟢 دعم: إغلاق فوق قمة الحركة اللي سحبت الدعم → كول
#      الأسبوعي: إغلاق شمعة ساعة | اليومي: إغلاق شمعة 15 دقيقة
#   3) أي إغلاق برا المستوى (فوق المقاومة / تحت الدعم) يلغي الاتجاه باقي اليوم (والأسبوع بالأسبوعي)
#   4) الوقف = أطرف نقطة وصلها السعر بعد أول سحب
SWEEP_FIRST = True               # True = الشروط فوق | False = مثل قبل (التنبيه على شمعة السحب نفسها)
#   فريم السحب والكسر: الشهري 4 ساعات | الأسبوعي ساعة | اليومي 15 دقيقة
SWEEP_MONTHLY_MIN = 240          # الشهري (قمة وقاع الشهر السابق): 4 ساعات
SWEEP_WEEKLY_MIN = 60            # الأسبوعي (قمة وقاع الأسبوع السابق): ساعة
SWEEP_DAILY_MIN = 15             # اليومي (قمة وقاع اليوم السابق): 15 دقيقة
# طرف الحركة اللي سحبت: أوطى قاع / أعلى قمة خلال كذا ساعة قبل شمعة السحب (لكل فريم)
SWING_LOOKBACK_H = {15: 8, 60: 24, 240: 72}

# ---- (1ش) سحب سيولة قمة وقاع الشهر السابق - فريم 4 ساعات - قائمة المراقبة ----
#   نفس شروط السحب فوق (أول سحب + كسر بإغلاق 4 ساعات ورا طرف الحركة + الإغلاق برا المستوى يلغي باقي الشهر)
#   المستويات من بري + ماركت + أفتر (4 الفجر - 8 بالليل نيويورك) | تنبيه واحد لكل سهم بالشهر لكل جهة
ENABLE_PML_4H = True             # الدعم (قاع الشهر السابق ← كول)
ENABLE_PMH_4H = True             # المقاومة (قمة الشهر السابق ← بوت)

# ---- الأسبوعي يحكم اليومي ----
#   الأسبوعي بوت (سحب مقاومة الأسبوع) ← ما يطلع كول يومي لين نهاية الأسبوع
#   الأسبوعي كول (سحب دعم الأسبوع) ← ما يطلع بوت يومي لين نهاية الأسبوع | آخر تنبيه أسبوعي يحكم
#   الاستثناء: الكول اليومي يطلع لو السحب وصل لدعم الأسبوع السابق، والبوت لو وصل لمقاومة الأسبوع السابق
WEEKLY_DIR_BLOCK = True          # True = شغال | False = اليومي يطلع كول وبوت عادي
WEEKLY_LVL_TOL_PCT = 0.3         # "وصل للمستوى": طرف السحب عند مستوى الأسبوع أو قريب منه بكذا %

# ---- (1ي-2) قائمة سحب قمة أمس وقاع أمس - إغلاق يومي - قائمة المراقبة ----
#   الشمعة اليومية (الجلسة الرسمية 9:30-4 نيويورك، نفس تريدنج فيو):
#   🟢 سحب قاع أمس: ذيلها نزل تحت قاع أمس وقفلت فوقه → كول (الهدف قمة أمس)
#   🔴 سحب قمة أمس: ذيلها طلع فوق قمة أمس وقفلت تحتها → بوت (الهدف قاع أمس)
#   قائمة وحدة مجمعة كل يوم سوق بعد الإغلاق، + قائمة أول ما يشتغل البوت (آخر شمعة يومية مقفلة)
ENABLE_PD1D = True                # True = شغال | False = مطفي
PD1D_LOW = True                   # سحب قاع أمس (كول)
PD1D_HIGH = True                  # سحب قمة أمس (بوت)
PD1D_WICK_ONLY = True             # True = الافتتاح كمان بجهة المستوى (الذيل بس اللي كسر) | False = الإغلاق بس
# 2 ديسمبر 2026: القائمة تمشي على نفس شروط السحب (ملف الشورت) بدل شمعة اليوم:
#   اليومي: أول سحب لقمة/قاع اليوم السابق + كسر بإغلاق 15 دقيقة ورا طرف الحركة اللي سحبت
#   الأسبوعي: أول سحب لقمة/قاع الأسبوع السابق + كسر بإغلاق ساعة (الكسر صار اليوم)
#   تشمل البري والأفتر (4 الفجر - 8 بالليل نيويورك)، وتنرسل بعد نهاية الأفتر
PD1D_SWEEP_RULES = True           # True = الشروط الجديدة | False = شمعة اليوم مثل قبل
PD1D_SCAN_AFTER_NY = (20, 20)     # يرسل القائمة بعد كذا نيويورك (= 4:20 الفجر الرياض بالشتاء) — كان 4:20 العصر
PD1D_SCAN_UNTIL_NY = (23, 59)     # لو بيانات ياهو تأخرت يعيد المحاولة كل 10 دقايق لين كذا
PD1D_RETRY_MIN = 10
PD1D_START_LIST = True            # قائمة أول ما يشتغل البوت (مرة وحدة لكل رقم PD1D_START_ID)
PD1D_START_ID = "1"               # غيّر الرقم لو تبيها تنرسل مرة ثانية بعد الرفع الجاي
PD1D_STATE = os.path.join(os.environ.get("RAILWAY_VOLUME_MOUNT_PATH", "."), "pd1d_state.txt")

# ---- (16) قائمة الاثنين: سحب قمة الجمعة وإغلاق يومي تحتها - 2 مليار وفوق وسعرها فوق 25$ ----
#   كل اثنين بعد الإغلاق: الأسهم اللي شمعة الاثنين اليومية (9:30-4 نيويورك) طلع ذيلها فوق قمة الجمعة
#   وقفلت تحتها → بوت (الهدف قاع الجمعة، الوقف فوق الذيل)
#   الجمعة = آخر يوم تداول قبل الاثنين (لو الجمعة عطلة ياخذ الخميس)
#   الأسهم: كل الأسهم الأمريكية (ناسداك + نيويورك + أمكس) اللي قيمتها السوقية 2 مليار وفوق وسعرها فوق 25$
#   (لو سكرينر ناسداك ما رد، يرجع على قائمة المراقبة)
ENABLE_FRIHI = True                # True = شغال | False = مطفي
FRIHI_WICK_ONLY = False            # True = افتتاح الاثنين كمان تحت قمة الجمعة (الذيل بس اللي طلع) | False = الإغلاق بس
FRIHI_SCAN_AFTER_NY = (16, 20)     # يرسل بعد كذا نيويورك (= 12:20 بالليل الرياض بالشتاء)
FRIHI_SCAN_UNTIL_NY = (20, 0)      # لو بيانات ياهو تأخرت يعيد كل 10 دقايق لين كذا
FRIHI_RETRY_MIN = 10
FRIHI_MIN_MARKET_CAP = 2_000_000_000   # القيمة السوقية من 2 مليار وفوق
FRIHI_MIN_PRICE = 25                   # السعر فوق 25$
FRIHI_PER_MSG = 10                     # كم سهم بكل رسالة
FRIHI_MAX_MSGS = 7                     # أقصى عدد رسايل (الأعمق سحب أول، والباقي ينشال)
FRIHI_SEP = "\n\n━━━━━━━━━━━━\n\n"     # الفاصل بين الأسهم بالرسالة
FRIHI_GAMMA = True                     # يضيف القاما لكل سهم (جدار الكول والبوت، الانقلاب، الصافي) | False = بدون
FRIHI_STATE = os.path.join(os.environ.get("RAILWAY_VOLUME_MOUNT_PATH", "."), "frihi_state.txt")

# ---- (1) الإنفيرجن IFVG - فريم ساعة و4 ساعات - قائمة المراقبة (WATCH_SYMBOLS) ----
#   نفس نموذج gap_scanner: ثلاث شموع بين ذيل الأولى والثالثة جاب، الثانية تغطي الجاب كامل،
#   والرابعة تقفل وراه (لون الشموع ما يهم)
#   🟢 صعودي: قاع الأولى فوق قمة الثالثة، والرابعة تقفل فوق أعلى الجاب (قاع الأولى)
#   🔴 هبوطي: قمة الأولى تحت قاع الثالثة، والرابعة تقفل تحت أسفل الجاب (قمة الأولى)
#   الجلسة الممتدة بدون الليلي (4 الفجر - 8 بالليل نيويورك)، شموع 4 ساعات: 4-8، 8-12، 12-4، 4-8
#   يفحص بعد إغلاق كل ساعة بدقيقة (ويعيد بعد 5 و12 دقيقة لو بيانات ياهو تأخرت)
ENABLE_IFVG = True               # True = شغال | False = مطفي (الفريمين)
ENABLE_IFVG_1H = True            # فريم ساعة
ENABLE_IFVG_4H = True            # فريم 4 ساعات
IFVG_1H_MIN_SIZE = 0.50          # أقل حجم للجاب - فريم ساعة (دولار)
IFVG_4H_MIN_SIZE = 1.00          # أقل حجم للجاب - فريم 4 ساعات (دولار)
IFVG_MIN_PRICE = 0               # أقل سعر سهم (0 = بدون شرط)
IFVG_REQUIRE_MIDDLE_COVER = True # الشمعة الثانية لازم تغطي الجاب كامل
IFVG_MAX_ALERT_DELAY_MIN = 30    # ما ينبه على شمعة قفلت من أكثر من كذا دقيقة
IFVG_SHOW_CANDLES = True         # يكتب الشموع الأربع (وقت، أعلى، أقل) في التنبيه
# ---- (1-24) الإنفيرجن على 24 ساعة (كان ملف ifvg_24h_scanner.py، الحين هنا) ----
#   شموع ساعة و4 ساعات من 24 ساعة كاملة، اليوم يبدأ 8 بالليل نيويورك (تريدنج فيو مع "خلال الليل")
#   النهار (4 الفجر - 8 بالليل) من ألباكا SIP، والليل (8 بالليل - 4 الفجر) من ألباكا BOATS
ENABLE_IFVG24 = True             # True = شغال | False = مطفي
ENABLE_IFVG24_1H = True          # فريم ساعة (24 ساعة)
ENABLE_IFVG24_4H = True          # فريم 4 ساعات (24 ساعة)
IFVG24_GAMMA = True              # يضيف تمركز القاما للتنبيه | False = بدون
IFVG24_1H_MIN_SIZE = 0.20        # أقل حجم للجاب - فريم ساعة (دولار)
IFVG24_4H_MIN_SIZE = 0.20        # أقل حجم للجاب - فريم 4 ساعات (دولار)
IFVG24_STRICT_4H = os.environ.get("GAP4H_STRICT", "0") != "0"   # شروط إضافية للـ 4 ساعات (متراصة + لون الرابعة)
IFVG24_DAY_FEED = os.environ.get("DAY_FEED", "sip").lower()
IFVG24_NIGHT_FEED = os.environ.get("NIGHT_FEED", "boats").lower()
IFVG24_LOOKBACK_DAYS = 5         # كم يوم يرجع بالبيانات (يغطي الويكند)
IFVG24_SCAN_AFTER_MIN = (17, 20, 25)   # يفحص بعد بداية كل ساعة بكذا دقيقة (SIP متأخر 15 دقيقة)
IFVG24_MAX_ALERT_DELAY_MIN = 45  # ما ينبه على شمعة قفلت من أكثر من كذا دقيقة
IFVG24_SENT_FILE = os.path.join(os.environ.get("RAILWAY_VOLUME_MOUNT_PATH", "."), "ifvg24_sent.txt")

# ---- (12) سحب السيولة الأسبوعي (دعم ← كول | مقاومة ← بوت) + العقد - الأسهم من 100$ إلى 350$ ----
#   نفس شمعة السحب في (1ك-2)، بس الأسهم اللي سعرها داخل النطاق يجيها تنبيه واحد بالأسبوع (أول سحب، دعم أو مقاومة)
#   ومعه عقد بالشروط تحت. الأسهم برا النطاق تكمل على (1ك-2) مثل قبل.
ENABLE_WKOPT = False             # True = شغال | False = مطفي (كل الأسهم ترجع على (1ك-2) بدون عقد)
WKOPT_MIN_PRICE = 100            # سعر السهم من
WKOPT_MAX_PRICE = 350            # إلى
WKOPT_OPT_MIN_DTE = 10           # العقد أكثر من 10 أيام (يختار أقرب انتهاء بعدها)
WKOPT_OPT_MAX_DTE = 45           # أبعد انتهاء يدوّر فيه
WKOPT_OPT_MIN_VOLUME = 500       # حجم التداول في العقد فوق 500
WKOPT_OPT_MIN_OI = 1000          # العقود المفتوحة (الكمية غير إغلاق المركز) فوق 1000
WKOPT_OPT_MIN_DELTA = 0.12       # الدلتا فوق 0.1200 (للبوت: القيمة المطلقة)
WKOPT_REQUIRE_CONTRACT = True    # True = ما ينبه إلا لو لقى عقد بالشروط | False = ينبه حتى بدون عقد
# ---- تمركز القاما للعقود مع تنبيه سحب السيولة (1ك-2) و (12) ----
#   من سلسلة عقود ياهو (العقود المفتوحة + IV): قاما كل سترايك × العقود المفتوحة × 100 × السعر² × 1%
#   الكول موجب والبوت سالب. يطلع: جدار الكول، جدار البوت، أعلى السترايكات، صافي القاما، ونقطة الانقلاب
SWEEP_GAMMA = True               # True = يضيف تمركز القاما للتنبيه | False = بدون
IFVG_GAMMA = True                # يضيف تمركز القاما لتنبيهات الإنفيرجن (ساعة + 4 ساعات) | False = بدون
GAMMA_MAX_DTE = 30               # الانتهاءات اللي تدخل بالحساب: من اليوم إلى كذا يوم
GAMMA_MAX_EXPS = 4               # أقصى عدد انتهاءات (أقربها)
GAMMA_RANGE_PCT = 20             # السترايكات بس اللي داخل ±كذا % من السعر
GAMMA_TOP_N = 3                  # كم سترايك يكتب في "أعلى تمركز"
GAMMA_CHAIN_ALIAS = {"^GSPC": "^SPX"}   # ياهو ما يعطي عقود على ^GSPC، فتنجاب من ^SPX (نفس السترايكات)
SWEEP_CHART = True               # صورة شارت 4 ساعات مع تنبيه السحب (يحتاج matplotlib) | False = نص بس

# ---- (15) تقرير القاما اليومي - مراكز صناع السوق + أكثر سترايك عليه سيولة ----
#   مرة كل يوم سوق قبل الافتتاح (العقود المفتوحة تتحدث مرة باليوم من OCC، فقبل الافتتاح = أرقام إغلاق أمس)
#   لكل سهم: جدار الكول، جدار البوت، نقطة الانقلاب، صافي القاما، أكثر سترايك عقود مفتوحة، وأكثر سترايك فوليوم بآخر جلسة
ENABLE_GEX_DAILY = True          # True = شغال | False = مطفي
GEX_DAILY_AT_NY = (8, 30)        # يرسل من 8:30 الصبح نيويورك = 4:30 العصر الرياض (الشتاء) / 3:30 (الصيف)
GEX_DAILY_UNTIL_NY = (16, 0)     # لو البوت اشتغل بعد كذا وما انرسل، ينتظر لليوم الجاي
# قائمة التقرير: فاضية = نفس قائمة المراقبة (WATCH_SYMBOLS)، أو حط رموز هنا، أو متغير GEX_SYMBOLS في Railway (بينها فاصلة)
GEX_SYMBOLS = [s.strip().upper() for s in os.environ.get("GEX_SYMBOLS", "").split(",") if s.strip()] or [
    "NVDA", "CRM", "AVGO", "META", "TSLA", "SPCX", "AMD", "AAPL", "RKLB", "UNH",
    "MU", "LLY", "ADBE", "QCOM", "SHOP", "GOOGL", "MSFT", "MSTR", "AMZN", "DDOG",
    "PLTR", "OKTA", "ORCL", "INTC", "AAOI", "CRDO", "SNDK", "STX", "CRCL", "WDC",
    "SKHY", "NBIS", "CRWV", "CRWD", "MRVL", "ARM", "AMAT", "PANW", "SNOW", "NOW",
    "DELL", "BE", "SMH", "ABBV", "KO", "HD", "MRNA", "TSM", "BA",
    "QQQ", "SPY", "^GSPC", "^NDX",
]
GEX_DAILY_STATE = os.path.join(os.environ.get("RAILWAY_VOLUME_MOUNT_PATH", "."), "gex_daily.txt")
SWEEP_CHART_BARS = 30            # كم شمعة 4 ساعات تطلع بالصورة

# ---- (17) صفقات الأوبشن الكبيرة - بث ألباكا اللحظي ----
#   يحتاج فيد OPRA (موجود في باقة Algo Trader Plus) | ألباكا يسمح ببث أوبشن واحد بس لكل حساب
#   "صاعدة/هابطة" تقدير من مكان التنفيذ (بيد/أسك)، ما يعرف إذا الصفقة فتح ولا قفل مركز
ENABLE_FLOW = True               # True = شغال | False = مطفي
# الأسهم: القائمة القديمة (9 أسهم) عشان البث ما يتعدى حد العقود في ألباكا، أو متغير FLOW_SYMBOLS في Railway
FLOW_SYMBOLS = ([s.strip().upper() for s in os.environ.get("FLOW_SYMBOLS", "").split(",") if s.strip()]
                or ["META", "AMD", "AMZN", "GOOGL", "MSFT", "TSLA", "NVDA", "MU", "WDC"])
FLOW_MIN_PREMIUM = float(os.environ.get("FLOW_MIN_PREMIUM", "1000000"))  # أقل بريميوم للتنبيه ($) — كان 500 ألف
# ---- فلتر التنبيهات (2 ديسمبر 2026): قليلة ومفيدة ----
FLOW_AGGRESSIVE_ONLY = True      # بس الصفقات المستعجلة (عند/قرب الأسك أو البيد) — يشيل اللي بالنص أو بدون سعر
FLOW_OPEN_ONLY = True            # بس فتح مركز جديد (العدد أكبر من العقود المفتوحة أمس)
FLOW_HUGE_PREMIUM = 3_000_000    # صفقة بريميومها كذا وفوق تنرسل حتى لو مو فتح مركز
FLOW_MIN_DTE = 2                 # يشيل عقود اليوم وبكرة (0-1 يوم: مضاربة وتحوّط سريع)
FLOW_ONE_PER_CONTRACT = True     # تنبيه واحد لكل عقد باليوم
FLOW_MAX_PER_SYMBOL_DAY = 3      # أقصى تنبيهات لكل سهم باليوم (الأكبر أول ما يوصل) | 0 = بدون حد
FLOW_FEED = os.environ.get("FLOW_FEED", "opra").lower()   # opra = لحظي كامل | indicative = مجاني ومو كامل
FLOW_MAX_DTE = 60                # العقود اللي تنتهي خلال كذا يوم
FLOW_STRIKE_RANGE_PCT = 20       # السترايكات داخل ±كذا % من السعر
FLOW_AGG_SEC = 1.0               # تنفيذات نفس العقد خلال هالمدة = صفقة وحدة
FLOW_SESSION_NY = ((9, 25), (16, 15))   # البث يفتح بهالوقت بس (نيويورك)
FLOW_SUB_CHUNK = 1000            # كم عقد بكل رسالة اشتراك

# ---- (18) CISD + سحب سيولة + فير فاليو قاب - فريم 15 دقيقة - قائمة المراقبة ----
#   🟢 صعودي: شمعتين حمراء أو أكثر ورا بعض، بعدها سحب سيولة تحت قاع الشموع اللي قبلها،
#      وعلى طول صعود فيه فير فاليو قاب صاعد، وشمعة تقفل فوق افتتاح أول شمعة حمراء (CISD) = تنبيه
#   🔴 هبوطي: نفس الشي بالعكس (شموع خضراء، سحب فوق القمة، فير قاب هابط، إغلاق تحت افتتاح أول خضراء)
#   وقت السوق الرسمي بس (9:30 - 4 نيويورك)، والنموذج كامل من نفس اليوم
#   التنبيه يجي دايم، ولو السحب صار عند دعم/مقاومة اليوم السابق أو الأسبوع السابق أو دعم/مقاومة يومي ينكتب
ENABLE_CISD = False              # مطفي (2 ديسمبر 2026) | True = يرجع
CISD_SYMBOLS = [s.strip().upper() for s in os.environ.get("CISD_SYMBOLS", "").split(",") if s.strip()]  # فاضي = قائمة المراقبة
CISD_MIN_RUN = 2                 # أقل عدد شموع حمراء (أو خضراء للهبوطي) ورا بعض
CISD_SWEEP_LOOKBACK = 8          # السحب لازم ينزل تحت قاع آخر كذا شمعة قبل الشموع الحمراء
CISD_MAX_AFTER = 8               # التأكيد (الإغلاق فوق الافتتاح) خلال كذا شمعة من قاع السحب (8 = ساعتين)
CISD_NEAR_PCT = 0.30             # "عند المستوى" = قاع/قمة السحب داخل ±كذا % من المستوى، أو الذيل كسره
CISD_SCAN_AFTER_SEC = (45, 180, 360)   # يفحص بعد إغلاق كل شمعة 15 دقيقة بكذا ثانية
CISD_MAX_ALERT_DELAY_MIN = 20    # ما ينبه على شمعة قفلت من أكثر من كذا دقيقة
CISD_SENT_FILE = os.path.join(os.environ.get("RAILWAY_VOLUME_MOUNT_PATH", "."), "cisd_sent.txt")

# ---- حساب الدلتا وسعر العقد (يستخدمه سحب الجمعة/الاثنين) ----
PDR_OPT_RATE = 0.04              # الفائدة لحساب الدلتا لو المصدر ما أعطاها

# ---- (4ب) التجزئة العكسية ----
ENABLE_RSPLIT_SHORT = False  # قوائم التجزئة العكسية (مطفي)
RSPLIT_NEW_DAYS = 4                  # "جديد" = تجزئة صارت خلال آخر كذا يوم (يغطي الويكند) وما انرسلت قبل
RSPLIT_CHECK_AFTER_NY = 10           # الفحص اليومي بعد الساعة 10 الصبح نيويورك (عشان سعر الافتتاح يكون موجود)
RSPLIT_NEW_FILE = "rsplit_new.txt"       # التجزئات الجديدة اللي انرسلت
RSPLIT_WEEKLY = True                 # قائمة كل جمعة بتجزئات آخر 7 أيام
RSPLIT_STATE_FILE = "rsplit_state.txt"   # يحفظ آخر يوم/أسبوع انرسل عشان ما يتكرر

# ---- (6) كشف خوارزميات التنفيذ (أوامر متكررة بنفس الحجم) - من ألباكا ----
# يراقب الصفقات لحظياً (بورصة IEX المجانية) ويدور على صفقات ورا بعض بنفس الحجم بالضبط
# مثال: 1، 1، 1، 1، 1، 1 أو 4، 4، 4، 4، 4، 4 = غالباً خوارزمية تقسيم أو آيس بيرغ
ALPACA_KEY = (os.environ.get("ALPACAAPIKEY") or os.environ.get("ALPACA_API_KEY")
              or os.environ.get("APCA_API_KEY_ID", ""))
ALPACA_SECRET = (os.environ.get("ALPACASECRETKEY") or os.environ.get("ALPACA_SECRET_KEY")
                 or os.environ.get("APCA_API_SECRET_KEY", ""))
ENABLE_ALGO = bool(ALPACA_KEY and ALPACA_SECRET)  # يتفعل لحاله لو المفاتيح موجودة
# sip = كل البورصات (لحظي بالباقة المدفوعة، متأخر 15 دقيقة بالمجانية) | iex = بورصة وحدة صغيرة
# الأسهم الصغيرة تقريباً ما تتداول على IEX، فـ sip أدق بكثير لهالنوع
ALGO_FEED = os.environ.get("ALGO_FEED", "sip").lower()
# باقة ألباكا المدفوعة (Algo Trader Plus) = sip لحظي، فالتأخير صفر
# لو رجعت للباقة المجانية حط في Railway متغير ALGO_DELAY_MIN = 16
ALGO_DELAY_MIN = int(os.environ.get("ALGO_DELAY_MIN", "0"))
# ---- (6ب) خوارزميات الأسهم الكبيرة: صفقات متتالية بنفس الحجم ----
# أسهم ناسداك اللي قيمتها السوقية مليار دولار وفوق
# ينبه لما تجي 600 صفقة أو أكثر ورا بعض بنفس الحجم بالضبط، وما بينها ولا صفقة بحجم ثاني
# الأحجام الصغيرة بس: 10 أسهم وأقل (1، 1، 1 ... أو 5، 5، 5 ...)
ALGO_BIG = os.environ.get("ALGO_BIG", "1") != "0"      # 0 = يطفي هالقسم
ALGO_BIG_MIN_MARKET_CAP = 1_000_000_000   # مليار دولار وفوق
ALGO_BIG_MIN_STREAK = 300                 # أقل عدد صفقات متتالية بنفس الحجم
ALGO_BIG_MAX_SIZE = 1                     # حجم الصفقة: سهم واحد بس (1، 1، 1...)
ALGO_BIG_MAX_GAP_SEC = 5                  # لو مر أكثر من كذا ثانية بين صفقتين، تنقطع السلسلة
ALGO_BIG_MAX_SYMBOLS = int(os.environ.get("ALGO_BIG_MAX_SYMBOLS", "250"))   # الأنشط أول
ALGO_BIG_SYMBOLS = ([s.strip().upper() for s in os.environ.get("ALGO_BIG_SYMBOLS", "").split(",")
                     if s.strip()] or stocks_only(WATCH_SYMBOLS))   # الافتراضي: قائمة المراقبة (بدون المؤشرات)
ALGO_BIG_REGULAR_ONLY = True              # وقت السوق الرسمي بس (9:30 - 4 نيويورك)
ALGO_BIG_ONE_SIDE_PCT = 90                # "شراء كامل" أو "بيع كامل": الجهة وحدة 90% وفوق، وإلا ما ينبه
ALGO_BIG_POLL_SEC = 20                    # كل كم ثانية يسحب الصفقات الجديدة
ALGO_BIG_CHUNK = 20                       # كم سهم بكل طلب لألباكا (الكبيرة صفقاتها كثيرة)
ALGO_BIG_REALERT_MIN = 15                 # ما يعيد التنبيه لنفس السهم والحجم قبل كذا دقيقة

# ---- (6د) الآيس بيرغ: صفقات متتالية بنفس الحجم ونفس السعر بالضبط ----
# نفس أسهم (6ب) (ناسداك مليار وفوق) ونفس الصفقات اللي تنسحب لها، فما يزيد طلبات على ألباكا
# مثال: 1، 1، 1 ... (من سهم إلى 10 أسهم) كلها على نفس السعر ورا بعض، وما بينها ولا صفقة ثانية
ALGO_ICE = os.environ.get("ALGO_ICE", "1") != "0"      # 0 = يطفي هالقسم (يشتغل لو (6ب) شغال)
ALGO_ICE_MIN_STREAK = 500                 # أقل عدد صفقات متتالية
ALGO_ICE_MIN_SIZE = 1                     # أقل حجم للصفقة: سهم واحد
ALGO_ICE_MAX_SIZE = 10                    # أعلى حجم للصفقة: 10 أسهم
ALGO_ICE_MAX_GAP_SEC = 2                  # "وقت قصير": أكثر من كذا ثانية بين صفقتين = تنقطع السلسلة
ALGO_ICE_REALERT_MIN = 5                  # ما يعيد التنبيه لنفس السهم ونفس الحجم والسعر قبل كذا دقيقة

# ---- المحتوى التعليمي ----
ADD_EDUCATION = False            # الشرح التعليمي تحت التنبيهات: False = محذوف (رسائل أقصر) | True = يرجع
ADD_DISCLAIMER = True            # يضيف سطر إخلاء المسؤولية تحت كل رسالة
DISCLAIMER = "⚠️ محتوى تعليمي فقط، وليس توصية بيع أو شراء."

SENT_KEEP_LINES = 20000             # ملفات "المرسل" تنقص لآخر كذا سطر عشان ما تكبر للأبد
UNIVERSE_BATCH = 200                # حجم دفعة التحميل لما يفلتر كل الأسهم (أصغر = ذاكرة أقل)
# ===============================================

HEADERS = {"User-Agent": "Mozilla/5.0"}


# ================== أدوات عامة ==================
def log(*a):
    print(*a, flush=True)


class _YFNoise(logging.Filter):
    """يخفي رسائل ياهو المزعجة (مئات الأسطر كل فحص) ويعدّها بدالها."""
    news_fail = 0
    other = 0

    def filter(self, rec):
        try:
            msg = rec.getMessage()
        except Exception:
            msg = ""
        if "Failed to retrieve the news" in msg:
            _YFNoise.news_fail += 1
        else:
            _YFNoise.other += 1
        return False


logging.getLogger("yfinance").addFilter(_YFNoise())
# تحذيرات ياهو مع pandas الجديدة (inplace) تطلع مئات الأسطر وتخلي Railway يحذف رسائل السجل
import warnings
warnings.filterwarnings("ignore", message=".*inplace keyword.*")
warnings.filterwarnings("ignore", category=FutureWarning, module="yfinance")


def free_memory():
    """يرجّع الذاكرة بعد كل فحص كبير."""
    gc.collect()


TG_API = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}"
CHATS = set()          # كل المحادثات اللي يرسل لها
_last_update_id = 0


def _load_chats():
    for c in TELEGRAM_CHAT_ID.split(","):
        c = c.strip()
        if c and "ضع_" not in c:
            CHATS.add(c)
    try:
        with open(CHATS_FILE, encoding="utf-8") as f:
            CHATS.update(line.strip() for line in f if line.strip())
    except FileNotFoundError:
        pass


def _save_chat(chat_id):
    try:
        with open(CHATS_FILE, "a", encoding="utf-8") as f:
            f.write(chat_id + "\n")
    except Exception:
        pass


def discover_groups():
    """يشوف لو البوت انضاف لقروب أو قناة جديدة، ويضيف رقمها لقائمة الإرسال."""
    global _last_update_id
    if not AUTO_ADD_GROUPS or "ضع_" in TELEGRAM_TOKEN:
        return
    try:
        r = requests.get(f"{TG_API}/getUpdates",
                         params={"offset": _last_update_id + 1, "timeout": 0,
                                 "allowed_updates": '["message","channel_post","my_chat_member"]'},
                         timeout=15).json()
    except Exception as e:
        log("ما قدرت أشيك على القروبات:", e)
        return
    for u in r.get("result", []):
        _last_update_id = max(_last_update_id, u["update_id"])
        box = u.get("my_chat_member") or u.get("message") or u.get("channel_post") or {}
        chat = box.get("chat") or {}
        if chat.get("type") not in ("group", "supergroup", "channel"):
            continue
        cid = str(chat["id"])
        # لو البوت انطرد من القروب نشيله
        status = ((u.get("my_chat_member") or {}).get("new_chat_member") or {}).get("status")
        if status in ("left", "kicked"):
            CHATS.discard(cid)
            continue
        # القروب ترقّى لسوبر قروب وتغيّر رقمه
        new_id = (u.get("message") or {}).get("migrate_to_chat_id")
        if new_id:
            CHATS.discard(cid)
            cid = str(new_id)
        if cid not in CHATS:
            CHATS.add(cid)
            _save_chat(cid)
            title = chat.get("title", "")
            log(f"✅ انضاف قروب/قناة جديد: {title}  الرقم: {cid}")
            log(f"   عشان يثبت دايم، حط هالرقم في TELEGRAM_CHAT_ID على Railway")
            _send_one(cid, "✅ البوت متصل هنا وبيرسل التنبيهات")


def _send_one(chat_id, text):
    try:
        r = requests.post(f"{TG_API}/sendMessage",
                          data={"chat_id": chat_id, "text": text,
                                "disable_web_page_preview": True},
                          timeout=10).json()
        if not r.get("ok"):
            log(f"فشل الإرسال لـ {chat_id}: {r.get('description')}")
            params = r.get("parameters") or {}
            if params.get("migrate_to_chat_id"):   # القروب تغيّر رقمه
                CHATS.discard(chat_id)
                new_id = str(params["migrate_to_chat_id"])
                CHATS.add(new_id)
                _save_chat(new_id)
                _send_one(new_id, text)
    except Exception as e:
        log(f"فشل إرسال التنبيه لـ {chat_id}:", e)


EDUCATION = {
    "sweep": ("📚 للتعلّم - سحب السيولة:\n"
              "تحت كل قاع واضح تتجمع أوامر وقف خسارة. لما السعر ينزل تحتها ويضربها ثم يرجع ويقفل "
              "فوقها، يعني اللي نزّله أخذ السيولة وما قدر يثبّت تحت.\n"
              "يضعف لو رجع السعر وقفل تحت الدعوم، أو كان حجم شمعة السحب ضعيف."),
    "flow": ("📚 للتعلّم - دخول السيولة:\n"
             "الحجم النسبي يقارن تداول اليوم بمعدّله. حجم أضعاف المعتاد مع اختراق قمة وفلوت صغير "
             "يعني طلب غير عادي على سهم قليل المعروض، فالحركة تكون عنيفة.\n"
             "البني ستوك ترتد بسرعة لو ما وراها سبب حقيقي، والسبريد والتذبذب عالي."),
    "rsplit": ("📚 للتعلّم - التجزئة العكسية:\n"
               "الشركة تدمج أسهمها (مثلاً كل 10 أسهم = سهم) عشان ترفع السعر، غالباً لتفادي "
               "الشطب من البورصة. عدد الأسهم يقل والقيمة ما تتغير.\n"
               "كثير منها يكمل نزول بعدها، وأحياناً يتبعها طرح أسهم جديدة."),
    "algo": ("📚 للتعلّم - خوارزميات التقطيع:\n"
             "مئات الصفقات الصغيرة بنفس الحجم بالضبط (سهم، سهم، سهم...) علامة على برنامج "
             "يقسّم أمر كبير على قطع صغيرة عشان ما يحرك السعر ولا يبان.\n"
             "تقدير الشراء/البيع من اتجاه السعر تقريبي، وفي الأسهم الصغيرة ممكن يكون تلاعب أو صانع سوق."),
    "news": ("📚 للتعلّم - الأخبار:\n"
             "التصنيف \"إيجابي\" آلي من كلمات العنوان، مو قراءة للخبر كامل، فاقرأ الخبر قبل أي قرار.\n"
             "كثير من حركة السعر تصير قبل وصول الخبر، وأحياناً السهم ينزل رغم إن الخبر إيجابي."),
}


# ================== القطاع (تقنية، صحة، ...) - يتكتب تحت اسم السهم بالتنبيه ==================
SHOW_SECTOR = True               # True = يكتب قطاع السهم بكل الأقسام
SECTOR_FILE = os.path.join(os.environ.get("RAILWAY_VOLUME_MOUNT_PATH", "."), "sectors.txt")
SECTOR_AR = {
    "technology": "تقنية 💻", "health care": "صحة 🏥", "healthcare": "صحة 🏥",
    "finance": "مالية 🏦", "financial services": "مالية 🏦", "financials": "مالية 🏦",
    "consumer discretionary": "استهلاكية كمالية 🛍️", "consumer cyclical": "استهلاكية كمالية 🛍️",
    "consumer staples": "استهلاكية أساسية 🛒", "consumer defensive": "استهلاكية أساسية 🛒",
    "industrials": "صناعة 🏭", "energy": "طاقة ⛽", "utilities": "مرافق ⚡",
    "real estate": "عقار 🏢", "basic materials": "مواد أساسية ⛏️",
    "telecommunications": "اتصالات 📡", "communication services": "اتصالات وإعلام 📡",
}
SECTOR_ETFS = {"SPY", "QQQ", "SMH", "IWM", "DIA", "SOXX", "XLK", "XLF", "XLE", "XLV", "ARKK", "TQQQ", "SQQQ", "SOXL"}
_SECTORS = {}
_SECTORS_DAY = None
_SECTOR_LOCK = threading.Lock()


def _load_sectors():
    """خريطة السهم ← القطاع من سكرينر ناسداك (ناسداك + نيويورك + أمكس)، مرة باليوم، ومحفوظة بملف."""
    global _SECTORS_DAY
    today = datetime.now().date()
    if _SECTORS_DAY == today and _SECTORS:
        return
    if not _SECTORS:                                  # من الملف أول (لو الموقع ما رد)
        try:
            with open(SECTOR_FILE, encoding="utf-8") as f:
                for line in f:
                    k, _, v = line.rstrip("\n").partition("\t")
                    if k and v:
                        _SECTORS[k] = v
        except FileNotFoundError:
            pass
    got = {}
    for ex in ("nasdaq", "nyse", "amex"):
        url = ("https://api.nasdaq.com/api/screener/stocks"
               f"?tableonly=true&limit=10000&exchange={ex}&download=true")
        try:
            r = requests.get(url, headers={**HEADERS, "Accept": "application/json"}, timeout=30)
            data = r.json().get("data") or {}
            for row in data.get("rows") or (data.get("table") or {}).get("rows") or []:
                sym = str(row.get("symbol", "")).strip().upper()
                sec = str(row.get("sector") or "").strip()
                if sym and sec:
                    got[sym] = sec
        except Exception as e:
            log(f"القطاعات: ما قدرت أجيب {ex.upper()}: {e}")
    if len(got) > 1000:
        _SECTORS.update(got)
        try:
            with open(SECTOR_FILE, "w", encoding="utf-8") as f:
                f.writelines(f"{k}\t{v}\n" for k, v in _SECTORS.items())
        except Exception:
            pass
        log(f"القطاعات: {len(got)} سهم")
    _SECTORS_DAY = today


def sector_of(sym):
    """قطاع السهم بالعربي، أو "" لو ما عرفناه."""
    sym = (sym or "").upper()
    if sym in INDEX_SYMBOLS:
        return "مؤشر 📈"
    if sym in SECTOR_ETFS:
        return "صندوق مؤشرات 📊"
    with _SECTOR_LOCK:
        try:
            _load_sectors()
        except Exception as e:
            log(f"القطاعات: خطأ - {e}")
        sec = _SECTORS.get(sym) or _SECTORS.get(sym.replace(".", "/"))
        if not sec:                                   # احتياطي: ياهو (مرة لكل سهم)
            try:
                import yfinance as yf
                with _YF_LOCK:
                    sec = (yf.Ticker(sym).info or {}).get("sector") or ""
            except Exception:
                sec = ""
            _SECTORS[sym] = sec or "-"
    if not sec or sec == "-":
        return ""
    return SECTOR_AR.get(sec.lower(), sec)


def _with_sector(text, sym):
    """يضيف سطر "القطاع" تحت السطر اللي فيه اسم السهم."""
    sec = sector_of(sym)
    if not sec:
        return text
    lines = text.split("\n")
    tag = f"${sym}"
    for i, ln in enumerate(lines):
        if tag in ln:
            lines.insert(i + 1, f"القطاع: {sec}")
            return "\n".join(lines)
    return f"القطاع: {sec}\n" + text


def sec_tag(sym, sep=" | "):
    """للرسايل اللي فيها أكثر من سهم: يرجع " | القطاع" يتحط بآخر سطر السهم."""
    if not SHOW_SECTOR:
        return ""
    try:
        sec = sector_of(sym)
    except Exception:
        sec = ""
    return f"{sep}{sec}" if sec else ""


def _send_photo_one(chat_id, png, caption=None):
    """يرسل صورة (PNG بايتات) مع نص تحتها لو فيه. يرجع True لو انرسلت."""
    try:
        data = {"chat_id": chat_id}
        if caption:
            data["caption"] = caption
        r = requests.post(f"{TG_API}/sendPhoto", data=data,
                          files={"photo": ("chart.png", png, "image/png")}, timeout=40).json()
        if not r.get("ok"):
            log(f"فشل إرسال الصورة لـ {chat_id}: {r.get('description')}")
            return False
        return True
    except Exception as e:
        log(f"فشل إرسال الصورة لـ {chat_id}:", e)
        return False


def send_telegram(text, kind=None, sym=None, photo=None):
    if sym and SHOW_SECTOR:
        try:
            text = _with_sector(text, sym)
        except Exception as e:
            log(f"القطاع: {sym}: {e}")
    text = "للمتابعة\n" + text
    for code, name in INDEX_NAMES.items():         # $^GSPC ← سباكس S&P 500 (^GSPC)
        text = text.replace(f"${code}", f"{name} ({code})")
    if ADD_EDUCATION and kind in EDUCATION:
        text += "\n\n" + EDUCATION[kind]
    if ADD_DISCLAIMER and "ليست توصية" not in text:
        text += "\n\n" + DISCLAIMER
    log(text)
    if "ضع_" in TELEGRAM_TOKEN:
        return  # ما حطيت التوكن، يطبع بالشاشة بس
    fits = len(text.encode("utf-16-le")) // 2 <= 1024      # حد تيليجرام للنص تحت الصورة
    for chat_id in list(CHATS):
        if photo and fits and _send_photo_one(chat_id, photo, text):
            continue                                        # الصورة والتنبيه برسالة وحدة
        if photo:
            _send_photo_one(chat_id, photo)                 # النص طويل: الصورة لحالها وبعدها النص
        _send_one(chat_id, text)


def _session(overnight=None):
    """(بداية تقسيم الشموع، نهاية الجلسة) بالدقايق من منتصف الليل بتوقيت نيويورك.
    نهاية None = 24 ساعة. overnight=True يجبره على 24 ساعة (فريم 4 ساعات)."""
    if overnight is None:
        overnight = GAP_OVERNIGHT
    if overnight:
        return 20 * 60, None          # 24 ساعة، اليوم يبدأ 8 بالليل (نفس تريدنج فيو)
    if GAP_EXTENDED:
        return 4 * 60, 20 * 60
    return 9 * 60 + 30, 16 * 60


def us_market_open(now=None, overnight=None):
    """السوق مفتوح حسب الجلسة المختارة (+ دقايق بعد الإغلاق عشان نلحق نفحص آخر شمعة)."""
    now = now or pd.Timestamp.now(tz=NY)
    if overnight is None:
        overnight = GAP_OVERNIGHT
    wd, m = now.weekday(), now.hour * 60 + now.minute
    # 20 دقيقة: ياهو أحياناً ما يعطي كل شموع الربع ساعة بعد الإغلاق، فالشمعة تعتبر مقفلة
    # بعد 15 دقيقة (only_closed). لو الوقت أقصر من كذا تضيع آخر شمعة باليوم (4-8 بالليل)
    buf = max(max(GAP_SCAN_AFTER_CLOSE_MIN) + 2, 20)
    if overnight:                     # من الأحد 8 بالليل إلى الجمعة 8 بالليل
        if wd == 5:
            return False
        if wd == 6:
            return m >= 20 * 60
        if wd == 4:
            return m <= 20 * 60 + buf
        return True
    if wd >= 5:
        return False
    start, end = _session()
    return start <= m <= end + buf


_YF_LOCK = threading.RLock()   # ياهو ما يتحمل تحميلين بنفس اللحظة من خيطين


def download_batches(tickers, batch_size, **kw):
    """يحمّل بيانات ياهو على دفعات، ويرجع (الرمز، البيانات) لكل سهم."""
    import yfinance as yf

    for i in range(0, len(tickers), batch_size):
        batch = tickers[i:i + batch_size]
        try:
            with _YF_LOCK:
                data = yf.download(batch, group_by="ticker", progress=False,
                                   threads=True, auto_adjust=False, **kw)
        except Exception as e:
            log("فشل تحميل دفعة:", e)
            time.sleep(5)
            continue
        for t in batch:
            try:
                if isinstance(data.columns, pd.MultiIndex):
                    if t not in data.columns.get_level_values(0):
                        continue
                    df = data[t]
                else:
                    df = data
                df = df.dropna(subset=["Open", "High", "Low", "Close"])
                if not df.empty:
                    yield t, df
            except Exception:
                continue
        del data
        free_memory()
        time.sleep(1)


# ================== أدوات الشموع والجلسات ==================
def _to_number(x):
    try:
        return float(str(x).replace("$", "").replace(",", "").strip())
    except Exception:
        return 0.0


OHLC = ["Open", "High", "Low", "Close"]


def to_ny(df):
    df = df.dropna(subset=OHLC)
    idx = df.index
    if idx.tz is None:
        idx = idx.tz_localize("UTC")
    return df.set_index(idx.tz_convert(NY))


def _hhmm(m):
    return f"{m // 60:02d}:{m % 60:02d}"


def to_frame(df, minutes, overnight=None, session=None):
    """يحول شموع النص ساعة لشموع أكبر (60 = ساعة، 240 = 4 ساعات) بتوقيت نيويورك،
    بنفس تقسيم تريدنج فيو. كل شمعة معها وقت إغلاقها (end) وعدد الشموع الصغيرة اللي فيها (n).
    overnight=True = 24 ساعة (الشموع تبدأ 8 بالليل)."""
    df = df.dropna(subset=OHLC)
    if df.empty:
        return df
    df = to_ny(df)
    anchor, end_min = session or _session(overnight)   # session = (بداية، نهاية) بالدقايق لو تبي جلسة معينة
    if end_min is not None:                    # مو 24 ساعة: نشيل اللي برا الجلسة
        df = df.between_time(_hhmm(anchor), _hhmm(end_min - 1))
        if df.empty:
            return df
    m = df.index.hour * 60 + df.index.minute
    offset = ((m - anchor) % 1440) % minutes   # كم دقيقة من بداية شمعتها
    start = df.index.floor("min") - pd.to_timedelta(offset, unit="m")
    out = df.groupby(start).agg(Open=("Open", "first"), High=("High", "max"),
                                Low=("Low", "min"), Close=("Close", "last"),
                                n=("Close", "size"))
    ends = []
    for s in out.index:
        e = s + pd.Timedelta(minutes=minutes)
        if end_min is not None:                # آخر شمعة باليوم تقفل مع إغلاق الجلسة
            e = min(e, s.normalize() + pd.Timedelta(minutes=end_min))
        ends.append(e)
    out["end"] = ends
    return out


def only_closed(c, last_bar, now):
    """يخلي الشموع المقفلة بس. الشمعة تعتبر مقفلة لو وقتها خلص، وبياناتها كاملة
    (أو جات بيانات بعدها، أو مر ربع ساعة على إغلاقها)."""
    if c.empty:
        return c
    starts = pd.Series(c.index, index=c.index)
    expected = ((c["end"] - starts).dt.total_seconds() / (GAP_BASE_MIN * 60)).round()
    done = (c["end"] <= now) & ((c["n"] >= expected) | (last_bar >= c["end"])
                                | (now >= c["end"] + pd.Timedelta(minutes=15)))
    return c[done.values]


# ---------- شموع 4 ساعات للجلسة العادية: 9:30-1:30 و 1:30-4:00 نيويورك (يستخدمها سحب الجمعة/الاثنين) ----------
_MKT4H_START, _MKT4H_SPLIT, _MKT4H_END = 9 * 60 + 30, 13 * 60 + 30, 16 * 60


def mkt4h_candles(df):
    """شموع النص ساعة (الجلسة العادية) → شموع 4 ساعات: 9:30-1:30 و 1:30-4:00.
    كل شمعة معها end (وقت الإغلاق) و n (عدد الشموع) و need (المطلوب)."""
    df = to_ny(df)
    if df.empty:
        return df
    m = df.index.hour * 60 + df.index.minute
    df = df[(m >= _MKT4H_START) & (m < _MKT4H_END)]
    if df.empty:
        return df
    m = pd.Series(df.index.hour * 60 + df.index.minute, index=df.index)
    first = m < _MKT4H_SPLIT
    start = df.index.normalize() + pd.to_timedelta(
        first.map({True: _MKT4H_START, False: _MKT4H_SPLIT}).values, unit="m")
    out = df.groupby(start).agg(Open=("Open", "first"), High=("High", "max"),
                                Low=("Low", "min"), Close=("Close", "last"),
                                n=("Close", "size"))
    sm = pd.Series(out.index.hour * 60 + out.index.minute, index=out.index)
    em = sm.map(lambda s: _MKT4H_SPLIT if s == _MKT4H_START else _MKT4H_END)
    out["end"] = out.index.normalize() + pd.to_timedelta(em.values, unit="m")
    out["need"] = ((em - sm) / 30).values
    return out


# ================== قوائم الأسهم (تستخدمها كل الأقسام) ==================
def get_all_us_symbols(include_nyse=True):
    """كل الأسهم المدرجة في ناسداك (وبورصة نيويورك) من ملفات ناسداك الرسمية،
    بدون صناديق ETF ولا وارنتات ولا حقوق ولا وحدات."""
    base = "https://www.nasdaqtrader.com/dynamic/SymDir/"
    bad_name = r"Warrant|Right|Unit|Preferred|Depositary Shares|Notes|Debenture|%"
    symbols = set()

    def read(fname):
        txt = requests.get(base + fname, headers=HEADERS, timeout=30).text
        df = pd.read_csv(io.StringIO(txt), sep="|", dtype=str)
        return df[~df.iloc[:, 0].str.startswith("File Creation", na=False)]

    try:
        n = read("nasdaqlisted.txt")
        n = n[(n["Test Issue"] == "N") & (n["ETF"] == "N")]
        n = n[~n["Security Name"].str.contains(bad_name, case=False, na=False)]
        symbols.update(n["Symbol"].dropna())
    except Exception as e:
        log("ما قدرت أجيب قائمة ناسداك:", e)

    if include_nyse:
        try:
            o = read("otherlisted.txt")
            o = o[(o["Test Issue"] == "N") & (o["ETF"] == "N")]
            o = o[~o["Security Name"].str.contains(bad_name, case=False, na=False)]
            symbols.update(o["ACT Symbol"].dropna())
        except Exception as e:
            log("ما قدرت أجيب قائمة نيويورك:", e)

    return sorted(s for s in symbols if s.isalpha() and len(s) <= 5)


_universe_cache = {}   # (اليوم، مع نيويورك؟) -> {الرمز: (آخر سعر، متوسط الحجم)}


def _universe_stats(include_nyse):
    """آخر سعر ومتوسط الحجم لكل الأسهم. ينحمّل مرة وحدة باليوم ويستخدمه
    الماسح واليومي والشورت كلهم (بدل ما كل واحد يحمّل 3000 سهم لحاله)."""
    key = (pd.Timestamp.now(tz=NY).date(), bool(include_nyse))
    if key in _universe_cache:
        return _universe_cache[key]
    _universe_cache.clear()
    all_syms = get_all_us_symbols(include_nyse)
    log(f"الفلتر: أحمّل أسعار {len(all_syms)} سهم (مرة وحدة باليوم) ...")
    stats = {}
    for t, df in download_batches(all_syms, UNIVERSE_BATCH, period="5d", interval="1d", prepost=False):
        try:
            stats[t] = (float(df["Close"].iloc[-1]), float(df["Volume"].mean()))
        except Exception:
            continue
    _universe_cache[key] = stats
    free_memory()
    return stats


def build_universe(label, min_price, max_price, min_vol, include_nyse):
    """الأسهم اللي آخر سعر لها داخل النطاق وعليها تداول."""
    if ONE_LIST:
        log(f"{label}: {len(WATCH_SYMBOLS)} سهم (القائمة الموحدة)")
        return list(WATCH_SYMBOLS)
    stats = _universe_stats(include_nyse)
    keep = [t for t, (last, avg_vol) in stats.items()
            if min_price <= last <= max_price and avg_vol >= min_vol]
    log(f"{label}: {len(keep)} سهم سعرها {min_price}-{max_price}$ وعليها تداول")
    return keep


# ================== ملفات المرسل (عشان ما يتكرر التنبيه) ==================
def _load_set(path):
    """يقرا ملف المرسل، ويخليه آخر SENT_KEEP_LINES سطر بس عشان ما يكبر للأبد."""
    try:
        with open(path, encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return set()
    if len(lines) > SENT_KEEP_LINES:
        lines = lines[-SENT_KEEP_LINES:]
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write("\n".join(lines) + "\n")
        except Exception:
            pass
    return set(lines)


def _append_line(path, line):
    try:
        with open(path, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass


# ================== طلبات بيانات ألباكا (تستخدمها سلسلة العقود) ==================
def _alpaca_data_get(path, params=None):
    r = requests.get("https://data.alpaca.markets" + path, params=params or {}, timeout=20,
                     headers={"APCA-API-KEY-ID": ALPACA_KEY, "APCA-API-SECRET-KEY": ALPACA_SECRET,
                              "Accept": "application/json"})
    r.raise_for_status()
    return r.json()


# ================== (1ك-2) سحب سيولة دعم ومقاومة الأسبوع السابق - فريم 4 ساعات ==================


def _week_start(ts):
    """بداية الأسبوع (الاثنين 00:00 بتوقيت نيويورك)."""
    ts = pd.Timestamp(ts)
    return ts.normalize() - pd.Timedelta(days=ts.weekday())


def _prev_week_rows(daily, prev_wk, this_wk):
    d = [pd.Timestamp(i).date() for i in daily.index]
    return daily[[(prev_wk <= x < this_wk) for x in d]]


def prev_week_low(daily, prev_wk, this_wk):
    """(قاع الأسبوع السابق، يومه) من الشموع اليومية، أو None."""
    pw = _prev_week_rows(daily, prev_wk, this_wk)
    if pw.empty:
        return None
    lows = pw["Low"].astype(float)
    return float(lows.min()), pd.Timestamp(lows.idxmin()).date()


def prev_week_high(daily, prev_wk, this_wk):
    """(قمة الأسبوع السابق، يومها) من الشموع اليومية، أو None."""
    pw = _prev_week_rows(daily, prev_wk, this_wk)
    if pw.empty:
        return None
    highs = pw["High"].astype(float)
    return float(highs.max()), pd.Timestamp(highs.idxmax()).date()


def prev_week_ext_levels(df, week_start):
    """قاع وقمة الأسبوع السابق من شموع 15 دقيقة على الجلسة الممتدة (بري + ماركت + أفتر،
    4 الفجر - 8 بالليل نيويورك) بدون الجلسة الليلية.
    يرجع {"low": (القاع، يومه), "high": (القمة، يومها)} أو None."""
    prev = week_start - pd.Timedelta(days=7)
    pw = df[(df.index >= prev) & (df.index < week_start)]
    if pw.empty:
        return None
    pw = pw.between_time("04:00", "19:59")
    if pw.empty:
        return None
    lows, highs = pw["Low"].astype(float), pw["High"].astype(float)
    return {"low": (float(lows.min()), pd.Timestamp(lows.idxmin()).date()),
            "high": (float(highs.max()), pd.Timestamp(highs.idxmax()).date())}


def _month_start(ts):
    """بداية الشهر (أول يوم 00:00 بتوقيت نيويورك)."""
    ts = pd.Timestamp(ts)
    return ts.normalize() - pd.Timedelta(days=ts.day - 1)


def prev_month_ext_levels(df, month_start):
    """قاع وقمة الشهر السابق من شموع 15 دقيقة (بري + ماركت + أفتر، بدون الليلي). أو None لو الشهر ناقص."""
    prev = _month_start(month_start - pd.Timedelta(days=1))
    pm = df[(df.index >= prev) & (df.index < month_start)]
    if pm.empty or pm.index.min() > prev + pd.Timedelta(days=4):   # البيانات ما تغطي الشهر كامل
        return None
    pm = pm.between_time("04:00", "19:59")
    if pm.empty:
        return None
    lows, highs = pm["Low"].astype(float), pm["High"].astype(float)
    return {"low": (float(lows.min()), pd.Timestamp(lows.idxmin()).date()),
            "high": (float(highs.max()), pd.Timestamp(highs.idxmax()).date())}


def prev_day_ext_levels(df, today):
    """قاع وقمة اليوم السابق (آخر يوم تداول قبل today) من شموع 15 دقيقة على الجلسة الممتدة
    (4 الفجر - 8 بالليل نيويورك) بدون الليلي. يرجع {"low": (القاع، اليوم), "high": (القمة، اليوم)} أو None."""
    ext = df.between_time("04:00", "19:59")
    if ext.empty:
        return None
    dates = pd.Series(ext.index.date, index=ext.index)
    before = dates[(dates < today) & (ext.index.weekday < 5)]   # بدون السبت والأحد
    if before.empty:
        return None
    pd_day = before.iloc[-1]                      # الاثنين = الجمعة، وبعد العطلة = آخر يوم فيه تداول
    pdd = ext[(dates == pd_day).values]
    lows, highs = pdd["Low"].astype(float), pdd["High"].astype(float)
    return {"low": (float(lows.min()), pd_day), "high": (float(highs.max()), pd_day)}


def check_pwl_1h(c1h, support, week_start, wick_only=False):
    """الدعم: آخر شمعة ساعة (من هالأسبوع) ذيلها نزل تحت قاع الأسبوع السابق وقفلت فوقه.
    wick_only=True: الافتتاح بعد لازم فوق الدعم (الذيل بس اللي نزل تحته)."""
    c1h = c1h[c1h.index >= week_start]
    if c1h.empty:
        return None
    last = c1h.iloc[-1]
    low, close = float(last["Low"]), float(last["Close"])
    if not (low < support < close):
        return None
    if wick_only and not float(last["Open"]) > support:
        return None
    before = c1h.iloc[:-1]
    closes_beyond = int((before["Close"] < support).sum()) if len(before) else 0
    return {"open": float(last["Open"]), "high": float(last["High"]), "low": low, "close": close,
            "depth": (support - low) / support * 100, "start": c1h.index[-1], "end": last["end"],
            "closes_beyond": closes_beyond,
            "first_touch": bool(before.empty or before["Low"].min() >= support)}


def check_pwh_1h(c1h, resistance, week_start, wick_only=False):
    """المقاومة: آخر شمعة ساعة (من هالأسبوع) ذيلها طلع فوق قمة الأسبوع السابق وقفلت تحتها.
    wick_only=True: الافتتاح بعد لازم تحت المقاومة (الذيل بس اللي طلع فوقها)."""
    c1h = c1h[c1h.index >= week_start]
    if c1h.empty:
        return None
    last = c1h.iloc[-1]
    high, close = float(last["High"]), float(last["Close"])
    if not (close < resistance < high):
        return None
    if wick_only and not float(last["Open"]) < resistance:
        return None
    before = c1h.iloc[:-1]
    closes_beyond = int((before["Close"] > resistance).sum()) if len(before) else 0
    return {"open": float(last["Open"]), "high": high, "low": float(last["Low"]), "close": close,
            "depth": (high - resistance) / resistance * 100, "start": c1h.index[-1], "end": last["end"],
            "closes_beyond": closes_beyond,
            "first_touch": bool(before.empty or before["High"].max() <= resistance)}


def _fr_txt(mins):
    return "ساعة" if mins == 60 else f"{mins // 60} ساعات" if mins > 60 else f"{mins} دقيقة"


_SWING_MINS = [15]   # فريم الفحص الحالي (عشان مدة SWING_LOOKBACK_H)


def _swing_ref(c, start, sweep_t, sweep_end, side):
    """طرف الحركة اللي سحبت: (مقاومة) أوطى قاع / (دعم) أعلى قمة، من SWING_LOOKBACK_H قبل شمعة السحب لين نهايتها."""
    hrs = SWING_LOOKBACK_H.get(_SWING_MINS[0], 8) if isinstance(SWING_LOOKBACK_H, dict) else SWING_LOOKBACK_H
    lb = max(pd.Timestamp(start), pd.Timestamp(sweep_t) - pd.Timedelta(hours=hrs))
    leg = c[(c.index >= lb) & (c.index < sweep_end)]
    if side == "high":
        return float(leg["Low"].astype(float).min())
    return float(leg["High"].astype(float).max())


def first_sweep_confirm(c, cb, lvl, start, side, wick_only=False, mins=15, need_last=True):
    """c = شموع فريم القسم (السحب)، cb = شموع فريم الكسر (ساعة للأسبوعي، 15 دقيقة لليومي).
    أول شمعة سحب من start، والتنبيه على أول شمعة cb تقفل ورا طرف الحركة اللي سحبت:
      مقاومة (high): إغلاق تحت أوطى قاع الحركة → بوت | دعم (low): إغلاق فوق أعلى قمة الحركة → كول
    أي إغلاق cb برا المستوى (من start) = يلغي. التنبيه بس لو آخر شمعة cb مقفلة هي أول كسر.
    need_last=False (للقوائم): يرجع أول كسر حتى لو صار قبل، ويلغي بس لو الإغلاق برا المستوى صار قبل الكسر.
    يرجع بيانات شمعة السحب + الكسر، أو None."""
    c = c[c.index >= start]
    if c.empty or cb is None or cb.empty:
        return None
    hi_side = side == "high"
    win = cb[cb.index >= start]["Close"].astype(float)
    beyond = win[win > lvl] if hi_side else win[win < lvl]
    if need_last and not beyond.empty:
        return None                                     # قفل برا المستوى = المسار معاكس
    fn = check_pwh_1h if hi_side else check_pwl_1h
    _SWING_MINS[0] = mins
    for si in range(len(c)):                            # أول شمعة سحب
        r = fn(c.iloc[:si + 1], lvl, start, wick_only=wick_only)
        if not r:
            continue
        ref = _swing_ref(cb, start, c.index[si], r["end"], side)
        far = r["high"] if hi_side else r["low"]
        after = cb[cb.index >= r["end"]]
        for j in range(len(after)):
            k = after.iloc[j]
            kh, kl, kc = float(k["High"]), float(k["Low"]), float(k["Close"])
            far = max(far, kh) if hi_side else min(far, kl)
            if (kc < ref) if hi_side else (kc > ref):
                if not beyond.empty and beyond.index.min() < after.index[j]:
                    return None                         # قفل برا المستوى قبل الكسر = انلغى
                if need_last and j != len(after) - 1:
                    return None                         # الكسر صار قبل (انرسل أو فات وقته)
                how = (f"شمعة {_fr_txt(mins)} قفلت تحت قاع الحركة اللي سحبت المقاومة ({kc:.2f} < {ref:.2f})"
                       if hi_side else
                       f"شمعة {_fr_txt(mins)} قفلت فوق قمة الحركة اللي سحبت الدعم ({kc:.2f} > {ref:.2f})")
                r = dict(r)
                r.update({"sweep_start": c.index[si], "start": after.index[j], "end": k["end"],
                          "confirm_close": kc, "confirm_txt": "✅ التأكيد: " + how, "swing_ref": ref,
                          "far": far})
                return r
        return None
    return None


def _wkdir_key(t, now, d):
    return f"{t}-wk{d}-{_week_start(pd.Timestamp(now).tz_convert(NY)):%Y%m%d}"


def mark_weekly_dir(t, side, now, sent):
    """يسجل اتجاه السهم الأسبوعي هالأسبوع: side="high" (سحب مقاومة → بوت) = bear | "low" = bull."""
    d, other = ("bear", "bull") if side == "high" else ("bull", "bear")
    sent.discard(_wkdir_key(t, now, other))              # آخر تنبيه أسبوعي هو اللي يحكم
    key = _wkdir_key(t, now, d)
    if key not in sent:
        sent.add(key)
        _append_line(GAP_SENT_FILE, key)


def weekly_blocks(t, side, now, sent, ext=None, pw_lv=None):
    """True = لا ترسل: كول يومي على سهم هابط بالأسبوعي، أو بوت يومي على سهم صاعد بالأسبوعي،
    إلا لو السحب اليومي وصل لدعم الأسبوع السابق (كول) أو لمقاومته (بوت)."""
    if not WEEKLY_DIR_BLOCK:
        return False
    bear, bull = _wkdir_key(t, now, "bear") in sent, _wkdir_key(t, now, "bull") in sent
    if bear and bull:                                    # بعد إعادة التشغيل وما نعرف الأخير: ما نوقف شي
        return False
    if not ((side == "low" and bear) or (side == "high" and bull)):
        return False
    if ext is not None and pw_lv:
        tol = WEEKLY_LVL_TOL_PCT / 100
        if side == "low" and ext <= pw_lv["low"][0] * (1 + tol):
            return False
        if side == "high" and ext >= pw_lv["high"][0] * (1 - tol):
            return False
    return True


def _pwl_message(t, side, lvl, lvl_day, r, frame="فريم ساعة", trade=False,
                 period="الأسبوع السابق", scope="هالأسبوع"):
    t1 = pd.Timestamp(r["start"]).tz_convert(LOCAL_TZ)
    color = "خضراء 🟢" if r["close"] > r["open"] else "حمراء 🔴"
    if side == "low":
        head = f"💧 سحب سيولة دعم {period} — {frame}"
        lvl_line = f"الدعم (قاع {period}): {lvl:.2f}  (يوم {lvl_day})"
        wick = f"أقل سعر بالشمعة: {r['low']:.2f}  (-{r['depth']:.2f}% تحت الدعم)"
        close = f"الإغلاق: {r['close']:.2f} فوق الدعم | الشمعة {color}"
        word, where = "الدعم", "تحت"
    else:
        head = f"🔻 سحب سيولة مقاومة {period} — {frame}"
        lvl_line = f"المقاومة (قمة {period}): {lvl:.2f}  (يوم {lvl_day})"
        wick = f"أعلى سعر بالشمعة: {r['high']:.2f}  (+{r['depth']:.2f}% فوق المقاومة)"
        close = f"الإغلاق: {r['close']:.2f} تحت المقاومة | الشمعة {color}"
        word, where = "المقاومة", "فوق"
    note = (f"أول لمس {'للدعم' if side == 'low' else 'للمقاومة'} {scope}" if r["first_touch"] else
            f"قبلها {r['closes_beyond']} شمعة قفلت {where} {word}" if r["closes_beyond"] else
            f"لمس {word} قبل وما قفل {where}{'ه' if side == 'low' else 'ها'}")
    trade_lines = ""
    far = r.get("far")
    if trade:
        if side == "low":
            trade_lines = (f"\n📈 الاتجاه المتوقع: كول (صعود)"
                           + (f"\n🛑 الوقف: أوطى قاع بعد السحب {far:.2f}" if far is not None
                              else f"\n🛑 الوقف: الدعم {lvl:.2f}")
                           + (f"\n❌ إغلاق تحت الدعم {lvl:.2f} يلغي الصعود" if far is not None else ""))
        else:
            trade_lines = (f"\n📉 الاتجاه المتوقع: بوت (هبوط)"
                           + (f"\n🛑 الوقف: أعلى قمة بعد السحب {far:.2f}" if far is not None
                              else f"\n🛑 الوقف: المقاومة {lvl:.2f}")
                           + (f"\n❌ إغلاق فوق المقاومة {lvl:.2f} يلغي الهبوط" if far is not None else ""))
    conf = ""
    if r.get("sweep_start") is not None:
        t0 = pd.Timestamp(r["sweep_start"]).tz_convert(LOCAL_TZ)
        conf = f"\n{r['confirm_txt']}\nشمعة السحب (أول سحب): {t0:%Y-%m-%d %H:%M} (توقيتك)"
    return (f"{head}\nالسهم: ${t}\n{lvl_line}\n{wick}\n{close}\n{note}"
            f"{trade_lines}{conf}\n"
            f"{'وقت الكسر' if conf else 'وقت الشمعة'}: {t1:%Y-%m-%d %H:%M} (توقيتك)")


def scan_pwl_4h(symbols, sent):
    """سحب سيولة المستويات السابقة (قائمة المراقبة):
    (1ش) الشهر السابق - فريم 4 ساعات | (1ك-2) الأسبوع السابق - فريم ساعة | (1ي) اليوم السابق - فريم 15 دقيقة
    SWEEP_FIRST: أول سحب + كسر بإغلاق على نفس الفريم ورا طرف الحركة اللي سحبت، والإغلاق برا المستوى يلغي.
    (SWEEP_FIRST = False: مثل قبل، الأسبوعي 4 ساعات واليومي ساعة، والتنبيه على شمعة السحب نفسها)"""
    now = pd.Timestamp.now(tz=NY)
    wk0 = _week_start(now)
    mo0 = _month_start(now)
    checks4h = []
    if ENABLE_PWL_4H or ENABLE_WKOPT:
        checks4h.append(("low", "pwl4h", check_pwl_1h, ENABLE_PWL_4H))
    if ENABLE_PWH_4H or ENABLE_WKOPT:
        checks4h.append(("high", "pwh4h", check_pwh_1h, ENABLE_PWH_4H))
    # (1ي) اليوم السابق
    checks1h = [x for x in (("low", "pdl1h", check_pwl_1h, ENABLE_PDL_1H),
                            ("high", "pdh1h", check_pwh_1h, ENABLE_PDH_1H)) if x[3]]
    # (1ش) الشهر السابق
    checksm = [x for x in (("low", "pml4h", ENABLE_PML_4H), ("high", "pmh4h", ENABLE_PMH_4H)) if x[2]] \
        if SWEEP_FIRST else []
    if not checks4h and not checks1h and not checksm:
        return
    today = now.date()
    day0 = now.normalize()                          # بداية اليوم (نيويورك)
    wk_frame = SWEEP_WEEKLY_MIN if SWEEP_FIRST else 240
    d_frame = SWEEP_DAILY_MIN if SWEEP_FIRST else 60
    hits = 0
    # 60 يوم (حد ياهو لشموع 15 دقيقة) عشان الشهر السابق كامل + بري وأفتر
    for t, df in download_batches(symbols, 100, period="60d" if checksm else "15d",
                                  interval=f"{GAP_BASE_MIN}m", prepost=True):
        try:
            df = to_ny(df)[OHLC]
            if df.empty:
                continue
            frames = {}

            def fr(m):
                if m not in frames:
                    frames[m] = only_closed(to_frame(df, m, overnight=False), df.index.max(), now)
                return frames[m]
            lv4 = prev_week_ext_levels(df, wk0)

            # ---- (1ش) سحب قمة/قاع الشهر السابق - فريم 4 ساعات ----
            lvm = prev_month_ext_levels(df, mo0) if checksm else None
            if lvm:
                cm = fr(SWEEP_MONTHLY_MIN)
                for side, tag, _ in checksm:
                    lvl, lvl_day = lvm[side]
                    r = first_sweep_confirm(cm, cm, lvl, mo0, side, PW4H_WICK_ONLY, SWEEP_MONTHLY_MIN)
                    if not r or (now - pd.Timestamp(r["end"])).total_seconds() / 60 > PWL_MAX_ALERT_DELAY_MIN:
                        continue
                    key = f"{t}-{tag}-{mo0:%Y%m}"         # تنبيه واحد لكل سهم بالشهر لكل جهة
                    if key in sent:
                        continue
                    sent.add(key)
                    _append_line(GAP_SENT_FILE, key)
                    hits += 1
                    send_telegram(with_gamma(_pwl_message(t, side, lvl, lvl_day, r,
                                                          frame=f"فريم {_fr_txt(SWEEP_MONTHLY_MIN)}", trade=True,
                                                          period="الشهر السابق", scope="هالشهر"),
                                             t, r["close"]), kind="sweep", sym=t)

            # ---- (1ي) سحب دعم/مقاومة اليوم السابق - فريم 15 دقيقة ----
            lvd = prev_day_ext_levels(df, today) if checks1h else None
            if lvd:
                cd = fr(d_frame)
                for side, tag, fn, _ in checks1h:
                    lvl, lvl_day = lvd[side]
                    if SWEEP_FIRST:                       # أول سحب + كسر بإغلاق 15 دقيقة
                        r = first_sweep_confirm(cd, cd, lvl, day0, side, PD1H_WICK_ONLY, d_frame)
                    else:
                        r = fn(cd, lvl, day0, wick_only=PD1H_WICK_ONLY)
                    if not r or (now - pd.Timestamp(r["end"])).total_seconds() / 60 > PWL_MAX_ALERT_DELAY_MIN:
                        continue
                    key = f"{t}-{tag}-{today:%Y%m%d}"     # تنبيه واحد لكل سهم باليوم لكل جهة
                    if key in sent:
                        continue
                    if weekly_blocks(t, side, now, sent, r.get("far"), lv4):   # عكس اتجاه الأسبوعي
                        log(f"سحب اليوم السابق: {t}: {'بوت' if side == 'high' else 'كول'} عكس الأسبوعي — ما ينرسل")
                        continue
                    sent.add(key)
                    _append_line(GAP_SENT_FILE, key)
                    hits += 1
                    send_telegram(with_gamma(_pwl_message(t, side, lvl, lvl_day, r, frame=f"فريم {_fr_txt(d_frame)}",
                                                          trade=True, period="اليوم السابق", scope="اليوم"),
                                             t, r["close"]), kind="sweep", sym=t)

            # ---- (1ك-2) سحب دعم/مقاومة الأسبوع السابق - فريم ساعة ----
            if not checks4h or not lv4:
                continue
            cw = fr(wk_frame)
            wk_key = f"{t}-wkopt-{wk0:%Y%m%d}"     # (12) تنبيه واحد لكل سهم بالأسبوع
            for side, tag, fn, old_on in checks4h:
                lvl, lvl_day = lv4[side]
                if SWEEP_FIRST:                           # أول سحب + كسر بإغلاق ساعة
                    r = first_sweep_confirm(cw, cw, lvl, wk0, side, PW4H_WICK_ONLY, wk_frame)
                else:
                    r = fn(cw, lvl, wk0, wick_only=PW4H_WICK_ONLY)
                if not r or (now - pd.Timestamp(r["end"])).total_seconds() / 60 > PWL_MAX_ALERT_DELAY_MIN:
                    continue
                # ---- (12) الأسهم من 100$ إلى 350$: تنبيه واحد بالأسبوع + العقد ----
                if wkopt_in_range(r["close"]):
                    if wk_key in sent:
                        break
                    put = side == "high"
                    opt = None
                    try:
                        opt = wkopt_pick_option(t, r["close"], put)
                    except Exception as e:
                        log(f"سحب أسبوعي + عقد: {t}: العقد: {e}")
                    if opt is None and WKOPT_REQUIRE_CONTRACT:
                        log(f"سحب أسبوعي + عقد: {t}: فيه سحب {'مقاومة' if put else 'دعم'} بس ما فيه عقد بالشروط")
                        continue
                    sent.add(wk_key)
                    _append_line(GAP_SENT_FILE, wk_key)
                    hits += 1
                    send_telegram(with_gamma(wkopt_message(t, side, lvl, lvl_day, r, opt), t, r["close"]),
                                  kind="sweep", sym=t)
                    mark_weekly_dir(t, side, now, sent)     # الأسبوعي يحكم اتجاه اليومي
                    break
                key = f"{t}-{tag}-{wk0:%Y%m%d}"
                if old_on and key not in sent:
                    sent.add(key)
                    _append_line(GAP_SENT_FILE, key)
                    hits += 1
                    send_telegram(with_gamma(_pwl_message(t, side, lvl, lvl_day, r, frame=f"فريم {_fr_txt(wk_frame)}",
                                                          trade=True), t, r["close"]),
                                  kind="sweep", sym=t)
                    mark_weekly_dir(t, side, now, sent)     # الأسبوعي يحكم اتجاه اليومي
        except Exception as e:
            log(f"سحب دعم/مقاومة السابق: {t}: خطأ - {e}")
    free_memory()
    if hits:
        log(f"[{datetime.now():%H:%M}] سحب السيولة (شهري 4 ساعات + أسبوعي ساعة + يومي 15 دقيقة): {hits} تنبيه")


# ================== (1ي-2) قائمة سحب قمة أمس وقاع أمس - إغلاق يومي ==================
def _pd1d_daily(df):
    """الشموع اليومية بفهرس تواريخ (بدون تكرار)."""
    d = df.dropna(subset=OHLC).copy()
    d.index = pd.Index([pd.Timestamp(i).date() for i in d.index])
    return d[~d.index.duplicated(keep="last")]


def check_pd1d(daily, day, wick_only=None):
    """شمعة يوم day مقابل اليوم اللي قبلها. يرجع [(الجهة، التفاصيل)] - "low" = سحب قاع أمس، "high" = سحب قمة أمس."""
    wick_only = PD1D_WICK_ONLY if wick_only is None else wick_only
    d = _pd1d_daily(daily)
    d = d[[x <= day for x in d.index]]
    if len(d) < 2 or d.index[-1] != day:
        return []
    cur, prev = d.iloc[-1], d.iloc[-2]
    o, h, l, c = (float(cur[k]) for k in OHLC)
    pdh, pdl = float(prev["High"]), float(prev["Low"])
    vol = None
    if "Volume" in d and len(d) > 5:
        past = d["Volume"].iloc[-21:-1].astype(float)
        if past.mean() > 0:
            vol = float(cur["Volume"]) / float(past.mean())
    base = {"open": o, "high": h, "low": l, "close": c, "pdh": pdh, "pdl": pdl,
            "day": day, "prev_day": d.index[-2], "rvol": vol}
    out = []
    if l < pdl < c and (not wick_only or o > pdl):
        out.append(("low", {**base, "level": pdl, "depth": (pdl - l) / pdl * 100}))
    if c < pdh < h and (not wick_only or o < pdh):
        out.append(("high", {**base, "level": pdh, "depth": (h - pdh) / pdh * 100}))
    return out


def _pd1d_line(t, side, r):
    c = r["close"]
    if side == "low":
        tgt = (f"🎯 قمة أمس {r['pdh']:.2f} ({(r['pdh'] / c - 1) * 100:+.1f}%)" if r["pdh"] > c
               else "قفل فوق قمة أمس كمان")
        stop = f"🛑 {r['low']:.2f} ({(r['low'] / c - 1) * 100:+.1f}%)"
        lvl = f"قاع أمس {r['level']:.2f} ← نزل {r['low']:.2f} (-{r['depth']:.2f}%)"
    else:
        tgt = (f"🎯 قاع أمس {r['pdl']:.2f} ({(r['pdl'] / c - 1) * 100:+.1f}%)" if r["pdl"] < c
               else "قفل تحت قاع أمس كمان")
        stop = f"🛑 {r['high']:.2f} ({(r['high'] / c - 1) * 100:+.1f}%)"
        lvl = f"قمة أمس {r['level']:.2f} ← طلع {r['high']:.2f} (+{r['depth']:.2f}%)"
    col = "🟢" if c > r["open"] else "🔴"
    rv = f" | فوليوم {r['rvol']:.1f}x" if r.get("rvol") else ""
    return f"${t}{sec_tag(t)}\nإغلاق {c:.2f} {col} | {lvl}{rv}\n{tgt} | {stop}"


def pd1d_last_closed_day(now=None):
    """آخر يوم شمعته اليومية مقفلة: اليوم لو بعد 4:15 العصر نيويورك، وإلا اليوم اللي قبله (أيام الأسبوع)."""
    now = now or pd.Timestamp.now(tz=NY)
    d = now.date()
    if now.weekday() >= 5 or (now.hour, now.minute) < ((20, 15) if PD1D_SWEEP_RULES else (16, 15)):
        d -= timedelta(days=1)
    while d.weekday() >= 5:
        d -= timedelta(days=1)
    return d


def pd1d_scan(symbols, day=None):
    """يرجع (اليوم، [(الرمز، الجهة، التفاصيل)]، كم سهم فيه شمعة اليوم). اليوم None = آخر شمعة مقفلة عند ياهو."""
    want = day or pd1d_last_closed_day()
    data, ready, latest = {}, 0, None
    for t, df in download_batches(symbols, 100, period="3mo", interval="1d", prepost=False):
        try:
            d = _pd1d_daily(df)
            d = d[[x <= want for x in d.index]]
            if d.empty:
                continue
            data[t] = d
            latest = max(latest or d.index[-1], d.index[-1])
        except Exception as e:
            log(f"قائمة سحب أمس: {t}: {e}")
    if day is None and latest is not None:
        want = latest            # عطلة: ياخذ آخر يوم فيه تداول
    hits = []
    for t, d in data.items():
        if d.index[-1] == want:
            ready += 1
        try:
            for side, r in check_pd1d(d, want):
                if (side == "low" and PD1D_LOW) or (side == "high" and PD1D_HIGH):
                    hits.append((t, side, r))
        except Exception as e:
            log(f"قائمة سحب أمس: {t}: {e}")
    free_memory()
    return want, hits, ready


def pd1d_sweep_scan(symbols, day=None):
    """القائمة بشروط السحب الجديدة. يرجع (اليوم، [(الرمز، "d"/"w"، الجهة، المستوى، يومه، التفاصيل)]، كم سهم فيه بيانات اليوم)."""
    now = pd.Timestamp.now(tz=NY)
    day = day or pd1d_last_closed_day(now)
    day0 = pd.Timestamp(day).tz_localize(NY)
    day1 = day0 + pd.Timedelta(days=1)
    wk0 = _week_start(day0)
    hits, ready = [], 0
    for t, df in download_batches(symbols, 100, period="15d", interval=f"{GAP_BASE_MIN}m", prepost=True):
        try:
            df = to_ny(df)[OHLC]
            df = df[df.index < day1]
            if df.empty or df.index.max() < day0:
                continue
            ready += 1
            lvd, lvw = prev_day_ext_levels(df, day), prev_week_ext_levels(df, wk0)
            for kind, lv, mins, start, wo in (("d", lvd, SWEEP_DAILY_MIN, day0, PD1H_WICK_ONLY),
                                              ("w", lvw, SWEEP_WEEKLY_MIN, wk0, PW4H_WICK_ONLY)):
                if not lv:
                    continue
                c = to_frame(df, mins, overnight=False)
                for side in ("low", "high"):
                    if (side == "low" and not PD1D_LOW) or (side == "high" and not PD1D_HIGH):
                        continue
                    lvl, lvl_day = lv[side]
                    r = first_sweep_confirm(c, c, lvl, start, side, wo, mins, need_last=False)
                    if r and pd.Timestamp(r["start"]) >= day0:      # الكسر صار اليوم
                        hits.append((t, kind, side, lvl, lvl_day, r))
        except Exception as e:
            log(f"قائمة سحب أمس: {t}: {e}")
    free_memory()
    return day, hits, ready


def _pd1d_sweep_line(i, t, kind, side, lvl, lvl_day, r):
    lt = lambda x: pd.Timestamp(x).tz_convert(LOCAL_TZ)
    c, far, ref = r["confirm_close"], r["far"], r["swing_ref"]
    fr = "15 دقيقة" if kind == "d" else "ساعة"
    per = "أمس" if kind == "d" else "الأسبوع السابق"
    if side == "high":
        lv_txt = f"قمة {per} {lvl:.2f} ← سحب {lt(r['sweep_start']):%H:%M} وطلع لين {far:.2f}"
        br = f"كسر {fr} {lt(r['start']):%H:%M}: قفل {c:.2f} تحت قاع الحركة {ref:.2f}"
    else:
        lv_txt = f"قاع {per} {lvl:.2f} ← سحب {lt(r['sweep_start']):%H:%M} ونزل لين {far:.2f}"
        br = f"كسر {fr} {lt(r['start']):%H:%M}: قفل {c:.2f} فوق قمة الحركة {ref:.2f}"
    return (f"{i}) ${t}{sec_tag(t)}\n{lv_txt}\n{br}\n"
            f"🛑 {far:.2f} ({(far / c - 1) * 100:+.1f}%)")


def pd1d_sweep_send(day, hits, prefix=""):
    """قائمة وحدة: اليومي (15 دقيقة) ثم الأسبوعي (ساعة)، كل واحد كول ثم بوت."""
    groups = [("d", "low", "🟢 كول — سحب قاع أمس + كسر 15 دقيقة"),
              ("d", "high", "🔴 بوت — سحب قمة أمس + كسر 15 دقيقة"),
              ("w", "low", "🟢 كول — سحب قاع الأسبوع السابق + كسر ساعة"),
              ("w", "high", "🔴 بوت — سحب قمة الأسبوع السابق + كسر ساعة")]
    head = (f"{prefix}📋 قائمة سحب السيولة — {day:%Y-%m-%d} (بري + ماركت + أفتر)\n"
            "أول سحب للمستوى، والكسر بإغلاق ورا طرف الحركة اللي سحبت (الإغلاق برا المستوى قبل الكسر يلغي)\n"
            + " | ".join(f"{g[2].split(' — ')[0]} {'يومي' if g[0] == 'd' else 'أسبوعي'}: "
                         f"{sum(1 for h in hits if h[1] == g[0] and h[2] == g[1])}" for g in groups))
    blocks = []
    for kind, side, title in groups:
        if (side == "low" and not PD1D_LOW) or (side == "high" and not PD1D_HIGH):
            continue
        rows = sorted((h for h in hits if h[1] == kind and h[2] == side), key=lambda h: h[5]["start"])
        blocks.append(title)
        blocks += [_pd1d_sweep_line(i, *h) for i, h in enumerate(rows, 1)] or ["ما فيه"]
    chunks, cur = [], head
    for b in blocks:
        if len(cur) + len(b) + 2 > 3400:
            chunks.append(cur)
            cur = ""
        cur += ("\n\n" if cur else "") + b
    chunks.append(cur)
    for i, c in enumerate(chunks, 1):
        send_telegram(c + (f"\n\n({i}/{len(chunks)})" if len(chunks) > 1 else ""), kind="sweep")
        time.sleep(1)
    log(f"[{datetime.now():%H:%M}] قائمة سحب السيولة ({day}): {len(hits)} سهم")


def pd1d_send(day, hits, prefix=""):
    """قائمة وحدة (تنقسم لو طويلة): الكول (سحب قاع أمس) ثم البوت (سحب قمة أمس)، الأعمق سحب أول."""
    lows = sorted([(t, r) for t, s, r in hits if s == "low"], key=lambda x: -x[1]["depth"])
    highs = sorted([(t, r) for t, s, r in hits if s == "high"], key=lambda x: -x[1]["depth"])
    head = (f"{prefix}📋 قائمة سحب سيولة أمس — إغلاق يومي {day:%Y-%m-%d}\n"
            f"الشمعة اليومية (9:30-4 نيويورك) سحبت قمة/قاع اليوم اللي قبلها وقفلت داخله"
            + (" (الافتتاح كمان داخله، الذيل بس اللي كسر)" if PD1D_WICK_ONLY else "")
            + f"\n🟢 سحب قاع أمس: {len(lows)} | 🔴 سحب قمة أمس: {len(highs)}")
    blocks = []
    if PD1D_LOW:
        blocks.append("🟢 سحب قاع أمس → كول (الهدف قمة أمس، الوقف تحت الذيل)")
        blocks += [f"{i}) " + _pd1d_line(t, "low", r) for i, (t, r) in enumerate(lows, 1)] or ["ما فيه"]
    if PD1D_HIGH:
        blocks.append("🔴 سحب قمة أمس → بوت (الهدف قاع أمس، الوقف فوق الذيل)")
        blocks += [f"{i}) " + _pd1d_line(t, "high", r) for i, (t, r) in enumerate(highs, 1)] or ["ما فيه"]
    chunks, cur = [], head
    for b in blocks:
        if len(cur) + len(b) + 2 > 3400:
            chunks.append(cur)
            cur = ""
        cur += ("\n\n" if cur else "") + b
    chunks.append(cur)
    for i, c in enumerate(chunks, 1):
        send_telegram(c + (f"\n\n({i}/{len(chunks)})" if len(chunks) > 1 else ""), kind="sweep")
        time.sleep(1)
    log(f"[{datetime.now():%H:%M}] قائمة سحب أمس ({day}): {len(lows)} قاع + {len(highs)} قمة")


_pd1d_running = threading.Event()
_pd1d_last_try = [0.0]


def _pd1d_state():
    try:
        with open(PD1D_STATE, encoding="utf-8") as f:
            return dict(x.split("=", 1) for x in f.read().split() if "=" in x)
    except FileNotFoundError:
        return {}


def _pd1d_save(st):
    try:
        with open(PD1D_STATE, "w", encoding="utf-8") as f:
            f.write("\n".join(f"{k}={v}" for k, v in st.items()) + "\n")
    except Exception as e:
        log(f"قائمة سحب أمس: ما قدرت أحفظ الحالة: {e}")


def pd1d_maybe_start(symbols):
    """أول ما يشتغل: قائمة آخر شمعة مقفلة (مرة وحدة). وبعدها كل يوم سوق بعد الإغلاق - بخيط لحاله."""
    if not ENABLE_PD1D or _pd1d_running.is_set():
        return
    st = _pd1d_state()
    now = pd.Timestamp.now(tz=NY)
    today = str(now.date())
    start_due = PD1D_START_LIST and st.get("start") != PD1D_START_ID
    daily_due = (now.weekday() < 5 and PD1D_SCAN_AFTER_NY <= (now.hour, now.minute) < PD1D_SCAN_UNTIL_NY
                 and st.get("day") != today)
    if not (start_due or daily_due) or time.time() - _pd1d_last_try[0] < PD1D_RETRY_MIN * 60:
        return
    _pd1d_last_try[0] = time.time()
    _pd1d_running.set()

    def run():
        try:
            scan, send = (pd1d_sweep_scan, pd1d_sweep_send) if PD1D_SWEEP_RULES else (pd1d_scan, pd1d_send)
            if daily_due:
                day, hits, ready = scan(symbols, now.date())
                if ready < max(1, len(symbols) // 2):     # ياهو للحين ما حدّث شمعة اليوم
                    log(f"قائمة سحب أمس: شمعة اليوم ناقصة ({ready} من {len(symbols)}) - أعيد بعد {PD1D_RETRY_MIN} دقايق")
                    return
                send(day, hits)
                st["day"] = today
                st["start"] = PD1D_START_ID              # ما يحتاج قائمة البداية بعدها
            else:
                day, hits, _ = scan(symbols)
                send(day, hits, prefix="🆕 أول قائمة (آخر يوم مقفل)\n")
                st["start"] = PD1D_START_ID
            _pd1d_save(st)
        except Exception as e:
            log(f"قائمة سحب أمس: خطأ - {e}")
        finally:
            _pd1d_running.clear()

    threading.Thread(target=run, daemon=True, name="pd1d").start()


def pd1d_self_test():
    """python short_bot.py --pd1dtest — يجرب الشرط على شموع وهمية بدون نت."""
    idx = pd.to_datetime(["2026-11-12", "2026-11-13", "2026-11-16"])
    def mk(o, h, l, c):
        return pd.DataFrame({"Open": [100, 100, o], "High": [101, 102, h], "Low": [99, 98, l],
                             "Close": [100, 100, c], "Volume": [1e6, 1e6, 2e6]}, index=idx)
    day = datetime(2026, 11, 16).date()
    r = check_pd1d(mk(99, 100.5, 97.5, 99.5), day)
    assert [s for s, _ in r] == ["low"] and r[0][1]["level"] == 98, r
    print("✅ سحب قاع أمس (98): نزل 97.5 وقفل 99.5")
    r = check_pd1d(mk(101, 102.8, 100.5, 101.2), day)
    assert [s for s, _ in r] == ["high"] and r[0][1]["level"] == 102, r
    print("✅ سحب قمة أمس (102): طلع 102.8 وقفل 101.2")
    assert check_pd1d(mk(99, 100, 97.5, 97.9), day) == []
    print("✅ قفل تحت قاع أمس = ما ينحسب")
    assert check_pd1d(mk(97.8, 100, 97.5, 99), day) == [] and check_pd1d(mk(97.8, 100, 97.5, 99), day, False)
    print("✅ افتتح تحت القاع: ما ينحسب بالذيل بس، وينحسب لو PD1D_WICK_ONLY = False")
    assert check_pd1d(mk(99, 100.5, 97.5, 99.5), datetime(2026, 11, 17).date()) == []
    print("✅ ما فيه شمعة لليوم المطلوب = ما ينحسب")
    assert pd1d_last_closed_day(pd.Timestamp("2026-11-17 00:31", tz=NY)) == day
    assert pd1d_last_closed_day(pd.Timestamp("2026-11-17 20:20" if PD1D_SWEEP_RULES else "2026-11-17 16:20",
                                             tz=NY)) == datetime(2026, 11, 17).date()
    assert pd1d_last_closed_day(pd.Timestamp("2026-11-16 09:00", tz=NY)) == datetime(2026, 11, 13).date()
    print("✅ آخر يوم مقفل: قبل نهاية الجلسة = أمس (والاثنين = الجمعة)")
    hits = [("AAA", *check_pd1d(mk(99, 100.5, 97.5, 99.5), day)[0]),
            ("BBB", *check_pd1d(mk(101, 102.8, 100.5, 101.2), day)[0])]
    global SHOW_SECTOR
    saved, SHOW_SECTOR = SHOW_SECTOR, False
    try:
        pd1d_send(day, hits, prefix="🧪 ")
    finally:
        SHOW_SECTOR = saved
    print("PD1D TEST OK")


# ================== (16) قائمة الاثنين: سحب قمة الجمعة وإغلاق يومي تحتها ==================
def _daily_by_date(df):
    """الشموع اليومية بفهرس تواريخ (بدون تكرار)."""
    d = df.dropna(subset=OHLC).copy()
    d.index = pd.Index([pd.Timestamp(i).date() for i in d.index])
    return d[~d.index.duplicated(keep="last")]


_FRIHI_CAPS = {}


def frihi_universe():
    """الأسهم الأمريكية (ناسداك + نيويورك + أمكس) اللي قيمتها 2 مليار وفوق وسعرها فوق 25$."""
    caps = {}
    for ex in ("nasdaq", "nyse", "amex"):
        url = ("https://api.nasdaq.com/api/screener/stocks"
               f"?tableonly=true&limit=10000&exchange={ex}&download=true")
        try:
            r = requests.get(url, headers={**HEADERS, "Accept": "application/json"}, timeout=30)
            data = r.json().get("data") or {}
            for row in data.get("rows") or (data.get("table") or {}).get("rows") or []:
                sym = str(row.get("symbol", "")).strip().upper()
                cap, px = _to_number(row.get("marketCap")), _to_number(row.get("lastsale"))
                if sym.isalpha() and len(sym) <= 5 and cap >= FRIHI_MIN_MARKET_CAP and px > FRIHI_MIN_PRICE:
                    caps[sym] = cap
        except Exception as e:
            log(f"قائمة الاثنين: ما قدرت أجيب أسهم {ex.upper()}: {e}")
    if not caps:
        log("قائمة الاثنين: السكرينر ما رد - أفحص قائمة المراقبة بداله")
        return stocks_only(WATCH_SYMBOLS)
    _FRIHI_CAPS.clear()
    _FRIHI_CAPS.update(caps)
    log(f"قائمة الاثنين: {len(caps)} سهم (قيمتها {FRIHI_MIN_MARKET_CAP / 1e9:g} مليار وفوق، سعرها فوق {FRIHI_MIN_PRICE}$)")
    return sorted(caps)


def frihi_check(daily, monday):
    """شمعة الاثنين اليومية مقابل آخر يوم تداول قبله (الجمعة). يرجع التفاصيل لو سحبت قمة الجمعة وقفلت تحتها، وإلا None."""
    d = _daily_by_date(daily)
    d = d[[x <= monday for x in d.index]]
    if len(d) < 2 or d.index[-1] != monday:
        return None
    cur, prev = d.iloc[-1], d.iloc[-2]
    o, h, l, c = (float(cur[k]) for k in OHLC)
    fh, fl = float(prev["High"]), float(prev["Low"])
    if not (c < fh < h) or c <= FRIHI_MIN_PRICE:
        return None
    if FRIHI_WICK_ONLY and not o < fh:
        return None
    vol = None
    if "Volume" in d and len(d) > 5:
        past = d["Volume"].iloc[-21:-1].astype(float)
        if past.mean() > 0:
            vol = float(cur["Volume"]) / float(past.mean())
    return {"open": o, "high": h, "low": l, "close": c, "fh": fh, "fl": fl, "fri": d.index[-2],
            "depth": (h - fh) / fh * 100, "rvol": vol}


def _frihi_line(i, t, r):
    c = r["close"]
    col = "🟢" if c > r["open"] else "🔴"
    rv = f" | فوليوم {r['rvol']:.1f}x" if r.get("rvol") else ""
    cap = _FRIHI_CAPS.get(t)
    if cap:
        rv += f" | {cap / 1e9:,.1f} مليار"
    tgt = (f"🎯 قاع الجمعة {r['fl']:.2f} ({(r['fl'] / c - 1) * 100:+.1f}%)" if r["fl"] < c
           else "قفل تحت قاع الجمعة كمان")
    return (f"{i}) ${t}{sec_tag(t)}\n"
            f"قمة الجمعة {r['fh']:.2f} ← طلع {r['high']:.2f} (+{r['depth']:.2f}%) وقفل {c:.2f} {col}{rv}\n"
            f"{tgt} | 🛑 {r['high']:.2f} ({(r['high'] / c - 1) * 100:+.1f}%)"
            + (f"\n{r['gamma']}" if r.get("gamma") else ""))


def _frihi_gamma(t, spot):
    """سطر القاما المختصر للسهم بالقائمة، أو "" لو ما فيه بيانات عقود."""
    lv = gamma_levels(t, spot)
    if not lv:
        return ""
    pct = lambda k: f"{(k / spot - 1) * 100:+.1f}%"
    net = lv["net"]
    parts = [f"صافي {_fmt_usd(net)} {'🟢' if net >= 0 else '🔴'}"]
    if lv["call_wall"] is not None:
        parts.append(f"جدار الكول {lv['call_wall']:g} ({pct(lv['call_wall'])})")
    if lv["put_wall"] is not None:
        parts.append(f"جدار البوت {lv['put_wall']:g} ({pct(lv['put_wall'])})")
    if lv["flip"] is not None:
        parts.append(f"انقلاب {lv['flip']:.2f} ({'السعر فوقه' if spot > lv['flip'] else 'السعر تحته'})")
    return "🧲 " + " | ".join(parts)


def frihi_scan(symbols, monday):
    """يرجع ([(الرمز، التفاصيل)]، كم سهم فيه شمعة الاثنين)."""
    hits, ready = [], 0
    for t, df in download_batches(symbols, 100, period="3mo", interval="1d", prepost=False):
        try:
            d = _daily_by_date(df)
            if monday in d.index:
                ready += 1
            r = frihi_check(d, monday)
            if r:
                hits.append((t, r))
        except Exception as e:
            log(f"قائمة الاثنين: {t}: {e}")
    free_memory()
    return hits, ready


def frihi_send(monday, hits, prefix=""):
    hits = sorted(hits, key=lambda x: -x[1]["depth"])
    total = len(hits)
    hits = hits[:FRIHI_PER_MSG * FRIHI_MAX_MSGS]                # أقصى 7 رسايل × 10 أسهم
    if FRIHI_GAMMA:
        for t, r in hits:
            try:
                r["gamma"] = _frihi_gamma(t, r["close"])
            except Exception as e:
                log(f"قائمة الاثنين: القاما: {t}: {e}")
    fri = hits[0][1]["fri"] if hits else None
    head = (f"{prefix}📋 قائمة الاثنين {monday:%Y-%m-%d} — سحب قمة الجمعة{f' ({fri:%m-%d})' if fri else ''}\n"
            "الشمعة اليومية (9:30-4 نيويورك) طلع ذيلها فوق قمة الجمعة وقفلت تحتها"
            f"\nالأسهم: قيمتها {FRIHI_MIN_MARKET_CAP / 1e9:g} مليار وفوق وسعرها فوق {FRIHI_MIN_PRICE}$"
            + (" (الافتتاح كمان تحتها)" if FRIHI_WICK_ONLY else "")
            + f"\n🔴 بوت (الهدف قاع الجمعة، الوقف فوق الذيل) | العدد: {len(hits)}"
            + ("\n🧲 القاما: جدار الكول = مقاومة | جدار البوت = دعم | صافي 🟢 حركة أهدى، 🔴 أقوى وأسرع"
               if FRIHI_GAMMA else ""))
    if total > len(hits):
        head += f"\n(طلع {total} سهم — هذي أعمق {len(hits)} سحب)"
    lines = [_frihi_line(i, t, r) for i, (t, r) in enumerate(hits, 1)]
    groups = [lines[i:i + FRIHI_PER_MSG] for i in range(0, len(lines), FRIHI_PER_MSG)] or [["ما فيه ولا سهم هالأسبوع"]]
    for i, g in enumerate(groups, 1):
        body = FRIHI_SEP.join(g)
        txt = (head + FRIHI_SEP + body) if i == 1 else body
        send_telegram(txt + (f"\n\n({i}/{len(groups)})" if len(groups) > 1 else ""), kind="sweep")
        time.sleep(1)
    log(f"[{datetime.now():%H:%M}] قائمة الاثنين ({monday}): {len(hits)} من {total} سهم")


_frihi_running = threading.Event()
_frihi_last_try = [0.0]


def _frihi_done():
    try:
        with open(FRIHI_STATE, encoding="utf-8") as f:
            return f.read().strip()
    except FileNotFoundError:
        return ""


def frihi_maybe_start():
    """كل اثنين بعد الإغلاق (بخيط لحاله عشان ما يوقف باقي الأقسام). مرة وحدة لكل اثنين."""
    if not ENABLE_FRIHI or _frihi_running.is_set():
        return
    now = pd.Timestamp.now(tz=NY)
    if now.weekday() != 0 or not (FRIHI_SCAN_AFTER_NY <= (now.hour, now.minute) < FRIHI_SCAN_UNTIL_NY):
        return
    monday = now.date()
    if _frihi_done() == str(monday) or time.time() - _frihi_last_try[0] < FRIHI_RETRY_MIN * 60:
        return
    _frihi_last_try[0] = time.time()
    _frihi_running.set()

    def run():
        try:
            symbols = frihi_universe()
            hits, ready = frihi_scan(symbols, monday)
            if ready < max(1, len(symbols) // 2):       # ياهو للحين ما حدّث شمعة الاثنين (أو عطلة)
                log(f"قائمة الاثنين: شمعة الاثنين ناقصة ({ready} من {len(symbols)}) - أعيد بعد {FRIHI_RETRY_MIN} دقايق")
                return
            frihi_send(monday, hits)
            with open(FRIHI_STATE, "w", encoding="utf-8") as f:
                f.write(str(monday))
        except Exception as e:
            log(f"قائمة الاثنين: خطأ - {e}")
        finally:
            _frihi_running.clear()

    threading.Thread(target=run, daemon=True, name="frihi").start()


def frihi_last_monday(now=None):
    """آخر اثنين شمعته مقفلة (للتجربة)."""
    now = now or pd.Timestamp.now(tz=NY)
    d = now.date()
    if now.weekday() == 0 and (now.hour, now.minute) < (16, 15):
        d -= timedelta(days=7)
    return d - timedelta(days=d.weekday())


def frihi_self_test():
    """python short_bot.py --frihitest — يجرب (16) بدون نت."""
    days = pd.to_datetime(["2026-11-12", "2026-11-13", "2026-11-16"])
    mk = lambda rows: pd.DataFrame(rows, columns=OHLC, index=days)
    mon = datetime(2026, 11, 16).date()
    r = frihi_check(mk([(10, 11, 9, 10), (100, 105, 98, 102), (103, 106, 101, 104)]), mon)
    assert r and r["fh"] == 105 and r["fl"] == 98 and r["close"] == 104, r
    assert frihi_check(mk([(10, 11, 9, 10), (100, 105, 98, 102), (103, 107, 101, 105.5)]), mon) is None  # قفل فوق
    assert frihi_check(mk([(10, 11, 9, 10), (100, 105, 98, 102), (103, 104.9, 101, 104)]), mon) is None  # ما سحب
    assert frihi_check(mk([(10, 11, 9, 10), (100, 105, 98, 102), (103, 106, 101, 104)]),
                       datetime(2026, 11, 13).date()) is None                                   # مو الاثنين
    print("✅ (16) سحب قمة الجمعة 105 (طلع 106) وقفل تحتها 104 = بالقائمة | قفل فوقها أو ما سحب = لا")
    print(_frihi_line(1, "TEST", r))


# ================== (1) الإنفيرجن IFVG - فريم ساعة و4 ساعات ==================
def check_ifvg(c):
    """آخر 4 شموع مقفلة بالاتجاهين. يرجع تفاصيل النموذج لو تحقق، وإلا None.
    لون الشموع ما يهم - المهم الجاب بين ذيل الأولى والثالثة، والثانية تغطي الجاب كامل،
    والرابعة تقفل وراه."""
    if len(c) < 4:
        return None
    c1, c2, c3, c4 = (c.iloc[i] for i in (-4, -3, -2, -1))
    info = {"price": float(c4["Close"]), "open": float(c4["Open"]), "candle_time": c.index[-1],
            "end": c4["end"] if "end" in c else c.index[-1], "candles": c.iloc[-4:]}
    # 🟢 صعودي: قاع الأولى فوق قمة الثالثة، والرابعة تقفل فوق أعلى الجاب
    if c1["Low"] > c3["High"]:
        bottom, top = float(c3["High"]), float(c1["Low"])
        covered = c2["High"] >= top and c2["Low"] <= bottom
        if (covered or not IFVG_REQUIRE_MIDDLE_COVER) and c4["Close"] > top:
            return {"side": "bull", "gap_bottom": bottom, "gap_top": top, **info}
    # 🔴 هبوطي: قمة الأولى تحت قاع الثالثة، والرابعة تقفل تحت أسفل الجاب
    if c1["High"] < c3["Low"]:
        bottom, top = float(c1["High"]), float(c3["Low"])
        covered = c2["High"] >= top and c2["Low"] <= bottom
        if (covered or not IFVG_REQUIRE_MIDDLE_COVER) and c4["Close"] < bottom:
            return {"side": "bear", "gap_bottom": bottom, "gap_top": top, **info}
    return None


def _ifvg_message(t, res, frame):
    lo, hi, px = (round(float(res[k]), 2) for k in ("gap_bottom", "gap_top", "price"))
    if res["side"] == "bull":
        head, line = f"🟢 Inversion Gap - {frame}", f"الشمعة قفلت فوق أعلى الـ IFVG ({hi})"
    else:
        head, line = f"🔴 Inversion Gap - {frame}", f"الشمعة قفلت تحت أسفل الـ IFVG ({lo})"
    closed_at = pd.Timestamp(res["end"]).tz_convert(LOCAL_TZ)
    msg = (f"{head}\n"
           f"السهم: ${t}\n"
           f"IFVG: {lo} ← {hi}  (حجمه {hi - lo:.2f}$)\n"
           f"{line}\n"
           f"سعر الإغلاق: {px}\n"
           f"وقت الإغلاق: {closed_at:%H:%M} (توقيتك)")
    cs = res.get("candles")
    if IFVG_SHOW_CANDLES and cs is not None:
        rows = []
        for k, (ts, r) in enumerate(cs.iterrows(), 1):
            lt = pd.Timestamp(ts).tz_convert(LOCAL_TZ)
            col = "🟢" if r["Close"] > r["Open"] else "🔴"
            rows.append(f"{k}) {lt:%m/%d %H:%M} {col} أعلى {r['High']:.2f} | أقل {r['Low']:.2f}")
        msg += "\nالشموع (بتوقيتك):\n" + "\n".join(rows)
    return msg


def ifvg_scan_due(now, last_run):
    """بعد إغلاق كل ساعة بدقيقة (وإعادة بعد 5 و12 دقيقة). يرجع وقت الجولة لو جا وقتها."""
    boundary = now.floor("h")
    for off in sorted(GAP_SCAN_AFTER_CLOSE_MIN, reverse=True):
        slot = boundary + pd.Timedelta(minutes=off)
        if now >= slot:
            return slot if (last_run is None or last_run < slot) else None
    return None


def scan_ifvg(symbols, sent, now=None):
    """(1) IFVG فريم ساعة و4 ساعات على الجلسة الممتدة (بدون الليلي)."""
    now = now or pd.Timestamp.now(tz=NY)
    frames = [(ENABLE_IFVG_4H, 240, "ifvg4h", "فريم 4 ساعات", IFVG_4H_MIN_SIZE),
              (ENABLE_IFVG_1H, 60, "ifvg1h", "فريم ساعة", IFVG_1H_MIN_SIZE)]
    frames = [f for f in frames if f[0]]
    if not frames:
        return
    hits = 0
    for t, df in download_batches(symbols, 100, period="7d", interval=f"{GAP_BASE_MIN}m", prepost=True):
        try:
            df = to_ny(df)[OHLC]
            if df.empty or float(df["Close"].iloc[-1]) < IFVG_MIN_PRICE:
                continue
            last_bar = df.index.max()
            for _, minutes, tag, label, min_size in frames:
                res = check_ifvg(only_closed(to_frame(df, minutes, overnight=False), last_bar, now))
                if not res or round(res["gap_top"] - res["gap_bottom"], 2) < min_size:
                    continue
                if (now - pd.Timestamp(res["end"])).total_seconds() / 60 > IFVG_MAX_ALERT_DELAY_MIN:
                    continue                    # شمعة قديمة، مو إغلاق جديد
                key = f"{t}-{tag}-{res['side']}-{res['candle_time']}"
                if key in sent:
                    continue
                sent.add(key)
                _append_line(GAP_SENT_FILE, key)
                hits += 1
                msg = _ifvg_message(t, res, label)
                if IFVG_GAMMA:
                    msg = with_gamma(msg, t, res["price"])
                send_telegram(msg, kind="gap", sym=t)
        except Exception as e:
            log(f"الإنفيرجن: {t}: خطأ - {e}")
    free_memory()
    log(f"[{datetime.now():%H:%M}] الإنفيرجن (ساعة + 4 ساعات): خلص الفحص - {hits} تنبيه جديد")


def ifvg_self_test():
    """python short_bot.py --ifvgtest — يجرب النموذج على شموع وهمية بدون نت."""
    # (فتح، أعلى، أقل، إغلاق) لكل شمعة 4 ساعات (نفس مثال NVDA في gap_scanner)
    times = ("2026-09-25 08:00", "2026-09-25 12:00", "2026-09-25 16:00", "2026-09-28 04:00")
    prices = [(225.00, 225.40, 224.87, 224.95),   # الأولى - قاعها 224.87
              (225.05, 225.80, 223.75, 223.80),   # الثانية تغطي الجاب
              (223.80, 224.33, 223.00, 223.10),   # الثالثة - قمتها 224.33
              (223.50, 228.30, 222.90, 228.08)]   # الرابعة - تقفل فوق 224.87
    rows = []
    for s, (o, h, l, c) in zip(times, prices):
        s = pd.Timestamp(s, tz=NY)
        path = [o + (c - o) * k / 15 for k in range(16)]
        for k in range(16):
            op = path[k - 1] if k else o
            rows.append((s + pd.Timedelta(minutes=15 * k), op,
                         h if k == 6 else max(op, path[k]), l if k == 10 else min(op, path[k]), path[k]))
    df = pd.DataFrame(rows, columns=["t"] + OHLC).set_index("t")
    for label, now, want in (("قبل إغلاق الرابعة", "2026-09-28 07:59", False),
                             ("بعد الإغلاق بدقيقة", "2026-09-28 08:01", True)):
        now = pd.Timestamp(now, tz=NY)
        part = df[df.index <= now - pd.Timedelta(minutes=15)]
        c = only_closed(to_frame(part, 240, overnight=False), part.index.max(), now)
        res = check_ifvg(c)
        assert bool(res) == want, (label, res)
        print(f"✅ {label}: " + ("تنبيه صعودي" if res else "ما فيه تنبيه"))
        if res:
            assert res["side"] == "bull" and res["gap_top"] == 224.87 and res["gap_bottom"] == 224.33
            print(_ifvg_message("NVDA", res, "فريم 4 ساعات"))
    # هبوطي: نفس الأرقام مقلوبة
    idx = pd.date_range("2026-10-13 04:00", periods=4, freq="4h", tz=NY)
    bear = pd.DataFrame({"Open": [100, 100.2, 101.3, 101.5], "High": [100.5, 101.6, 102, 101.8],
                         "Low": [99.8, 100.1, 101.1, 99.5], "Close": [100.2, 101.4, 101.6, 99.9]}, index=idx)
    bear["end"] = bear.index + pd.Timedelta(hours=4)
    r = check_ifvg(bear)
    assert r and r["side"] == "bear" and r["gap_bottom"] == 100.5 and r["gap_top"] == 101.1, r
    print("✅ هبوطي: الرابعة قفلت تحت قمة الأولى (100.5)")
    nocov = bear.copy(); nocov.iloc[1, nocov.columns.get_loc("High")] = 100.9
    assert check_ifvg(nocov) is None
    print("✅ الثانية ما غطت الجاب = ما فيه تنبيه")
    c4 = to_frame(pd.DataFrame({"Open": 1.0, "High": 1.0, "Low": 1.0, "Close": 1.0},
                               index=pd.date_range("2026-10-13 00:00", "2026-10-13 23:45",
                                                   freq="15min", tz=NY)), 240, overnight=False)
    assert [f"{x:%H}" for x in c4.index] == ["04", "08", "12", "16"]
    c1 = to_frame(pd.DataFrame({"Open": 1.0, "High": 1.0, "Low": 1.0, "Close": 1.0},
                               index=pd.date_range("2026-10-13 00:00", "2026-10-13 23:45",
                                                   freq="15min", tz=NY)), 60, overnight=False)
    assert f"{c1.index[0]:%H}" == "04" and f"{c1.index[-1]:%H}" == "19" and len(c1) == 16
    print("✅ شموع 4 ساعات 4-8-12-4 وشموع الساعة من 4 الفجر لين 8 بالليل (بدون الليلي)")
    assert ifvg_scan_due(pd.Timestamp("2026-10-13 10:00:30", tz=NY), None) is None
    s1 = ifvg_scan_due(pd.Timestamp("2026-10-13 10:01:10", tz=NY), None)
    assert s1 is not None and ifvg_scan_due(pd.Timestamp("2026-10-13 10:03", tz=NY), s1) is None
    assert ifvg_scan_due(pd.Timestamp("2026-10-13 10:05", tz=NY), s1) is not None
    print("✅ وقت الفحص: بعد الساعة بدقيقة، ويعيد بعد 5 و12 دقيقة")
    print("IFVG TEST OK")


# ================== (12) سحب السيولة الأسبوعي (فريم 4 ساعات) + العقد ==================
def wkopt_in_range(price):
    return ENABLE_WKOPT and WKOPT_MIN_PRICE <= float(price) <= WKOPT_MAX_PRICE


def wkopt_pick_option(t, spot, put):
    """كول (سحب دعم) أو بوت (سحب مقاومة): أكثر من 10 أيام، حجم فوق 500، عقود مفتوحة فوق 1000،
    دلتا فوق 0.12. يختار أقرب انتهاء فيه عقد بالشروط، وفيه الأرخص (أقل دلتا فوق الحد).
    يرجع (العقد، الحجم، العقود المفتوحة) أو None."""
    today = pd.Timestamp.now(tz=NY).date()
    d1 = today + timedelta(days=WKOPT_OPT_MIN_DTE + 1)        # أكثر من 10 أيام
    d2 = today + timedelta(days=WKOPT_OPT_MAX_DTE)
    ok = []
    for x in _pdr1h_option_rows(t, put, spot, d1, d2):
        exp, k, delta, bid, ask, sym, iv, gamma, vol, src = x
        if delta is None or abs(delta) <= WKOPT_OPT_MIN_DELTA or not ask:
            continue
        if (vol or 0) <= WKOPT_OPT_MIN_VOLUME:
            continue
        if (exp - today).days <= WKOPT_OPT_MIN_DTE:
            continue
        ok.append(x)
    for exp in sorted({x[0] for x in ok}):                     # أقرب انتهاء أول
        for x in sorted((x for x in ok if x[0] == exp), key=lambda x: abs(x[2])):
            oi = _opt_open_interest(t, x) or 0
            if oi > WKOPT_OPT_MIN_OI:
                return x, x[8], oi
    return None


def wkopt_message(t, side, lvl, lvl_day, r, opt):
    put = side == "high"
    kind = "بوت" if put else "كول"
    head = "🔴 بوت — سحب سيولة مقاومة أسبوعية" if put else "🟢 كول — سحب سيولة دعم أسبوعي"
    lines = [head, _pwl_message(t, side, lvl, lvl_day, r, frame="فريم 4 ساعات", trade=True), ""]
    if opt:
        c, vol, oi = opt
        exp, k, delta, bid, ask, sym, iv = c[:7]
        days = (exp - pd.Timestamp.now(tz=NY).date()).days
        mid = (bid + ask) / 2 if bid else ask
        lines += [f"📄 العقد: {t} {kind} {k:g} — انتهاء {exp:%Y-%m-%d} ({days} يوم)",
                  f"السعر الحين: {mid:.2f}$ (العقد كامل {mid * 100:,.0f}$) | بيد {bid or 0:.2f} / أسك {ask:.2f}",
                  f"الدلتا: {delta:.4f}" + (f" | IV: {iv * 100:.0f}%" if iv else ""),
                  f"حجم التداول: {int(vol):,} | العقود المفتوحة: {int(oi):,}"]
    else:
        lines.append(f"📄 العقد: ما لقيت {kind} بالشروط")
    lines.append(f"(شروط العقد: أكثر من {WKOPT_OPT_MIN_DTE} أيام، حجم فوق {WKOPT_OPT_MIN_VOLUME}، "
                 f"عقود مفتوحة فوق {WKOPT_OPT_MIN_OI:,}، دلتا فوق {WKOPT_OPT_MIN_DELTA:.4f})")
    lines += ["", "⚠️ محتوى تعليمي — تداول وهمي، ليست توصية للشراء."]
    return "\n".join(lines)


WKOPT_TEST_ID = "1"   # رسالة تجريبية مرة وحدة بعد الرفع — غيّر الرقم لو تبي وحدة ثانية


def wkopt_send_test_once():
    """يرسل تنبيه تجريبي للقسم (12) مرة وحدة (يتذكرها في /data عشان ما تتكرر مع كل تشغيل)."""
    if not ENABLE_WKOPT:
        return
    marker = os.path.join(os.environ.get("RAILWAY_VOLUME_MOUNT_PATH", "."), "wkopt_test_sent.txt")
    try:
        with open(marker, encoding="utf-8") as f:
            if f.read().strip() == WKOPT_TEST_ID:
                return
    except Exception:
        pass
    now = pd.Timestamp.now(tz=NY)
    lvl_day = (now - pd.Timedelta(days=6)).date()
    exp = (now + pd.Timedelta(days=12)).date()
    r_low = {"open": 181.2, "high": 182.6, "low": 178.9, "close": 181.8, "depth": 0.72,
             "start": now.floor("h"), "end": now, "closes_beyond": 0, "first_touch": True}
    call = ((exp, 185.0, 0.3120, 2.35, 2.45, "TEST", 0.36, 0.03, 1840, "test"), 1840, 6250)
    r_high = {"open": 247.0, "high": 251.9, "low": 246.1, "close": 247.6, "depth": 0.85,
              "start": now.floor("h"), "end": now, "closes_beyond": 0, "first_touch": True}
    put = ((exp, 245.0, -0.2870, 3.10, 3.25, "TEST", 0.41, 0.03, 960, "test"), 960, 3400)
    note = "🧪 رسالة تجريبية - هذا مو تنبيه حقيقي (السهم والأرقام وهمية)\n\n"
    send_telegram(note + wkopt_message("TEST", "low", 180.20, lvl_day, r_low, call), kind="sweep")
    time.sleep(1)
    send_telegram(note + wkopt_message("TEST", "high", 249.80, lvl_day, r_high, put)
                  + "\n\nلو وصلتك الرسالتين، تنبيهات القسم الحقيقية بتوصل لنفس المكان.", kind="sweep")
    try:
        with open(marker, "w", encoding="utf-8") as f:
            f.write(WKOPT_TEST_ID)
    except Exception as e:
        log(f"سحب أسبوعي + عقد: ما قدرت أحفظ علامة الرسالة التجريبية: {e}")


def wkopt_self_test():
    """python short_bot.py --wkopttest — يجرب اختيار العقد والرسالة بدون نت."""
    global _pdr1h_option_rows, _opt_open_interest
    today = pd.Timestamp.now(tz=NY).date()
    e9, e12, e19 = (today + timedelta(days=d) for d in (9, 12, 19))
    fake_rows = [   # (انتهاء، سترايك، دلتا، bid، ask، رمز، IV، جاما، حجم، مصدر)
        (e9, 200, -0.30, 2.0, 2.1, "A", 0.4, 0.02, 5000, "t"),    # 9 أيام = يترفض
        (e12, 190, -0.10, 0.5, 0.6, "B", 0.4, 0.02, 5000, "t"),   # دلتا 0.10 = يترفض
        (e12, 195, -0.18, 1.0, 1.1, "C", 0.4, 0.02, 400, "t"),    # حجم 400 = يترفض
        (e12, 197, -0.22, 1.5, 1.6, "D", 0.4, 0.02, 900, "t"),    # عقود مفتوحة 800 = يترفض
        (e12, 198, -0.27, 1.9, 2.0, "E", 0.4, 0.02, 1200, "t"),   # ✅
        (e19, 195, -0.20, 2.2, 2.4, "F", 0.4, 0.02, 3000, "t"),   # انتهاء أبعد
    ]
    oi = {"A": 9000, "B": 9000, "C": 9000, "D": 800, "E": 1500, "F": 9000}
    saved = (_pdr1h_option_rows, _opt_open_interest)
    _pdr1h_option_rows = lambda t, put, spot, d1, d2: [x for x in fake_rows if d1 <= x[0] <= d2]
    _opt_open_interest = lambda t, x: oi[x[5]]
    try:
        got = wkopt_pick_option("TEST", 200, True)
        assert got and got[0][5] == "E" and got[2] == 1500, got
        print("✅ العقد: أكثر من 10 أيام + حجم فوق 500 + مفتوحة فوق 1000 + دلتا فوق 0.12 → E")
        assert wkopt_in_range(100) and wkopt_in_range(350) and not wkopt_in_range(351) and not wkopt_in_range(99)
        print("✅ نطاق السعر 100$-350$")
        r = {"open": 201.0, "high": 203.5, "low": 199.8, "close": 200.4, "depth": 0.9,
             "start": pd.Timestamp.now(tz=NY).floor("h"), "end": pd.Timestamp.now(tz=NY),
             "closes_beyond": 0, "first_touch": True}
        print()
        print(wkopt_message("TEST", "high", 201.7, today, r, got))
    finally:
        _pdr1h_option_rows, _opt_open_interest = saved


def pw4h_now(symbols, send=False):
    """تجربة حقيقية لفريم 4 ساعات: يطلع كل شموع السحب (دعم ومقاومة) من بداية هالأسبوع
    على قائمة المراقبة، بدون شرط وقت التنبيه وبدون ملف المرسل. send=True يرسلها تيليجرام."""
    now = pd.Timestamp.now(tz=NY)
    wk0 = _week_start(now)                      # بالويكند = الأسبوع اللي خلص (الاثنين اللي راح)
    print(f"تجربة سحب سيولة الأسبوع السابق - 4 ساعات | الأسبوع من {wk0:%Y-%m-%d} | {len(symbols)} رمز")
    found = 0
    for t, df in download_batches(symbols, 100, period="20d", interval=f"{GAP_BASE_MIN}m", prepost=True):
        try:
            df = to_ny(df)[OHLC]
            lv4 = prev_week_ext_levels(df, wk0)
            if not lv4:
                continue
            c4h = only_closed(to_frame(df, 240, overnight=False), df.index.max(), now)
            c4h = c4h[(c4h.index >= wk0) & (c4h.index < wk0 + pd.Timedelta(days=7))]
            for i in range(len(c4h)):
                part = c4h.iloc[:i + 1]
                for side, fn in (("low", check_pwl_1h), ("high", check_pwh_1h)):
                    lvl, lvl_day = lv4[side]
                    r = fn(part, lvl, wk0, wick_only=PW4H_WICK_ONLY)
                    if r:
                        found += 1
                        msg = with_gamma(_pwl_message(t, side, lvl, lvl_day, r, frame="فريم 4 ساعات",
                                                      trade=True), t, r["close"])
                        print(msg + "\n")
                        if send:
                            send_telegram("🧪 تجربة\n" + msg, kind="sweep", sym=t)
        except Exception as e:
            print(f"{t}: خطأ - {e}")
    print(f"المجموع: {found} شمعة سحب")


def pwl_self_test():
    """يجرب (1ك) الدعم والمقاومة على بيانات مصنوعة بدون نت."""
    ny = ZoneInfo(NY)
    # يومي: الأسبوع السابق قاعه 100 يوم الأربعاء، وقمته 106 يوم الجمعة
    days = pd.to_datetime(["2026-10-05", "2026-10-06", "2026-10-07", "2026-10-08", "2026-10-09",
                           "2026-10-12"])
    daily = pd.DataFrame({"Open": [105, 104, 102, 103, 104, 103], "High": [105.5, 105, 104, 105, 106, 107],
                          "Low": [103, 102, 100, 101, 102, 99], "Close": [104, 103, 101, 104, 105, 102]},
                         index=days)
    pw0, wk = datetime(2026, 10, 5).date(), datetime(2026, 10, 12).date()
    lvl, day = prev_week_low(daily, pw0, wk)
    assert lvl == 100 and str(day) == "2026-10-07", (lvl, day)
    hi, hday = prev_week_high(daily, pw0, wk)
    assert hi == 106 and str(hday) == "2026-10-09", (hi, hday)
    print(f"✅ قاع الأسبوع السابق {lvl} ({day}) | قمته {hi} ({hday}) - شموع هالأسبوع ما دخلت")

    wk0 = pd.Timestamp("2026-10-12", tz=ny)
    idx = pd.to_datetime(["2026-10-13 10:00", "2026-10-13 11:00", "2026-10-13 12:00"]).tz_localize(ny)

    def frame(o, h, l, c):
        f = pd.DataFrame({"Open": o, "High": h, "Low": l, "Close": c}, index=idx)
        f["end"] = f.index + pd.Timedelta(hours=1)
        return f

    # ---- الدعم ----
    ok = frame([102, 101, 100.5], [102.5, 101.5, 101.8], [101, 100.2, 99.4], [101.2, 100.6, 101.5])
    r = check_pwl_1h(ok, lvl, wk0)
    assert r and r["first_touch"], r
    print(f"✅ دعم: نزل لـ {r['low']} وقفل {r['close']} فوق {lvl} (أول لمس)")
    bad = ok.copy(); bad.iloc[-1, bad.columns.get_loc("Close")] = 99.8
    assert check_pwl_1h(bad, lvl, wk0) is None
    nos = ok.copy(); nos.iloc[-1, nos.columns.get_loc("Low")] = 100.1
    assert check_pwl_1h(nos, lvl, wk0) is None
    assert check_pwl_1h(ok, lvl, pd.Timestamp("2026-10-19", tz=ny)) is None
    print("✅ دعم: قفل تحته / ما نزل تحته / أسبوع قديم = ما فيه تنبيه")

    # ---- المقاومة ----
    ok = frame([104, 105, 105.5], [104.8, 105.8, 106.7], [103.5, 104.5, 105], [104.9, 105.4, 105.2])
    r = check_pwh_1h(ok, hi, wk0)
    assert r and r["first_touch"], r
    print(f"✅ مقاومة: طلع لـ {r['high']} وقفل {r['close']} تحت {hi} (أول لمس)")
    bad = ok.copy(); bad.iloc[-1, bad.columns.get_loc("Close")] = 106.2
    assert check_pwh_1h(bad, hi, wk0) is None
    nos = ok.copy(); nos.iloc[-1, nos.columns.get_loc("High")] = 105.9
    assert check_pwh_1h(nos, hi, wk0) is None
    assert check_pwh_1h(ok, hi, pd.Timestamp("2026-10-19", tz=ny)) is None
    print("✅ مقاومة: قفل فوقها / ما طلع فوقها / أسبوع قديم = ما فيه تنبيه")

    # ---- 4 ساعات: الذيل بس (الافتتاح والإغلاق بجهة المستوى) ----
    assert check_pwh_1h(ok, hi, wk0, wick_only=True)          # افتتح 105.5 تحت 106 = ذيل بس
    body = ok.copy(); body.iloc[-1, body.columns.get_loc("Open")] = 106.3
    assert check_pwh_1h(body, hi, wk0) and check_pwh_1h(body, hi, wk0, wick_only=True) is None
    sup = frame([102, 101, 100.5], [102.5, 101.5, 101.8], [101, 100.2, 99.4], [101.2, 100.6, 101.5])
    assert check_pwl_1h(sup, lvl, wk0, wick_only=True)
    sbody = sup.copy(); sbody.iloc[-1, sbody.columns.get_loc("Open")] = 99.7
    assert check_pwl_1h(sbody, lvl, wk0) and check_pwl_1h(sbody, lvl, wk0, wick_only=True) is None
    print("✅ 4 ساعات: الجسم دخل تحت الدعم / فوق المقاومة = ما فيه تنبيه، الذيل بس = تنبيه")

    # ---- 4 ساعات بدون الجلسة الليلية ----
    m15 = pd.date_range("2026-10-13 00:00", "2026-10-13 23:45", freq="15min", tz=ny)
    raw = pd.DataFrame({"Open": 100.0, "High": 101.0, "Low": 99.0, "Close": 100.0}, index=m15)
    c4 = to_frame(raw, 240, overnight=False)
    hrs = [f"{x:%H:%M}" for x in c4.index]
    assert hrs == ["04:00", "08:00", "12:00", "16:00"], hrs
    print(f"✅ شموع 4 ساعات بدون الليلي (نيويورك): {', '.join(hrs)}")

    # ---- مستويات الأسبوع السابق: بري + ماركت + أفتر، والليلي ما يدخل ----
    m15w = pd.date_range("2026-10-05 00:00", "2026-10-13 23:45", freq="15min", tz=ny)
    w = pd.DataFrame({"Open": 100.0, "High": 101.0, "Low": 99.0, "Close": 100.0}, index=m15w)
    w.loc[pd.Timestamp("2026-10-06 05:00", tz=ny), ["High", "Low"]] = [101.5, 97.0]   # بري = يدخل
    w.loc[pd.Timestamp("2026-10-07 18:00", tz=ny), ["High", "Low"]] = [104.0, 99.5]   # أفتر = يدخل
    w.loc[pd.Timestamp("2026-10-08 22:00", tz=ny), ["High", "Low"]] = [110.0, 90.0]   # ليلي = ما يدخل
    w.loc[pd.Timestamp("2026-10-13 10:00", tz=ny), ["High", "Low"]] = [120.0, 80.0]   # هالأسبوع = ما يدخل
    ev = prev_week_ext_levels(w, wk0)
    assert ev["low"] == (97.0, datetime(2026, 10, 6).date()), ev
    assert ev["high"] == (104.0, datetime(2026, 10, 7).date()), ev
    print(f"✅ الأسبوع السابق (بري + أفتر بدون الليلي): قاع {ev['low'][0]} | قمة {ev['high'][0]}")

    # ---- (1ي) اليوم السابق - فريم ساعة: الاثنين يقرا الجمعة، والليلي ما يدخل ----
    m15d = pd.date_range("2026-11-13 00:00", "2026-11-16 23:45", freq="15min", tz=ny)
    d = pd.DataFrame({"Open": 100.0, "High": 100.5, "Low": 99.5, "Close": 100.0}, index=m15d)
    d.loc[pd.Timestamp("2026-11-13 06:00", tz=ny), "Low"] = 98.0      # بري الجمعة = يدخل
    d.loc[pd.Timestamp("2026-11-13 17:00", tz=ny), "High"] = 102.0    # أفتر الجمعة = يدخل
    d.loc[pd.Timestamp("2026-11-13 21:00", tz=ny), "Low"] = 90.0      # ليلي = ما يدخل
    pdl = prev_day_ext_levels(d, datetime(2026, 11, 16).date())
    assert pdl["low"] == (98.0, datetime(2026, 11, 13).date()) and pdl["high"][0] == 102.0, pdl
    print(f"✅ اليوم السابق (الاثنين ← الجمعة، بدون الليلي): قاع {pdl['low'][0]} | قمة {pdl['high'][0]}")
    # شمعة ساعة 10:00 الاثنين: افتتاح 98.6، ذيل 97.6، إغلاق 98.8 = سحب دعم بالذيل بس
    mon = d[d.index.date == datetime(2026, 11, 16).date()].copy()
    mon[OHLC] = 99.0
    for ts, o, h, l, c in (("10:00", 98.6, 98.7, 98.5, 98.6), ("10:15", 98.6, 98.7, 97.6, 98.2),
                           ("10:30", 98.2, 98.5, 98.1, 98.4), ("10:45", 98.4, 98.9, 98.3, 98.8)):
        mon.loc[pd.Timestamp(f"2026-11-16 {ts}", tz=ny), OHLC] = [o, h, l, c]
    c1 = to_frame(mon[mon.index < pd.Timestamp("2026-11-16 11:00", tz=ny)], 60, overnight=False)
    day0 = pd.Timestamp("2026-11-16", tz=ny)
    r1 = check_pwl_1h(c1, 98.0, day0, wick_only=True)
    assert r1 and r1["low"] == 97.6 and r1["close"] == 98.8, r1
    body = c1.copy(); body.iloc[-1, body.columns.get_loc("Open")] = 97.9
    assert check_pwl_1h(body, 98.0, day0, wick_only=True) is None
    shut = c1.copy(); shut.iloc[-1, shut.columns.get_loc("Close")] = 97.9
    assert check_pwl_1h(shut, 98.0, day0, wick_only=True) is None
    print("✅ اليوم السابق ساعة: ذيل بس = تنبيه | افتتح أو قفل تحت الدعم = ما فيه تنبيه")
    print()
    print(_pwl_message("TEST", "low", 98.0, pdl["low"][1], r1, frame="فريم ساعة", trade=True,
                       period="اليوم السابق", scope="اليوم"))
    print()
    print(_pwl_message("TEST", "high", hi, hday, r))


# ================== العقود: الدلتا والسعر واختيار العقد (يستخدمها سحب الجمعة/الاثنين) ==================


def _bs_delta(spot, strike, years, iv, put):
    """دلتا بلاك شولز (لو المصدر ما أعطى الدلتا)."""
    if not (spot and strike and years > 0 and iv and iv > 0.01):
        return None
    d1 = (math.log(spot / strike) + (PDR_OPT_RATE + iv * iv / 2) * years) / (iv * math.sqrt(years))
    n = 0.5 * (1 + math.erf(d1 / math.sqrt(2)))
    return n - 1 if put else n


def _bs_price(spot, strike, years, iv, put):
    """سعر بلاك شولز للعقد."""
    if not (spot and strike and years > 0 and iv and iv > 0.01):
        return None
    sq = iv * math.sqrt(years)
    d1 = (math.log(spot / strike) + (PDR_OPT_RATE + iv * iv / 2) * years) / sq
    d2 = d1 - sq
    N = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
    disc = strike * math.exp(-PDR_OPT_RATE * years)
    return disc * N(-d2) - spot * N(-d1) if put else spot * N(d1) - disc * N(d2)


def _opt_years(exp):
    end = pd.Timestamp(exp).tz_localize(NY) + pd.Timedelta(hours=16)
    return max((end - pd.Timestamp.now(tz=NY)).total_seconds(), 60) / (365 * 24 * 3600)


def _pdr1h_option_rows(t, put, spot, d1, d2):
    """كل العقود بين التاريخين: (انتهاء، سترايك، دلتا، bid، ask، رمز، IV، جاما، حجم التداول، المصدر)."""
    import re
    rows = []
    if ALPACA_KEY and ALPACA_SECRET:
        try:
            token = None
            for _ in range(10):
                p = {"feed": "indicative", "type": "put" if put else "call", "limit": 1000,
                     "expiration_date_gte": d1.isoformat(), "expiration_date_lte": d2.isoformat()}
                if token:
                    p["page_token"] = token
                _alpaca_wait()
                js = _alpaca_data_get(f"/v1beta1/options/snapshots/{t}", p)
                for sym, sn in (js.get("snapshots") or {}).items():
                    m = re.match(r"^(.+?)(\d{6})([CP])(\d{8})$", sym)
                    if not m:
                        continue
                    exp = datetime.strptime(m.group(2), "%y%m%d").date()
                    k = int(m.group(4)) / 1000
                    q, g = sn.get("latestQuote") or {}, sn.get("greeks") or {}
                    iv = sn.get("impliedVolatility")
                    delta = g.get("delta")
                    if delta is None:
                        delta = _bs_delta(spot, k, _opt_years(exp), iv, put)
                    vol = (sn.get("dailyBar") or {}).get("v") or 0
                    rows.append((exp, k, delta, q.get("bp"), q.get("ap"), sym, iv, g.get("gamma"), vol, "Alpaca"))
                token = js.get("next_page_token")
                if not token:
                    break
        except Exception as e:
            log(f"عقد الساعة: {t}: Alpaca: {e}")
    if not rows:
        try:
            import yfinance as yf
            with _YF_LOCK:
                tk = yf.Ticker(t)
                exps = [e for e in (tk.options or []) if d1 <= pd.Timestamp(e).date() <= d2]
            for e in sorted(exps)[:4]:
                with _YF_LOCK:
                    ch = tk.option_chain(e)
                df = ch.puts if put else ch.calls
                exp = pd.Timestamp(e).date()
                yrs = _opt_years(exp)
                for x in df.itertuples():
                    iv = float(x.impliedVolatility or 0)
                    vol = 0 if pd.isna(x.volume) else int(x.volume)
                    _OI_CACHE[x.contractSymbol] = 0 if pd.isna(x.openInterest) else int(x.openInterest)
                    rows.append((exp, float(x.strike), _bs_delta(spot, float(x.strike), yrs, iv, put),
                                 float(x.bid or 0), float(x.ask or 0), x.contractSymbol, iv, None, vol,
                                 "Yahoo (دلتا محسوبة)"))
        except Exception as e:
            log(f"عقد الساعة: {t}: Yahoo: {e}")
    return rows


_OI_CACHE = {}


def _opt_open_interest(t, x):
    """العقود المفتوحة للعقد. ألباكا ما يعطيها بالسناب شوت، فنجيبها من ياهو (سلسلة الانتهاء مرة وحدة)."""
    sym = x[5]
    if sym in _OI_CACHE:
        return _OI_CACHE[sym]
    try:
        import yfinance as yf
        with _YF_LOCK:
            ch = yf.Ticker(t).option_chain(x[0].isoformat())
        for df in (ch.calls, ch.puts):
            for y in df.itertuples():
                _OI_CACHE[y.contractSymbol] = 0 if pd.isna(y.openInterest) else int(y.openInterest)
    except Exception as e:
        log(f"العقود المفتوحة: {t} {x[0]}: {e}")
    if len(_OI_CACHE) > 50000:
        _OI_CACHE.clear()
    return _OI_CACHE.setdefault(sym, None)


# ================== تمركز القاما (يستخدمه سحب السيولة والإنفيرجن) ==================
def _bs_gamma(spot, strike, years, iv):
    """قاما بلاك شولز (نفسها للكول والبوت)."""
    if not (spot and strike and years > 0 and iv and iv > 0.01):
        return 0.0
    sq = iv * math.sqrt(years)
    d1 = (math.log(spot / strike) + (PDR_OPT_RATE + iv * iv / 2) * years) / sq
    return math.exp(-d1 * d1 / 2) / math.sqrt(2 * math.pi) / (spot * sq)


GAMMA_CACHE_MIN = 30             # سلسلة العقود لكل سهم تتخزن كذا دقيقة (الإنفيرجن ينبه كثير، فما نعيد التحميل كل مرة)
_GAMMA_CACHE = {}                # الرمز -> (وقت التحميل، [(سترايك، انتهاء، IV، مفتوحة، كول؟)]، الانتهاءات)


def _gamma_chain(t):
    """سلسلة عقود ياهو لأقرب الانتهاءات (محفوظة GAMMA_CACHE_MIN دقيقة)."""
    hit = _GAMMA_CACHE.get(t)
    if hit and time.time() - hit[0] < GAMMA_CACHE_MIN * 60:
        return hit[1], hit[2]
    import yfinance as yf
    today = pd.Timestamp.now(tz=NY).date()
    last = today + timedelta(days=GAMMA_MAX_DTE)
    with _YF_LOCK:
        tk = yf.Ticker(GAMMA_CHAIN_ALIAS.get(t, t))
        exps = [e for e in (tk.options or []) if today <= pd.Timestamp(e).date() <= last]
    exps = sorted(exps)[:GAMMA_MAX_EXPS]
    raw = []                     # (سترايك، انتهاء، IV، مفتوحة، كول؟، فوليوم) - IV ممكن تكون صفر
    for e in exps:
        with _YF_LOCK:
            ch = tk.option_chain(e)
        exp = pd.Timestamp(e).date()
        for df, is_call in ((ch.calls, True), (ch.puts, False)):
            for x in df.itertuples():
                oi = 0 if pd.isna(x.openInterest) else int(x.openInterest)
                iv = 0 if pd.isna(x.impliedVolatility) else float(x.impliedVolatility)
                if oi > 0:
                    vol = 0 if pd.isna(x.volume) else int(x.volume)
                    raw.append((float(x.strike), exp, iv, oi, is_call, vol))
    # ياهو قبل الافتتاح وبالويكند يرجع IV قريب من الصفر (ما فيه bid/ask)، فبدال ما تنشال العقود:
    # نستخدم وسيط IV الصالح لنفس الانتهاء، وإلا وسيط الكل، وإلا التذبذب التاريخي للسهم (30 يوم)
    good = [r for r in raw if r[2] > 0.01]
    fallback = {}
    if len(good) < len(raw):
        for e in {r[1] for r in raw}:
            ivs = sorted(r[2] for r in good if r[1] == e)
            if ivs:
                fallback[e] = ivs[len(ivs) // 2]
        all_ivs = sorted(r[2] for r in good)
        hv = all_ivs[len(all_ivs) // 2] if all_ivs else None
        if hv is None:
            try:
                with _YF_LOCK:
                    h = tk.history(period="3mo", interval="1d")["Close"].dropna()
                r = (h / h.shift(1)).apply(math.log).dropna().tail(30)
                hv = float(r.std() * math.sqrt(252)) if len(r) > 5 else None
            except Exception:
                hv = None
        for e in {r[1] for r in raw}:
            fallback.setdefault(e, hv)
    chain = []
    for k, e, iv, oi, c, v in raw:
        if iv <= 0.01:
            iv = fallback.get(e) or 0
        if iv > 0.01:
            chain.append((k, e, iv, oi, c, v))
    if len(_GAMMA_CACHE) > 500:
        _GAMMA_CACHE.clear()
    _GAMMA_CACHE[t] = (time.time(), chain, exps)
    return chain, exps


def _gamma_rows(t, spot):
    """[(سترايك، سنوات، IV، العقود المفتوحة، كول؟، فوليوم)] داخل ±GAMMA_RANGE_PCT% من السعر، والانتهاءات المستخدمة."""
    chain, exps = _gamma_chain(t)
    lo, hi = spot * (1 - GAMMA_RANGE_PCT / 100), spot * (1 + GAMMA_RANGE_PCT / 100)
    yrs = {e: _opt_years(e) for e in {x[1] for x in chain}}
    rows = [(k, yrs[e], iv, oi, c, v) for k, e, iv, oi, c, v in chain if lo <= k <= hi]
    return rows, exps


def _gex_at(rows, s):
    """صافي القاما بالدولار لكل 1% حركة لو السعر = s."""
    tot = 0.0
    for k, yrs, iv, oi, is_call, *_ in rows:
        g = _bs_gamma(s, k, yrs, iv) * oi * 100 * s * s * 0.01
        tot += g if is_call else -g
    return tot


def _fmt_usd(v):
    a = abs(v)
    sgn = "-" if v < 0 else ""
    if a >= 1e9:
        return f"{sgn}{a / 1e9:.2f}B$"
    if a >= 1e6:
        return f"{sgn}{a / 1e6:.1f}M$"
    if a >= 1e3:
        return f"{sgn}{a / 1e3:.0f}K$"
    return f"{sgn}{a:.0f}$"


def gamma_levels(t, spot):
    """مستويات القاما والسيولة لسهم، أو None لو ما فيه بيانات عقود.
    {calls, puts: قاما كل سترايك$، call_wall, put_wall, top, net, flip, oi_top: (سترايك، كول، بوت)،
     vol_top: (سترايك، فوليوم)، exps}"""
    if not spot:
        return None
    spot = float(spot)
    rows, exps = _gamma_rows(t, spot)
    if not rows:
        return None
    calls, puts, oi_k, vol_k = {}, {}, {}, {}
    for k, yrs, iv, oi, is_call, vol in rows:
        g = _bs_gamma(spot, k, yrs, iv) * oi * 100 * spot * spot * 0.01
        d = calls if is_call else puts
        d[k] = d.get(k, 0.0) + g
        o = oi_k.setdefault(k, [0, 0])
        o[0 if is_call else 1] += oi
        vol_k[k] = vol_k.get(k, 0) + (vol or 0)
    total = {k: calls.get(k, 0.0) + puts.get(k, 0.0) for k in set(calls) | set(puts)}
    # نقطة الانقلاب: أقرب سعر للسعر الحالي يتغير عنده صافي القاما من سالب لموجب
    grid = [spot * (1 + i / 200) for i in range(-30, 31)]       # ±15% بخطوة 0.5%
    vals = [_gex_at(rows, s) for s in grid]
    flips = [(grid[i] + grid[i + 1]) / 2 for i in range(len(grid) - 1) if (vals[i] < 0) != (vals[i + 1] < 0)]
    ko = max(oi_k, key=lambda k: sum(oi_k[k])) if oi_k else None
    kv = max(vol_k, key=vol_k.get) if vol_k and max(vol_k.values()) > 0 else None
    return {"calls": calls, "puts": puts, "exps": exps,
            "call_wall": max(calls, key=calls.get) if calls else None,
            "put_wall": max(puts, key=puts.get) if puts else None,
            "top": sorted(total, key=total.get, reverse=True)[:GAMMA_TOP_N],
            "net": _gex_at(rows, spot),
            "flip": min(flips, key=lambda x: abs(x - spot)) if flips else None,
            "oi_top": (ko, oi_k[ko][0], oi_k[ko][1]) if ko is not None else None,
            "vol_top": (kv, vol_k[kv]) if kv is not None else None}


def gamma_block(t, spot):
    """نص تمركز القاما للتنبيه، أو "" لو ما فيه بيانات."""
    if not SWEEP_GAMMA or not spot:
        return ""
    lv = gamma_levels(t, spot)
    if not lv:
        return ""
    spot = float(spot)
    calls, puts, exps = lv["calls"], lv["puts"], lv["exps"]
    pct = lambda k: f"{(k / spot - 1) * 100:+.1f}%"
    lines = [f"🧲 تمركز القاما (أقرب {len(exps)} انتهاء، لين {pd.Timestamp(exps[-1]):%m-%d}):"]
    if lv["call_wall"] is not None:
        kc = lv["call_wall"]
        lines.append(f"جدار الكول: {kc:g} ({pct(kc)}) — {_fmt_usd(calls[kc])}")
    if lv["put_wall"] is not None:
        kp = lv["put_wall"]
        lines.append(f"جدار البوت: {kp:g} ({pct(kp)}) — {_fmt_usd(-puts[kp])}")
    if lv["top"]:
        lines.append("أعلى تمركز: " + " | ".join(f"{k:g} ({pct(k)})" for k in lv["top"]))
    net = lv["net"]
    lines.append(f"صافي القاما: {_fmt_usd(net)} لكل 1% — "
                 + ("موجب ← حركة أهدى والسعر ينشد للسترايكات الكبيرة" if net >= 0
                    else "سالب ← الحركة أقوى وأسرع"))
    if lv["flip"] is not None:
        f = lv["flip"]
        lines.append(f"نقطة الانقلاب: {f:.2f} ({pct(f)}) — "
                     + ("السعر فوقها" if spot > f else "السعر تحتها"))
    return "\n".join(lines)


# ================== (15) تقرير القاما اليومي ==================
def _k_fmt(v):
    return f"{v / 1e6:.2f}M" if v >= 1e6 else f"{v / 1e3:.1f}K" if v >= 1e3 else f"{v:.0f}"


def _gex_line(t, spot, lv):
    """سطرين لكل سهم بالتقرير اليومي."""
    pct = lambda k: f"{(k / spot - 1) * 100:+.1f}%"
    net = lv["net"]
    head = f"${t} {spot:.2f} | صافي {_fmt_usd(net)} {'🟢' if net >= 0 else '🔴'}"
    parts = []
    if lv["call_wall"] is not None:
        parts.append(f"كول {lv['call_wall']:g} ({pct(lv['call_wall'])})")
    if lv["put_wall"] is not None:
        parts.append(f"بوت {lv['put_wall']:g} ({pct(lv['put_wall'])})")
    if lv["flip"] is not None:
        parts.append(f"انقلاب {lv['flip']:.2f}")
    if lv["oi_top"]:
        k, c, p = lv["oi_top"]
        parts.append(f"أكثر سيولة {k:g} ({_k_fmt(c + p)} عقد مفتوح)")
    if lv["vol_top"]:
        k, v = lv["vol_top"]
        parts.append(f"فوليوم {k:g} ({_k_fmt(v)})")
    return head + "\n" + " | ".join(parts)


def gex_daily_lines(symbols):
    """[(نص السهم)]، [الرموز اللي ما لها بيانات]."""
    spots = {}
    for t, df in download_batches(symbols, 100, period="5d", interval="1d", prepost=False):
        try:
            spots[t] = float(df["Close"].iloc[-1])
        except Exception:
            pass
    lines, miss = [], []
    for t in symbols:
        lv = None
        if spots.get(t):
            try:
                lv = gamma_levels(t, spots[t])
            except Exception as e:
                log(f"تقرير القاما: {t}: {e}")
        if lv:
            lines.append(_gex_line(t, spots[t], lv))
        else:
            miss.append(t)
    free_memory()
    return lines, miss


def gex_daily_send(symbols, prefix=""):
    t0 = time.time()
    lines, miss = gex_daily_lines(symbols)
    now = pd.Timestamp.now(tz=LOCAL_TZ)
    head = (f"{prefix}🧲 تقرير القاما اليومي — {now:%Y-%m-%d}\n"
            f"مراكز صناع السوق من العقود المفتوحة (أقرب {GAMMA_MAX_EXPS} انتهاءات، السترايكات ±{GAMMA_RANGE_PCT}% من السعر)\n"
            "كول = جدار الكول (مقاومة) | بوت = جدار البوت (دعم)\n"
            "انقلاب = السعر اللي يتحول عنده صافي القاما بين موجب وسالب\n"
            "أكثر سيولة = السترايك اللي عليه أكثر عقود مفتوحة | فوليوم = أكثر سترايك تداول بآخر جلسة\n"
            "صافي 🟢 موجب = حركة أهدى | 🔴 سالب = حركة أقوى وأسرع")
    chunks, cur = [], head
    for ln in lines:
        if len(cur) + len(ln) + 2 > 3400:
            chunks.append(cur)
            cur = ""
        cur += ("\n\n" if cur else "") + ln
    if miss:
        tail = "ما فيه بيانات عقود: " + " ".join(miss)
        if len(cur) + len(tail) + 2 > 3400:
            chunks.append(cur)
            cur = ""
        cur += ("\n\n" if cur else "") + tail
    chunks.append(cur)
    for i, c in enumerate(chunks, 1):
        send_telegram(c + (f"\n\n({i}/{len(chunks)})" if len(chunks) > 1 else ""), kind="gex")
        time.sleep(1)
    log(f"[{datetime.now():%H:%M}] تقرير القاما: {len(lines)} سهم، {len(miss)} بدون بيانات — "
        f"{time.time() - t0:.0f} ثانية")


_gex_running = threading.Event()


def gex_daily_maybe_start():
    """مرة كل يوم سوق، من GEX_DAILY_AT_NY لين GEX_DAILY_UNTIL_NY (نيويورك) - بخيط لحاله."""
    if not ENABLE_GEX_DAILY or _gex_running.is_set():
        return
    now = pd.Timestamp.now(tz=NY)
    if now.weekday() >= 5 or not (GEX_DAILY_AT_NY <= (now.hour, now.minute) < GEX_DAILY_UNTIL_NY):
        return
    day = str(now.date())
    try:
        with open(GEX_DAILY_STATE, encoding="utf-8") as f:
            if f.read().strip() == day:
                return
    except FileNotFoundError:
        pass
    try:
        with open(GEX_DAILY_STATE, "w", encoding="utf-8") as f:   # يتسجل قبل الإرسال عشان ما يتكرر لو صار خطأ
            f.write(day)
    except Exception as e:
        log(f"تقرير القاما: ما قدرت أحفظ اليوم: {e}")
    _gex_running.set()

    def run():
        try:
            gex_daily_send(GEX_SYMBOLS or list(WATCH_SYMBOLS))
        except Exception as e:
            log(f"تقرير القاما: خطأ - {e}")
        finally:
            _gex_running.clear()

    threading.Thread(target=run, daemon=True, name="gex_daily").start()


def gex_self_test():
    """python short_bot.py --gextest — يجرب الحساب والرسالة على سلسلة وهمية بدون نت."""
    exp = (pd.Timestamp.now(tz=NY) + pd.Timedelta(days=7)).date()
    fake = [  # (سترايك، انتهاء، IV، مفتوحة، كول؟، فوليوم)
        (95, exp, 0.4, 9000, False, 1200), (100, exp, 0.4, 20000, False, 3000),
        (100, exp, 0.4, 15000, True, 8000), (105, exp, 0.4, 25000, True, 4000),
        (110, exp, 0.4, 6000, True, 900), (90, exp, 0.4, 3000, False, 100)]
    _GAMMA_CACHE["TEST"] = (time.time(), fake, [exp.isoformat()])
    lv = gamma_levels("TEST", 101.0)
    assert lv["call_wall"] == 105 and lv["put_wall"] == 100, lv
    assert lv["oi_top"] == (100, 15000, 20000) and lv["vol_top"] == (100, 11000), lv
    print("✅ جدار الكول 105 | جدار البوت 100 | أكثر عقود مفتوحة 100 (35K) | أكثر فوليوم 100")
    print(_gex_line("TEST", 101.0, lv))
    print()
    print(gamma_block("TEST", 101.0))
    print("GEX TEST OK")


def with_gamma(msg, t, spot):
    """يضيف تمركز القاما للتنبيه (قبل سطر التنبيه ⚠️ لو موجود)."""
    try:
        g = gamma_block(t, spot)
    except Exception as e:
        log(f"تمركز القاما: {t}: {e}")
        return msg
    if not g:
        log(f"تمركز القاما: {t}: ما فيه بيانات عقود من ياهو - التنبيه راح بدون قاما")
        return msg
    if "\n⚠️" in msg:
        a, b = msg.rsplit("\n⚠️", 1)
        return a.rstrip() + "\n\n" + g + "\n\n⚠️" + b
    return msg + "\n\n" + g


# ================== (4ب) التجزئة العكسية ==================
def load_rsplits(tickers):
    """كل التجزئات العكسية آخر سنة.
    يرجع {الرمز: {"splits": [(التاريخ، النسبة، سعر الافتتاح يومها)], "last": آخر سعر}}"""
    out = {}
    for t, df in download_batches(tickers, UNIVERSE_BATCH, period="1y", interval="1d",
                                  prepost=False, actions=True):
        try:
            if "Stock Splits" not in df:
                continue
            sp = df["Stock Splits"].fillna(0)
            rev = sp[(sp > 0) & (sp < 1)]
            if rev.empty:
                continue
            splits = [(pd.Timestamp(i).date(), float(r), float(df.loc[i, "Open"]))
                      for i, r in rev.items()]
            out[t] = {"splits": splits, "last": float(df["Close"].iloc[-1])}
        except Exception:
            continue
    free_memory()
    return out


def _rsplit_line(t, info, split):
    d, ratio, opn = split
    return (f"• ${t}{sec_tag(t)}\n"
            f"   تاريخ التجزئة: {d:%Y-%m-%d} | النسبة: كل {1 / ratio:g} أسهم = سهم\n"
            f"   افتتح بعد التجزئة على: {opn:.2f}$ | السعر الحين: {info['last']:.2f}$\n"
            f"   عدد التجزئات العكسية آخر سنة: {len(info['splits'])}")


def _send_rsplit_list(title, items):
    """items = [(الرمز، البيانات، التجزئة)]. يرسلها على رسايل (كل رسالة 15 سهم)."""
    items = sorted(items, key=lambda x: x[2][0], reverse=True)       # الأحدث فوق
    for i in range(0, len(items), 15):
        part = items[i:i + 15]
        head = title + (f" ({i // 15 + 1})" if len(items) > 15 else "")
        send_telegram(head + "\n\n" + "\n\n".join(_rsplit_line(*x) for x in part), kind="rsplit")
        time.sleep(2)


def splits_between(data, start, end):
    """التجزئات اللي تاريخها من start لين end (تواريخ)."""
    return [(t, info, sp) for t, info in data.items() for sp in info["splits"]
            if start <= sp[0] <= end]


def scan_rsplit_new(data, already_sent):
    """يرسل التجزئات الجديدة بس. لو ما فيه جديد، ما يرسل شي."""
    today = pd.Timestamp.now(tz=NY).date()
    since = today - pd.Timedelta(days=RSPLIT_NEW_DAYS)
    new = []
    for t, info, sp in splits_between(data, since, today):
        key = f"{t}-{sp[0]:%Y-%m-%d}"
        if key in already_sent:
            continue
        already_sent.add(key)
        _append_line(RSPLIT_NEW_FILE, key)
        new.append((t, info, sp))
    if new:
        _send_rsplit_list(f"🆕 تجزئة عكسية جديدة - {len(new)} سهم", new)
    log(f"[{datetime.now():%H:%M}] التجزئة العكسية: {len(new)} سهم جديد")
    return new


def _rsplit_state():
    st = {}
    for line in _load_set(RSPLIT_STATE_FILE):
        k, _, v = line.partition("=")
        st[k] = v
    return st


def _save_rsplit_state(st):
    try:
        with open(RSPLIT_STATE_FILE, "w", encoding="utf-8") as f:
            f.write("\n".join(f"{k}={v}" for k, v in st.items()) + "\n")
    except Exception:
        pass


def rsplit_job(state, new_sent, force=False):
    """مرة باليوم (أيام السوق، بعد 10 الصبح نيويورك):
    الجديد كل يوم + قائمة الأسبوع يوم الجمعة."""
    now = pd.Timestamp.now(tz=NY)
    today = now.date()
    if not force and (now.weekday() >= 5 or now.hour < RSPLIT_CHECK_AFTER_NY):
        return
    if not force and state.get("day") == str(today):
        return
    tickers = build_universe("التجزئة العكسية", 0.01, 100_000, 0, include_nyse=False)
    data = load_rsplits(tickers)
    log(f"التجزئة العكسية: {len(data)} سهم سوى تجزئة عكسية آخر سنة")

    scan_rsplit_new(data, new_sent)

    week = f"{today.isocalendar()[0]}-W{today.isocalendar()[1]:02d}"
    if RSPLIT_WEEKLY and now.weekday() == 4 and state.get("week") != week:     # الجمعة
        items = splits_between(data, today - pd.Timedelta(days=6), today)
        if items:
            _send_rsplit_list(f"📋 قائمة الأسبوع - تجزئات عكسية آخر 7 أيام ({len(items)} سهم)", items)
        state["week"] = week

    state["day"] = str(today)
    _save_rsplit_state(state)
    free_memory()


# ================== (11) سحب قمة الجمعة يوم الاثنين ثم سحب دعم الأسبوع السابق (فريم 4 ساعات) → كول ==================
#   1) يوم الاثنين: السعر يسحب قمة الجمعة (ذيل فوقها) ويرجع يختبرها وما يخترقها (ولا شمعة 4 ساعات تقفل فوقها)
#   2) بعدها ينزل لقاع الأسبوع السابق (الدعم) ويسحب السيولة: شمعة 4 ساعات ذيلها تحت الدعم وإغلاقها فوقه
#   3) التنبيه: كول، الأهداف (قمة الجمعة ثم قمة الاثنين)، الوقف تحت شمعة السحب، وعقد كول مدته أسبوعين
#   الأسهم: القائمة الموحدة (WATCH_SYMBOLS) اللي سعرها 100$-400$
ENABLE_FRIMON = False            # True = شغال | False = مطفي
FRIMON_MIN_PRICE = 100
FRIMON_MAX_PRICE = 400
FRIMON_OPT_DTE = 14              # مدة العقد: أسبوعين (يختار أقرب انتهاء لـ 14 يوم)
FRIMON_OPT_MIN_DTE = 10          # يدوّر بين 10 و18 يوم
FRIMON_OPT_MAX_DTE = 18
FRIMON_OPT_MIN_VOLUME = 300      # حجم التداول في العقد فوق 300
FRIMON_OPT_MIN_OI = 1000         # العقود المفتوحة (الكمية غير إغلاق المركز) فوق 1000
FRIMON_OPT_MIN_DELTA = 0.15      # الدلتا فوق 0.1500
FRIMON_SCAN_AFTER_MIN = 3        # يفحص بعد إغلاق شمعة 4 ساعات بكم دقيقة (1:30 و 4:00 العصر نيويورك)
FRIMON_SCAN_WINDOW_MIN = 40
FRIMON_TEST_ID = "1"             # رسالة تجريبية مرة وحدة بعد الرفع — غيّر الرقم لو تبي وحدة ثانية
FRIMON_SENT_FILE = os.path.join(os.environ.get("RAILWAY_VOLUME_MOUNT_PATH", "."), "frimon_sent.txt")


def frimon_resistance_above(daily, this_wk, level, bars=2):
    """أقرب مقاومة يومية فوق المستوى: قمة شمعة يومية أعلى من الشمعتين قبلها والشمعتين بعدها
    (قبل الأسبوع الحالي). يرجع السعر أو None."""
    d = daily[[pd.Timestamp(i).date() < this_wk for i in daily.index]]
    hi = d["High"].astype(float).tolist()
    piv = [hi[i] for i in range(bars, len(hi) - bars)
           if hi[i] >= max(hi[i - bars:i]) and hi[i] >= max(hi[i + 1:i + 1 + bars])]
    above = [h for h in piv if h > level * 1.002]
    return min(above) if above else None


def frimon_check(daily, c4, now):
    """daily = شموع يومية (آخر شهر)، c4 = شموع 4 ساعات (mkt4h_candles)، now = الوقت (نيويورك).
    يرجع تفاصيل النموذج لو تحقق على آخر شمعة 4 ساعات مقفلة، وإلا None."""
    if daily is None or daily.empty or c4 is None or c4.empty:
        return None
    this_wk = _week_start(now).date()
    prev_wk = this_wk - timedelta(days=7)
    pw = _prev_week_rows(daily, prev_wk, this_wk)
    if pw.empty:
        return None
    fri = pw.iloc[-1]                                   # آخر يوم بالأسبوع السابق (الجمعة)
    fh, fri_day = float(fri["High"]), pd.Timestamp(pw.index[-1]).date()
    lows = pw["Low"].astype(float)
    pwl, pwl_day = float(lows.min()), pd.Timestamp(lows.idxmin()).date()

    c = c4[(c4["end"] <= now).values]                   # الشموع المقفلة بس
    days = pd.Series([pd.Timestamp(i).date() for i in c.index], index=c.index)
    c = c[(days >= this_wk).values]
    if len(c) < 2:
        return None
    first_day = min(pd.Timestamp(i).date() for i in c.index)
    if first_day.weekday() != 0:                        # لازم يوم الاثنين موجود (مو عطلة)
        return None
    cdays = [pd.Timestamp(i).date() for i in c.index]
    mon = c[[d == first_day for d in cdays]]
    if mon.empty or float(mon["High"].max()) <= fh:     # 1) سحب قمة الجمعة يوم الاثنين
        return None
    mon_high = float(mon["High"].max())
    sweep_i = list(c.index).index(mon["High"].astype(float).idxmax())
    # إعادة اختبار وعدم اختراق: ولا شمعة من الاثنين لين الحين قفلت فوق قمة الجمعة
    if (c["Close"].astype(float) > fh).any():
        return None
    sig = c.iloc[-1]                                    # 2) آخر شمعة مقفلة = شمعة سحب الدعم
    if len(c) - 1 <= sweep_i:
        return None                                     # لازم بعد سحب القمة
    lo, cl = float(sig["Low"]), float(sig["Close"])
    if not (lo < pwl < cl):
        return None
    # أول سحب للدعم بعد سحب القمة (ما نعيد على شمعة ثانية)
    mid = c.iloc[sweep_i + 1:-1]
    if (mid["Low"].astype(float) < pwl).any():
        return None
    if not (FRIMON_MIN_PRICE <= cl <= FRIMON_MAX_PRICE):
        return None
    pwh = float(pw["High"].astype(float).max())
    near = frimon_resistance_above(daily, this_wk, fh)
    cands = [("مقاومة الجمعة", fh), ("قمة الأسبوع السابق", pwh)]
    if near:
        cands.insert(1, ("أقرب مقاومة يومية فوقها", near))
    targets = []
    for name, px in sorted(cands, key=lambda x: x[1]):
        if px > cl and (not targets or px - targets[-1][1] > cl * 0.002):
            targets.append((name, px))
    if not targets:
        return None
    return {"fh": fh, "fri_day": fri_day, "pwl": pwl, "pwl_day": pwl_day, "mon_high": mon_high,
            "entry": cl, "stop": lo, "sig_start": c.index[-1], "sig_end": sig["end"], "targets": targets}


def _frimon_opt_px(c, spot, new_spot):
    """سعر العقد التقديري لو السهم راح لـ new_spot (بلاك شولز بنفس IV، بدون حساب مرور الوقت)."""
    exp, k, delta, bid, ask, sym, iv, gamma = c[:8]
    mid = (bid + ask) / 2 if bid else ask
    yrs = _opt_years(exp)
    p0, p1 = _bs_price(spot, k, yrs, iv, False), _bs_price(new_spot, k, yrs, iv, False)
    if p0 is not None and p1 is not None:
        px = mid + (p1 - p0)
    else:
        ds = new_spot - spot
        px = mid + delta * ds + 0.5 * (gamma or 0) * ds * ds
    return max(round(px, 2), 0.01), mid


def frimon_pick_option(t, spot):
    """عقد كول: أقرب انتهاء لأسبوعين، حجم فوق 300، عقود مفتوحة فوق 1000، دلتا فوق 0.15.
    يرجع (العقد، الحجم، العقود المفتوحة) أو None."""
    today = pd.Timestamp.now(tz=NY).date()
    d1, d2 = today + timedelta(days=FRIMON_OPT_MIN_DTE), today + timedelta(days=FRIMON_OPT_MAX_DTE)
    ok = []
    for x in _pdr1h_option_rows(t, False, spot, d1, d2):
        exp, k, delta, bid, ask, sym, iv, gamma, vol, src = x
        if delta is None or delta <= FRIMON_OPT_MIN_DELTA or not ask:
            continue
        if (vol or 0) <= FRIMON_OPT_MIN_VOLUME:
            continue
        ok.append(x)
    if not ok:
        return None
    target = today + timedelta(days=FRIMON_OPT_DTE)
    exp = min({x[0] for x in ok}, key=lambda e: abs((e - target).days))
    cands = sorted((x for x in ok if x[0] == exp), key=lambda x: x[2])   # الأرخص (أقل دلتا) أول
    for x in cands:
        oi = _opt_open_interest(t, x) or 0
        if oi > FRIMON_OPT_MIN_OI:
            return x, x[8], oi
    return None


def frimon_message(t, r, opt):
    entry, stop = r["entry"], r["stop"]
    risk = entry - stop
    lines = [f"🟢 كول — سحب قمة الجمعة ثم سحب دعم الأسبوع السابق (فريم 4 ساعات)",
             f"السهم: ${t}{sec_tag(t, ' — ')}",
             f"قمة الجمعة ({r['fri_day']:%m-%d}): {r['fh']:.2f} ← انسحبت يوم الاثنين ({r['mon_high']:.2f}) وما انخترقت",
             f"دعم الأسبوع السابق ({r['pwl_day']:%m-%d}): {r['pwl']:.2f} ← انسحب والإغلاق فوقه",
             f"شمعة السحب: {r['sig_start'].tz_convert(LOCAL_TZ):%m-%d %H:%M} (توقيتك)",
             "",
             f"🛑 وقف الخسارة: {stop:.2f} (تحت شمعة سحب الدعم) — {risk / entry * 100:.1f}%"]
    for i, (name, px) in enumerate(r["targets"], 1):
        lines.append(f"🎯 الهدف {i}: {px:.2f} — +{(px / entry - 1) * 100:.1f}%"
                     + (f" | {(px - entry) / risk:.1f}R" if risk > 0 else ""))
    lines.append("")
    if opt:
        c, vol, oi = opt
        exp, k, delta, bid, ask, sym, iv = c[:7]
        days = (exp - pd.Timestamp.now(tz=NY).date()).days
        stop_px, mid = _frimon_opt_px(c, entry, stop)
        lines += [f"📄 العقد: {t} كول {k:g} — انتهاء {exp:%Y-%m-%d} ({days} يوم)",
                  f"السعر الحين: {mid:.2f}$ (العقد كامل {mid * 100:,.0f}$) | بيد {bid or 0:.2f} / أسك {ask:.2f}",
                  f"الدلتا: {delta:.4f}" + (f" | IV: {iv * 100:.0f}%" if iv else ""),
                  f"حجم التداول: {int(vol):,} | العقود المفتوحة: {int(oi):,}",
                  f"🛑 وقف العقد: {stop_px:.2f}$ ({(stop_px / mid - 1) * 100:+.0f}%) لو السهم وصل {stop:.2f}"]
        for i, (name, px) in enumerate(r["targets"], 1):
            tp, _ = _frimon_opt_px(c, entry, px)
            lines.append(f"🎯 العقد عند الهدف {i} ({px:.2f}): تقريباً {tp:.2f}$ ({(tp / mid - 1) * 100:+.0f}%)")
        lines.append("(أسعار العقد عند الوقف والأهداف تقديرية — بلاك شولز بنفس IV، وما تحسب مرور الوقت)")
    else:
        lines.append(f"📄 العقد: ما لقيت كول بالشروط (أسبوعين، حجم فوق {FRIMON_OPT_MIN_VOLUME}، "
                     f"عقود مفتوحة فوق {FRIMON_OPT_MIN_OI:,}، دلتا فوق {FRIMON_OPT_MIN_DELTA:.4f})")
    lines += ["", "⚠️ ليست توصية بيع أو شراء — للتعليم والتداول الوهمي فقط."]
    return "\n".join(lines)


def frimon_scan(symbols, sent, now=None):
    now = now or pd.Timestamp.now(tz=NY)
    wk = f"{now.isocalendar()[0]}-W{now.isocalendar()[1]:02d}"
    daily = {t: df for t, df in download_batches(symbols, 100, period="6mo", interval="1d", prepost=False)}
    cands = [t for t, df in daily.items()
             if FRIMON_MIN_PRICE * 0.9 <= float(df["Close"].iloc[-1]) <= FRIMON_MAX_PRICE * 1.1
             and f"{t}-{wk}" not in sent]
    hits = 0
    for t, df in download_batches(cands, 50, period="10d", interval="30m", prepost=False):
        try:
            r = frimon_check(daily[t], mkt4h_candles(df), now)
            if not r:
                continue
            key = f"{t}-{wk}"
            sent.add(key)
            _append_line(FRIMON_SENT_FILE, key)
            opt = None
            try:
                opt = frimon_pick_option(t, r["entry"])
            except Exception as e:
                log(f"سحب الجمعة/الاثنين: {t}: العقد: {e}")
            send_telegram(frimon_message(t, r, opt), kind="frimon")
            hits += 1
        except Exception as e:
            log(f"سحب الجمعة/الاثنين: {t}: {e}")
    log(f"[{datetime.now():%H:%M}] سحب الجمعة/الاثنين: فحص {len(cands)} سهم — {hits} تنبيه")
    free_memory()


def frimon_send_test_once():
    """يرسل تنبيه تجريبي للقسم مرة وحدة (يتذكرها في /data عشان ما تتكرر مع كل تشغيل)."""
    marker = os.path.join(os.environ.get("RAILWAY_VOLUME_MOUNT_PATH", "."), "frimon_test_sent.txt")
    try:
        with open(marker, encoding="utf-8") as f:
            if f.read().strip() == FRIMON_TEST_ID:
                return
    except Exception:
        pass
    tz = NY
    now = pd.Timestamp.now(tz=tz)
    r = {"fh": 156.00, "fri_day": (now - pd.Timedelta(days=5)).date(), "pwl": 147.50,
         "pwl_day": (now - pd.Timedelta(days=8)).date(), "mon_high": 157.20, "entry": 148.40,
         "stop": 147.00, "sig_start": now.floor("h"),
         "targets": [("مقاومة الجمعة", 156.00), ("أقرب مقاومة يومية فوقها", 159.40), ("قمة الأسبوع السابق", 161.80)]}
    exp = (now + pd.Timedelta(days=14)).date()
    fake = (exp, 155.0, 0.32, 1.80, 1.95, "TEST", 0.38, 0.03, 850, "test")
    send_telegram("🧪 رسالة تجريبية - هذا مو تنبيه حقيقي (السهم والأرقام وهمية)\n\n"
                  + frimon_message("TEST", r, (fake, 850, 2400))
                  + "\n\nلو وصلتك هالرسالة، تنبيهات القسم الحقيقية بتوصل لنفس المكان.", kind="frimon")
    try:
        with open(marker, "w", encoding="utf-8") as f:
            f.write(FRIMON_TEST_ID)
    except Exception as e:
        log(f"سحب الجمعة/الاثنين: ما قدرت أحفظ علامة الرسالة التجريبية: {e}")


def frimon_run_forever():
    frimon_send_test_once()
    sent = _load_set(FRIMON_SENT_FILE)
    done = set()
    symbols = stocks_only(WATCH_SYMBOLS)
    log(f"سحب الجمعة/الاثنين (4 ساعات): بدأ — {len(symbols)} سهم من القائمة، السعر {FRIMON_MIN_PRICE}$-{FRIMON_MAX_PRICE}$")
    while True:
        try:
            now = pd.Timestamp.now(tz=NY)
            if now.weekday() < 5:
                for end_m in (_MKT4H_SPLIT, _MKT4H_END):
                    end = now.normalize() + pd.Timedelta(minutes=end_m)
                    key = f"{now.date()}-{end_m}"
                    if (key not in done and end + pd.Timedelta(minutes=FRIMON_SCAN_AFTER_MIN) <= now
                            <= end + pd.Timedelta(minutes=FRIMON_SCAN_WINDOW_MIN)):
                        done.add(key)
                        frimon_scan(symbols, sent, now)
        except Exception as e:
            log(f"سحب الجمعة/الاثنين: خطأ {e}")
        time.sleep(60)


def frimon_self_test():
    """python short_bot.py --frimontest — يجرب النموذج على بيانات وهمية بدون نت."""
    tz = NY
    days = pd.to_datetime(["2026-10-15", "2026-10-16", "2026-10-19", "2026-10-20", "2026-10-21",
                           "2026-10-22", "2026-10-23",
                           "2026-10-26", "2026-10-27", "2026-10-28", "2026-10-29", "2026-10-30"]).tz_localize(tz)
    daily = pd.DataFrame({"Open":  [155, 156, 157, 158, 157, 156, 156, 158, 152, 151, 153, 154],
                          "High":  [156, 157, 159.4, 158, 157.5, 157, 158, 161.8, 154, 152, 155, 156],
                          "Low":   [154, 155, 156, 156, 155, 155, 155, 151, 147.5, 149, 150, 152],
                          "Close": [156, 157, 158, 157, 156, 156, 157, 152, 151, 151, 154, 155]}, index=days)
    rows = []   # (اليوم، بداية الشمعة، O,H,L,C)
    data = [("2026-11-02", "09:30", 155, 157.2, 154.5, 155.5),   # الاثنين: سحب قمة الجمعة 156
            ("2026-11-02", "13:30", 155.5, 156.3, 153, 153.5),   # إعادة اختبار وما قفل فوقها
            ("2026-11-03", "09:30", 153.5, 154, 150, 150.5),
            ("2026-11-03", "13:30", 150.5, 151, 148.5, 149),
            ("2026-11-04", "09:30", 149, 150, 147.0, 148.4)]     # سحب دعم 147.5 والإغلاق فوقه
    for d, h, o, hi, lo, cl in data:
        st = pd.Timestamp(f"{d} {h}").tz_localize(tz)
        end = st + (pd.Timedelta(hours=4) if h == "09:30" else pd.Timedelta(minutes=150))
        rows.append((st, o, hi, lo, cl, end))
    c4 = pd.DataFrame([{"Open": o, "High": hi, "Low": lo, "Close": cl, "end": e, "n": 8, "need": 8}
                       for st, o, hi, lo, cl, e in rows], index=[r[0] for r in rows])
    now = pd.Timestamp("2026-11-04 13:35").tz_localize(tz)
    r = frimon_check(daily, c4, now)
    print("النموذج:", "✅ تحقق" if r else "❌ ما تحقق")
    if r:
        fake = (pd.Timestamp("2026-11-18").date(), 155.0, 0.32, 1.80, 1.95, "TEST261118C00155000",
                0.38, 0.03, 850, "test")
        print(frimon_message("TEST", r, (fake, 850, 2400)))
    # لو شمعة قفلت فوق قمة الجمعة → ما ينبه
    c4b = c4.copy(); c4b.iloc[1, c4b.columns.get_loc("Close")] = 156.5
    print("إغلاق فوق قمة الجمعة:", "❌ ما ينبه (صح)" if not frimon_check(daily, c4b, now) else "⚠️ نبه (غلط)")


# ================== (6) كشف خوارزميات التنفيذ - ألباكا ==================
from collections import deque

ALGO_URL = "https://data.alpaca.markets/v2/stocks/trades"


def trading_hours(now=None):
    """4 الفجر - 8 بالليل نيويورك، أيام الأسبوع."""
    now = now or pd.Timestamp.now(tz=NY)
    m = now.hour * 60 + now.minute
    return now.weekday() < 5 and 4 * 60 <= m <= 20 * 60


_alpaca_lock = threading.Lock()
_alpaca_next = [0.0]
ALPACA_MIN_GAP_SEC = 0.35    # ≈ 170 طلب بالدقيقة (حد الباقة المجانية 200) - للقسمين مع بعض


def _alpaca_wait():
    """القسمين (الصغيرة والكبيرة) يشتركون بنفس حد الطلبات، فنوزعها بالدور."""
    with _alpaca_lock:
        now = time.time()
        wait = _alpaca_next[0] - now
        _alpaca_next[0] = max(now, _alpaca_next[0]) + ALPACA_MIN_GAP_SEC
    if wait > 0:
        time.sleep(wait)


def fetch_alpaca_trades(symbols, start, end=None):
    """الصفقات من وقت start لين الحين لمجموعة أسهم. يرجع {الرمز: [صفقات]} أو None لو فشل."""
    headers = {"APCA-API-KEY-ID": ALPACA_KEY, "APCA-API-SECRET-KEY": ALPACA_SECRET}
    params = {"symbols": ",".join(symbols), "start": start.strftime("%Y-%m-%dT%H:%M:%S.%fZ"),
              "feed": ALGO_FEED, "limit": 10000, "sort": "asc"}
    if end is not None:
        params["end"] = end.strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    out = {}
    for _ in range(20):                          # صفحات (لو الصفقات كثيرة)
        _alpaca_wait()
        try:
            r = requests.get(ALGO_URL, headers=headers, params=params, timeout=20)
        except Exception as e:
            log("ألباكا: فشل الاتصال -", e)
            return None
        if r.status_code == 403 and "subscription" in r.text.lower():
            log("ألباكا: الاشتراك ما يسمح ببيانات sip اللحظية - تأكد إن المفاتيح من الحساب المشترك،"
                " أو حط ALGO_DELAY_MIN = 16 في Railway")
            return None
        if r.status_code in (401, 403):
            log(f"ألباكا: المفاتيح مرفوضة ({r.status_code}) - تأكد من ALPACAAPIKEY و ALPACASECRETKEY")
            return None
        if r.status_code == 429:
            log("ألباكا: طلبات كثيرة، أستنى شوي")
            time.sleep(10)
            continue
        if r.status_code != 200:
            log(f"ألباكا: خطأ {r.status_code} - {r.text[:200]}")
            return None
        data = r.json()
        for sym, trades in (data.get("trades") or {}).items():
            out.setdefault(sym, []).extend(trades or [])
        token = data.get("next_page_token")
        if not token:
            break
        params["page_token"] = token
    return out


def _side_lines(b, s_, total, size):
    """الشراء والبيع مع بعض (تقدير من اتجاه السعر: صفقة أعلى من اللي قبلها = شراء، أقل = بيع)."""
    pct = lambda x: f"{x / total * 100:.0f}%" if total else "0%"
    n = total - b - s_
    return (f"🟢 شراء: {b:,} صفقة ({pct(b)}) = {b * size:,.0f} سهم\n"
            f"🔴 بيع: {s_:,} صفقة ({pct(s_)}) = {s_ * size:,.0f} سهم\n"
            + (f"⚪ بدون اتجاه: {n:,} صفقة\n" if n else ""))


def _cap_txt(cap):
    return f"{cap / 1e9:.2f} مليار$" if cap >= 1e9 else f"{cap / 1e6:.1f} مليون$"


def _nasdaq_rows():
    """كل أسهم ناسداك من السكرينر الرسمي: [(الرمز، القيمة السوقية، حجم اليوم، السعر)]."""
    url = ("https://api.nasdaq.com/api/screener/stocks"
           "?tableonly=true&limit=10000&exchange=nasdaq&download=true")
    r = requests.get(url, headers={**HEADERS, "Accept": "application/json"}, timeout=30)
    data = r.json().get("data") or {}
    rows = data.get("rows") or (data.get("table") or {}).get("rows") or []
    out = []
    for row in rows:
        sym = str(row.get("symbol", "")).strip().upper()
        if sym.isalpha() and len(sym) <= 5:
            out.append((sym, _to_number(row.get("marketCap")), _to_number(row.get("volume")),
                        _to_number(row.get("lastsale"))))
    return out


# ================== (6ب) خوارزميات الأسهم الكبيرة + (6د) الآيس بيرغ ==================
def get_bigcaps():
    """أسهم ناسداك اللي قيمتها السوقية مليار وفوق، الأنشط تداولاً أول. يرجع {الرمز: القيمة السوقية}."""
    if ONE_LIST:
        return {sym: None for sym in stocks_only(WATCH_SYMBOLS)}
    try:
        picks = [(vol, sym, cap) for sym, cap, vol, px in _nasdaq_rows()
                 if cap >= ALGO_BIG_MIN_MARKET_CAP and vol > 0]
        picks.sort(reverse=True)
        return {sym: cap for _, sym, cap in picks[:ALGO_BIG_MAX_SYMBOLS]}
    except Exception as e:
        log("خوارزميات الكبيرة: ما قدرت أجيب القيم السوقية من ناسداك -", e)
        return {}


def _ts_sec(t):
    """وقت الصفقة بالثواني (سريع، لأن الأسهم الكبيرة فيها آلاف الصفقات بكل سحبة)."""
    if isinstance(t, str) and len(t) >= 19:
        base = datetime.fromisoformat(t[:19]).replace(tzinfo=timezone.utc).timestamp()
        frac = t[19:].split("+")[0].rstrip("Z")
        if frac.startswith(".") and len(frac) > 1:
            base += float("0" + frac[:10])
        return base
    return pd.Timestamp(t).timestamp()


class StreakDetector:
    """يعد الصفقات المتتالية بنفس الحجم لكل سهم: أي صفقة بحجم مختلف (أو فاصل أكثر من
    ALGO_BIG_MAX_GAP_SEC ثانية) تقطع السلسلة وتبدأ وحدة جديدة.
    ينبه عند ALGO_BIG_MIN_STREAK، ثم كل ما تتضاعف (600، 1200، 2400 ...).
    same_price=True = لازم نفس السعر بعد (الآيس بيرغ)."""
    def __init__(self, min_streak=None, min_size=0, max_size=None, max_gap=None,
                 realert_min=None, same_price=False):
        self.min_streak = min_streak or ALGO_BIG_MIN_STREAK
        self.min_size = min_size
        self.max_size = ALGO_BIG_MAX_SIZE if max_size is None else max_size   # 0 = بدون حد
        self.max_gap = ALGO_BIG_MAX_GAP_SEC if max_gap is None else max_gap
        self.realert = (ALGO_BIG_REALERT_MIN if realert_min is None else realert_min) * 60
        self.same_price = same_price
        self.st = {}          # الرمز -> السلسلة الحالية
        self.recent = {}      # الرمز -> (deque[(الوقت، رقم الصفقة)], set) لآخر 60 ثانية - لمنع التكرار
        self.alerted = {}     # (الرمز، الحجم) -> وقت آخر تنبيه

    def _dup(self, sym, tid, ts):
        if tid is None:
            return False
        q, ids = self.recent.setdefault(sym, (deque(), set()))
        while q and q[0][0] < ts - 60:
            ids.discard(q.popleft()[1])
        if tid in ids:
            return True
        q.append((ts, tid))
        ids.add(tid)
        return False

    def add(self, sym, trade):
        ts = _ts_sec(trade["t"])
        if self._dup(sym, trade.get("i"), ts):
            return None
        size = float(trade.get("s") or 0)
        price = float(trade.get("p") or 0)
        if size <= 0 or price <= 0:
            return None
        s = self.st.get(sym)
        side = s["side"] if s else 0
        if s and price != s["px"]:
            side = 1 if price > s["px"] else -1       # نفس السعر = نفس جهة اللي قبلها
        moment = round(ts, 3)                         # "نفس اللحظة" = نفس الملي ثانية
        prev_px = s["px"] if s else None
        if s and s["size"] == size and ts - s["last"] <= self.max_gap \
                and (not self.same_price or price == prev_px):
            s["n"] += 1
            s["same"] = s["same"] + 1 if moment == s["moment"] else 1
            s["max_same"] = max(s["max_same"], s["same"])
            s["low"], s["high"] = min(s["low"], price), max(s["high"], price)
            s["value"] += size * price
        else:
            s = {"size": size, "n": 1, "first": ts, "low": price, "high": price,
                 "value": size * price, "buys": 0, "sells": 0, "same": 1, "max_same": 1,
                 "next_alert": self.min_streak}
            self.st[sym] = s
        s["buys"] += side > 0
        s["sells"] += side < 0
        s["last"], s["px"], s["side"], s["moment"] = ts, price, side, moment
        if s["n"] < s["next_alert"] or size < self.min_size \
                or (self.max_size and size > self.max_size):
            return None
        s["next_alert"] *= 2
        k = (sym, size, price if self.same_price else None)
        first_alert = s["n"] == self.min_streak
        last = self.alerted.get(k)
        if first_alert and last is not None and ts - last < self.realert:
            return None
        self.alerted[k] = ts
        return {"size": size, "count": s["n"], "first_t": s["first"], "last_t": ts,
                "low": s["low"], "high": s["high"], "last": price, "value": s["value"],
                "buys": s["buys"], "sells": s["sells"], "max_same": s["max_same"],
                "update": not first_alert}


def _ice_message(sym, a, cap=None):
    secs = a["last_t"] - a["first_t"]
    b, s_, total = a["buys"], a["sells"], a["count"]
    t1 = pd.Timestamp(a["first_t"], unit="s", tz="UTC").tz_convert(LOCAL_TZ)
    t2 = pd.Timestamp(a["last_t"], unit="s", tz="UTC").tz_convert(LOCAL_TZ)
    head = ("🔁 تحديث: الآيس بيرغ مستمر" if a["update"] else
            "🧊 آيس بيرغ — صفقات متتالية بنفس الحجم ونفس السعر")
    return (f"{head}\n"
            f"السهم: ${sym}\n"
            + (f"القيمة السوقية: {_cap_txt(cap)}\n" if cap else "")
            + f"الحجم: {a['size']:g} سهم × {total:,} صفقة ورا بعض\n"
            f"السعر: {a['last']:.2f} (نفس السعر كلها)\n"
            f"المبلغ: ≈ {a['value']:,.0f}$ ({a['size'] * total:,.0f} سهم)\n"
            f"خلال: {secs:.1f} ثانية | أكثر عدد صفقات بنفس اللحظة: {a['max_same']}\n"
            + _side_lines(b, s_, total, a["size"])
            + f"المصدر: {ALGO_FEED.upper()} عبر Alpaca (كل البورصات)"
            + (f" - متأخر {ALGO_DELAY_MIN - 1} دقيقة" if ALGO_DELAY_MIN else "") + "\n"
            f"من {t1:%H:%M:%S} إلى {t2:%H:%M:%S} (توقيتك)")


def _big_message(sym, a, cap=None):
    secs = max(a["last_t"] - a["first_t"], 0.001)
    b, s_, total = a["buys"], a["sells"], a["count"]
    t1 = pd.Timestamp(a["first_t"], unit="s", tz="UTC").tz_convert(LOCAL_TZ)
    t2 = pd.Timestamp(a["last_t"], unit="s", tz="UTC").tz_convert(LOCAL_TZ)
    if a.get("one_side") == "buy":
        head = "🟢🤖 خوارزمية شراء كامل — صفقات سهم واحد متتالية"
    elif a.get("one_side") == "sell":
        head = "🔴🤖 خوارزمية بيع كامل — صفقات سهم واحد متتالية"
    else:
        head = ("🔁 تحديث: السلسلة مستمرة" if a["update"] else
                "🏦🤖 خوارزمية على سهم كبير — صفقات متتالية بنفس الحجم")
    return (f"{head}\n"
            f"السهم: ${sym}\n"
            + (f"القيمة السوقية: {_cap_txt(cap)}\n" if cap else "")
            + f"الحجم المتكرر: {a['size']:g} سهم\n"
            f"عدد الصفقات المتتالية: {total:,} (ولا صفقة بحجم ثاني بينها)\n"
            f"المدة: {secs:.1f} ثانية (≈ {total / secs:.0f} صفقة/ثانية)\n"
            f"أكثر عدد صفقات بنفس اللحظة: {a['max_same']}\n"
            f"قيمتها: ≈ {a['value']:,.0f}$\n"
            f"السعر: ${a['last']:.2f} (من {a['low']:.2f} إلى {a['high']:.2f})\n"
            + _side_lines(b, s_, total, a["size"])
            + f"المصدر: {ALGO_FEED.upper()} عبر Alpaca"
            + (f" (متأخر {ALGO_DELAY_MIN - 1} دقيقة)" if ALGO_DELAY_MIN else "") + "\n"
            f"من {t1:%H:%M:%S} إلى {t2:%H:%M:%S} (توقيتك)")


def algo_big_loop():
    det = StreakDetector() if ALGO_BIG else None
    ice = (StreakDetector(ALGO_ICE_MIN_STREAK, ALGO_ICE_MIN_SIZE, ALGO_ICE_MAX_SIZE,
                          ALGO_ICE_MAX_GAP_SEC, ALGO_ICE_REALERT_MIN, same_price=True)
           if ALGO_BIG and ALGO_ICE else None)
    last_end, was_on = None, None
    caps, caps_day = {}, None
    while True:
        try:
            now = pd.Timestamp.now(tz="UTC")
            end = now - pd.Timedelta(minutes=ALGO_DELAY_MIN)
            end_ny = end.tz_convert(NY)
            on = (end_ny.weekday() < 5 and (9, 30) <= (end_ny.hour, end_ny.minute) < (16, 0)
                  if ALGO_BIG_REGULAR_ONLY else trading_hours(end_ny))
            if on != was_on:
                log("خوارزميات الكبيرة: " + ("بدأ المراقبة" if on else "السوق مسكر، أنتظر"))
                was_on = on
            if not on:
                last_end = None
                time.sleep(60)
                continue
            today = pd.Timestamp.now(tz=NY).date()
            if caps_day != today or not caps:
                caps = (get_bigcaps() if ONE_LIST or not ALGO_BIG_SYMBOLS
                        else {s_: None for s_ in ALGO_BIG_SYMBOLS})
                caps_day = today
                log(f"خوارزميات الكبيرة: يراقب {len(caps)} سهم (قائمة المراقبة) - شراء كامل/بيع كامل - تنبيه عند "
                    f"{ALGO_BIG_MIN_STREAK} صفقة متتالية بنفس الحجم ({ALGO_BIG_MAX_SIZE:g} أسهم وأقل)"
                    + (f" | الآيس بيرغ: {ALGO_ICE_MIN_STREAK} صفقة متتالية بنفس الحجم والسعر" if ALGO_ICE else ""))
            syms = list(caps)
            if not syms:
                time.sleep(300)
                continue
            start = last_end or end - pd.Timedelta(seconds=60)
            got = None
            for i in range(0, len(syms), ALGO_BIG_CHUNK):
                part = fetch_alpaca_trades(syms[i:i + ALGO_BIG_CHUNK], start, end)
                if part is not None:
                    got = got or {}
                    got.update(part)
            if got is not None:
                last_end = end
                for sym, trades in got.items():
                    for tr in sorted(trades, key=lambda x: x.get("t", "")):
                        res = det.add(sym, tr) if det is not None else None
                        if res and not res["update"]:      # تنبيه واحد لكل سلسلة
                            directional = res["buys"] + res["sells"]
                            need = ALGO_BIG_ONE_SIDE_PCT / 100
                            if directional and res["buys"] / directional >= need:
                                res["one_side"] = "buy"
                            elif directional and res["sells"] / directional >= need:
                                res["one_side"] = "sell"
                            else:
                                res = None                 # مخلوطة بيع وشراء: ما ينبه
                            if res:
                                send_telegram(_big_message(sym, res, caps.get(sym)), kind="algo_big", sym=sym)
                        if ice is not None:
                            res = ice.add(sym, tr)
                            if res:
                                send_telegram(_ice_message(sym, res, caps.get(sym)), kind="ice", sym=sym)
                del got
        except Exception as e:
            log("خوارزميات الكبيرة: خطأ -", e)
        time.sleep(ALGO_BIG_POLL_SEC)


def start_algo_thread():
    if not ENABLE_ALGO:
        log("كشف الخوارزميات: مطفي (حط ALPACAAPIKEY و ALPACASECRETKEY في Railway عشان يشتغل)")
        return
    if ALGO_BIG:   # (6ب) + (6د) يشتركون بنفس الصفقات
        threading.Thread(target=algo_big_loop, daemon=True, name="algo_big").start()


def algo_self_test():
    t0 = pd.Timestamp("2026-01-02T15:00:00Z")
    # (6ب) الكبيرة: 1100 صفقة متتالية بحجم سهم واحد (كل 3 ورا بعض بنفس اللحظة)، ثم صفقة بحجم ثاني تقطعها
    det = StreakDetector(); big = []
    for k in range(1100):
        tr = {"i": k + 1, "s": 1, "p": 180.00 - (k // 50) * 0.01,
              "t": (t0 + pd.Timedelta(milliseconds=(k // 3) * 40)).strftime("%Y-%m-%dT%H:%M:%S.%f000Z")}
        a = det.add("BIGCAP", tr)
        if a: big.append(a)
    assert det.add("BIGCAP", {"i": 1101, "s": 1, "p": 180, "t": "2026-01-02T15:00:00.000000000Z"}) is None  # مكرر
    det.add("BIGCAP", {"i": 9999, "s": 37, "p": 179.9, "t": "2026-01-02T15:00:10Z"})   # حجم ثاني = تنقطع
    for k in range(ALGO_BIG_MIN_STREAK - 1):   # أقل من الحد بوحدة = ما ينبه
        a = det.add("BIGCAP", {"i": 10000 + k, "s": 1, "p": 179.9, "t": t0 + pd.Timedelta(seconds=11 + k * 0.01)})
        assert a is None
    # تنبيه عند الحد (300)، وعند الضعف (600) تحديث - والتشغيل يرسل الأول بس (تنبيه واحد لكل سلسلة)
    assert [a["count"] for a in big] == [ALGO_BIG_MIN_STREAK, ALGO_BIG_MIN_STREAK * 2], [a["count"] for a in big]
    assert not big[0]["update"] and big[1]["update"]
    for k in range(1300):         # حجم 100 (أكبر من 10) = يتجاهل
        assert det.add("BIG100", {"i": k + 1, "s": 100, "p": 50, "t": t0 + pd.Timedelta(milliseconds=k * 10)}) is None
    assert big[0]["max_same"] == 3
    print(f"ALGO BIG TEST OK: {ALGO_BIG_MIN_STREAK} consecutive same-size trades")

    # (6د) آيس بيرغ: 600 صفقة × سهم واحد على 228.15 ورا بعض (بعد صفقة أقل سعر = شراء)
    ice = StreakDetector(ALGO_ICE_MIN_STREAK, ALGO_ICE_MIN_SIZE, ALGO_ICE_MAX_SIZE,
                         ALGO_ICE_MAX_GAP_SEC, ALGO_ICE_REALERT_MIN, same_price=True)
    ice.add("NVDA", {"i": 1, "s": 13, "p": 228.10, "t": t0})
    got = [a for k in range(600) if (a := ice.add("NVDA", {"i": k + 2, "s": 1, "p": 228.15,
                                                         "t": t0 + pd.Timedelta(milliseconds=50 * k)}))]
    assert [a["count"] for a in got] == [500] and got[0]["buys"] == 500, got
    # حجم 70 (أكبر من 10) = يتجاهل
    for k in range(300):
        assert ice.add("MSFT", {"i": k, "s": 70, "p": 400, "t": t0 + pd.Timedelta(milliseconds=50 * k)}) is None
    # نفس الحجم بس السعر تغير = تنقطع
    ice2 = StreakDetector(ALGO_ICE_MIN_STREAK, ALGO_ICE_MIN_SIZE, ALGO_ICE_MAX_SIZE,
                          ALGO_ICE_MAX_GAP_SEC, ALGO_ICE_REALERT_MIN, same_price=True)
    for k in range(1000):
        assert ice2.add("AMD", {"i": k, "s": 1, "p": 150 + (k % 2) * 0.01,
                                "t": t0 + pd.Timedelta(milliseconds=50 * k)}) is None
    # فاصل أكثر من ثانيتين = تنقطع
    for k in range(1000):
        assert ice2.add("AAPL", {"i": k, "s": 1, "p": 200, "t": t0 + pd.Timedelta(seconds=3 * k)}) is None
    print("ICEBERG TEST OK: 500 same-size same-price trades (1-10 shares)")
    print(_ice_message("NVDA", got[0], 5_500_000_000_000))
    print(_big_message("BIGCAP", big[0], 45_600_000_000))


# ================== (1-24) الإنفيرجن على 24 ساعة ==================
_I24_BARS_URL = "https://data.alpaca.markets/v2/stocks/bars"
_i24_feed_warned = set()


def _i24_fetch_bars(symbols, start, feed):
    """شموع 15 دقيقة من ألباكا. يرجع {الرمز: DataFrame بتوقيت نيويورك}."""
    out = {}
    # ألباكا ما تعرف المؤشرات (^GSPC) ولو انرسل واحد ترفض الدفعة كاملة
    symbols = [x for x in symbols if x.replace(".", "").isalpha()]
    hdr = {"APCA-API-KEY-ID": ALPACA_KEY, "APCA-API-SECRET-KEY": ALPACA_SECRET}
    for i in range(0, len(symbols), 100):
        params = {"symbols": ",".join(symbols[i:i + 100]), "timeframe": "15Min",
                  "start": start.tz_convert("UTC").strftime("%Y-%m-%dT%H:%M:%SZ"),
                  "limit": 10000, "feed": feed, "adjustment": "raw", "sort": "asc"}
        raw = {}
        for _ in range(200):
            try:
                r = requests.get(_I24_BARS_URL, headers=hdr, params=params, timeout=30)
            except Exception as e:
                log(f"الإنفيرجن 24: ألباكا ({feed}): فشل الاتصال - {e}")
                break
            if r.status_code == 429:
                time.sleep(3)
                continue
            if r.status_code != 200:
                if feed not in _i24_feed_warned:
                    _i24_feed_warned.add(feed)
                    log(f"الإنفيرجن 24: ألباكا ({feed}): خطأ {r.status_code} - {r.text[:200]}")
                break
            data = r.json()
            for sym, bars in (data.get("bars") or {}).items():
                raw.setdefault(sym, []).extend(bars or [])
            token = data.get("next_page_token")
            if not token:
                break
            params["page_token"] = token
        for sym, bars in raw.items():
            if not bars:
                continue
            df = pd.DataFrame(bars)
            idx = pd.to_datetime(df["t"], utc=True).dt.tz_convert(NY)
            df = pd.DataFrame({"Open": df["o"].astype(float), "High": df["h"].astype(float),
                               "Low": df["l"].astype(float), "Close": df["c"].astype(float)}
                              ).set_index(pd.DatetimeIndex(idx))
            out[sym] = df.sort_index()
    return out


def _i24_merge(day, night):
    """النهار (SIP) من 4 الفجر لين 8 بالليل، والليل (BOATS) من 8 بالليل لين 4 الفجر."""
    parts = []
    if day is not None and not day.empty:
        h = day.index.hour
        parts.append(day[(h >= 4) & (h < 20)])
    if night is not None and not night.empty:
        h = night.index.hour
        parts.append(night[(h >= 20) | (h < 4)])
    if not parts:
        return pd.DataFrame(columns=OHLC)
    df = pd.concat(parts).sort_index()
    return df[~df.index.duplicated(keep="first")]


def _i24_frame(df, minutes):
    """شموع 15 دقيقة → شموع (ساعة/4 ساعات) على 24 ساعة، بداية اليوم 8 بالليل نيويورك."""
    df = df.dropna(subset=OHLC)
    if df.empty:
        return df
    if df.index.tz is None:
        df = df.tz_localize("UTC")
    df = df.tz_convert(NY)
    m = df.index.hour * 60 + df.index.minute
    offset = ((m - 20 * 60) % 1440) % minutes
    start = df.index.floor("min") - pd.to_timedelta(offset, unit="m")
    out = df.groupby(start).agg(Open=("Open", "first"), High=("High", "max"),
                                Low=("Low", "min"), Close=("Close", "last"),
                                n=("Close", "size"))
    out["end"] = out.index + pd.Timedelta(minutes=minutes)
    return out


def _i24_closed(c, now):
    return c if c.empty else c[(c["end"] <= now).values]


def _i24_pattern(c, min_size, strict=False):
    """آخر 4 شموع مقفلة: جاب بين الأولى والثالثة، الثانية تغطيه، والرابعة تقفل وراه."""
    if len(c) < 4:
        return None
    c1, c2, c3, c4 = (c.iloc[i] for i in (-4, -3, -2, -1))
    info = {"price": c4["Close"], "open": c4["Open"], "candle_time": c.index[-1], "end": c4["end"]}
    res = None
    if c1["Low"] > c3["High"]:
        lo, hi = c3["High"], c1["Low"]
        if c2["High"] >= hi and c2["Low"] <= lo and c4["Close"] > hi:
            res = {"side": "bull", "gap_bottom": lo, "gap_top": hi, **info}
    if res is None and c1["High"] < c3["Low"]:
        lo, hi = c1["High"], c3["Low"]
        if c2["High"] >= hi and c2["Low"] <= lo and c4["Close"] < lo:
            res = {"side": "bear", "gap_bottom": lo, "gap_top": hi, **info}
    if not res or round(res["gap_top"] - res["gap_bottom"], 4) <= min_size:
        return None
    res["candles"] = c.iloc[-4:]
    if not strict:
        return res
    bull = res["side"] == "bull"
    for a, b in ((c1, c2), (c2, c3)):
        if b["Low"] > a["High"] or b["High"] < a["Low"]:
            return None
    if bull and not (c2["Low"] < c1["Low"] and c3["Low"] < c2["Low"]
                     and c2["High"] < c1["High"] and c3["High"] < c2["High"]):
        return None
    if not bull and not (c2["High"] > c1["High"] and c3["High"] > c2["High"]
                         and c2["Low"] > c1["Low"] and c3["Low"] > c2["Low"]):
        return None
    if bull != (c4["Close"] > c4["Open"]):
        return None
    return res


def _i24_message(t, res, frame):
    lo, hi, px = (round(float(res[k]), 2) for k in ("gap_bottom", "gap_top", "price"))
    if res["side"] == "bull":
        head, line = f"🟢 Inversion Gap - {frame}", f"الشمعة قفلت فوق أعلى الـ IFVG ({hi})"
    else:
        head, line = f"🔴 Inversion Gap - {frame}", f"الشمعة قفلت تحت أسفل الـ IFVG ({lo})"
    closed_at = pd.Timestamp(res["end"]).tz_convert(LOCAL_TZ)
    msg = (f"{head}\n"
           f"السهم: ${t}\n"
           f"IFVG: {lo} ← {hi}  (حجمه {hi - lo:.2f}$)\n"
           f"{line}\n"
           f"سعر الإغلاق: {px}\n"
           f"وقت الإغلاق: {closed_at:%H:%M} (توقيتك)")
    cs = res.get("candles")
    if IFVG_SHOW_CANDLES and cs is not None:
        rows = []
        for k, (ts, r) in enumerate(cs.iterrows(), 1):
            lt = pd.Timestamp(ts).tz_convert(LOCAL_TZ)
            col = "🟢" if r["Close"] > r["Open"] else "🔴"
            rows.append(f"{k}) {lt:%m/%d %H:%M} {col} أعلى {r['High']:.2f} | أقل {r['Low']:.2f}")
        msg += "\nالشموع (بتوقيتك):\n" + "\n".join(rows)
    return msg


def _i24_load(symbols, now):
    start = now - pd.Timedelta(days=IFVG24_LOOKBACK_DAYS)
    day = _i24_fetch_bars(symbols, start, IFVG24_DAY_FEED)
    night = _i24_fetch_bars(symbols, start, IFVG24_NIGHT_FEED)
    if not night:
        log(f"الإنفيرجن 24: ⚠️ ما جات بيانات ليل من ألباكا ({IFVG24_NIGHT_FEED}) - الشموع بتكون ناقصة")
    return {s: _i24_merge(day.get(s), night.get(s)) for s in symbols}


def scan_ifvg24(symbols, sent):
    now = pd.Timestamp.now(tz=NY)
    data = _i24_load(symbols, now)
    frames = [(on, minutes, tag, label, size, strict) for on, minutes, tag, label, size, strict in (
        (ENABLE_IFVG24_4H, 240, "4h24", "فريم 4 ساعات (24 ساعة)", IFVG24_4H_MIN_SIZE, IFVG24_STRICT_4H),
        (ENABLE_IFVG24_1H, 60, "1h24", "فريم ساعة (24 ساعة)", IFVG24_1H_MIN_SIZE, False)) if on]
    hits = {tag: 0 for _, _, tag, _, _, _ in frames}
    for t, df in data.items():
        try:
            if df.empty:
                continue
            for _, minutes, tag, label, size, strict in frames:
                res = _i24_pattern(_i24_closed(_i24_frame(df, minutes), now), size, strict)
                if not res or (now - pd.Timestamp(res["end"])).total_seconds() / 60 > IFVG24_MAX_ALERT_DELAY_MIN:
                    continue
                key = f"{t}-{tag}-{res['side']}-{res['candle_time']}"
                if key in sent:
                    continue
                sent.add(key)
                _append_line(IFVG24_SENT_FILE, key)
                hits[tag] += 1
                msg = _i24_message(t, res, label)
                if IFVG24_GAMMA:
                    msg = with_gamma(msg, t, float(res["price"]))
                send_telegram(msg, kind="gap", sym=t)
        except Exception as e:
            log(f"الإنفيرجن 24: {t}: خطأ - {e}")
    log(f"[{datetime.now():%H:%M}] الإنفيرجن 24 ساعة: {len(data)} سهم — "
        + " + ".join(f"{n} تنبيه ({'4 ساعات' if tag == '4h24' else 'ساعة'})" for tag, n in hits.items()))


def _i24_weekend(now):
    """من 8:30 بالليل الجمعة لين 7:30 بالليل الأحد نيويورك ما فيه تداول."""
    wd, m = now.weekday(), now.hour * 60 + now.minute
    return (wd == 4 and m >= 20 * 60 + 30) or wd == 5 or (wd == 6 and m < 19 * 60 + 30)


def ifvg24_run_forever():
    if not (ALPACA_KEY and ALPACA_SECRET):
        log("الإنفيرجن 24: ❌ يحتاج ALPACAAPIKEY و ALPACASECRETKEY - القسم مطفي")
        return
    log(f"الإنفيرجن 24 ساعة: بدأ - النهار {IFVG24_DAY_FEED.upper()}، الليل {IFVG24_NIGHT_FEED.upper()}، "
        f"{len(WATCH_SYMBOLS)} رمز")
    sent = _load_set(IFVG24_SENT_FILE)
    try:
        scan_ifvg24(list(WATCH_SYMBOLS), sent)   # فحص أول ما يشتغل (ينبه بس لو الشمعة قفلت من أقل من 45 دقيقة)
    except Exception as e:
        log(f"الإنفيرجن 24: خطأ - {e}")
    done = set()
    while True:
        try:
            now = pd.Timestamp.now(tz=NY)
            if not _i24_weekend(now):
                base = now.floor("h")
                for d in IFVG24_SCAN_AFTER_MIN:
                    slot = base + pd.Timedelta(minutes=d)
                    if slot <= now < slot + pd.Timedelta(minutes=4) and slot not in done:
                        done.add(slot)
                        scan_ifvg24(list(WATCH_SYMBOLS), sent)
            done = {x for x in done if now - x < pd.Timedelta(hours=6)}
        except Exception as e:
            log(f"الإنفيرجن 24: خطأ - {e}")
        time.sleep(20)


def ifvg24_self_test():
    """python gap_scanner.py --ifvg24test — يجرب التقسيم والنموذج على شموع وهمية بدون نت."""
    idx = pd.date_range("2026-10-12 20:00", periods=4 * 16, freq="15min", tz=NY)
    plan = [(110, 112, 108, 108.5), (108.5, 109, 105, 105.5), (105.5, 106, 103, 103.5),
            (103.5, 111, 103.4, 110)]
    rows = []
    for o, h, lo, cl in plan:
        for k in range(16):
            px = o + (cl - o) * k / 15
            rows.append({"Open": px, "High": max(px, o) + 0.01, "Low": min(px, o) - 0.01, "Close": px})
        rows[-16]["High"], rows[-15]["Low"] = h, lo
    full = pd.DataFrame(rows, index=idx)
    h = full.index.hour
    merged = _i24_merge(full[(h >= 4) & (h < 20)], full[(h >= 20) | (h < 4)])
    c = _i24_frame(merged, 240)
    starts = [f"{t:%H:%M}" for t in c.index]
    assert starts == ["20:00", "00:00", "04:00", "08:00"], starts
    assert list(c["n"]) == [16] * 4
    res = _i24_pattern(_i24_closed(c, idx[-1] + pd.Timedelta(minutes=20)), IFVG24_4H_MIN_SIZE, True)
    assert res and res["side"] == "bull", res
    print(_i24_message("TEST", res, "فريم 4 ساعات (24 ساعة)"))
    assert len(_i24_frame(merged, 60)) == 16
    print("TEST OK")


# ================== (17) صفقات الأوبشن الكبيرة - بث ألباكا اللحظي ==================
_FLOW_OCC = re.compile(r"^([A-Z.]+)(\d{6})([CP])(\d{8})$")
_FLOW_OI = {}        # رمز العقد -> العقود المفتوحة (أمس) أو None
_FLOW_BUF = {}       # رمز العقد -> [وقت الوصول، [(وقت، سعر، عدد، بورصة)]]
_FLOW_SPOTS = {}
_FLOW_TRADING_URLS = [u for u in (os.environ.get("ALPACA_TRADING_URL"), "https://api.alpaca.markets",
                                  "https://paper-api.alpaca.markets") if u]


def _flow_parse(sym):
    """AAPL261127C00335000 -> (AAPL, 2026-11-27, كول؟, 335.0)"""
    m = _FLOW_OCC.match(sym or "")
    if not m:
        return None
    root, d, cp, k = m.groups()
    return root, datetime.strptime(d, "%y%m%d").date(), cp == "C", int(k) / 1000


def _flow_session(now=None):
    now = now or pd.Timestamp.now(tz=NY)
    return now.weekday() < 5 and FLOW_SESSION_NY[0] <= (now.hour, now.minute) < FLOW_SESSION_NY[1]


def _flow_spots(symbols):
    out = {}
    try:
        _alpaca_wait()
        js = _alpaca_data_get("/v2/stocks/snapshots", {"symbols": ",".join(symbols), "feed": ALGO_FEED})
        for s, sn in (js or {}).items():
            sn = sn or {}
            p = (sn.get("latestTrade") or {}).get("p") or (sn.get("dailyBar") or {}).get("c")
            if p:
                out[s] = float(p)
    except Exception as e:
        log(f"صفقات الأوبشن: ما قدرت أجيب أسعار الأسهم: {e}")
    return out


def _flow_spot(root):
    try:
        _alpaca_wait()
        return float(_alpaca_data_get(f"/v2/stocks/{root}/trades/latest", {"feed": ALGO_FEED})["trade"]["p"])
    except Exception:
        return _FLOW_SPOTS.get(root)


def _flow_quote(sym):
    """(بيد، أسك) آخر سعر للعقد أو (None, None)."""
    try:
        _alpaca_wait()
        q = (_alpaca_data_get("/v1beta1/options/quotes/latest",
                              {"symbols": sym, "feed": FLOW_FEED}).get("quotes") or {}).get(sym) or {}
        return q.get("bp"), q.get("ap")
    except Exception as e:
        log(f"صفقات الأوبشن: ما قدرت أجيب سعر {sym}: {e}")
        return None, None


def _flow_contracts(sym, spot):
    """{رمز العقد: العقود المفتوحة} ضمن الانتهاء والسترايكات. من Trading API (فيه العقود المفتوحة)،
    ولو المفاتيح ما تشتغل عليه يرجع لسناب شوت البيانات (بدون العقود المفتوحة)."""
    today = pd.Timestamp.now(tz=NY).date()
    d2 = today + timedelta(days=FLOW_MAX_DTE)
    lo, hi = spot * (1 - FLOW_STRIKE_RANGE_PCT / 100), spot * (1 + FLOW_STRIKE_RANGE_PCT / 100)
    hdr = {"APCA-API-KEY-ID": ALPACA_KEY, "APCA-API-SECRET-KEY": ALPACA_SECRET}
    base = {"underlying_symbols": sym, "status": "active", "limit": 10000,
            "expiration_date_gte": today.isoformat(), "expiration_date_lte": d2.isoformat(),
            "strike_price_gte": f"{lo:.2f}", "strike_price_lte": f"{hi:.2f}"}
    for url in _FLOW_TRADING_URLS:
        out, p = {}, dict(base)
        try:
            for _ in range(20):
                r = requests.get(f"{url}/v2/options/contracts", headers=hdr, params=p, timeout=30)
                if r.status_code in (401, 403):
                    break                                  # المفاتيح لحساب ثاني (حقيقي/تجريبي)
                r.raise_for_status()
                js = r.json()
                for c in js.get("option_contracts") or []:
                    try:
                        out[c["symbol"]] = int(float(c.get("open_interest") or 0))
                    except (TypeError, ValueError):
                        out[c["symbol"]] = None
                tok = js.get("next_page_token")
                if not tok:
                    break
                p["page_token"] = tok
            if out:
                return out
        except Exception as e:
            log(f"صفقات الأوبشن: {sym}: العقود من {url}: {e}")
    out, tok = {}, None
    try:
        for _ in range(30):
            p = {"feed": "indicative", "limit": 1000, "expiration_date_gte": today.isoformat(),
                 "expiration_date_lte": d2.isoformat(), "strike_price_gte": f"{lo:.2f}",
                 "strike_price_lte": f"{hi:.2f}"}
            if tok:
                p["page_token"] = tok
            _alpaca_wait()
            js = _alpaca_data_get(f"/v1beta1/options/snapshots/{sym}", p)
            out.update({s: None for s in (js.get("snapshots") or {})})
            tok = js.get("next_page_token")
            if not tok:
                break
    except Exception as e:
        log(f"صفقات الأوبشن: {sym}: سناب شوت: {e}")
    return out


def _flow_side(price, bid, ask):
    """A = عند الأسك (شاري مستعجل)، B = عند البيد (بايع مستعجل)."""
    if not bid or not ask or ask < bid:
        return "?", "ما فيه سعر بيد/أسك"
    if price >= ask:
        return "A", "عند الأسك أو فوقه"
    if price <= bid:
        return "B", "عند البيد أو تحته"
    mid = (bid + ask) / 2
    if price > mid:
        return "AA", "أقرب للأسك"
    if price < mid:
        return "BB", "أقرب للبيد"
    return "M", "بالنص"


def _flow_sentiment(is_call, side):
    buy, sell = side in ("A", "AA"), side in ("B", "BB")
    if not (buy or sell):
        return "⚪ محايدة"
    return "🟢 صاعدة" if (is_call and buy) or (not is_call and sell) else "🔴 هابطة"


def _flow_message(sym, prints, spot, bid, ask, oi):
    """prints = [(وقت، سعر، عدد، بورصة)]"""
    root, exp, is_call, k = _flow_parse(sym)
    size = sum(p[2] for p in prints)
    prem = sum(p[1] * p[2] * 100 for p in prints)
    avg = prem / (size * 100)
    exch = sorted({str(p[3]) for p in prints})
    kind = "SWEEP 🧹" if len(exch) > 1 else ("SPLIT" if len(prints) > 1 else "BLOCK")
    side, side_txt = _flow_side(avg, bid, ask)
    t = pd.Timestamp(prints[0][0])
    t = t.tz_localize("UTC") if t.tzinfo is None else t
    dte = (exp - t.tz_convert(NY).date()).days
    L = [f"🐋 صفقة أوبشن كبيرة — ${root}",
         f"{'كول' if is_call else 'بوت'} {k:g} | انتهاء {exp} ({dte} يوم)",
         f"{size:,} عقد @ {avg:.2f} ({side} — {side_txt})",
         f"💰 البريميوم: {_fmt_usd(prem)}"]
    if bid and ask:
        L.append(f"بيد/أسك: {bid:.2f} / {ask:.2f}")
    if spot:
        diff = (spot - k) if is_call else (k - spot)
        L.append(f"السهم: {spot:.2f} — {'داخل المال' if diff > 0 else 'خارج المال'} بـ {abs(diff):.2f}"
                 f" ({abs(diff) / spot * 100:.1f}%)")
    L.append(f"النوع: {kind} ({len(prints)} تنفيذ، بورصات: {' '.join(exch)})")
    if oi is not None:
        L.append(f"العقود المفتوحة (أمس): {oi:,}")
        if size > oi:
            L.append("🆕 الحجم أكبر من المفتوح = غالباً فتح مركز جديد")
    L.append(f"القراءة: {_flow_sentiment(is_call, side)} (تقدير — ممكن يكون قفل مركز أو تحوّط)")
    L.append(f"🕒 {t.tz_convert(NY):%I:%M:%S %p} نيويورك | {t.tz_convert(LOCAL_TZ):%I:%M %p} توقيتك")
    return "\n".join(L)


def _flow_add(sym, t, price, size, exch):
    b = _FLOW_BUF.get(sym)
    if b is None:
        _FLOW_BUF[sym] = [time.monotonic(), [(t, price, size, exch)]]
    else:
        b[1].append((t, price, size, exch))


_FLOW_SENT = {"day": None, "contracts": set(), "per_sym": {}}


def _flow_worth(sym, prints, parsed, bid, ask):
    """فلتر "قليلة ومفيدة": يرجع (ينرسل؟، السبب لو لا)."""
    size = sum(p[2] for p in prints)
    prem = sum(p[1] * p[2] * 100 for p in prints)
    t = pd.Timestamp(prints[0][0])
    t = t.tz_localize("UTC") if t.tzinfo is None else t
    day = t.tz_convert(NY).date()
    if _FLOW_SENT["day"] != day:
        _FLOW_SENT.update(day=day, contracts=set(), per_sym={})
    if (parsed[1] - day).days < FLOW_MIN_DTE:
        return False, "عقد قريب الانتهاء"
    if FLOW_AGGRESSIVE_ONLY and _flow_side(prem / (size * 100), bid, ask)[0] not in ("A", "AA", "B", "BB"):
        return False, "مو مستعجلة (بالنص أو بدون بيد/أسك)"
    oi = _FLOW_OI.get(sym)
    if FLOW_OPEN_ONLY and prem < FLOW_HUGE_PREMIUM and (oi is None or size <= oi):
        return False, "مو فتح مركز جديد"
    if FLOW_ONE_PER_CONTRACT and sym in _FLOW_SENT["contracts"]:
        return False, "العقد انرسل اليوم"
    root = parsed[0]
    if FLOW_MAX_PER_SYMBOL_DAY and _FLOW_SENT["per_sym"].get(root, 0) >= FLOW_MAX_PER_SYMBOL_DAY:
        return False, "وصل حد السهم اليوم"
    return True, ""


def _flow_flush(force=False, quote_fn=None, spot_fn=None):
    """يرسل الصفقات اللي خلصت نافذة التجميع وبريميومها فوق الحد وتعدّت الفلتر. يرجع كم تنبيه."""
    quote_fn, spot_fn = quote_fn or _flow_quote, spot_fn or _flow_spot
    now, sent = time.monotonic(), 0
    for sym in [s for s, b in _FLOW_BUF.items() if force or now - b[0] >= FLOW_AGG_SEC]:
        _, prints = _FLOW_BUF.pop(sym)
        if sum(p[1] * p[2] * 100 for p in prints) < FLOW_MIN_PREMIUM:
            continue
        parsed = _flow_parse(sym)
        if not parsed:
            continue
        try:
            bid, ask = quote_fn(sym)
            ok, why = _flow_worth(sym, prints, parsed, bid, ask)
            if not ok:
                log(f"صفقات الأوبشن: {sym} {_fmt_usd(sum(p[1] * p[2] * 100 for p in prints))} — ما انرسلت: {why}")
                continue
            _FLOW_SENT["contracts"].add(sym)
            _FLOW_SENT["per_sym"][parsed[0]] = _FLOW_SENT["per_sym"].get(parsed[0], 0) + 1
            send_telegram(_flow_message(sym, prints, spot_fn(parsed[0]), bid, ask, _FLOW_OI.get(sym)),
                          kind="flow", sym=parsed[0])
            sent += 1
        except Exception as e:
            log(f"صفقات الأوبشن: تنبيه {sym}: {e}")
    return sent


def _flow_load():
    global _FLOW_SPOTS
    _FLOW_SPOTS = _flow_spots(FLOW_SYMBOLS)
    _FLOW_OI.clear()
    for s in FLOW_SYMBOLS:
        if s not in _FLOW_SPOTS:
            log(f"صفقات الأوبشن: {s}: ما لقيت سعر السهم")
            continue
        c = _flow_contracts(s, _FLOW_SPOTS[s])
        _FLOW_OI.update(c)
        log(f"صفقات الأوبشن: {s} {_FLOW_SPOTS[s]:.2f}: {len(c)} عقد")
    log(f"صفقات الأوبشن: المجموع {len(_FLOW_OI)} عقد")


def _flow_libs():
    """msgpack و websocket-client - لو مو مثبتة يثبتها لحاله."""
    try:
        import msgpack, websocket
    except ImportError:
        import subprocess
        log("صفقات الأوبشن: أثبّت websocket-client و msgpack ...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "websocket-client", "msgpack"], check=False)
        import msgpack, websocket
    return msgpack, websocket


class _FlowFatal(Exception):
    pass


def _flow_stream():
    """يفتح البث لين تخلص الجلسة أو ينقطع."""
    msgpack, websocket = _flow_libs()
    BIN = websocket.ABNF.OPCODE_BINARY
    ws = websocket.create_connection(f"wss://stream.data.alpaca.markets/v1beta1/{FLOW_FEED}", timeout=15,
                                     header=["Content-Type: application/msgpack"])
    try:
        def recv():
            data = ws.recv()
            if isinstance(data, str):
                data = data.encode()
            m = msgpack.unpackb(data, timestamp=3, raw=False)
            return m if isinstance(m, list) else [m]

        def check(msgs):
            for m in msgs:
                if m.get("T") == "error":
                    code, msg = m.get("code"), m.get("msg")
                    if code in (401, 402, 405, 406, 409):
                        raise _FlowFatal(f"{code} {msg}")
                    log(f"صفقات الأوبشن: خطأ من ألباكا {code} {msg}")

        recv()                                                     # connected
        ws.send(msgpack.packb({"action": "auth", "key": ALPACA_KEY, "secret": ALPACA_SECRET}), BIN)
        check(recv())
        syms = sorted(_FLOW_OI)
        for i in range(0, len(syms), FLOW_SUB_CHUNK):
            ws.send(msgpack.packb({"action": "subscribe", "trades": syms[i:i + FLOW_SUB_CHUNK]}), BIN)
        log(f"صفقات الأوبشن: ✅ البث شغال على {len(syms)} عقد ({FLOW_FEED}) - الحد {_fmt_usd(FLOW_MIN_PREMIUM)}")
        ws.settimeout(1)
        while _flow_session():
            try:
                msgs = recv()
            except websocket.WebSocketTimeoutException:
                msgs = []
            check(msgs)
            for m in msgs:
                if m.get("T") == "t":
                    _flow_add(m["S"], m.get("t") or datetime.now(timezone.utc), float(m["p"]),
                              int(m["s"]), m.get("x", "?"))
            _flow_flush()
        _flow_flush(force=True)
    finally:
        try:
            ws.close()
        except Exception:
            pass


def flow_run_forever():
    if not (ALPACA_KEY and ALPACA_SECRET):
        log("صفقات الأوبشن: ❌ يحتاج ALPACAAPIKEY و ALPACASECRETKEY - القسم مطفي")
        return
    log(f"صفقات الأوبشن الكبيرة: بدأ - {', '.join(FLOW_SYMBOLS)} | الحد {_fmt_usd(FLOW_MIN_PREMIUM)}")
    loaded_day, wait, warned = None, 5, set()
    while True:
        try:
            if not _flow_session():
                time.sleep(30)
                continue
            today = pd.Timestamp.now(tz=NY).date()
            if loaded_day != today or not _FLOW_OI:
                _flow_load()
                loaded_day = today
            if not _FLOW_OI:
                time.sleep(300)
                continue
            _flow_stream()
            wait = 5
        except _FlowFatal as e:
            log(f"صفقات الأوبشن: ألباكا رفض البث: {e}")
            if str(e)[:3] not in warned:
                warned.add(str(e)[:3])
                send_telegram("⚠️ صفقات الأوبشن الكبيرة واقفة: ألباكا رفض البث\n"
                              f"السبب: {e}\n"
                              "406 = فيه بوت ثاني فاتح بث أوبشن بنفس المفاتيح | "
                              "409 = الاشتراك ما فيه OPRA | 405 = عقود كثيرة (قلل الأسهم أو FLOW_MAX_DTE)")
            time.sleep(300)
        except Exception as e:
            log(f"صفقات الأوبشن: خطأ {e} - أعيد بعد {wait} ثانية")
            time.sleep(wait)
            wait = min(wait * 2, 300)


def flow_self_test():
    """python gap_scanner.py --flowtest — يجرب التجميع والرسالة على صفقات وهمية بدون نت."""
    global SHOW_SECTOR
    t = datetime(2026, 11, 27, 18, 13, 5, tzinfo=timezone.utc)
    assert _flow_parse("AAPL261127C00335000") == ("AAPL", datetime(2026, 11, 27).date(), True, 335.0)
    assert _flow_parse("GOOGL261204P00300500")[3] == 300.5
    _FLOW_OI.update({"AAPL261127C00335000": 576, "NVDA261218P00180000": 1200})
    _flow_add("AAPL261127C00335000", t, 23.28, 200, "C")      # 698 ألف = تحت الحد (مليون) ما تنرسل
    _flow_add("AAPL261127C00335000", t, 23.28, 100, "C")
    _flow_add("TSLA261218C00400000", t, 12.00, 1500, "C")     # 1.8 مليون بس بالنص = ما تنرسل
    _FLOW_OI["TSLA261218C00400000"] = 100
    _flow_add("NVDA261218P00180000", t, 6.10, 800, "C")       # سويب على الأسك وأكبر من المفتوح
    _flow_add("NVDA261218P00180000", t, 6.10, 600, "I")
    _flow_add("NVDA261218P00180000", t, 6.15, 400, "X")
    _flow_add("MSFT261218C00500000", t, 1.00, 5, "C")         # صغيرة = ما تنرسل
    quotes = {"AAPL261127C00335000": (21.90, 24.75), "NVDA261218P00180000": (5.95, 6.10),
              "TSLA261218C00400000": (11.50, 12.50)}
    saved, SHOW_SECTOR = SHOW_SECTOR, False
    try:
        n = _flow_flush(force=True, quote_fn=lambda s: quotes.get(s, (None, None)),
                        spot_fn=lambda r: {"AAPL": 358.99, "NVDA": 176.40, "TSLA": 390.0}[r])
    finally:
        SHOW_SECTOR = saved
    assert n == 1, n                                          # NVDA بس: 1.1 مليون + عند الأسك + فتح مركز
    _flow_add("NVDA261218P00180000", t, 6.10, 2000, "C")       # نفس العقد مرة ثانية = ما تنرسل
    assert _flow_flush(force=True, quote_fn=lambda s: quotes.get(s, (None, None)),
                       spot_fn=lambda r: 176.40) == 0
    print("✅ فلتر الأوبشن: تحت مليون / بالنص / نفس العقد مرتين = ما تنرسل")
    assert _flow_side(23.28, 21.90, 24.75)[0] == "BB" and _flow_side(6.10, 5.95, 6.10)[0] == "A"
    assert _flow_sentiment(True, "B") == "🔴 هابطة" and _flow_sentiment(False, "B") == "🟢 صاعدة"
    assert _flow_session(pd.Timestamp("2026-11-30 10:00", tz=NY))
    assert not _flow_session(pd.Timestamp("2026-11-28 10:00", tz=NY))       # سبت
    print("FLOW TEST OK")


# ================== (18) CISD + سحب سيولة + فير فاليو قاب - فريم 15 دقيقة ==================
def _cisd_regular(df):
    """شموع 15 دقيقة للجلسة الرسمية بس (9:30 - 4 نيويورك)، أيام الأسبوع."""
    if df is None or df.empty:
        return pd.DataFrame(columns=OHLC)
    df = to_ny(df)[OHLC]
    m = df.index.hour * 60 + df.index.minute
    return df[(m >= 9 * 60 + 30) & (m < 16 * 60) & (df.index.weekday < 5)]


def check_cisd(c, min_run=None, lookback=None, max_after=None):
    """آخر شمعة مقفلة (c.iloc[-1]) هي شمعة التأكيد؟ يرجع تفاصيل النموذج أو None.
    🟢: شموع حمراء ورا بعض → سحب تحت قاع الشموع اللي قبلها → صعود فيه FVG → إغلاق فوق افتتاح أول حمراء.
    🔴: بالعكس. كل النموذج من نفس اليوم."""
    min_run = min_run or CISD_MIN_RUN
    lookback = lookback or CISD_SWEEP_LOOKBACK
    max_after = max_after or CISD_MAX_AFTER
    n = len(c)
    if n < min_run + 3:
        return None
    O, H, L, C = (c[k].astype(float).to_numpy() for k in OHLC)
    days = [pd.Timestamp(x).date() for x in c.index]
    i = n - 1
    for bull in (True, False):
        w0 = max(0, i - max_after)
        win = range(w0, i)
        if not len(win):
            continue
        ext = min(win, key=lambda j: L[j]) if bull else max(win, key=lambda j: H[j])   # شمعة السحب
        if days[ext] != days[i]:
            continue
        against = (lambda j: C[j] < O[j]) if bull else (lambda j: C[j] > O[j])        # حمراء للصعودي
        k = ext if against(ext) else ext - 1
        if k < 0 or not against(k) or days[k] != days[i]:
            continue
        s = k
        while s - 1 >= 0 and against(s - 1) and days[s - 1] == days[i]:
            s -= 1
        run = k - s + 1
        if run < min_run:
            continue
        level = O[s]                                  # CISD = افتتاح أول شمعة بالسلسلة
        prior = range(max(0, s - lookback), s)
        if not len(prior):
            continue
        if bull:
            ref = min(L[j] for j in prior)
            if not L[ext] < ref:
                continue
            if not C[i] > level or any(C[j] > level for j in range(ext + 1, i)):
                continue                              # أول إغلاق فوق المستوى بس
            fvgs = [(H[j - 2], L[j], j) for j in range(ext + 2, i + 1) if L[j] > H[j - 2]]
        else:
            ref = max(H[j] for j in prior)
            if not H[ext] > ref:
                continue
            if not C[i] < level or any(C[j] < level for j in range(ext + 1, i)):
                continue
            fvgs = [(H[j], L[j - 2], j) for j in range(ext + 2, i + 1) if H[j] < L[j - 2]]
        if not fvgs:
            continue
        lo, hi, fj = max(fvgs, key=lambda f: f[1] - f[0])     # أكبر فير قاب بالحركة
        return {"side": "bull" if bull else "bear", "level": float(level), "run": run,
                "run_start": c.index[s], "sweep": float(L[ext] if bull else H[ext]), "ref": float(ref),
                "sweep_t": c.index[ext], "fvg": (float(lo), float(hi)), "fvg_t": c.index[fj],
                "close": float(C[i]), "open": float(O[i]), "t": c.index[i],
                "end": c.index[i] + pd.Timedelta(minutes=15)}
    return None


def _cisd_daily(df):
    """الشموع اليومية (الجلسة الرسمية) من شموع 15 دقيقة: DataFrame بفهرس التاريخ."""
    r = _cisd_regular(df)
    if r.empty:
        return r
    g = r.groupby(r.index.date)
    return pd.DataFrame({"Open": g["Open"].first(), "High": g["High"].max(),
                         "Low": g["Low"].min(), "Close": g["Close"].last()})


def cisd_levels(daily, today):
    """مستويات الدعم والمقاومة: اليوم السابق، الأسبوع السابق، ودعم/مقاومة يومي (قمم وقيعان واضحة).
    يرجع {"sup": [(الاسم، السعر)], "res": [(الاسم، السعر)]}"""
    d = daily[[x < today for x in daily.index]]
    out = {"sup": [], "res": []}
    if d.empty:
        return out
    pd_ = d.iloc[-1]
    out["sup"].append((f"قاع اليوم السابق ({d.index[-1]:%m-%d})", float(pd_["Low"])))
    out["res"].append((f"قمة اليوم السابق ({d.index[-1]:%m-%d})", float(pd_["High"])))
    wk0 = today - timedelta(days=today.weekday())
    pw = d[[wk0 - timedelta(days=7) <= x < wk0 for x in d.index]]
    if not pw.empty:
        out["sup"].append(("قاع الأسبوع السابق", float(pw["Low"].min())))
        out["res"].append(("قمة الأسبوع السابق", float(pw["High"].max())))
    lo, hi, idx = d["Low"].tolist(), d["High"].tolist(), list(d.index)
    for j in range(2, len(d) - 2):                       # قمة/قاع أعلى/أقل من الشمعتين قبلها وبعدها
        if lo[j] <= min(lo[j - 2:j] + lo[j + 1:j + 3]):
            out["sup"].append((f"دعم يومي ({idx[j]:%m-%d})", float(lo[j])))
        if hi[j] >= max(hi[j - 2:j] + hi[j + 1:j + 3]):
            out["res"].append((f"مقاومة يومي ({idx[j]:%m-%d})", float(hi[j])))
    return out


def cisd_near(r, levels):
    """المستويات اللي صار عندها السحب: [(الاسم، السعر)]، الأقرب أول."""
    x = r["sweep"]
    lst = levels["sup"] if r["side"] == "bull" else levels["res"]
    # قمة اليوم السابق اللي تحت السعر = دعم، وقاع اليوم السابق اللي فوقه = مقاومة
    lst = lst + [(n, p) for n, p in (levels["res"] if r["side"] == "bull" else levels["sup"])
                 if "اليوم السابق" in n or "الأسبوع السابق" in n]
    hits = []
    for name, px in lst:
        pierced = (x < px < r["level"]) if r["side"] == "bull" else (r["level"] < px < x)
        if abs(x / px - 1) * 100 <= CISD_NEAR_PCT or pierced:
            hits.append((name, px))
    seen, out = set(), []
    for name, px in sorted(hits, key=lambda h: abs(h[1] - x)):
        if round(px, 2) not in seen:
            seen.add(round(px, 2))
            out.append((name, px))
    return out[:3]


def cisd_message(t, r, near):
    bull = r["side"] == "bull"
    lt = lambda ts: pd.Timestamp(ts).tz_convert(LOCAL_TZ)
    lo, hi = r["fvg"]
    risk = abs(r["close"] - r["sweep"])
    L = [f"{'🟢 CISD صعودي' if bull else '🔴 CISD هبوطي'} — فريم 15 دقيقة",
         f"السهم: ${t}",
         (f"شموع حمراء: {r['run']} ورا بعض — افتتاح أولها (CISD): {r['level']:.2f}" if bull else
          f"شموع خضراء: {r['run']} ورا بعض — افتتاح أولها (CISD): {r['level']:.2f}"),
         (f"💧 سحب سيولة: نزل {r['sweep']:.2f} تحت قاع الشموع اللي قبله ({r['ref']:.2f})" if bull else
          f"💧 سحب سيولة: طلع {r['sweep']:.2f} فوق قمة الشموع اللي قبله ({r['ref']:.2f})"),
         f"FVG {'صاعد' if bull else 'هابط'}: {lo:.2f} ← {hi:.2f}",
         f"✅ التأكيد: شمعة قفلت {r['close']:.2f} {'فوق' if bull else 'تحت'} {r['level']:.2f}"]
    if near:
        L.append("📍 عند: " + " | ".join(f"{n} {p:.2f}" for n, p in near))
    else:
        L.append("📍 مو عند دعم/مقاومة يومي أو اليوم السابق")
    L.append(f"🛑 الوقف: {'قاع' if bull else 'قمة'} السحب {r['sweep']:.2f} "
             f"({risk / r['close'] * 100:.1f}%)")
    L.append(f"السحب {lt(r['sweep_t']):%H:%M} | التأكيد {lt(r['t']):%H:%M} (توقيتك)")
    return "\n".join(L)


def _cisd_bars(symbols, days):
    """شموع 15 دقيقة: ألباكا (SIP لحظي) وإذا ما رجع شي ياهو. يرجع {الرمز: DataFrame}."""
    now = pd.Timestamp.now(tz=NY)
    out = {}
    if ALPACA_KEY and ALPACA_SECRET:
        try:
            out = _i24_fetch_bars(symbols, now - pd.Timedelta(days=days), ALGO_FEED)
        except Exception as e:
            log(f"CISD: ألباكا: {e}")
    miss = [s for s in symbols if s not in out or out[s].empty]
    if miss:
        for t, df in download_batches(miss, 100, period=f"{min(days, 59)}d", interval="15m", prepost=False):
            out[t] = to_ny(df)[OHLC]
    return out


_CISD_LEVELS = {}      # الرمز -> (اليوم، المستويات)


def scan_cisd(symbols, sent, now=None, send=True, only_new=True):
    """يفحص آخر شمعة 15 دقيقة مقفلة. only_new=False = كل النماذج اليوم (للتجربة)."""
    now = now or pd.Timestamp.now(tz=NY)
    today = now.date()
    need_lv = [s for s in symbols if (_CISD_LEVELS.get(s) or (None,))[0] != today]
    if need_lv:
        for t, df in _cisd_bars(need_lv, 60).items():
            try:
                _CISD_LEVELS[t] = (today, cisd_levels(_cisd_daily(df), today))
            except Exception as e:
                log(f"CISD: مستويات {t}: {e}")
    hits = 0
    for t, df in _cisd_bars(symbols, 5).items():
        try:
            c = _cisd_regular(df)
            c = c[(c.index + pd.Timedelta(minutes=15)) <= now]          # المقفلة بس
            ends = range(len(c) - 1, len(c)) if only_new else range(len(c))
            for e in ends:
                part = c.iloc[:e + 1]
                if part.empty or pd.Timestamp(part.index[-1]).date() != today:
                    continue
                r = check_cisd(part)
                if not r:
                    continue
                if only_new and (now - r["end"]).total_seconds() / 60 > CISD_MAX_ALERT_DELAY_MIN:
                    continue
                key = f"{t}-cisd-{r['side']}-{r['t']}"
                if key in sent:
                    continue
                if only_new:
                    sent.add(key)
                    _append_line(CISD_SENT_FILE, key)
                near = cisd_near(r, (_CISD_LEVELS.get(t) or (None, {"sup": [], "res": []}))[1])
                msg = cisd_message(t, r, near)
                hits += 1
                if send:
                    send_telegram(msg if only_new else "🧪 تجربة\n" + msg, kind="cisd", sym=t)
                else:
                    print(msg + "\n")
        except Exception as e:
            log(f"CISD: {t}: خطأ - {e}")
    log(f"[{datetime.now():%H:%M}] CISD 15 دقيقة: {len(symbols)} سهم — {hits} تنبيه")
    return hits


def cisd_run_forever():
    symbols = CISD_SYMBOLS or stocks_only(WATCH_SYMBOLS)
    log(f"CISD 15 دقيقة: بدأ — {', '.join(symbols)} (وقت السوق الرسمي)")
    sent = _load_set(CISD_SENT_FILE)
    done = set()
    while True:
        try:
            now = pd.Timestamp.now(tz=NY)
            m = now.hour * 60 + now.minute
            if now.weekday() < 5 and 9 * 60 + 45 <= m <= 16 * 60 + 10:
                edge = now.floor("15min")
                for sec in CISD_SCAN_AFTER_SEC:
                    slot = edge + pd.Timedelta(seconds=sec)
                    if slot <= now < slot + pd.Timedelta(minutes=2) and slot not in done:
                        done.add(slot)
                        scan_cisd(symbols, sent, now)
                done = {x for x in done if now - x < pd.Timedelta(hours=2)}
        except Exception as e:
            log(f"CISD: خطأ {e}")
        time.sleep(15)


def cisd_self_test():
    """python gap_scanner.py --cisdtest — نفس نموذج AMZN بالصورة على شموع وهمية بدون نت."""
    bars = [  # (فتح، أعلى، أقل، إغلاق) - 15 دقيقة من 9:30
        (244.6, 244.9, 243.8, 244.0), (244.0, 244.3, 243.2, 243.4), (243.4, 243.8, 242.6, 242.8),
        (242.8, 243.0, 242.4, 242.6), (242.6, 243.0, 241.9, 242.4),
        (243.7, 243.9, 237.3, 237.9),                  # حمراء كبيرة (القاع اللي قبل = 237.3)
        (237.9, 241.2, 237.6, 241.0), (241.0, 242.3, 239.5, 241.3),
        (241.1, 241.1, 237.2, 237.4),                  # أول حمراء بالسلسلة — افتتاحها 241.10 (CISD)
        (237.6, 239.3, 236.4, 236.7),                  # حمراء ثانية
        (236.5, 237.0, 235.65, 236.7),                 # سحب تحت 237.3
        (236.7, 238.4, 236.6, 238.1), (238.1, 239.0, 237.7, 238.2),
        (238.2, 238.4, 237.3, 237.6),
        (237.6, 240.6, 239.5, 240.4),                  # فير قاب: 238.4 ← 240.2
        (240.4, 243.2, 240.2, 242.9),                  # يقفل فوق 241.10 = تنبيه
    ]
    idx = pd.date_range("2026-11-30 09:30", periods=len(bars), freq="15min", tz=NY)
    c = pd.DataFrame(bars, columns=OHLC, index=idx)
    for k in range(len(c) - 1):
        assert check_cisd(c.iloc[:k + 1]) is None or k == len(c) - 1, k
    r = check_cisd(c)
    assert r and r["side"] == "bull" and r["level"] == 241.1 and r["run"] == 2, r
    assert r["sweep"] == 235.65 and r["ref"] == 237.3 and r["fvg"] == (238.4, 240.2), r
    print("✅ صعودي: حمراوين (افتتاح 241.10) + سحب 235.65 تحت 237.30 + FVG + إغلاق 242.90 فوق 241.10")
    nofvg = c.copy()
    for row, low in ((12, 236.9), (14, 238.3), (15, 238.3)):
        nofvg.iloc[row, nofvg.columns.get_loc("Low")] = low
    assert check_cisd(nofvg) is None
    print("✅ بدون فير قاب = ما فيه تنبيه")
    nosw = c.copy(); nosw.iloc[10, nosw.columns.get_loc("Low")] = 237.4; nosw.iloc[9, nosw.columns.get_loc("Low")] = 237.35
    assert check_cisd(nosw) is None
    print("✅ ما سحب تحت قاع الشموع اللي قبله = ما فيه تنبيه")
    one = c.copy(); one.iloc[9, one.columns.get_loc("Close")] = 237.7     # شمعة حمراء وحدة بس
    one.iloc[9, one.columns.get_loc("Open")] = 237.5
    assert check_cisd(one) is None
    print("✅ شمعة حمراء وحدة = ما فيه تنبيه")
    flip = c.copy()                                    # هبوطي: نفس الشموع مقلوبة
    for col in OHLC:
        flip[col] = 500 - c[col]
    flip = flip.rename(columns={"High": "Low", "Low": "High"})[OHLC]
    rb = check_cisd(flip)
    assert rb and rb["side"] == "bear" and abs(rb["level"] - 258.9) < 1e-9, rb
    print("✅ هبوطي (مقلوب): خضراوين + سحب فوق القمة + FVG هابط + إغلاق تحت افتتاح أول خضراء")
    daily = pd.DataFrame({"Open": [240, 238, 239, 237, 236], "High": [242, 240, 241, 239, 245],
                          "Low": [237, 235.6, 237, 236.5, 236], "Close": [238, 239, 238, 238, 244]},
                         index=[datetime(2026, 11, d).date() for d in (20, 23, 24, 25, 26)])
    lv = cisd_levels(daily, datetime(2026, 11, 30).date())
    near = cisd_near(r, lv)
    assert near and near[0][1] == 235.6, near
    print(cisd_message("AMZN", r, near))
    print("CISD TEST OK")


# ================== (19) موجات إليوت - فريم يومي و4 ساعات - الأسهم الأمريكية 2 مليار وفوق ==================
#   يحدد القمم والقيعان (زيق زاق بمقدار ATR) ويطبق قواعد إليوت على آخر 5 نقاط:
#   📈 دافعة (Impulse): الموجة 2 ما تنزل تحت بداية 1 | 3 أطول من 1 | 4 ما تدخل منطقة 1
#   🔺 مثلث نهائي (Diagonal): 3 أقصر من 1 | 4 أقصر من 2 | 4 تدخل منطقة 1 (مثل MSTR)
#   التنبيهات (قائمة بعد كل فحص):
#     🟡 الموجة 4 الحين: السعر يصحح في منطقة الموجة 4 (مع أهداف الموجة 5 المتوقعة)
#     🚀 بدأت الموجة 5: قاع/قمة الموجة 4 تأكد والسعر رجع بالاتجاه
#     🏁 الموجة 5 وصلت الهدف: نهاية الموجة المتوقعة = انعكاس محتمل
#   صاعد ← كول | هابط ← بوت | تحديد الموجات بالكود تقريبي، تأكد من الشارت
ENABLE_ELLIOTT = True            # True = شغال | False = مطفي
ELL_DAILY = True                 # فريم يومي (يفحص بعد الإغلاق 4:35 العصر نيويورك)
ELL_4H = True                    # فريم 4 ساعات (9:30-1:30 و 1:30-4 نيويورك، يفحص 1:35 و 4:35)
ELL_WEEKLY = False               # فريم أسبوعي (مثل شارت MSTR) | True = يفحصه كل جمعة بعد الإغلاق
ELL_MIN_CAP = 2_000_000_000      # القيمة السوقية 2 مليار وفوق
ELL_MIN_PRICE = 5                # يشيل الأسهم تحت 5$
ELL_ZZ_ATR = 2.0                 # القمة/القاع يتأكد لما السعر يرجع عكسه كذا × ATR
ELL_ATR_LEN = 14
ELL_MAX_BARS = 300               # بداية النموذج (النقطة 0) خلال آخر كذا شمعة (يومي ≈ سنة)
ELL_W2_MIN = 0.236               # الموجة 2 تصحح من 23.6% لين أقل من 100% من الموجة 1
ELL_W4_MIN, ELL_W4_MAX = 0.236, 0.618          # الموجة 4 (دافعة): تصحيح 23.6%-61.8% من الموجة 3
ELL_DIAG_W4_MAX = 0.886                         # الموجة 4 (مثلث): لين 88.6%
ELL_DIAGONAL = True              # يدعم المثلث النهائي (Diagonal) | False = الدافعة بس
ELL_FRESH_BARS = 3               # الموجة 4 / نهاية 5: آخر قاع أو قمة خلال كذا شمعة — عشان ما ينبه على نماذج قديمة
ELL_W5_MAX_PROGRESS = 0.5        # "بدأت الموجة 5": ينبه لو السعر ما قطع أكثر من نص المسافة للهدف الرئيسي
ELL_PER_MSG = 8                  # كم سهم بكل رسالة
ELL_MAX_MSGS = 6                 # أقصى عدد رسايل لكل فحص (الأكبر قيمة سوقية أول)
ELL_SENT_FILE = os.path.join(os.environ.get("RAILWAY_VOLUME_MOUNT_PATH", "."), "elliott_sent.txt")
ELL_STATE_FILE = os.path.join(os.environ.get("RAILWAY_VOLUME_MOUNT_PATH", "."), "elliott_state.txt")
_ELL_CAPS = {}


def ell_universe():
    """الأسهم الأمريكية (ناسداك + نيويورك + أمكس) 2 مليار وفوق وسعرها فوق ELL_MIN_PRICE. يرجع [الرموز]."""
    caps = {}
    for ex in ("nasdaq", "nyse", "amex"):
        url = ("https://api.nasdaq.com/api/screener/stocks"
               f"?tableonly=true&limit=10000&exchange={ex}&download=true")
        try:
            r = requests.get(url, headers={**HEADERS, "Accept": "application/json"}, timeout=30)
            data = r.json().get("data") or {}
            for row in data.get("rows") or (data.get("table") or {}).get("rows") or []:
                sym = str(row.get("symbol", "")).strip().upper()
                cap, px = _to_number(row.get("marketCap")), _to_number(row.get("lastsale"))
                if sym.isalpha() and len(sym) <= 5 and cap >= ELL_MIN_CAP and px >= ELL_MIN_PRICE:
                    caps[sym] = cap
        except Exception as e:
            log(f"إليوت: ما قدرت أجيب أسهم {ex.upper()}: {e}")
    if not caps:
        log("إليوت: السكرينر ما رد - أفحص قائمة المراقبة بداله")
        return stocks_only(WATCH_SYMBOLS)
    _ELL_CAPS.clear()
    _ELL_CAPS.update(caps)
    return sorted(caps, key=lambda s_: -caps[s_])


def ell_zigzag(h, l, c, mult=None, n_atr=None):
    """قمم وقيعان: النقطة تتأكد لما السعر يرجع عكسها mult × ATR.
    يرجع (المؤكدة [(index, السعر، "H"/"L")]، الحالية اللي للحين تتكون (index, السعر، النوع) أو None)."""
    mult = mult or ELL_ZZ_ATR
    n_atr = n_atr or ELL_ATR_LEN
    n = len(c)
    if n < n_atr + 5:
        return [], None
    tr = [h[0] - l[0]] + [max(h[i] - l[i], abs(h[i] - c[i - 1]), abs(l[i] - c[i - 1])) for i in range(1, n)]
    atr = pd.Series(tr).rolling(n_atr, min_periods=1).mean().tolist()
    piv, d = [], 0                       # d: 1 = نطلع (ندوّر قمة) | -1 = ننزل (ندوّر قاع) | 0 = ما تحدد
    hi_i = lo_i = ext = 0
    amin = lambda a, b: min(range(a, b + 1), key=lambda k: l[k])
    amax = lambda a, b: max(range(a, b + 1), key=lambda k: h[k])
    for i in range(1, n):
        th = mult * atr[i]
        if d == 0:
            if h[i] > h[hi_i]:
                hi_i = i
            if l[i] < l[lo_i]:
                lo_i = i
            if lo_i < i and h[i] - l[lo_i] >= th:
                piv.append((lo_i, l[lo_i], "L")); d, ext = 1, amax(lo_i + 1, i)
            elif hi_i < i and h[hi_i] - l[i] >= th:
                piv.append((hi_i, h[hi_i], "H")); d, ext = -1, amin(hi_i + 1, i)
        elif d == 1:
            if h[i] > h[ext]:
                ext = i
            elif h[ext] - l[i] >= th:            # رجع من القمة بمقدار كافي = القمة تأكدت
                piv.append((ext, h[ext], "H")); d, ext = -1, amin(ext + 1, i)
        else:
            if l[i] < l[ext]:
                ext = i
            elif h[i] - l[ext] >= th:            # رجع من القاع بمقدار كافي = القاع تأكد
                piv.append((ext, l[ext], "L")); d, ext = 1, amax(ext + 1, i)
    tent = None
    if d == 1:
        tent = (ext, h[ext], "H")
    elif d == -1:
        tent = (ext, l[ext], "L")
    return piv, tent


def _ell_rules(p):
    """p = أسعار النقاط 0-4 لموجة صاعدة. يرجع ("impulse"/"diagonal"، نسبة الموجة 2، نسبة الموجة 4) أو None."""
    p0, p1, p2, p3, p4 = p
    w1, w2, w3, w4 = p1 - p0, p1 - p2, p3 - p2, p3 - p4
    if min(w1, w2, w3, w4) <= 0 or not (p2 > p0 and p3 > p1 and p4 > p2):
        return None
    r2, r4 = w2 / w1, w4 / w3
    if not (ELL_W2_MIN <= r2 < 1):
        return None
    if p4 > p1 and w3 >= w1 and ELL_W4_MIN <= r4 <= ELL_W4_MAX:
        return "impulse", r2, r4
    if ELL_DIAGONAL and w3 < w1 and w4 < w2 and p4 <= p1 and ELL_W4_MIN <= r4 <= ELL_DIAG_W4_MAX:
        return "diagonal", r2, r4
    return None


def ell_targets(kind, p):
    """أهداف الموجة 5 (موجة صاعدة) من نهاية الموجة 4 — بالترتيب."""
    p0, p1, p2, p3, p4 = p
    w1, w3 = p1 - p0, p3 - p2
    if kind == "impulse":
        t = [("0.618 × الموجة 1", p4 + 0.618 * w1), ("= الموجة 1", p4 + w1),
             ("0.618 × (0←3)", p4 + 0.618 * (p3 - p0))]
    else:                                                     # المثلث: الموجة 5 أقصر من 3
        t = [("0.618 × الموجة 3", p4 + 0.618 * w3), ("= الموجة 3 (أقصى)", p4 + w3)]
    out = []
    for name, px in sorted(t, key=lambda x: x[1]):
        if not out or abs(px - out[-1][1]) > abs(px) * 0.003:
            out.append((name, px))
    return out


def ell_check(df):
    """df = شموع (Open/High/Low/Close) بالترتيب. يرجع [نماذج] على آخر شمعة:
    {"side": "bull"/"bear", "stage": "w4"/"w5"/"w5end", "kind", "pts": [(الوقت، السعر)×5]، "targets", ...}"""
    h0, l0, c0 = (df[k].astype(float).tolist() for k in ("High", "Low", "Close"))
    n = len(c0)
    out = []
    for bull in (True, False):
        # الهابط = نفس الحساب على الأسعار مقلوبة
        h, l, c = (h0, l0, c0) if bull else ([-x for x in l0], [-x for x in h0], [-x for x in c0])
        piv, tent = ell_zigzag(h, l, c)
        if tent is None:
            continue
        sign = 1 if bull else -1
        cand = []
        if tent[2] == "L" and len(piv) >= 4 and [x[2] for x in piv[-4:]] == ["L", "H", "L", "H"]:
            cand.append(("w4", piv[-4:] + [tent]))            # الموجة 4 للحين تتكون
        if tent[2] == "H" and len(piv) >= 5 and [x[2] for x in piv[-5:]] == ["L", "H", "L", "H", "L"]:
            cand.append(("w5", piv[-5:]))                     # الموجة 4 تأكدت، والموجة 5 شغالة
        for stage, pts in cand:
            if pts[0][0] < n - ELL_MAX_BARS:
                continue
            prices = [x[1] for x in pts]
            rule = _ell_rules(prices)
            if not rule:
                continue
            kind, r2, r4 = rule
            tg = ell_targets(kind, prices)
            last = c[-1]
            res = {"side": "bull" if bull else "bear", "kind": kind, "r2": r2, "r4": r4,
                   "pts": [(df.index[i], sign * px) for i, px, _ in pts],
                   "targets": [(nm, sign * px) for nm, px in tg], "price": c0[-1], "t": df.index[-1]}
            if stage == "w4":
                if n - 1 - pts[4][0] > ELL_FRESH_BARS:         # الموجة 4 ما تحركت من فترة
                    continue
                if last < prices[4] or last > prices[3]:
                    continue
                res["stage"] = "w4"
                res["inval"] = sign * (prices[1] if kind == "impulse" else prices[2])
            else:
                top = tent[1]                                  # أعلى نقطة بالموجة 5 للحين
                main = _ell_main_target(kind, tg)
                res["main"] = sign * main
                if top >= main:
                    if n - 1 - tent[0] > ELL_FRESH_BARS:
                        continue
                    res["stage"] = "w5end"                     # وصلت الهدف الأخير
                elif (last - prices[4]) <= ELL_W5_MAX_PROGRESS * (main - prices[4]):
                    res["stage"] = "w5"                        # الموجة 5 بأولها (ما قطعت نص المسافة للهدف)
                else:
                    continue
                res["inval"] = sign * prices[4]
                res["w5_so_far"] = sign * top
            out.append(res)
    return out


def _ell_main_target(kind, tg):
    """الهدف الرئيسي للموجة 5: الدافعة = طول الموجة 1 | المثلث = طول الموجة 3 (أقصى شي)."""
    want = "= الموجة 1" if kind == "impulse" else "= الموجة 3"
    return next((px for nm, px in tg if nm.startswith(want)), tg[-1][1])


_ELL_STAGE_TXT = {"w4": "🟡 الموجة 4 الحين (تصحيح)", "w5": "🚀 بدأت الموجة 5", "w5end": "🏁 الموجة 5 وصلت الهدف"}


def _ell_line(i, t, r, frame):
    bull = r["side"] == "bull"
    lt = lambda x: f"{pd.Timestamp(x):%m-%d}"
    cap = _ELL_CAPS.get(t)
    kind = "دافعة" if r["kind"] == "impulse" else "مثلث نهائي"
    head = (f"{i}) ${t}{sec_tag(t)}" + (f" ({cap / 1e9:,.1f} مليار)" if cap else "")
            + f" — {'🟢 صاعد ← كول' if bull else '🔴 هابط ← بوت'} — {kind}")
    pts = " → ".join(f"{k}) {px:.2f}" + (f" ({lt(ts)})" if k in (0, 4) else "")
                     for k, (ts, px) in enumerate(r["pts"]))
    L = [head, pts + f" | الحين {r['price']:.2f}"]
    if r["stage"] == "w4":
        L.append(f"تصحيح الموجة 4: {r['r4'] * 100:.0f}% من الموجة 3 — الإلغاء: "
                 f"{'تحت' if bull else 'فوق'} {r['inval']:.2f}")
        L.append("🎯 أهداف الموجة 5 (لو الموجة 4 خلصت هنا): "
                 + " | ".join(f"{px:.2f}" for _, px in r["targets"]))
    elif r["stage"] == "w5":
        L.append(f"🎯 أهداف الموجة 5: " + " | ".join(f"{px:.2f} ({nm})" for nm, px in r["targets"])
                 + f" — الرئيسي {r['main']:.2f}")
        L.append(f"🛑 الإلغاء: {'تحت' if bull else 'فوق'} قاع الموجة 4 {r['inval']:.2f}"
                 if bull else f"🛑 الإلغاء: فوق قمة الموجة 4 {r['inval']:.2f}")
    else:
        L.append(f"الموجة 5 وصلت {r['w5_so_far']:.2f} (الهدف الرئيسي {r['main']:.2f}) — "
                 f"نهاية النموذج، انعكاس {'هابط' if bull else 'صاعد'} محتمل")
    return "\n".join(L)


def ell_scan(symbols, frame):
    """frame = "1d" / "4h" / "1wk". يرجع [(الرمز، النموذج)]."""
    hits = []
    if frame == "4h":
        src = download_batches(symbols, 100, period="6mo", interval="60m", prepost=False)
    else:
        src = download_batches(symbols, 100, period="5y" if frame == "1wk" else "2y",
                               interval=frame, prepost=False)
    now = pd.Timestamp.now(tz=NY)
    for t, df in src:
        try:
            df = df.dropna(subset=OHLC)
            if frame == "4h":
                df = to_frame(to_ny(df)[OHLC], 240, session=(9 * 60 + 30, 16 * 60))
                df = df[(df["end"] <= now).values]                # المقفلة بس
            if len(df) < 40:
                continue
            for r in ell_check(df):
                hits.append((t, r))
        except Exception as e:
            log(f"إليوت: {t}: {e}")
    free_memory()
    return hits


def ell_send(frame, hits, sent, prefix=""):
    """قائمة وحدة لكل فحص (الجديد بس). مرتبة: الموجة 5 بدأت، الموجة 4، وصلت الهدف — الأكبر قيمة أول."""
    fr = {"1d": "يومي", "4h": "4 ساعات", "1wk": "أسبوعي"}[frame]
    new = []
    for t, r in hits:
        key = f"{t}-{frame}-{r['side']}-{r['stage']}-{pd.Timestamp(r['pts'][0][0]):%Y%m%d}"
        if key in sent:
            continue
        sent.add(key)
        _append_line(ELL_SENT_FILE, key)
        new.append((t, r))
    if not new:
        log(f"إليوت ({fr}): ما فيه نماذج جديدة")
        return 0
    order = {"w5": 0, "w4": 1, "w5end": 2}
    new.sort(key=lambda x: (order[x[1]["stage"]], -(_ELL_CAPS.get(x[0]) or 0)))
    total = len(new)
    new = new[:ELL_PER_MSG * ELL_MAX_MSGS]
    head = (f"{prefix}🌊 موجات إليوت — فريم {fr}\n"
            "الأسهم الأمريكية 2 مليار وفوق | دافعة أو مثلث نهائي (Diagonal)\n"
            + " | ".join(f"{_ELL_STAGE_TXT[s_]}: {sum(1 for _, r in new if r['stage'] == s_)}"
                         for s_ in ("w5", "w4", "w5end"))
            + "\n⚠️ تحديد الموجات بالكود تقريبي — تأكد من الشارت")
    if total > len(new):
        head += f"\n(طلع {total} — هذي أكبر {len(new)} قيمة سوقية)"
    lines, cur_stage = [], None
    for i, (t, r) in enumerate(new, 1):
        if r["stage"] != cur_stage:
            cur_stage = r["stage"]
            lines.append(_ELL_STAGE_TXT[cur_stage])
        lines.append(_ell_line(i, t, r, fr))
    groups, cur, cnt = [], [], 0
    for ln in lines:
        cur.append(ln)
        cnt += ln[:1].isdigit()
        if cnt >= ELL_PER_MSG:
            groups.append(cur); cur, cnt = [], 0
    if cur:
        groups.append(cur)
    for i, g in enumerate(groups, 1):
        body = "\n\n".join(g)
        send_telegram(((head + "\n\n") if i == 1 else "") + body
                      + (f"\n\n({i}/{len(groups)})" if len(groups) > 1 else ""), kind="elliott")
        time.sleep(1)
    log(f"[{datetime.now():%H:%M}] إليوت ({fr}): {len(new)} نموذج جديد")
    return len(new)


def _ell_slots(now):
    """الفحوصات اللي جا وقتها: [(المفتاح، الفريم)]. 4 ساعات: 1:35 و 4:35 | يومي: 4:35 | أسبوعي: الجمعة 4:40."""
    if now.weekday() >= 5:
        return []
    out = []
    hm = (now.hour, now.minute)
    if ELL_4H:
        for a in ((13, 35), (16, 35)):
            if a <= hm < (a[0] + 2, a[1]):
                out.append((f"{now.date()}-4h-{a[0]}", "4h"))
    if ELL_DAILY and (16, 35) <= hm < (20, 0):
        out.append((f"{now.date()}-1d", "1d"))
    if ELL_WEEKLY and now.weekday() == 4 and (16, 40) <= hm < (20, 0):
        out.append((f"{now.date()}-1wk", "1wk"))
    return out


def elliott_run_forever():
    log("موجات إليوت: بدأ — " + " + ".join(n for on, n in ((ELL_DAILY, "يومي"), (ELL_4H, "4 ساعات"),
                                                              (ELL_WEEKLY, "أسبوعي")) if on)
        + f" | الأسهم {ELL_MIN_CAP / 1e9:g} مليار وفوق")
    sent = _load_set(ELL_SENT_FILE)
    done = _load_set(ELL_STATE_FILE)
    universe, uni_day = [], None
    while True:
        try:
            now = pd.Timestamp.now(tz=NY)
            for key, frame in _ell_slots(now):
                if key in done:
                    continue
                done.add(key)
                _append_line(ELL_STATE_FILE, key)
                if uni_day != now.date() or not universe:
                    universe, uni_day = ell_universe(), now.date()
                    log(f"إليوت: {len(universe)} سهم")
                ell_send(frame, ell_scan(universe, frame), sent)
        except Exception as e:
            log(f"إليوت: خطأ {e}")
        time.sleep(60)


def elliott_self_test():
    """python gap_scanner.py --elliotttest — يجرب النموذج على شموع وهمية بدون نت (مثل شارت MSTR)."""
    def path(points, bars=12):
        rows = []
        for (a, b) in zip(points, points[1:]):
            for k in range(bars):
                x0 = a + (b - a) * k / bars
                x1 = a + (b - a) * (k + 1) / bars
                rows.append((x0, max(x0, x1) + 0.3, min(x0, x1) - 0.3, x1))
        idx = pd.date_range("2026-01-05", periods=len(rows), freq="B")
        return pd.DataFrame(rows, columns=OHLC, index=idx)
    # 🔴 مثلث هابط مثل MSTR: 0=245 → 1=108 → 2=200 → 3=90 → 4=170 → والحين نازل (الموجة 5)
    df = path([245, 108, 200, 90, 170, 100]).iloc[:54]        # الحين 135 نازل من 170
    got = ell_check(df)
    r = next((x for x in got if x["side"] == "bear"), None)
    assert r and r["kind"] == "diagonal" and r["stage"] == "w5", got
    t = [px for _, px in r["targets"]]
    assert abs(t[-1] - 60.3) < 2, t                  # 170 - 110 ≈ 60 (رسمتك 57.89)
    print(f"✅ MSTR: مثلث هابط، بدأت الموجة 5 — الأهداف {' | '.join(f'{x:.2f}' for x in t)}")
    # 🟢 دافعة صاعدة والموجة 4 الحين: 0=100 → 1=130 → 2=115 → 3=170 → 4 تصحيح لين 155
    df2 = path([100, 130, 115, 170, 155])
    r2 = next((x for x in ell_check(df2) if x["side"] == "bull"), None)
    assert r2 and r2["kind"] == "impulse" and r2["stage"] == "w4", ell_check(df2)
    print(f"✅ دافعة صاعدة: الموجة 4 الحين (تصحيح {r2['r4'] * 100:.0f}%) — أهداف الموجة 5 "
          + " | ".join(f"{px:.2f}" for _, px in r2["targets"]))
    # ❌ الموجة 2 نزلت تحت بداية 1 = مو إليوت
    assert not [x for x in ell_check(path([100, 130, 95, 170, 155])) if x["side"] == "bull"]
    print("✅ الموجة 2 تحت بداية 1 = ما فيه نموذج")
    # 🏁 الموجة 5 وصلت الهدف
    df3 = path([100, 130, 115, 170, 155, 200]).iloc[:57]     # الموجة 5 وصلت 188.8 (فوق الهدف الرئيسي 185.3)
    r3 = next((x for x in ell_check(df3) if x["side"] == "bull"), None)
    assert r3 and r3["stage"] == "w5end", ell_check(df3)
    print("✅ الموجة 5 وصلت الهدف = تنبيه نهاية النموذج")
    global SHOW_SECTOR
    saved, SHOW_SECTOR = SHOW_SECTOR, False
    try:
        print(_ell_line(1, "MSTR", r, "يومي"))
        print(_ell_line(2, "TEST", r2, "يومي"))
    finally:
        SHOW_SECTOR = saved
    print("ELLIOTT TEST OK")


def main():
    if "--algotest" in sys.argv:
        algo_self_test()
        return
    if "--pwltest" in sys.argv:
        pwl_self_test()
        return
    if "--pd1dtest" in sys.argv:
        pd1d_self_test()
        return
    if "--pd1dnow" in sys.argv:   # تجربة حقيقية: python short_bot.py --pd1dnow [--send] [NVDA ...]
        _load_chats()
        syms = [a.upper() for a in sys.argv[1:] if not a.startswith("--")] or list(WATCH_SYMBOLS)
        if PD1D_SWEEP_RULES:
            day, hits, ready = pd1d_sweep_scan(syms)
            if "--send" in sys.argv:
                pd1d_sweep_send(day, hits, prefix="🧪 تجربة\n")
            else:
                for i, h in enumerate(hits, 1):
                    print(_pd1d_sweep_line(i, *h) + "\n")
                print(f"{day}: {len(hits)} سحب من {ready} سهم")
            return
        day, hits, ready = pd1d_scan(syms)
        if "--send" in sys.argv:
            pd1d_send(day, hits, prefix="🧪 تجربة\n")
        else:
            for t, s, r in hits:
                print(_pd1d_line(t, s, r) + "\n")
            print(f"{day}: {len(hits)} سحب من {ready} سهم")
        return
    if "--pw4hnow" in sys.argv:   # تجربة حقيقية: python short_bot.py --pw4hnow [--send]
        _load_chats()
        pw4h_now(list(WATCH_SYMBOLS), send="--send" in sys.argv)
        return
    if "--frimontest" in sys.argv:
        frimon_self_test()
        return
    if "--wkopttest" in sys.argv:
        wkopt_self_test()
        return
    if "--ifvgtest" in sys.argv:
        ifvg_self_test()
        return
    if "--frihitest" in sys.argv:
        frihi_self_test()
        return
    if "--frihinow" in sys.argv:   # تجربة حقيقية: python short_bot.py --frihinow [--send] [NVDA ...]
        _load_chats()
        syms = [a.upper() for a in sys.argv[1:] if not a.startswith("--")] or frihi_universe()
        mon = frihi_last_monday()
        hits, ready = frihi_scan(syms, mon)
        if "--send" in sys.argv:
            frihi_send(mon, hits, prefix="🧪 تجربة\n")
        else:
            for i, (t, r) in enumerate(sorted(hits, key=lambda x: -x[1]["depth"]), 1):
                print(_frihi_line(i, t, r) + "\n")
            print(f"{mon}: {len(hits)} سهم من {ready}")
        return
    if "--gextest" in sys.argv:
        gex_self_test()
        return
    if "--gexnow" in sys.argv:    # تجربة حقيقية: python short_bot.py --gexnow [--send] [NVDA SPY ...]
        _load_chats()
        syms = [a.upper() for a in sys.argv[1:] if not a.startswith("--")] or GEX_SYMBOLS or list(WATCH_SYMBOLS)
        if "--send" in sys.argv:
            gex_daily_send(syms, prefix="🧪 تجربة\n")
        else:
            lines, miss = gex_daily_lines(syms)
            print("\n\n".join(lines) + (f"\n\nما فيه بيانات: {' '.join(miss)}" if miss else ""))
        return
    if "--ifvg24test" in sys.argv:
        ifvg24_self_test()
        return
    if "--flowtest" in sys.argv:
        flow_self_test()
        return
    if "--elliotttest" in sys.argv:
        elliott_self_test()
        return
    if "--elliottnow" in sys.argv:   # تجربة حقيقية: python gap_scanner.py --elliottnow [--4h|--1wk] [--send] [MSTR ...]
        _load_chats()
        frame = "4h" if "--4h" in sys.argv else "1wk" if "--1wk" in sys.argv else "1d"
        syms = [a.upper() for a in sys.argv[1:] if not a.startswith("--")] or ell_universe()
        hits = ell_scan(syms, frame)
        if "--send" in sys.argv:
            ell_send(frame, hits, set(), prefix="🧪 تجربة\n")
        else:
            for i, (t, r) in enumerate(hits, 1):
                print(_ell_line(i, t, r, frame) + "\n")
            print(f"{len(hits)} نموذج من {len(syms)} سهم")
        return
    if "--cisdtest" in sys.argv:
        cisd_self_test()
        return
    if "--cisdnow" in sys.argv:   # تجربة حقيقية: python gap_scanner.py --cisdnow [--send] [AMZN ...]
        _load_chats()
        syms = [a.upper() for a in sys.argv[1:] if not a.startswith("--")] or CISD_SYMBOLS or stocks_only(WATCH_SYMBOLS)
        scan_cisd(syms, set(), send="--send" in sys.argv, only_new=False)
        return
    once = "--once" in sys.argv
    _load_chats()
    discover_groups()
    log(f"التنبيهات بتروح لـ {len(CHATS)} محادثة: {', '.join(CHATS) or 'ولا وحدة'}")
    if TEST_ON_START and not once:
        pw4h = [n for on, n in ((ENABLE_PWL_4H, "دعم"), (ENABLE_PWH_4H, "مقاومة")) if on]
        pw4h_txt = (f" + سحب {' و'.join(pw4h)} الأسبوع السابق 4 ساعات (كول/بوت، {len(WATCH_SYMBOLS)} رمز)"
                    if pw4h else "")
        pd1h = [n for on, n in ((ENABLE_PDL_1H, "دعم"), (ENABLE_PDH_1H, "مقاومة")) if on]
        if pd1h:
            pw4h_txt += f" + سحب {' و'.join(pd1h)} اليوم السابق فريم ساعة (ذيل بس)"
        if ENABLE_PD1D:
            pw4h_txt += (" + قائمة سحب السيولة (يومي 15 دقيقة + أسبوعي ساعة، بعد الأفتر)" if PD1D_SWEEP_RULES
                         else " + قائمة سحب قمة/قاع أمس (إغلاق يومي، كل يوم بعد الإغلاق)")
        if ENABLE_WKOPT:
            pw4h_txt += (f" + سحب السيولة الأسبوعي 4 ساعات مع عقد (الأسهم {WKOPT_MIN_PRICE}$-{WKOPT_MAX_PRICE}$، "
                         "تنبيه واحد لكل سهم بالأسبوع)")
        if ENABLE_IFVG and (ENABLE_IFVG_1H or ENABLE_IFVG_4H):
            fr = [n for on, n in ((ENABLE_IFVG_1H, "ساعة"), (ENABLE_IFVG_4H, "4 ساعات")) if on]
            pw4h_txt += f" + الإنفيرجن IFVG فريم {' و'.join(fr)} ({len(WATCH_SYMBOLS)} رمز)"
        if ENABLE_IFVG24 and (ENABLE_IFVG24_1H or ENABLE_IFVG24_4H):
            fr = [n for on, n in ((ENABLE_IFVG24_1H, "ساعة"), (ENABLE_IFVG24_4H, "4 ساعات")) if on]
            pw4h_txt += f" + الإنفيرجن 24 ساعة فريم {' و'.join(fr)}"
        if ENABLE_FRIHI:
            pw4h_txt += " + قائمة الاثنين (سحب قمة الجمعة وإغلاق تحتها، بعد الإغلاق)"
        if ENABLE_ELLIOTT:
            pw4h_txt += (" + موجات إليوت (" + " و".join(n for on, n in ((ELL_DAILY, "يومي"), (ELL_4H, "4 ساعات"),
                                                                       (ELL_WEEKLY, "أسبوعي")) if on)
                         + f"، {ELL_MIN_CAP / 1e9:g} مليار وفوق)")
        send_telegram("🧪 رسالة اختبار - بوت الشورت اشتغل\n"
                      "الأقسام: " + " + ".join(n for on, n in (
                          (ENABLE_ALGO and ALGO_BIG, "خوارزميات الأسهم الكبيرة"),
                          (ENABLE_ALGO and ALGO_BIG and ALGO_ICE, "الآيس بيرغ"),
                          (ENABLE_FRIMON, "سحب الجمعة/الاثنين (كول)"),
                          (ENABLE_CISD, f"CISD 15 دقيقة ({len(CISD_SYMBOLS or stocks_only(WATCH_SYMBOLS))} سهم)"),
                          (ENABLE_FLOW and ENABLE_ALGO,
                           f"صفقات الأوبشن الكبيرة ({len(FLOW_SYMBOLS)} سهم، {_fmt_usd(FLOW_MIN_PREMIUM)} وفوق)"),
                          (ENABLE_RSPLIT_SHORT, "التجزئة العكسية")) if on)
                      + (f" + تقرير القاما اليومي ({len(GEX_SYMBOLS or WATCH_SYMBOLS)} رمز، "
                         f"{GEX_DAILY_AT_NY[0]}:{GEX_DAILY_AT_NY[1]:02d} نيويورك)" if ENABLE_GEX_DAILY else "")
                      + f"{pw4h_txt}\n"
                      f"الوقت: {pd.Timestamp.now(tz=LOCAL_TZ):%Y-%m-%d %H:%M} (توقيتك)")
    if not once:
        start_algo_thread()
        if ENABLE_FRIMON:        # (11) سحب قمة الجمعة/الاثنين + دعم الأسبوع السابق → كول
            threading.Thread(target=frimon_run_forever, daemon=True, name="frimon").start()
        if ENABLE_IFVG24 and (ENABLE_IFVG24_1H or ENABLE_IFVG24_4H):   # (1-24) الإنفيرجن على 24 ساعة
            threading.Thread(target=ifvg24_run_forever, daemon=True, name="ifvg24").start()
        if ENABLE_CISD:          # (18) CISD + سحب سيولة + فير قاب - 15 دقيقة
            threading.Thread(target=cisd_run_forever, daemon=True, name="cisd").start()
        if ENABLE_ELLIOTT:       # (19) موجات إليوت - يومي و4 ساعات - 2 مليار وفوق
            threading.Thread(target=elliott_run_forever, daemon=True, name="elliott").start()
        if ENABLE_FLOW:          # (17) صفقات الأوبشن الكبيرة (بث ألباكا)
            threading.Thread(target=flow_run_forever, daemon=True, name="flow").start()

    pwl_last = 0.0
    ifvg_last = None
    was_open = None
    gap_sent = _load_set(GAP_SENT_FILE)       # مفاتيح تنبيهات سحب الأسبوع السابق (4 ساعات)
    rsplit_new_sent = _load_set(RSPLIT_NEW_FILE)
    rsplit_state = _rsplit_state()

    while True:
        discover_groups()

        # (1ك-2) سحب سيولة دعم ومقاومة الأسبوع السابق - فريم 4 ساعات - كل 5 دقايق وقت السوق
        # + (1ي) سحب دعم ومقاومة اليوم السابق - فريم ساعة (نفس الفحص ونفس البيانات)
        if (ENABLE_PWL_4H or ENABLE_PWH_4H or ENABLE_WKOPT or ENABLE_PDL_1H or ENABLE_PDH_1H
                or ENABLE_PML_4H or ENABLE_PMH_4H) \
                and (once or us_market_open()) \
                and time.time() - pwl_last >= PWL_EVERY_MIN * 60:
            scan_pwl_4h(list(WATCH_SYMBOLS), gap_sent)
            pwl_last = time.time()

        # (1) الإنفيرجن IFVG - فريم ساعة و4 ساعات - بعد إغلاق كل ساعة بدقيقة
        if ENABLE_IFVG and (ENABLE_IFVG_1H or ENABLE_IFVG_4H):
            now_ny = pd.Timestamp.now(tz=NY)
            slot = ifvg_scan_due(now_ny, ifvg_last)
            if once or (slot is not None and us_market_open(now_ny, overnight=False)):
                scan_ifvg(list(WATCH_SYMBOLS), gap_sent, now_ny)
                ifvg_last = slot or now_ny

        # (15) تقرير القاما اليومي - قبل الافتتاح، مرة باليوم (بخيط لحاله)
        if not once:
            gex_daily_maybe_start()
            # (1ي-2) قائمة سحب قمة/قاع أمس - أول ما يشتغل + كل يوم بعد الإغلاق (بخيط لحاله)
            pd1d_maybe_start(list(WATCH_SYMBOLS))

        # (16) قائمة الاثنين: سحب قمة الجمعة وإغلاق تحتها - كل اثنين بعد الإغلاق (بخيط لحاله)
        if not once:
            frihi_maybe_start()

        # (4ب) التجزئة العكسية - الجديد كل يوم، وقائمة كل جمعة
        if ENABLE_RSPLIT_SHORT:
            rsplit_job(rsplit_state, rsplit_new_sent, force=once)

        is_open = us_market_open()
        if not is_open and was_open is not False:
            log(f"[{datetime.now():%H:%M}] السوق مسكر، أنتظر...")
        was_open = is_open

        if once:
            break
        time.sleep(LOOP_SLEEP_SEC)


if __name__ == "__main__":
    main()
