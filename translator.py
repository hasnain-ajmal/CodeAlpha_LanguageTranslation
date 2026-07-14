

import tkinter as tk
from tkinter import ttk, messagebox

from deep_translator import GoogleTranslator

# Optional: text-to-speech. The app still works if pyttsx3 is not installed.
try:
    import pyttsx3
    TTS_AVAILABLE = True
except Exception:
    TTS_AVAILABLE = False


# A friendly subset of common languages -> language codes used by the API.
# "auto" lets the translator detect the source language automatically.
LANGUAGES = {
    "Auto Detect": "auto",
    "English": "en",
    "Urdu": "ur",
    "Hindi": "hi",
    "Arabic": "ar",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Chinese (Simplified)": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Russian": "ru",
    "Portuguese": "pt",
    "Italian": "it",
    "Turkish": "tr",
    "Bengali": "bn",
}


class TranslatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CodeAlpha - Language Translation Tool")
        self.root.geometry("680x520")
        self.root.configure(bg="#f0f4f8")

        self._build_ui()

    def _build_ui(self):
        title = tk.Label(
            self.root,
            text="🌐 Language Translation Tool",
            font=("Segoe UI", 18, "bold"),
            bg="#f0f4f8",
            fg="#1a3c5e",
        )
        title.pack(pady=(15, 10))

        # --- Language selection row ---
        lang_frame = tk.Frame(self.root, bg="#f0f4f8")
        lang_frame.pack(pady=5)

        tk.Label(lang_frame, text="From:", bg="#f0f4f8",
                 font=("Segoe UI", 10, "bold")).grid(row=0, column=0, padx=5)
        self.source_lang = ttk.Combobox(
            lang_frame, values=list(LANGUAGES.keys()), width=20, state="readonly"
        )
        self.source_lang.set("Auto Detect")
        self.source_lang.grid(row=0, column=1, padx=5)

        swap_btn = tk.Button(lang_frame, text="⇄", command=self.swap_languages,
                             font=("Segoe UI", 12), width=3)
        swap_btn.grid(row=0, column=2, padx=10)

        tk.Label(lang_frame, text="To:", bg="#f0f4f8",
                 font=("Segoe UI", 10, "bold")).grid(row=0, column=3, padx=5)
        self.target_lang = ttk.Combobox(
            lang_frame, values=list(LANGUAGES.keys())[1:], width=20, state="readonly"
        )
        self.target_lang.set("Urdu")
        self.target_lang.grid(row=0, column=4, padx=5)

        # --- Input text ---
        tk.Label(self.root, text="Enter text:", bg="#f0f4f8",
                 font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=25, pady=(12, 0))
        self.input_text = tk.Text(self.root, height=6, width=72, font=("Segoe UI", 11),
                                  wrap="word", relief="solid", bd=1)
        self.input_text.pack(padx=20, pady=5)

        # --- Translate button ---
        translate_btn = tk.Button(
            self.root, text="Translate", command=self.translate_text,
            font=("Segoe UI", 12, "bold"), bg="#2563eb", fg="white",
            activebackground="#1d4ed8", relief="flat", padx=20, pady=6, cursor="hand2",
        )
        translate_btn.pack(pady=10)

        # --- Output text ---
        tk.Label(self.root, text="Translation:", bg="#f0f4f8",
                 font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=25)
        self.output_text = tk.Text(self.root, height=6, width=72, font=("Segoe UI", 11),
                                   wrap="word", relief="solid", bd=1, bg="#ffffff")
        self.output_text.pack(padx=20, pady=5)

        # --- Action buttons ---
        action_frame = tk.Frame(self.root, bg="#f0f4f8")
        action_frame.pack(pady=8)

        tk.Button(action_frame, text="📋 Copy", command=self.copy_text,
                  font=("Segoe UI", 10), padx=12, cursor="hand2").grid(row=0, column=0, padx=8)
        tk.Button(action_frame, text="🔊 Speak", command=self.speak_text,
                  font=("Segoe UI", 10), padx=12, cursor="hand2").grid(row=0, column=1, padx=8)
        tk.Button(action_frame, text="🗑 Clear", command=self.clear_text,
                  font=("Segoe UI", 10), padx=12, cursor="hand2").grid(row=0, column=2, padx=8)

    def translate_text(self):
        text = self.input_text.get("1.0", tk.END).strip()
        if not text:
            messagebox.showwarning("Empty input", "Please enter some text to translate.")
            return

        src = LANGUAGES[self.source_lang.get()]
        tgt = LANGUAGES[self.target_lang.get()]

        try:
            translated = GoogleTranslator(source=src, target=tgt).translate(text)
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", translated)
        except Exception as e:
            messagebox.showerror("Translation error",
                                 f"Could not translate.\nCheck your internet connection.\n\n{e}")

    def swap_languages(self):
        src = self.source_lang.get()
        tgt = self.target_lang.get()
        if src == "Auto Detect":
            messagebox.showinfo("Can't swap", "Pick a specific source language to swap.")
            return
        self.source_lang.set(tgt)
        self.target_lang.set(src)

    def copy_text(self):
        text = self.output_text.get("1.0", tk.END).strip()
        if text:
            self.root.clipboard_clear()
            self.root.clipboard_append(text)
            messagebox.showinfo("Copied", "Translation copied to clipboard.")

    def speak_text(self):
        text = self.output_text.get("1.0", tk.END).strip()
        if not text:
            return
        if not TTS_AVAILABLE:
            messagebox.showinfo("TTS unavailable",
                                "Install pyttsx3 to use text-to-speech:\n\npip install pyttsx3")
            return
        try:
            engine = pyttsx3.init()
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            messagebox.showerror("TTS error", str(e))

    def clear_text(self):
        self.input_text.delete("1.0", tk.END)
        self.output_text.delete("1.0", tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = TranslatorApp(root)
    root.mainloop()
