import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import threading
import whisper
import subprocess
import warnings
from transformers import MarianMTModel, MarianTokenizer

# Uyarıyı gizle (FP16 CPU)
warnings.filterwarnings("ignore", message="FP16 is not supported on CPU")

# Whisper modeli
whisper_model = whisper.load_model("large")

# Kaynak dil -> İngilizce
LANG_TO_EN = {
    "hi": "Helsinki-NLP/opus-mt-hi-en",   # Hintçe
    "ur": "Helsinki-NLP/opus-mt-ur-en",   # Urduca (Pakistan)
    "pa": "Helsinki-NLP/opus-mt-pa-en",   # Pencapça
    "bn": "Helsinki-NLP/opus-mt-bn-en",
    "ta": "Helsinki-NLP/opus-mt-ta-en",
    "te": "Helsinki-NLP/opus-mt-te-en",
    "ml": "Helsinki-NLP/opus-mt-ml-en",
    "si": "Helsinki-NLP/opus-mt-si-en",
}

EN_TO_TR = "Helsinki-NLP/opus-mt-en-tr"

model_cache = {}


def load_model(model_name):
    if model_name not in model_cache:
        tok = MarianTokenizer.from_pretrained(model_name)
        mod = MarianMTModel.from_pretrained(model_name)
        model_cache[model_name] = (tok, mod)
    return model_cache[model_name]


def translate(text, tokenizer, model):
    batch = tokenizer([text], return_tensors="pt", padding=True)
    gen = model.generate(**batch)
    return tokenizer.batch_decode(gen, skip_special_tokens=True)[0]


def auto_translate(text, source_lang):
    source_lang = source_lang.lower()

    if source_lang in LANG_TO_EN:
        tok_en, mod_en = load_model(LANG_TO_EN[source_lang])
        text_en = translate(text, tok_en, mod_en)
    else:
        text_en = text

    tok_tr, mod_tr = load_model(EN_TO_TR)
    return translate(text_en, tok_tr, mod_tr)


def format_time(t):
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = int(t % 60)
    ms = int((t - int(t)) * 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


# ================= GUI =================

root = tk.Tk()
root.title("Whisper Türkçe Çeviri GUI")
root.geometry("700x420")
root.configure(bg="#1e1e1e")

tabs = ttk.Notebook(root)
tabs.pack(expand=True, fill="both")

# ========== VIDEO TAB ==========
video_tab = tk.Frame(tabs, bg="#1e1e1e")
tabs.add(video_tab, text="🎬 Video → Türkçe")

video_path = ""


def select_video():
    global video_path
    video_path = filedialog.askopenfilename(
        filetypes=[("Video Files", "*.mp4 *.mkv *.avi *.mov")]
    )
    lbl_video.config(text=video_path if video_path else "-")


def run_video():
    if not video_path:
        messagebox.showerror("Hata", "Video seçilmedi")
        return
    threading.Thread(target=process_video).start()


def process_video():
    lbl_video_status.config(text="Dil algılanıyor...")
    result = whisper_model.transcribe(video_path)
    lang = result["language"]

    srt_path = video_path + ".srt"
    with open(srt_path, "w", encoding="utf-8") as srt:
        for i, seg in enumerate(result["segments"], 1):
            tr = auto_translate(seg["text"], lang)
            srt.write(f"{i}\n")
            srt.write(f"{format_time(seg['start'])} --> {format_time(seg['end'])}\n")
            srt.write(tr + "\n\n")

    out_video = video_path.rsplit(".", 1)[0] + "_TR.mp4"
    subprocess.run([
        "ffmpeg", "-i", video_path,
        "-vf", f"subtitles={srt_path}",
        "-c:a", "copy", out_video, "-y"
    ])

    lbl_video_status.config(text="Bitti")
    messagebox.showinfo("Tamamlandı", out_video)


tk.Button(video_tab, text="Video Seç", command=select_video, width=30).pack(pady=10)
lbl_video = tk.Label(video_tab, text="-", fg="white", bg="#1e1e1e")
lbl_video.pack()
tk.Button(video_tab, text="Başlat", command=run_video, width=30).pack(pady=15)
lbl_video_status = tk.Label(video_tab, text="Bekleniyor", fg="lightgray", bg="#1e1e1e")
lbl_video_status.pack()

# ========== AUDIO TAB ==========
audio_tab = tk.Frame(tabs, bg="#1e1e1e")
tabs.add(audio_tab, text="🎧 MP3 / OGG → Türkçe")

audio_path = ""


def select_audio():
    global audio_path
    audio_path = filedialog.askopenfilename(
        filetypes=[("Audio Files", "*.mp3 *.ogg *.wav *.m4a")]
    )
    lbl_audio.config(text=audio_path if audio_path else "-")


def run_audio():
    if not audio_path:
        messagebox.showerror("Hata", "Ses dosyası seçilmedi")
        return
    threading.Thread(target=process_audio).start()


def process_audio():
    lbl_audio_status.config(text="Transkript alınıyor...")
    result = whisper_model.transcribe(audio_path)
    lang = result["language"]

    out_txt = audio_path + "_TR.txt"
    with open(out_txt, "w", encoding="utf-8") as f:
        for seg in result["segments"]:
            f.write(auto_translate(seg["text"], lang) + "\n")

    lbl_audio_status.config(text="Bitti")
    messagebox.showinfo("Tamamlandı", out_txt)


tk.Button(audio_tab, text="Ses Seç (MP3 / OGG)", command=select_audio, width=35).pack(pady=10)
lbl_audio = tk.Label(audio_tab, text="-", fg="white", bg="#1e1e1e")
lbl_audio.pack()
tk.Button(audio_tab, text="Başlat", command=run_audio, width=30).pack(pady=15)
lbl_audio_status = tk.Label(audio_tab, text="Bekleniyor", fg="lightgray", bg="#1e1e1e")
lbl_audio_status.pack()

root.mainloop()

