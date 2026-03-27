# `album-tagger`

**Use case:** Imagine buying (and downloading) your favorite artist's album on Bandcamp to support them, but then realizing that you can't [scrobble](https://en.wiktionary.org/wiki/scrobble#Verb_2) it correctly. For example, Spotify might handle featured artists differently (i. e. add or remove a "feat." in the title) or add a suffix to tracks.

This automatic CLI tool tags albums with Spotify's metadata for an optimal scrobbling experience and a consistent music library.

Even if your local download is missing songs, has a different tracklist etc., the tool will try to match the tracks automatically (`--force` mode).

***

Formerly known as `album-drop-analysis`, this project used to function as a tool to fetch Spotify album release countdowns.

## To-Do

- [ ] Album search, so that the Spotify album URL doesn't have to be provided


```bash
uv run src/main.py <album_folder> (<spotify_album_url>) (--force)
```
