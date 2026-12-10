'use strict';
// Run in the engineering directory. Read both released folds without solving a new one.
const fs = require('node:fs');
const source = 'results/runs/48644721915/extension-1-a60-release-two-M9-folds-with-retained-reference-and-original-chord/output/';
const read = path => JSON.parse(fs.readFileSync(path, 'utf8'));
const data = read(source + 'M9_released_chord_fold_and_same_boundary_M11.json');
const ref = read('results/source_receipts/a60_M11_actual_finite_release_fold_and_separated_convergence_checks_4f20805d.json');
const check = (x,k) => { if (!x) throw new Error(k); };
const delta = (a,b) => Math.abs((a-b)/b);
const keys = ['h_mm','C_mm','membrane_J','bending_J','energy_J'];
const tags = ['G3','G5'];
const rows = {};
check(data.stage === 'both released folds measured' && data.angle_deg===60 && ref.angle_deg===60 &&
      data.controls.length===8 && ref.size==='H150' && ref.role==='fold', 'fold controls');
for (const tag of tags) {
  const path = 'M9_released_'+tag+'_history.json';
  const state = read(source+path), x = state.accepted, y = ref.by_rule[tag];
  const c = data.comparison.by_rule[tag];
  check(data.by_rule[tag].accepted && data.by_rule[tag].history===path, 'M9 history');
  for (const a of [x,y]) {
    check(a.fixed_section_stationary && a.radial_tangent_resolved &&
          a.local_fold_transverse && a.source.completed_blocks===(tag==='G3'?328:556), 'fold checks');
    check(Math.abs(a.energy_J-a.bending_J-a.membrane_J)<1e-19, 'sum of shell energies');
  }
  for (const k of keys) {
    check(c[k].M9===x[k] && c[k].M11===y[k] &&
          Math.abs(c[k].relative_to_M11-delta(x[k],y[k]))<1e-12, k);
  }
  const u = state.local_h_resolution_mm, v = y.local_h_resolution_mm;
  check(u===c.local_h_resolution_mm.M9 && v===c.local_h_resolution_mm.M11 &&
        u>=0 && v>=0 && v<y.h_mm, 'local resolution');
  rows[tag] = {
    M9: keys.map(k=>x[k]), M11: keys.map(k=>y[k]),
    relative_to_M11_pct: keys.map(k=>100*delta(x[k],y[k])),
    within_two_percent: keys.map(k=>delta(x[k],y[k])<=.02),
    local_resolutions_mm: [u,v],
    h_sensitivity_pct: 100*(Math.abs(x.h_mm-y.h_mm)+u+v)/(y.h_mm-v)
  };
}
for (const level of ['M9','M11']) {
  rows[level+'_G3_to_G5_pct'] = rows.G3[level].map((x,i)=>100*delta(x,rows.G5[level][i]));
}
process.stdout.write(JSON.stringify({columns: keys, ...rows},null,2)+'\n');
