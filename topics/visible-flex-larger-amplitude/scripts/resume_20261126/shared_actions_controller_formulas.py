"""Shared action controller routines, with original caller dependencies passed explicitly."""


def utc(datetime):
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')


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
    progress=status.get('active_progress_observation')
    if progress is not None:
        rendered=json.dumps(progress,ensure_ascii=False,indent=2,allow_nan=False)
        if len(rendered.encode('utf-8'))>=16000:
            raise RuntimeError('Optional complete progress metadata exceeded its bound')
        lines += ['', '## 进行中的实际只读进度', '',
            '以下只是尚未自然返回的同一子进程的有界标量记录；不计作已返回步骤或完整科学证书。', '',
            '```json',rendered,'```']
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


def public_actions_controller_parallel27_geometry_locations_render(Path, hashlib, json, utc, self, status, exit_code):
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
    progress=status.get('active_progress_observation')
    if progress is not None:
        rendered=json.dumps(progress,ensure_ascii=False,indent=2,allow_nan=False)
        if len(rendered.encode('utf-8'))>=32768:
            raise RuntimeError('Optional complete progress metadata exceeded its bound')
        lines += ['', '## 进行中的实际只读进度', '',
            '以下只是尚未自然返回的同一子进程的有界标量记录；不计作已返回步骤或完整科学证书。', '',
            '```json',rendered,'```']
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
