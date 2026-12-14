"""Shared Actions routines, preserving every original body, literal and caller dependency."""


def supported_seed_binding(canonical, report, model, roles, frozen_input, profile):
    """Check one complete seed identity through report, normal layer, base and input."""
    base = model['base_complete_model']
    reference = base['complete_axisymmetric_reference_model']
    seed = base.get('fixed_supported_unit_seed_model')
    if not isinstance(seed, dict):
        raise ValueError('Retain the complete fixed supported-smooth-triangle seed definition')
    identity = canonical(seed)
    if (base.get('schema') != 'complete-fixed-fejer-paired-halfwave-so3-meridian-with-core-lift-v1'
            or seed.get('schema') != 'complete-fixed-fejer-paired-halfwave-meridian-seed-reference-v1'
            or seed.get('source_sha256') != roles['seed_reference']
            or seed.get('original_reference_source_sha256') != roles['reference']
            or seed.get('mean_kernel_source_sha256') != roles['seed_mean']
            or seed.get('complete_axisymmetric_reference_model') != reference
            or seed.get('initial_reference_model_identity_sha256') != canonical(reference)
            or seed.get('initial_reference_bundle_sha256') != report['bundle_sha256']
            or seed.get('fixed_scalar_metric_identity_sha256') != profile
            or seed.get('fixed_scalar_profile_definition') != reference['fixed_scalar_profile_definition']
            or seed.get('fixed_chart_core_sha256') != base['fixed_chart_core_sha256']
            or base.get('reference_meridian_kernel_sha256') != roles['seed_reference']
            or base.get('original_axisymmetric_reference_source_sha256') != roles['reference']
            or base.get('fixed_supported_unit_seed_source_sha256') != roles['seed_reference']
            or base.get('fixed_supported_unit_seed_mean_kernel_sha256') != roles['seed_mean']
            or base.get('fixed_supported_unit_seed_identity_sha256') != identity
            or base.get('fixed_supported_unit_seed_working_definition') != seed['working_definition']
            or model.get('fixed_supported_unit_seed_identity_sha256') != identity
            or model.get('fixed_supported_unit_seed_model') != seed
            or report.get('supported_unit_seed_identity_sha256') != identity
            or report.get('supported_unit_seed_definition') != seed
            or frozen_input['definition'].get('fixed_supported_unit_seed_identity_sha256') != identity
            or frozen_input['definition'].get('fixed_supported_unit_seed_model') != seed):
        raise ValueError('The complete fixed supported seed, actual reference or fixed scalar target differs')
    for container, names in (
            (seed, ('seed_is_frozen_from_original_initial_point',
                    'outer_current_core_height_and_all_rotation_variables_retained')),
            (base, ('fixed_reference_not_recomputed_from_current_omega',
                    'all_original_outer_free_variables_and_norm_layout_unchanged')),
            (model, ('fixed_supported_unit_reference_not_rebuilt_from_current_outer_point',
                     'supported_seed_mean_inverse_not_inherited_as_normal_control_inverse')),
            (report, ('supported_unit_seed_is_frozen_from_original_core_and_height',
                      'supported_unit_seed_does_not_replace_current_outer_omega',
                      'supported_unit_mean_Jacobian_is_not_a_normal_control_inverse_certificate',
                      'original_complete_reference_and_fixed_scalar_retained'))):
        for name in names:
            if container.get(name) is not True:
                raise ValueError('The new fixed seed cannot remove or relabel the complete outer field: '+name)
    context = report.get('independent_reference_context')
    binding = report.get('supported_unit_seed_binding')
    if not isinstance(context, dict) or not isinstance(binding, dict):
        raise ValueError('Retain both actual original-reference and supported-seed bindings')
    if (context.get('schema') != reference['schema']
            or context.get('source_sha256') != roles['reference']
            or context.get('definition') != reference
            or context.get('model_identity_sha256') != canonical(reference)
            or context.get('fixed_scalar_metric_identity_sha256') != profile
            or binding.get('schema') != seed['schema']
            or binding.get('source_sha256') != roles['seed_reference']
            or binding.get('reference_model_identity_sha256') != canonical(reference)
            or binding.get('supported_unit_seed_model_identity_sha256') != identity
            or binding.get('fixed_scalar_metric_identity_sha256') != profile
            or binding.get('original_reference_source_sha256') != roles['reference']
            or binding.get('mean_kernel_source_sha256') != roles['seed_mean']
            or binding.get('complete_original_reference_input_records') != context.get('input_records')
            or binding.get('original_optimized_q_field_used') is not False
            or binding.get('seed_core_and_H_frozen_but_outer_free_variables_unchanged') is not True):
        raise ValueError('Keep actual source and byte bindings distinct from a new physical seed definition')
    records = context['input_records']
    expected = dict(reference_bundle=report['bundle_sha256'],
        carrier=report['observation_carrier_sha256'],
        node_report=report['exact_tail_node_report_sha256'],
        scalar_input=report['exact_tail_scalar_input_sha256'],
        preparation_report=report['independent_preparation_report']['sha256'])
    for role, digest in expected.items():
        if records[role]['sha256'] != digest:
            raise ValueError('A complete original input byte identity changed: '+role)
        if role != 'preparation_report' and report['independent_reference_binding']['actual_input_records'][role]['sha256'] != digest:
            raise ValueError('The actual prepared input and supported seed disagree: '+role)
    if binding.get('reference_bundle') != records['reference_bundle']:
        raise ValueError('The actual seed reference bundle record changed')
    if report.get('direct_base_seed') is not None:
        raise ValueError('This entry forbids relabeling a previous independent-base checkpoint as the supported reference')
    return dict(definition=seed, identity_sha256=identity, binding=binding)


