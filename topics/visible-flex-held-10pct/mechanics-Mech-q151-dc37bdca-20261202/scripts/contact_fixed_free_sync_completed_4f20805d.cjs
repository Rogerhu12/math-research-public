'use strict';

/** Read the signed cloud material curves, including their actual per-state readback identities. */
function compareCurves(plan, read, sha256) {
  function check(valid, message) {
    if (!valid) throw Error(message);
  }

  function fileReader(tag) {
    const evidence = plan.artifacts[tag];
    const receiptText = read(tag, 'run.json');
    check(sha256(receiptText) === evidence.receipt_sha256, 'Unexpected case receipt ' + tag);
    const receipt = JSON.parse(receiptText);
    check(String(receipt.run_id) === String(evidence.run) && receipt.case === evidence.case, 'Wrong case identity');
    return function verified(name) {
      const text = read(tag, 'output/' + name);
      const member = receipt.outputs[name];
      check(sha256(text) === member.sha256 && text.length === member.bytes, 'Member differs ' + tag + '/' + name);
      return text;
    };
  }

  function readback(text) {
    const lines = text.trimEnd().split(/\r?\n/);
    const columns = ['group','index','release','from_index','theta_deg','passes_discrete_2pct','coefficient_raw_sha256'];
    check(lines.shift().split(',').slice(0,7).join() === columns.join(), 'Unexpected readback columns');
    const groups = {loaded: [], release: []};
    for (const line of lines) {
      const [kind, index, hand, parent, angle, gate, digest] = line.split(',', 7);
      check(groups[kind] && groups[kind].length === Number(index) && ['True','False'].includes(gate)
            && /^[a-f0-9]{64}$/.test(digest), 'Invalid independent readback record');
      groups[kind].push({hand, parent: parent === '' ? null : Number(parent), angle: Number(angle),
                         passed: gate === 'True', digest});
    }
    return groups;
  }

  function loadCase(tag) {
    const verified = fileReader(tag);
    const doc = JSON.parse(verified('cycle.json'));
    const fields = readback(verified('readback.csv'));
    for (const [kind, states] of [['loaded', doc.states], ['release', doc.releases]]) {
      check(states.length === fields[kind].length, 'Incomplete field coverage');
      for (const [i, row] of states.entries()) {
        const audit = fields[kind][i];
        check(Math.abs(audit.angle - row.theta_deg) < 1e-8, 'Readback angle differs');
        if (kind === 'release') {
          check(audit.hand === row.release && audit.parent === row.from_index &&
                Math.abs(doc.states[audit.parent].theta_deg - audit.angle) < 1e-8, 'Release ancestry differs');
        } else {
          check(i === row.index && row.direction === (i > 72 ? 'decreasing' : 'increasing') &&
                Math.abs(row.theta_deg - 5 * (i <= 72 ? i : 144-i)) < 1e-8, 'Unexpected path or ordering');
        }
      }
    }
    return {doc, fields};
  }

  const free = loadCase('free');
  const sync = loadCase('sync');
  const parent = JSON.parse(fileReader('parent')('cycle.json'));
  const readSync = fileReader('sync');
  const producer = JSON.parse(readSync('contact_resume.json'));
  const replay = JSON.parse(readSync('contact_resume_parent_replay.json'));
  const parentReceipt = JSON.parse(read('parent','run.json'));
  check(producer.identity.parent_receipt_sha256 === plan.artifacts.parent.receipt_sha256 &&
        producer.identity.parent_npz_sha256 === parentReceipt.outputs['states.npz'].sha256, 'Unexpected original field receipt');
  check(JSON.stringify(parent.states) === JSON.stringify(sync.doc.states.slice(0,87)) && parent.releases.length === 0,
        'Original 87 diagnostic rows differ');
  for (const name of ['model_source_sha256','n_shell_dofs','natural_projected_C_mm','short_axis_skin_width_mm','rest_centers_mm']) {
    check(JSON.stringify(free.doc[name]) === JSON.stringify(sync.doc[name]), 'Mismatched geometry or model ' + name);
  }
  const fp = {...free.doc.parameters}, sp = {...sync.doc.parameters};
  check(fp.end === 'free' && sp.end === 'sync', 'Wrong lower boundary conditions');
  delete fp.end;
  delete sp.end;
  check(JSON.stringify(fp) === JSON.stringify(sp), 'Additional control or material parameters differ');
  check(producer.stage === 'completed' && producer.final.saved_rows === 145 &&
        producer.final.saved_releases === 10 && producer.final.original_rows_unchanged === 87, 'Unexpected producer coverage');
  check(sha256(readSync('contact_resume_parent_replay.json')) === producer.parent_replay_sha256 &&
        replay.x_sha256 === sync.fields.loaded[86].digest, 'Wrong replayed parent');
  for (const link of producer.final.continued_parent_links) {
    check(link.source_index === link.index-1 && link.x_sha256 === sync.fields.loaded[link.index].digest &&
          link.source_x_sha256 === sync.fields.loaded[link.source_index].digest &&
          link.source_d_sha256 === replay.d_sha256 && link.d_sha256 === replay.d_sha256, 'Continuation link differs');
  }
  for (const link of producer.final.release_parent_links) {
    const audit = sync.fields.release[link.index];
    check(link.source_index === audit.parent && link.hand === audit.hand && link.x_sha256 === audit.digest &&
          link.source_x_sha256 === sync.fields.loaded[audit.parent].digest, 'Release field link differs');
  }

  function metrics(row) {
    const values = {};
    for (const key of ['total_potential_J','total_J','membrane_J','bending_J','contact_J','finger_J','drive_torque_Nm',
                      'upper_drive_torque_Nm','lower_drive_torque_Nm','projected_C_mm','projected_amplitude_ratio',
                      'mid_abs','surface_abs','exterior_min','exterior_max','interior_min','interior_max']) {
      values[key] = row[key] ?? null;
    }
    for (const side of ['exterior','interior']) {
      values[side + '_abs'] = Math.max(Math.abs(row[side + '_min']), Math.abs(row[side + '_max']));
    }
    for (const [i, label] of ['plus','minus'].entries()) {
      for (const metric of ['outward_center_force_N','pressure_normal_force_N']) {
        values[label + '_' + metric] = row.fingers[i]?.[metric] ?? null;
      }
    }
    return values;
  }

  function rows(data, kind) {
    const states = kind === 'loaded' ? data.doc.states : data.doc.releases;
    return states.map((row, i) => ({
      source_or_control_index: kind === 'loaded' ? row.index : row.from_index,
      theta_deg: row.theta_deg, control: kind === 'loaded' ? row.direction : row.release,
      independent_x_sha256: data.fields[kind][i].digest, independent_2pct: data.fields[kind][i].passed,
      stationary: row.stationary, native_spectrum: row.stability_status, ...metrics(row)
    }));
  }

  function work(doc) {
    const work = {total: 0, upper: 0, lower: 0};
    let maxResidual = 0;
    for (let i=0; i<doc.states.length; i++) {
      const row = doc.states[i];
      maxResidual = Math.max(maxResidual, Math.abs(row.upper_drive_torque_Nm + row.lower_drive_torque_Nm - row.drive_torque_Nm));
      if (i === 0) continue;
      const prev = doc.states[i-1];
      const angle = (row.theta_deg - prev.theta_deg) * Math.PI / 180;
      for (const side of Object.keys(work)) {
        const name = (side === 'total' ? '' : side + '_') + 'drive_torque_Nm';
        work[side] += (prev[name] + row[name]) * angle / 2;
      }
    }
    const delta = doc.states.at(-1).total_potential_J - doc.states[0].total_potential_J;
    check(Math.abs(work.total - doc.external_work.work_J) < 1e-12 &&
          Math.abs(delta - doc.external_work.delta_potential_J) < 1e-12 && maxResidual < 1e-10, 'Stored work differs');
    return {upper_work_J:work.upper,lower_work_J:work.lower,total_work_J:work.total,end_minus_start_J:delta,
            work_minus_endpoint_delta_J:work.total-delta,max_end_sum_residual_Nm:maxResidual,
            producer_work_J:doc.external_work.work_J};
  }

  const files = {};
  const cases = {};
  for (const [tag, data] of [['free',free],['sync',sync]]) {
    cases[tag] = {work:work(data.doc)};
    for (const kind of ['loaded','release']) {
      const material = rows(data,kind);
      files[tag + '_' + kind] = material;
      cases[tag][kind] = {
        states:material.length,pass:material.filter(r => r.independent_2pct).length,
        fail:material.filter(r => !r.independent_2pct).length,stationary:material.filter(r => r.stationary).length,
        inconclusive:material.map((r,i)=>r.native_spectrum === 'inconclusive' ? i : null).filter(i=>i!==null)
      };
    }
  }
  check(cases.sync.loaded.pass + cases.sync.release.pass === producer.readback.passed_discrete_2pct &&
        cases.sync.loaded.states + cases.sync.release.states === producer.readback.matched_fields, 'Producer gate count differs');
  const comparisons = {};
  for (const kind of ['loaded','release']) {
    const key = r => r.source_or_control_index + '/' + r.control;
    const a = new Map(files['free_'+kind].map(r=>[key(r),r]));
    const b = new Map(files['sync_'+kind].map(r=>[key(r),r]));
    const direct = [], peaks = {}, freeOnly = [], syncOnly = [];
    for (const [id, f] of a) {
      if (!b.has(id)) {freeOnly.push(id); continue;}
      const s = b.get(id);
      check(Math.abs(f.theta_deg-s.theta_deg)<1e-8,'Common control angles differ');
      const row = {source_or_control_index:f.source_or_control_index,theta_deg:f.theta_deg,control:f.control,
                   free_independent_2pct:f.independent_2pct,sync_independent_2pct:s.independent_2pct};
      for (const name of Object.keys(metrics(free.doc.states[0]))) {
        const gap = f[name] === null || s[name] === null ? null : s[name]-f[name];
        row['sync_minus_free_'+name] = gap;
        if (gap !== null && (!peaks[name] || Math.abs(gap)>Math.abs(peaks[name].sync_minus_free))) {
          peaks[name] = {source_or_control_index:f.source_or_control_index,theta_deg:f.theta_deg,control:f.control,
                         free:f[name],sync:s[name],sync_minus_free:gap,free_gate:f.independent_2pct,sync_gate:s.independent_2pct};
        }
      }
      direct.push(row);
    }
    for (const id of b.keys()) if (!a.has(id)) syncOnly.push(id);
    comparisons[kind] = {common:direct.length,free_only:freeOnly,sync_only:syncOnly,
      unequal_independent_gates:direct.filter(r=>r.free_independent_2pct!==r.sync_independent_2pct).length,
      largest_absolute_differences:peaks};
    files['delta_'+kind] = direct;
  }

  return {files, summary:{schema:'q151-contact-complete-sync-text-audit-v1',cases,comparisons,artifacts:plan.artifacts,
    matched_source_hashes:sync.doc.model_source_sha256,identical_all_model_parameters_except_lower_boundary:true,
    original_parent_records_unchanged:87,continued_field_links_verified:producer.final.continued_parent_links.length,
    release_field_links_verified:producer.final.release_parent_links.length,
    producer_final_states_npz_sha256:JSON.parse(read('sync','run.json')).outputs['states.npz'].sha256,
    independent_new_npz_binary_reaudit:false,source_scope:plan.binary_reaudit,
    work_scope:'0 to 360 to 0 degrees on the stored 5-degree controls. This work defect is a discrete diagnostic; angular step and displacement-space convergence remain open.'}};
}

