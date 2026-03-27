# album_union = body["data"]["albumUnion"]
# if album_union["isPreRelease"]:
#     print("[blue]This album is a pre-release.[/blue]")

#     release_date = datetime.strptime(
#         album_union["preReleaseEndDateTime"], "%Y-%m-%dT%H:%M:%SZ"
#     )
#     now = datetime.utcnow()
#     time_until_release = (release_date - now).total_seconds()

#     print(
#         f"[cyan]Time until release: {album_union['preReleaseEndDateTime']} seconds[/cyan]"
#     )
#     print(
#         f"[cyan]Left: Days: {time_until_release // 86400}, Hours: {(time_until_release % 86400) // 3600}, Minutes: {(time_until_release % 3600) // 60}, Seconds: {time_until_release % 60}[/cyan]"
#     )
# else:
#     print("[green]This album is not a pre-release.[/green]")
