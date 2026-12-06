import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

function receive(plan, d) {
  function check(condition, message) {
    if (!condition) throw Error(message);
  }
  function same(a, b) {
    if (a === b) return true;
    if (!a || !b || typeof a !== 'object' || typeof b !== 'object' || Array.isArray(a) !== Array.isArray(b)) return false;
    const keys = Object.keys(a);
    return keys.length === Object.keys(b).length && keys.every(k => Object.hasOwn(b,k) && same(a[k],b[k]));
  }
  const ix = d.index;
  const fine = d.fine;
  const selected = [45, 60, 90];
  const all = Object.keys(fine.between_two_integrations);
  check(ix.body === 'H060' && ix.h_mm === .6 && !ix.new_equilibria && !ix.new_integrations &&
    ix.schema === 'q151-H060-three-full-amplitude-actual-sources-v1' && same(ix.archive, plan.physical_archive) &&
    d.overview.cases.length === 1 && same(d.overview.cases[0].archive, ix.archive) &&
    d.overview.cases[0].sha256 === plan.sources.index.sha256, 'Different signed H060 read');
  check(String(d.manifest.run_id) === String(plan.short_archive.run_id) &&
    d.manifest.source_sha === plan.short_archive.source_commit &&
    d.manifest.job.name === 'read-H060-three-full-amplitude-material-fields-and-source-cursors',
    'Different published read operation');
  for (const name of ['index', 'summary', 'members', 'fine', 'overview']) {
    const source = plan.sources[name];
    const member = source.path.split('/output/').at(-1);
    const saved = d.manifest.outputs[member];
    check(saved?.bytes === source.bytes && saved.sha256 === source.sha256, 'Changed reader output ' + member);
  }
  check(d.physical.body === ix.body && d.physical.h_mm === ix.h_mm &&
    d.physical.controls.every((c, j) => c.degree === selected[j] && c.i === 0) &&
    ix.original_producer_plan.sha256 === plan.sources.physical.sha256 &&
    ix.original_field_inventory.sha256 === plan.sources.inventory.sha256, 'Different material registration');
  for (const registration of d.physical.controls) {
    const field = ix.controls[registration.degree];
    check(field.index === 0 && field.degree === registration.degree &&
      field.original_x === registration.x && field.original_source_document.sha256 === registration.doc.sha256 &&
      ix.sources.G5.rows[registration.degree].original_x === field.original_x &&
      d.inventory.curves[registration.degree].sha256 === registration.curve.sha256,
      'Different original full-amplitude field at ' + registration.degree);
  }
  const field = ix.controls[45];
  const result = field.response;
  const coarse = d.coarse45;
  check(same(ix.recovered_stationary_controls, [45]) && same(ix.remaining_controls, [60,90]) &&
    same(d.overview.cases[0].stationary, [45]) && same(d.overview.cases[0].remaining,[60,90]) &&
    d.curve45[0].registered_x === coarse.field.x_sha256 && coarse.field.x_sha256 === field.original_x &&
    fine.contract === field.contract && fine.original_2985_parent.x_sha256 === field.original_x &&
    fine.actual_field.x_sha256 === field.current.x && fine.actual_field.iteration === field.current.iteration &&
    fine.physical_coefficients === 3045 && fine.measured_fixed_directions === 3037 &&
    fine.source_stationarity && field.qualified && result.stationary && result.x === field.current.x &&
    d.members.outputs[field.original_response.member].sha256 === plan.sources.fine.sha256 &&
    same(d.summary.measured['45'], result), 'Different measured 45-degree field');
  for (const [tag, blocks] of [['G3',328], ['G5',556]]) {
    const own = field.source_states[tag];
    const observed = fine.measured_sources[tag];
    check(own.qualified && observed.qualified && own.completed === blocks && own.x === result.x &&
      own.g === observed.current_force_provenance.gradient_sha256 && own.projected_inf === observed.projected_inf &&
      own.projected_inf <= 2e-5, 'Unqualified source on the 45-degree field ' + tag);
  }
  const axes = {};
  for (const [name, comparisons, packed] of [
    ['G3_to_G5', fine.between_two_integrations, result.quadrature],
    ['G5_2985_to_3045', fine.original_2985_to_3045.G5, result.spatial_G5],
  ]) {
    for (const metric of all) {
      const row = comparisons[metric];
      const expected = name === 'G3_to_G5' ? fine.measured_sources.G3[metric] : coarse.G5[metric];
      check(row.first === expected && row.second === fine.measured_sources.G5[metric] &&
        same(packed[metric], [row.abs_difference, row.relative_to_second, row.passes_2pct, row.zero_denominator]),
        'Comparison refers to another field or quantity: ' + name + '/' + metric);
    }
    const passed = list => list.filter(k => comparisons[k].passes_2pct).length;
    axes[name] = {main_pass:passed(plan.main), main_count:plan.main.length, all_pass:passed(all),
      all_count:all.length, failed:Object.fromEntries(all.filter(k => !comparisons[k].passes_2pct).map(k => [k,comparisons[k]]))};
  }
  const remaining = {};
  for (const degree of ix.remaining_controls) {
    const v = ix.controls[degree];
    check(!v.qualified && !v.response, 'A saved search iterate was marked stationary');
    remaining[degree] = {original_x:v.original_x, original_parent:v.original_parent,
      original_source_document:v.original_source_document, current:v.current, source_cursors:v.saved_source_cursors};
  }
  return {body:ix.body, h_mm:ix.h_mm, selected_full_fields:ix.selected_controls,
    physical_archive:ix.archive, read_archive:plan.short_archive, reference:ix.natural_reference,
    accepted_45:{field:fine.actual_field, contract:field.contract, coarse_parent:fine.original_2985_parent,
      source_states:field.source_states, G5:result.G5, G3_to_G5:fine.between_two_integrations,
      G5_2985_to_3045:fine.original_2985_to_3045.G5, axes},
    remaining, original_stop:ix.original_stops, sources:plan.sources,
    new_source_integrations:0, new_equilibria:0};
}

const [base = '.'] = process.argv.slice(2);
const plan = JSON.parse(fs.readFileSync(path.join(base, 'parameters/H060_fixed45_measured_full_amplitude_and_60_90_original_source_states_4f20805d.json'), 'utf8'));
const documents = {};
for (const [key, source] of Object.entries(plan.sources)) {
  const body = fs.readFileSync(path.join(base, source.path));
  if (body.length !== source.bytes || createHash('sha256').update(body).digest('hex') !== source.sha256)
    throw Error('Source bytes changed at ' + source.path);
  documents[key] = JSON.parse(body);
}
process.stdout.write(JSON.stringify(receive(plan, documents), null, 2) + '\n');