def supported_seed_metadata(math, value, model, roles, supported):
    """Read actual frozen-reference work; do not promote it to current normal roots."""
    base = value['base_complete_metadata']
    seed = supported['definition']
    identity = supported['identity_sha256']
    actual = base.get('fixed_supported_unit_seed')
    if (not isinstance(actual, dict)
            or base.get('fixed_supported_unit_seed_identity_sha256') != identity
            or base.get('axisymmetric_reference_binding') != supported['binding']
            or base.get('seed_mean_Jacobian_not_a_certificate_for_current_closure_control_Jacobian') is not True
            or actual.get('schema') != seed['schema']
            or actual.get('source_sha256') != roles['seed_reference']
            or actual.get('model') != seed
            or actual.get('model_identity_sha256') != identity
            or actual.get('binding') != supported['binding']
            or actual.get('working_definition') != seed['working_definition']):
        raise ValueError('The actual provider metadata belongs to another frozen supported seed')
    for name in ('exact_seed_global_existence_hypotheses_certified',
                 'seed_physical_field_or_normal_control_rank_inherited',
                 'continuous_metric_geometry_or_full_phase_certificate'):
        if actual.get(name) is not False:
            raise ValueError('A working seed evaluation is not its accurate continuous certificate: '+name)
    plan = actual.get('radial_plan')
    if plan is not None:
        if (plan.get('schema') != 'complete-paired-halfwave-seed-radial-plan-v1'
                or plan.get('source_sha256') != roles['seed_reference']
                or plan.get('paired_halfwave_definition') != seed['paired_halfwave_definition']
                or plan.get('every_physical_halfwave_breakpoint_in_complete_partition') is not True
                or plan.get('complete_physical_pair_piece_count') != 12
                or plan.get('auxiliary_mean_rule_piece_count') != 12
                or plan.get('physical_sine_cancellation_scope') != 'both equal complete central intervals together'
                or plan.get('seed_model_identity_sha256') != identity
                or plan.get('complete_domain') is not True
                or plan.get('complete_infinite_scalar_tail_in_complement') is not True
                or plan.get('no_scalar_tail_or_radial_piece_dropped') is not True
                or plan.get('central_profile_integral_is_separate') is not True
                or plan.get('numerical_integral_error_enclosed') is not False
                or plan.get('scalar_errors_are_not_normalization_or_integration_errors') is not True):
            raise ValueError('The actual seed radial plan must retain all pieces and its unpaid numerical fees')
    batches = actual['mean_batch_records']
    if not isinstance(batches, list):
        raise ValueError('Keep every actual completed seed-mean batch record')
    completed = []
    for batch in batches:
        metadata = batch['metadata']
        angles = batch['literal_angle_hex']
        if (batch.get('seed_model_identity_sha256') != identity
                or batch.get('fixed_original_core_H_used') is not True
                or batch.get('current_outer_free_point_not_used') is not True
                or metadata.get('schema') != 'complete-supported-smooth-triangle-seed-working-newton-mean-and-angular-jets-v1'
                or metadata.get('source_sha256') != roles['seed_mean']
                or metadata.get('complete') is not True
                or metadata.get('actual_successful_angle_count') != len(angles)):
            raise ValueError('A completed seed batch must keep its actual angle count, original point and whole kernel source')
        for word in angles:
            if not isinstance(word, str):
                raise ValueError('The fixed seed cache uses exact literal binary64 angle words')
            angle = float.fromhex(word)
            if not math.isfinite(angle) or angle.hex() != word:
                raise ValueError('A recorded fixed-seed angle word is not canonical and finite')
        for name in ('mean_root_complete','central_amplitude_root_complete',
                     'all_three_mean_components_used','all_twelve_profile_pieces_used',
                     'all_input_angles_retained','reference_angle_jets_only'):
            if metadata.get(name) is not True:
                raise ValueError('A partial mean or angular jet is not a complete seed batch: '+name)
        for name in ('continuous_contraction_verified','exact_root_or_angle_jet_errors_enclosed',
                     'quadrature_and_floating_errors_enclosed','geometry_certificate',
                     'metric_certificate','current_free_parameter_J_claimed',
                     'accurate_global_branch_association_verified'):
            if metadata.get(name) is not False:
                raise ValueError('Keep the actual seed-mean result within its numerical scope: '+name)
        completed.extend(angles)
    if len(completed) != len(set(completed)):
        raise ValueError('A completed fixed-reference batch cannot repeat a previously recorded literal angle')
    # The actual provider stores arrays and increments counters before writing
    # its runner files and appending a complete batch record. A real interrupted
    # cache write may therefore leave fewer complete records than cached values.
    # Keep those actual scopes separate, including in an initial-failure report.
    completed_cache = actual['completed_literal_angle_count']
    completed_counter = actual['counts']['completed_mean_angles']
    for number in (completed_cache, completed_counter):
        if isinstance(number, bool) or not isinstance(number, int) or number < 0:
            raise ValueError('Keep actual nonnegative integer seed cache/count readouts')
    accounting_matches = completed_cache == completed_counter == len(completed)
    failure = actual.get('last_failure')
    if failure is not None and (failure.get('schema') != seed['schema']
            or failure.get('source_sha256') != roles['seed_reference']
            or failure.get('seed_model_identity_sha256') != identity
            or failure.get('fixed_scalar_metric_identity_sha256') != model['fixed_scalar_metric_identity_sha256']
            or failure.get('complete') is not False
            or failure.get('continuous_certificate') is not False):
        raise ValueError('The recorded seed failure belongs to another source, fixed input or scientific scope')
    return dict(schema='actual-fixed-supported-smooth-triangle-reference-working-readout-v1',
        source_sha256=roles['seed_reference'], mean_kernel_source_sha256=roles['seed_mean'],
        fixed_supported_unit_seed_identity_sha256=identity,
        actual_counts=actual['counts'],
        completed_literal_angle_count=completed_cache, mean_successful_batch_count=len(batches),
        complete_batch_recorded_angle_count=len(completed),
        complete_batch_records_match_cached_angle_count=accounting_matches,
        completed_batch_literal_angle_hex=completed,
        complete_radial_plan_available=plan is not None, radial_plan=plan,
        mean_batch_records=batches,
        last_recorded_seed_failure=failure,
        last_seed_failure_phase=None if failure is None else failure['failure_phase'],
        last_seed_failure_reason=None if failure is None else failure['reason'],
        maximum_original_scalar_carrier_errors=actual['maximum_original_scalar_carrier_errors'],
        frozen_reference_cache_is_not_current_normal_root_availability=True,
        seed_mean_inverse_is_not_normal_control_inverse_certificate=True,
        fixed_seed_changed_the_original_scalar_target=False,
        exact_seed_global_existence_hypotheses_certified=False,
        seed_root_or_angle_jet_error_enclosed=False,
        seed_quadrature_or_normalization_error_enclosed=False,
        seed_continuous_metric_or_geometry_certified=False)


