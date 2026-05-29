# premium_emoji.py
# Центральный реестр Premium Emoji для Telegram Bot.
#
# ИСПОЛЬЗОВАНИЕ В ТЕКСТЕ СООБЩЕНИЙ (parse_mode="HTML"):
#   from premium_emoji import pe
#   text = f"{pe('check')} Сделка подтверждена"
#
# В КНОПКАХ: tg-emoji не поддерживается Telegram в InlineKeyboardButton.
# InlineKeyboardButton в bot_core.py автоматически стрипает теги → остаётся unicode emoji.
# Либо используй pe_plain() для явного получения unicode:
#   InlineKeyboardButton(f"{pe_plain('check')} Подтвердить", ...)

import re as _re

PREMIUM_EMOJI: dict[str, str] = {
    # — Основные —
    "check":       '<tg-emoji emoji-id=5219899949281453881>✅</tg-emoji>',
    "check2":      '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji>',
    "check3":      '<tg-emoji emoji-id=5774022692642492953>✅</tg-emoji>',
    "cancel":      '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji>',
    "sparkles":    '<tg-emoji emoji-id=5222108309795908493>✨</tg-emoji>',
    "lightning":   '<tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji>',
    "lightning2":  '<tg-emoji emoji-id=5456140674028019486>⚡️</tg-emoji>',

    # — Финансы —
    "music":       '<tg-emoji emoji-id=5222472119295684375>🎶</tg-emoji>',
    "money":       '<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji>',
    "money2":      '<tg-emoji emoji-id=5278467510604160626>💰</tg-emoji>',
    "coin":        '<tg-emoji emoji-id=6039802097916974085>🪙</tg-emoji>',
    "stars":       '<tg-emoji emoji-id=5453969572354878595>⭐</tg-emoji>',

    # — Безопасность —
    "shield":      '<tg-emoji emoji-id=5253780051471642059>🛡</tg-emoji>',
    "shield2":     '<tg-emoji emoji-id=5255999175174137421>🛡</tg-emoji>',
    "shield3":     '<tg-emoji emoji-id=5902016123972358349>🛡</tg-emoji>',

    # — Интерфейс —
    "settings":    '<tg-emoji emoji-id=5253952855185829086>⚙️</tg-emoji>',
    "globe":       '<tg-emoji emoji-id=5879585266426973039>🌐</tg-emoji>',
    "refresh":     '<tg-emoji emoji-id=6005682147573109056>🔄</tg-emoji>',
    "phone":       '<tg-emoji emoji-id=5897602448075263134>📞</tg-emoji>',
    "tag":         '<tg-emoji emoji-id=5987718983728503684>🏷</tg-emoji>',
    "trash":       '<tg-emoji emoji-id=5985493993100679671>🗑</tg-emoji>',
    "upload":      '<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji>',
    "down":        '<tg-emoji emoji-id=5406745015365943482>⬇️</tg-emoji>',
    "pencil":      '<tg-emoji emoji-id=5839380464116175529>✏️</tg-emoji>',
    "no":          '<tg-emoji emoji-id=5922712343011135025>🚫</tg-emoji>',

    # — Пользователи —
    "user":        '<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji>',
    "users":       '<tg-emoji emoji-id=5931347928810526429>👥</tg-emoji>',
    "briefcase":   '<tg-emoji emoji-id=5893255507380014983>💼</tg-emoji>',

    # — Сделки/Товары —
    "box":         '<tg-emoji emoji-id=5778672437122045013>📦</tg-emoji>',
    "box2":        '<tg-emoji emoji-id=5924720918826848520>📦</tg-emoji>',
    "bulb":        '<tg-emoji emoji-id=5262844652964303985>💡</tg-emoji>',

    # — Цифры —
    "one":         '<tg-emoji emoji-id=5256250435055920155>1️⃣</tg-emoji>',
    "n1":          '<tg-emoji emoji-id=5794182096603847292>1⃣</tg-emoji>',
    "n2":          '<tg-emoji emoji-id=5794303034292968945>2⃣</tg-emoji>',
    "n3":          '<tg-emoji emoji-id=5794031944547178894>3⃣</tg-emoji>',
    "n4":          '<tg-emoji emoji-id=5793901252987330401>4⃣</tg-emoji>',
    # — Флаги (Premium Animated @TgEmojis) —
    "flag_ru":     '<tg-emoji emoji-id=5467784510756104319>🇷🇺</tg-emoji>',
    "flag_us":     '<tg-emoji emoji-id=5465318847340882369>🇺🇸</tg-emoji>',
    "flag_kz":     '<tg-emoji emoji-id=5233527863331800065>🇰🇿</tg-emoji>',
    "flag_ua":     '<tg-emoji emoji-id=5465590473957582883>🇺🇦</tg-emoji>',
    "flag_by":     '<tg-emoji emoji-id=5465607134135723504>🇧🇾</tg-emoji>',
    "flag_gb":     '<tg-emoji emoji-id=5465424954507930083>🇬🇧</tg-emoji>',
    "flag_de":     '<tg-emoji emoji-id=5465491127069058959>🇩🇪</tg-emoji>',
    "flag_fr":     '<tg-emoji emoji-id=5465443440047171882>🇫🇷</tg-emoji>',
    "flag_it":     '<tg-emoji emoji-id=5465325594734504284>🇮🇹</tg-emoji>',
    "flag_es":     '<tg-emoji emoji-id=5465387605472323114>🇪🇸</tg-emoji>',
    "flag_pt":     '<tg-emoji emoji-id=5406904135314321911>🇵🇹</tg-emoji>',
    "flag_nl":     '<tg-emoji emoji-id=5465206229003414342>🇳🇱</tg-emoji>',
    "flag_se":     '<tg-emoji emoji-id=5406888046366830373>🇸🇪</tg-emoji>',
    "flag_no":     '<tg-emoji emoji-id=5406859759712219032>🇳🇴</tg-emoji>',
    "flag_at":     '<tg-emoji emoji-id=5465427522898372446>🇦🇹</tg-emoji>',
    "flag_cz":     '<tg-emoji emoji-id=5467655438398926490>🇨🇿</tg-emoji>',
    "flag_pl":     '<tg-emoji emoji-id=5467795827994928572>🇵🇱</tg-emoji>',
    "flag_gr":     '<tg-emoji emoji-id=5406720967844051144>🇬🇷</tg-emoji>',
    "flag_tr":     '<tg-emoji emoji-id=5235921989771736755>🇹🇷</tg-emoji>',
    "flag_br":     '<tg-emoji emoji-id=5467414838625969618>🇧🇷</tg-emoji>',
    "flag_ar":     '<tg-emoji emoji-id=5465432178642920010>🇦🇷</tg-emoji>',
    "flag_mx":     '<tg-emoji emoji-id=5407030003625899054>🇲🇽</tg-emoji>',
    "flag_ca":     '<tg-emoji emoji-id=5404421811720958731>🇨🇦</tg-emoji>',
    "flag_au":     '<tg-emoji emoji-id=5406651732971237123>🇦🇺</tg-emoji>',
    "flag_in":     '<tg-emoji emoji-id=5465372890914369262>🇮🇳</tg-emoji>',
    "flag_cn":     '<tg-emoji emoji-id=5465538689536896530>🇨🇳</tg-emoji>',
    "flag_jp":     '<tg-emoji emoji-id=5465267131639670204>🇯🇵</tg-emoji>',
    "flag_kr":     '<tg-emoji emoji-id=5467928327736010821>🇰🇷</tg-emoji>',
    "flag_sa":     '<tg-emoji emoji-id=5465447906813159441>🇸🇦</tg-emoji>',
    "flag_uz":     '<tg-emoji emoji-id=5465199760782665460>🇺🇿</tg-emoji>',
}

# ─── helpers ──────────────────────────────────────────────────────────────────

def pe(key: str) -> str:
    """Вернуть tg-emoji HTML-тег для использования в тексте сообщений
    (parse_mode='HTML'). Пример: f'{pe(\"check\")} Готово'"""
    return PREMIUM_EMOJI.get(key, "")


def pe_plain(key: str) -> str:
    """Вернуть чистый unicode emoji без тегов — для кнопок.
    Пример: InlineKeyboardButton(f'{pe_plain(\"check\")} OK', ...)"""
    tag = PREMIUM_EMOJI.get(key, "")
    if not tag:
        return ""
    m = _re.search(r'>([^<]+)</tg-emoji>', tag)
    return m.group(1) if m else tag


def pe_id(emoji_char: str, emoji_id: str) -> str:
    """Создать произвольный tg-emoji тег на лету.
    pe_id('<tg-emoji emoji-id=5222148368955877900>🔥</tg-emoji>', '5773677501825945508') → '<tg-emoji emoji-id="...">🔥</tg-emoji>'"""
    return f'<tg-emoji emoji-id="{emoji_id}">{emoji_char}</tg-emoji>'
