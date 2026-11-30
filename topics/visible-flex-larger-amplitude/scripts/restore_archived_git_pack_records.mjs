import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';

function expand(doc) {
  const parts = [];
  function original(marker, value) {
    parts.push([JSON.stringify(marker), JSON.stringify(value)]);
    return value;
  }
  let registration;
  if (doc.registered_before?.pack_registration) {
    const tab = doc.registered_before.pack_registration;
    registration = tab.original;
    const rows = original(doc.registered_before, tab.rows.map(([hash, objects, bytes, index_sha256]) =>
      ({pack: 'pack-' + hash + '.pack', objects, bytes, index_sha256})));
    original(doc.greedy_cover, doc.greedy_cover.from_registered.map(([at, new_objects]) =>
      ({pack: rows[at].pack, new_objects, bytes: rows[at].bytes})));
  } else if (doc.before?.records?.index_registration) {
    const tab = doc.before.records.index_registration;
    registration = tab.original;
    const before = original(doc.before.records, tab.rows.map(([index, objects, pack_bytes, index_sha256]) =>
      ({index, objects, pack_bytes, index_sha256, pack_trailer_sha1: index.slice(-44,-4)})));
    const stable = original(doc.after_pack_name_stabilization.records,
      doc.after_pack_name_stabilization.records.from_before.map(ref =>
        Number.isInteger(ref) ? before[ref] : {...before[ref[0]], index:ref[1]}));
    if (doc.after.records.same_rows !== 'after_pack_name_stabilization.records')
      throw Error('Historical post-maintenance record reference differs');
    original(doc.after.records, stable);
  } else if (doc.files?.retired_index_backups) {
    const tab = doc.files.retired_index_backups;
    registration = tab.original;
    original(doc.files, tab.rows.map(([stamp, sha256, bytes, report_sha256]) =>
      ({path:tab.prefix + stamp + tab.backup_suffix, sha256, bytes,
        completed_report:tab.prefix + stamp + tab.report_suffix, report_sha256})));
  } else {
    throw Error('Unrecognized completed Git-maintenance record');
  }
  return {parts, registration};
}

const raw = readFileSync(process.argv[2], 'utf8');
const {parts, registration} = expand(JSON.parse(raw));
let text = raw;
for (const [token, value] of parts) {
  if (text.split(token).length !== 2) throw Error('Ambiguous registration');
  text = text.replace(token, () => value);
}
const bytes = Buffer.from(text);
const sha256 = createHash('sha256').update(bytes).digest('hex');
const git = createHash('sha1').update('blob ' + bytes.length + '\0').update(bytes).digest('hex');
if (bytes.length !== registration.bytes || sha256 !== registration.sha256 || git !== registration.git_blob_sha)
  throw Error('Original metadata checksum differs');
process.stdout.write(bytes);
