import pandas as pd
import json
import os
from pandas import json_normalize

# -----------------------------
# Pengaturan
# -----------------------------
USE_SELECTED_COLUMNS = False  # untuk contoh ini, ambil semua kolom

# -----------------------------
# Fungsi bantu: deteksi kolom tanggal
# -----------------------------
def is_date_column(col_name):
    keywords = ["tgl", "tanggal", "date", "_at", "time"]
    return any(key.lower() in col_name.lower() for key in keywords)

# -----------------------------
# Fungsi konversi JSON → Excel
# -----------------------------
def convert_json_to_excel(json_path, excel_path=None):
    try:
        if not os.path.exists(json_path):
            print(f"File tidak ditemukan: {json_path}")
            return

        with open(json_path, "r", encoding="utf-8") as f:
            data_json = json.load(f)

        df = json_normalize(data_json)

        # Konversi hanya kolom tanggal
        for col in df.columns:
            if is_date_column(col):
                df[col] = pd.to_datetime(df[col], errors="ignore", dayfirst=True)

        if not excel_path:
            excel_path = os.path.splitext(json_path)[0] + ".xlsx"

        df.to_excel(excel_path, index=False)
        print(f"Berhasil: {excel_path}")

    except Exception as e:
        print(f"Error saat memproses {json_path}: {e}")

# -----------------------------
# Fungsi untuk memproses semua file di folder
# -----------------------------
def process_folder_json(folder_input, folder_output=None):
    if not os.path.exists(folder_input):
        print(f"Folder tidak ditemukan: {folder_input}")
        return

    if folder_output is None:
        folder_output = folder_input
    os.makedirs(folder_output, exist_ok=True)

    json_files = [
        f for f in os.listdir(folder_input)
        if f.lower().endswith((".json",".txt",".xlsx",".csv"))
    ]

    if not json_files:
        print("Tidak ada file JSON/TXT di folder.")
        return

    print(f"Ditemukan {len(json_files)} file JSON/TXT di {folder_input}\n")

    for file_name in json_files:
        file_path = os.path.join(folder_input, file_name)
        excel_name = os.path.splitext(file_name)[0] + ".xlsx"
        excel_path = os.path.join(folder_output, excel_name)
        convert_json_to_excel(file_path, excel_path)

    print("Selesai memproses semua file.")

# -----------------------------
# Jalankan langsung
# -----------------------------
if __name__ == "__main__":
    folder_input = r"C:\Users\deowi\AppData\Local\Programs\Python\Python313\Deo Project\Data Transform\Input"
    folder_output = r"C:\Users\deowi\AppData\Local\Programs\Python\Python313\Deo Project\Data Transform\Output"

    process_folder_json(folder_input, folder_output)
