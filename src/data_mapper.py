from spotify_models import SpotifyAlbum, SpotifyArtist, SpotifyTrack


def map_spotify_album(body: dict) -> SpotifyAlbum:
    album_data = body["data"]["albumUnion"]

    artists = [
        SpotifyArtist(id=artist["id"], name=artist["profile"]["name"])
        for artist in album_data["artists"]["items"]
    ]

    tracks = []
    discs_and_their_track_count = {}
    for track_item in album_data["tracksV2"]["items"]:
        track_info = track_item["track"]
        disc_number = track_info["discNumber"]
        discs_and_their_track_count[disc_number] = (
            discs_and_their_track_count.get(disc_number, 0) + 1
        )

        tracks.append(
            SpotifyTrack(
                id=track_info["uri"],
                duration_ms=track_info["duration"]["totalMilliseconds"],
                disc_number=disc_number,
                track_number=track_info["trackNumber"],
                is_explicit=(track_info["contentRating"]["label"] == "EXPLICIT"),
                title=track_info["name"],
                artists=[
                    SpotifyArtist(id=artist["uri"], name=artist["profile"]["name"])
                    for artist in track_info["artists"]["items"]
                ],
            )
        )

    return SpotifyAlbum(
        id=album_data["uri"],
        title=album_data["name"],
        label=album_data.get("label", ""),
        cover_url=album_data["coverArt"]["sources"][-1]["url"],
        released_at_iso=album_data["date"]["isoString"],
        tracks=tracks,
        artists=artists,
        discs_and_their_track_count=discs_and_their_track_count,
    )


if __name__ == "__main__":
    import json
    from rich import print

    with open("logs/response-1774543657.6685863.json", "r", encoding="utf-8") as f:
        spotify_response = json.load(f)

    album = map_spotify_album(spotify_response)
    print(album)
