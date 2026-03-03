import tkinter as tk
from tkinter import font
import cmudict

d = cmudict.dict()

def phones_for_word(word):
    return [' '.join(phones) for phones in d.get(word.lower(), [])]

MAPA_FONETICO = {
    # Vogais
    "AA": "A",   # "father"  -> A aberto
    "AE": "É",   # "fat"     -> entre A e É
    "AH": "Â",   # "but"     -> A centralizado (schwa)
    "AO": "Ó",   # "bought"  -> O aberto
    "AW": "AU",  # "cow"     -> ditongo
    "AY": "AI",  # "hide"    -> ditongo
    "EH": "É",   # "bet"     -> E aberto
    "ER": "ÂR",  # "bird"    -> R caipira influenciando a vogal
    "EY": "EI",  # "bait"    -> ditongo (som do "A" do alfabeto)
    "IH": "I",   # "bit"     -> I curto
    "IY": "I",   # "beat"    -> I longo
    "OW": "OU",  # "boat"    -> ditongo (som do "O" do alfabeto)
    "OY": "OI",  # "boy"     -> ditongo
    "UH": "U",   # "book"    -> U curto
    "UW": "UL",  # "boot"    -> U longo
    # Consoantes
    "B":  "B",   # "buy"     -> padrão
    "CH": "TCH", # "china"   -> ex: Tchau
    "D":  "D",   # "die"     -> padrão
    "DH": "D",   # "they"    -> TH sonoro
    "F":  "F",   # "fight"   -> padrão
    "G":  "G",   # "guy"     -> padrão
    "HH": "R",   # "high"    -> R aspirado (como em Rato)
    "JH": "DJ",  # "joy"     -> ex: Djavan
    "K":  "K",   # "kite"    -> padrão
    "L":  "L",   # "lie"     -> L final vira U
    "M":  "M",   # "my"      -> padrão
    "N":  "N",   # "no"      -> padrão
    "NG": "N",   # "sing"    -> nasal final
    "P":  "P",   # "pie"     -> padrão
    "R":  "R",   # "rye"     -> R retroflexo
    "S":  "S",   # "sigh"    -> padrão
    "SH": "CH",  # "shy"     -> som de X ou CH
    "T":  "T",   # "tie"     -> padrão
    "TH": "F",   # "thigh"   -> TH surdo (sopro)
    "V":  "V",   # "vie"     -> padrão
    "W":  "U",   # "wait"    -> semivogal
    "Y":  "I",   # "yield"   -> semivogal
    "Z":  "Z",   # "zoo"     -> padrão
    "ZH": "J",   # "measure" -> som de J (garagem)
}

def converte_para_br(texto):
    palavras = texto.lower().split()
    resultado = []
    for p in palavras:
        p_limpo = ''.join(c for c in p if c.isalpha())
        phones = phones_for_word(p_limpo)
        if phones:
            lista_phones = phones[1].split() if len(phones) > 1 else phones[0].split()
            fonetica_br = ""
            for som in lista_phones:
                som_limpo = ''.join([i for i in som if not i.isdigit()])
                fonetica_br += MAPA_FONETICO.get(som_limpo, som_limpo).lower()
            resultado.append(fonetica_br)
        else:
            resultado.append(f"[{p}]")
    return " ".join(resultado)

def converter():
    texto = input_box.get("1.0", tk.END).strip()
    if not texto:
        return
    result = converte_para_br(texto)
    output_box.config(state=tk.NORMAL)
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, result)
    output_box.config(state=tk.DISABLED)

def limpar():
    input_box.delete("1.0", tk.END)
    output_box.config(state=tk.NORMAL)
    output_box.delete("1.0", tk.END)
    output_box.config(state=tk.DISABLED)

# ── Window ──────────────────────────────────────────────────
root = tk.Tk()
root.title("Inglês para Português 🇧🇷")
root.geometry("680x520")
root.resizable(False, False)
root.configure(bg="#0a0f1e")

# Fonts
title_font  = font.Font(family="Arial", size=20, weight="bold")
label_font  = font.Font(family="Arial", size=10, weight="bold")
text_font   = font.Font(family="Arial", size=12)
button_font = font.Font(family="Arial", size=11, weight="bold")

# ── Title ────────────────────────────────────────────────────
tk.Label(root, text="🇧🇷 Fala Como Brasileiro",
         font=title_font, bg="#0a0f1e", fg="#009c3b").pack(pady=(24, 4))

tk.Label(root, text="Digite inglês, leia em português\n(não use pontuação, apóstrofe, ou contrições)",
         font=label_font, bg="#0a0f1e", fg="#6b7a99").pack(pady=(0, 16))

# ── Input ────────────────────────────────────────────────────
tk.Label(root, text="INGLÊS", font=label_font,
         bg="#0a0f1e", fg="#6b7a99").pack(anchor="w", padx=40)

input_box = tk.Text(root, height=5, width=72, font=text_font,
                    bg="#111827", fg="#e8edf8", insertbackground="white",
                    relief=tk.FLAT, padx=12, pady=10,
                    wrap=tk.WORD, bd=0, highlightthickness=1,
                    highlightbackground="#1f2e4a", highlightcolor="#009c3b")
input_box.pack(padx=40, pady=(4, 16))

# Bind Enter+Ctrl to convert
root.bind("<Control-Return>", lambda e: converter())

# ── Buttons ──────────────────────────────────────────────────
btn_frame = tk.Frame(root, bg="#0a0f1e")
btn_frame.pack(pady=(0, 16))

tk.Button(btn_frame, text="⚡ Converter", font=button_font,
          bg="#009c3b", fg="white", activebackground="#007a2f",
          activeforeground="white", relief=tk.FLAT,
          padx=24, pady=8, cursor="hand2",
          command=converter).pack(side=tk.LEFT, padx=8)

tk.Button(btn_frame, text="Limpar", font=button_font,
          bg="#1f2e4a", fg="#6b7a99", activebackground="#2a3f5f",
          activeforeground="white", relief=tk.FLAT,
          padx=24, pady=8, cursor="hand2",
          command=limpar).pack(side=tk.LEFT, padx=8)

# ── Output ───────────────────────────────────────────────────
tk.Label(root, text="COMO LER EM PORTUGUÊS",
         font=label_font, bg="#0a0f1e", fg="#6b7a99").pack(anchor="w", padx=40)

output_box = tk.Text(root, height=5, width=72, font=text_font,
                     bg="#111827", fg="#ffdf00", insertbackground="white",
                     relief=tk.FLAT, padx=12, pady=10,
                     wrap=tk.WORD, bd=0, highlightthickness=1,
                     highlightbackground="#1f2e4a", state=tk.DISABLED)
output_box.pack(padx=40, pady=(4, 0))

tk.Label(root, text="Ctrl+Enter para converter",
         font=font.Font(family="Arial", size=8),
         bg="#0a0f1e", fg="#2a3f5f").pack(pady=(8, 0))

root.mainloop()
#FIM DO PROGRAMA