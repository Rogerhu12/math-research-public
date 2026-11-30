// Restore the exact official-job audit from its named columns and repeated complete step rows.
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';

export function originalJobCatalog(raw) {
  const doc = JSON.parse(raw);
  const field = ['official_runs', 'actual_original_runs'].find(k => doc[k]?.original_job_table);
  if (!field) return raw;
  const b = doc[field].original_job_table;
  const record = (columns, values, constants) => {
    let i = 0;
    const obj = Object.fromEntries(columns.map(k => [k, Object.hasOwn(constants, k) ? constants[k] : values[i++]]));
    if (i !== values.length) throw Error('Unexpected number of variable job catalog columns');
    return obj;
  };
  const mapJob = j => {
    if (b.job_kind === 'tuple') {
      const [id, name, outcome, utc] = j;
      return [id, Number.isInteger(name) ? b.repeated_job_names[name] : name, b.common_job_status, outcome, utc];
    }
    const x = record(b.job_columns, j, b.constant_job_fields);
    if (Number.isInteger(x.name)) x.name = b.repeated_job_names[x.name];
    x.steps = x.steps.map(s => Number.isInteger(s) ? b.repeated_complete_steps[s] : s);
    return x;
  };
  const runs = b.rows.map(values => {
    const r = record(b.run_columns, values, b.constant_run_fields);
    r.jobs = r.jobs.map(mapJob);
    for (const [key, prefix] of Object.entries(b.path_prefixes)) {
      if (key === 'workflow') r[key] = prefix + r[key];
      else r[key][0] = prefix + r[key][0];
    }
    if (b.workflow_at_trigger_uses_workflow) r.workflow_at_trigger = [r.workflow, ...r.workflow_at_trigger];
    if (b.terminal_record_columns) {
      r.retained_terminal_record = record(b.terminal_record_columns, r.retained_terminal_record, b.constant_terminal_fields);
    }
    return r;
  });
  doc[field] = b.original_object_keys ? Object.fromEntries(b.original_object_keys.map((k,i)=>[k,runs[i]])) : runs;
  const result = Buffer.from(JSON.stringify(doc, null, b.original_indent) + '\n');
  const git = createHash('sha1').update('blob ' + result.length + '\0').update(result).digest('hex');
  if (result.length !== b.original.bytes || git !== b.original.git_blob_sha ||
      createHash('sha256').update(result).digest('hex') !== b.original.sha256)
    throw Error('Original complete official-job catalog identity differs');
  return result;
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href)
  process.stdout.write(originalJobCatalog(readFileSync(process.argv[2])));
