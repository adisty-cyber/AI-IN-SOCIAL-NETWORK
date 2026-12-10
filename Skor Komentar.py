from typing import Tuple

POSITIVE_WORDS = {
    "bagus", "keren", "suka", "mantap", "membantu",
    "bermanfaat", "seru", "setuju", "hebat", "oke",
}
NEGATIVE_WORDS = {
    "buruk", "jelek", "kecewa", "lambat", "lemot",
    "spam", "kesal", "marah", "ribet", "gagal",
}
NEGATIONS = {"tidak", "bukan", "kurang", "ga", "gak", "nggak"}


def clean_tokens(text: str) -> list[str]:
    cleaned = text.lower()
    for ch in ".,!?\"'()[]{}:;/@#":
        cleaned = cleaned.replace(ch, " ")
    return cleaned.split()


def analyze_sentiment(text: str) -> Tuple[str, int]:
    tokens = clean_tokens(text)
    score = 0
    negate_next = False

    for token in tokens:
        if token in NEGATIONS:
            negate_next = True
            continue

        if token in POSITIVE_WORDS:
            score += -1 if negate_next else 1
            negate_next = False
        elif token in NEGATIVE_WORDS:
            score += 1 if negate_next else -1
            negate_next = False
        else:
            negate_next = False

    if score > 0:
        return "POSITIF", score
    if score < 0:
        return "NEGATIF", score
    return "NETRAL", 0


def main() -> None:
    print("=== Analisis Sentimen Komentar Interaktif ===")
    print("Ketik komentar lalu tekan Enter. Ketik 'keluar' untuk berhenti.\n")

    while True:
        try:
            comment = input("Komentar: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nProgram dihentikan.")
            break

        if not comment:
            print("Silakan masukkan teks komentar terlebih dahulu.\n")
            continue

        if comment.lower() in {"keluar", "exit", "quit"}:
            print("Sampai jumpa!")
            break

        label, score = analyze_sentiment(comment)
        print(f"Hasil -> Sentimen: {label} (skor: {score:+d})\n")


if __name__ == "__main__":
    main()