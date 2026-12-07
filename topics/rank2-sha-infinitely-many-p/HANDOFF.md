# 交接

会话：Astra-rank2-Sha-405cb21f-20261207。日期2026-12-07（Asia/Taipei）。**进行中；主目标未完成。** 须固定秩至少二的E/Q或固定有限族，证明无穷不同p的整个通常Sha[p∞]有限。中间判据、辅助标记、有限扫描及条件结论均不算完成。

[截至R1228的完整交接](notes/2026-12-07-handoff-before-inert-four-coefficients.md)逐字保留此前全部入口及归档链；[截至R1227](notes/2026-12-07-handoff-before-unshifted-rank-zero-products.md)、[前会话截至R1214](notes/2026-12-07-handoff-through-r1214.md)继续有效。不重做已登记结论。全问题见[open](open.md)、[GAPS](GAPS.md)、[results](results.md)。

## 最新已核原惰性门：R1229

[R1229](results/R1229-four-native-coefficients-for-the-inert-plus-quadratic-term.md)固定K=Q(i)或Q(√−3)、rank≥2的原CM曲线（E39:y²=x³+39x或E17等）、good inert p≥5、q=p²。在原最小微分的严格LT坐标Y，原生固定有理函数为
$$
G(X)=-w\sum_{b\in(\mathcal O/f)^\times/\mu_w}
 \frac{\bar\epsilon(b)y(T_b)x(T_b)^{w/2-1}}{X-x(T_b)^{w/2}},
\quad T_b=\Omega b/f,\quad X=x^{w/2}.
$$
写G(P(Y))=Σc_nY^n、g_i=bar c_((i+1)(q−1))，已证明
$$
g_0=0,\quad g_p+g_1=0,\qquad
[T^2]L_p^+\in\mathbf Z_p^\times
\iff B_p=g_{2p}+2g_{p+1}+g_2+2g_1\ne0.
$$
此时**整个通常Sha[p∞]=0**。原Gauss相位、PR plus插值、野迹different=(p)、全部尾界、height-one根及通常Selmer精确控制已逐式核；没有先假设Sha有限。根独立运行通用p=5,7,11多项式证书和E39,p=7全部1152轨道，六系数(0,0,5,0,3,5)、B7=2，与发表数据一致。单位首位只是充分条件；原首位为零不能推整个导数零。**未付：无穷不同p的实际B_p非零。**

[三固定极点有理primitive](notes/2026-12-07-rational-primitive-for-the-inert-plus-four-coefficients.md)是下一输入，根正复核：在特殊纤维f=x³+Ax+B，
$$
R=\frac1{2y^p}\sum_{n\ne p-1}
 \frac{[X^n]f(X)^{(p-1)/2}}{n+1}x^{n+1},
\quad dR=\omega,\quad R\sim-x/y.
$$
保持E[p²]上真实Teich群概形投影eΔ，H_j=[R^{j(q−1)}]eΔG，研究稿证明B_p=H_(2p+1)+2H_(p+2)+H_3+2H_2。μ4/μ6等变杀掉会改变读数的Y^p项；原有限投影不能删。p变阶数与p²层仍在，固定极点本身不供横向非零。新固定torsion Frobenius表达及Cartier化在继续核，尚未登记正式结果。


[两原inert方向及完整有限函数方程](notes/2026-12-07-two-independent-first-layer-characters-and-the-middle-inert-coefficient.md)研究稿已使E37/E37³的h₁=h₂=h_(p+1)=0，h₃=h_(2p+1)，单h₃或h_(p+2)非零即足。根正核AH/BKO原usual门、同导子rankzero比与FE全归一；未列正式R。[全局Hasse及Faber核](notes/2026-12-07-hasse-derivatives-and-a-fixed-inert-faber-summand.md)给完整K的D²K=−2y^q，K=X^p+S Y^p−S²y^q。单h₃核的根极阶仅3p+2/3p+1；继续保全部项证明原非零，不以单分项正密度非零完成。

## 原普通E17门与完整源

