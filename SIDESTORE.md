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

## Publish a new build

Sync this fork with upstream, then run the **iOS IPA (SideStore)** workflow
(Actions tab → Run workflow). It builds the IPA on a standard `xcode-27`
runner (free in this public repository), publishes a GitHub Release tagged
`ios-v<version>`, and updates `sidestore.json` with the real size and date.
