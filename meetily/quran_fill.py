#!/usr/bin/env python3
"""Add the exact Arabic and an English translation of every Quran verse a summary
refers to. Summary models, local ones above all, invent Arabic when asked to
recite; this takes the references the summary gives (2:177, 2:177-179,
Al-Baqarah 2:177) and fetches the real text from the Quran instead.

    python3 quran_fill.py summary.md > summary-with-verses.md
    pbpaste | python3 quran_fill.py > summary-with-verses.md     # straight from Meetily's Copy

Text: Uthmani script and the Saheeh International translation from
api.alquran.cloud (public, no key; only the verse numbers are sent). Lines that
already follow a reference are left alone; the verse block is inserted after the
first line that mentions each reference. Pass --list to just print the verses.
"""
import json, re, sys, urllib.request

API = "https://api.alquran.cloud/v1/ayah/{s}:{a}/editions/quran-uthmani,en.sahih"
SURAHS = {1:"Al-Fatihah",2:"Al-Baqarah",3:"Aal Imran",4:"An-Nisa",5:"Al-Ma'idah",6:"Al-An'am",7:"Al-A'raf",8:"Al-Anfal",9:"At-Tawbah",10:"Yunus",11:"Hud",12:"Yusuf",13:"Ar-Ra'd",14:"Ibrahim",15:"Al-Hijr",16:"An-Nahl",17:"Al-Isra",18:"Al-Kahf",19:"Maryam",20:"Ta-Ha",21:"Al-Anbiya",22:"Al-Hajj",23:"Al-Mu'minun",24:"An-Nur",25:"Al-Furqan",26:"Ash-Shu'ara",27:"An-Naml",28:"Al-Qasas",29:"Al-Ankabut",30:"Ar-Rum",31:"Luqman",32:"As-Sajdah",33:"Al-Ahzab",34:"Saba",35:"Fatir",36:"Ya-Sin",37:"As-Saffat",38:"Sad",39:"Az-Zumar",40:"Ghafir",41:"Fussilat",42:"Ash-Shura",43:"Az-Zukhruf",44:"Ad-Dukhan",45:"Al-Jathiyah",46:"Al-Ahqaf",47:"Muhammad",48:"Al-Fath",49:"Al-Hujurat",50:"Qaf",51:"Adh-Dhariyat",52:"At-Tur",53:"An-Najm",54:"Al-Qamar",55:"Ar-Rahman",56:"Al-Waqi'ah",57:"Al-Hadid",58:"Al-Mujadila",59:"Al-Hashr",60:"Al-Mumtahanah",61:"As-Saff",62:"Al-Jumu'ah",63:"Al-Munafiqun",64:"At-Taghabun",65:"At-Talaq",66:"At-Tahrim",67:"Al-Mulk",68:"Al-Qalam",69:"Al-Haqqah",70:"Al-Ma'arij",71:"Nuh",72:"Al-Jinn",73:"Al-Muzzammil",74:"Al-Muddaththir",75:"Al-Qiyamah",76:"Al-Insan",77:"Al-Mursalat",78:"An-Naba",79:"An-Nazi'at",80:"Abasa",81:"At-Takwir",82:"Al-Infitar",83:"Al-Mutaffifin",84:"Al-Inshiqaq",85:"Al-Buruj",86:"At-Tariq",87:"Al-A'la",88:"Al-Ghashiyah",89:"Al-Fajr",90:"Al-Balad",91:"Ash-Shams",92:"Al-Layl",93:"Ad-Duha",94:"Ash-Sharh",95:"At-Tin",96:"Al-Alaq",97:"Al-Qadr",98:"Al-Bayyinah",99:"Az-Zalzalah",100:"Al-Adiyat",101:"Al-Qari'ah",102:"At-Takathur",103:"Al-Asr",104:"Al-Humazah",105:"Al-Fil",106:"Quraysh",107:"Al-Ma'un",108:"Al-Kawthar",109:"Al-Kafirun",110:"An-Nasr",111:"Al-Masad",112:"Al-Ikhlas",113:"Al-Falaq",114:"An-Nas"}
REF = re.compile(r"(?<![\d:])(\d{1,3}):(\d{1,3})(?:\s*(?:[-–]|\bto\b|\band\b)\s*(?:\1:)?(\d{1,3}))?(?![\d:])")
ARABIC_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")

def fetch(s, a):
    with urllib.request.urlopen(API.format(s=s, a=a), timeout=20) as r:
        data = json.load(r)["data"]
    ar = next(d for d in data if d["edition"]["identifier"] == "quran-uthmani")
    en = next(d for d in data if d["edition"]["identifier"] == "en.sahih")
    return ar["text"].strip(), en["text"].strip(), ar["surah"]["name"]

def block(s, a, b):
    out = []
    for n in range(a, b + 1):
        try:
            ar, en, name_ar = fetch(s, n)
        except Exception as e:  # keep going: one missing verse must not kill the document
            out.append(f"> {SURAHS.get(s, s)} {s}:{n}: could not fetch ({e})"); continue
        out.append(f"> **{name_ar} {str(n).translate(ARABIC_DIGITS)} / {SURAHS.get(s, s)} {s}:{n}**\n>\n> {ar}\n>\n> *{en}*")
    return "\n>\n".join(out)

def refs_in(text):
    for m in REF.finditer(text):
        s, a = int(m.group(1)), int(m.group(2)); b = int(m.group(3)) if m.group(3) else a
        if 1 <= s <= 114 and 1 <= a <= b <= 286 and b - a < 40:
            yield s, a, b

def main():
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    text = open(args[0], encoding="utf-8").read() if args else sys.stdin.read()
    if "--list" in sys.argv:
        seen = set()
        for s, a, b in refs_in(text):
            if (s, a, b) not in seen: seen.add((s, a, b)); print(block(s, a, b), "\n")
        return
    done, out = set(), []
    for line in text.split("\n"):
        out.append(line)
        for s, a, b in refs_in(line):
            if (s, a, b) in done: continue
            if any((s, x, x) in done for x in range(a, b + 1)) and a == b: continue
            done.add((s, a, b)); out.append(""); out.append(block(s, a, b)); out.append("")
    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    main()