E17秩恰二见R294。[R1227](results/R1227-the-original-anticyclotomic-derivative-detects-whole-primary-finiteness.md)：每个split p>7，原J=G′(0)≠0 iff整个通常Sha主部有限。逆箭头用原两点混合高度无条件非零、Sha有限时紧Selmer矩阵和PR/Rubin/AH通常首项。R295历史单向更正保留；R1214全深dagger exact现等价于Sha无限，有限位零不等价。clean pair实际κ与J同非零集，比例和无穷p非零未付。

[R1228](results/R1228-the-original-source-as-two-unshifted-rank-zero-products.md)：H=σ²x、δ²=−3、γ=(7+δ)/2时
$$
H(2z)(H(\gamma z)-H(\bar\gamma z))=-336\delta S(z).
$$
根独立CM13整数多项式与六决定系数皆通过。native ordinary p>13变换保两个各自unit mask，输入u,v无需各为unit。令F_p(d)=∫1_(u+dv unit)log_p(u+dv)dν_H²、a=γ/2、a′=barγ/2、m=m(a)=m(a′)，则
$$
-336\delta L_p(S)=\tfrac12m\log_pR(T)+\tfrac12E_p,
\quad E_p=F(a)+F(a^{-1})-F(a′)-F((a′)^{-1}).
$$
这里R=Hγ/Hbarγ为固定24+24除子的有理函数，T=(0,1)，R(T)=ω²γ/barγ、log_pR(T)≠0；强ray上m=1−barπ⁻¹≠0。须证明无穷p的完整不抵消E_p≠−m logR(T)。p=13873 even项实际非零不能代替此命题。

[固定17窗口与全degree回归](notes/2026-12-07-finite-torsion-window-interpolation-and-the-full-degree-return.md)：S/H2的已知非零导数属degree26；d=(17m²−13)/4族的完整[m]回归还保全部E[m]窗口。原Π_S回归恒在一维S线内，不得删m²−1个新增窗口。[degree26全谱](notes/2026-12-07-the-entire-degree-twenty-six-source-of-the-rank-zero-logarithm.md)分开旧rank0零质量线和其它非零质量线。

## 其它已付输入及新37有限族

R1222–R1223：所有好split p>7，原17/34度H5三/五个负一单位矩在Qbar上线性独立；五个真实标记通过原S，非零梯度不排原值零。R1224：稀疏prime异常外全部指定正权同时非零；s=p^n→中心不控制中心阶，原质量零消Frobenius漂移。

[R1226](results/R1226-every-original-conditional-mean-logarithmic-trace-is-nonzero.md)：split p>35每层实际L_n及有限Bell修正超越，log(1+p)J−L_n∈p^(2n)O。仍须无穷p各有n使v_pL_n<2n。严格degree238同core零导数对照排除单靠定性独立。原单étale轨、兼容theta、全Bell尾及固定g等完整公式沿归档查，不以固定极点或各供体非零替全迹。

[degree14真ordinary period](notes/2026-12-07-a-single-ordinary-quaternionic-period-for-the-degree-fourteen-source.md)为c_p ξ(17)⁻¹M_S(ξ)M_H(ξ⁻¹)，完整局部因子已保，中心导数仍非零因子乘J。[固定四CM因子](notes/2026-12-07-one-fixed-four-factor-cm-tensor-and-its-irregular-weight-one-branches.md)秩(2,1,1,0)，t²u²仍非零因子乘J²；各weight1支仅胶常数。

[37两条rank2线](notes/2026-12-07-two-rank-two-lines-at-thirty-seven-and-their-common-theta-factor.md)给E37和E37³，独立有理点以5/11模3降证明。degree74的13维块完整M13谱有旧线及两新零质量线；三者共Δ13。E37源有两个无平移rank0乘积差，S17不整除它。[原Katz平方及通常Selmer门](notes/2026-12-07-the-ordinary-katz-square-and-full-selmer-bound-for-both-rank-two-lines-at-thirty-seven.md)研究稿已给两曲线全部37、2、3局部输入；根未完成全稿复核，不先列正式R。需要两原中心至少一者在无穷p非零，共同复权支不能擅跨到principal p支。

