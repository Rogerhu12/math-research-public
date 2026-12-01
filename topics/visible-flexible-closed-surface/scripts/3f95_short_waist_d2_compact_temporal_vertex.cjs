'use strict';

// Complete one vertex of the physical three-time field using the fixed
// R395 metric. A prior ledger supplies only cells whose certificates have
// already been checked against the old reference enclosure.
const ledger = require('./3f95_short_waist_d2_temporal_reference_leaf_ledger.cjs');
const goal = .0229;
const fieldId = '9b4b9f4598111ea926595237eb8dfba1568c75bc85faee5353de68fb8aba2a08';
const chartId = '235212138d4118d52ebd5a16e8451cad025401c1a4245dfc244e37627de2805e';
const total = 3n << 112n;

function width(rows) {
  return rows.reduce((sum, row) => sum + ledger.units(row[3]) - ledger.units(row[2]), 0n);
}

function verifyPartition(root, rows, paid) {
  const child = ledger.canonical(rows);
  const removed = ledger.difference(root, child);
  const gain = removed.reduce((sum, row) => sum + row[2] - row[1], 0n);
  if (gain !== BigInt(paid) || gain + width(rows) !== total) {
    throw Error('radial complements do not match source certificates');
  }
}

function divide(row) {
  const [j, i, l, r] = row;
  const middle = (l + r) / 2;
  if (!(l < middle && middle < r)) throw Error('material interval cannot be divided');
  return [[j, i, l, middle], [j, i, middle, r]];
}

function consume(state, root, budget, evaluate) {
  let count = 0;
  while (state.rows.length && count < budget) {
    const row = state.rows[state.cursor];
    const result = evaluate(row);
    if (!Number.isFinite(result.score) || !Number.isFinite(result.threshold) ||
        result.threshold > goal || result.paid !== (result.score <= result.threshold)) {
      throw Error('invalid signed Gram result');
    }
    if (result.paid) {
      state.paid = String(BigInt(state.paid) + width([row]));
      state.accepted++;
      if (result.charged) state.marked++;
    } else {
      state.next.push(...divide(row));
    }
    state.cursor++;
    count++;
    if (state.cursor === state.rows.length) {
      state.history.push({tested:state.rows.length, accepted:state.accepted,
        marked:state.marked, remaining:state.next.length});
      state.rows = state.next;
      state.next = [];
      state.cursor = state.accepted = state.marked = 0;
    }
  }
  verifyPartition(root, state.rows.slice(state.cursor).concat(state.next), state.paid);
  state.upper = state.rows.length === 0 ? goal : null;
  return count;
}

