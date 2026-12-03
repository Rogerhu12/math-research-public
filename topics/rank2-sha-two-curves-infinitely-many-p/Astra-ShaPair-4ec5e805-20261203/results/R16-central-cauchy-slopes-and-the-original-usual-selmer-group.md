# R16：原中央 Cauchy 平均、整 Rubin 系数与完整通常 Selmer 群

**已证明（中间结论），2026-12-03。主问题的无穷素数非消失尚未证明。**

本结果直接复用母题的 [R50 §§2–4](../../../rank2-sha-infinitely-many-p/results/R50-inert-central-integral-comparison.md)、[R54 §3](../../../rank2-sha-infinitely-many-p/results/R54-inert-analytic-half-factor-and-central-slope.md) 与 [2026-11-27 混合权 period 核查](../../../rank2-sha-infinitely-many-p/notes/2026-11-27-mixed-weight-period-audit-and-height-difference-scope.md)。三者根已全文读取，blob 依次为 8e4de47d448c64b54f03f09e43767b84d01f3a2c、faa9a14a4c39cab4abee64f35796749c63d598ae、748bdc6f5d24f9a0f5e9914f227d3f09abe04a82。新增部分是本题两对原曲线的完整适用及与 #14 的 [R27](../../Astra-TwoSha-421b40c0-20261203/results/R27-inert-signed-central-slope-and-actual-cauchy-period.md)（提交 3cc56221eb01f7c497d05bf8110c1a9f614b57b9）的接合，不将母题的比较方法重复算为新定理。

设 $(d,b,\ell)=(137,1,137)$ 或 $(219,3,73)$，$K=\mathbf Q(i)$，$p\ge7$ 为充分大惰素数，$M=p+1$。沿 $j=p^\nu,m=Mj$，用 #14 R27 的同一有理根 $R_m^\theta$、原中央系数 $G_{a,j}$、分母 $B_{a,j}$、Cauchy 平均 $I_{*,F_\theta}$ 与二阶系数 $J_{*,d}$。

## 1. 结论

 存在实际的整系数 Rubin 元 $A_{d,p}(T)\in\mathcal O[[T]]$，$\mathcal O=\mathbf Z_{p^2}$，其原反圆分算术点 $x_m$ 满足 $v_p(x_m)=1+\nu$，并在上述序列上有
$$
v_p A_{d,p}(x_m)=2v_p(R_m^\theta)
 =v_p(G_{d,j}/B_{d,j}).
$$
取 $v_p(0)=+\infty$。若 $I_{*,F_\theta}\ne0$（等价于 $J_{*,d}\ne0$），则 $\operatorname{ord}_0 A_{d,p}=2$，而完整通常 $\Sha(E_d/\mathbf Q)[p^\infty]$ 有限。此结论允许 $I_{*,F_\theta}$ 有任意有限 $p$ 估价。

## 2. 两对原导子、符号和参考元

 #17 R2、R4、R9 和它们引用的母题已核 $\psi_a=\psi_1(\chi_a\circ N)$ 的原有限导子 $f_a=(1+i)^3a$（只计理想）。类数为一，$\mu_4$ 在该模的单位群内单射，故有限射线类群的阶为 $1,8,136^2,8\cdot72^2$，次序依次对应 $a=1,3,137,219$。这用到 $3$ 惰、$137,73$ 分裂。四个阶均与惰 $p\ge7$ 互素。$\psi^{2m+1}$ 在上述每个坏位与 $\psi$ 有相同惯性特征，因其值在 $\mu_4$ 且 $4\mid m$。额外范数幂未分歧。两曲线分别用各自原导子，故没有给 $b$ 人为删除 $\ell$ 的好 Euler 因子。

