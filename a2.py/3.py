def make_abbreviation(text: str) -> str:
    words = text.split()
    # Берём первую букву слов длиной от 3 символов и переводим в верхний регистр
    abbreviation = ''.join(word[0].upper() for word in words if len(word) >= 3)
    return abbreviation


# Проверка на примерах из задания:
print(make_abbreviation("New York City"))  # NYC
print(make_abbreviation("Yanka Kupala State University of Grodno"))  # YKSUG