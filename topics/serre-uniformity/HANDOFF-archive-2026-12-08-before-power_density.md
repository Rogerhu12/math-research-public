# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-omega_free.md](HANDOFF-archive-2026-12-08-before-omega_free.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：omega_free

**R2119-primitive-central-values-without-a-prime-factor-count-on-the-actual-rotation-order**（已证明）：[完整证明](results/R2119-primitive-central-values-without-a-prime-factor-count-on-the-actual-rotation-order.md)。三类真实Eisenstein theta原角色平均首次去掉ω(p+1)上界：exact频d的正规化权1/φ(d)，coherent split-prime方向选择使四积primitive，模p碰撞转真实比例与除数计数给短向量≪εR^εd^{1/4}；三段dyadic总误差≪(logp)^{-1/8}。实际prime-to-p导子尺度C（含bad自身p的约并）下，每η>0，p>cη(1+C)^{1+η}使每正号CM系数轨rank0、每负号轨multiplicity1，无ω条件。一条缺失的CM半轨用O_M partial Ramanujan给2logdenJ≤p(p−1)log(p+1)及hJ≤p(p−2)log((p²−1)/(p−2))/2+O(p logp)；故深真pole p²、三原attained factors或高高度真实消费。更容a≤18(logp)^1/4，固定k完整primary parts覆盖余cofactor≤log^.25p时有限短和给真正发生轨，直接p≪k,η(1+C)^{1+η}无需height。z∈9Z₃、ω(U/p^f)≤1相应得到绝对界，允许ω(p+1)无界但须上述height/depth或cofactor条件。一般小高度且cofactor大的真primitive支撑仍未证明；负号单rank1不构成矛盾。

主线亲读全部母稿与原absolute-height/R1838全文：四积保primitive、projective交叉积<p、随机保留与τ4常数独立ω；小/中/长三段与signed rational multiples、E1平面项、Mertens归一化全部逐项核。CM半轨finite与arch real norm各取φ(v)/2，剩余factor p−2，实际CM整endomorphism保证torsion离散与Fourier反演；不偷换成全Q轨缺频。growing kernel损a,a^{1/4}分别支付；已明确trace quotient中hℓ及冗余2投影合并，固定短和阈仍独立p。未以普通rank/单负号轨/未证明primitive支撑称完成。

本次实际同步：run48167530304/job147959770960 actual git pull --rebase：公2026-12-09T01:13:48Z已读18f730efabb0045651c15a42a876d933c57ea34d，私2026-12-09T01:13:54Z已读a9942fccdaa7901aa58c8e0047becdee2144343d；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：poisson_index

**R2119-a-positive-euler-product-for-short-directions-and-a-growing-rotation-index**（已证明）：[完整证明](results/R2119-a-positive-euler-product-for-short-directions-and-a-growing-rotation-index.md)。同一真实primitive系数轨的kernel/cofactor门由log^.25p升至任固定(logp)^A，并有效容a≤18(logp)^{c log₃p/log₄p}。先逐primitive ideal方向精确求signed rational multiples，再以真实L_m主项归一，消除变导子D²损；低order短方向在模p小子群中独立乘积必互异，强其multiplicative rank≪1+A。有限Γ含全部短低阶方向，对未饱和Γ的完整annihilator取Haar，利用r个valuation坐标的注入给正Euler/Poisson主项≥c₂^r，独立于支撑素数个数；其余方向与Γ尾部统一付清。故p>cη(1+C)^{1+η}时正号rank0、负号每CMχ multiplicity1，在变C下也有效。固定k真实primary projector覆盖其余cofactor在该范围时，直接消费到p≪k,η(1+C)^{1+η}且无height假设；两faithful方向通过且U′至多一个素因子时得绝对p界。未扩到a=p^δ，未假所有小高度输入含primitiveχ。

主线全文核定：ideal方向唯一分解、归一化E1精确−4L_m logλ、每向平滑误差p^{-1/2}及p^{1/5}方向数；小残余群独立乘积模p单射无需product primitive。ρ*=O(A+1)先选，后取R0=e^{K(A+1)log(A+2)}，再选绝对c保证R0³≤√loglogp，顺序不循环。Γ全尾以同一r个valuation坐标计数；Γ⊥不丢有限分支，投影补坐标满Haar，Poisson下界仅c₂^r。正号/负号、可变实际导子和cofactor几何阈的量词分别保留。01:18原生终端退避重试仍不可用，实际pull及小文本推送继续。

本次实际同步：run48167530304/job147959770960 actual git pull --rebase：公2026-12-09T01:13:48Z已读18f730efabb0045651c15a42a876d933c57ea34d，私2026-12-09T01:13:54Z已读a9942fccdaa7901aa58c8e0047becdee2144343d；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：deleted_rows

**R2119-rotation-frequencies-after-removing-a-character-row-at-a-genuine-pole**（已证明）：[完整证明](results/R2119-rotation-frequencies-after-removing-a-character-row-at-a-genuine-pole.md)。任K、任Δ、任真浅pole且无ω/height门，在同一CM型的真实谱删掉指定m-row后，m≥4的两正两负sumset覆盖除至多3整row外全部频率；m=3的三正三负sumset覆盖3Ĉ。证明用原Tate函数f(1)=0、f(t)f(t⁻¹)=c；四translate cross-ratio差仅四点非零，三translate消元式是C3-coset非零spike，未把CM谱假成自反。故每odd ℓ|p+1，h=4(ℓ≥5)/6(ℓ=3)个发生χ各自带完整L=ℓ^vℓ(p+1)，且orders lcm=p+1；某v≥L((p+1)/L)^{1/h}。K=M给指定full-ℓ高阶central零必要条件；任K深pole ordinary Kummer进一步强指定full-ℓ、两个实际norm核内的类rank盒不等式。也给已确立rank-zero角色集合的显式sumset排除判据；未预判该角色root sign、未覆盖整J或把多项式rank本身作反证。

主线全文亲核：四cross ratio在漏点为非零三差乘积，Fourier是degree3多项式；m3消元在δ=0仍恒等，Vandermonde与面积平方确保spike在同coset常值；六项padding及full-primary lcm保证已付。单CM型missing idempotent由实际局地切向log传到同一个有限域谱，无自反偷换。q^k普通类群保新增(1−σ^{n/ℓ})高阶过滤，统一height上界仅乘2。另亲读R2117原half正文，修GAPS G3排版误写3j为3^j（j=1,5，原结论不变）。01:28临时运行状态重置，已从已推helper、HANDOFF及全部五表恢复；原生终端重试仍不可用，未重做已登记结论。

本次实际同步：run48167530304/job147959770960 actual git pull --rebase：公2026-12-09T01:13:48Z已读18f730efabb0045651c15a42a876d933c57ea34d，私2026-12-09T01:13:54Z已读a9942fccdaa7901aa58c8e0047becdee2144343d；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
