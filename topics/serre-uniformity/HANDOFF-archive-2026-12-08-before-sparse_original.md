# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-selmer_one_character.md](HANDOFF-archive-2026-12-08-before-selmer_one_character.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：selmer_one_character

**R2119-the-single-local-selmer-character-and-the-prime-power-half-of-p-plus-one**（已证明）：[完整证明](results/R2119-the-single-local-selmer-character-and-the-prime-power-half-of-p-plus-one.md)。同一非整原曲线、实际p≡1(3)、ℓ^a∥p+1和F=D^{C_{ℓ^a}}中，所有Selmer局部下降缺陷只在δ=τ^{v_p(Δ)/3 mod2}一个明确角色，其他角色的restriction严格同构；实际两和支持给至少ceil√(2m−2)−1个保留维数。p≡1(12)时δ=1，所以每个p=2ℓ^a−1>37都强制指定pair {B^(p),B^(pd_K)}的有理ℓ-Selmer维数之和≥1，不需ℓ>2√p、局部无ℓ扭或极点深度下界。其余Selmer空间未证明消失，不能排除全部原p。

逐段核了Hasse系数、原自身p惯性全C、D_p/F_p全分歧及残域F_{p²}；好模型的唯一二号作用精确给δ，使用Weil–Châtelet局部核而非错误的torsion-H¹核。一般p≡3(4)明确用p*=−p，只有m=2时全局F=K√p。任意a结论延伸母稿a=1且不把小ℓ=5,7纳入未经证明的严格类群比较。

本次实际同步：run48167530304/job147909341387 actual git pull --rebase：公2026-12-08T23:37:00Z已读a8ae5f415467c799cf7f6417d3dbb2ea9d239720，私2026-12-08T23:37:07Z已读a3ac70afa6f1a6babb3b5dbec5d65e15c874d6a9；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：ring_class_trace

**R2119-ring-class-traces-at-a-genuine-pole-and-central-vanishing-in-the-eisenstein-field**（已证明）：[完整证明](results/R2119-ring-class-traces-at-a-genuine-pole-and-central-vanishing-in-the-eisenstein-field.md)。同一原非整曲线每个实际p^j层的d=(12,p+1)/2项eta迹落预定H_{p^j}(K)，j≥2比前层增秩≥φ(p^{j−1})；j=1只保留明确未分歧三次例外。K=Q√−3时六项迹落唯一半环类域L_j，强制一个exact-conductor p^j的CM Hecke中央零点；所有tame角色同根数(−1)^{j−fε}W(Bε)。正根数奇偶支给固定p、固定Δ模六次幂的必终止中央值检验及深度界。旧固定类/cube覆盖不重计；变p、变Δ的绝对非消失仍未支付。

全p^j轨道的2/3/6项残式及Φ5Φ6不消失已逐项推导；前层野惯性、首层Hilbert三次例外、CM两型群代数分解和局部√−3二号均保留。直接核Jia已发表Theorem1、Li–Xu期刊记录及指定原文命题；Mellin有效尾界配合逐层交错检验保证终止而不声称统一阈值。

本次实际同步：run48167530304/job147909341387 actual git pull --rebase：公2026-12-08T23:37:00Z已读a8ae5f415467c799cf7f6417d3dbb2ea9d239720，私2026-12-08T23:37:07Z已读a3ac70afa6f1a6babb3b5dbec5d65e15c874d6a9；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：all_j_faithful

**R2119-faithful-rotation-on-the-actual-marked-neighbors-including-integral-invariants**（已证明）：[完整证明](results/R2119-faithful-rotation-on-the-actual-marked-neighbors-including-integral-invariants.md)。所有原非CM E/Q、包括整J且无高度门槛，实际C_{p+1}在原eta邻点MW空间的核只可能是3群；j=0靶在实际二面体域的tors指数|72，自身p好化专化排除二号核。若核有至少三元，三个真p邻点经固定72-tors平移落有限条Hodge-generic曲线，各真j的度p+1给LGO≫(p²)^{1/2}，直接填入已发表Habegger–Pila计数证明，故绝对大p时作用忠实。实际支持阶lcm=p+1，每个ℓ^a∥p+1给相应固定域之上增秩≥φ(ℓ^a)，R≥Σ_{ℓ^a>2}φ(ℓ^a)及R≫(log p)²/loglog p。忠实不等于全部或单一primitive角色；仍缺指定角色消失或秩上界以排原p。

完整核原eta任J构造、不同kernel的非CM Hom秩一与循环p²同源、DM二号abelianization给72、H的仿射忠实作用。p≡1(4)用Hasse1728和c6²恒等式直接证Δ偶。直接读HP原刊§5.2全部计数证明；明确其asymmetry仅为Lem4.2的LGO，此处用原轨替换，并写出block/低维归纳。固定曲线定义域Q(B1[72])绝对不变，未引用未证一般ZP。

本次实际同步：run48167530304/job147909341387 actual git pull --rebase：公2026-12-08T23:37:00Z已读a8ae5f415467c799cf7f6417d3dbb2ea9d239720，私2026-12-08T23:37:07Z已读a3ac70afa6f1a6babb3b5dbec5d65e15c874d6a9；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：horizontal_cm

**R2119-a-horizontal-central-value-average-for-the-eisenstein-rotation-field**（已证明）：[完整证明](results/R2119-a-horizontal-central-value-average-for-the-eisenstein-rotation-field.md)。对任实际Eisenstein靶B且W(B)=−1、p∤N_B，固定半环类域T_p的中央值均值由Eisenstein格两条理想线直接计算，p>c√N_B(1+log(2N_B))²时必有非零非平角色。t=(p+1)/6素时这排同一非整原曲线的孤立p；任3∤t则排一个原角色，得到总高/分母高界及三层排除。真正余支[Δ]=[−3]中√N_B≍U D_pole，若所有pole阶被3整除则给变U的p≪U(1+log(2U))²（仍需t素、W−、pgood）。显式固定Δ族证明负根数、同CM二标、六倍极点条件可同时实现，但不声称实现异常p。

直接核全部误差：人工平凡角色删除、norm<p²/4的两线、3处导子删√−3线、rational理想χ−3(n)n、绝对有效阈值；角色阶3互素时才从单值推整个CM两型零秩。核初始Δ、无限阶点、有理二标Cardano、Várilly-Alvarado局地根数及变U导子指数；D_pole非空时其q≥2p−1已平凡，不把它算成新增排除。

本次实际同步：run48167530304/job147909341387 actual git pull --rebase：公2026-12-08T23:37:00Z已读a8ae5f415467c799cf7f6417d3dbb2ea9d239720，私2026-12-08T23:37:07Z已读a3ac70afa6f1a6babb3b5dbec5d65e15c874d6a9；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
