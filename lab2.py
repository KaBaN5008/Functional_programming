import re
from typing import Optional


TEXT = """Привет гуу. гуу это университеТ """


# Уровень 1
def split_words(text: str) -> list[str]:
    return re.findall(r"[a-zа-яё0-9]+", text.lower())


# Уровень 2
def count_word_frequencies(words: list[str]) -> dict[str, int]:
    return dict(map(
        lambda x: (x, words.count(x)), 
        set(words)
    ))                                                                                     


# Уровень 3
def top_word(freq: dict[str, int]) -> Optional[str]:
    return max(
        freq,
        key=freq.get,
        default=None,
    )

words = split_words(TEXT)
fr = count_word_frequencies(words)
res = top_word(fr)

# print ("список слов: ", words)
# print("частота слов: ",fr)
# print("самое частое слово: ", res)