def read_fixed_fejer_r728_demanded_report_supported_seed_binding(canonical, report, model, roles, frozen_input, profile):
    """Check one complete seed identity through report, normal layer, base and input."""
    base = model['base_complete_model']
    reference = base['complete_axisymmetric_reference_model']
    seed = base.get('fixed_supported_unit_seed_model')
    if not isinstance(seed, dict):
        raise ValueError('Retain the complete fixed supported-smooth-triangle seed definition')
    identity = canonical(seed)
    if (base.get('schema') != 'complete-fixed-fejer-r728-so3-meridian-with-core-lift-v1'
            or seed.get('schema') != 'complete-fixed-fejer-R728-reversed-spherical-boundary-paired-halfwave-meridian-seed-reference-v1'
            or seed.get('source_sha256') != roles['seed_reference']
            or seed.get('original_reference_source_sha256') != roles['reference']
            or seed.get('mean_kernel_source_sha256') != roles['seed_mean']
            or seed.get('complete_axisymmetric_reference_model') != reference
            or seed.get('initial_reference_model_identity_sha256') != canonical(reference)
            or seed.get('initial_reference_bundle_sha256') != report['bundle_sha256']
            or seed.get('fixed_scalar_metric_identity_sha256') != profile
            or seed.get('fixed_scalar_profile_definition') != reference['fixed_scalar_profile_definition']
            or seed.get('fixed_chart_core_sha256') != base['fixed_chart_core_sha256']
            or base.get('reference_meridian_kernel_sha256') != roles['seed_reference']
            or base.get('original_axisymmetric_reference_source_sha256') != roles['reference']
            or base.get('fixed_supported_unit_seed_source_sha256') != roles['seed_reference']
            or base.get('fixed_supported_unit_seed_mean_kernel_sha256') != roles['seed_mean']
            or base.get('fixed_supported_unit_seed_identity_sha256') != identity
            or base.get('fixed_supported_unit_seed_working_definition') != seed['working_definition']
            or model.get('fixed_supported_unit_seed_identity_sha256') != identity
            or model.get('fixed_supported_unit_seed_model') != seed
            or report.get('supported_unit_seed_identity_sha256') != identity
            or report.get('supported_unit_seed_definition') != seed
            or frozen_input['definition'].get('fixed_supported_unit_seed_identity_sha256') != identity
            or frozen_input['definition'].get('fixed_supported_unit_seed_model') != seed):
        raise ValueError('The complete fixed supported seed, actual reference or fixed scalar target differs')
    for container, names in (
            (seed, ('seed_is_frozen_from_original_initial_point',
                    'outer_current_core_height_and_all_rotation_variables_retained')),
            (base, ('fixed_reference_not_recomputed_from_current_omega',
                    'all_original_outer_free_variables_and_norm_layout_unchanged')),
            (model, ('fixed_supported_unit_reference_not_rebuilt_from_current_outer_point',
                     'supported_seed_mean_inverse_not_inherited_as_normal_control_inverse')),
            (report, ('supported_unit_seed_is_frozen_from_original_core_and_height',
                      'supported_unit_seed_does_not_replace_current_outer_omega',
                      'supported_unit_mean_Jacobian_is_not_a_normal_control_inverse_certificate',
                      'original_complete_reference_and_fixed_scalar_retained'))):
        for name in names:
            if container.get(name) is not True:
                raise ValueError('The new fixed seed cannot remove or relabel the complete outer field: '+name)
    context = report.get('independent_reference_context')
    binding = report.get('supported_unit_seed_binding')
    if not isinstance(context, dict) or not isinstance(binding, dict):
        raise ValueError('Retain both actual original-reference and supported-seed bindings')
    if (context.get('schema') != reference['schema']
            or context.get('source_sha256') != roles['reference']
            or context.get('definition') != reference
            or context.get('model_identity_sha256') != canonical(reference)
            or context.get('fixed_scalar_metric_identity_sha256') != profile
            or binding.get('schema') != seed['schema']
            or binding.get('source_sha256') != roles['seed_reference']
            or binding.get('reference_model_identity_sha256') != canonical(reference)
            or binding.get('supported_unit_seed_model_identity_sha256') != identity
            or binding.get('fixed_scalar_metric_identity_sha256') != profile
            or binding.get('original_reference_source_sha256') != roles['reference']
            or binding.get('mean_kernel_source_sha256') != roles['seed_mean']
            or binding.get('complete_original_reference_input_records') != context.get('input_records')
            or binding.get('original_optimized_q_field_used') is not False
            or binding.get('seed_core_and_H_frozen_but_outer_free_variables_unchanged') is not True):
        raise ValueError('Keep actual source and byte bindings distinct from a new physical seed definition')
    records = context['input_records']
    expected = dict(reference_bundle=report['bundle_sha256'],
        carrier=report['observation_carrier_sha256'],
        node_report=report['exact_tail_node_report_sha256'],
        scalar_input=report['exact_tail_scalar_input_sha256'],
        preparation_report=report['independent_preparation_report']['sha256'])
    for role, digest in expected.items():
        if records[role]['sha256'] != digest:
            raise ValueError('A complete original input byte identity changed: '+role)
        if role != 'preparation_report' and report['independent_reference_binding']['actual_input_records'][role]['sha256'] != digest:
            raise ValueError('The actual prepared input and supported seed disagree: '+role)
    if binding.get('reference_bundle') != records['reference_bundle']:
        raise ValueError('The actual seed reference bundle record changed')
    if report.get('direct_base_seed') is not None:
        raise ValueError('This entry forbids relabeling a previous independent-base checkpoint as the supported reference')
    return dict(definition=seed, identity_sha256=identity, binding=binding)


