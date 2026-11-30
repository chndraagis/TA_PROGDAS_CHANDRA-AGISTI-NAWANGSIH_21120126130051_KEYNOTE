from pathlib import Path
from urllib.request import urlretrieve

# Folder penyimpanan suara
ASSET_DIR = Path(__file__).parent / "assets" / "piano"
ASSET_DIR.mkdir(parents=True, exist_ok=True)

# Sumber suara piano
BASE_URL = (
    "https://raw.githubusercontent.com/"
    "facebookincubator/Meta-open-sound/main/"
    "systems/instruments/meta-piano/ogg/"
)

# Nama nada
NOTE_NAMES = [
    "C", "Cs", "D", "Ds", "E", "F",
    "Fs", "G", "Gs", "A", "As", "B"
]

# Mengunduh dua oktaf: C4 sampai B5
for semitone in range(36):
    note = NOTE_NAMES[semitone % 12]
    octave = 4 + semitone // 12

    filename = (
        f"INSPiano_Vel03_{note}{octave}_01.ogg"
    )

    url = BASE_URL + filename
    destination = ASSET_DIR / filename

    if destination.exists() and destination.stat().st_size > 0:
        print(f"Sudah tersedia: {filename}")
        continue

    try:
        print(f"Mengunduh: {filename}")
        urlretrieve(url, destination)
        print("Berhasil!")

    except Exception as error:
        print(f"Gagal mengunduh {filename}: {error}")

print("\nProses pengunduhan selesai.")
