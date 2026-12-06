# 原负权四中央扭在辅助三处的有限平面与虚二次射线类群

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
