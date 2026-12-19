#!/usr/bin/env python3
"""Package the existing free materials as one uploadable Claude Skill."""
from pathlib import Path
import argparse
import hashlib
import json
import runpy
import zipfile

ROOT = Path(__file__).resolve().parents[1]
NAME = 'thinkwithblack-365'
ENTRY = 'claude/' + NAME + '/SKILL.md'
MARKETPLACE = '.claude-plugin/marketplace.json'
RESOURCE_EXCLUDED = {ENTRY, MARKETPLACE, 'README.md', 'RELEASE.md', 'CHANGELOG.md', 'CONTRIBUTING.md'}
FREE = runpy.run_path(str(Path(__file__).with_name('build-free-edition.py')))


def verify(root, manifest=None):
    manifest = manifest or FREE['load'](root)
    metadata = FREE['skill_metadata'](root / ENTRY)
    if metadata['name'] != NAME or len(metadata['description']) > 1024:
        raise ValueError('Invalid Claude Skill metadata')
    market = json.loads((root / MARKETPLACE).read_text())
    if market.get('name') != NAME or not market.get('owner', {}).get('name'):
        raise ValueError('Invalid Claude marketplace metadata')
    plugins = market.get('plugins', [])
    if len(plugins) != 1:
        raise ValueError('Expected one Claude installation entry')
    entry = plugins[0]
    if (entry.get('name') != NAME or entry.get('source') != './'
            or entry.get('strict') is not False
            or entry.get('skills') != ['./claude/' + NAME]):
        raise ValueError('Invalid Claude marketplace Skill source')
    if (root / '.claude-plugin/plugin.json').exists():
        raise ValueError('Marketplace entry supplies the Claude manifest')
    for item in manifest['entries'] + manifest.get('supplements', []):
        if not (root / item['pack']).is_file():
            raise ValueError('Missing Claude method pack: ' + item['pack'])
    return manifest


def package(root, destination, manifest, content):
    verify(root, manifest)
    destination = destination.resolve()
    if destination.is_relative_to(root.resolve()):
        raise ValueError('Output directory must be outside the source repository')
    destination.mkdir(parents=True, exist_ok=True)
    resources = sorted(rel for rel in set(content) - RESOURCE_EXCLUDED
                       if not rel.startswith('en/'))
    wrapper = (root / ENTRY).read_text().replace('../../', './resources/').encode()
    members = {NAME + '/SKILL.md': wrapper}
    members.update({NAME + '/resources/' + rel: (root / rel).read_bytes()
                    for rel in resources})
    uncompressed = sum(len(data) for data in members.values())
    if uncompressed >= 30_000_000:
        raise ValueError('Claude Skill payload must stay below 30 MB uncompressed')
    target = destination / ('ThinkWithBlack-Claude-' + manifest['version'] + '.zip')
    with zipfile.ZipFile(target, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, data in sorted(members.items()):
            info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)
    return target.name, {
        'sha256': hashlib.sha256(target.read_bytes()).hexdigest(),
        'fileCount': len(members),
        'skillCount': 1,
        'methodCount': len(manifest['entries']),
        'supplementCount': len(manifest.get('supplements', [])),
        'format': 'claude-skill',
        'language': 'zh-TW',
        'uncompressedBytes': uncompressed,
        'compressedBytes': target.stat().st_size,
    }


def build(root, destination):
    manifest, generated = FREE['verify'](root)
    english = FREE['english_builder'](root)
    content = sorted(set(FREE['source_files'](manifest)) | set(generated)
                     | {'en/' + rel for rel in english['paths'](root)})
    return package(root, destination, manifest, content)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['verify', 'package'])
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if args.action == 'verify':
        verify(ROOT)
        print('Verified Claude marketplace and Skill entry')
    else:
        if not args.output:
            parser.error('--output is required')
        name, receipt = build(ROOT, args.output)
        print(json.dumps({name: receipt}, ensure_ascii=False, indent=2))