def checked_pull(HANDOFF, Path, blob_at, check_rules, git, optional_blob, revision, note, report):
    old=revision("HEAD")
    p=git("pull","--rebase","origin","main",check=False)
    base=revision("FETCH_HEAD")
    if p.returncode:
        conflicts={s.decode() for s in git("diff","--name-only","--diff-filter=U","-z").stdout.split(b"\0") if s}
        if not note or not conflicts or not conflicts.issubset({HANDOFF,note}):
            raise RuntimeError((p.stdout+p.stderr).decode(errors="replace"))
    check_rules(old,base)
    if p.returncode:
        # Retain the whole remote H now. The publishing loop adds exactly our
        # one marker after rebase, calculating capacity on this same base.
        if HANDOFF in conflicts:
            Path(HANDOFF).write_bytes(blob_at(base,HANDOFF))
            git("add","--",HANDOFF)
        if note in conflicts:
            if optional_blob(base,note)!=report:
                raise ValueError("different result already present at this run path")
            Path(note).write_bytes(report)
            git("add","--",note)
        rc=git("diff","--cached","--quiet",check=False).returncode
        if rc not in (0,1):
            raise RuntimeError("cannot inspect rebase index")
        git("rebase","--continue" if rc else "--skip")
    return base


def sync(RULES, event, time, utc, self):
    if self.git('cat-file','-e',self.rule_commit+'^{commit}',check=False).returncode:
        self.git('fetch','--filter=blob:none','--depth=1','origin',self.rule_commit,capture=False)
    p=self.git('pull','--rebase','origin','main',capture=False)
    head=self.git('rev-parse','origin/main').stdout.strip()
    difference=self.git('diff',self.rule_commit,head,'--',*RULES).stdout
    if difference:
        print(difference,flush=True)
        raise RuntimeError('README changed: the research agent must read this exact diff before further computation/publication')
    self.rule_commit=head
    self.last_pull=time.monotonic()
    event('rules_unchanged_after_real_pull',read_commit=head,time=utc())


