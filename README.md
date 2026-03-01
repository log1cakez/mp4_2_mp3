## MP4 to MP3 Converter (Python)

Simple command‑line tool to convert `.mp4` video files to `.mp3` audio.

### 1. Setup

1. **Create / activate a virtual environment (recommended)**:

```bash
python -m venv .venv
.venv\Scripts\activate
```

2. **Install dependencies**:

```bash
pip install -r requirements.txt
```

> If you see errors related to `ffmpeg`, install it and make sure it’s on your PATH.  
> On Windows, download FFmpeg and add the `bin` folder to the PATH environment variable.

### 2. Usage

From the project root (`mp4_2_mp3`), run:

- **Convert a single file**:

```bash
python converter.py "C:\path\to\video.mp4"
```

This creates `C:\path\to\video.mp3` next to the original.

- **Convert a single file to a specific output path**:

```bash
python converter.py "C:\path\to\video.mp4" -o "C:\output\audio.mp3"
```

- **Convert all `.mp4` files in a folder (recursively)**:

```bash
python converter.py "C:\path\to\videos_folder"
```

This writes `.mp3` files alongside the `.mp4` files, preserving sub‑folders.

- **Convert a folder into a separate output folder**:

```bash
python converter.py "C:\path\to\videos_folder" -o "C:\path\to\mp3_output"
```

- **Overwrite existing `.mp3` files**:

Add `-f` / `--overwrite`:

```bash
python converter.py "C:\path\to\videos_folder" -o "C:\path\to\mp3_output" -f
```

### 3. GUI (simple)

Run the Tkinter GUI:

```bash
python gui.py
```

Use the buttons to pick an input file or folder and an optional output file/folder.

### 4. Notes

- Only `.mp4` files are processed.
- Files without an audio track are skipped with an error message.
- Errors on individual files don’t stop the whole batch; they’re printed to stderr.


