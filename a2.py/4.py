import os
from collections import Counter


def decode_rle(rle_seq: str) -> str:
    """Декодирует строку аминокислот, закодированную RLE.
    Если перед буквой стоит цифра (2-9), она означает количество повторов этой буквы.
    """
    result = []
    i = 0
    n = len(rle_seq)
    while i < n:
        if rle_seq[i].isdigit():
            count = int(rle_seq[i])
            # Следующий символ повторяется count раз
            if i + 1 < n:
                result.append(rle_seq[i + 1] * count)
                i += 2
            else:
                i += 1
        else:
            result.append(rle_seq[i])
            i += 1
    return ''.join(result)


def load_sequences(filename: str) -> dict:
    """Загружает белки из sequences.txt.
    Формат строки: <название белка>\t<организм>\t<RLE-последовательность>
    Возвращает словарь: {название_белка: {'organism': ..., 'sequence': ...}}
    """
    sequences = {}
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split('\t')
            if len(parts) >= 3:
                protein = parts[0].strip()
                organism = parts[1].strip()
                rle_seq = parts[2].strip()
                sequences[protein] = {
                    'organism': organism,
                    'sequence': decode_rle(rle_seq)
                }
    return sequences


def load_commands(filename: str) -> list:
    """Загружает команды из commands.txt."""
    commands = []
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split('\t')
            commands.append(parts)
    return commands


def process_commands(sequences: dict, commands: list, student_name: str = "Ivan Ivanov") -> str:
    output_lines = [student_name, "Genetic Searching"]

    for idx, cmd in enumerate(commands, start=1):
        op = cmd[0].strip()
        op_num = f"{idx:03d}"  # 001, 002, ...

        if op == 'search':
            target = cmd[1].strip()
            # В выводе поисковая последовательность должна быть без RLE (т.е. декодирована)
            target_decoded = decode_rle(target)
            
            output_lines.append("-" * 75)
            output_lines.append(f"{op_num}  search  {target_decoded}")
            output_lines.append(f"{'organism':<35}{'protein'}")
            
            found = False
            for protein, data in sequences.items():
                if target_decoded in data['sequence']:
                    output_lines.append(f"{data['organism']:<35}{protein}")
                    found = True
            
            if not found:
                output_lines.append("NOT FOUND")
            output_lines.append("-" * 75)

        elif op == 'diff':
            prot1 = cmd[1].strip()
            prot2 = cmd[2].strip()
            output_lines.append("-" * 75)
            output_lines.append(f"{op_num}  diff  {prot1}    {prot2}")
            output_lines.append("amino-acids difference:")
            
            missing = []
            if prot1 not in sequences:
                missing.append(prot1)
            if prot2 not in sequences:
                missing.append(prot2)
            
            if missing:
                output_lines.append(f"MISSING: {' '.join(missing)}")
            else:
                seq1 = sequences[prot1]['sequence']
                seq2 = sequences[prot2]['sequence']
                # Сравниваем посимвольно до минимальной длины, а также учитываем разницу длин
                min_len = min(len(seq1), len(seq2))
                diff_count = sum(1 for a, b in zip(seq1, seq2) if a != b)
                diff_count += abs(len(seq1) - len(seq2))
                output_lines.append(str(diff_count))
            output_lines.append("-" * 75)

        elif op == 'mode':
            protein = cmd[1].strip()
            output_lines.append("-" * 75)
            output_lines.append(f"{op_num}  mode  {protein}")
            output_lines.append("amino-acid occurs:")
            
            if protein not in sequences:
                output_lines.append(f"MISSING: {protein}")
            else:
                seq = sequences[protein]['sequence']
                counts = Counter(seq)
                # Сортируем по убыванию частоты, а при равенстве — по алфавиту
                most_common = sorted(counts.items(), key=lambda x: (-x[1], x[0]))[0]
                output_lines.append(f"{most_common[0]}          {most_common[1]}")
            output_lines.append("-" * 75)

    return '\n'.join(output_lines)


def main():
    sequences_file = 'sequences.txt'
    commands_file = 'commands.txt'
    output_file = 'genedata.txt'

    if not os.path.exists(sequences_file) or not os.path.exists(commands_file):
        print("Ошибка: убедитесь, что файлы sequences.txt и commands.txt находятся в текущей директории.")
        return

    sequences = load_sequences(sequences_file)
    commands = load_commands(commands_file)

    # Замените "Ivan Ivanov" на своё имя и фамилию
    result = process_commands(sequences, commands, student_name="Ivan Ivanov")

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(result + '\n')

    print(f"Результаты записаны в {output_file}")


if __name__ == '__main__':
    main()