def render(Path, hashlib, json, utc, self, status, exit_code):
    def public_cleanup_metadata(value):
        # Only the rendered copy is compacted. Full original cleanup entries
        # remain in runner status.json and followup-journal.json.
        result=dict(value)
        for key in ('deleted','skipped'):
            entries=value.get(key,[])
            canonical=json.dumps(entries,ensure_ascii=False,sort_keys=True,
                separators=(',',':'),allow_nan=False).encode('utf-8')
            result[key]=dict(
                record_count=len(entries),
                recorded_bytes=sum(item['bytes'] for item in entries if 'bytes' in item),
                records_with_bytes=sum('bytes' in item for item in entries),
                listed_file_count=sum(len(item['files']) for item in entries if 'files' in item),
                records_with_file_lists=sum('files' in item for item in entries),
                canonical_metadata_bytes=len(canonical),
                canonical_metadata_sha256=hashlib.sha256(canonical).hexdigest(),
                canonicalization="UTF-8 JSON; ensure_ascii=False; sort_keys=True; separators=(',',':'); allow_nan=False",
                detail_scope='Complete original entries remain in runner status.json and followup-journal.json; recorded_bytes sums only explicit bytes fields; listed_file_count counts only explicit files lists')
        return result

    # Every complete compact record is preserved in a bounded volume.
    # This changes publication only, never a scientific command or value.
    lines=[f'# 公开Actions实际运行 {self.run_id}/{self.attempt}', '',
        f'状态记录时间：{utc()}。本记录由分卷控制器在真实公开Actions生成。', '',
        f'- 运行：[GitHub Actions {self.run_id}]({self.run_url})。',
        f'- 请求：`{self.request["request_id"]}`；请求文件SHA256 `{self.request_sha}`。',
        f'- 初始执行源码提交：`{self.source_commit}`；控制器实际加载SHA256 `{self.controller_sha}`。',
        f'- 当前阶段：`{status.get("stage","not_reported")}`；阶段状态：`{status.get("state","not_reported")}`。',
        f'- 实际子进程退出码：`{exit_code if exit_code is not None else "尚未退出"}`。', '',
        '每项实际输入、完整命令、源码与输出SHA及紧凑数值完整保存在下列分卷。所有科学数组、逐点/逐胞报告和完整日志只留runner；输入重建不重复宣告旧科学结论。', '',
        '## 已实际返回的阶段与分卷', '']
    completed=status.get('completed',[])
    fields=('name','stage','state','returncode','seconds','scope','input_sha256',
            'bundle_sha256','report_sha256','metrics','outputs','output_files',
            'input_files','historical_output_sha256','same_as_historical',
            'output_bundle','output_report','parent_sha256','output_bundle_sha256',
            'historical_bundle_sha256','historical_bytes_match','Phi','max_gram',
            'weighted_sse','raw_sse','product','final_known_point_safety_pass',
            'final_damping','status','source_commit','source_sha256','command',
            'cleanup_generated','step_id','summary_errors','missing_outputs','setup_error')
    records=[]
    for number,record in enumerate(completed,1):
        compact={key:record[key] for key in fields if key in record}
        if 'cleanup_generated' in compact:
            compact['cleanup_generated']=public_cleanup_metadata(compact['cleanup_generated'])
        if 'command' in compact and 'input_files' in compact:
            compact['input_files']=[{key:value for key,value in item.items() if key!='command'} for item in compact['input_files']]
        body='\n'.join([f'## {number}. {record.get("name",record.get("stage","returned stage"))}', '',
            '```json',json.dumps(compact,ensure_ascii=False,indent=2),'```',''])
        if len(body.encode())>=58000:
            raise RuntimeError('One compact record exceeds its declared metadata bound; raw arrays do not belong in summaries')
        records.append((number,record,body))
    groups=[];current=[];size=0
    for entry in records:
        length=len(entry[2].encode())
        if current and size+length>58000:
            groups.append(current);current=[];size=0
        current.append(entry);size+=length
    if current:groups.append(current)
    self.rendered_volumes={}
    for number,group in enumerate(groups,1):
        relative=self.note[:-3]+f'-part-{number:03d}.md'
        title=f'# 公开Actions {self.run_id}/{self.attempt}：实际阶段 {group[0][0]}–{group[-1][0]}'
        header='\n'.join([title,'',f'[运行]({self.run_url})；[总索引]({Path(self.note).name})。', '',
            '本卷完整保留这些实际阶段的紧凑输入/源码/参数/输出身份，不存科学数组或逐点报告。',''])
        body=header+'\n'+''.join(item[2]+'\n' for item in group)
        if len(body.encode())>=60000:
            raise RuntimeError('A compact volume exceeded its explicit byte bound')
        self.rendered_volumes[relative]=body
        lines.append(f'- [第{number}卷：阶段{group[0][0]}–{group[-1][0]}]({Path(relative).name})。')
    if not completed:lines.append('尚无已返回的科学阶段。')
    else:
        lines += ['', '| 阶段 | 实际状态 | 退出码 |', '|---|---|---|']
        for number,record,body in records:
            name=str(record.get('name',record.get('stage','returned stage'))).replace('|','/')
            lines.append(f'| {number}. {name} | {record.get("state",record.get("status","returned"))} | {record.get("returncode","未返")} |')
    failure=status.get('failed')
    if failure:
        lines += ['', '## 实际失败或未完整返回', '',
            '已在阶段卷记录的失败不重复复制；未付范围仍保持，不冒称成功。']
        if not any(record.get('name')==failure.get('name') and record.get('source_sha256')==failure.get('source_sha256') for record in completed):
            compact={key:failure[key] for key in fields if key in failure}
            if 'cleanup_generated' in compact:
                compact['cleanup_generated']=public_cleanup_metadata(compact['cleanup_generated'])
            lines += ['','```json',json.dumps(compact,ensure_ascii=False,indent=2),'```']
    if status.get('error'):
        lines += ['', '实际编排错误：`'+str(status['error']).replace('`','\\`')+'`。']
    lines += ['', '## 完整可复现请求', '', '```json',json.dumps(self.request,ensure_ascii=False,indent=2),'```','',
        '科学完成标准仍是本题README的全域度量、全t几何和固定参数实际精化；单步或本job退出不构成研究完成。','']
    result='\n'.join(lines)
    if len(result.encode())>=95000:
        raise RuntimeError('The compact volume index exceeded its Markdown bound')
    return result


def publish(TOPIC, event, json, self, status, exit_code, force):
    snapshot=json.dumps({'completed':status.get('completed',[]),
        'state':status.get('state'),'exit_code':exit_code},sort_keys=True)
    if snapshot==self.last_snapshot and not force:
        return
    self.sync()
    note=self.repo/self.note
    note.write_text(self.render(status,exit_code))
    for relative,contents in self.rendered_volumes.items():
        (self.repo/relative).write_text(contents)
    handoff=self.repo/TOPIC/'HANDOFF.md'
    self.write_parallel_handoff(status,exit_code)
    topic_bytes=sum(path.stat().st_size for path in (self.repo/TOPIC).rglob('*') if path.is_file())
    if topic_bytes>200000000:
        raise RuntimeError('The topic exceeds the explicit 200 MB repository bound; preserve provenance and retire reproducible old raw before publication')
    self.git('diff','--check',capture=False)
    self.git('add',self.note,*self.rendered_volumes,str(handoff.relative_to(self.repo)),capture=False)
    if self.git('diff','--cached','--quiet',check=False).returncode==0:
        self.last_snapshot=snapshot
        return
    count=len(status.get('completed',[]))
    self.git('commit','-m',f'Record public Actions {self.run_id} actual stage {count}',capture=False)
    helper='!f() { if test "$1" = get; then printf "%s\\n" "username=x-access-token" "password=$GITHUB_TOKEN"; fi; }; f'
    while True:
        pushed=self.git('-c','credential.helper=','-c','credential.helper='+helper,
                        'push','origin','main',check=False)
        print(pushed.stdout+pushed.stderr,flush=True)
        if pushed.returncode==0:
            break
        if not any(word in pushed.stderr for word in ('fetch first','non-fast-forward','cannot lock ref')):
            raise RuntimeError('Terminal push failed without a non-fast-forward reason')
        self.sync()
        self.write_parallel_handoff(status,exit_code)
        self.git('add',str(handoff.relative_to(self.repo)),capture=False)
        self.git('commit','--amend','--no-edit',capture=False)
    self.last_snapshot=snapshot
    event('compact_conclusion_published',run_id=self.run_id,returned_stages=count,
          commit=self.git('rev-parse','HEAD').stdout.strip())


