import argparse
import sys
from pathlib import Path

from moviepy.editor import AudioFileClip, VideoFileClip


def convert_single_file(input_path: Path, output_path: Path) -> None:
    """Convert a single MP4 file to MP3."""
    if not input_path.is_file():
        raise FileNotFoundError(f"Input file does not exist: {input_path}")

    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Use VideoFileClip to properly extract audio from MP4
    with VideoFileClip(str(input_path)) as video:
        if video.audio is None:
            raise ValueError(f"No audio track found in file: {input_path}")
        video.audio.write_audiofile(str(output_path), codec="mp3")


def convert_path(input_path: Path, output: Path | None = None, overwrite: bool = False) -> None:
    """
    Convert a path (file or directory).

    - If input is a file: convert that file.
    - If input is a directory: recursively convert all .mp4 files.
    """
    if not input_path.exists():
        raise FileNotFoundError(f"Input path does not exist: {input_path}")

    if input_path.is_file():
        if input_path.suffix.lower() != ".mp4":
            raise ValueError("Input file must have .mp4 extension")

        if output is None:
            output = input_path.with_suffix(".mp3")
        elif output.is_dir():
            output = output / (input_path.stem + ".mp3")

        if output.exists() and not overwrite:
            print(f"Skipping existing file (use --overwrite to replace): {output}")
            return

        print(f"Converting {input_path} -> {output}")
        convert_single_file(input_path, output)
        return

    # Directory: walk and convert
    output_dir = output if output is not None else input_path
    if output_dir.is_file():
        raise ValueError("When input is a directory, output must be a directory or omitted")

    mp4_files = list(input_path.rglob("*.mp4"))
    if not mp4_files:
        print(f"No .mp4 files found in directory: {input_path}")
        return

    for mp4_file in mp4_files:
        # Preserve relative folder structure under output_dir
        rel = mp4_file.relative_to(input_path)
        target_mp3 = output_dir / rel.with_suffix(".mp3")

        if target_mp3.exists() and not overwrite:
            print(f"Skipping existing file (use --overwrite to replace): {target_mp3}")
            continue

        print(f"Converting {mp4_file} -> {target_mp3}")
        try:
            convert_single_file(mp4_file, target_mp3)
        except Exception as e:  # continue on errors, just log
            print(f"Failed to convert {mp4_file}: {e}", file=sys.stderr)


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Convert MP4 video files to MP3 audio.",
    )
    parser.add_argument(
        "input",
        help="Input MP4 file or directory containing MP4 files.",
    )
    parser.add_argument(
        "-o",
        "--output",
        help="Output file or directory. "
        "If not set: for a file, uses same name with .mp3; for a directory, uses the same directory.",
    )
    parser.add_argument(
        "-f",
        "--overwrite",
        action="store_true",
        help="Overwrite existing MP3 files.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    input_path = Path(args.input).expanduser().resolve()
    output_path = Path(args.output).expanduser().resolve() if args.output else None

    try:
        convert_path(input_path, output_path, overwrite=args.overwrite)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())


