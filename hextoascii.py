import re
import tkinter as tk
from tkinter import ttk, messagebox

def hex_to_ascii_cz(raw_string):
    no_prefixes = re.sub(r'(0x|\\x|\\u00)', '', raw_string, flags=re.IGNORECASE)
    no_spaces = re.sub(r'\s+', '', no_prefixes)
    clean_hex = re.sub(r'[^0-9a-fA-F]', '', no_spaces)
    removed_chars_count = len(raw_string) - len(clean_hex)
    
    if not clean_hex:
        return None, "Ошибка: Введена пустая строка или нет HEX-символов.", 0

    if len(clean_hex) % 2 != 0:
        return None, f"Ошибка: Нечетное количество символов ({len(clean_hex)} шт.).", removed_chars_count

    try:
        raw_bytes = bytes.fromhex(clean_hex)
        ascii_string = raw_bytes.decode('latin1')
        return ascii_string, None, removed_chars_count
    except Exception as e:
        return None, f"Ошибка конвертации: {e}", removed_chars_count


class CzConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Конвертер кодов (HEX -> ASCII)")
        self.root.geometry("650x550")
        self.root.minsize(500, 400)
        
        self.style = ttk.Style()
        self.style.theme_use('cls' if 'cls' in self.style.theme_names() else 'default')
        
        main_frame = ttk.Frame(root, padding="15")
        main_frame.pack(fill=tk.BOTH, expand=True)

        lbl_intro = ttk.Label(
            main_frame, 
            text="Вставьте HEX-код", 
            font=("Arial", 10, "bold")
        )
        lbl_intro.pack(anchor=tk.W, pady=(0, 5))

        self.txt_input = tk.Text(main_frame, height=5, font=("Consolas", 10), wrap=tk.WORD)
        self.txt_input.pack(fill=tk.X, expand=False, pady=(0, 10))

        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=(0, 15))
        
        btn_clear = ttk.Button(btn_frame, text="Очистить ввод", command=self.clear_input)
        btn_clear.pack(side=tk.LEFT, padx=(0, 5))

        btn_test = ttk.Button(btn_frame, text="Вставить тестовый код (4 символа)", command=self.insert_test_code)
        btn_test.pack(side=tk.LEFT)

        self.btn_convert = tk.Button(
            main_frame, 
            text="КОНВЕРТИРОВАТЬ И СКОПИРОВАТЬ В БУФЕР", 
            bg="#2ecc71", 
            fg="white", 
            font=("Arial", 11, "bold"), 
            pady=8,
            cursor="hand2",
            command=self.convert_and_copy
        )
        self.btn_convert.pack(fill=tk.X, pady=(0, 15))

        self.lbl_status = ttk.Label(main_frame, text="Ожидание ввода...", font=("Arial", 9, "italic"), foreground="#7f8c8d")
        self.lbl_status.pack(anchor=tk.W, pady=(0, 5))

        lbl_vis = ttk.Label(main_frame, text="Визуальная проверка (символ 29 заменен на [GS]):", font=("Arial", 10, "bold"))
        lbl_vis.pack(anchor=tk.W, pady=(5, 5))

        self.txt_visual = tk.Text(main_frame, height=4, font=("Consolas", 10), bg="#f8f9fa", wrap=tk.WORD, state=tk.DISABLED)
        self.txt_visual.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        self.txt_visual.tag_config("gs_tag", foreground="red", font=("Consolas", 10, "bold"))

        lbl_clean = ttk.Label(main_frame, text="Чистый ASCII (автоматически скопирован в буфер):", font=("Arial", 10, "bold"))
        lbl_clean.pack(anchor=tk.W, pady=(5, 5))

        self.txt_clean = tk.Text(main_frame, height=3, font=("Consolas", 10), bg="#eaeded", wrap=tk.WORD, state=tk.DISABLED)
        self.txt_clean.pack(fill=tk.X, expand=False)

    def clear_input(self):
        self.txt_input.delete("1.0", tk.END)
        self.set_output("", "")
        self.lbl_status.config(text="Поле очищено.", foreground="#7f8c8d")

    def insert_test_code(self):
        test_hex = "0130 3436 3033 3732 3030 3030 3030 3132 3135 6142 3364 4536 6637 1d39 3145 4530 361d 3932 6448 6b4c"
        self.txt_input.delete("1.0", tk.END)
        self.txt_input.insert("1.0", test_hex)
        self.lbl_status.config(text="Вставлен тестовый код. Нажмите кнопку конвертации!", foreground="#2980b9")

    def set_output(self, visual_text, clean_text):
        self.txt_visual.config(state=tk.NORMAL)
        self.txt_visual.delete("1.0", tk.END)
        
        parts = visual_text.split("[GS]")
        for i, part in enumerate(parts):
            self.txt_visual.insert(tk.END, part)
            if i < len(parts) - 1:
                self.txt_visual.insert(tk.END, "[GS]", "gs_tag")
                
        self.txt_visual.config(state=tk.DISABLED)

        self.txt_clean.config(state=tk.NORMAL)
        self.txt_clean.delete("1.0", tk.END)
        self.txt_clean.insert(tk.END, clean_text)
        self.txt_clean.config(state=tk.DISABLED)

    def convert_and_copy(self):
        raw_text = self.txt_input.get("1.0", tk.END).strip()
        
        if not raw_text:
            messagebox.showwarning("Внимание", "Пожалуйста, вставьте HEX-код в верхнее поле.")
            return

        result, error, removed_count = hex_to_ascii_cz(raw_text)

        if error:
            self.lbl_status.config(text=f" {error}", foreground="#c0392b")
            messagebox.showerror("Ошибка конвертации", error)
            return

        visual_result = result.replace('\x1d', '[GS]')

        self.set_output(visual_result, result)

        self.root.clipboard_clear()
        self.root.clipboard_append(result)
        self.root.update() 

        # Сообщение об успехе
        status_msg = f"Успешно! Скопировано в буфер обмена. (Удалено мусора и пробелов: {removed_count} шт.)"
        self.lbl_status.config(text=status_msg, foreground="#27ae60")


if __name__ == "__main__":
    root = tk.Tk()
    app = CzConverterApp(root)
    root.mainloop()
