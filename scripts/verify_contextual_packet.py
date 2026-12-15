"""Check an isolated v2.1 packet's versions, allowlist and checksums before annotation."""
import argparse
import hashlib
import json
import stat
from pathlib import Path

VERIFIER_REVISION = 'runtime-dirs-r1'
ALLOWED_RUNTIME_DIRECTORIES = frozenset({'.agents', '.aws', '.codex', '.git'})


def require_regular_file(path):
    # lstat never follows symlinks and rejects directories/FIFOs before reading.
    if not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError(f'Required packet entry must be a regular non-symlink file: {path.name}')


def verify(root):
    require_regular_file(root/'packet_manifest.json')
    manifest = json.loads((root/'packet_manifest.json').read_text())
    if manifest['protocol_version'] != '2.1' or manifest['schema_version'] != 2:
        raise ValueError('Expected protocol v2.1 with unchanged schema v2')
    name = manifest['batch']['file']
    if name not in {f'batch_{n:02d}.jsonl' for n in range(1, 22)}:
        raise ValueError('Invalid batch filename')
    expected = {name, 'review_protocol_v2_1.md', 'review_schema_v2.json',
                'ANNOTATION_SESSION_PROMPT.md', 'validate_batch.py', 'verify_packet.py'}
    if set(manifest['files_sha256']) != expected:
        raise ValueError('Packet allowlist mismatch')
    if manifest['batch'].get('records') != 12 or manifest['batch'].get('sha256') != manifest['files_sha256'][name]:
        raise ValueError('Batch manifest metadata mismatch')
    required = expected | {'packet_manifest.json'}
    entries = {p.name: p for p in root.iterdir()}
    if not required <= set(entries):
        raise ValueError('Missing required packet file')
    for entry_name in set(entries) - required:
        # Only inspect the entry type, never list/read/traverse runtime contents.
        if entry_name not in ALLOWED_RUNTIME_DIRECTORIES or not stat.S_ISDIR(entries[entry_name].lstat().st_mode):
            raise ValueError('Use a fresh isolated packet directory without extra files or unexpected directories')
    for entry_name in required:
        require_regular_file(entries[entry_name])
    for filename, digest in manifest['files_sha256'].items():
        path = root/filename
        if path.is_symlink() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f'Packet hash mismatch: {filename}')
    if json.loads((root/'review_schema_v2.json').read_text())['version'] != 2:
        raise ValueError('Schema metadata changed')
    protocol = (root/'review_protocol_v2_1.md').read_text()
    prompt = (root/'ANNOTATION_SESSION_PROMPT.md').read_text()
    if not protocol.startswith('# Full-continuation review protocol v2.1'):
        raise ValueError('Wrong protocol title')
    if 'Applicable annotation protocol: v2.1' not in prompt or 'read the complete' not in prompt:
        raise ValueError('Prompt does not require the applicable full protocol')
    rows = [json.loads(line) for line in (root/name).read_text().splitlines() if line.strip()]
    if len(rows) != 12 or len({r['review_id'] for r in rows}) != 12:
        raise ValueError('Expected 12 unique review IDs')
    return {'passed': True, 'protocol_version': '2.1', 'schema_version': 2,
            'packet_verifier_revision': VERIFIER_REVISION,
            'batch': name, 'records': 12, 'semantic_assessment_performed': False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--packet-dir', type=Path, default=Path.cwd())
    args = parser.parse_args()
    try:
        result = verify(args.packet_dir)
    except (ValueError, KeyError, OSError) as exc:
        print(json.dumps({'passed': False, 'error': str(exc)}))
        raise SystemExit(1)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
