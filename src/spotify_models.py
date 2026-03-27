from dataclasses import dataclass


@dataclass
class SpotifyArtist:
    id: str
    name: str


@dataclass
class SpotifyTrack:
    id: str
    duration_ms: int
    disc_number: int
    track_number: int
    is_explicit: bool
    title: str
    artists: list[SpotifyArtist]


@dataclass
class SpotifyAlbum:
    id: str
    title: str
    label: str
    cover_url: str
    released_at_iso: str
    tracks: list[SpotifyTrack]
    artists: list[SpotifyArtist]
    discs_and_their_track_count: dict[int, int]