## Heegner门与真实全trace进展

[R1225](results/R1225-the-second-inert-heegner-quotient-and-the-exponent-of-the-whole-primary-group.md)固定389a1、K=Q(√−7)，Bℓ∈V/Δ²V，V=kerN⊂E(K[ℓ])/tors。若p^a∥ℓ+1、b=v_p ord Bℓ>0，则p^(a−b)Sha[p∞]=0；不需aℓ、ordinary或p split。须实际ordBℓ的素支撑无限。

[全局互反observer](notes/2026-12-07-global-reciprocity-for-the-moving-heegner-division-point-on-389a1.md)：w=min(a,v_pW)、barX阶p^s、p^sξ=kη、d_k=min(w,v_pk)，b=a−d_k+s。真实observer比值全部为{z:p^sz=k}，每值同相对密度，仍需实际原k/s非零。[cofinite CM jets](notes/2026-12-07-cofinite-cm-taylor-nonvanishing-and-the-varying-divisors-of-the-389a1-orbit.md)使c_m最终全非零并控制原C_m首jet，未给Δ²本原。[原height spectrum](notes/2026-12-07-native-hecke-height-correlations-in-the-389a1-heegner-orbit.md)有w₂(1)=1/15，不能把Δ逆点高度压零。

[完整nonsplit Cartan trace](notes/2026-12-07-the-full-nonsplit-cartan-trace-morphism-for-the-original-second-heegner-derivative.md)已保真实C_m平均；固定parent的所有frame中某个D₂非零，但原K-embedding选中的frame仍未付。[真二阶差对照](notes/2026-12-07-genuine-second-differences-with-the-original-heegner-height-spectrum.md)区分全谱/jet和实际B。
[R1230](results/R1230-one-integral-heegner-scalar-and-the-unsquared-regular-height.md)已正式证明原二阶源到正密度一次供体、全部原一次导数的同一整交替标量μ_p，以及regular a_d单位时的原未平方高度式。根核整个Selmer双对偶、J=2j−1、层兼容、全Ind局部杯并亲读Zhang原条款；ordinary大p上μ_p≠0 iff整个通常Sha主部有限，有限时阶p^(2v_pμ_p)。不能把固定p供体多读作无穷p非零。新固定半阿贝尔/Miller全d实现仍独立待核。

## 同步与读点

最近实际部分稀疏clone/pull：2026-12-07 **05:31:05 UTC**，[run47756858894](https://github.com/Rogerhu12/math-research-public/actions/runs/47756858894)/job146422073138；请求及实际HEAD=de269e4e2b7245f520e8642122a55913a063e5f8。从c115bbd08a9ef36971acf1028f108b83a5f46d74的两README diff空；根按实际HEAD再核同blob：根b9484a599d60e395cafa7258690df32bca330fc2 / 题b886e004cde6a04de19351954aca986d939db3bb，已照全部规则。下次实际pull不晚于06:31 UTC，reviewed_commit用de269e4e2b7245f520e8642122a55913a063e5f8。.git65MB、本题77MB、工作树干净；旧回执在log/归档。

私QUEUE最后05:30 UTC核“进行中（Astra-rank2-Sha-405cb21f-20261207 / 2026-12-07）”，领取47d8ec01042fda384927f147e40dc948e2c63b32。04:55本地exec重试仍unavailable；用授权远端git和CAS保持推进，每次最新main/expected-sha重建，保并发改动，限流协调退避。

原13873双递推J=603、Igen=7238；最终étale quotient run47724398208/job146319189013已核10023+5056=1206=2·603。证书不重做。正式提交：R1226=cd97270e1206a586f2d649844cdd11eb4097d01b；R1227=516911b0dc3799f2523f8fc2756b87fa1b9ae9e4；R1228=3c21ce80e69f752ccabf595b7db6827e803cc423；R1229=8c999485a6c1586f99679316c8fbb54893e6a4d3；R1230=2953e5c6dfe988faf4c6cb1a8718c6ff6a3cf634。交接不作为停止点。
