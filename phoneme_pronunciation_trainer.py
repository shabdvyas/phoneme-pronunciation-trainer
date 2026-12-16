"""Phoneme pronunciation trainer - sounds, syllables and stress.

Breaks common English words into phonemes with syllable counts and
stress patterns, groups minimal pairs that learners confuse, and
builds a practice drill ordered by difficulty.
"""
# word: (phonemes, syllables, stressed syllable index, hindi hint)
WORDS = {
    "school": ("/skuːl/", 1, 0, "skool - long oo"),
    "book": ("/bʊk/", 1, 0, "buk - short u"),
    "water": ("/ˈwɔːtə/", 2, 0, "WAW-tuh"),
    "computer": ("/kəmˈpjuːtə/", 3, 1, "kum-PYOO-tuh"),
    "education": ("/ˌedʒʊˈkeɪʃn/", 4, 2, "e-ju-KAY-shn"),
    "photograph": ("/ˈfəʊtəɡrɑːf/", 3, 0, "FOH-tuh-graaf"),
    "photography": ("/fəˈtɒɡrəfi/", 4, 1, "fuh-TOG-ruh-fee"),
    "vegetable": ("/ˈvedʒtəbl/", 3, 0, "VEJ-tuh-bl (not ve-ji-te-ble)"),
    "comfortable": ("/ˈkʌmftəbl/", 3, 0, "KUMF-tuh-bl"),
    "knowledge": ("/ˈnɒlɪdʒ/", 2, 0, "NOL-ij (silent k)"),
    "island": ("/ˈaɪlənd/", 2, 0, "AI-lund (silent s)"),
    "queue": ("/kjuː/", 1, 0, "kyoo - only q sound heard"),
    "development": ("/dɪˈveləpmənt/", 4, 1, "di-VEL-up-munt"),
    "environment": ("/ɪnˈvaɪrənmənt/", 4, 1, "in-VAI-run-munt"),
}
MINIMAL_PAIRS = [
    ("ship", "sheep", "short i vs long ee"),
    ("full", "fool", "short u vs long oo"),
    ("bat", "bet", "a vs e vowel"),
    ("live", "leave", "short i vs long ee"),
    ("cap", "cup", "a vs uh vowel"),
    ("very", "berry", "v (teeth-lip) vs b (both lips)"),
]


def difficulty(word, syllables):
    silent = word in {"knowledge", "island", "queue"}
    return syllables + (2 if silent else 0) + (1 if len(word) > 9 else 0)


def stress_pattern(syllables, stressed):
    return "-".join("DA" if i == stressed else "da"
                    for i in range(syllables))


def drill_order():
    return sorted(WORDS.items(),
                  key=lambda kv: difficulty(kv[0], kv[1][1]))


SILENT_PATTERNS = {"kn": "k is silent (knowledge, knife)",
                   "wr": "w is silent (write, wrong)",
                   "gn": "g is silent (gnome, sign)",
                   "mb": "b is silent at word end (climb, lamb)",
                   "ps": "p is silent (psychology)",
                   "wh": "h is silent before o (who, whole)"}


def silent_letter_report(words):
    """Flag words containing known silent-letter patterns."""
    findings = []
    for word in words:
        for pattern, note in SILENT_PATTERNS.items():
            if pattern in word:
                findings.append((word, pattern, note))
    return findings


def vowel_sound_groups():
    """Group words by their stressed vowel sound for ear training."""
    groups = {}
    for word, (phonemes, _, _, _) in WORDS.items():
        for sound in ("uː", "ʊ", "ɔː", "aɪ", "eɪ", "ɒ"):
            if sound in phonemes:
                groups.setdefault(sound, []).append(word)
                break
    return groups


def main():
    print("=== Phoneme Pronunciation Trainer ===")
    print(f"{len(WORDS)} words with phonemes, stress and Hindi hints:\n")
    for word, (phonemes, syllables, stressed, hint) in WORDS.items():
        print(f"  {word:14s} {phonemes:16s} syllables={syllables} "
              f"stress={stress_pattern(syllables, stressed):12s} {hint}")
    print("\nMinimal pairs (one sound changes the meaning):")
    for a, b, note in MINIMAL_PAIRS:
        print(f"  {a:8s} vs {b:8s} - {note}")
    print("\nPractice drill, easiest to hardest:")
    for i, (word, (_, syllables, _, _)) in enumerate(drill_order(), 1):
        print(f"  {i:2d}. {word:14s} difficulty "
              f"{difficulty(word, syllables)}")
    long_words = [w for w, v in WORDS.items() if v[1] >= 4]
    print(f"\n{len(long_words)} four-syllable words: "
          f"{', '.join(long_words)}")
    print("\nSilent-letter patterns to watch:")
    for word, pattern, note in silent_letter_report(
            list(WORDS) + ["write", "climb", "psychology", "who"]):
        print(f"  {word:14s} '{pattern}' - {note}")
    print("\nWords grouped by stressed vowel sound:")
    for sound, group in sorted(vowel_sound_groups().items()):
        print(f"  /{sound}/ : {', '.join(group)}")
    print("Notice photograph -> photography: stress jumps syllables,")
    print("which changes every vowel sound. Stress is half of clarity.")


if __name__ == "__main__":
    main()
