#!/usr/bin/env node
/** Restore the original entire historical formatting manifest from the two fixed
 * Git tree listings and the recorded SHA-256 values. No scientific payload is read.
 * node restore_ended_format_catalogs.mjs FORMAT-MANIFEST > ORIGINAL-MANIFEST
 */
import {readFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';
const topic = 'topics/visible-flex-larger-amplitude/';
const repository = 'Rogerhu12/math-research-public';

async function treeMetadata(oid) {
  const response = await fetch('https://api.github.com/repos/' + repository + '/git/trees/' + oid + '?recursive=1');
  if (!response.ok) throw Error('Git tree metadata unavailable: ' + oid + ' (' + response.status + ')');
  const tree = await response.json();
  if (tree.sha !== oid || tree.truncated) throw Error('Incomplete immutable Git tree: ' + oid);
  return new Map(tree.tree.filter(entry => entry.type === 'blob').map(entry => [topic + entry.path, entry]));
}

function expandCatalog(catalog, before, after) {
  const map = catalog.complete_file_map;
  if (map?.schema !== 'historical-format-file-map-from-original-and-published-Git-trees-v1') return catalog;
  const rows = map.rows.map(([relativePath, preSha256, postSha256, ...extra]) => {
    const path = map.path_prefix + relativePath;
    const oldEntry = before.get(path), newEntry = after.get(path);
    if (!oldEntry || !newEntry) throw Error('Missing immutable Git tree entry: ' + path);
    const identity = (entry, sha256) => Object.fromEntries(map.identity_fields.map(key =>
      [key, key === 'bytes' ? entry.size : key === 'sha' ? entry.sha : sha256]));
    const row = {path, original: identity(oldEntry, preSha256), current: identity(newEntry, postSha256)};
    row[map.whitespace_count_field] = oldEntry.size - newEntry.size;
    let index = 0;
    for (const key of map.additional_fields) {
      row[key] = Object.hasOwn(map.constant_fields, key) ? map.constant_fields[key] : extra[index++];
    }
    if (index !== extra.length) throw Error('Unexpected provenance fields: ' + path);
    return row;
  });
  return {...catalog, complete_file_map: rows};
}

export async function historicalFormatBytes(bytes) {
  const catalog = JSON.parse(bytes.toString('utf8'));
  const map = catalog.complete_file_map;
  if (map?.schema !== 'historical-format-file-map-from-original-and-published-Git-trees-v1') return bytes;
  const [before, after] = await Promise.all([treeMetadata(map.original_topic_tree), treeMetadata(map.published_topic_tree)]);
  const original = Buffer.from(JSON.stringify(expandCatalog(catalog, before, after)) + '\n');
  const digest = createHash('sha256').update(original).digest('hex');
  const blob = createHash('sha1').update('blob ' + original.length + '\0').update(original).digest('hex');
  if (original.length !== map.original_catalog.bytes || digest !== map.original_catalog.sha256 ||
      blob !== map.original_catalog.git_blob_sha) throw Error('Whole original formatting manifest identity differs');
  return original;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  if (process.argv.length !== 3) throw Error('Supply one historical formatting manifest');
  process.stdout.write(await historicalFormatBytes(await readFile(process.argv[2])));
}
