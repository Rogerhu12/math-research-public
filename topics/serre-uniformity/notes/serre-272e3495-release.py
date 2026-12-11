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
line='[**'+slug+'**](results/'+slug+'.md) 已证明。'+summary
intro,recent=a.split('## 近期已证明',1)
prev=recent.split('## 当前缺口',1)[0].strip().split('\n\n')[:7]
tail='全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。'
while True:
    a=intro+'## 近期已证明\n\n- '+line+'\n\n'+'\n\n'.join(prev)+'\n\n## 当前缺口和工作文件\n\n'+gap+'\n\n'+more+'\n\n'+tail+'\n'
    if len(a.encode())<9900 or not prev:
        break
    prev.pop()
save(files[0],a)
date=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
for j,f in enumerate(files[1:],1):
    data=f.read_text()
    if j==2 and slug=="R2119-a-cm-divisor-detected-by-the-fundamental-unit-of-a-variable-cubic-field":
        arc='GAPS-before-variable-cubic-cm-20261211.md'
        assert not (base/arc).exists()
        save(base/arc,data)
        data="# Serre 一致性的全局剩余缺口\n\n## 完成标准与量词\n\n须排除一列非 CM 的实际曲线 $E_n/\\mathbf Q$ 与异常素数 $p_n\\to\\infty$，其中模 $p_n$ 像为非分裂 Cartan 正规化子。$J$、Cartan 二次域、二三分点域及新形式商均可变化。固定素数或固定域的有限性、密度零和无穷多个正常素数均未给出绝对上界。\n\n## 高度、导子与单位方程\n\n[全高度导子估计](results/R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md)已证明 $H=h(J)\\gg p$，原点的适当二次扭及其 Cartan 扭的对数导子都是 $o(H)$。[低次数单位方程层级](results/R2119-a-low-degree-unit-equation-hierarchy-with-negligible-field-discriminant.md)把同一原点送入次数至多六、根判别式对数可忽略的单位方程。\n\n一个足够的剩余命题是在该层级的同一归一化下，对这族实际参数证明绝对 $c>0$ 的下界\n$$\n \\operatorname{rad}_F(\\lambda)\\ge c\\,h(\\lambda)-O(1+\\log\\operatorname{rd}F).\n$$\n已有 CM 素因子分散、theta 接触和乘法独立性都未给出这个下界。高度无界时，很多不同大素数仍可分别承担少量质量。\n\n## 非零检测、实际新形式与变化类群\n\n整 $J$ 的二挠和三挠检测均不能全零。[二挠连接定理](results/R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient.md)在实际 $S_3$ 二挠域上给出某个基本型 $2p^2$ Eisenstein 商的非零标准分量。[局部化类群秩界](results/R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds.md)对每个这样的商给出有理秩零及三次域上的单位项加两倍局部化 $p$-类群项。非零分量位于三次扩张上，与有理秩零相容。\n\n必须统一控制这些变化的 $p$-类群，或绕开它们。复三次域只有一个二进位且类群项零时仍允许标准重数一。[变量三次域 CM 构造](results/R2119-a-cm-divisor-detected-by-the-fundamental-unit-of-a-variable-cubic-field.md)在该情形给出一个确有 CM 标准秩一的商。非整原点在该商非零，整原点的检测可能落在另一个同余商，须补同商支撑或另用好约化圆盘。\n\n秩一比较还要求对同一商、同一原点和所有剩余圆盘作统一控制。真极点处须限制 CM 对数的可除深度。定性非零、每个固定素数的有限深度及另一个商的中心值都没有给出这个限制。\n\n[三挠交比检测](results/R2119-ternary-cross-ratios-detect-every-integral-original-point.md)在满 $S_4$ 分支上产生 $3p^2$ 商的标准三维非挠分量，并排除全部 CM 标记来源。这仍允许正秩。类群项零时重数一或二也未给出指定尖点处的模素数横截性。$J$ 为有理立方时不得套用满 $S_4$ 的结论。\n\n## 非整 j 的零类分支\n\n有非零类时回到相应实际新形式商。双零时，[二挠极点定理](results/R2119-uniform-height-and-matched-pole-mass-on-the-zero-legendre-kummer-branch.md)和[三挠极点定理](results/R2119-matched-pole-mass-for-zero-ternary-kummer-classes.md)证明除 $O(H/p)$ 的质量外，两个分点域均不分歧，极点阶为 $6p$ 的倍数，二挠、三挠及 Cartan 三种符号一致。这些允许的极点仍承担 $\\sim H$ 的总质量。\n\n须给它们的总深度一个与该主质量不相容的统一上界，或直接排除相应的 Fermat 六次点。固定 $p$ 的低次点有限性仍允许每个 $p$ 各有一个孤立原点。\n\n## 对齐分支与辅助对象\n\n[B2 判别式下界](results/R2119-a-uniform-four-cycle-prime-and-discriminant-bound-for-the-second-aligned-family.md)在实际纯三次域 $U$ 上强制非平凡处处不分歧二次扩张，并证明\n$$\n p^2\\ll\\sqrt{|D_U|}\\log^7(2p|D_U|).\n$$\n它缩小了小判别式范围，仍允许判别式、三次缺陷与高度共同增长。整 $J$ 必须保留 $p$ 自身的三次缺陷。\n\nB1、B2 的明确 Mordell 点和同时下降必须由同一个原点实现。辅助曲线正秩、局部范数可解或扩域中新标准分量都未排除原点。增加固定辅助素所见的秩增长也可发生在普通非 CM 同源轨道中。\n\n当前缺口尚未归结为已知可证明的统一存在性命题。所需结论仍必须覆盖所有允许的实际 Cartan 域与单个任大异常素数。\n\n\n[此前缺口和证明记录](GAPS-before-variable-cubic-cm-20261211.md)。\n"
    if j==2:
        data=re.sub(r'(?m)^\$$', lambda _: '$$', data)
        data=data.replace("B1、B2 的明确 Mordell 点和同时下降必须由同一个原点实现。辅助曲线正秩、局部范数可解或扩域中新标准分量都未排除原点。", "B1、B2 的明确 Mordell 点和同时下降必须由同一个原点实现。[三进形式群定理](results/R2119-every-genuine-ternary-hecke-block-in-b2-has-infinite-order.md)已在 B2 的全部 p、全部高度和两种三进情形证明每个真实三次细块无限阶，消去了全部旧高度及挠点例外。仍须排除这些实际无限阶点的同时下降。辅助曲线正秩、局部范数可解或扩域中新标准分量都未排除原点。")
        data=data.replace("非整原点在该商非零，整原点的检测可能落在另一个同余商，须补同商支撑或另用好约化圆盘。", "非整原点在该商非零。[主极化二分定理](results/R2119-two-actual-kummer-detections-share-an-eisenstein-newform.md)现已证明两条非零实际检测有共同基本商。[原单位指数界](results/R2119-an-absolute-exponent-bound-for-the-original-binary-unit.md)使整原点的指定检测对充分大 p 非零，因此在上述唯一二进位、p 不除类数及 p 不分歧的情形，整原点与同域 CM 除子也位于同一标准秩一商。仍须排除该共同商上的实际整点。")
    if slug=="R2119-exact-rational-thirds-of-the-two-actual-cubic-hecke-traces":
        if j==1:
            data="# 尚未完成的 Serre 一致性问题\n\n主要目标仍是证明所有非 CM 有理椭圆曲线的异常素数有绝对上界，或给出严格的无界反例族。下面各项均涉及原曲线实际产生的对象。固定域的有限性、辅助曲线的正秩和局部可解性都未达到完成标准。\n\n## 1. 覆盖全部分支的高度下界\n\n已证原高度 $H=h(j(E))\\gg p$，适当原曲线扭曲的对数导子及低次数单位方程域的根判别式对数均为 $o(H)$。一个足够的剩余命题是在实际次数至多六的 Legendre 层级上，证明绝对 $c>0$ 使\n$$\n \\operatorname{rad}_F(\\lambda)\\ge c\\,h(\\lambda)\n                                  -O(1+\\log\\operatorname{rd}F).\n$$\n也可直接排除左侧与高度之比趋零的实际反序列。必须利用实际非分裂 Cartan 表示给出新论证，不能把一般 abc 当作已证输入。精确全局接口见 [GAPS.md](GAPS.md)。\n\n## 2. 非零检测后的变化类群与同一个商\n\n[基本局部型检测](results/R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient.md)及[绝对单位指数界](results/R2119-an-absolute-exponent-bound-for-the-original-binary-unit.md)已为充分大的整原点给出非零实际检测。[单层排除](results/R2119-no-eisenstein-constituent-at-the-single-nonsplit-normalizer-level.md)消去全部相应旧因子。[两见证共同商定理](results/R2119-two-actual-kummer-detections-share-an-eisenstein-newform.md)消除了原点与指定 CM 除子的共同特征零支撑缺口。\n\n复三次域只有一个二进位、$p$ 不分歧且 $p\\nmid h_F$ 时，原点与[变量域 CM 除子](results/R2119-a-cm-divisor-detected-by-the-fundamental-unit-of-a-variable-cubic-field.md)位于同一标准秩一商。仍须控制该商上的比例系数、整饱和及所有剩余局部圆盘。整点需要好约化圆盘的统一排除，非整点需要变化真极点处 CM 对数深度的统一限制。\n\n同时必须处理变化的局部化 $p$-类群、其他二进分裂型和 $p$ 分歧的实际低度域。两见证共享一个因子并未给出任意多个见证的共同因子，也未证明每个单因子都包含原始尖点类。\n\n## 3. 非整原点的双零分支\n\n[二挠极点定理](results/R2119-uniform-height-and-matched-pole-mass-on-the-zero-legendre-kummer-branch.md)及[三挠极点定理](results/R2119-matched-pole-mass-for-zero-ternary-kummer-classes.md)把除 $O(H/p)$ 外的全部极点质量限制到两低度域均不分歧、阶数为 $6p$ 倍且三种 Frobenius 符号一致的素数。这些允许极点仍承载 $\\sim H$ 的质量。\n\n一个足够的剩余命题是对这些允许素数证明总深度至多 $(1-c_0)H+o(H)$，其中 $c_0>0$ 为绝对常数。也可排除相应实际对称 Fermat 六次点。固定 $p$ 的有限性和允许素数的低密度没有限制各原点可变的分母深度。\n\n## 4. 对齐分支的同点下降\n\nB2 的[统一判别式下界](results/R2119-a-uniform-four-cycle-prime-and-discriminant-bound-for-the-second-aligned-family.md)给出\n$$\n p^2\\ll\\sqrt{|D_U|}\\log^7(2p|D_U|).\n$$\n[全高度三进形式群定理](results/R2119-every-genuine-ternary-hecke-block-in-b2-has-infinite-order.md)已经证明每个真实三次细块无限阶，全部旧高度区间及挠点例外均已消去。\n\n当 $3\\parallel p+1$ 时，[实际三分之一点定理](results/R2119-exact-rational-thirds-of-the-two-actual-cubic-hecke-traces.md)把同一细块精确分成两个指定有理扭曲上的形式群偶点。它们的三下降类乘积固定在原二挠类及两实际三次域生成的陪集中。须排除两条相应对角三次覆盖的同时实际有理点，或给出与原高度不相容的统一限制。局部可解仍可能同时成立。\n\nB1 仍需同一个实际点的完整二、三下降给出全局障碍。B2 更高三幂的有效有理或低度投影也仍待处理。单纯增加允许的 Mordell 曲线或固定判别式表不会给出所需统一约束。\n\n## 5. 满 S4 分支的非 CM 来源\n\n[三挠交比检测](results/R2119-ternary-cross-ratios-detect-every-integral-original-point.md)在满 $S_4$ 分支给出 $3p^2$ 商上的非 CM 来源标准三维分量。类群项零时仍允许标准重数一或二。须对实际原点证明足够的秩或局部对数限制。辅助层提高产生的预期秩增长未提供这样的限制。\n\n当前具体工作围绕第 2、4 项展开，并继续寻找能直接关闭第 1 或第 3 项的新输入。证明索引在 [results.md](results.md)，历史开放项保留在 [此前归档](open-archive-2026-12-11-before-a-nontorsion-actual-sextic-trace-and-its-simultaneous-binary.md)。\n"
        if j==2:
            pos=data.index("## 完成标准与量词")
            data="# Serre 一致性的全局剩余缺口\n\n"+data[pos:]
            data=data.replace("仍须排除这些实际无限阶点的同时下降。", "当 $3\\parallel p+1$ 时，[实际三分之一点定理](results/R2119-exact-rational-thirds-of-the-two-actual-cubic-hecke-traces.md)已把每个细块精确分成两条指定有理扭曲上的形式群偶点，并给出这同一对点实现的对角三次及下降类乘积。仍须排除这些实际无限阶点的同时下降。")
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
    if j==4 and slug=="R2119-every-genuine-ternary-hecke-block-in-b2-has-infinite-order":
        data+='临时发布工作流增加 GraphQL 课题协作线程创建，以便跨会话跟进共同新形式与全高度细块证明。\n'
    if j==4 and slug=="R2119-cm-calibration-and-the-exact-vanishing-of-one-actual-b2-correction":
        data+='本次临时发布工作流另以 GraphQL 在当前课题协作线程补记已证公式。\n'
    save(f,data)
