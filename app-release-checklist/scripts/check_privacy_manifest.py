#!/usr/bin/env python3
"""Check every PrivacyInfo.xcprivacy in an iOS build against Apple's tracking rules (TN3181).

Usage: check_privacy_manifest.py <path to .xcarchive, .app or .ipa>
Exit 0 when clean, 1 on a violation, 2 on bad input.

Rules: NSPrivacyTracking true needs a non-empty NSPrivacyTrackingDomains; listed domains need
NSPrivacyTracking true. Violations are rejected as Invalid Binary (ITMS-91064) after submission.
"""
import os
import plistlib
import sys
import tempfile
import zipfile


def app_root(path):
    if path.endswith('.ipa'):
        tmp = tempfile.mkdtemp()
        zipfile.ZipFile(path).extractall(tmp)
        path = os.path.join(tmp, 'Payload')
    if path.endswith('.xcarchive'):
        path = os.path.join(path, 'Products', 'Applications')
    if not path.endswith('.app'):
        apps = [d for d in os.listdir(path) if d.endswith('.app')] if os.path.isdir(path) else []
        if not apps:
            sys.exit(f'No .app found under {path}')
        path = os.path.join(path, apps[0])
    return path


def main():
    if len(sys.argv) != 2 or not os.path.exists(sys.argv[1]):
        print(__doc__)
        sys.exit(2)
    root = app_root(sys.argv[1].rstrip('/'))
    found, bad = 0, []
    for dp, _, files in os.walk(root):
        if 'PrivacyInfo.xcprivacy' not in files:
            continue
        found += 1
        p = os.path.join(dp, 'PrivacyInfo.xcprivacy')
        rel = os.path.relpath(p, root)
        try:
            d = plistlib.load(open(p, 'rb'))
        except Exception as e:  # malformed plist is its own rejection (ITMS-91056)
            bad.append((rel, f'unreadable plist: {e}'))
            continue
        tracking, domains = d.get('NSPrivacyTracking'), d.get('NSPrivacyTrackingDomains')
        if tracking is True and not domains:
            bad.append((rel, 'NSPrivacyTracking true but no tracking domains'))
        if domains and tracking is not True:
            bad.append((rel, 'tracking domains listed but NSPrivacyTracking not true'))
    print(f'{found} manifests checked in {os.path.basename(root)}')
    for rel, why in bad:
        print(f'FAIL {rel}: {why}')
    print('OK: no tracking violations' if not bad else f'{len(bad)} violation(s)')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
