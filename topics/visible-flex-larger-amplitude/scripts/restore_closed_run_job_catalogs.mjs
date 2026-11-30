// Restore the exact official-job audit from its named columns and repeated complete step rows.
import {readFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';

const sha256 = data => createHash('sha256').update(data).digest('hex');
const cachedHistoricalSources = new Map();
function triggerFile(head, path, size) {
  if (!(size > 0 && size < 100000) || !/\.(json|yml|yaml)$/.test(path)) throw Error('Expected a verified small historical source');
  const id = head + ':' + path;
  if (cachedHistoricalSources.has(id)) return cachedHistoricalSources.get(id);
  const git = execFileSync('git',['rev-parse',id],{encoding:'utf8'}).trim();
  const data = execFileSync('git',['cat-file','blob',git],{maxBuffer:100000});
  if (data.length !== size) throw Error('Original trigger file length differs');
  const item = {git,sha256:sha256(data),text:data.toString('utf8')};
  cachedHistoricalSources.set(id,item);
  return item;
}
function workflowJobNames(source) {
  const jobs = [];
  let inJobs = false;
  let id;
  for (const line of source.split(/\r?\n/)) {
    if (/^jobs:\s*$/.test(line)) {
      inJobs = true;
      continue;
    }
    if (!inJobs) continue;
    if (/^[^\s#]/.test(line)) {
      inJobs = false;
      continue;
    }
    const section = line.match(/^  ([\w-]+):\s*$/);
    if (section) {
      id = section[1];
      continue;
    }
    const declaration = line.match(/^    name:\s*(.*?)\s*$/);
    if (!declaration || !id) continue;
    let value = declaration[1];
    if (value.startsWith("'") && value.endsWith("'")) value = value.slice(1,-1).replace(/''/g,"'");
    if (value.startsWith('"') && value.endsWith('"')) {
      try { value = JSON.parse(value); } catch { continue; }
    }
    jobs.push([id, value]);
  }
  return jobs;
}
function expandTriggerSources(raw, loadFile, checkWhole = false) {
  const document = JSON.parse(raw);
  const field = ['official_runs', 'actual_original_runs'].find(k => document[k]?.original_job_table);
  const table = field && document[field].original_job_table;
  if (!table?.trigger_source_projection) return raw;

  const previous = table.trigger_source_projection;
  const fields = table.run_columns.filter(k => !Object.hasOwn(table.constant_run_fields, k));
  for (const values of table.rows) {
    const get = key => values[fields.indexOf(key)];
    const wf = get('workflow') || get('trigger_workflow');
    const workflowName = Array.isArray(wf) ? wf[0] : wf?.at_trigger || wf;
    const workflow = '.github/workflows/' + workflowName;
    for (const key of ['original_request','trigger_request','trigger_workflow','workflow_at_trigger']) {
      const idx = fields.indexOf(key);
      const marker = values[idx];
      if (!marker || !Object.hasOwn(marker,'at_trigger')) continue;
      const omitted = key === 'workflow_at_trigger' && table.workflow_at_trigger_uses_workflow;
      let path = omitted ? workflow : (table.path_prefixes[key] || '') + marker.at_trigger;
      if (!path.startsWith('.github/') && !path.startsWith('topics/')) path = 'topics/visible-flex-larger-amplitude/' + path;
      const original = loadFile(get('head'), path, marker.bytes);
      const identity = [marker.bytes, original.sha256, original.git];
      values[idx] = omitted ? identity : [marker.at_trigger, ...identity];
    }
    const jobs = get('jobs');
    const nameIndex = table.job_kind === 'tuple' ? 1 : table.job_columns.filter(k => !Object.hasOwn(table.constant_job_fields,k)).indexOf('name');
    for (const job of jobs) {
      const name = job[nameIndex];
      if (!name || !Object.hasOwn(name, 'workflow_job')) continue;
      const source = loadFile(get('head'), workflow, name.bytes);
      const pair = workflowJobNames(source.text)[name.workflow_job];
      if (!pair) throw Error('Missing original YAML job name');
      job[nameIndex] = pair[1];
    }
  }
  delete table.trigger_source_projection;
  const restored = Buffer.from(JSON.stringify(document) + '\n');
  if (sha256(Buffer.from(JSON.stringify(table))) !== previous.table_sha256) throw Error('Restored original official table differs');
  if (checkWhole && (restored.length !== previous.bytes || sha256(restored) !== previous.sha256)) throw Error('Original trigger/workflow snapshot differs');
  return restored;
}

export function originalJobCatalog(raw) {
  raw = expandTriggerSources(raw, triggerFile);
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
  process.stdout.write(process.argv[3] === '--prior-trigger-table' ? expandTriggerSources(readFileSync(process.argv[2]), triggerFile, true) : originalJobCatalog(readFileSync(process.argv[2])));