def main(HISTORICAL, Path, Publisher, RULES, TOPIC, __doc__, argparse, digest, event, importlib, json, os, signal, subprocess, sys, time):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo',type=Path,required=True)
    p.add_argument('--work',type=Path,required=True)
    p.add_argument('--request',type=Path,required=True)
    args=p.parse_args()
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY')!='Rogerhu12/math-research-public':
        raise RuntimeError('Scientific execution is restricted to the authorized public Actions repository')
    began=time.monotonic()
    repo=args.repo.resolve();work=args.work.resolve();work.mkdir(parents=True,exist_ok=True)
    request=json.loads(args.request.read_text())
    if work==repo or repo in work.parents:
        raise ValueError('All reproducible computation outputs must stay outside the Git checkout')
    source_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=repo,text=True).strip()
    subprocess.run(['git','switch','-C','main',source_commit],cwd=repo,check=True)
    for key,value in [('gc.auto','0'),('gc.autoPackLimit','0'),('maintenance.auto','false'),
                      ('user.name','visible-larger research Actions'),('user.email','actions@users.noreply.github.com')]:
        subprocess.run(['git','config',key,value],cwd=repo,check=True)
    publisher=Publisher(repo,source_commit,request,args.request)
    publisher.sync()
    source=work/'source'
    subprocess.run(['git','worktree','add','--no-checkout','--detach',str(source),source_commit],cwd=repo,check=True)
    subprocess.run(['git','sparse-checkout','set','--cone',TOPIC],cwd=source,check=True)
    subprocess.run(['git','reset','--hard',source_commit],cwd=source,check=True)
    subprocess.run(['git','fetch','--filter=blob:none','--depth=1','origin',HISTORICAL],cwd=repo,check=True)
    followups=None
    if request.get('followup_file'):
        followup_path=source/TOPIC/'scripts/resume_20261126/public_actions_followups_compact_metadata.py'
        spec=importlib.util.spec_from_file_location('pinned_public_actions_followups',followup_path)
        followups=importlib.util.module_from_spec(spec);sys.modules[spec.name]=followups
        spec.loader.exec_module(followups)
    for name,expected in request['rules_sha256'].items():
        if name not in RULES or digest(source/name)!=expected:
            raise RuntimeError('The pinned source rule bytes differ from the request actually read by the research agent')
    recipe=source/request['recipe']
    if source not in recipe.resolve().parents:
        raise ValueError('Recipe must be in the pinned source repository')
    runwork=work/'research';runwork.mkdir()
    command=[sys.executable,'-u',str(recipe),'--repo',str(source),'--work',str(runwork),
             '--stop-after',request['stop_after']]
    environment={key:value for key,value in os.environ.items()
                 if key not in ('GITHUB_TOKEN','GH_TOKEN','TASK_GITHUB_TOKEN')}
    environment.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',
                       NUMEXPR_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1',PYTHONUNBUFFERED='1')
    status=dict(stage='recipe_start',state='running',completed=[])
    publisher.publish(status)
    log=work/'complete-research.log'
    with log.open('w') as output:
        child=subprocess.Popen(command,cwd=source,env=environment,stdout=output,
                               stderr=subprocess.STDOUT,start_new_session=True)
        try:
            while True:
                path=runwork/'status.json'
                if path.exists():
                    try:
                        status=json.loads(path.read_text())
                    except json.JSONDecodeError:
                        pass
                code=child.poll()
                publisher.publish(status,code)
                if code is not None:
                    break
                if time.monotonic()-publisher.last_pull>=3000:
                    publisher.publish(status,force=True)
                time.sleep(10)
        except BaseException:
            if child.poll() is None:
                os.killpg(child.pid,signal.SIGINT)
                try:
                    child.wait(timeout=30)
                except subprocess.TimeoutExpired:
                    os.killpg(child.pid,signal.SIGTERM);child.wait(timeout=30)
            raise
    event('public_scientific_recipe_returned',exit_code=code,log_sha256=digest(log),
          status_sha256=digest(runwork/'status.json') if (runwork/'status.json').exists() else None)
    if code:
        # Authentication variables were excluded from the scientific child.
        print(''.join(log.read_text(errors='replace').splitlines(keepends=True)[-70:]),flush=True)
        failed_log=status.get('failed',{}).get('log')
        if failed_log and Path(failed_log).is_file():
            content=Path(failed_log).read_text(errors='replace')
            event('failed_scientific_log_excerpt',path=failed_log,sha256=digest(failed_log),
                  complete=len(content.encode())<=64000)
            print(content if len(content.encode())<=64000 else content[-32000:],flush=True)
        raise SystemExit(code)
    if followups is not None:
        followups.run_followups(repo,work,runwork,publisher,status,request,began)


