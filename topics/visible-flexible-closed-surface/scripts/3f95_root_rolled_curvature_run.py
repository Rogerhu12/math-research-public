"""Actual reconstruction and complete spacetime curvature continuation.
Private git output is captured. Only small summaries, hashes and source IDs
are committed; generated arrays and full certificates stay on the runner.
"""
import argparse
from collections import deque
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import threading
import time
import numpy as np

TOPIC='topics/visible-flexible-closed-surface'
RULES=('99c5ad8d06e939e6cfbbab1afdeffa5463f15f18','0fcd0958b4c11d310601a8add083087d6c038b90','1cc6a1851bf7dc98cfdcee3302d48cf82e6a1c4a')
CANON=('8f1922a2cd9526e599822677a83f1127a10264f355a454e85ec058b9da371e42','9f09643cfa49631c23047149661c6581c37d0348bf437d43de031588aeb78d64')
PUBLIC_HELPER='!f() { printf "username=x-access-token\\npassword=%s\\n" "$PUBLIC_WRITE_TOKEN"; }; f'
PRIVATE_HELPER='!f() { printf "username=x-access-token\\npassword=%s\\n" "$MR_TOKEN"; }; f'

def emit(stage,**kw):print(json.dumps(dict(stage=stage,**kw)),flush=True)
def digest(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()

class Run:
    def __init__(self,source,directory):
        self.source,self.directory=source.resolve(),directory.resolve()
        self.directory.mkdir(parents=True,exist_ok=True)
        self.pub,self.priv=self.directory/'public-rules',self.directory/'private-rules'
        self.lock,self.stop=threading.RLock(),threading.Event()
        self.child,self.failure,self.sequence=None,None,0
        self.run_id=os.environ['GITHUB_RUN_ID'];self.python=sys.executable

    def git(self,repo,*args,check=True):
        private=repo==self.priv
        helper=PRIVATE_HELPER if private else PUBLIC_HELPER
        p=subprocess.run(['git','-C',str(repo),'-c','credential.helper='+helper,
                          '-c','merge.stat=false',*args],text=True,capture_output=True,
                         env=dict(os.environ,GIT_TERMINAL_PROMPT='0'))
        if check and p.returncode:
            raise RuntimeError(('private' if private else 'public')+' git '+args[0]+' failed '+str(p.returncode))
        return p

    def clone(self,repo,remote):
        private=repo==self.priv;helper=PRIVATE_HELPER if private else PUBLIC_HELPER
        p=subprocess.run(['git','-c','credential.helper='+helper,'clone','--quiet',
                          '--filter=tree:0','--depth=1','--single-branch','--branch','main',
                          '--no-checkout',remote,str(repo)],text=True,capture_output=True,
                         env=dict(os.environ,GIT_TERMINAL_PROMPT='0'))
        if p.returncode:raise RuntimeError(('private' if private else 'public')+' partial clone failed')
        self.git(repo,'sparse-checkout','init','--cone','--sparse-index')
        self.git(repo,'sparse-checkout','set',*([] if private else [TOPIC+'/ci-queue']))
        self.git(repo,'checkout','--quiet','main')
        if not private:
            self.git(repo,'config','user.name','AI-assisted visible-flex research')
            self.git(repo,'config','user.email','assistant@users.noreply.github.com')

    def identities(self):
        got=[self.git(self.pub,'rev-parse','origin/main:README.md').stdout.strip(),
             self.git(self.pub,'rev-parse','origin/main:'+TOPIC+'/README.md').stdout.strip(),
             self.git(self.priv,'rev-parse','origin/main:README.md').stdout.strip()]
        pub=self.git(self.pub,'rev-parse','origin/main').stdout.strip()
        priv=self.git(self.priv,'rev-parse','origin/main').stdout.strip()
        if tuple(got)!=RULES:
            for before,after in zip(RULES[:2],got[:2],strict=True):
                if before!=after:print(self.git(self.pub,'diff',before,after).stdout,flush=True)
            emit('changed-author-rules-stop-own-child',public=pub,private=priv,readme_blobs=got)
            raise RuntimeError('author rules changed; current numerical child paused')
        return pub,priv,got

    def handoff(self):
        pub,priv,got=self.identities();now=datetime.datetime.now(datetime.timezone.utc)
        line=('最新规则核对：'+now.strftime('%Y-%m-%d %H:%M UTC')+'，公开runner实际公pull/rebase '+pub+
              '；私成功pull '+priv+'。三README blob无差异；run'+self.run_id+'，私仓输出已捕获。')
        path=self.pub/TOPIC/'HANDOFF.md';original=path.read_text()
        if '最新规则核对：' not in original:raise RuntimeError('handoff rule marker absent')
        text=re.sub(r'最新规则核对：[^\n]*',line,original)
        text=re.sub(r'下一≤[0-9:]+ UTC','下一≤'+(now+datetime.timedelta(minutes=55)).strftime('%H:%M')+' UTC',text)
        if len(text.encode())>=10000:raise RuntimeError('handoff requires actual compaction')
        path.write_text(text)
        emit('actual-literal-dual-pull-read',utc=now.isoformat(),public=pub,private=priv,
             readme_blobs=got,private_output='captured')
        return TOPIC+'/HANDOFF.md'

    def pull_public(self):
        """Rebase own bounded notes; only our rule line is regenerated on conflict."""
        failures=0
        while True:
            p=self.git(self.pub,'pull','--quiet','--rebase','origin','main',check=False)
            if p.returncode==0:
                self.identities()
                return
            while True:
                conflicts=self.git(self.pub,'diff','--name-only','--diff-filter=U',
                                   check=False).stdout.splitlines()
                if not conflicts:
                    break
                if conflicts != [TOPIC+'/HANDOFF.md']:
                    emit('public-rebase-other-conflict',paths=conflicts)
                    raise RuntimeError('public scientific text conflict requires exact resolution')
                # During rebase, stage 2 is current main; all scientific changes
                # there survive. This runner edits only the latest rule record.
                target=self.pub/TOPIC/'HANDOFF.md'
                target.write_text(self.git(self.pub,'show',':2:'+TOPIC+'/HANDOFF.md').stdout)
                self.handoff()
                self.git(self.pub,'add','--sparse','--',TOPIC+'/HANDOFF.md')
                q=self.git(self.pub,'-c','core.editor=true','rebase','--continue',check=False)
                if q.returncode==0:
                    self.identities()
                    emit('actual-public-rebase-rule-conflict-resolved',
                         preserved='current main scientific content',force=False)
                    return
                p=q
            failures+=1
            emit('public-pull-retry',attempt=failures,status=p.returncode,
                 diagnostic=p.stderr.splitlines()[-1][:300] if p.stderr else '')
            time.sleep(min(2*failures,10))

    def commit(self,paths,message):
        self.git(self.pub,'add','--sparse','--',*paths)
        if self.git(self.pub,'diff','--cached','--quiet',check=False).returncode==0:return
        self.git(self.pub,'commit','--quiet','-m',message)
        while True:
            p=self.git(self.pub,'push','--quiet','origin','HEAD:main',check=False)
            if p.returncode==0:
                emit('actual-small-result-pushed',commit=self.git(self.pub,'rev-parse','HEAD').stdout.strip());return
            self.pull_public()
            rule_path=self.handoff()
            self.git(self.pub,'add','--sparse','--',rule_path)
            self.git(self.pub,'commit','--amend','--no-edit','--quiet')

    def refresh(self):
        with self.lock:
            self.pull_public()
            self.git(self.priv,'pull','--quiet','--rebase','origin','main')
            self.commit([self.handoff()],'Record literal dual rule pulls for the actual curvature run')

    def watch(self):
        while not self.stop.wait(40*60):
            try:self.refresh()
            except Exception as error:
                self.failure=str(error);emit('rule-refresh-stopping-own-child',error=self.failure)
                if self.child is not None and self.child.poll() is None:os.killpg(self.child.pid,signal.SIGTERM)
                return

    def publish(self,title,summary):
        with self.lock:
            self.sequence+=1
            name='notes/2026-12-01-3f95-curvature-run-'+self.run_id+'-'+str(self.sequence).zfill(3)+'.md'
            text='# '+title+'\n\nActual run '+self.run_id+', frozen source '+os.environ['GITHUB_SHA']+'.\n\n'
            text+='Finite numerical observations do not certify a continuous domain.\n\n'
            text+=chr(96)*3+'json\n'+json.dumps(summary,indent=2,ensure_ascii=False)+'\n'+chr(96)*3+'\n'
            if len(text.encode())>45000:raise RuntimeError('summary unexpectedly large; raw data not committed')
            path=self.pub/TOPIC/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_text(text)
            self.commit([TOPIC+'/'+name],title)

    def execute(self,label,argv,report=True):
        if self.failure:raise RuntimeError(self.failure)
        emit('begin-actual-scientific-command',name=label,arguments=argv)
        logfile=self.directory/(label+'.log');selected,tail=[],deque(maxlen=12)
        last_linear=None
        p=subprocess.Popen(argv,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,
                           bufsize=1,start_new_session=True);self.child=p
        with logfile.open('w') as log:
            for line in p.stdout:
                print(line,end='',flush=True);log.write(line);log.flush();tail.append(line.strip())
                try:row=json.loads(line)
                except (json.JSONDecodeError,ValueError):row=None
                if isinstance(row,dict):
                    stage=row.get('stage','')
                    if stage=='actual-streamed-complete-material-direction':last_linear=row
                    if stage in ('accepted-complete-rolled-spacetime-step','complete-rolled-spacetime-terminal',
                                 'independent-complete-rolled-spacetime-field','actual-six-chart-contact-fixture',
                                 'actual-rolled-periodic-refinement'):
                        selected.append(row)
                        if stage=='accepted-complete-rolled-spacetime-step':
                            self.publish('Actual complete curvature step '+str(row['step'])+' in '+label,
                                         dict(row,actual_linear_solve=last_linear))
        code=p.wait();self.child=None
        if report:self.publish('Actual scientific stage '+label,
                              dict(returncode=code,records=selected[-12:],tail=list(tail),log_sha256=digest(logfile)))
        if self.failure:raise RuntimeError(self.failure)
        if code:raise RuntimeError('actual scientific stage failed: '+label+' status '+str(code))

    def field(self,path):
        with np.load(path,allow_pickle=False) as z:
            data=dict(archive=digest(path),keys=sorted(z.files))
            if 'c' in z:data.update(coefficients=hashlib.sha256(np.asarray(z['c'],dtype='<f8').tobytes()).hexdigest(),
                                   shape=list(z['c'].shape))
        emit('actual-field-identity',file=path.name,**data);return data

    def main(self):
        self.clone(self.pub,'https://github.com/Rogerhu12/math-research-public.git')
        self.clone(self.priv,'https://github.com/Rogerhu12/math-research.git')
        self.refresh();threading.Thread(target=self.watch,daemon=True).start()
        S,D,py=self.source,self.directory/'fields',self.python;D.mkdir(parents=True,exist_ok=True)
        command=lambda name,*a:[py,'-u',str(S/name),*map(str,a)]
        self.execute('parent-option-parser',command('3f95_root_rolled_curvature_spacetime.py','--parser-fixture'))
        if os.environ.get('ROOT_LINEAR_SOLVER')=='exact-blocks':
            self.execute('actual-block-fixture',command('3f95_root_complete_spacetime_block_preconditioner.py',
                         '--fixture','--out',D/'block-fixture'))
        self.execute('contact-differentials',command('3f95_root_complete_spacetime_curvature_contacts.py',
                     '--fixture','--out',D/'contact-fixture'))
        self.execute('signed-interval-primitives',command('3f95_short_waist_rolled_tile_primitives.py'))
        self.execute('actual-108-shoulder',command('3f95_r262_waist_rolled_continuation.py',
                     '--modes',108,'--samples',480,'--max-step',.0004,'--end',1.068,
                     '--radial-cells',96,'--archive',D))
        shoulder=D/'rolled-m108.npz';self.field(shoulder)
        os.environ['R395_CURRENT_SHOULDER']=str(shoulder)
        parent=S/'3f95_strong_waist_current_shoulder_source.py'
        base='3f95_short_waist_rolled_two_bands.py'
        self.execute('actual-bands-16',command(base,shoulder,D/'rolled16.npz','--parent-source',parent,
                     '--single-scale','--spans',16,'--degree',9,'--rad',29,'--angles',66,'--steps',6,'--iterations',110))
        self.publish('Actual reconstructed 16-span position',self.field(D/'rolled16.npz'))
        self.execute('actual-bands-32',command(base,shoulder,D/'rolled32.npz','--parent-source',parent,
                     '--warm',D/'rolled16.npz','--spans',32,'--degree',17,'--rad',43,'--angles',99,
                     '--steps',8,'--iterations',200))
        self.publish('Actual reconstructed 32-span position',self.field(D/'rolled32.npz'))
        self.execute('actual-bands-64',command(base,shoulder,D/'rolled64.npz','--parent-source',parent,
                     '--warm',D/'rolled32.npz','--spans',64,'--degree',25,'--rad',55,'--angles',115,
                     '--iterations',180,'--curvature-aware','--steps',4))
        identity=self.field(D/'rolled64.npz');peak='3f95_short_waist_rolled_peak_exchange.py'
        self.execute('actual-peak-64',command(peak,shoulder,D/'rolled64.npz',D/'peak64.npz',
                     '--parent-source',parent,'--expected',identity['coefficients'],
                     '--rad',55,'--angles',115,'--sites',6,'--steps',8))
        identity=self.field(D/'peak64.npz')
        self.execute('actual-peak-128',command(peak,shoulder,D/'peak64.npz',D/'rolled128.npz',
                     '--parent-source',parent,'--expected',identity['coefficients'],'--spans',128,
                     '--degree',33,'--rad',85,'--angles',127,'--sites',7,'--steps',18))
        identity=self.field(D/'rolled128.npz')
        kind='registered-normal' if (digest(shoulder),identity['archive'])==CANON else 'fresh-normal'
        self.publish('Actual complete physical input selected',
                     dict(parent_choice=kind,shoulder=digest(shoulder),band=identity,
                          inherited_R427_certificate=kind=='registered-normal'))
        self.execute('actual-parent-roundtrip',command('3f95_strong_waist_spacetime_parent_choice.py',
                     kind,shoulder,D/'rolled128.npz'))
        solve='3f95_root_rolled_curvature_spacetime.py'
        common=['--parent-kind',kind,'--linear-solver',os.environ.get('ROOT_LINEAR_SOLVER','streamed'),
                '--shoulder',shoulder,'--parent',D/'rolled128.npz']
        self.refresh()
        self.execute('complete-curvature-48',command(solve,*common,'--out',D/'complete48',
                     '--spans',48,'--modes',13,'--time-degree',5,'--radial',18,'--angles',60,
                     '--phases',7,'--steps',int(os.environ.get('ROOT_COARSE_STEPS','4')),
                     '--iterations',int(os.environ.get('ROOT_COARSE_ITERATIONS','240'))))
        for field in sorted((D/'complete48').glob('field-[0-9]*.npz')):
            out=D/('observe48-'+field.stem)
            self.execute('independent48-'+field.stem,command(solve,*common,'--out',out,
                         '--spans',48,'--modes',13,'--time-degree',5,'--radial',26,
                         '--angles',84,'--phases',9,'--observe',field))
            shutil.rmtree(out/'local-linear-cache')
        self.refresh()
        self.execute('complete-curvature-96',command(solve,*common,'--out',D/'complete96',
                     '--warm',D/'complete48/field.npz','--spans',96,'--modes',17,'--time-degree',7,
                     '--radial',24,'--angles',84,'--phases',9,
                     '--steps',int(os.environ.get('ROOT_FINE_STEPS','3')),
                     '--iterations',int(os.environ.get('ROOT_FINE_ITERATIONS','360'))))
        for field in sorted((D/'complete96').glob('field-[0-9]*.npz')):
            out=D/('observe96-'+field.stem)
            self.execute('independent96-'+field.stem,command(solve,*common,'--out',out,
                         '--spans',96,'--modes',17,'--time-degree',7,'--radial',28,
                         '--angles',96,'--phases',11,'--observe',field))
            shutil.rmtree(out/'local-linear-cache')
        self.publish('Actual complete curvature continuation finished',
                     dict(field=self.field(D/'complete96/field.npz'),parent_choice=kind,whole_continuous_proof=False))
        self.stop.set()

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',required=True,type=Path)
    p.add_argument('--out',required=True,type=Path);o=p.parse_args();worker=Run(o.source,o.out)
    try:worker.main()
    finally:worker.stop.set()
