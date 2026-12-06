# R1997：原负权四的真三 Selmer、射线类群及三处低点条件

2026-12-06，Astra-serre-272e3495-20261206。kummer 原稿，height 核母稿及局部条件，root 独立核完整论证与主要原文。

## 结论与量词

始终是 R1916/R1967 的同一原负权四形式 \(f_-\)，同一目标扭 \(\chi_{-p}\)，且 \(p>37,\ p\equiv11\pmod {12}\)。下文第一部分给真实辅助三处整有限条件的完整剩余维数，第二部分给它与原低曲线 \(E_4^{(-p)}\) 的实际三扭 Kummer 局部交。二者合起来得到：

1. 令 \(D=\mathbf Q(\sqrt{-p})\)，定义第一部分的准确群 \(C_p\)，则真 \(\pi\)-Selmer 维数为
   \[
   2\dim_{\mathbf F_3}(C_p/3C_p)+2\mathbf1_{p\equiv23\pmod {24}}.
   \]
2. 当 \(p\equiv11\pmod {24}\) 且 \(3\nmid|C_p|\)，有 \(L(f_-\chi_{-p},2)\ne0\)。反向中央零必产生判别式 \(-p\) 或 \(-4p\)、3 全裂的非正规三次数域。
3. 对两条进程，若原中央零，则低曲线存在非零三次 Sha，或其有理自由生成元满足
   \[
   P\in E_4^{(-p)}(\mathbf Q_3)[3]+3E_4^{(-p)}(\mathbf Q_3).
   \]
   当 \(p\equiv23\pmod {24}\) 且 \(3\nmid|\mathrm{Cl}(D)/\langle[\mathfrak q_2]\rangle|\)，前一个障碍已严格排除。
4. 固定素数 \(83\) 的整数证书给 \(C_{83}=1\) 但 R1992 的 \(\epsilon_{83}=+1\)，证明两个真实充分条件并非相同；不据单例推断密度。

本结果未证明这些类群在全体素数上消失，也未证明所有原生成元的三进自由坐标为单位。辅助素数 3 与原变化素数 \(p\) 的严格深度是不同条件。原 R1912 仅覆盖准确的活跃非 CM 一次浅三次支；本结果不自行支付其正 Robert 槽或全部异常曲线的覆盖。

## 核验说明

第一部分的模 \(\pi^2\) 剩余校准以原未扭负根号和 Burungale–Tian Thm. 3.1 定出真实有限平面；第二部分多保留一层模 \(\pi^3\) 才识别出共同的实际三挠 Bockstein 线。局部 Weil 杯积在一次上同调上是对称型，不能套用辛平面任意直线皆零的论证。

