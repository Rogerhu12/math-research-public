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

- R34 a6c3d973、R35 b1c914ee：原Gaussian迹在零均值循环只除单位重构；Pollack短源界不移到完整输出。准确适配旧421 R43后，十三固定小素数之一在加权发散split族生成Fp×/μ4，固定degree≤420源已付；完整迹非零仍缺。
- R36 9ba6df7d：原CLS首位全部L/J0/J1模态及J2端均值给固定CM germ完整卷积，旧pole Fourier压回真实P/P′；第二位谱未宣称。
- R37 84ba83af：惰p的整个E₁[Φ₂p(p)]精确为点迹核，完整primitive二次读数含全Gauss/Euler/period及零mask；几乎全部单轨非零不代全和。
- R38 a0a679e8：真实零log矩和共振bₚ₋₁留数给原两位整可逆传输；补b移首位到三次，补7b/2使完整量乘单位−13，横向非零仍缺。

- R39 34145998：原共同Ω下(2,4)两χ行列式D≠0，每一复嵌入|D|∼p³；两项交比全嵌入离1且下降K(μ_(p−1)/2)。原所选处无条件≥5、两CLS测试失败≥7、两usual主部实际无限≥9；量词不互换，尚缺无穷p的<9上界。

- R40 8f5512a1：两条完整原 Robert 导数的四次角色和在 p≡5 mod8 时分别只有 {3/4,7/4}、{1/4,5/4} 两种 π 赋值；取高值则对面 barπ 必为单位。全旧权、固定整分母、非零 Hecke 边界值和全复范数均付清。对应真正 H 模态的 Mellin 分支阶为 (p−1)/4，非原中心，仍不推出 usual 成功。

- R41 78f8cb54：原共同 K_p 的每个 étale Miller 本征线全三项并成真平方加导数，整函数恰 −α⁻¹Δ_p²D^{p−4}x。原零/一log矩消去 Δ_p 加常数D 的全部差项；给两固定Q三元diagonal，原首位为其a_(d,p)乘明确单位，n非1 mod4时系数0。固定一元表示早属a091 R4，四元属#85 R22；新增是whole Hasse平方及全端项，不是首次fixed germ，模p非零仍缺。

- R42 63e91ff5：整算子U_p²(8a_pD^(p−3)−5D^(2p−4))的原值模p²，与D^(p−1)f_d(O)/p²相差同一单位；四矩的二/三次系数同为6，保原两位完整判据。作用前的全好开集整性已付，仍需无穷p非零。

- R43 392ed0a8：惰p上四个真高坐标a=3/7/11/15以整插值恢复原h_p modp⁴；同一四行的两曲det经固定h₃归一为非零有理数，基线v≥5、双坏v≥7。全窗口坐标整性、高anchor单位和Euler正性主指数均付；每p非零不供统一上界。

- R44 e06d6a04：普通加法Miller谱逐项等于固定素于p的[N]覆盖上H_d∈Q(E)的p次幂；两完整原行的whole-period Hankel在density-one split p均满秩，且8deg(H137/H219)(L−1)<p−2B时两条L列合并真满秩。保留a091R7固定dual函数及母58b的计数优先权；完整CLS仍含全部B0/B1/B2权与移动log，未证非零。

- R45 a9d09897：对两条真实g_d、每个u≥1，在density-one split p上2m原Hankel的Smith恰(1^m,(p²)^m)，m=(p−1)/4。完整二层谱det=unit·F_d(Z)^p，F=B0B2−B1²∈Q(E)有真单极；primitive旧FFT与y权的共同非零给证明。真p!行列差商整性和原首块unit后Schur已付；非线性逐块unit不推出原中心总和非零。

- R46 bf52da54：原Θ_{d,p²q}的wild/tame uv精确为−Ω_d/(4P_d⁺q)(1−ε/barπ)·Σ_{u,v}λ_q(Nu)ℓ(v)g_d(C_u+vQ)，固定前因子是p单位。旧Gauss τ_f=−f、p²两Gauss约消、全部lower与两轴加减均付；私MT R88明确覆盖M含p，真uv非零即usual有限。完整q-norm一阶和的无穷p非零仍缺。

- R47（本次提交）：R46原uv再精确为+Ω_d/(4P_d⁺q)(1−ε/barπ)·Σ_uλ_q(Nu)K_{d,p}(C_u)，K=barU_pD^{p−2}g_d∈Fp(E)。完整formal log矩与原低质量消p²误差；K在每个固定旧极恰有2p−1阶，移动p²点格全部消去。完整q一阶仍待非零。

## 正在推进

原全量非零仍缺。R46真uv的一阶q-norm与原低中心继续。有限α全留数公式虽把旧点局部jet压到≤3，但完整求和回到同一个M_s，所有额外Bernoulli项抵消；只存notes，不另登记结果。三坏Euler因子能使两条完整二次张量都零，同时几乎所有单轨贡献非零；不能把轨非零代全和。

R39真两χ行列式已有原处5/7/9阶阈值，尚缺横向上界；#85 R20 415fb773已证明其实际值域增长，不重做。R40固定四次角色给完整和的浅赋值，实际分支仍增长。R41已完成原K_p全部Bell/端项消元；notes已证两真实a_(d,4h+1)全体严格交替号及显式完整标量下界，但正性不排模p整除。R44/R45已付真实第一、二层rank/Smith；继续原中心约束与这些完整块的关系及原Cq全群迹。惰性旧137 R1082、219 4ec5 R3已给更强usual残余界，不重做私新稿较弱桥。

同行#84 R25 5ea0f80a、#85 R19 f677b591已给首位共同K_p及固定旧支撑读数；#85 R22 06c9a218给固定四元germ对角，未证非零。GAPS 88361124含最新文献和量词审计；既有Bost/p-curvature、Gaussian逆级数分母和原高度障碍不重走。私q-bsd R4948的λ≤2或两λ和≤5仍缺横向上界。

BFKS已刊Th1/4加R35五候选构造已给同一个polylog小b同时生成tame及principal units；原usual∞时单位measure可整除(1−[b])⁴，见c06b428b的simultaneous-generator笔记。随后#84 R32 46fab499给整dyadic区间共同polylog小β和完整annulus整除，正在核对原输入；全det分母/横向非零仍缺。

## 同步、规则、环境

2026-12-05：公库最近实际pull于03:59:26 UTC，6ca14fd5dedd9c34cb5c18855293328d614a86e3；私库03:32:00 UTC，51c34dabd477da4f9e9ff79c48dafa526befc47f。规则blob均未变：公根b9484a599d60e395cafa7258690df32bca330fc2、题4efd0d91f756df1546b584bfcb5a0b57dd2a821b、私根f91824ac60d4bc6180e9920d249caacfde83f714。每次pull查差异，至少每小时一次；失败/API读点不算pull，QUEUE原条目正确。

native失效时按根8/17用fresh-head CAS顺推本会小文本，不用force；API不算pull。R44 e06d6a04、R45 a9d09897均native遇非快进立即rebase、核规则再推成功，远端逐字一致；#86通告7431466002、7431505912，#84交叉7431546629。04:15/04:23/04:30执行端502，04:23 API公07bf04a2/私2c32c573只记读点，三规则blob未变；R46 bf52da54 CAS推送并逐字核，#86评论7431902764；#84评论7431902940登记真实native jet image分工。退避恢复原生pull。凭据仅命令行环境，H<10KB、其他MD<100KB。数学与提交继续。
