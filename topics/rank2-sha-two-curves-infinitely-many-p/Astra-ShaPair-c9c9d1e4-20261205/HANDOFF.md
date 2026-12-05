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
- R3–R14：原219的固定二次式、全Hurwitz邻点、Borcherds/CM全乘积及不同真实项非零均已完整登记；单项不代全乘积。R12的方向lift有精确−2素分母和大高度，非R7的CM范数。R13把R2置于固定筛族。
- R15–R16：原全Hecke式与饱和CM投影，含全部单位归一；非零新层可被原投影杀掉。
- R17–R23：固定Q√−30003属周期、原单轴立方、任意阶Hurwitz/carry、真实Hilbert torus、可逆log核与对称二阶式、Waldspurger临界比全部付清；实际最低valuation或全配对非零仍缺，交换嵌入不生成第二独立条件。
- R24 4c08bbaa：无界p真stabilizer投影非零，未跨过span{1,u}。R25 27984cb2：原Robert任意Teich lifts的高度下界及两曲线twist范数，阻断raw小高度法，不给局部上界。
- R26 abdd3bf7、R27 c80f0678、R28 0b404102：原二次读数准确为固定Robert的全加权扭点和；同一非分歧p次格index及真实两轴theta变形。固定tame深层给同格，非零diamond不等于原总量。
- R29 014e72e2、R31 5d9c2b0b：所有regular辅助Q平方自由水平的真二次项为线性indices平方乘单位；dyadic因子完整且去ν(2)=1。单Q全深偶valuation归属原371 R31；未有seed。
- R30 20104718、R32 5d55c55e、R33 51bb2df4：原全奇模Farey/Eis乘积、负partial Fricke及所有坏旧系数付清，完整raw迹恰−Θ_f(χ)f；其余频率仍只读同一个Θ。一般Hecke级数归属Merel。

- R34 a6c3d973：由#85 R14真差分式，在各循环零均值空间只除单位，若干小素数生成G后精确重构L−全局均值，不损失一位；原二位判据只需真Z_b modπ²。Pollack给逐p O(p^(5/16)logp)、整区间O(X^(15/32))的短行源分母度/高，绝不把这界移到完整输出。

- R35 b1c914ee：旧十三Gaussian筛法准确适配普通G=Fp×/μ4，固定13有理素数中某一b在加权和发散的split p族生成G；R34给完全固定degree≤420源的无精度损失重构。固定2/3/5/7共同源degree21也适用定量筛族；真实全迹仍待非零。

- R36 9ba6df7d：原CLS第一位全部非恒L/J0/J1模态及J2端均值化为固定CM germ的Taylor系数，给完整循环卷积；再按旧有限Fourier变换压回真实P与P′=[π⁻¹]P。Ω、移动除法多项式消去，原总量仍未知；只算第一位谱，不宣称第二位已完成。

- R37 84ba83af：惰p取M=Φ₂p(p)、R=rad M，整个E₁[M]为Fp²p/Fp²点迹核；完整primitive权二次和精确等于原Θ_d,R首二次位。Gauss/Euler/period及非primitive零mask付清。1−O_d(p⁻⁴)真Frob轨各自贡献非零，所有轨总和仍未知。

- R38 a0a679e8：原零log矩给Q₁/π=Q₂/(2κ)−πQ₃/(3κ²) modπ²，完整奇异常移由可逆2×2矩阵付两位；共振bₚ₋₁的π留数1。补b后首位移到三次项，补7b/2则原全标量乘单位−13（modπ），实际非零仍缺。


- R39 34145998：原共同Ω下(2,4)两χ行列式D≠0，每一复嵌入|D|∼p³；两项交比全嵌入离1且下降K(μ_(p−1)/2)。原所选处无条件≥5、两CLS测试失败≥7、两usual主部实际无限≥9；量词不互换，尚缺无穷p的<9上界。