function run(dir, fieldFile, phase, out, angles, budget, carryFile) {
  const fs = require('node:fs'), path = require('node:path'), crypto = require('node:crypto');
  const hash = b => crypto.createHash('sha256').update(b).digest('hex');
  const read = p => JSON.parse(fs.readFileSync(p));
  if (![0,1,2].includes(phase) || !Number.isSafeInteger(angles) || angles < 1024 ||
      angles % 4 || !Number.isSafeInteger(budget) || budget < 1) throw Error('invalid vertex, angle count or budget');
  if (process.env.R395_TAYLOR_ARC || process.env.R395_TAYLOR_MERIDIAN) throw Error('invoke directly without reference preload');
  const arc = require('./3f95_short_waist_d2_complete_meridian_taylor_arclength.cjs');
  arc.install(256);
  const N = require('./3f95_short_waist_d2_ninth_closed_positions.cjs');
  const P = require('./3f95_short_waist_d2_independent_phase_positions.cjs');
  const local = require('./3f95_short_waist_d2_localized_mark_certificate.cjs');
  const marked = require('./3f95_short_waist_d2_separated_chart_marker.cjs');
  const raw = fs.readFileSync(fieldFile), g = JSON.parse(raw), d = N.input(dir).child;
  P.validate(g);
  if (g.sha !== fieldId || g.controls.length !== 3 || g.R !== 40 || g.M !== 11 ||
      N.id(d.chart.c) !== chartId || g.origin !== d.tags.at(-1) ||
      g.native !== d.tags[0] || g.band !== d.tags[1] ||
      JSON.stringify(g.spatial) !== JSON.stringify(d.tags)) throw Error('different physical or material field');
  const addition = {R:g.R, M:g.M, c:g.controls[phase], inner_equator_free:true};
  const proof = local.setup(d.field, [...d.physical, addition], d.chart, angles, 256, goal, marked.allowance);
  const initial = proof.o.spans.flatMap((s,j) => s.map((t,i) => [j+3, i, t.a, t.b]));
  const root = ledger.canonical(initial);
  ledger.rootCheck(root);
  const sources = Object.fromEntries(Object.keys(require.cache)
    .filter(p => path.basename(p).startsWith('3f95_')).sort().map(p => [path.basename(p), hash(fs.readFileSync(p))]));
  const target = '3f95_short_waist_d2_equator_metric_taylor.cjs';
  sources[target] = hash(fs.readFileSync(path.join(__dirname, target)));
  const carry = carryFile ? fs.readFileSync(carryFile) : null;
  const identity = {field:fieldId, chart:chartId, manifest:hash(raw), spatial:d.tags,
    phase, node:g.ids[phase], goal, angles, target:sources[target], panels:256, sources, carry:carry ? hash(carry) : null};
  const key = hash(JSON.stringify(identity)), existed = fs.existsSync(out);
  let state;
  if (existed) {
    state = read(out);
    if (state.key !== key || state.total !== String(total)) throw Error('different checkpoint identity');
  } else {
    let rows=initial, paid='0', sourceStages=[];
    if (carry) {
      const spec=JSON.parse(carry), checked=ledger.fromFiles(spec);
      if (spec.field!==fieldId || spec.material!==chartId || spec.phase!==phase ||
          spec.g!==sources['3f95_short_waist_d2_complete_meridian_reference.cjs']) throw Error('wrong historical vertex');
      const oldRoot = ledger.canonical(read(spec.root.file));
      if (ledger.difference(root,oldRoot).length || ledger.difference(oldRoot,root).length) throw Error('different original material spans');
      for (const stage of spec.stages) {
        const receipt=read(stage.receipt.file);
        const at=keys=>keys.reduce((x,k)=>x[k],receipt);
        if (!Array.isArray(stage.boundPath) || !(at(stage.boundPath)>0 && at(stage.boundPath)<=goal)) throw Error('historical vertex budget');
      }
      const last=spec.stages.at(-1), doc=read(last.receipt.file);
      const at=keys=>keys.reduce((x,k)=>x[k],doc);
      rows=last.unpaid.flatMap(p=>at(p.rows).slice(p.start===undefined?0:at(p.start)));
      paid=checked.paid; sourceStages=checked.stages.map(p=>({label:p.label, receipt:p.source.receipt, gain:p.gain}));
    }
    state={key,identity,total:String(total),paid,sourceStages,rows,cursor:0,next:[],history:[],accepted:0,marked:0,upper:null};
  }
  if (!Number.isSafeInteger(state.cursor) || state.cursor<0 || state.cursor>state.rows.length) throw Error('invalid checkpoint cursor');
  verifyPartition(root,state.rows.slice(state.cursor).concat(state.next),state.paid);
  const tested=consume(state,root,budget,row=>local.check(proof,row));
  fs.writeFileSync(out+'.tmp',JSON.stringify(state)+'\n');
  fs.renameSync(out+'.tmp',out);
  return {field:fieldId,node:g.ids[phase],phase,tested,angles,cursor:state.cursor,remaining:state.rows.length-state.cursor+state.next.length,
    paid:state.paid,total:state.total,upper:state.upper,history:state.history.at(-1)};
}
module.exports={width,verifyPartition,divide,consume,run};
if (require.main===module) {
  const [dir,field,j,out,n='1536',count='32',prior]=process.argv.slice(2);
  if (!out) throw Error('usage: FIELD-DIR PHYSICAL-MANIFEST VERTEX OUT [ANGLES ROWS [PRIOR-LEDGER-SPEC]]');
  console.log(JSON.stringify(run(dir,field,Number(j),out,Number(n),Number(count),prior)));
}
