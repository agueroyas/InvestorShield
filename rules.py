"""
تحليل بالقواعد (من غير AI): احتياطي مضمون بيشتغل أوفلاين وبصفر تكلفة.
بيرجع نفس شكل نتيجة الـ AI، فباقي الكود مش بيفرق.
"""
import re

PATTERNS = {
    "guaranteed_returns": [
        r"guarantee[d]?", r"can'?t (?:lose|go down|fail)", r"risk[- ]?free", r"100\s?%\s?(?:profit|safe|sure)",
        r"\b\d{2,4}\s?x\b", r"sure (?:profit|thing)", r"no risk",
        r"مضمون\w*", r"بدون مخاطر\w*", r"من غير مخاطر\w*", r"مستحيل (?:تنزل|يخسر)\w*", r"\d+\s?ضعف", r"ربح (?:أكيد|اكيد)",
    ],
    "urgency_pressure": [
        r"buy (?:it )?now", r"last chance", r"before it'?s too late", r"act (?:fast|now)", r"hurry",
        r"today only", r"don'?t miss", r"limited time", r"\bnow or never\b",
        r"اشتر[يى] (?:دلوقتي|الآن|الان|فورا|فوراً)", r"آخر فرصة", r"اخر فرصة", r"قبل ما تفوتك", r"قبل فوات",
        r"متضيع\w*", r"لا تضيع", r"فرصة (?:عمرك|العمر)", r"بسرعة", r"استعجل",
    ],
    "money_or_link_request": [
        r"\bdm me\b", r"whatsapp", r"telegram", r"join (?:my |our |the )?(?:vip|private|premium)", r"click (?:the )?link",
        r"send (?:me )?\$?\d+", r"wire\b", r"deposit", r"link in bio",
        r"ابعتلي خاص", r"راسلني خاص", r"واتساب", r"واتس", r"تليجرام", r"تيليجرام", r"جروب\w*", r"مجموعة (?:خاصة|VIP)",
        r"حوّل", r"حول \d+", r"ادخل (?:على )?الرابط", r"اضغط (?:على )?الرابط",
    ],
    "exaggerated_language": [
        r"to the moon", r"🚀", r"millionaire", r"life[- ]?changing", r"explode", r"skyrocket", r"get rich",
        r"للقمر", r"مليونير", r"هينفجر", r"هتنفجر", r"هيطير", r"غني", r"ثراء", r"فرصة (?:العمر|عمرك)",
    ],
    "fake_authority": [
        r"insider", r"inside (?:info|information|news)", r"works? (?:inside|at) the company", r"(?:cousin|friend|uncle) works",
        r"not (?:yet )?public", r"leaked", r"guru",
        r"معلومة? من جوه", r"شغال جوه", r"يعمل داخل", r"خبر (?:سري|مسرب)", r"مش معلن", r"غير معلن", r"مسرب\w*", r"قريبي", r"ابن عمي",
    ],
    "secrecy_exclusivity": [
        r"secret", r"they don'?t want you to know", r"exclusive", r"only for (?:my|a few|selected)", r"\bvip\b",
        r"سر\b", r"سري\w*", r"حصري\w*", r"مش عايزين(?:ك)? تعرف", r"لمتابعي\w* بس", r"للقلة", r"لقلة",
    ],
}

# كلمات بتدل على وجود مصدر أو بيانات يمكن التحقق منها
DATA_WORDS = [
    r"revenue", r"earnings", r"filing", r"10-?k", r"10-?q", r"annual report", r"margin", r"investor relations",
    r"source:", r"according to",
    r"إيرادات", r"ايرادات", r"أرباح الربع", r"تقرير", r"هامش", r"علاقات المستثمرين", r"المصدر",
]


def _find(text: str, pats: list[str]) -> str | None:
    for p in pats:
        m = re.search(p, text, flags=re.IGNORECASE)
        if m:
            s = max(0, m.start() - 15)
            return text[s : m.end() + 25].strip().replace("\n", " ")
    return None


def rules_analyze(text: str, lang: str) -> dict:
    signals = {}
    for key, pats in PATTERNS.items():
        hit = _find(text, pats)
        signals[key] = {"found": hit is not None, "evidence": hit or ""}

    has_data = _find(text, DATA_WORDS) is not None
    has_numbers = bool(re.search(r"\d+(?:\.\d+)?\s?(?:%|billion|million|مليار|مليون|B|M)\b", text, flags=re.IGNORECASE))
    no_data = not (has_data or has_numbers)
    signals["no_verifiable_data"] = {"found": no_data, "evidence": ""}

    if lang == "ar":
        summary = "فحص بالقواعد (الذكاء الاصطناعي غير متاح الآن)، يعتمد على كلمات ونمط الضغط في النص."
    else:
        summary = "Rule-based scan (AI unavailable right now), based on wording and pressure patterns in the text."
    return {"signals": signals, "summary": summary}