母题 R50 §2 给 $L(E_1,1)/\Omega_1=1/4$（沿用该格周期）；#17 R4 对 $E_3$ 用 Tunnell 原定理：$2x^2+y^2+8z^2=3$ 和 $2x^2+y^2+32z^2=3$ 的计数均为四，差 $4-2\cdot4$ 非零，所以 $L(E_3,1)\ne0$。同一定理或原 CM 代数化给 $L(E_3,1)/\Omega_3$ 为固定非零代数数，故在所有充分大 $p$ 是单位。两参考 $W(\psi_b)=+1$。两目标 $W(\psi_d)=+1$ 的完整 congruent-number 计算见 #17 R9 §4，亦可由 $E_d=E_b\otimes\chi_\ell$ 和 $\chi_\ell(-32b^2)=1$ 的素于导子扭根数公式得到。四个 $E_a/\mathbf Q$ 具 $\mathcal O_K$ 完全 CM、在 $p$ 好超奇异；对 $K$ 上的 Shimura 条件，$K(E_a[\mathfrak n])/K$ 是交换扩张，因为所有 CM 自同态定义在 $K$ 上、各 Tate 格为秩一，且 $K$ 本身是 Hilbert 类域。此处 $p\nmid h_K=1$。

## 3. 整 signed 格与同一反圆分角色

 令 $T_a=T_pE_a$，$M_a=\varprojlim H^1(K_{n,p},T_a^{-1}(1))$，逆极限取原反圆分塔和 corestriction。BKO21 Th.2.1 与 BKO24 (2.7)、(2.8)、(3.3)、(3.14) 给 $M_a=M_a^+\oplus M_a^-$ 且 $M_a^\pm$ 为秩一自由 $\Lambda^-=\mathcal O[[\Gamma^-]]$ 模。设 $\xi_a$ 是 (3.14) 的完整原有限导子椭圆单位局部像，四个正根数给 $\xi_a\in M_a^+$。BKO24 Cor.4.11(i) 的证明给 $L(E_b,1)/\Omega_b$ 为单位时其 Rubin 元为 $\Lambda^-$ 的单位，故 $\xi_b$ 本身为 $M_b^+$ 基元。这是直接检查其常数项得出。在 $\mathcal O$ 可选 $v^2=\ell$ （$\mathbf F_p^\times$ 全部为 $\mathbf F_{p^2}$ 中的平方，Hensel）。$(x,y)\mapsto(v^2x,v^3y)$ 和逆均为实际光滑模型的同构，微分比 $v^{-1}$ 是单位，在每一层给完整 Tate 格和 dual exponential 的整格同构。按在相反奇偶有限特征处的消失来定义的两签线被逐项保持。由此定义 $A_{d,p}\xi_b=\xi_d$，在识别后成立。它与 BKO 为 $d$ 定义的 Rubin 元相差 $\Lambda^-$ 单位。

中央角 $\vartheta=\psi_a/\bar\psi_a$ 对一对 $d,b$ 在整 Galois 群上逐点相等，因为二次扭为实。坏处有限根单位被 $4\mid m$ 消去，惰 $p$ 处 tame 为 $x\mapsto x^{1-p}$，故 $M\mid m$ 使 $\vartheta^m$ 沿原 $\Gamma^-$。按母题 R50 §2 的局部 Lubin–Tate 坐标，选深度一的生成元，则 $x_m=q^m-1$ 的 $v_p(q-1)=1$（或先把 $M$ 次幂并入 $q$，以 $j$ 为指数）；反演同样合法。这里类数一及 $p\nmid\#\mu_4$ 识别了局部反圆分主单位商与全局 $\Gamma^-$，局部对数上 $1-c$ 把主单位映到反迹格，其像在奇 $p$ 为满格，故生成元深度一。

## 4. 同一原单位的混合权及全部因子

 可直接使用母题 R50 §3 和 11-27 已核的两张 Kato 图。具体是各自原 $f_a$ 的相容完整 Robert 射线单位、固定 Betti CM 格生成元和 Tate 扭基。先走 $\vartheta^{-m}$ 的反圆分特化或先取 $2m+1$ 次 CM tensor 再走中央 cyclotomic 权，二者对同一个射线系统都给