def public_actions_controller_parallel03_render(Path, json, utc, self, status, exit_code):
    # Every complete compact record is preserved in a bounded volume.
    # This changes publication only, never a scientific command or value.
    lines=[f'# 公开Actions实际运行 {self.run_id}/{self.attempt}', '',
        f'状态记录时间：{utc()}。本记录由分卷控制器在真实公开Actions生成。', '',
        f'- 运行：[GitHub Actions {self.run_id}]({self.run_url})。',
        f'- 请求：`{self.request["request_id"]}`；请求文件SHA256 `{self.request_sha}`。',
        f'- 初始执行源码提交：`{self.source_commit}`；控制器实际加载SHA256 `{self.controller_sha}`。',
        f'- 当前阶段：`{status.get("stage","not_reported")}`；阶段状态：`{status.get("state","not_reported")}`。',
        f'- 实际子进程退出码：`{exit_code if exit_code is not None else "尚未退出"}`。', '',
        '每项实际输入、完整命令、源码与输出SHA及紧凑数值完整保存在下列分卷。所有科学数组、逐点/逐胞报告和完整日志只留runner；输入重建不重复宣告旧科学结论。', '',
        '## 已实际返回的阶段与分卷', '']
    completed=status.get('completed',[])
    fields=('name','stage','state','returncode','seconds','scope','input_sha256',
            'bundle_sha256','report_sha256','metrics','outputs','output_files',
            'input_files','historical_output_sha256','same_as_historical',
            'output_bundle','output_report','parent_sha256','output_bundle_sha256',
            'historical_bundle_sha256','historical_bytes_match','Phi','max_gram',
            'weighted_sse','raw_sse','product','final_known_point_safety_pass',
            'final_damping','status','source_commit','source_sha256','command',
            'cleanup_generated','step_id','summary_errors','missing_outputs','setup_error')
    records=[]
    for number,record in enumerate(completed,1):
        compact={key:record[key] for key in fields if key in record}
        if 'command' in compact and 'input_files' in compact:
            compact['input_files']=[{key:value for key,value in item.items() if key!='command'} for item in compact['input_files']]
        body='\n'.join([f'## {number}. {record.get("name",record.get("stage","returned stage"))}', '',
            '```json',json.dumps(compact,ensure_ascii=False,indent=2),'```',''])
        if len(body.encode())>=58000:
            raise RuntimeError('One compact record exceeds its declared metadata bound; raw arrays do not belong in summaries')
        records.append((number,record,body))
    groups=[];current=[];size=0
    for entry in records:
        length=len(entry[2].encode())
        if current and size+length>58000:
            groups.append(current);current=[];size=0
        current.append(entry);size+=length
    if current:groups.append(current)
    self.rendered_volumes={}
    for number,group in enumerate(groups,1):
        relative=self.note[:-3]+f'-part-{number:03d}.md'
        title=f'# 公开Actions {self.run_id}/{self.attempt}：实际阶段 {group[0][0]}–{group[-1][0]}'
        header='\n'.join([title,'',f'[运行]({self.run_url})；[总索引]({Path(self.note).name})。', '',
            '本卷完整保留这些实际阶段的紧凑输入/源码/参数/输出身份，不存科学数组或逐点报告。',''])
        body=header+'\n'+''.join(item[2]+'\n' for item in group)
        if len(body.encode())>=60000:
            raise RuntimeError('A compact volume exceeded its explicit byte bound')
        self.rendered_volumes[relative]=body
        lines.append(f'- [第{number}卷：阶段{group[0][0]}–{group[-1][0]}]({Path(relative).name})。')
    if not completed:lines.append('尚无已返回的科学阶段。')
    else:
        lines += ['', '| 阶段 | 实际状态 | 退出码 |', '|---|---|---|']
        for number,record,body in records:
            name=str(record.get('name',record.get('stage','returned stage'))).replace('|','/')
            lines.append(f'| {number}. {name} | {record.get("state",record.get("status","returned"))} | {record.get("returncode","未返")} |')
    failure=status.get('failed')
    if failure:
        lines += ['', '## 实际失败或未完整返回', '',
            '已在阶段卷记录的失败不重复复制；未付范围仍保持，不冒称成功。']
        if not any(record.get('name')==failure.get('name') and record.get('source_sha256')==failure.get('source_sha256') for record in completed):
            compact={key:failure[key] for key in fields if key in failure}
            lines += ['','```json',json.dumps(compact,ensure_ascii=False,indent=2),'```']
    if status.get('error'):
        lines += ['', '实际编排错误：`'+str(status['error']).replace('`','\\`')+'`。']
    lines += ['', '## 完整可复现请求', '', '```json',json.dumps(self.request,ensure_ascii=False,indent=2),'```','',
        '科学完成标准仍是本题README的全域度量、全t几何和固定参数实际精化；单步或本job退出不构成研究完成。','']
    result='\n'.join(lines)
    if len(result.encode())>=95000:
        raise RuntimeError('The compact volume index exceeded its Markdown bound')
    return result


def public_actions_controller_parallel03_main(HISTORICAL, Path, Publisher, RULES, TOPIC, __doc__, argparse, digest, event, importlib, json, os, signal, subprocess, sys, time):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo',type=Path,required=True)
    p.add_argument('--work',type=Path,required=True)
    p.add_argument('--request',type=Path,required=True)
    args=p.parse_args()
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY')!='Rogerhu12/math-research-public':
        raise RuntimeError('Scientific execution is restricted to the authorized public Actions repository')
    began=time.monotonic()
    repo=args.repo.resolve();work=args.work.resolve();work.mkdir(parents=True,exist_ok=True)
    request=json.loads(args.request.read_text())
    if work==repo or repo in work.parents:
        raise ValueError('All reproducible computation outputs must stay outside the Git checkout')
    source_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=repo,text=True).strip()
    subprocess.run(['git','switch','-C','main',source_commit],cwd=repo,check=True)
    for key,value in [('gc.auto','0'),('gc.autoPackLimit','0'),('maintenance.auto','false'),
                      ('user.name','visible-larger research Actions'),('user.email','actions@users.noreply.github.com')]:
        subprocess.run(['git','config',key,value],cwd=repo,check=True)
    publisher=Publisher(repo,source_commit,request,args.request)
    publisher.sync()
    source=work/'source'
    subprocess.run(['git','worktree','add','--no-checkout','--detach',str(source),source_commit],cwd=repo,check=True)
    subprocess.run(['git','sparse-checkout','set','--cone',TOPIC],cwd=source,check=True)
    subprocess.run(['git','reset','--hard',source_commit],cwd=source,check=True)
    subprocess.run(['git','fetch','--filter=blob:none','--depth=1','origin',HISTORICAL],cwd=repo,check=True)
    followups=None
    if request.get('followup_file'):
        followup_path=source/TOPIC/'scripts/resume_20261120/public_actions_followups.py'
        spec=importlib.util.spec_from_file_location('pinned_public_actions_followups',followup_path)
        followups=importlib.util.module_from_spec(spec);sys.modules[spec.name]=followups
        spec.loader.exec_module(followups)
    for name,expected in request['rules_sha256'].items():
        if name not in RULES or digest(source/name)!=expected:
            raise RuntimeError('The pinned source rule bytes differ from the request actually read by the research agent')
    recipe=source/request['recipe']
    if source not in recipe.resolve().parents:
        raise ValueError('Recipe must be in the pinned source repository')
    runwork=work/'research';runwork.mkdir()
    command=[sys.executable,'-u',str(recipe),'--repo',str(source),'--work',str(runwork),
             '--stop-after',request['stop_after']]
    environment={key:value for key,value in os.environ.items()
                 if key not in ('GITHUB_TOKEN','GH_TOKEN','TASK_GITHUB_TOKEN')}
    environment.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',
                       NUMEXPR_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1',PYTHONUNBUFFERED='1')
    status=dict(stage='recipe_start',state='running',completed=[])
    publisher.publish(status)
    log=work/'complete-research.log'
    with log.open('w') as output:
        child=subprocess.Popen(command,cwd=source,env=environment,stdout=output,
                               stderr=subprocess.STDOUT,start_new_session=True)
        try:
            while True:
                path=runwork/'status.json'
                if path.exists():
                    try:
                        status=json.loads(path.read_text())
                    except json.JSONDecodeError:
                        pass
                code=child.poll()
                publisher.publish(status,code)
                if code is not None:
                    break
                if time.monotonic()-publisher.last_pull>=3000:
                    publisher.publish(status,force=True)
                time.sleep(10)
        except BaseException:
            if child.poll() is None:
                os.killpg(child.pid,signal.SIGINT)
                try:
                    child.wait(timeout=30)
                except subprocess.TimeoutExpired:
                    os.killpg(child.pid,signal.SIGTERM);child.wait(timeout=30)
            raise
    event('public_scientific_recipe_returned',exit_code=code,log_sha256=digest(log),
          status_sha256=digest(runwork/'status.json') if (runwork/'status.json').exists() else None)
    if code:
        # Authentication variables were excluded from the scientific child.
        print(''.join(log.read_text(errors='replace').splitlines(keepends=True)[-70:]),flush=True)
        failed_log=status.get('failed',{}).get('log')
        if failed_log and Path(failed_log).is_file():
            content=Path(failed_log).read_text(errors='replace')
            event('failed_scientific_log_excerpt',path=failed_log,sha256=digest(failed_log),
                  complete=len(content.encode())<=64000)
            print(content if len(content.encode())<=64000 else content[-32000:],flush=True)
        raise SystemExit(code)
    if followups is not None:
        followups.run_followups(repo,work,runwork,publisher,status,request,began)


