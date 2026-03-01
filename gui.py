import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

import converter


class ConverterApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("MP4 to MP3 Converter")
        self.resizable(False, False)

        self.input_path = tk.StringVar()
        self.output_path = tk.StringVar()
        self.overwrite = tk.BooleanVar(value=False)

        self._build_ui()

    def _build_ui(self) -> None:
        padding = {"padx": 10, "pady": 6}

        input_frame = ttk.LabelFrame(self, text="Input")
        input_frame.grid(row=0, column=0, sticky="ew", **padding)

        ttk.Entry(input_frame, textvariable=self.input_path, width=60).grid(
            row=0, column=0, columnspan=2, padx=6, pady=6
        )
        ttk.Button(input_frame, text="Browse File", command=self._browse_input_file).grid(
            row=1, column=0, padx=6, pady=6, sticky="w"
        )
        ttk.Button(
            input_frame, text="Browse Folder", command=self._browse_input_folder
        ).grid(row=1, column=1, padx=6, pady=6, sticky="w")

        output_frame = ttk.LabelFrame(self, text="Output (optional)")
        output_frame.grid(row=1, column=0, sticky="ew", **padding)

        ttk.Entry(output_frame, textvariable=self.output_path, width=60).grid(
            row=0, column=0, columnspan=3, padx=6, pady=6
        )
        ttk.Button(output_frame, text="Output File", command=self._browse_output_file).grid(
            row=1, column=0, padx=6, pady=6, sticky="w"
        )
        ttk.Button(
            output_frame, text="Output Folder", command=self._browse_output_folder
        ).grid(row=1, column=1, padx=6, pady=6, sticky="w")
        ttk.Button(output_frame, text="Clear", command=lambda: self.output_path.set("")).grid(
            row=1, column=2, padx=6, pady=6, sticky="w"
        )

        options_frame = ttk.Frame(self)
        options_frame.grid(row=2, column=0, sticky="ew", **padding)

        ttk.Checkbutton(
            options_frame, text="Overwrite existing MP3 files", variable=self.overwrite
        ).grid(row=0, column=0, sticky="w")

        action_frame = ttk.Frame(self)
        action_frame.grid(row=3, column=0, sticky="ew", **padding)

        self.start_button = ttk.Button(
            action_frame, text="Start Conversion", command=self._start_conversion
        )
        self.start_button.grid(row=0, column=0, padx=6, pady=6, sticky="w")

        log_frame = ttk.LabelFrame(self, text="Status")
        log_frame.grid(row=4, column=0, sticky="ew", **padding)

        self.log_box = tk.Text(log_frame, height=8, width=70, state="disabled")
        self.log_box.grid(row=0, column=0, padx=6, pady=6)

    def _log(self, message: str) -> None:
        self.log_box.configure(state="normal")
        self.log_box.insert(tk.END, message + "\n")
        self.log_box.see(tk.END)
        self.log_box.configure(state="disabled")

    def _browse_input_file(self) -> None:
        path = filedialog.askopenfilename(
            title="Select MP4 file", filetypes=[("MP4 files", "*.mp4"), ("All files", "*.*")]
        )
        if path:
            self.input_path.set(path)

    def _browse_input_folder(self) -> None:
        path = filedialog.askdirectory(title="Select folder with MP4 files")
        if path:
            self.input_path.set(path)

    def _browse_output_file(self) -> None:
        path = filedialog.asksaveasfilename(
            title="Save MP3 as",
            defaultextension=".mp3",
            filetypes=[("MP3 files", "*.mp3"), ("All files", "*.*")],
        )
        if path:
            self.output_path.set(path)

    def _browse_output_folder(self) -> None:
        path = filedialog.askdirectory(title="Select output folder")
        if path:
            self.output_path.set(path)

    def _start_conversion(self) -> None:
        input_value = self.input_path.get().strip()
        if not input_value:
            messagebox.showerror("Missing input", "Please select a file or folder.")
            return

        output_value = self.output_path.get().strip() or None
        overwrite = self.overwrite.get()

        self.start_button.configure(state="disabled")
        self._log("Starting conversion...")

        def run() -> None:
            try:
                converter.convert_path(
                    Path(input_value).expanduser().resolve(),
                    Path(output_value).expanduser().resolve() if output_value else None,
                    overwrite=overwrite,
                )
                status_message = "Done."
            except Exception as exc:
                status_message = f"Error: {exc}"
            finally:
                self.after(0, lambda: self._on_finished(status_message))

        threading.Thread(target=run, daemon=True).start()

    def _on_finished(self, message: str) -> None:
        self._log(message)
        self.start_button.configure(state="normal")
        if message.startswith("Error:"):
            messagebox.showerror("Conversion failed", message)
        else:
            messagebox.showinfo("Conversion complete", message)


if __name__ == "__main__":
    app = ConverterApp()
    app.mainloop()

