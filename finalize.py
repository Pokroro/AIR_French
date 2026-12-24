# This script takes the full translation script (csv) and turns it into one .utf file per scene (so 96 total).
# This is NOT the compilation step, this simply rewrite the easy-to-edit translation file
# into the expected .utf format for rlc (the compile command) to run on.

# Note that ALL Japanese text (including special punctuation characters) MUST be removed from the .utf.
# Otherwise, compilation will fail. Hence the bespoke extra string replacements below.

import re
import sys
from collections import Counter

import pandas as pd

SCRIPT_NAME = "patch_script.csv"

# Check if specific scenes location were passed
SEEN_PATH = sys.argv[1] if len(sys.argv) > 1 else "seens"
OLD_SEEN_PATH = sys.argv[2] if len(sys.argv) > 2 else "_old/seens"

NEWLINE = "\r\n"

CHAR_FIXES = str.maketrans(
    {
        "『": "«\\_",
        "』": "\\_»",
        "「": '"',
        "」": '"',
        "（": "(",
        "）": ")",
        "［": "[",
        "］": "]",
        "ā": "â",
        "ē": "ê",
        "ī": "î",
        "ō": "ô",
        "ū": "û",
    }
)

# Non-breaking spaces.
PUNCT_FIXES = [
    ("\u00a0", "\\_"),  # 'Fix' for literal non-breaking spaces already in the CSV
    (" !", "\\_!"),
    (" ?", "\\_?"),
    (" :", "\\_:"),
    (" ;", "\\_;"),
    ("« ", "«\\_"),
    (" »", "\\_»"),
    ("\\_:", "\\_\\:"),
]

NAME_FIXES = [
    (
        "\\m{B}\\m{A}",
        "Kunisaki Yukito",
    ),  # Protagonist name is hard-coded in the patch since engine variables seem not to work. Unfortunately, this makes it impossible to change your name in-game
    ("\\m{A}", "Yukito"),
    ("\\m{B}", "Kunisaki"),
    ("\\m{C}", "Tabuchi"),
    ("\\m{D}", "Tabuchi"),
]

# SEEN9037.org (and SEEN9037.org only) contains Japanese names that needs to be eliminated
SEEN9037_FIXES = {
    "国崎": "Kunisaki",
    "往人": "Yukito",
    "たぶち": "Tabuchi",
    "タブチ": "Tabuchi",
    "田淵": "Tabuchi",
    "田渕": "Tabuchi",
    "衣笠": "Kinugasa",
    "きぬがさ": "Kinugasa",
}

# Character names JP->FR matchings, to translate the .utf headers (useless outside of debug since headers are unused in the game)
SPEAKER_NAMES = {
    "声": "Voix",
    "少女": "Jeune fille",
    "みすず": "Misuzu",
    "女": "Femme",
    "子供たち": "Enfants",
    "男の子": "Garçon",
    "女の子": "Fille",
    "おばさん": "Dame",
    "子供": "Enfant",
    "観鈴": "Misuzu",
    "テレビ": "Télévision",
    "観鈴の母": "Mère de Misuzu",
    "晴子": "Haruko",
    "男": "Homme",
    "女子学生": "Étudiante",
    "婆さん": "Grand-mère",
    "老女": "Vieille dame",
    "主婦": "Ménagère",
    "？": "?",
    "ポテト": "Potato",
    "女性": "Femme",
    "聖": "Hijiri",
    "未知の生き物": "Créature d'un genre inconnu",
    "犬": "Chien",
    "老婆": "Vieille dame",
    "美凪": "Minagi",
    "みちる": "Michiru",
    "洗濯物": "Linge",
    "爺さん": "Grand-père",
    "佳乃": "Kano",
    "女学生Ａ": "Étudiante A",
    "１号": "N°1",
    "２号": "N°2",
    "３号": "N°3",
    "母": "Mère",
    "妹": "Cadette",
    "姉": "Aînée",
    "店主": "Commerçant",
    "母親": "Mère",
    "運転手": "Conducteur",
    "白穂": "Shiraho",
    "宮司": "Haut prêtre",
    "みなぎ": "Minagi",
    "柳也": "Ryūya",
    "神奈": "Kanna",
    "裏葉": "Uraha",
    "衛士": "Garde",
    "役人": "Fonctionnaire",
    "女官": "Suivante",
    "兵士": "Guerrier",
    "売り子": "Marchande",
    "鶏": "Coq",
    "乞食": "Mendiant",
    "僧兵": "Moine-guerrier",
    "雑兵": "Soldat",
    "僧": "Moine",
    "老僧": "Vénérable",
    "知徳": "Chitoku",
    "学生たち": "Élèves",
    "＊Ａ": "Yukito",  # Name variable
    "女学生Ｂ": "Étudiante B",
    "女学生Ｃ": "Étudiante C",
}

