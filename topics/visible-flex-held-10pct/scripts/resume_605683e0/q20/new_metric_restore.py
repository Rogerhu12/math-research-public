"""Recover the immutable tail sources and record a fresh read of both project rules."""
import os
from pathlib import Path
import json
import subprocess
import sys

def git(repo,*args):return subprocess.check_output(['git','-C',str(repo),*args],text=True).strip()
def main():
    repo=Path(os.environ['GITHUB_WORKSPACE']);tmp=Path(os.environ['RUNNER_TEMP'])
    topic='topics/visible-flex-held-10pct';read=os.environ['RULES_READ'];rules=tmp/'reach-new-rules'
    if not rules.exists():
        scripts=repo/topic/'scripts/nonlinear_tail/adaptive_coupled_seed_deliverable'
        data=json.loads((scripts/'sources_manifest.json').read_text())['files'];assert len(data)==65
        for rev in sorted({r['revision'] for r in data}|{read}):git(repo,'fetch','--depth=1','--filter=blob:none','--no-tags','origin',rev)
        git(repo,'worktree','add','--detach','--no-checkout',str(rules),'HEAD')
        git(rules,'sparse-checkout','set','--no-cone','/README.md','/'+topic+'/README.md');git(rules,'checkout','--detach','HEAD')
        subprocess.run([sys.executable,scripts/'recover_sources.py','--repo',repo,'--output',tmp/'new-tail-native'],check=True)
    git(rules,'pull','--rebase','origin','main')
    git(rules,'diff','--exit-code',read,'HEAD','--','README.md',topic+'/README.md')
    assert git(rules,'rev-parse','HEAD:README.md')=='99c5ad8d06e939e6cfbbab1afdeffa5463f15f18'
    assert git(rules,'rev-parse','HEAD:'+topic+'/README.md')=='79a7ff04ae92757da510032e0ad48881c385a5db'
    (rules/'README.md').read_text();(rules/topic/'README.md').read_text()
    with (tmp/'new-tail-rules.txt').open('a') as f:f.write(git(rules,'rev-parse','HEAD')+'\n')
if __name__=='__main__':main()
