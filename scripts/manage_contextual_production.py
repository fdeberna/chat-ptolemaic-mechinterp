"""Organizer-only extraction and structural collection; never assigns semantic labels."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import zipfile

from verify_contextual_packet import verify, require_regular_file
from validate_contextual_batch import jsonl, validate_batch

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT/'results/adapter_ablation/layer_localization_stage2/postrun_annotation_v2_1_runtime_dirs_r1'
RELEASE = BASE/'production_release'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def now():
    return datetime.now(timezone.utc).isoformat()


def save_tracker(tracker):
    temporary = RELEASE/'progress.json.tmp'
    with temporary.open('x') as f:
        json.dump(tracker, f, indent=2)
        f.write('\n')
    temporary.replace(RELEASE/'progress.json')


def context(batch):
    approval = read(RELEASE/'approval.json')
    if approval.get('status') != 'APPROVED_FOR_ANNOTATION' or batch not in approval['approved_batches']:
        raise ValueError('Batch is not authorized in this campaign approval')
    entry = next(r for r in read(BASE/'handoff_index.json') if r['batch'] == batch+'.jsonl')
    if entry['status'] != 'APPROVED_FOR_ANNOTATION':
        raise ValueError('Batch is not approved for annotation')
    tracker = read(RELEASE/'progress.json')
    row = next(r for r in tracker['batches'] if r['batch'] == batch)
    archive = Path(entry['archive'])
    require_regular_file(archive)
    if sha(archive) != entry['archive_sha256'] or row['archive_sha256'] != entry['archive_sha256']:
        raise ValueError('Archive provenance mismatch')
    packet = BASE/'packets'/batch
    verify(packet)
    if sha(packet/'packet_manifest.json') != entry['packet_manifest_sha256']:
        raise ValueError('Canonical manifest mismatch')
    return entry, tracker, row, packet


def configure_campaign(base):
    """Select an explicitly prepared campaign; preserve the legacy default layout."""
    global BASE, RELEASE
    BASE = base.expanduser().absolute()
    RELEASE = BASE/'release'


def start(batch, workspace):
    entry, tracker, row, packet = context(batch)
    workspace = workspace.expanduser().absolute()
    if workspace.resolve().is_relative_to(ROOT):
        raise ValueError('Use an isolated workspace outside the research repository')
    if workspace.exists() or workspace.is_symlink():
        raise ValueError('Workspace must be a new, nonexistent directory')
    if row['completion_status'] != 'NOT_STARTED':
        raise ValueError('Batch already started; preserve its attempt and resolve explicitly')
    manifest = read(packet/'packet_manifest.json')
    names = set(manifest['files_sha256']) | {'packet_manifest.json'}
    # Validate every ZIP entry before writing; never extract arbitrary member paths.
    with zipfile.ZipFile(entry['archive']) as z:
        if len(z.namelist()) != len(names) or set(z.namelist()) != names:
            raise ValueError('Unexpected archive membership')
        payload = {name: z.read(name) for name in names}
    if any(data != (packet/name).read_bytes() for name, data in payload.items()):
        raise ValueError('Archive contents differ from canonical packet')
    workspace.mkdir(parents=True, exist_ok=False)
    for name, data in payload.items():
        with (workspace/name).open('xb') as f:
            f.write(data)
    result = verify(workspace)
    row.update(completion_status='EXTRACTED_AWAITING_ANNOTATION', workspace=str(workspace),
               extracted_at=now(), packet_integrity_status='PASSED',
               structural_validation_status='PENDING_COMPLETED_BATCH')
    save_tracker(tracker)
    return {'batch': batch, 'workspace': str(workspace), 'packet_validation': result,
            'next': 'Open only this workspace in a fresh session and paste the reusable authorization prompt.'}


def collect(batch, workspace, validation_report=None):
    entry, tracker, row, packet = context(batch)
    workspace = workspace.expanduser().absolute()
    if row['completion_status'] != 'EXTRACTED_AWAITING_ANNOTATION' or str(workspace) != row['workspace']:
        raise ValueError('Return must match the recorded active workspace')
    destination = RELEASE/'returned'/batch
    if destination.exists():
        raise ValueError('Refusing to overwrite a previous return')
    # Outputs make strict directory-membership verification inappropriate after scoring.
    # Recheck every immutable packet file directly; do not traverse runtime directories.
    for name in set(read(packet/'packet_manifest.json')['files_sha256']) | {'packet_manifest.json'}:
        require_regular_file(workspace/name)
        if (workspace/name).read_bytes() != (packet/name).read_bytes():
            raise ValueError('Returned workspace changed immutable packet file: '+name)
    scored = workspace/(batch+'_v2_1_scored.jsonl')
    report_name = validation_report or batch+'_v2_1_validation.json'
    if Path(report_name).name != report_name or not report_name.endswith('.json'):
        raise ValueError('Validation report must be a JSON filename inside the workspace')
    report = workspace/report_name
    for path in (scored, report):
        require_regular_file(path)
    validation = validate_batch(jsonl(packet/(batch+'.jsonl')), jsonl(scored), read(packet/'review_schema_v2.json'))
    if not validation['passed'] or read(report) != validation:
        raise ValueError('Completed batch invalid or supplied report does not match independent validation')
    destination.mkdir(parents=True, exist_ok=False)
    for path in (scored, report, workspace/'packet_manifest.json'):
        shutil.copyfile(path, destination/path.name)
    (destination/'organizer_validation.json').write_text(json.dumps(validation, indent=2)+'\n')
    hashes = {p.name: sha(p) for p in destination.iterdir() if p.is_file()}
    row.update(completion_status='RETURNED_STRUCTURALLY_VALID', structural_validation_status='PASSED',
               completed_records=validation['records'], collected_at=now(), returned_directory=str(destination),
               returned_sha256=hashes, semantic_accuracy_validated=False)
    save_tracker(tracker)
    return {'batch': batch, 'returned_directory': str(destination), 'validation': validation}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action', choices=['start', 'collect'])
    p.add_argument('--batch', required=True)
    p.add_argument('--workspace', required=True, type=Path)
    p.add_argument('--validation-report', help='Collection only: alternate successful report filename after a retry')
    p.add_argument('--campaign-root', type=Path,
                   help='Optional campaign with handoff_index.json, packets/ and release/; defaults to original production')
    args = p.parse_args()
    try:
        if args.campaign_root:
            configure_campaign(args.campaign_root)
        if args.action == 'start' and args.validation_report:
            raise ValueError('--validation-report applies only to collect')
        result = start(args.batch, args.workspace) if args.action == 'start' else collect(args.batch, args.workspace, args.validation_report)
    except (ValueError, OSError, KeyError, StopIteration, zipfile.BadZipFile) as exc:
        raise SystemExit(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
