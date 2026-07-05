import re
import sys

def hex_to_ascii_cz(raw_string):
    no_spaces = re.sub(r'\s+', '', raw_string)
    clean_hex = re.sub(r'[^0-9a-fA-F]', '', no_spaces)
    removed_chars_count = len(raw_string) - len(clean_hex)
    
    if not clean_hex:
        return None, "Ошибка: После удаления пробелов и мусора строка оказалась пустой.", 0

    if len(clean_hex) % 2 != 0:
        return None, f"Ошибка: Нечетное количество символов ({len(clean_hex)}). Проверьте, не потерялся ли символ при копировании.", removed_chars_count

    try:
        raw_bytes = bytes.fromhex(clean_hex)
        ascii_string = raw_bytes.decode('latin1')
        
        return ascii_string, None, removed_chars_count
    except Exception as e:
        return None, f"Ошибка системной конвертации: {e}", removed_chars_count

def main():
    print("=" * 65)
    print(" Конвертер HEX --> ASCII")
    print(" Для выхода введите: q или exit")
    print("=" * 65)

    while True:
        try:
            user_input = input("\n[Ввод HEX] > ").strip()

            if user_input.lower() in ['q', 'exit', 'й', 'выход']:
                print("Работа завершена.")
                break

            if not user_input:
                continue

            result, error, removed_count = hex_to_ascii_cz(user_input)

            if error:
                print(f"{error}")
                continue

            if removed_count > 0:
                print(f"Сработала защита: удалено пробелов и лишних символов — {removed_count} шт.")

            visual_result = result.replace('\x1d', '[GS]')

            print("\n--- Результат ---")
            print(f"Визуально: {visual_result}")
            print("-" * 65)
            print("Чистый код:")
            print(result)
            print("-" * 65)

        except KeyboardInterrupt:
            print("\nПрограмма принудительно завершена.")
            sys.exit(0)

if __name__ == "__main__":
    main()
