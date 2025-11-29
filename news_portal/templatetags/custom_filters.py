from django import template
import re

register = template.Library()

UNWANTED_WORDS = ['очень', 'новость', 'текст']


@register.filter()
def censor(text):
    split_text = re.split(r'(\W)', text)
    print(split_text)
    place = 0
    for word in split_text:
        if word.lower() in UNWANTED_WORDS:
            new_word = word[0] + ((len(word) - 1) * '*')
            split_text[place] = new_word
        place += 1

    return ''.join(split_text)
