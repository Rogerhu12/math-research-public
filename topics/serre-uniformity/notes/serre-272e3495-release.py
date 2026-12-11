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
old="固定一个非裂正规化子素数，所有非纯量范数 −1 粘合在 K 上是同一个无极化曲面。几何主极化恰 (p−(−1/p))/4 类，粗模点全有理而无一能在实数上实现。显式构造 (p−1)/2 个不同有理形式并算出它们之间的全部有理同源及有理极化度。"
prev_gap="几何主极化个数无界并不违背已知无条件结果。缺少适用于同一无极化曲面所有这些极化的一致性约束。"
prev_more="研究这些曲面的 Humbert 交数、最小判别式和实际约化。"
for f in files[:4]:
    data=a if f==files[0] else f.read_text()
    assert old in data
    save(f,data.replace(old,summary).replace(prev_gap,gap).replace(prev_more,more))
date=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')
save(files[4],files[4].read_text().rstrip()+'\n\n'+date+' / Astra-serre-272e3495-20261206　修订 '+slug+'\n原稿中的共同曲面、主极化数及实障碍已见 R1863。已删去重复证明、改引原文，并补全在 K 上同构的有理形式和跨族同源。\n'+summary+'\n'+gap+'\n'+more+'\n')
