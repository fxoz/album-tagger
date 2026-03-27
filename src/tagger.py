import mutagen
import Levenshtein

from rich import print

from difflib import SequenceMatcher
from spotify_models import SpotifyAlbum


def longest_common_substring(strings: list[str]) -> str:
    common = strings[0]
    for s in strings[1:]:
        match = SequenceMatcher(None, common, s).find_longest_match(
            0, len(common), 0, len(s)
        )
        common = common[match.a : match.a + match.size]

    if len(common) < 3:
        return ""

    return common.strip()


def find_best_matching_track(
    file_path: str, album: SpotifyAlbum, common_substring: str = None
) -> int:
    file_path = file_path.replace("\\", "/")
    file_name = file_path.split("/")[-1]
    file_name = ".".join(file_name.split(".")[:-1])
    print(f"[blue]Finding best match for file '{file_name}'...[/blue]")

    best_index = -1
    best_score = -1.0
    for idx, track in enumerate(album.tracks):
        if common_substring:
            file_name = file_name.replace(common_substring, "")
            track.title = track.title.replace(common_substring, "")
        score = Levenshtein.ratio(file_name.lower(), track.title.lower())
        if score > best_score:
            best_score = score
            best_index = idx

    if best_score < 0.5:
        return -1

    return best_index


def tag_file(
    file_path: str,
    album: SpotifyAlbum,
    track_index: int = -1,
    common_substring: str = None,
) -> None:
    if track_index == -1:
        track_index = find_best_matching_track(file_path, album, common_substring)

    if track_index == -1:
        print(f"[red]Error: No matching track found for {file_path}. Skipping.[/red]")
        return

    track = album.tracks[track_index]
    print(
        f"[green]Tagging {file_path} with track '{track.title}' from album '{album.title}'.[/green]"
    )

    audio = mutagen.File(file_path)
    if audio is None:
        raise ValueError(f"Unsupported file format: {file_path}")

    # !TODO
    # audio["title"] = track.title
    # audio["artist"] = ", ".join(track.artists)
    # audio["album"] = album.title
    # audio["tracknumber"] = str(track_index + 1)
    # audio.save()
