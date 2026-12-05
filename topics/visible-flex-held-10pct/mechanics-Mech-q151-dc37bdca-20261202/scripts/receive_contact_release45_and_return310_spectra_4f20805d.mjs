export function receive(plan, read, hash) {
  function check(value, label) {
    if (!value) throw new Error(label)
  }
  function same(a, b) {
    return JSON.stringify(a) === JSON.stringify(b)
  }
  const docs = {}
  for (const [key, ref] of Object.entries(plan.originals)) {
    const bytes = read(key)
    check(bytes.length === ref.bytes && hash(bytes) === ref.sha256, 'Changed original ' + key)
    docs[key] = JSON.parse(bytes)
  }
  const m = docs.manifest
  check(m.solver_step === 'success' && Number(m.run_id) === plan.archive.run_id &&
    m.source_sha === plan.archive.source_commit && m.case === plan.archive.case, 'Different successful producer')
  for (const [key, ref] of Object.entries(plan.originals)) {
    if (!ref.output) continue
    const saved = m.outputs[ref.output]
    check(saved.bytes === ref.bytes && saved.sha256 === ref.sha256, 'Changed member ' + key)
  }
  if (plan.case === 'H060_out45_release') {
    const { waist: w, polar: p, pair } = docs
    const selected = w.attempts[w.chosen]
    const current = p.attempts.from_loaded
    for (const [kind, result] of [['waist', w], ['polar', p]]) {
      const source = pair[kind]
      const replay = result.actual_parent
      const origin = result.release_origin
      check(source.hand === kind && source.parent_replay_present && source.progress_present &&
        source.original_quadrature_integrals === 0 && result.new_integrals === 0 && result.new_equilibria === 0 &&
        same(replay, source.actual_parent) && source.archive.archive_sha256 === result.archive.archive_sha256 &&
        replay.new_parent_shell_traversals === 0 && replay.loaded_index === 9 && replay.loaded_theta_deg === 45 &&
        origin.parent_index === 9 && origin.theta_deg === 45 && origin.release === kind &&
        replay.model === origin.physical && replay.source.endpoint === origin.parent_endpoint &&
        replay.source.x_sha256 === origin.loaded_x && replay.source.d_sha256 === origin.loaded_fingers &&
        result.raw_members['release_source/009-' + kind + '/progress.json'].sha256 === source.numerical_progress_sha256,
        'Different original hand, loaded field or release progress')
    }
    check(same(w.actual_parent.source, p.actual_parent.source) && w.complete && pair.waist.complete &&
      w.chosen === pair.waist.chosen && w.chosen === 'from_loaded' &&
      same(w.observed, selected.observed) && w.observed.x_sha256 === selected.x &&
      w.observed.proper_pose && w.observed.source_rule === 'g5t512' && w.observed.constraint_residual < 1e-7 &&
      w.observed.projected_inf <= 2e-5 && w.spectrum === selected.spectrum.classification &&
      w.spectrum === pair.waist.spectrum && w.spectrum === 'resolved_positive' &&
      selected.spectrum.dimension === 4125 && selected.spectrum.smallest > selected.spectrum.tolerance &&
      selected.spectrum.mode_checks.length === 2 && selected.spectrum.mode_checks.every(t => t.active_nodes_changed === 0) &&
      w.source_axes.angular_probe.stationary && w.source_axes.radial_probe.stationary &&
      w.angular_faces.passes && w.radial_faces.passes, 'Different selected waist result')
    const failure = pair.polar.actual_failures
    const [full, half] = pair.polar.contact_column_groups
    check(p.complete === false && !pair.polar.complete && pair.polar.chosen === null &&
      current.observed.x_sha256 === current.x && current.observed.extra_sha256 === current.extra &&
      current.observed.proper_pose && current.observed.source_rule === 'g5t512' &&
      current.gradient_inf === current.observed.projected_inf && current.gradient_inf <= 2e-5 &&
      pair.polar.attempts.from_loaded.final && pair.polar.attempts.from_loaded.spectrum === null &&
      failure.length === 1 && failure[0].details.type === 'TimeoutError' &&
      failure[0].details.traceback.includes('ctrl.spectrum(high,x,e,guard,columns)') &&
      full.prefix === half.prefix && full.stored_step === 2e-5 && half.stored_step === 1e-5 &&
      full.number_of_columns === 4131 && half.number_of_columns === 4131 &&
      full.completed_columns === 4131 && half.completed_columns === 480, 'Different polar field or tangent cursor')
    for (const row of [full, half]) {
      const first = [...row.first_columns].sort((a,b) => a-b)
      check(first.every((v,i) => v === i*32) &&
        first.reduce((sum, j) => sum + Math.min(32,row.number_of_columns-j),0) === row.completed_columns,
        'Missing or repeated tangent columns')
    }
    return {held_parent:w.actual_parent, h_mm:.6, fixture:'fixed/free', held_control_deg:45,
      original_archives:{waist:w.archive,polar:p.archive}, readback_archive:plan.archive,
      waist:{chosen:w.chosen, field:selected.x, observed:selected.observed, fitted_family:w.shape,
        stability:selected.spectrum, independent_sources:w.source_axes, common_face_grid:w.face_grid,
        common_face_values:w.fine_faces, material_peaks:w.peaks, source_face_checks:{radial:w.radial_faces.passes,
        angular:w.angular_faces.passes}, release_operator:w.release_origin.operator},
      polar:{stage:p.stage, stationary_candidate:current, selected:pair.polar.chosen, spectrum:pair.polar.spectrum,
        release_operator:p.release_origin.operator, saved_tangent_columns:[full,half].map(row => ({
          step:row.stored_step, prefix:row.prefix, completed:row.completed_columns, dimension:row.number_of_columns,
          members_digest:row.members_digest})), remaining_half_step_columns:half.number_of_columns-half.completed_columns,
        stop:{type:failure[0].details.type, member:failure[0].member, sha256:failure[0].sha256}},
      scope:'Two independent releases of the same accepted outgoing 45 degree field. The polar stationary candidate awaits its completed stability calculation.'}
  }
  check(plan.case === 'H080_fixed_sync_return310','Unrecognized source study')
  const {summary:s, tangent:h, rows, replay:r, terminal:t, patches} = docs
  const spectrum = m.outputs['field/realized_control_spectrum.json']
  const head = s.spectrum_head
  const owner = h.owner
  const end = r.source_replays.terminal_2048
  check(s.stage === 'complete' && s.classification === head.classification &&
    head.classification === 'resolved_positive' && head.dimension === 3584 &&
    head.active_side_lowest > head.tolerance && head.projected_inf <= 2e-5 &&
    s.spectrum_sha256 === spectrum.sha256 && s.source_terminal_sha256 === plan.originals.terminal.sha256 &&
    s.source_replay_sha256 === plan.originals.replay.sha256, 'Different terminal spectrum or source')
  check(s.actual_origin.theta_deg === 310 && s.actual_origin.direction === 'decreasing' &&
    owner.h_mm === .8 && owner.source_rule === 'g5t2048' && same(owner.shape,[3584,3584]) &&
    owner.source.nt === 2048 && owner.source.order === 5 && owner.x === t.final.x_sha256 &&
    owner.d === t.final.d_sha256 && owner.endpoint === t.endpoint_sha256 && owner.x === end.x &&
    owner.d === end.d && end.rule === owner.source_rule && end.stationary && end.source_traversals === 0 &&
    owner.operator === r.operator_mapping['2048'][1] && owner.operator === s.actual_operator &&
    s.original_operator === t.operator && s.original_operator === r.operator_mapping['2048'][0] &&
    Object.values(r.checks).every(v => v === true) && r.differences.length === 1 &&
    r.differences[0].field === 'contract.A' && r.differences[0].new === owner.rows_sha256 &&
    rows.current_full_A_sha256 === owner.rows_sha256 && rows.retained_array_bitwise &&
    rows.current.original_A_reproduced && rows.original.retained_W === rows.current.retained_W &&
    rows.original.retained_H0 === rows.current.retained_H0 &&
    patches.stage === 'using exact archived coefficients', 'Different material, constraint rows or pressure patches')
  const source = {}
  for (const key of ['terminal_2048','g3t2048','g5t4096']) {
    const readback = r.source_replays[key]
    check(readback.x === end.x && readback.d === end.d && readback.source_traversals === 0 &&
      readback.observed.proper_pose && readback.observed.operator_identity === s.actual_operator,
      'Different archived field or real control replay')
    source[key] = {rule:readback.rule, stationary:readback.stationary, projected_inf:readback.observed.projected_inf,
      shell_gradient:readback.shell_gradient, projected:readback.projected}
  }
  check(t.face.radial.passes && t.face.angular.passes && same(t.face.grid,[96,512]),
    'Different same-field face readback')
  return {archive:plan.archive, study:{h_mm:.8,fixture:'fixed/synchronous',control_deg:310,
    direction:'decreasing',coordinates:3591,allowed:3584}, field:owner.x, fingers:owner.d,
    original_operator:s.original_operator, realized_operator:s.actual_operator, original_source_gradient:t.final.projected_inf,
    realized_source:end.observed, all_source_replays:source, full_material_tangent:{shape:owner.shape,
    raw_sha256:h.raw_sha256, calibration:h.calibration, rule:owner.source_rule, rows:owner.rows_sha256},
    controls:{difference:r.differences, checks:r.checks, retained_W:rows.current.retained_W,
      retained_H0:rows.current.retained_H0, normalized_rows_times_W:rows.current.normalized_rows_times_W,
      measured_seven_rows:rows.upper_six_and_lower_yaw_relative}, spectrum:head, signed_spectrum_member:spectrum,
    common_faces:t.face.envelope, face_grid:t.face.grid, pressure_patches:patches.stage,
    scope:'Finite-dimensional held return-310 representative at its measured seven-row representation and original 2048-angle field.'}
}

import {createHash} from 'node:crypto'
import {existsSync,readFileSync,writeFileSync} from 'node:fs'
import {execFileSync} from 'node:child_process'
import {dirname,resolve} from 'node:path'
import {fileURLToPath} from 'node:url'
const base=resolve(dirname(fileURLToPath(import.meta.url)),'..')
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const [request,output]=process.argv.slice(2)
  const p=JSON.parse(readFileSync(resolve(base,request),'utf8'))
  const original=k=>{
    const s=p.originals[k],f=resolve(base,s.path)
    if(existsSync(f))return readFileSync(f,'utf8')
    return execFileSync('git',['show',s.publication+':./'+s.path],{cwd:base,encoding:'utf8',maxBuffer:100000})
  }
  const result=receive(p,original,s=>createHash('sha256').update(s).digest('hex'))
  writeFileSync(resolve(base,output),JSON.stringify(result,null,2)+'\n')
}