root 亲读 [Wiles, Proposition 1.6, pp. 472–473](https://www.wstein.org/edu/Spring2003/21n/papers/Wiles%2CModular_Elliptic_Curves_and_Fermats_Last_Theorem.pdf#page=30)，确认适用于任意奇主有限模及互为 Tate 正交的局部条件；全球不变元为零后，实处、3 处、2 处贡献分别为 \(-1,+2,\mp1\)。root 也亲读 [Kriz–Li, Theorem 2.1](https://web.math.princeton.edu/~dkriz/Eisenstein.pdf#page=7)：其平凡角色支的异于辅助素数的坏素必须在导子恰一重，不能越过原固定 \(E_4\) 的二处二重导子来宣布生成元是三进单位。

来源：母稿 2fb7d76748291d1d99df0571d7837dfb025232f3；桥稿 a3da403f7113903c8f8bcc5013d3e39209fdcba8，83 的短精确证书增补 d1f35eb8ec917abc958aa9b840eb21d01b6400c0。两部分各自的公式编号保持原样。

---

# 第一部分：实际有限平面与类群

令 \(p>37,\ p\equiv11\bmod12,\ D=\mathbf Q(\sqrt{-p}),\ K=\mathbf Q(\sqrt{-3}),\ F=\mathbf Q(\sqrt{3p})\)，记 \(\pi=\sqrt{-3}\)、\(O=\mathbf Z_3[\zeta_3]\)、\(B=K_\pi\)、\(\delta=\chi_D\)。使用 R1916、R1967 的原负权四形式 \(f_-=\operatorname{AI}_K(\psi_0^3\kappa_4^{-1})\)，其中 \(E_0:y^2=x^3+1\)，\(\kappa_4\) 为从 \(E_0\) 到 \(E_4:y^2=x^3+4\) 的六次扭字符，阶三。原形式及其目标扭 \(g=f_-\delta\) 的中心均为 \(s=2\)。辅助系数素数是 3。

3 在 \(D\) 裂。分别以 \(\mathfrak q_3\) 和（2 裂时）\(\mathfrak q_2\) 表示其上一方的素理想。记
\[
 C_p=
 \begin{cases}
 \operatorname{Pic}(\mathbf Z+2\mathcal O_D)/\langle[\mathfrak q_3]\rangle,
        &p\equiv11\bmod24,\\
 \operatorname{Cl}(\mathcal O_D)/\langle[\mathfrak q_2],[\mathfrak q_3]\rangle,
        &p\equiv23\bmod24 .
 \end{cases}
\]
第一行的素理想类取导子二阶中的可逆类。换其中任一素为共轭素不改变所商子群。令 \(k_p=\dim_{\mathbf F_3}C_p/3C_p\)。对 §1 的原 CM 一维格及各处**真整**有限逆像所定义的剩余 Selmer 群，有
\[
 \dim_{\mathbf F_3}\mathcal S_\pi(K,\phi\delta)
      =2k_p+2\,\mathbf1_{p\equiv23\bmod24}.
 \tag{1}
\]
特别是
\[
 p\equiv11\bmod24,\quad 3\nmid |C_p|
 \quad\Longrightarrow\quad L(f_-\chi_{-p},2)\ne0. \tag{2}
\]
反之，原负中心零在此进程迫使存在判别式 \(-p\) 或 \(-4p\)、且 3 全裂的非正规三次数域。没有对任一进程的 \(C_p\) 分布作假设。对充分大的 \(p\)，R1925 将 (2) 转为 \(r_-=0\)。仅在 R1912 的真实活跃浅三次一次块中，负标签被排后才须满足正标签 \(b_{h',2}=0\)。本文没有证明原正标签消失、全体异常排空或此三进筛与另一个二进筛的联合密度。

## 1. 中央 CM 格及扭类还原

用协变行列式为圆分的实现，\(G_K\) 上原未扭中央角色为
\[
 \phi=\psi_0^3\kappa_4^{-1}/\chi_{\rm cyc}:G_K\longrightarrow O^\times.
\]
令 \(T=O(\phi)\)，变化时取 \(T_\delta=O(\phi\delta)\)，并令 \(V_\delta=T_\delta\otimes_OB\)。原 \(\mathbf Q_3\) 二维中央表示 \(\mathcal V_\delta=V_3(f_-\delta)(2)\) 在 \(G_K\) 上是 \(V_\delta\) 忘系数后的表示。其两个嵌入的权为 \(-2,1\)（反约定下同时反号）。复共轭在这一 \(B\)-线上半线性。有限条件在二次限制下有理下降：对局部 \(v\mid3\)，用 \(B_{\rm cris}\) 定义有限核，限制及核限制复合为域次数；在其它有限处同理使用未歧条件。整体有限核的复共轭不变部即 \(\mathbf Q\) 上的 \(H^1_f(\mathbf Q,\mathcal V_\delta)\)。关于 \(B/\mathbf Q_3\) 的半线性下降因而给
\[
 \dim_B H^1_f(K,V_\delta)=\dim_{\mathbf Q_3}H^1_f(\mathbf Q,\mathcal V_\delta).
 \tag{3}
\]

在 \(\mathfrak a=(a)\) 与 6 互素时，R1967 的固定主元式为
\(\psi_0(\mathfrak a)=a\mu(a)^3u_2(a)\) 和
\(\kappa_4(\mathfrak a)=\mu(a)^2u_2(a)\)，其中 \(\mu(a)a\equiv1\bmod3\)。故 \(\psi_0\equiv\kappa_4\bmod3\)。\(K\) 含 \(\mu_3\)，所以 \(\chi_{\rm cyc}=1\bmod3\)。由稠密的未歧 Frobenius，这给整字符同余
\[
 \phi\equiv\kappa_4^{-1}\pmod{\pi^2},\qquad
 T_\delta/\pi=\mathbf F_3(\delta) \quad\hbox{在 }G_K\hbox{ 上}. \tag{4}
\]
\(\kappa_4\) 的核域为 \(K(\sqrt[3]2)\)：六次解扭因子 \(4^{1/6}\) 即 \(2^{1/3}\)。非平凡立方单位根满足 \(v_\pi(\zeta_3-1)=1\)。

在 \(K\) 上对 \(T_\delta\)、每个 \(K_v\) 上对其限制，令 \(H_f^1(T_\delta)\) 为映到有理有限群的全逆像。令局部 \(\mathcal L_v\) 为这个逆像在 \(H^1(K_v,T_\delta/\pi)\) 的像，\(\mathcal S_\pi\) 为相应的全局剩余 Selmer 群。乘 \(\pi\) 长正合列使 \(H^1(T_\delta)/\pi\) 单射至 \(H^1(T_\delta/\pi)\)，有限逆像饱和，故其模 \(\pi\) 也单射。真整体或局部整有限群的自由 \(O\)-秩是对应有理有限群的 \(B\)-维数。其挠群是 \(H^0(V_\delta/T_\delta)/\operatorname{im}H^0(V_\delta)\)。在未扭情形整体及 2、3 处，(4) 的立方字符非平凡，故此挠群恰为 \(\pi^{-1}T/T\simeq\mathbf F_3\)。非平凡性在 2 由 \(v_2(2)=1\)；在 3，\(2\) 在 \(\mathbf Q_3\) 不是立方（单位立方模 9 为 \(\pm1\)），二次扩张后仍不是立方。其连接类 \(g\mapsto(\phi(g)-1)/\pi\bmod\pi\) 恰为 \(\kappa_4\) 的非零 \(\mathbf F_3\) 倍，固定 \(\mu_3\simeq\mathbf F_3\) 后为 Kummer 类 \([2]\)。这里用到模 \(\pi^2\) 而不只模 \(\pi\)。

## 2. 在未扭参考上确定 2、3 的真正局部子群

在 \(v\mid2\) 有 \(\mathcal L_2=\langle[2]\rangle\)。确实 (4) 在惯性上已非平凡，故有理一维 \(V\) 无惯性不变元，\(H^1_f(K_2,V)=0\)；上节的整挠给全部剩余像。这里 \(K_2/\mathbf Q_2\) 为未歧二次，Kummer 空间的两个独立方向为赋值及 \(\mathbf F_4^\times\) 单位。

在 \(v\mid3\)，\(V\) 的两种嵌入中各一正一负，\(H^0(K_3,V)=0\)。Bloch–Kato 的指数序列在 \(B\) 上给 \(\dim_B H^1_f(K_3,V)=\dim_B(D_{\rm dR}/\mathrm{Fil}^0)=1\)（限制系数时为 \(\mathbf Q_3\)-维二）。加上上一节的一份**独立整挠**，\(\dim_{\mathbf F_3}\mathcal L_3=2\)。

为确定是哪一平面，使用 \(w(f_-)=-1\)，其未扭中央值为零。Burungale–Tian, [Thm. 3.1](https://arxiv.org/pdf/2506.03465#page=5) 适用于任意偶权 CM 新形式及任意系数素位。取 \(\lambda=3\)，逆否命题及 (3) 给未扭 \(H^1_f(K,V)\) 的 \(B\)-维至少一。其真整逆像除这至少一份自由秩外，还含 §1 的一份整体 \(\pi\)-挠，故未扭 \(\mathcal S_\pi\) 的维数至少二。另一方面，\(K\) 类数一，\(\mu(K)=\mu_6\)，2 惰而 3 分歧。好素数 \(v\nmid6\) 处真有限还原是未歧 \(H^1\)：惯性作用平凡，整上 \(\operatorname{Hom}(I_v,T)\) 无挠，且 \(T/(\mathrm{Fr}-1)T\) 满射剩余相同商。故所有未扭剩余类均在全局 \(S=\{2,3\}\)-单位模立方中，其基为 \([2],[\pi],[\zeta_3]\)。在 \(K_2\)，\(\pi=1+2\zeta_3\equiv1\bmod2\) 是立方，而 \(\zeta_3\bmod2\) 为非平凡三阶单位。真实 2 条件排除 \([\zeta_3]\) 方向，给
\(\mathcal S_\pi(K,\phi)=\langle[2],[\pi]\rangle\)。
这两类在 \(K_3\) 独立：\(\pi\) 有赋值一，单位 2 非立方。因此它们充满真二维 \(\mathcal L_3\)。\(\pi^2=-3\) 又给
\[
 \mathcal L_3=\langle[2],[\pi]\rangle
 =\operatorname{im}\big(\mathbf Q_3^\times/\mathbf Q_3^{\times3}
             \longrightarrow K_3^\times/K_3^{\times3}\big).
 \tag{5}
\]
\(2\) 生成 \(\mathbf Z_3^\times/\mathbf Z_3^{\times3}\) 而 3 生成赋值部分。故所得平面也确定了剩余复共轭取向，无需猜测高权形式群的三进线。

## 3. 回到原变化扭：两个相反的有理一维剩余模

因为 \(-p\equiv1\bmod3\)，\(\delta\) 在 \(K_3\) 平凡。在 2，\(D/\mathbf Q\) 未歧，\(K_2/\mathbf Q_2\) 已是未歧二次，故 \(\delta|_{G_{K_2}}=1\)。于是在两个坏处都可直接使用同格的原局部条件 \(\mathcal L_2,\mathcal L_3\)。在 \(p\) 处 \(\delta\) 在惯性非平凡，\(K\) 含 \(\mu_3\)，故 \(\mathbf F_3(\delta)\) 和其 Tate 对偶均无不变元；非三局部 Euler 特征给整个 \(H^1\) 为零。余下有限处均为未歧结构。

令 \(L=KD=KF\)。二次限制与 Kummer 理论将 \(H^1(K,\mathbf F_3(\delta))\) 识别为 \(L^\times/L^{\times3}\) 中关于 \(\operatorname{Gal}(L/K)\) 的负部，选一次 \(\mu_3\simeq\mathbf F_3\) 后只余非零标量的自由。由于 2 在 \(\mathbf F_3\) 可逆，两个正交幂等将其分为来自 \(D^\times/D^{\times3}\) 及 \(F^\times/F^{\times3}\) 的共轭负部：在各二次子域的嵌入由该子域到 \(L\) 的固定子群特征识别，二次范数除二给逆。对局部化用各地张量积的所有分量，同样成立。这些 Kummer 根在 \(\mathbf Q\) 上的系数模依次为
\[
 M_D=\mathbf F_3(\chi_D\chi_K)=\mathbf F_3(\chi_F),\qquad
 M_F=\mathbf F_3(\chi_F\chi_K)=\mathbf F_3(\delta).
\]
这里额外的 \(\chi_K\) 正来自 \(\mu_3\)，故读理想类字符的一侧是 \(M_F\)。两者互为 Tate 对偶。记局部限制后的两个有理 Selmer 空间为 \(U_D,U_F\)。

逐处求其 Selmer 条件。在 3，\(D\) 裂而 \(F_3=K_3\)；\(D\) 的反变根取形如 \((x,x^{-1})\)，在其中一分量可遍历 \(\mathbf Q_3^\times/\mathbf Q_3^{\times3}\)。来自 \(F_3\) 的根在 \(K_3/\mathbf Q_3\) 的共轭负部，与该平面交零。由 (5)，\(M_D\) 取全 \(H^1\)（维二），\(M_F\) 取零。

在 2，\(\mathbf Q_2^\times/\mathbf Q_2^{\times3}=\langle[2]\rangle\)，进入 \(K_2\) 后给完整的共轭正部；共轭负部由 \(\mathbf F_4^\times\) 的单位给出。故两子域中，2 裂的一侧取一维全 \(H^1\)，2 惰的一侧取零。\(p\equiv11\bmod24\) 时 \(D\) 惰、\(F\) 裂；\(p\equiv23\bmod24\) 时相反。\(p\) 处皆零；其它有限处为未歧，实处同调为零。这些局部条件于两有理模之间处处互为精确正交：2、3 是全与零，\(p\) 是零空间，其余处是互对偶未歧条件。因此 (1) 的左项是 \(\dim U_D+\dim U_F\)。

两全局模均无不变元。Wiles [Prop. 1.6, p. 472](https://www.wstein.org/edu/Spring2003/21n/papers/Wiles%2CModular_Elliptic_Curves_and_Fermats_Last_Theorem.pdf#page=30) 给
\[
 \dim U_D-\dim U_F=
 \sum_v\left(\dim\mathcal L_{D,v}-\dim H^0(\mathbf Q_v,M_D)\right)
 =\begin{cases}0,&p=11\bmod24,\\2,&p=23\bmod24.\end{cases} \tag{6}
\]
实处 \(F\) 为实二次，贡献 \(-1\)；3 处 \(M_D=\mu_3\) 无不变而局部条件二维，贡献 \(+2\)；2 处两进程分别是零减一或一减零，贡献 \(-1,+1\)。\(p\) 处两维数均零。其余处未歧维数等于不变维数。

## 4. 实际射线类字符与原负中心

限制到 \(D\)，\(H^1(\mathbf Q,M_F)\) 是 \(\operatorname{Hom}_{\rm cont}(G_D,\mathbf F_3)\) 在 \(D/\mathbf Q\) 下的负部。上述各处给出它确定的类域条件。在 3，\(D\) 裂，条件为零，故 3 的两个 Frobenius 必为零。在 \(p\)，\(D\) 分歧，未歧的反变三次字符在当地必平凡（共轭在未歧商平凡），且从 \(\mathbf Q\) 来的局部类整个为零。对于在 \(D\) 上的全局类字符，\(p\) 上分歧素的理想平方为 \((p)\)，此奇主元也在模 2 射线核中；故下述理想类群均不会额外制造 \(p\) 处类。

若 \(p\equiv11\bmod24\)，\(D_2/\mathbf Q_2\) 未歧二次，\(M_F\) 在 2 取全；其上任一三次字符对 \(1+2\mathcal O_{D,2}\) 平凡，因为这是亲二群。反变性无需另加：模 2 射线类群中 \(\mathfrak a\overline{\mathfrak a}=(N\mathfrak a)\)，每个正奇范数即 \(1\bmod2\)。所以全部模 2 射线三次字符均反变，2 惰时 \((\mathbf Z/2)^\times=1\) 又使模 2 射线类群正是 \(\operatorname{Pic}(\mathbf Z+2\mathcal O_D)\)。若 \(p\equiv23\bmod24\)，2 在 \(D\) 裂，\(M_F\) 取零，两个二上素的 Frobenius 均须为零，其余导子为一。于是两进程精确给
\[
 U_F=\operatorname{Hom}(C_p,\mathbf F_3).
 \tag{7}
\]
(6)、(7) 给出 (1)。若第一进程 \(k_p=0\)，目标 \(\delta\) 非平凡，\(V_\delta/T_\delta\) 在 \(K\) 上无 \(\pi\)-挠不变。因此目标整有限群无挠；其模 \(\pi\) 单射及 (1) 迫自由秩为零。(3) 与 Burungale–Tian Thm. 3.1 给 (2)。

第一进程中 \(3\mid |C_p|\) 正等价于存在上文的三次数域。非零三字符给 \(D\) 的循环三次扩张，因反变性探下 \(\mathbf Q\) 为 \(S_3\)。3 全裂，导子为一或 \(2\mathcal O_D\)。标准二面体表示为此字符的诱导，故其 Artin 导子是 \(|d_D|N_{D/\mathbf Q}(\mathfrak f)\)。三次子域的置换表示为平凡表示加该标准表示，由导子判别式公式，其判别式为 \(-p\) 或 \(-4p\)。反向对任何如此三次数域，其二次预解域由判别式平方类给 \(D\)，同一导子公式迫循环扩张的导子为一或唯一二上素 \(2\mathcal O_D\)（2 惰）；3 全裂使字符在 \(\mathfrak q_3\) 平凡，故回到 (7)。这一叙述给原负中心零的必要条件，不把满足它的单个原负中心判为零。


---

# 第二部分：实际三挠局部交与低点

沿用[辅助三处有限平面稿](../notes/2026-12-06-actual-negative-weight-four-ternary-selmer-plane-and-quadratic-ray-class-groups.md)的 \(p,D,K,\pi,O,B,\delta,\phi\)，令 \(A=E_4^\delta:y^2=x^3-4p^3\)，\(V_h=V_3(f_-\delta)(2)\)，\(V_l=T_3A\otimes\mathbf Q_3\)。R1965 给 \(A(\mathbf Q)\) 的自由秩一，记 \(P\) 为任一生成元。则有实际反推
\[
 L(f_-\delta,2)=0\quad\Longrightarrow\quad
 \Sha(A/\mathbf Q)[3]\ne0\quad\text{或}\quad
       P\in A(\mathbf Q_3)[3]+3A(\mathbf Q_3). \tag{1}
\]
特别是当 \(p\equiv23\bmod24\) 且
\[
 3\nmid\#\big(\mathrm{Cl}(D)/\langle[\mathfrak q_2]\rangle\big), \tag{2}
\]
前一项必为假，故中心零迫真实有理生成元在三处的自由坐标被三整除。此处 \(2\) 在 \(D\) 裂，\(\mathfrak q_2\) 可任选一方。还未证明 (2) 总成立或原点的局部自由坐标对全部 \(p\) 为单位。

## 1. 多到一层的整同余

置 \(\tau=\psi_0\kappa_4^{-1}\)，这是固定 \(E_{16}:y^2=x^3+16\) 的 CM 角色。前稿 (4) 给 \(\tau\equiv1\bmod3\)，而原高、低未扭在 \(G_K\) 的两角色比为
\[
 \frac{\psi_0^3\kappa_4^{-1}/\chi_{\rm cyc}}{\psi_0\kappa_4}
   =\frac{\tau}{\bar\tau}\equiv1\bmod\pi^3 .
 \tag{3}
\]
确实 \(\psi_0\bar\psi_0=\chi_{\rm cyc}\)，且对 \(1+3a\in1+3O\) 有 \(a-\bar a\in\pi O\)。两边半线性复共轭的乘因子范数一，可用 Hilbert 90 在高权 \(B\) 线上选整格使复共轭因子与真低 \(T_3A\) 恰相等；允许乘 \(\pi\) 改变格的有理实现。于是 (3) 在同乘 \(\delta\) 后给实际 \(G_{\mathbf Q}\)-半线性模 \(\pi^3\) 同构。特别是两边有同一 \(W=T_3A/3=A[3]\)，均带行列式圆分的完美交替 Weil 配对，选系数基后二者仅差 \(\mathbf F_3^\times\) 标量。这里不要求剩余模绝对不可约。

沿此标记，除三以外真整有限像相同。良处未歧，由整未歧 \(T/(\mathrm{Fr}-1)T\) 满射相同剩余商。在 \(q=2,p\) 可用真整同构。在 \(K_2\) 上 \(E_{16}\) 有好约化（同构模型 \(y^2+y=x^3\)，\(\mathbf F_2\) 点数 3），故 \(\tau\) 未歧且取 \(\mathrm{Fr}_4=-2\)。在 \(p\)，两条未扭曲线皆好，\(p\) 在 \(K\) 惰，\(\tau\) 未歧且取 \(\mathrm{Fr}_{p^2}=-p\)（CM 有理模型的惰迹零）。故二地在 \(G_{K_q}\) 有 \(\tau=\bar\tau\)，高低未扭整角色恰相等。在 \(G_{\mathbf Q_q}\) 另一陪集上的 Frobenius 半线性系数比范数一（平方在 \(G_{K_q}\)）且由 (3) 属 \(1+\pi^3O\)。此比在 \(1+\pi^3O\) 有唯一平方根 \(v\)，且 \(\bar v=v^{-1}\)，故此比为 \(v/\bar v\)。由此实际整同构模 \(3\) 是原同一标记；同乘分歧的 \(\delta_p\) 不改变结论。无穷处三为单位。记所有这些共同剩余条件为 \(\mathcal L_v\)。

## 2. 三处的交线为原椭圆曲线的真三挠

\(\delta\) 在 \(\mathbf Q_3\) 平方，可把 \(A(\mathbf Q_3)\) 与 \(E_4(\mathbf Q_3)\) 相认。令 \(\Lambda_h,\Lambda_l\) 为高、低真整有限逆像降模 3 后的局部子群。在 \(K_3\)，前稿给 \(H^0(V_i/T_i)=\pi^{-1}T_i/T_i\)，阶为三。低曲线的 \(Q=(0,2)\) 给有理非零真三挠，故两个模三识别下 \(H^0(\mathbf Q_3,V_i/T_i)\) 同为这一个三阶群。两边 \(H_f^1(\mathbf Q_3,V_i)\) 均为一维；模三局部有限像均为二维（秩一加有限挠一份）。在 \(H^1(\mathbf Q_3,W)\) 中它们均全等于自己的正交：局部 Euler 公式给总维四，正交性由有理 BK 的自对偶及 \(H^2(\mathbf Q_3,\mathbf Z_3(1))\hookrightarrow H^2(\mathbf Q_3,\mathbf Q_3(1))\) 降来。这里 Weil cup 是对称型。

对 \(w\in\pi^{-1}T_i/T_i\) 取同一个提升 \(\pi^{-1}e\)。局部整挠类的模三连接余循环是 \(g\mapsto(g-1)(\pi^{-1}e)\bmod3T_i\)；由 (3) 及两标架一致，两个余循环相同（在半线性元上也只差 \(\pi^{-1}\pi^3O\)）。像在模三非零，因为整一维挠并非三倍。故两真有限平面均含
\[
 C=\operatorname{Kum}_3(E_4(\mathbf Q_3)[3]).
\]
局部没有九挠，\(\dim C=1\)。

用 \(W\to T/\pi\) 比较两平面。在实际低模的 \(0\to \langle Q\rangle \to W\to\mu_3\to0\) 中这是到 \(\mu_3\) 的商，因核为有理 \(Q\)。在 \(K_3\) 时，前稿的高 \(\pi\)-有限像是 \( \mathbf Q_3^\times/\mathbf Q_3^{\times3}\)，以 \(\mu_3\) 的自然 Galois 作用，此面全被复共轭固定。由于二可逆，把 \(K_3\) 的整有限 lift 按复共轭平均，得到真正的 \(\mathbf Q_3\) lift。故高 \(\Lambda_h\) 投影满 \(H^1(\mathbf Q_3,\mu_3)\)；这个商二维。

低投影为 \(\langle[2]\rangle\)。确实带有理三挠 \(Q\) 的三同源下降把它表示为 \(P'=(x,y)\mapsto y-2\) 模立方；函数除子是 \(3(Q)-3(O)\)，以非零二次单位幂改 Weil 标架不变像。若 \(v_3(x)<0\) 则 \(v_3(y-2)=3v_3(x)/2\) 被三整除；若 \(x,y\) 整，\(y+2,y-2\) 不同时被三整除，而其乘积为 \(x^3\)，故依然如此。可在 \(-Q=(0,-2)\) 取函数值 \(-4\)，这是非立方单位；\(Q\) 的值为其逆。故所有像为一个单位方向，且这个方向确出现。两平面投影维数不同，又已共含 \(C\)，于是
\[
 \Lambda_h\cap\Lambda_l=C . \tag{4}
\]

## 3. 整体换线

令放松的局部结构在三处取 \(C^\perp=\Lambda_h+\Lambda_l\)，严格的取 \(C\)，其余处为 §1 的条件。其它各处为自对偶的真椭圆曲线 Kummer 结构。Poitou–Tate 比较给放松 Selmer 的局部像在 \(C^\perp/C\) 等于其自身正交。这是 \(\mathbf F_3\) 上的分裂非退化对称平面，两条各向同性线恰为 \(\Lambda_h/C\)、\(\Lambda_l/C\)。所以若存在低 Selmer 类的三处像不在 \(C\)，放松局部商像必为低线，高剩余 Selmer 等于严格核，比低剩余 Selmer 小一维。若 \(\Sha(A/\mathbf Q)[3]=0\)，由 R1965 的真实秩一及 \(A(\mathbf Q)[3]=0\)（\(\delta\) 非平凡，\(G_K\) 上连 \(\pi\)-不变也无），低剩余 Selmer 就由生成元 \(P\) 的 Kummer 类生成。此时 \(P\notin A(\mathbf Q_3)[3]+3A(\mathbf Q_3)\) 使高剩余群为零。高整有限格的模三单射及 Burungale–Tian Thm. 3.1 给原负中央非零，证明 (1)。

## 4. 在 (2) 下支付低曲线三次障碍

现取 \(p\equiv23\bmod24\)。2、3 在 \(D\) 都裂。由 (2) 及前稿 (1)，高 \(\pi\)-结构的两个有理部分 \((U_D,U_F)\) 维数为 \((2,0)\)。低曲线的 \(\pi\)-Selmer 仍按同一 \(D,F\) 幂等分解。在二处它取同一结构（§1 的真整同构）；在三处低 \(D\) 部恰为 §2 的单位线。另一 \(F\) 局部条件是它的正交一维线：在 \(K_3\) 上 \([\pi]\) 的对偶为 \([-\pi]\)，同一曲线 Kummer 像由局部同源对偶自正交；在 \(\mathbf Q_3\) 上分解恰是核 \(\mathbf Z/3\) 与 \(\mu_3\) 的一对对偶三同源的 Kummer 局部结构（\([\pi]\) 在 \(K_3\) 上由这对同源经二次扭同构实现）。同理其它各处也保持对偶。因而与前稿 (6) 的 Wiles 公式相比，低的 \(D\) 与 \(F\) 全局维数差等于 \(2-1=1\)。

高 \(U_D\) 在 3 的单位条件确实减一维。因为 \([\mathfrak q_3]\in 3\mathrm{Cl}(D)+\langle[\mathfrak q_2]\rangle\)，可取与 6 互素的分式理想 \(\mathfrak b\) 及 \(j\in\mathbf Z\) 使 \(\mathfrak q_3\mathfrak q_2^j\mathfrak b^3=(x)\)。在三上指定分量，\(x/\bar x\) 的赋值为一；这是高 \(U_D\) 的类，因在 2、3 之外各赋值均为三倍，2、3 的高 \(D\) 条件全，原 \(p\) 的反变当地空间为零。故低 \(U_D\) 恰一维，由差公式低 \(U_F=0\)。这给低的真 \(\operatorname{Sel}_\pi(A/K)\) 维一。

另一方面 \(\mathrm{rank}_{\mathcal O_K} A(K)=1\)：有理秩一，\(\chi_K\) 二次扭与原曲线三同源，故 \(K\) 上的整数秩为二。没有 \(K\) 有理的 \(\pi\)-挠，故 \(A(K)/\pi\) 已占真 \(\pi\)-Selmer 的全部一维。通常的同源 Kummer 正合列给 \(\Sha(A/K)[\pi]=0\)，由 \(3=-\pi^2\) 得 \(\Sha(A/K)[3]=0\)。二次限制/核限制亦给 \(\Sha(A/\mathbf Q)[3]=0\)，支付 (2) 下 (1) 的头一项。

这项判据不假设该三进点是原变化素 \(p\) 处的点。Kriz–Li 的 Heegner 对数 [Thm. 2.1](https://web.math.princeton.edu/~dkriz/Eisenstein.pdf#page=8) 的平凡角色支要求每个异于辅助素数 3 的坏素在导子只一重；固定 \(E_4\) 的 \(2^2\mid108\)。因此这条现成同余没有证明 (2) 中的 \(P\) 三进自由坐标为单位。

## 5. 固定素数 83 验证两种筛确实不同

取 R92、R115 已讨论的素数 \(p=83\)。整数恒等式 \(50^3-2=83\cdot1506\) 给模 83 的唯一立方根 \(r_{83}=50\)，因为 \(\gcd(3,82)=1\)。于是 \(r_{83}-1=7^2\)，故 R1992 的 \(\epsilon_{83}=+1\)。

\(D=\mathbf Q(\sqrt{-83})\) 的 Minkowski 界是 \(2\sqrt{83}/\pi_{\rm real}<6\)。2 惰（判别式 \(5\bmod8\)），5 惰（\(-83=2\bmod5\)），3 裂。范数 4 的唯一理想为 \((2)\)，故理想类只可能为 \(1,[\mathfrak q_3],[\overline{\mathfrak q}_3]\)。没有范数 3 的整数：\(u^2+83v^2=12\) 无整数解。取 \(\alpha=(5+\sqrt{-83})/2\)，有 \(N\alpha=27\)，而 \(3\nmid\operatorname{Tr}\alpha=5\)，所以 \((\alpha)=\mathfrak q_3^3\)（适选一方）。由此 \([\mathfrak q_3]\) 在通常类群阶三，类数恰三。

在惰 2 的剩余域 \(\mathbf F_4\)，\(\alpha\) 的方程 \(X^2-5X+27\) 成为 \(X^2+X+1\)，故 \(\alpha\bmod2\) 的阶三。全局单位 \(\{\pm1\}\) 在此为一，模 2 射线类群因而阶九，且 \(\mathfrak q_3^3=(\alpha)\) 在其射线核阶三。所以 \(\mathfrak q_3\) 在射线类群本身阶九，前稿的 \(C_{83}=1\)。运用前稿 (2) 得 \(L(f_-\chi_{-83},2)\ne0\)。这在 \(\epsilon_{83}=+1\) 上认证了同一个真实负中央值；未推断该交集有正密度，也未把单个 83 当作 R1916 的充分大素数。