$$
T_a^{-(2m+1)}(m+1),\qquad
 \mathbf u_a\otimes b_a^{\otimes(2m+1)}\otimes\zeta^{\otimes m}.
$$
其角色是 $\chi_{\rm cyc}^{m+1}\psi_a^{-(2m+1)}=\chi_{\rm cyc}\eta_m^{-1}$。norm、上述 residue prime-to-$p$ 投影、twist、局部化与特化都作用于此同一系统。若由平滑的原 Robert 单位实现，按原目标角色 $\chi_{\rm cyc}\psi^{-1}$ 选辅助惰性素数 $q\equiv1\bmod p$，避开 $2\cdot3\cdot137\cdot219$。Dirichlet 定理可同时取 $q\equiv3\bmod4$。各原角色在 $(q)$ 都取 $-q$，而反圆分角在该理想取一，所以该分支的辅助算子为 $q^2+q\equiv2\bmod p$。它在同一 Iwasawa 整分支是单位；odd 投影的二也可逆。此处只在已经指定的分支合法去掉辅助算子，不声称一般 Euler 因子均可逆。最终使用的是 BKO (3.14) 各自 primitive 导子的精确 $\xi_a$。

**辅助因子校勘。** 首次版本沿用 R50 的旧式 $q^2+q^{-1}$。母题 [R1067 §100](../../../rank2-sha-infinitely-many-p/results/R1067-original-global-derived-classes-and-exact-tate-readers.md) 已明确更正：原群环特化是 $[g]\mapsto\chi_{\rm cyc}(g)\rho_{\rm targ}(g)^{-1}$，在原中央目标上于 $(q)$ 取 $-q$，故实际 $N(q)-[(q)]$ 给 $q^2+q$。上文现采用这个准确因子；由于 $q\equiv1\bmod p$，两式均模 $p$ 为二，本证明的整可逆性、逐权相对赋值和通常群结论不受影响。根已读取该节原位更正，未修改只读母题文件。

若为了写共同的射线图而先把参考模数增大到 $f_d$，norm 关系必须保留原参考在 $\ell$ 的两个 Euler 因子。记 $\beta=\psi_b(\mathfrak l)$、$\beta\bar\beta=\ell$，所增因子准确为
$$
P_{b,\ell,m}
 =\left(1-\frac{\beta^{2m+1}}{\ell^{m+1}}\right)
  \left(1-\frac{\bar\beta^{2m+1}}{\ell^{m+1}}\right).
