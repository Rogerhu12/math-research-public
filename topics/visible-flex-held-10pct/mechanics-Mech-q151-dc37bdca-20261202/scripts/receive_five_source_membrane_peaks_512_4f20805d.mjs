import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';

function receive(read, sha256) {
  const producer = 'results/runs/47224326225/extension-1-H-D-five-actual-midpeaks512-signed-path-reader';
  const manifestSHA = '5cd5010609f35dbf621eddeab57558db7ce5d6b9c5d917736de71fbae4ed7332';
  function check(value, detail) { if (!value) throw Error(detail); }
  function signed(path, digest) {
    const raw = read(producer + '/' + path);
    check(sha256(raw) === digest, path);
    return JSON.parse(raw);
  }
  const m = signed('run.json', manifestSHA);
  check(Number(m.run_id) === 47224326225 && m.solver_step === 'success' &&
    m.script_sha256 === '3a9dc2c4978107ea499308c532b467820dfa57564b470a05c8750114a27bd56c',
    'Original source and calculation');
  const expected = {H150: ['H150_h010-a0-i02', 'H150_h020-a0-i02', 'H150_h040-a0-i01',
    'H150_h040-a0-i02'], D150: ['D150_h060-a0-i03']};
  const rows = [];
  const outputs = {};
  for (const [family, ids] of Object.entries(expected)) {
    const file = family + '/membrane_peak.json';
    const source = m.outputs[file];
    const d = signed('output/' + file, source.sha256);
    check(d.complete === true && d.physical_blocks === 1110 && d.new_azimuths === 256 &&
      d.old_full_domain_samples_reused === 256 && d.new_equilibria === 0 &&
      d.new_energies === 0 && d.new_Hessians === 0, file);
    check(JSON.stringify(Object.keys(d.points).sort()) === JSON.stringify(ids.slice().sort()), family);
    outputs[family] = {member: 'output/' + file, sha256: source.sha256, bytes: source.bytes,
      contract: d.contract, new_odd_blocks: d.physical_blocks};
    for (const id of ids) {
      const p = d.points[id];
      check(p.actual_128_256_relative > .02 && /^[0-9a-f]{64}$/.test(p.field.x_sha256) &&
        p.source_traces.length === 4, id);
      const row = {point: id, h_mm: p.h_mm, field: p.field, fraction_128_to_256: p.actual_128_256_relative};
      for (const key of ['source_G5_sampled_peak','G5_plus_exact_traces']) {
        const z = p[key];
        const absolute = Math.abs(z.fine - z.coarse);
        const relative = absolute / Math.abs(z.fine);
        check(z.fine >= z.coarse && Number.isFinite(relative) && absolute === z.absolute_difference &&
          Math.abs(relative - z.relative_to_abs_fine) < 2e-15 && z.passes_2pct === (relative <= .02), id + ' ' + key);
        row[key] = z;
      }
      row.new_odd_peak = p.new_odd_G5_peak_location;
      rows.push(row);
    }
  }
  return {producer: {run: Number(m.run_id), job: 144674549139, artifact: 15785871152,
    artifact_zip_sha256: '601696d6e52c37b14752fc95ac417d872f7f28834e26f7a9cd3a5ff66ee6b598',
    source_sha: m.source_sha, request_sha256: m.request_sha256, script_sha256: m.script_sha256,
    manifest: producer + '/run.json', manifest_sha256: manifestSHA},
    outputs, measured_fields: rows.length,
    passed_256_to_512_sampled: rows.filter(r => r.source_G5_sampled_peak.passes_2pct).length,
    passed_256_to_512_with_traces: rows.filter(r => r.G5_plus_exact_traces.passes_2pct).length,
    quantity: 'Maximum absolute midsurface principal membrane strain on the signed field',
    scope: 'One source-azimuth density comparison at fixed original source meridians and four registered traces. Displacement space and other load states have separate convergence tests.',
    rows};
}

const [projectRoot, output] = process.argv.slice(2);
if (!projectRoot || !output) throw Error('Expected project directory and output JSON');
const received = receive(path => readFileSync(join(projectRoot,path),'utf8'),
  data => createHash('sha256').update(data).digest('hex'));
writeFileSync(output, JSON.stringify(received,null,2) + '\n');
