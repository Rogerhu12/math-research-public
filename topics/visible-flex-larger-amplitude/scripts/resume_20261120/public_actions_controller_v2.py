#!/usr/bin/env python3
"""Run the declared research recipe in public Actions and publish compact facts.

Scientific arrays and complete logs stay in RUNNER_TEMP.  The executable source
tree is a detached partial worktree, so publication pulls cannot change a live
scientific module.  No token is written to a file or to a command argument.
"""
from pathlib import Path as _routine_path_v4
import importlib.util as _routine_loader_v4
_routine_spec_v4 = _routine_loader_v4.spec_from_file_location("_resume_20261120_material_formulas", _routine_path_v4(__file__).with_name("shared_actions_routines.py"))
_routine_formulas_v4 = _routine_loader_v4.module_from_spec(_routine_spec_v4)
_routine_spec_v4.loader.exec_module(_routine_formulas_v4)
import argparse
import datetime
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import time

TOPIC='topics/visible-flex-larger-amplitude'
RULES=['README.md',TOPIC+'/README.md']
HISTORICAL='60321451c058c6a51da58c37ae5ec6f2d1145f74'


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')


def event(kind,**kwargs):
    print(json.dumps(dict(event=kind,**kwargs),ensure_ascii=False),flush=True)


class Publisher:
    def __init__(self,repo,source_commit,request,request_path):
        self.repo=repo
        self.source_commit=source_commit
        self.controller_sha=digest(__file__)
        self.request=request
        self.request_sha=digest(request_path)
        self.rule_commit=request['rules_read_commit']
        self.run_id=os.environ['GITHUB_RUN_ID']
        self.attempt=os.environ.get('GITHUB_RUN_ATTEMPT','1')
        self.run_url=f'https://github.com/Rogerhu12/math-research-public/actions/runs/{self.run_id}'
        self.note=f'{TOPIC}/notes/2026-11-20-public-actions-{self.run_id}-{self.attempt}.md'
        self.last_pull=0.
        self.last_snapshot=None

    def git(self,*args,capture=True,check=True):
        return subprocess.run(['git',*args],cwd=self.repo,check=check,
            text=True,stdout=subprocess.PIPE if capture else None,
            stderr=subprocess.PIPE if capture else None)

    def sync(self):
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

    def render(self,status,exit_code):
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

    def publish(self,status,exit_code=None,force=False):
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
        text=handoff.read_text()
        marker='\n## 当前公开Actions执行\n'
        if marker in text:
            text=text[:text.index(marker)]
        text+=marker+'\n'+f'run [{self.run_id}/{self.attempt}]({self.run_url})，源码`{self.source_commit}`；[实际紧凑记录](notes/{note.name})。当前`{status.get("stage","not_reported")}`/{status.get("state","not_reported")}，返回阶段{len(status.get("completed",[]))}；退出码{exit_code if exit_code is not None else "未返"}。\n\n'
        text+=f'Actions规则核查：{utc()}，真实pull至`{self.rule_commit}`，双README相对已读无变化。\n'
        if len(text.encode())>=10000:
            raise RuntimeError('HANDOFF must be condensed before appending the actual Actions status')
        handoff.write_text(text)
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
            text=handoff.read_text()
            text=re.sub(r'Actions规则核查：[^\n]*',
                f'Actions规则核查：{utc()}，真实pull至`{self.rule_commit}`，双README相对已读无变化。',text)
            handoff.write_text(text)
            self.git('add',str(handoff.relative_to(self.repo)),capture=False)
            self.git('commit','--amend','--no-edit',capture=False)
        self.last_snapshot=snapshot
        event('compact_conclusion_published',run_id=self.run_id,returned_stages=count,
              commit=self.git('rev-parse','HEAD').stdout.strip())


def main():
    return _routine_formulas_v4.main(HISTORICAL, Path, Publisher, RULES, TOPIC, __doc__, argparse, digest, event, importlib, json, os, signal, subprocess, sys, time)


if __name__=='__main__':
    main()