CHARACTER_RE = re.compile(r"^(#character ')(.*)('\s*)$")
RESOURCE_ID_RE = re.compile(r"^<(\d+)>", re.MULTILINE)
CJK_RE = re.compile(
    r"[\u3000-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uff00-\uffef]+"
)  # rlc fails on these if we use Western encoding
GLOSS_NOTE_RE = re.compile(r"\\g\{[^}]*\}=\{([^}]*)\}")
GLOSS_SPLIT_RE = re.compile(r"(\\g\{[^}]*\}=)(\{[^}]*\})")
NON_ASCII_RE = re.compile(r"[^\x00-\x7f]+")


def read_text(path):
    with open(path, "r", encoding="utf-8", newline="") as f:
        return f.read()

    return ""  # Should not be called


def write_text(path, text):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text.replace("\r\n", "\n").replace("\n", NEWLINE))


def replace_all(text, fixes):
    for old, new in fixes:
        text = text.replace(old, new)
    return text


def fix_outside_notes(text, fixes):
    """Apply fixes everywhere except inside translator's notes"""
    parts = GLOSS_SPLIT_RE.split(text)
    return "".join(
        part if i % 3 == 2 else replace_all(part, fixes) for i, part in enumerate(parts)
    )


def check_text(file_name, text):
    """QC: warn about CJK characters anywhere, and non-ASCII characters in translator's notes"""
    for i, line_number in enumerate(text.splitlines(), 1):
        cjk = CJK_RE.findall(line_number)
        if cjk:
            print(f"Warning: {file_name}:{i}: CJK characters {cjk}: {line_number[:80]}")
        for note in GLOSS_NOTE_RE.findall(line_number):
            bad_characters = NON_ASCII_RE.findall(note)
            if bad_characters:
                print(
                    f"Warning: {file_name}:{i}: non-ASCII characters {bad_characters} in translator's note: {note[:80]}"
                )


# Main process
if __name__ == "__main__":
    df = pd.read_csv(SCRIPT_NAME, encoding="utf-8", dtype=str, keep_default_na=False)

    # Handle \r (when two characters speak at the same time)
    df["FR_str"] = df["FR_str"].map(lambda s: re.sub(r"(.*\\r)(.*)", r"\1\n \2", s))

    for _file in df["_file"].unique():
        texte_df = df[df["_file"] == _file]

        texte = "\n".join(texte_df["N"] + " " + texte_df["FR_str"])  # Full script
        texte = fix_outside_notes(
            texte.translate(CHAR_FIXES), PUNCT_FIXES
        )  # Ensure correct non-breaking spaces management
        texte = replace_all(texte, NAME_FIXES)

        # Build the .utf header (everything before the <0001> line)
        old_text = read_text(f"{OLD_SEEN_PATH}/{_file}.utf")
        header = []
        for line in old_text.splitlines(keepends=True):
            if line.startswith("<"):  # The actual script is edited in the next block
                break
            m = CHARACTER_RE.match(line)
            if m and m.group(2) in SPEAKER_NAMES:
                name = SPEAKER_NAMES[m.group(2)].replace("'", "\\'")
                line = m.group(1) + name + m.group(3)
            header.append(line)

        final_text = "".join(header) + texte + "\n"
        write_text(f"{SEEN_PATH}/{_file}.utf", final_text)

        # QC: Check that every resource id of the original is there exactly once
        old_ids = Counter(RESOURCE_ID_RE.findall(old_text))
        new_ids = Counter(RESOURCE_ID_RE.findall(final_text))
        if (
            old_ids != new_ids
        ):  # Strings are looked up by id, so their order does not matter
            missing = sorted((old_ids - new_ids).elements())
            extra = sorted((new_ids - old_ids).elements())
            print(
                f"Warning: {_file}: resource ids differ from the original "
                f"(missing: {missing[:10]}, extra or duplicated: {extra[:10]})"
            )
        if len(final_text.splitlines()) != len(old_text.splitlines()):
            print(f"Warning: {_file}: line counts do not match")

        # QC: Ensure no CJK characters are left
        # + Ensure no non-ascii characters are left in Translator's notes
        check_text(f"{_file}.utf", final_text)

    # We edit SEEN9037.org separately since it contains Japanese text
    seen9037 = f"{SEEN_PATH}/SEEN9037.org"
    seen9037_text = replace_all(read_text(seen9037), SEEN9037_FIXES.items())
    write_text(seen9037, seen9037_text)
    check_text("SEEN9037.org", seen9037_text)
