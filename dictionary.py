from tkinter import *

dictionary = {
    "Nupe": {
        "hello": "kówo",
        "thank you": "nago",
        "yes": "ehen",
        "no": "ká",
        "water": "nuwan",
        "food": "eyangici",
        "house": "emi",
        "mother": "nna",
        "father": "baba",
        "child": "dzankan",
        "friend": "eya",
        "book": "takada",
        "school": "makanta",
        "market": "dzuko",
        "eat": "gi",
        "go": "tá",
        "come": "wá",
        "sun": "yigidi",
        "rain": "ele",
        "dog": "eshigi",
    },
    "Hausa": {
        "hello": "sannu",
        "thank you": "na gode",
        "yes": "eh",
        "no": "a'a",
        "water": "ruwa",
        "food": "abinci",
        "house": "gida",
        "mother": "uwa",
        "father": "uba",
        "child": "yaro",
        "friend": "aboki",
        "book": "littafi",
        "school": "makaranta",
        "market": "kasuwa",
        "eat": "ci",
        "go": "tafi",
        "come": "zo",
        "sun": "rana",
        "rain": "ruwan sama",
        "dog": "kare",
    },
    "Yoruba": {
        "hello": "bawo ni",
        "thank you": "ẹ ṣé",
        "yes": "bẹ́ẹ̀ni",
        "no": "bẹ́ẹ̀ kọ́",
        "water": "omi",
        "food": "ounjẹ",
        "house": "ilé",
        "mother": "ìyá",
        "father": "bàbá",
        "child": "ọmọ",
        "friend": "ọ̀rẹ́",
        "book": "ìwé",
        "school": "ilé-ẹ̀kọ́",
        "market": "ọjà",
        "eat": "jẹ",
        "go": "lọ",
        "come": "wá",
        "sun": "òòrùn",
        "rain": "òjò",
        "dog": "ajá",
    },
    "Eggon": {
        "hello": "kama",
        "thank you": "naga",
        "yes": "ehe",
        "no": "kawa",
        "water": "muna",
        "food": "nyaga",
        "house": "luma",
        "mother": "nana",
        "father": "baba",
        "child": "kidi",
        "friend": "meka",
        "book": "taka",
        "school": "kema",
        "market": "duma",
        "eat": "nya",
        "go": "tana",
        "come": "wena",
        "sun": "suma",
        "rain": "nema",
        "dog": "kura",
    },
    "Igala": {
        "hello": "kóma",
        "thank you": "nago",
        "yes": "ehe",
        "no": "kó",
        "water": "nima",
        "food": "ẹnyọ",
        "house": "ọma",
        "mother": "nna",
        "father": "baba",
        "child": "ọmọ",
        "friend": "ẹka",
        "book": "taka",
        "school": "ẹkọ",
        "market": "ọja",
        "eat": "nya",
        "go": "la",
        "come": "wa",
        "sun": "ọjọ",
        "rain": "ẹma",
        "dog": "ẹja",
    },
}


def translate_word():
    word = entry.get().lower()
    lang_from = choice1.get()
    lang_to = choice2.get()
    languages = ["English", "Nupe", "Hausa", "Yoruba", "Eggon", "Igala"]

    if lang_from not in languages or lang_to not in languages:
        result.set("Please select both languages.")
    elif lang_from == lang_to:
        result.set("Translation: " + word)
    else:
        english_word = ""

        
        if lang_from == "English":
            if word in dictionary["Nupe"]:
                english_word = word
        else:
            for key in dictionary[lang_from]:
                if dictionary[lang_from][key] == word:
                    english_word = key

        
        if english_word == "":
            result.set("Word not found in dictionary.")
        elif lang_to == "English":
            result.set("Translation: " + english_word)
        else:
            result.set("Translation: " + dictionary[lang_to][english_word])


window = Tk()
window.title("Dictionary Application")
window.geometry("500x250")

entry = Entry(window)
entry.pack()

result = StringVar()
result_label = Label(window, textvariable=result)
result_label.pack()

choice1 = StringVar(value="Select a language to translate from")
dropdown_from = OptionMenu(
    window, choice1, "English", "Nupe", "Eggon", "Igala", "Yoruba", "Hausa"
)
dropdown_from.pack()

choice2 = StringVar(value="Select a language to translate to")
dropdown_to = OptionMenu(
    window, choice2, "English", "Nupe", "Eggon", "Igala", "Yoruba", "Hausa"
)
dropdown_to.pack()

button = Button(window, text="Translate", command=translate_word)
button.pack()

window.mainloop()
