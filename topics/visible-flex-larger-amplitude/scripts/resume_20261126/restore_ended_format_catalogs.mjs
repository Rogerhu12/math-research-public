#!/usr/bin/env node
/** Restore the original entire historical formatting manifest from the two fixed
 * Git tree listings. Version 2 reads each indicated small UTF-8 JSON source at its
 * two immutable commits to reproduce its independently recorded SHA-256 values.
 * node restore_ended_format_catalogs.mjs FORMAT-MANIFEST > ORIGINAL-MANIFEST
 */
import {readFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';
import {verifiedFormatting,verifiedAdditionalCatalog} from '../verified_ended_formatting_objects.mjs';
const topic = 'topics/visible-flex-larger-amplitude/';
const repository = 'Rogerhu12/math-research-public';

async function treeMetadata(oid) {
  const headers = process.env.GITHUB_TOKEN ? {Authorization: 'Bearer ' + process.env.GITHUB_TOKEN} : {};
  const response = await fetch('https://api.github.com/repos/' + repository + '/git/trees/' + oid + '?recursive=1', {headers});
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

const mapV1 = 'historical-format-file-map-from-original-and-published-Git-trees-v1';
const mapV2 = 'historical-format-map-using-original-and-formatted-json-blobs-v2';

function checkWhole(raw, identity) {
  const sha = createHash('sha256').update(raw).digest('hex');
  const git = createHash('sha1').update('blob ' + raw.length + '\0').update(raw).digest('hex');
  if (identity.bytes !== raw.length || identity.sha256 !== sha || identity.git_blob_sha !== git)
    throw Error('Whole administrative catalog differs from its recorded identity');
}

async function sourceHash(commit, path, entry) {
  if (!entry || entry.size >= 100000 || !path.endsWith('.json'))
    throw Error('Historical source is outside the specified small JSON scope: ' + path);
  const url = 'https://raw.githubusercontent.com/' + repository + '/' + commit + '/' + path.split('/').map(encodeURIComponent).join('/');
  let failure;
  for (let attempt = 0; attempt < 3; attempt++) {
    try {
      const response = await fetch(url);
      if (!response.ok) throw Error('HTTP ' + response.status + ' reading ' + path);
      const bytes = Buffer.from(await response.arrayBuffer());
      if (bytes.length !== entry.size || createHash('sha1').update('blob ' + bytes.length + '\0').update(bytes).digest('hex') !== entry.sha)
        throw Error('Historical source differs from its fixed tree: ' + path);
      new TextDecoder('utf-8', {fatal: true}).decode(bytes);
      return createHash('sha256').update(bytes).digest('hex');
    } catch (error) {
      failure = error;
      if (attempt < 2) await new Promise(resolve => setTimeout(resolve, 1000 * (attempt + 1)));
    }
  }
  throw failure;
}

async function restoreV1(catalog, before, after) {
  const m = catalog.complete_file_map;
  const {source_directories, previous_complete_catalog, ...fields} = m;
  const directories = source_directories.map(relative => {
    const directory = topic + relative + '/';
    return Array.from(before.keys()).filter(path => path.startsWith(directory) && !path.slice(directory.length).includes('/'))
      .sort((a, b) => Buffer.compare(Buffer.from(a), Buffer.from(b)));
  });
  const rows = [];
  for (let start = 0; start < m.rows.length; start += 8) {
    rows.push(...await Promise.all(m.rows.slice(start, start + 8).map(async ([address, ...extra]) => {
      const [directory, index] = Array.isArray(address) ? address : [0, address];
      const path = directories[directory][index];
      if (!path || !path.startsWith(m.path_prefix)) throw Error('Invalid historical path ordinal');
      const pair = await Promise.all([sourceHash(catalog.preformat_fixed_commit, path, before.get(path)),
                                    sourceHash(m.published_commit, path, after.get(path))]);
      return [path.slice(m.path_prefix.length), ...pair, ...extra];
    })));
  }
  const original = {...catalog, complete_file_map:{...fields, schema:mapV1, rows}};
  checkWhole(Buffer.from(JSON.stringify(original) + '\n'), previous_complete_catalog);
  return original;
}

function expandReviewedScope(catalog, before) {
  const history = catalog.closed_scope_tables;
  if (!history) return catalog;
  const directories = history.directories.map(directory => {
    const prefix = topic + directory + '/';
    return Array.from(before.keys())
      .filter(path => path.startsWith(prefix) && !path.slice(prefix.length).includes('/')).sort();
  });
  for (const field of history.fields) {
    const table = catalog[field];
    catalog[field] = table.rows.map(([directory, ordinal, ...values]) => {
      const path = directories[directory][ordinal];
      const entry = before.get(path);
      if (!entry) throw Error('Invalid historical scope-file ordinal');
      let i = 0;
      function member(key) {
        if (key === 'path') return path;
        if (key === 'bytes') return entry.size;
        if (key === 'sha' || key === 'git_blob_sha') return entry.sha;
        if (key === 'original') return Object.fromEntries(table.original_fields.map(k => [k, member(k)]));
        if (Object.hasOwn(table.constants, key)) return table.constants[key];
        if (key === 'reason' && table.reasons) return table.reasons[values[i++]];
        return values[i++];
      }
      const record = Object.fromEntries(table.keys.map(key => [key, member(key)]));
      if (i !== values.length) throw Error('Unexpected original scope-file values');
      return record;
    });
  }
  delete catalog.closed_scope_tables;
  return catalog;
}

export async function historicalFormatBytes(bytes, intermediate = false) {
  const catalog = JSON.parse(bytes.toString('utf8'));
  if(Object.hasOwn(catalog,'whole_formatting_catalog')) return verifiedAdditionalCatalog(catalog.whole_formatting_catalog,catalog.schema,intermediate);
  if(catalog.whole_formatting_record==='archive/5b690226073ab8fe0a715969c83e8d30644177fe' && catalog.schema==='complete-archival-metadata-JSON-lexical-whitespace-format-v1') {
    const packed=JSON.parse((await verifiedFormatting('archive','packed')).toString('utf8'));
    const stage=intermediate?'intermediate':'final';
    const restored=await verifiedFormatting('archive',stage);
    checkWhole(restored,intermediate?packed.complete_file_map.previous_complete_catalog:packed.complete_file_map.original_catalog);
    return restored;
  }
  const map = catalog.complete_file_map;
  if (![mapV1, mapV2].includes(map?.schema)) return bytes;
  const [before, after] = await Promise.all([treeMetadata(map.original_topic_tree), treeMetadata(map.published_topic_tree)]);
  if (catalog.closed_scope_tables) {
    const historical = catalog.closed_scope_tables.previous;
    expandReviewedScope(catalog, before);
    checkWhole(Buffer.from(JSON.stringify(catalog) + '\n'), historical);
  }
  const first = map.schema === mapV2 ? await restoreV1(catalog, before, after) : catalog;
  if (intermediate) return Buffer.from(JSON.stringify(first) + '\n');
  const original = Buffer.from(JSON.stringify(expandCatalog(first, before, after)) + '\n');
  checkWhole(original, map.original_catalog);
  return original;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  if (process.argv.length !== 3 && !(process.argv.length === 4 && process.argv[3] === '--intermediate'))
    throw Error('Supply one historical formatting manifest and optionally --intermediate');
  process.stdout.write(await historicalFormatBytes(await readFile(process.argv[2]), process.argv[3] === '--intermediate'));
}
