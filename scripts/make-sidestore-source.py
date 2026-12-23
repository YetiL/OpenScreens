#!/usr/bin/env python3
"""Generate the SideStore/AltStore source JSON for the iOS IPA release.

Reads privacy usage descriptions from the built app's Info.plist and any
entitlements actually embedded in the (unsigned) app, so appPermissions
matches the IPA SideStore downloads.
"""

import argparse
import json
import plistlib
import subprocess
import sys
from pathlib import Path

REPO = "YetiL/OpenScreens"
RAW = f"https://raw.githubusercontent.com/{REPO}/main"


def embedded_entitlements(app: Path) -> list:
    try:
        result = subprocess.run(
            ["codesign", "-d", "--entitlements", ":-", str(app)],
            capture_output=True,
            timeout=30,
        )
    except (OSError, subprocess.TimeoutExpired):
        return []
    out = result.stdout
    start = out.find(b"<?xml")
    if start < 0:
        return []
    try:
        parsed = plistlib.loads(out[start:])
    except Exception:
        return []
    if isinstance(parsed, dict):
        return sorted(parsed.keys())
    return []


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--app", required=True)
    parser.add_argument("--ipa", required=True)
    parser.add_argument("--version", required=True)
    parser.add_argument("--build", required=True)
    parser.add_argument("--bundle-id", required=True)
    parser.add_argument("--min-os", required=True)
    parser.add_argument("--download-url", required=True)
    parser.add_argument("--date", required=True)
    parser.add_argument("--output", default="sidestore.json")
    args = parser.parse_args()

    app = Path(args.app)
    ipa = Path(args.ipa)
    with open(app / "Info.plist", "rb") as fh:
        info = plistlib.load(fh)

    # Fail loudly if the built app does not match what the source claims.
    actual_bundle = info.get("CFBundleIdentifier")
    actual_version = info.get("CFBundleShortVersionString")
    actual_build = str(info.get("CFBundleVersion"))
    if actual_bundle != args.bundle_id:
        print(f"bundle id mismatch: {actual_bundle} != {args.bundle_id}", file=sys.stderr)
        return 1
    if actual_version != args.version or actual_build != args.build:
        print(
            f"version mismatch: {actual_version} ({actual_build}) "
            f"!= {args.version} ({args.build})",
            file=sys.stderr,
        )
        return 1

    privacy = {
        key: value
        for key, value in sorted(info.items())
        if key.endswith("UsageDescription") and isinstance(value, str)
    }

    source = {
        "name": "OpenScreens (YetiL fork)",
        "subtitle": "Unofficial iOS builds of OpenScreens for SideStore.",
        "description": (
            "Unsigned iOS IPA builds of OpenScreens, built from source in "
            "GitHub Actions on the public YetiL/OpenScreens fork. "
            "SideStore re-signs the app with your Apple ID; with a free "
            "account it expires after 7 days and needs refreshing. "
            "Upstream project: https://github.com/burakgon/OpenScreens"
        ),
        "iconURL": f"{RAW}/docs/images/icon.png",
        "website": f"https://github.com/{REPO}",
        "featuredApps": [args.bundle_id],
        "apps": [
            {
                "name": "OpenScreens",
                "bundleIdentifier": args.bundle_id,
                "developerName": "Burak Goncu (unofficial fork build)",
                "subtitle": "Control your Mac from iPhone and iPad.",
                "localizedDescription": (
                    "Remote desktop for Mac, iPhone and iPad. Control a Mac "
                    "the way Apple's own Screen Sharing does, High "
                    "Performance and sound included. Also Windows over "
                    "Remote Desktop and Linux over VNC. No account, no "
                    "subscription. Requires iOS 26 or later. This is an "
                    "unofficial unsigned build for SideStore re-signing; "
                    "iCloud key-value sync may not work under free-account "
                    "signing."
                ),
                "iconURL": f"{RAW}/docs/images/icon.png",
                "category": "utilities",
                "screenshots": [
                    {
                        "imageURL": f"{RAW}/docs/images/ios-library.png",
                        "width": 644,
                        "height": 1400,
                    },
                    {
                        "imageURL": f"{RAW}/docs/images/ios-session.png",
                        "width": 644,
                        "height": 1400,
                    },
                    {
                        "imageURL": f"{RAW}/docs/images/ios-nearby.png",
                        "width": 644,
                        "height": 1400,
                    },
                ],
                "versions": [
                    {
                        "version": args.version,
                        "buildVersion": args.build,
                        "date": args.date,
                        "localizedDescription": (
                            f"OpenScreens {args.version} (build {args.build}) "
                            "for iOS, built from source in GitHub Actions. "
                            "Unsigned IPA for SideStore/AltStore re-signing."
                        ),
                        "downloadURL": args.download_url,
                        "size": ipa.stat().st_size,
                        "minOSVersion": args.min_os,
                    }
                ],
                "appPermissions": {
                    "entitlements": embedded_entitlements(app),
                    "privacy": privacy,
                },
            }
        ],
        "news": [],
    }

    Path(args.output).write_text(
        json.dumps(source, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"wrote {args.output}: {args.version} ({args.build}), {ipa.stat().st_size} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
