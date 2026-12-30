#!/usr/bin/env python3
"""HALA_YOUTUBE_ANYONE_PLAY_V1 — زر «شغّل بالغرفة» ظاهر للكل.

الصورة: ما في زر تشغيل، بس «للانتظار». السبب: canControl كان يعتمد
على إذن الخادم وعلى identity().id (الحقل فعلياً مو دائماً موجود)،
فالزر انخفى عن صاحب الغرفة وعن آيدي 1 وعن الكل.
الإصلاح: أي حدا بالغرفة بيقدر يشغّل (الخادم صار يقبل من الكل)،
والزر ظاهر دائماً وكبير تحت صندوق الرابط حتى ما ينضغط برا الشاشة.
يطبَّق على index.html الحي الحالي. يرفض ألعاب مرحلة ثانية، idempotent.
Usage: python3 apply_index.py index.html
"""
import sys, pathlib, re

MARK = "HALA_YOUTUBE_ANYONE_PLAY_V1"

STYLE = """
<style>
/* HALA_YOUTUBE_ANYONE_PLAY_V1: زر التشغيل ظاهر وكبير عالتلفون */
#halaYtAddRow{flex-wrap:wrap}
#halaYtAddRow input{flex:1 1 100%}
#halaYtAddRow button{flex:1;padding:12px 11px;font-size:15px}
</style>
"""

def main():
    path = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "index.html")
    s = path.read_text(encoding="utf-8")
    if MARK in s:
        print("already applied"); return
    if "HALA_GAMES_STAGE2" in s:
        sys.exit("refusing games stage2 build")
    if "HALA_YOUTUBE_FOLLOW_V1" not in s:
        sys.exit("youtube block not found")

    # 1) الكل بيتحكم بالتشغيل — الزر ما بينخفى عن حدا
    s, n = re.subn(r"function canControl\(\)\{[^}]*\}(?:/\* HALA_YOUTUBE_OWNER_FIX_V1 \*/)?",
                   "function canControl(){return !(ytPerm&&ytPerm.enabled===false);}"
                   "/* " + MARK + " */", s, count=1)
    assert n == 1, "canControl not found"

    # 2) نص الحالة
    old = "msg='إنت بتتحكم بالتشغيل، والكل بيتفرج معك بنفس الموضع.';"
    if old in s:
        s = s.replace(old, "msg='الصق رابط يوتيوب وكبس «شغّل بالغرفة» — الكل بيشوف وبيسمع بنفس الموضع.';", 1)
    old = "else msg='صاحب الغرفة أو مين عطاه إذن بيشغّل. فيك تضيف فيديو للانتظار وتصوّت.';"
    if old in s:
        s = s.replace(old, "else msg='أي حدا بالغرفة بيقدر يشغّل يوتيوب للكل.';", 1)

    # 3) ستايل الزر
    assert "</body>" in s
    s = s.replace("</body>", STYLE.strip() + "\n</body>", 1)

    path.write_text(s, encoding="utf-8")
    print("patched", path)

if __name__ == "__main__":
    main()
