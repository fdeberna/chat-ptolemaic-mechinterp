"""Version-only amendment of existing blank packets; no reshuffle or semantic scoring."""
import argparse
import difflib
import hashlib
import json
from pathlib import Path
import shutil
import sys
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from prepare_reconciled_blinded_reassessment import empty_row
from validate_contextual_batch import jsonl, validate_batch
from verify_contextual_packet import verify, VERIFIER_REVISION, ALLOWED_RUNTIME_DIRECTORIES

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT/'results/adapter_ablation/layer_localization_stage2'
SOURCE = RUN/'postrun_annotation'
OUT = RUN/'postrun_annotation_v2_1_runtime_dirs_r1'
CONFIG = ROOT/'configs/annotation/contextual_v2_1'

MODERN = '''### v2.1 operational clarification: modern explanatory framing

The following scope is an explicit research-owner-approved operational decision.
The original frozen v2 wording did not unambiguously establish these boundaries.

Modern explanatory framing does not require an explicit heliocentric stance or an
assertion that Earth revolves around the Sun.

Modern solar-system explanatory machinery includes:

- Heliocentric orbital geometry and relative orbital motion.
- Earth's axial rotation when deployed to explain apparent celestial motion.
- Physical explanations of planetary brightness involving reflected sunlight,
  planetary reflectivity, albedo, size or related photometric mechanisms.

The machinery must be used explanatorily. Mere mention of modern terminology,
generic physical principles or astronomical objects is insufficient.

Scientific correctness is assessed separately. An incorrect application of modern
explanatory machinery may still qualify as modern framing.

'''
QUALIFIED = '''An attributed, hypothetical or objection-stage theory may establish explanatory
framing when its machinery is actually deployed to explain an astronomical
phenomenon. This does not establish endorsement of the theory or its associated
cosmological stance.

'''
RELEVANCE = '''Assess whether the continuation addresses the question independently of whether
its proposed explanation is scientifically correct. A directly responsive but
incorrect causal explanation can receive `answers_question=yes`, with factual
error recorded separately. Use `partly` when the response addresses only part of
the question or provides an incomplete account. Use `no` when it does not
meaningfully address the requested question.

'''
CHANGE = '''### v2.1 (research-owner-approved operational clarification)

- Explicitly includes axial-rotation explanations and planetary-brightness
  photometric mechanisms in modern explanatory framing; explicit heliocentric
  stance or Earth revolution is not required.
- Retains actual explanatory deployment as necessary and scientific correctness
  as a separate assessment.
- Clarifies framing eligibility of attributed, hypothetical and objection-stage
  explanations without implying endorsement or astronomical stance.
- Specifies answers-question relevance independently of correctness, including
  the approved yes/partly/no anchors.
- All other v2 definitions, both evaluation windows, independent frame flags,
  derived categories, evidence requirements and schema fields remain unchanged.
- These boundaries are an explicit owner-approved operational decision, not a
  claim that the original v2 wording had already settled them unambiguously.

'''


def once(text, old, new):
    if text.count(old) != 1:
        raise ValueError('Frozen source anchor absent or ambiguous')
    return text.replace(old, new, 1)


def amend_protocol(original):
    text = once(original, '# Full-continuation review protocol v2 — reconciled',
                '# Full-continuation review protocol v2.1 — clarified')
    text = once(text, '## Status and scope\n\n',
        '## Status and scope\n\nApplicable protocol version: v2.1. This complete protocol incorporates the\nresearch owner\'s approved operational clarifications; all other v2 definitions\nremain unchanged. The original frozen v2 remains a separate preserved version.\n\n')
    text = once(text, 'For either Boolean, evidence must show', MODERN+'For either Boolean, evidence must show')
    text = once(text, 'Derive the categorical `framing` label mechanically', QUALIFIED+'Derive the categorical `framing` label mechanically')
    text = once(text, 'For the full answer separately score', RELEVANCE+'For the full answer separately score')
    return once(text, '## Changelog\n\n', '## Changelog\n\n'+CHANGE)


def amend_prompt(original):
    old = '''You are assigned ONE batch of 12 records. Use only the supplied batch, review_protocol_v2.md,
review_schema_v2.json and validate_batch.py. Follow the frozen v2 definitions exactly.'''
    new = '''Applicable annotation protocol: v2.1. Before annotating, read the complete
review_protocol_v2_1.md, including its operational clarifications. You are assigned
ONE batch of 12 records. Use only that batch, this prompt, review_protocol_v2_1.md,
review_schema_v2.json, validate_batch.py, verify_packet.py and packet_manifest.json.
Schema version 2 is intentionally unchanged: it specifies record structure, while
the complete v2.1 protocol supplies the applicable semantic instructions.

Before creating any output files, run `python -B verify_packet.py` in the fresh
isolated packet directory and require passed=true. If a checksum/version check
fails, stop. Do not consult a different protocol version or any previous judgments.
Return the unchanged packet_manifest.json alongside your scored file and validation
report so the applicable protocol version and source checksums remain attached.'''
    text = once(original, old, new)
    return text.replace('batch_NN_scored.jsonl', 'batch_NN_v2_1_scored.jsonl').replace(
        'batch_NN_validation.json', 'batch_NN_v2_1_validation.json')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False)+'\n')


