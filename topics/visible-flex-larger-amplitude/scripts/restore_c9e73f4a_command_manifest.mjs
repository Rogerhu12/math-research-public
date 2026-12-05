import fs from 'node:fs';
import {createHash} from 'node:crypto';
const raw = fs.readFileSync(process.argv[2], 'utf8'), d = JSON.parse(raw);
const key = 'regenerate_command_templates_v1', spec = d[key];
if (!spec || !Array.isArray(spec.prefix)) throw Error('Missing command prefix');
const suffix = ',' + JSON.stringify(key) + ':' + JSON.stringify(spec) + '}\n';
if (!raw.endsWith(suffix)) throw Error('Invalid metadata suffix');
let restored = raw.slice(0, -suffix.length) + '}\n';
for (const field of d.fields) {
  if (spec.field_path_prefix) for (const key of ['field', 'report', 'resource', 'source_preparation']) {
    const token = JSON.stringify(key) + ':' + JSON.stringify(field[key]);
    if (restored.indexOf(token) < 0 || restored.indexOf(token) !== restored.lastIndexOf(token))
      throw Error('Ambiguous field path');
    restored = restored.replace(token, () => JSON.stringify(key) + ':' + JSON.stringify(spec.field_path_prefix + field[key]));
  }
  const patch = field.regenerate_command, cmd = spec.prefix.slice();
  for (const [index, value] of patch.prefix_differences) {
    if (!Number.isInteger(index) || index < 0 || index >= cmd.length || typeof value !== 'string')
      throw Error('Invalid command difference');
    cmd[index] = value;
  }
  cmd.push(...patch.tail);
  const token = '"regenerate_command":' + JSON.stringify(patch);
  if (restored.indexOf(token) < 0 || restored.indexOf(token) !== restored.lastIndexOf(token))
    throw Error('Ambiguous command locator');
  restored = restored.replace(token, () => '"regenerate_command":' + JSON.stringify(cmd));
}
const out = Buffer.from(restored), old = spec.original;
if (out.length !== old.bytes ||
    createHash('sha256').update(out).digest('hex') !== old.sha256 ||
    createHash('sha1').update('blob ' + out.length + '\0').update(out).digest('hex') !== old.git_blob_sha)
  throw Error('Complete original manifest identity differs');
process.stdout.write(out);
