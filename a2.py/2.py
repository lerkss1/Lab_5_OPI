import re


def split_sentences(text: str):
    # Убираем лишние пробелы внутри текста
    text = ' '.join(text.split())
    # Разделяем по пробелу после знака конца предложения (., !, ?)
    sentences = re.split(r'(?<=[.!?])\s+', text)
    # Фильтруем пустые строки на всякий случай
    sentences = [s.strip() for s in sentences if s.strip()]
    return sentences


# Проверка на примере из задания:
text = "He jests at scars. That never felt a wound!    Hello, friend!  Are you OK?"
sentences = split_sentences(text)

for s in sentences:
    print(s)
print(f"Предложений в тексте: {len(sentences)}")