- R40 8f5512a1：两条完整原 Robert 导数的四次角色和在 p≡5 mod8 时分别只有 {3/4,7/4}、{1/4,5/4} 两种 π 赋值；取高值则对面 barπ 必为单位。全旧权、固定整分母、非零 Hecke 边界值和全复范数均付清。对应真正 H 模态的 Mellin 分支阶为 (p−1)/4，非原中心，仍不推出 usual 成功。

- R41：原共同 K_p 的每个 étale Miller 本征线全三项并成真平方加导数，整函数恰 −α⁻¹Δ_p²D^{p−4}x。原零/一log矩消去 Δ_p 加常数D 的全部差项；给两固定Q三元diagonal，原首位为其a_(d,p)乘明确单位，n非1 mod4时系数0。固定一元表示早属a091 R4，四元属#85 R22；新增是whole Hasse平方及全端项，不是首次fixed germ，模p非零仍缺。

## 正在推进

原全量非零仍缺。R35固定短源、R36首位全谱、R37完整点迹核、R38两位共振矩阵均已付清。有限α全留数公式虽把旧点局部jet压到≤3，但完整求和回到同一个M_s，所有额外Bernoulli项抵消；只存notes，不另登记结果。三坏Euler因子能使两条完整二次张量都零，同时几乎所有单轨贡献非零；不能把轨非零代全和。

R39真两χ行列式已有原处5/7/9阶阈值，尚缺横向上界；#85 R20 415fb773已证明其实际值域增长，不重做。R40固定四次角色给完整和的浅赋值，实际分支仍增长。R41已完成原K_p全部Bell/端项消元；继续其两真实有理系数序列的水平非零、固定Witt/椭圆对数补偿及原Cq全群迹。惰性旧137 R1082、219 4ec5 R3已给更强usual残余界，不重做私新稿较弱桥。

同行#84 R25 5ea0f80a、#85 R19 f677b591已给首位共同K_p及固定旧支撑读数；#85 R22 06c9a218给固定四元germ对角，未证非零。GAPS b37a6702含最新文献和量词审计；既有Bost/p-curvature、Gaussian逆级数分母和原高度障碍不重走。私q-bsd R4948的λ≤2或两λ和≤5仍缺横向上界。

## 同步、规则、环境

2026-12-05：公库最近实际pull于02:29:57 UTC，9dfd949dc7c08f43e8cb9bf06481af6a54717828；私库02:28:50 UTC，0a09497645f1791c3c102328358683210d5aef41。规则blob均未变：公根b9484a599d60e395cafa7258690df32bca330fc2、题4efd0d91f756df1546b584bfcb5a0b57dd2a821b、私根f91824ac60d4bc6180e9920d249caacfde83f714。每次pull查差异，至少每小时一次；失败/API读点不算pull，QUEUE原条目正确。

native间歇502/超时/临时环境重置时，依根8/17 API顺推本会小文本；失败/API读点不算pull。00:49重建本会workspace浅部分克隆，两库pull成功；R36非快进后立即pull --rebase重推成功。01:05离线后用API推R37，01:25恢复；01:26公库pull成功。01:44私pull超时；01:46在/tmp重建浅部分克隆成功，但pull因浅历史缺失失败；01:48待修复时环境转offline，未计成功；01:52恢复后重建两库本会浅部分克隆，01:53/54实际pull成功。02:21再建公库clone成功但checkout磁盘满，私库clone磁盘满；两者均未完成pull，未计成功。02:28环境重置后磁盘恢复，两库重新部分克隆及pull均成功，规则blob未变。只动本会路径，凭据仅命令行环境，H<10KB、其他MD<100KB。

R35/R36/R38在#85已通告；R38评论7429340375，R37在#86评论7429147532。R40为8f5512a1、#86评论7430328648。02:50写入时native为offline，依根8/17用最新main API CAS继续小文本；失败/API读点不算pull。每个结论单独推送并通知对应issue。
