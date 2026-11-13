# This test checks that English and Russian have exactly the same keys,
# so no text is missing in one language.

import json


def load(lang):
    with open("web/locales/" + lang + ".json", encoding="utf-8") as f:
        return json.load(f)


def test_languages_have_same_keys():
    assert set(load("en")) == set(load("ru"))