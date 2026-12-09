"""Back possessive vowel in the reviewed inflections and compound spellings."""

REVIEWED_FORMS = {
    "буе-таможня", "буенчататарстан", "герое-конструктор", "героебызның", "героем-күбәк",
    "героен", "героеның", "госстроена", "госстроеның", "дунаенда", "краена", "краенда",
    "краендагы", "краеннан", "краеның", "маена", "маеннан", "мастерское", "мастерскоена",
    "строебыз", "строебызга", "строебызны", "строебызның", "строен", "строена", "строенда",
    "строеннан", "строеның", "трамвае", "уполномоченныена",
}


def reviewed_possessive_e(word: str, spelling: str) -> str:
    if word in REVIEWED_FORMS:
        return spelling.replace("ye", "yı", 1)
    return spelling