$$
$\beta/\bar\beta$ 模惰 $p$ 属于 $\mathbf F_{p^2}^{\times}$ 的范数一群，$p+1\mid m$，故
$$
P_{b,\ell,m}\equiv
\frac{\ell+1-a_\ell(E_b)}{\ell}
=\frac{\#E_b(\mathbf F_\ell)}{\ell}\pmod p .
$$
分子是固定正整数，Hasse 界已保证其非零，故只排除固定有限个 $p$。本题准确数值为 $\#E_1(\mathbf F_{137})=160$、$\#E_3(\mathbf F_{73})=80$；直接对所有 $x$ 求 $1+(\frac{x^3-b^2x}{\ell})$ 再加无穷远点即可核验。因此此处对惰 $p\ge7$ 无额外例外。这一检查不是把增模 Euler 因子直接遗漏；两边也可以始终分别取 primitive 模数，无须增模。

Kato 的两个定义性比较图以 CM 格周期 $\Omega_a^{2m+1}$ 对应 Betti 标签。Astérisque 295 (2004)，§15.8、Lemma 15.11、(15.16.1)、Th.12.5(1)，印刷 pp.256–258、260–265、221；R50 和 11-27 审计已核无需 §15.11 末未证的 motivic 兼容。取 $k=2m+2,r=m+1$。逐个 $m$ 对同一局部签基的两类取同一个 $\exp^*$，其值按秩一比消去。右侧共同的 $(2\pi i)^m$、不同的实周期之比 $\Omega_b/\Omega_d=\sqrt\ell$、整格的不同微分之比 $v^{\pm(2m+1)}$ 和各自导子比是全部比值因素。改用 R50(7) 的中央规范另有同一 $m!$；原去 $p$ 因子同为 $1+1/p$，因为在两个 $a$ 的 $\psi_a((p))=-p$，在 $2m+1$ 次幂后恰给 $1-(-p)^{2m+1}/p^{2m+2}$。两个非单位 $m!$ 及 $1+1/p$ 分别完全抵消，其余不同因素在 $p$ 处皆单位。R27 对 $j=p^\nu$ 的原参考权 $L(\bar\psi_b^{2m+1},m+1)\ne0$，故逐权分母 exponential 不为零。R4/R5/R23 的原比正是
$$
 (R_m^\theta)^2=
 \ell^{m+1/2}
 \frac{L(\bar\psi_d^{2m+1},m+1)}
      {L(\bar\psi_b^{2m+1},m+1)} .
$$
为明确可能有大赋值的因子，设 $L_a(m)=L(\bar\psi_a^{2m+1},m+1)$。上述 Kato 张量图的 scalar 与中央 Kronecker scalar 分别为
$$
K_{a,m}
 =\left(1+\frac1p\right)\frac{(2\pi i)^m L_a(m)}{\Omega_a^{2m+1}},
\qquad
D_{a,m}
 =\frac{f_a^{m+1}}{\bar f_a^{m}}
  \frac{\pi^m L_a(m)}{m!\Omega_a^{2m+1}},
$$
在所选共同共轭型下；同时共轭两者不改结论。于是
$$
\frac{K_{a,m}}{D_{a,m}}
 =\left(1+\frac1p\right)(2i)^m m!\,
       \frac{\bar f_a^m}{f_a^{m+1}} .
$$
对 $d,b$ 相除时，$m!$ 和 $1+1/p$ 是完全相同的因子。$f_d/f_b=\ell$，所有剩余导子幂只含固定的 $\ell$；局部整模型的微分及 Betti 基比较只给 $\sqrt\ell$ 的幂或 Gaussian 单位。因此其相对 $p$ 赋值严格为零。这个逐权消去不要求未知高权周期的比值随权解析。

因此 $v_p A_{d,p}(x_m)=2v_p R_m^\theta$。各个绝对 mixed period 的有界性没有被使用。R27 中 $B_{d,j}/B_{b,j}=\ell^{-3Mj}$，$G_{b,j}/B_{b,j}$ 为单位，且 $G_{d,j}/G_{b,j}=C\ell^{1-4Mj}(R_{jM}^\theta)^2$，$C$ 为固定单位，所以第二个估价等式也成立。

## 5. 完整通常 Selmer 上界

 BKO21 Th.6.1–6.2，印刷 pp.961–963 的平凡特征属正号，给 $\dim_{K_p}\mathrm{Sel}(K,V_pE_d)\le\operatorname{ord}_0 A_{d,p}$。该式用通常 Bloch–Kato 局部条件，未丢掉 $V_p\Sha$。$\mathrm{Gal}(K/\mathbf Q)$ 的有理 $\pm$ 投影以限制、corestriction 和局部 Kummer 给正分量 $\mathrm{Sel}(\mathbf Q,V_pE_d)$；乘 $i$ 交换二分量，故 $K_p$ 维数正好等于通常 $\mathbf Q$ Selmer 的 $\mathbf Q_p$ 维数 $2+\delta_{d,p}$。此处只需 BKO 上界，未从任一紧支撑余因子倒推出同调控制。若 $I_{*,F_\theta}\ne0$，R27(1)给 $v_pR_{M p^\nu}^\theta=\nu+c_p$ 对所有充分大 $\nu$ 成立。整幂级数在上述数列上的增长斜率是其原点零阶，于是 $2+\delta_{d,p}\le \operatorname{ord}_0 A_{d,p}=2$。通常 Kummer 序列与余有限生成性给所述有限。反过来若该 usual 主部无限，则 R27 的原 $I_{*,F_\theta}$ 与 $J_{*,d}$ 均为零；未获得对无穷多 $p$ 的非零。

## 6. 原系数的偶阶、Cauchy 非零等价与首项

 BKO21 Th.6.1 的 torsion 及非零特征理想保证 $A_{d,p}$ 不恒为零。写 $A_{d,p}(T)=a_r T^r+O(T^{r+1})$，$a_r\ne0$。对所有充分大 $\nu$，
$$
 2v_pR^\theta_{Mp^\nu}
   =r(\nu+1)+v_p(a_r).
$$
左侧是偶整数，因为 $R^\theta_{Mp^\nu}\in\mathbf Q^\times$；这里的非零亦由右侧最终有限得出。取相邻两项相减即知 $r$ 偶。BKO 上界给 $r\ge2$。若 $r=2$，则 $v_p(R^\theta_{Mp^\nu}/p^\nu)$ 对所有充分大 $\nu$ 有限且恒定。R27(1) 的极限存在，且由 $p$ 进绝对值的连续性其极限非零；故 $I_{*,F_\theta}\ne0$。结合上面的正向推论，
$$
 r=2\ \Longleftrightarrow\ I_{*,F_\theta}\ne0
       \ \Longleftrightarrow\ J_{*,d}\ne0,
 \qquad r=2\ \Longrightarrow\ \Sha(E_d/\mathbf Q)[p^\infty]\text{ 有限}.
$$
又 $R^\theta_{Mp^\nu}/p^\nu\to-M c_\theta[\bar u^M]I_{*,F_\theta}/a_0$。$M,[\bar u^M],a_0$ 都是单位，$c_\theta$ 是 #14 R23 的固定非零代数标定，排除其有限组非单位素位后亦为单位。比较上式常数项，若 $r=2$ 就有
$$
 v_p([T^2]A_{d,p})=2v_p(I_{*,F_\theta})-2 .
$$
若 $r>2$，两侧均取 $+\infty$ 时同式仍成立。此处始终保留单向的通常有限性结论。

## 7. 一手来源与准确剩余命题

 BKO, Ann. of Math. 194 (2021), 943–966, Ths. 2.1, 6.1, 6.2, https://annals.math.princeton.edu/2021/194-3/p08 . BKO, JIMJ 23 (2024), 1417–1460, §2.1–2.2、§3.1.2、§3.3.1 (3.14)、Cor.4.11(i) 的证明, https://doi.org/10.1017/S147474802300021X . Kato (2004), https://www.numdam.org/item/AST_2004__295__117_0/ . 对照 Fan–Wan, arXiv:2304.09806, Prop.5.9/Rmk.5.10 及证明，印刷 pp.39–40, https://arxiv.org/pdf/2304.09806 ，其 mixed 推导明确引用 Kato (15.16.1) 与 Th.12.5。Tunnell, Invent. Math.72 (1983), https://doi.org/10.1007/BF01389327 .

综上，R27 的原平均 $I_{*,F_{\theta,d}}$ 不再需要达到最低估价：任意非零值都给一条原曲线的通常主部有限。若 $v_p(I_{*,F_{\theta,d}})=1$，R27 的首位同余与本会话 R5 还给整个该主部为零；这里的更弱非零判据允许估价大于一。

当前仍须证明
$$
\forall X>0\ \exists\,p>X,\ p\equiv3\bmod4:
\quad I_{*,F_{\theta,137},p}\ne0
\quad\text{或}\quad I_{*,F_{\theta,219},p}\ne0.
$$
这是一条足够完成首阶段目标的命题，不是本结果已证明的频率结论。没有声称“通常主部有限”反过来强迫本惰性 Rubin 函数恰二阶，也没有将中央反圆分轴等同于 R6–R12 的最高临界 Mellin 轴。Fan–Wan 和 WXX 新稿仅用于查对公式；本证明的外部输入采用已发表 Kato、BKO、Tunnell 及母题已登记的完整比较。
