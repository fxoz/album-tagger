import asyncio

import sys
import json
import pathlib

from rich import print

import tagger
import data_mapper
import spotify_fetcher

ALLOWED_SUFFIXES = {
    ".mp3",
    ".wav",
    ".flac",
    ".aac",
    ".m4a",
    ".ogg",
    ".wma",
    ".alac",
    ".aiff",
    ".opus",
}


async def main():
    if not len(sys.argv) > 1:
        print(
            "[red]Usage: <album_folder> (<spotify_album_url>) (--force)[/red]"
        )  # !TODO ignore --force if the length already matches
        sys.exit(1)

    force_track_matching = "--force" in sys.argv

    # if len(sys.argv) > 2 and sys.argv[2].startswith("http"):
    #     url = sys.argv[2]
    # else:
    #     print("[red]Error: Spotify album URL is required as the second argument.[/red]")
    #     sys.exit(1)

    # album = data_mapper.map_spotify_album(
    #     await spotify_fetcher.fetch_album_spotify(url)
    # )

    with open("logs/response-1774570052.5926945.json", "r", encoding="utf-8") as f:
        album = data_mapper.map_spotify_album(json.load(f))

    album_dir = pathlib.Path(sys.argv[1])

    if not album_dir.exists():
        print(f"[red]Directory {album_dir} does not exist.[/red]")
        sys.exit(1)

    files = sorted(album_dir.iterdir())
    if not len(files) == len(album.tracks) and not force_track_matching:
        print(
            f"[yellow]Warning: Number of files ({len(files)}) does not match number of tracks in Spotify data ({len(album.tracks)}). Use --force to continue anyway.[/yellow]"
        )
        sys.exit(1)

    common_substring = None
    if force_track_matching:
        common_substring = tagger.longest_common_substring([f.name for f in files])

    for idx, track_file in enumerate(files):
        if (
            not track_file.is_file()
            or track_file.suffix.lower() not in ALLOWED_SUFFIXES
        ):
            continue

        print(f"[blue]Processing {track_file.name}...[/blue]")
        tagger.tag_file(
            file_path=str(track_file),
            album=album,
            track_index=-1 if force_track_matching else idx,
            common_substring=common_substring,
        )


if __name__ == "__main__":
    asyncio.run(main())
