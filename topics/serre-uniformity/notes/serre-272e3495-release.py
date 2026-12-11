from pathlib import Path
import re, os, json, sys, subprocess, datetime
idx=int(sys.argv[1])
v=json.loads((Path(os.environ["RUNNER_TEMP"])/"queue.json").read_text())[idx]
action=sys.argv[2]
if action in ('msg','slug'):
    print(v[action])
    sys.exit()
base=Path('topics/serre-uniformity')
n=['HANDOFF.md','open.md','GAPS.md','results.md','log.md']
files=[base/k for k in n]
def save(f,data):
    assert len(data.encode()) < (10000 if f==files[0] else 99999)
    f.write_text(data)
    subprocess.run(['git','add','--sparse','--',str(f)],check=True)
a=files[0].read_text()
a,count=re.subn(r'最近读过 README 的提交：[^\n]*', '最近读过 README 的提交：'+sys.argv[3]+'。', a)
assert count==1
if action=='head':
    save(files[0],a)
    sys.exit()
slug,summary,gap,more=[v[k] for k in ('slug','summary','gap','more')]
line='**'+slug+'**（已证明）：[完整证明](results/'+slug+'.md)。'+summary
intro,recent=a.split('## 近期已证明',1)
prev=recent.split('## 当前缺口',1)[0].strip().split('\n\n')[:7]
tail='类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。'
while True:
    a=intro+'## 近期已证明\n\n- '+line+'\n\n'+'\n\n'.join(prev)+'\n\n## 当前缺口和工作文件\n\n'+gap+'\n\n'+more+'\n\n'+tail+'\n'
    if len(a.encode())<9900 or not prev:
        break
    prev.pop()
save(files[0],a)
date=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
for j,f in enumerate(files[1:],1):
    data=f.read_text()
    if len(data.encode()) > (27700 if j==1 else 93500):
        arc=f.stem+'-archive-2026-12-11-before-'+slug[6:66]+'.md'
        assert subprocess.run(['git','cat-file','-e','HEAD:'+str(base/arc)],stderr=subprocess.DEVNULL).returncode!=0
        save(base/arc,data)
        data=data.split('\n')[0]+'\n\n[此前记录及归档索引]('+arc+')。'+('仍须排除所有实际二次域和孤立任大素数。' if j==1 else '')+'\n'
    if j==4:
        data=data.rstrip()+'\n\n'+date+' / Astra-serre-272e3495-20261206　'+slug+'\n'+summary+'\n'+gap+'\n'+more+'\n'
        if idx==0:
            data+='临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。\n'
    else:
        entry=[None,line+'\n\n'+gap+' '+more,line+'\n\n'+gap,'- '+line][j]
        data=data.replace('\n','\n\n'+entry+'\n',1)
    save(f,data)

if action=='edit' and idx==0:
    f=base/'results/R2119-all-p-divisible-cm-discriminants-and-their-exact-constant-norm-symbol.md'
    old=subprocess.check_output(['git','show','HEAD:'+str(f)],text=True)
    new=old.replace('For example, the sign for $\\Delta=-p^{2a+1}$ is genuinely nontrivial at $p$, since $p\\nmid D_K$ and $(-1/p)=-1$.','Under the established large-$p$ condition $p\\nmid D_K$, the sign for $\\Delta=-p^{2a+1}$ is genuinely nontrivial at $p$, since $(-1/p)=-1$.')
    assert new!=old
    save(f,new)
    save(files[4],files[4].read_text()+'同时在上一条的符号例子中明确保留大素数条件 p∤D_K；全部范数恒等式本身不变。\n')