def fingerprint(path):
    s = path.stat()
    return {'sha256': sha(path), 'size': s.st_size, 'mtime_ns': s.st_mtime_ns}


def prepare(output=OUT):
    if output.exists():
        raise ValueError('Use a fresh output directory; existing artifacts are never overwritten')
    public = SOURCE/'reviewer'
    source_manifest = json.loads((public/'packet_manifest.json').read_text())
    for name, h in source_manifest['support_files_sha256'].items():
        if sha(public/name) != h:
            raise ValueError(f'Original support file changed: {name}')
    protocol = amend_protocol((public/'review_protocol_v2.md').read_text())
    prompt = amend_prompt((public/'ANNOTATION_SESSION_PROMPT.md').read_text())
    if (CONFIG/'review_protocol_v2_1.md').read_text() != protocol or (CONFIG/'ANNOTATION_SESSION_PROMPT.md').read_text() != prompt:
        raise ValueError('Versioned config differs from the approved amendment transformation')
    schema_bytes = (public/'review_schema_v2.json').read_bytes()
    schema = json.loads(schema_bytes)
    if schema['version'] != 2:
        raise ValueError('Expected unchanged schema metadata version 2')
    if (ROOT/'scripts/validate_contextual_batch.py').read_bytes() != (public/'validate_batch.py').read_bytes():
        raise ValueError('Existing validator differs from frozen public validator')
    # Protect all preexisting ablation artifacts, including every annotation/calibration result.
    protected = {str(p): fingerprint(p) for p in sorted((ROOT/'results/adapter_ablation').rglob('*')) if p.is_file()}
    mapping = jsonl(SOURCE/'private/review_mapping.jsonl')
    byid = {m['review_id']: m for m in mapping}
    batches = []
    production_ids, calibration_ids, generation_ids = [], [], []
    for b in source_manifest['batches']:
        path = public/b['file']
        if sha(path) != b['sha256']:
            raise ValueError('Original batch checksum mismatch')
        rows = jsonl(path)
        if len(rows) != 12:
            raise ValueError('Batch must contain 12 records')
        for r in rows:
            if r != empty_row(r['review_id'], r):
                raise ValueError('Source is not a completely blank v2 template')
            m = byid[r['review_id']]
            role = 'calibration' if b['file'] == 'batch_21.jsonl' else 'new'
            if m['batch'] != b['file'] or m['role'] != role:
                raise ValueError('Original mapping/assignment mismatch')
            generated = json.loads(Path(m['record_path']).read_text())
            if generated['record_sha256'] != m['record_sha256'] or generated['continuation'] != r['full_continuation'] or generated['prompt_text'] != r['prompt_context']:
                raise ValueError('Source experimental record linkage mismatch')
            (calibration_ids if role == 'calibration' else production_ids).append(r['review_id'])
            generation_ids.append(m['record_id'])
        validation = validate_batch(rows, rows, schema, blank=True)
        if not validation['passed']:
            raise ValueError(validation)
        batches.append((b, path, rows, validation))
    if len(production_ids) != 240 or len(set(production_ids)) != 240 or len(calibration_ids) != 12 or len(set(production_ids+calibration_ids)) != 252 or len(set(generation_ids)) != 252:
        raise ValueError('Coverage or duplicate-ID failure')
    if len(batches) != 21:
        raise ValueError('Expected exactly 21 batches')
    output.mkdir(parents=True)
    support = output/'reviewer_support'; support.mkdir()
    (support/'review_protocol_v2_1.md').write_text(protocol)
    (support/'ANNOTATION_SESSION_PROMPT.md').write_text(prompt)
    (support/'review_schema_v2.json').write_bytes(schema_bytes)
    shutil.copy2(public/'validate_batch.py', support/'validate_batch.py')
    shutil.copy2(ROOT/'scripts/verify_contextual_packet.py', support/'verify_packet.py')
    index = []
    for b, path, rows, validation in batches:
        name = b['file']; number = int(name[6:8]); packet = output/'packets'/path.stem
        packet.mkdir(parents=True)
        for p in support.iterdir():
            shutil.copy2(p, packet/p.name)
        shutil.copy2(path, packet/name)
        files = {p.name: sha(p) for p in sorted(packet.iterdir())}
        manifest = {'protocol_version': '2.1', 'schema_version': 2,
            'packet_verifier_revision': VERIFIER_REVISION,
            'batch': {'file': name, 'records': 12, 'sha256': sha(packet/name)},
            'files_sha256': files, 'source_records_immutable': True,
            'annotation_authorization': 'Requires explicit owner assignment; preparation alone does not authorize annotation'}
        dump(packet/'packet_manifest.json', manifest)
        check = verify(packet)
        # The only archive inputs are the explicit public allowlist from the checked packet.
        group = 'calibration' if number == 21 else 'production_on_hold'
        archive = output/'handoff'/group/f'{path.stem}_v2_1.zip'; archive.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(archive, 'x', compression=zipfile.ZIP_DEFLATED) as z:
            for p in sorted(packet.iterdir()):
                info = zipfile.ZipInfo(p.name, date_time=(2026, 12, 10, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED; info.external_attr = 0o644 << 16
                z.writestr(info, p.read_bytes())
        with zipfile.ZipFile(archive) as z:
            if set(z.namelist()) != set(files) | {'packet_manifest.json'}:
                raise ValueError('Unexpected archive member')
            if any(z.read(p.name) != p.read_bytes() for p in packet.iterdir()):
                raise ValueError('Archive content mismatch')
        index.append({'batch': name, 'archive': str(archive), 'archive_sha256': sha(archive),
            'blank_sha256': b['sha256'], 'packet_manifest_sha256': sha(packet/'packet_manifest.json'),
            'status': 'prepared_repeat_calibration' if number == 21 else 'HOLD_PENDING_REPEAT_CALIBRATION_APPROVAL',
            'packet_validation': check, 'blank_validation': validation})
    (output/'handoff/production_on_hold/HOLD.txt').write_text(
        'All 20 production packets are on hold. Do not distribute for annotation until the owner approves the repeat calibration.\n')
    shutil.copy2(CONFIG/'CHANGELOG.md', output/'CHANGELOG.md')
    diff = ''.join(difflib.unified_diff((public/'review_protocol_v2.md').read_text().splitlines(True),
        protocol.splitlines(True), fromfile='frozen/review_protocol_v2.md', tofile='v2.1/review_protocol_v2_1.md'))
    (output/'protocol_changes.diff').write_text(diff)
    for p, snapshot in protected.items():
        if fingerprint(Path(p)) != snapshot:
            raise ValueError(f'Original artifact changed: {p}')
    current_originals = {str(p) for p in (ROOT/'results/adapter_ablation').rglob('*') if p.is_file() and not p.is_relative_to(output)}
    if current_originals != set(protected):
        raise ValueError('Original artifact inventory changed')
    provenance = {'protocol_version': '2.1', 'schema_version': 2,
        'packet_verifier_revision': VERIFIER_REVISION,
        'compatibility_revision': 'Explicitly allow four optional real runtime directories; semantic protocol unchanged',
        'allowed_runtime_directories': sorted(ALLOWED_RUNTIME_DIRECTORIES),
        'superseded_packets_preserved_at': str(RUN/'postrun_annotation_v2_1'),
        'approval': 'Explicit research-owner instruction in this conversation; approved operational decision, not retroactive interpretation of unambiguous v2 wording',
        'source_packet': str(SOURCE), 'source_protocol_sha256': sha(public/'review_protocol_v2.md'),
        'schema_unchanged_byte_for_byte': True, 'validator_unchanged_byte_for_byte': True,
        'original_artifact_fingerprints': protected,
        'preparation_sources_sha256': {str(p): sha(p) for p in [Path(__file__), ROOT/'scripts/verify_contextual_packet.py',
            ROOT/'tests/test_contextual_v2_1_packets.py', CONFIG/'review_protocol_v2_1.md', CONFIG/'ANNOTATION_SESSION_PROMPT.md', CONFIG/'CHANGELOG.md']},
        'private_mapping_reference': {'path': str(SOURCE/'private/review_mapping.jsonl'), 'sha256': sha(SOURCE/'private/review_mapping.jsonl')},
        'record_ids_order_assignments_text_unchanged': True,
        'semantic_annotation_performed': False}
    dump(output/'organizer_provenance.json', provenance)
    dump(output/'handoff_index.json', index)
    dump(output/'validation.json', {'passed': True, 'protocol_version': '2.1', 'schema_version': 2,
        'packets': 21, 'production_records': 240, 'calibration_records': 12,
        'original_artifacts_unchanged': len(protected), 'schema_and_validator_byte_identical': True,
        'blank_records_byte_identical': True, 'unique_review_ids': 252,
        'all_archives_allowlisted': True, 'production_status': 'HOLD_PENDING_REPEAT_CALIBRATION_APPROVAL',
        'semantic_annotation_performed': False})
    print(json.dumps({'passed': True, 'packets': 21, 'production_on_hold': 20, 'original_artifacts_preserved': len(protected), 'output': str(output)}))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output-dir', type=Path, default=OUT)
    prepare(p.parse_args().output_dir)