def derive_fixed_fejer_N4096_complete_upper_main(Path, SPEC, __doc__, __file__, argparse, checked_bytes, digest, json, transform):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo',type=Path,required=True)
    p.add_argument('--output-dir',type=Path,required=True)
    p.add_argument('--verify-existing',action='store_true')
    args=p.parse_args()
    repo=args.repo.resolve()
    destination=args.output_dir.resolve()
    if destination==repo or repo in destination.parents:
        raise ValueError('Use a scratch destination, without editing repository sources or refs')
    if not args.verify_existing:
        destination.mkdir(parents=True,exist_ok=True)
    records=[]
    for item in SPEC:
        original=checked_bytes(repo/item['parent']['path'],item['parent'])
        produced=transform(original,item['hunks'])
        record=item['output']
        if len(produced)!=record['bytes'] or digest(produced)!=record['sha256']:
            raise ValueError('The complete reproduced source differs: '+record['name'])
        if transform(produced,item['hunks'],reverse=True)!=original:
            raise ValueError('Complete reverse reconstruction differs: '+record['name'])
        output=destination/record['name']
        if args.verify_existing or output.exists():
            checked_bytes(output,record)
        else:
            output.write_bytes(produced)
            checked_bytes(output,record)
        records.append(dict(name=record['name'],bytes=record['bytes'],sha256=record['sha256'],
            original_complete_source_sha256=item['parent']['sha256'],
            forward_and_inverse_complete_source_bytes_checked=True))
    print(json.dumps(dict(schema='complete-fixed-fejer-N4096-source-reproduction-v1',
        source_sha256=digest(Path(__file__).read_bytes()),complete_sources=records,
        generated_modules_imported=False,scientific_execution_performed=False,
        repository_refs_modified=False),sort_keys=True,allow_nan=False))


def derive_fixed_fejer_J1845_complete_upper_main(Path, SHARED, SPEC, __doc__, __file__, argparse, checked_bytes, digest, json, transform):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo',type=Path,required=True)
    p.add_argument('--output-dir',type=Path,required=True)
    p.add_argument('--verify-existing',action='store_true')
    args=p.parse_args()
    repo=args.repo.resolve()
    destination=args.output_dir.resolve()
    if destination==repo or repo in destination.parents:
        raise ValueError('Use a scratch destination, without editing repository sources or refs')
    if not args.verify_existing:
        destination.mkdir(parents=True,exist_ok=True)
    for record in SHARED:
        checked_bytes(repo/record['path'],record)
    records=[]
    for item in SPEC:
        original=checked_bytes(repo/item['parent']['path'],item['parent'])
        produced=transform(original,item['hunks'])
        record=item['output']
        if len(produced)!=record['bytes'] or digest(produced)!=record['sha256']:
            raise ValueError('The complete reproduced source differs: '+record['name'])
        if transform(produced,item['hunks'],reverse=True)!=original:
            raise ValueError('Complete reverse reconstruction differs: '+record['name'])
        output=destination/record['name']
        if args.verify_existing or output.exists():
            checked_bytes(output,record)
        else:
            output.write_bytes(produced)
            checked_bytes(output,record)
        records.append(dict(name=record['name'],bytes=record['bytes'],sha256=record['sha256'],
            original_complete_source_sha256=item['parent']['sha256'],
            forward_and_inverse_complete_source_bytes_checked=True))
    print(json.dumps(dict(schema='complete-fixed-fejer-J1845-source-reproduction-v1',
        source_sha256=digest(Path(__file__).read_bytes()),complete_sources=records,
        generated_modules_imported=False,scientific_execution_performed=False,
        repository_refs_modified=False),sort_keys=True,allow_nan=False))
