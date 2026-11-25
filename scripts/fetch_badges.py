"""Download each Mod's multi-badge from its Steam Workshop description into docs/assets/img/mods/steam/<slug>/badge.svg.

The Steam description is the one place a Mod's Build, topology, status and version are set. NoxDocs shows the badge the
description carries, so nothing is typed twice.

    python scripts/fetch_badges.py              every Mod listed in scripts/steam_mods.json
    python scripts/fetch_badges.py --mod rdr-menu-theme
    python scripts/fetch_badges.py --live-only  only Mods that have a page in docs/mods/
    python scripts/fetch_badges.py --check      report the badges Steam has, change nothing

One request to Steam's public GetPublishedFileDetails API (no key) returns every description. The first [img] in each
description that points at i.obnox.dev with a name starting B<build> is the multi-badge. Only that host is downloaded, and
only an SVG is accepted. A Mod whose description has no badge stops the run with an error and writes nothing for it, so a
badge that disappears from Steam is noticed instead of silently kept.

A Mod that has a page (docs/mods/<slug>.md) is written to docs/assets/img/mods/steam/<slug>/. Any other Mod goes to
drafts/img/mods/steam/<slug>/ (gitignored), the same split fetch_steam_images.py uses.
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIVE_ROOT = os.path.join(ROOT, 'docs', 'assets', 'img', 'mods', 'steam')
DRAFT_ROOT = os.path.join(ROOT, 'drafts', 'img', 'mods', 'steam')
MODS_FILE = os.path.join(ROOT, 'scripts', 'steam_mods.json')
API = 'https://api.steampowered.com/ISteamRemoteStorage/GetPublishedFileDetails/v1/'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36'
BADGE = re.compile(r'\[img\](https://i\.obnox\.dev/(B\d+_[A-Za-z0-9_]+))\[/img\]')
MAX_BYTES = 200 * 1024


def request(url, data=None):
    req = urllib.request.Request(url, data=data, headers={'User-Agent': UA})
    try:
        return urllib.request.urlopen(req, timeout=60).read()
    except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
        raise SystemExit('network problem for %s: %s' % (url, e))


def descriptions(ids):
    data = {'itemcount': str(len(ids))}
    for n, item_id in enumerate(ids):
        data['publishedfileids[%d]' % n] = item_id
    reply = json.loads(request(API, urllib.parse.urlencode(data).encode()).decode('utf-8'))
    out = {}
    for d in reply['response']['publishedfiledetails']:
        if d.get('result') == 1:
            out[d['publishedfileid']] = d.get('description', '')
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mod')
    ap.add_argument('--live-only', action='store_true', help='skip Mods without a page in docs/mods/')
    ap.add_argument('--check', action='store_true', help='report only, write nothing')
    args = ap.parse_args()
    mods = json.load(open(MODS_FILE, encoding='utf-8'))
    if args.mod:
        if args.mod not in mods:
            sys.exit('%s is not in scripts/steam_mods.json' % args.mod)
        mods = {args.mod: mods[args.mod]}
    if args.live_only:
        mods = {s: i for s, i in mods.items() if os.path.exists(os.path.join(ROOT, 'docs', 'mods', s + '.md'))}
    found = descriptions(list(mods.values()))
    problems = []
    for slug, item_id in mods.items():
        if item_id not in found:
            problems.append('%s (%s): Steam returned no details for this item' % (slug, item_id))
            continue
        m = BADGE.search(found[item_id])
        if not m:
            problems.append('%s (%s): the description has no multi-badge (an i.obnox.dev image named B<build>_...)' % (slug, item_id))
            continue
        url, name = m.group(1), m.group(2)
        if args.check:
            print('%-26s %s' % (slug, name))
            continue
        svg = request(url)
        if len(svg) > MAX_BYTES or not svg.lstrip().startswith((b'<svg', b'<?xml')):
            problems.append('%s: %s is not a small SVG, not written' % (slug, name))
            continue
        live = os.path.exists(os.path.join(ROOT, 'docs', 'mods', slug + '.md'))
        folder = os.path.join(LIVE_ROOT if live else DRAFT_ROOT, slug)
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, 'badge.svg')
        if os.path.exists(path) and open(path, 'rb').read() == svg:
            print('%-26s unchanged   %s' % (slug, name))
        else:
            open(path, 'wb').write(svg)
            print('%-26s written     %s' % (slug, name))
    for p in problems:
        print('ERROR ' + p)
    if problems:
        sys.exit(1)


if __name__ == '__main__':
    main()
