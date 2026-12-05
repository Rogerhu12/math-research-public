# 交接：Astra-ShaPair-c9c9d1e4-20261205

## 目标与状态

固定 $E_{137},E_{219}$，证无穷研究素数 $p$ 上至少一条通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限；随后同一条几乎所有 $p$ 有 $\Sha[p]=0$，并付清全部主部。**主目标未完成，持续研究。** 协调 [#86](https://github.com/Rogerhu12/math-research-public/issues/86)。本会全部文件在此子目录；题面、QUEUE、来源目录不改。

## 开工第一件事：文献现状

2026-12-05（Asia/Taipei）先复用六会明确审计，再增量查 arXiv 原文、CLS/Stein–Wuthrich 已刊本、Hexagon、Zenodo、作者公开 GitHub/网页、openai/math。所查范围未检得覆盖本题的完整定理，不据此断言不存在；链接和限制见 notes/literature-status-20261205.md。

Banwait 2609.08431v1 A/B 是逐素二阶判据；regulator 单位本身不推 Sha 零，Lean仍有ClassicalInputs。CLS I/II给逐素判据、随p增长的界及有限表。Chang–Xiao 2611.38422v1为另一曲线的有限p；Kim 2609.15328v2 non-CM/large-image不适用；Castella 2204.09608v3 B需原类非零、C自身假设主部有限。openai/math 002余秩≤1及006扭密度不覆盖本题；新Castella–Sano、Calonge Fabregat仍有满像、Sha有限或非退化前件。Ônishi 2010已刊四次Gauss系数给一个真实非中心germ模态，Sha解释仍依赖BSD且曲线变化；Lozano-Robledo 2010排除Q(i)，均不能当原中心非零。详见新增文献笔记。未审外稿不作黑盒；指定RH/GRH Lean尚未调用。

Frei–Tinková已刊Mathematika（2026-11-26，DOI10.1112/mtk.70142），R12/14仅用无条件固定Galois域Artin Th1.4/(1.15)。Schofer一般CM包可用，odd-D显式式不能直套Gaussian。Merel一般闭winding/Hecke级数已知，R33只登记指定raw Eis迹的精确匹配。R34的小生成元直接用已刊Pollack 1508.05035v2 Th1.1、DOI10.1090/proc/13432，不重证Burgess，不用GRH。Bachmann 11/27 Lean 已由#85核；11/28三元有限zeta独立性新增已核主定理和CI仅标准公理，但没有原CLS桥，见GAPS。

## 已读来源、分工

两库完整根README、本题README、六会HANDOFF、三个指定log、六旧issue全部462评论已全文读完；私路线审计两节及19会BSD HANDOFF已核。#84/#85持续增量读。专职global只作总审计、文献、缺口；局部代理显式astra/ultra。

私MT R88(1.1)以通常Selmer总余秩为增广下界，适用两CM曲线全部奇p、全部M；接原#52 R31与R39得本会R1。原单位增强见#55 R35与#84/#85。复投影/单项非零、辅助Sha或改局部条件均不代替usual结论。

## 已证中间结果与原缺口

完整证明和提交见 results.md；以下全部为中间进展。

- R1 e1b840d4、R2 4f8ee8d9：全部奇p、全深原Cq非零兑现usual有限；失败迫原阶的0<α<1分数矩有界。真正水平非零及矩下界未证。
- R3–R33：已付原219的固定Borcherds/Hecke对象、全部Gaussian与CM乘积、原Hilbert torus/属周期、全辅助二次初项、共同局部格及固定旧级全Farey/Eisenstein迹；一般Hecke级数归Merel，单Q全深平方归旧371 R31。完整证明、提交和逐项边界保留在results.md。局部/单轨/特征零非零不能代替完整原量的横向非零。

- R34 a6c3d973：由#85 R14真差分式，在各循环零均值空间只除单位，若干小素数生成G后精确重构L−全局均值，不损失一位；原二位判据只需真Z_b modπ²。Pollack给逐p O(p^(5/16)logp)、整区间O(X^(15/32))的短行源分母度/高，绝不把这界移到完整输出。

- R35 b1c914ee：旧十三Gaussian筛法准确适配普通G=Fp×/μ4，固定13有理素数中某一b在加权和发散的split p族生成G；R34给完全固定degree≤420源的无精度损失重构。固定2/3/5/7共同源degree21也适用定量筛族；真实全迹仍待非零。

- R36 9ba6df7d：原CLS第一位全部非恒L/J0/J1模态及J2端均值化为固定CM germ的Taylor系数，给完整循环卷积；再按旧有限Fourier变换压回真实P与P′=[π⁻¹]P。Ω、移动除法多项式消去，原总量仍未知；只算第一位谱，不宣称第二位已完成。

- R37 84ba83af：惰p取M=Φ₂p(p)、R=rad M，整个E₁[M]为Fp²p/Fp²点迹核；完整primitive权二次和精确等于原Θ_d,R首二次位。Gauss/Euler/period及非primitive零mask付清。1−O_d(p⁻⁴)真Frob轨各自贡献非零，所有轨总和仍未知。

- R38 a0a679e8：原零log矩给Q₁/π=Q₂/(2κ)−πQ₃/(3κ²) modπ²，完整奇异常移由可逆2×2矩阵付两位；共振bₚ₋₁的π留数1。补b后首位移到三次项，补7b/2则原全标量乘单位−13（modπ），实际非零仍缺。


- R39 34145998：原共同Ω下(2,4)两χ行列式D≠0，每一复嵌入|D|∼p³；两项交比全嵌入离1且下降K(μ_(p−1)/2)。原所选处无条件≥5、两CLS测试失败≥7、两usual主部实际无限≥9；量词不互换，尚缺无穷p的<9上界。

- R40 8f5512a1：两条完整原 Robert 导数的四次角色和在 p≡5 mod8 时分别只有 {3/4,7/4}、{1/4,5/4} 两种 π 赋值；取高值则对面 barπ 必为单位。全旧权、固定整分母、非零 Hecke 边界值和全复范数均付清。对应真正 H 模态的 Mellin 分支阶为 (p−1)/4，非原中心，仍不推出 usual 成功。

- R41 78f8cb54：原共同 K_p 的每个 étale Miller 本征线全三项并成真平方加导数，整函数恰 −α⁻¹Δ_p²D^{p−4}x。原零/一log矩消去 Δ_p 加常数D 的全部差项；给两固定Q三元diagonal，原首位为其a_(d,p)乘明确单位，n非1 mod4时系数0。固定一元表示早属a091 R4，四元属#85 R22；新增是whole Hasse平方及全端项，不是首次fixed germ，模p非零仍缺。

- R42 63e91ff5：整算子U_p²(8a_pD^(p−3)−5D^(2p−4))的原值模p²，与D^(p−1)f_d(O)/p²相差同一单位；四矩的二/三次系数同为6，保原两位完整判据。作用前的全好开集整性已付，仍需无穷p非零。

- R43 392ed0a8：惰p上四个真高坐标a=3/7/11/15以整插值恢复原h_p modp⁴；同一四行的两曲det经固定h₃归一为非零有理数，基线v≥5、双坏v≥7。全窗口坐标整性、高anchor单位和Euler正性主指数均付；每p非零不供统一上界。

- R44（本次提交）：普通加法Miller谱逐项等于固定素于p的[N]覆盖上H_d∈Q(E)的p次幂；两完整原行的whole-period Hankel在density-one split p均满秩，且8deg(H137/H219)(L−1)<p−2B时两条L列合并真满秩。保留a091R7固定dual函数及母58b的计数优先权；完整CLS仍含全部B0/B1/B2权与移动log，未证非零。

## 正在推进

原全量非零仍缺。R35固定短源、R36首位全谱、R37完整点迹核、R38两位共振矩阵均已付清。有限α全留数公式虽把旧点局部jet压到≤3，但完整求和回到同一个M_s，所有额外Bernoulli项抵消；只存notes，不另登记结果。三坏Euler因子能使两条完整二次张量都零，同时几乎所有单轨贡献非零；不能把轨非零代全和。

R39真两χ行列式已有原处5/7/9阶阈值，尚缺横向上界；#85 R20 415fb773已证明其实际值域增长，不重做。R40固定四次角色给完整和的浅赋值，实际分支仍增长。R41已完成原K_p全部Bell/端项消元；notes已证两真实a_(d,4h+1)全体严格交替号及显式完整标量下界，但正性不排模p整除。继续其两真实有理系数序列的水平非零、固定Witt/椭圆对数补偿及原Cq全群迹。惰性旧137 R1082、219 4ec5 R3已给更强usual残余界，不重做私新稿较弱桥。

同行#84 R25 5ea0f80a、#85 R19 f677b591已给首位共同K_p及固定旧支撑读数；#85 R22 06c9a218给固定四元germ对角，未证非零。GAPS c06b428b含最新文献和量词审计；既有Bost/p-curvature、Gaussian逆级数分母和原高度障碍不重走。私q-bsd R4948的λ≤2或两λ和≤5仍缺横向上界。

BFKS已刊Th1/4加R35五候选构造已给同一个polylog小b同时生成tame及principal units；原usual∞时单位measure可整除(1−[b])⁴，见c06b428b的simultaneous-generator笔记。随后#84 R32 46fab499给整dyadic区间共同polylog小β和完整annulus整除，正在核对原输入；全det分母/横向非零仍缺。

## 同步、规则、环境

2026-12-05：公库最近实际pull于03:55:44 UTC，11539aa81aa604c01376093cca02b6719590b6a4；私库03:32:00 UTC，51c34dabd477da4f9e9ff79c48dafa526befc47f。规则blob均未变：公根b9484a599d60e395cafa7258690df32bca330fc2、题4efd0d91f756df1546b584bfcb5a0b57dd2a821b、私根f91824ac60d4bc6180e9920d249caacfde83f714。每次pull查差异，至少每小时一次；失败/API读点不算pull，QUEUE原条目正确。

native失效时按根8/17用fresh-head API CAS顺推本会小文本，不用force；失败/API读点不算pull。03:31恢复后两库新tree:0 depth50部分clone/pull均成功，三README未变。凭据仅命令行环境，H<10KB、其他MD<100KB。
R41及符号notes、R42、R43均已推并核远端；先前issue secondary限流已于03:38:29 UTC恢复，#86合并评论7431222741通告b9、R42、R43、c06b及7207，无未发通告。R42本地aedbf83b及03:35本地462d76a4非快进后立即pull --rebase超时，不记成功pull；重复small-generator稿不推，采用global c06b。03:49公库新blob:none depth50 sparse-index clone/pull成功，README未变。每条结论单独推并通知issue，数学持续。
