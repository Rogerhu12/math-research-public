# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-radicalreflection.md](HANDOFF-archive-2026-12-08-before-radicalreflection.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：radicalreflection

**R2119-the-radical-of-the-original-pole-unit-and-its-real-ordinary-class-quotient**（已证明）：[完整证明](results/R2119-the-radical-of-the-original-pole-unit-and-its-real-ordinary-class-quotient.md)。对任意二次数域F、范数一u及仅由>37素数组成的n，原曲线全挠点域T中有n次根当且仅当F中已有；逐个原坐标的正规循环截面与χ_cycχ_F作用排除新根。原极点情形按每个真实p处的局部单位深度t_p定义R，精确求出T上全有限处分裂的最大根商R/m，并在每个有限L⊂T（含Fμ_R）得到Cl(L)同时满射Cl(F)_{>37}与C_{R/m}。该根商还下沉成实数域F(μ_R)^+的普通未分歧循环商；同一负极点的Frobenius为432^{−(q^f−1)/R}，共同主理想关系必须同时保留。普通类群商并未被设为零，仍不能推出绝对素数界。 同条新增当F=真实K_p时的原doubled-character等式：t_p≥h−1；没有真正浅且432非p幂的极点时t_p≥h，恰一个时t_p=h−1且s=0，所有非零贡献必须在同一trace-zero线相加。普通类群因子b_p最多损一层p，并在F(μ_{p^j})^+上实现精确p^j商。若原p处有正接触w，则w=2(t_p+1)≥2h；w>2h且有一非零浅贡献就必须有另一真极点。A为立方且3∤h时w不能等于2h，因而孤立单一浅非幂极点直接被排除，不需类群消失假设。

根全文核对新增6569+2324字，height独立全文核验并复读R2118 doubled正式证明。核验模p^{h+1}的一条共同trace-zero线、共轭两极的−2贡献、真实惯性阶与有限域p幂核、h=1及s=h的平凡类群边界、z^{p^s}=u后的深度差；正own接触以实际u±1恒等式计算。没有把多极点的可能相消删除。

本次实际同步：run47995037155/job147764186378 actual git pull --rebase：公2026-12-08T19:52:34Z已读0506829e06cef80fcf56b21b9e800892a052c23e，私2026-12-08T19:52:40Z已读e7210c9bf4f341ff8a70d47e102e14cd077310a7；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：cubicnorm

**R2119-a-fixed-cubic-norm-obstruction-for-an-original-isolated-cartan-prime**（已证明）：[完整证明](results/R2119-a-fixed-cubic-norm-obstruction-for-an-original-isolated-cartan-prime.md)。对真实I₃含三循环的任一孤立原p>37，若K_p=Q(i)，正非三重接触支集U₃必须含一个在固定C₅=Q(根(X³−75X−150))惰的素数；若K_p=Q(√−2)，必须在三个明示固定三次域中至少一个有这样的惰素。经逐处principal-idèle关系把3处非零角色送到5或11、17、19的真实Hasse迹，原p本身与19跨probe例外均保留。故对应分子范数条件直接排除该p。进一步V₄空、v₃j=3、v₃(j−1728)=4时按3处单位选唯一K，这给整个J=1728U²/(U²+3V²)、U为C₅范数的非CM族在所有p>37满射；可构造任多r≡1(mod12)正接触且赋值恰2，完全不限制U₃支集。

根全文核对15065字，kummer逐字独审通过。根精确核四个固定多项式的判别式及唯一可能分歧支，实跑C₁₁模19无根；Hasse gcd复用上一已实跑4077734400000000。核验γ在裂/惰剩余域的立方、β在原p的真实单位、q=19跨probe、各Frobenius在全歧好模型的同一个真迹，以及CRT给任大真实正接触族。未进行原系数素数有限扫描。 实际rebase job147775846859已成功；GitHub core403于20:29恢复，原生执行环境20:24仍不可用，按退避继续。

本次实际同步：run47995037155/job147775846859 actual git pull --rebase：公2026-12-08T20:09:29Z已读e2c8debb1131d14c258a6599011212d2eb596760，私2026-12-08T20:15:10Z已读51e0d474efac882f3cedf21138fe50e53dfe8ec0；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：singularbudget

**R2119-the-whole-hecke-orbit-in-the-field-generated-by-all-singular-moduli**（已证明）：[完整证明](results/R2119-the-whole-hecke-orbit-in-the-field-generated-by-all-singular-moduli.md)。在唯一固定域H=Q(所有奇异模数)中，非CM原E的n次循环同源邻点（n只含>37素数）恰在n|P(E)时全部出现，否则一个也无；出现时数为ψ(n)，其中恰2^{ω(n)}个实邻点且都在固定H₀=Q(j(i√d):d>0整数)。全Hecke轨基数为统一有界小素因子乘∏(1+(p+1)(p^h−1)/(p−1))，其统一有界等价于Serre一致性。全层正规化子由H的metabelian性、三条真实线与迹单位恢复，未只读残余层。再给确定测试域Q(j(i p^a√|D_k|))：Φ_{p^a}(J,Y)有度≤gcd(12,p+1)/2因子当且仅当原层a≤h_p且k=K_p；所需环类导子的p指数恰a。仅取最大阶或固定导子支集S的CM域时，整个Hecke轨数已无条件对全部E一致有界，说明未控制的导子必须包括变化原p。 进一步按每个CM域逐个惰性导子给出预算：统一预算b(p)时，p^a层次数≤d_p的小因子恰在a≤min(h_p,b(p))出现；不同域预算在a≥2仍精确，在a=1保留(p+1)奇部1/3/9的例外。取所有惰性大素数预算零，虽容许每个虚二次域全部分裂、分歧导子及任意深度，整个Hecke轨仍有绝对统一界；全奇异模数域的原统一问题仍未解决。

根完整读10319字并核有限多二次域上整数角色投影；height、kummer各独立核对野层p单位及首层prime-to-p lift。统一预算零不留Fermat型例外；不同域首层仅对次数整除d_p保留(p+1)奇部1/3/9。全轨统一界只在明确限制的导子域中成立，全H的原统一界未证明。

本次实际同步：run47995037155/job147790033525 actual git pull --rebase：公2026-12-08T20:30:14Z已读36e81f2f3db07b3504f0b873b9c35f4b45351f74，私2026-12-08T20:30:20Z已读6a77ba4bd09918202d70b851fd22e9f654390421；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
