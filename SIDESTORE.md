# OpenScreens iOS via SideStore

Unofficial unsigned iOS IPA builds from this fork, for SideStore/AltStore
re-signing. Upstream: https://github.com/burakgon/OpenScreens

## Add the source in SideStore

Sources → + → paste:

```
https://raw.githubusercontent.com/YetiL/OpenScreens/main/sidestore.json
```

Then install OpenScreens from that source. Requires iOS 26 or later.
With a free Apple ID the app expires after 7 days; refresh it in SideStore.
iCloud key-value sync may not work under free-account signing.

## Automatic updates

The **Auto update OpenScreens iOS** workflow checks the latest official stable
release at `burakgon/OpenScreens` every six hours. If it is already published,
the workflow exits without rebuilding. Otherwise it merges the released tag into
this fork (never unreleased upstream main), uses a verified CircleCI artifact
for that commit when available, falls back to a standard GitHub macOS runner,
and publishes a versioned IPA and checksum before updating `sidestore.json`.
The source URL above stays the same for every release. Refresh the existing
source in SideStore to see new versions; device signing and installation are
still handled by SideStore.

GitHub may pause scheduled workflows in inactive forks; in that case enable
the workflow under Actions. Merge conflicts or failed builds leave the last
working published source unchanged.

## Publish a build manually

The automatic workflow can also be run manually from Actions → Run workflow.
The original **iOS IPA (SideStore)** workflow remains available for a manual
build of the fork's current source.
