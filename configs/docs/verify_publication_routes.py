#!/usr/bin/env python3
"""Check GNSS's public reader routes against the admitted publication manifest."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
import xml.etree.ElementTree as ET

SITE_URL = 'https://bijux.io/bijux-gnss/'
ROUTES = ('bijux-gnss-nav/quality/invariants/', 'bijux-gnss-core/interfaces/artifact-contracts/')


def verify(site: Path, manifest_path: Path) -> dict:
    manifest = json.loads(manifest_path.read_bytes())
    if manifest.get('schema') != 2 or manifest.get('site_url') != SITE_URL:
        raise ValueError('GNSS publication manifest has an unexpected identity')
    rows = manifest.get('files')
    if not isinstance(rows, list) or not all(isinstance(row, dict) and isinstance(row.get('path'), str) for row in rows):
        raise ValueError('GNSS publication file inventory is unavailable')
    files = {row['path']: row for row in rows}
    if len(files) != len(rows):
        raise ValueError('GNSS publication inventory contains duplicate paths')
    paths = ['index.html', 'search/search_index.json', 'sitemap.xml', *[route + 'index.html' for route in ROUTES]]
    for name in paths:
        entry = files.get(name)
        path = site / name
        if not entry or path.is_symlink() or not path.is_file():
            raise ValueError('Required GNSS route or search file is absent: ' + name)
        data = path.read_bytes()
        if entry.get('bytes') != len(data) or entry.get('sha256') != hashlib.sha256(data).hexdigest():
            raise ValueError('Required GNSS output differs from its admitted manifest: ' + name)
    index = json.loads((site / 'search/search_index.json').read_bytes())
    documents = index.get('docs')
    if not isinstance(documents, list):
        raise ValueError('GNSS search inventory is unavailable')
    if not all(isinstance(item, dict) and isinstance(item.get('location'), str) for item in documents):
        raise ValueError('GNSS search inventory contains an invalid location')
    locations = {item['location'].split('#', 1)[0] for item in documents}
    if not set(ROUTES) <= locations:
        raise ValueError('GNSS deep routes are absent from the search inventory')
    sitemap = ET.fromstring((site / 'sitemap.xml').read_bytes())
    urls = {element.text for element in sitemap.iter() if element.tag.endswith('loc')}
    if not {SITE_URL + route for route in ROUTES} <= urls:
        raise ValueError('GNSS deep routes are absent from the sitemap')
    return {'site_url': SITE_URL, 'bundle_sha256': manifest['bundle_sha256'], 'routes': list(ROUTES)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--site-dir', type=Path, required=True)
    parser.add_argument('--manifest', type=Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.site_dir, args.manifest), sort_keys=True))
        return 0
    except (OSError, ValueError, KeyError, ET.ParseError) as error:
        print('GNSS publication routes rejected: ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