function makeOutput(result,scriptHash) {
  const stem = 'contact_fixed_free_sync_completed_4f20805d';
  const files = {};
  for (const [tag,rows] of Object.entries(result.files)) {
    if (!rows.length) continue;
    const fields=Object.keys(rows[0]);
    const quote=value=>{
      if (value===null) return '';
      const str=String(value);
      return /[",\n]/.test(str) ? '"'+str.replaceAll('"','""')+'"' : str;
    };
    const data=rows.map(r=>fields.map(k=>quote(r[k])).join(','));
    files[stem+'_'+tag+'.csv']=[fields.join(','),...data].join('\n')+'\n';
  }
  result.summary.source_script_sha256=scriptHash;
  files[stem+'.json']=JSON.stringify(result.summary,null,2)+'\n';
  return files;
}

if (require.main===module) {
  const fs=require('node:fs'), path=require('node:path'), crypto=require('node:crypto');
  const [base,out]=process.argv.slice(2);
  if (!base||!out) throw Error('Pass the engineering directory and an output directory');
  const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/contact_fixed_free_sync_completed_4f20805d.json'),'utf8'));
  const sha256=text=>crypto.createHash('sha256').update(text,'utf8').digest('hex');
  const read=(tag,name)=>{
    const ref=plan.artifacts[tag];
    return fs.readFileSync(path.join(base,'results/runs',String(ref.run),'extension-1-'+ref.case,name),'utf8');
  };
  const files=makeOutput(compareCurves(plan,read,sha256),sha256(fs.readFileSync(__filename,'utf8')));
  fs.mkdirSync(out,{recursive:true});
  for (const [name,text] of Object.entries(files)) fs.writeFileSync(path.join(out,name),text);
}
