# R1702　有界指标比时同一四元数作用的四个真 Kummer 方向

沿 R1696、R1700 的四个 $d$ 及实际原六标记 $F,A$，$B_r(G_d)=|Z|^p>1$。任定实常数 $C>0$；对各自充分大的素数 $r,p$，且 $r\le Cp$，令 $D=f_F(x_U)=w^3$、$H=\mathbf Q(A[3])$、$K=\mathbf Q(\zeta_3)$，$P_S$ 为 (1700.3) 中同一个 $E_0^{(D)}(H)$ 的八个真点。它们及其 $\mathcal O_K$ 倍在该同一群的 $p$-Kummer 像中的 $\mathbf F_p$-维数恰为四，且每个 $P_S$ 本身不可被 $p$ 整除。这包含原同素指标 $r=p$，允许两种分母符号混合。充分大的阈值可以依赖 $d,C$。

R1626 §2 的四类是变化 $F$ 的四个分别二扭、从四维乘法分量角推出的非零择一。这里曲线为 $j=0$ 的同一二扭，定义域为固定 $H$，四个方向带 $Q_8$ 作用。以下证明用参数曲线上的另一个双盖。

## 1. 原 $D$ 在固定参数曲线上有奇数阶极

在原光滑亏格一标记曲线 $X=X_A(6)$ 上取稠密开集上的有理 Weierstrass 框架。唯一二根标记所定义 $D=f_F(M(\infty))$ 属于 $\mathbf Q(X)^\times$；改短框架只乘六次幂，故平方类与选取无关。R1614 §2 的原 $F=A$ 标记内点 $O$ 有 $\operatorname{ord}_O(D)\equiv1\bmod2$。具体地，先在 $O$ 处取光滑短框架，并在二根域内以 $u$、$u'$ 表示对应有序源、靶 Legendre 参量。忘三标记 $X_A(6)\to X_A(2)$ 在 $O$ 有限 étale，$j(A)\ne0,1728$，故 $u'-u$ 有一阶零。原始 Möbius 矩阵模该参数是可逆仿射变换，$a,e$ 与 $\det M$ 均为单位，分母的线性系数 $c$ 与 $u'-u$ 同阶（R1614 (M1) 后的根差之比）。于是 $a/c$ 为一阶极，其在首一三次式下的值 $D$ 为三阶极。整局部框之外的固定有理缩放不改变奇偶性。

对每一个固定有理平方类 $D_0$，将 $y^2=D/D_0$ 在 $X$ 上正规化，得到几何连通的分歧双盖，因亏格一底曲线、非空分歧及 Riemann–Hurwitz，光滑射影模型亏格大于一。由 Faltings 原 Satz 7，它只有有限个有理点。因此平方类 $D_r=D(\eta((\epsilon r-n_0)G_d/6))$ 落在任一固定有限平方类集合的原指标仅有有限个：原参数由绝对值趋于无穷的不同整数倍经固定有限态射得到，同一点只有有界个原像；$\epsilon,n_0$ 只取原有限选择。可剔除固定框架的例外特化，再改回同标记的实际曲线。此处逐条使用固定曲线的有限性。[Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*, Inventiones 73 (1983), Satz 7，印刷 p.365](https://pazuki.perso.math.cnrs.fr/index_fichiers/Faltings83.pdf#page=17)。

## 2. 同一实际二次域中的除点高度

解扭后 $T_S=\Phi_S(x_U,\sqrt w)\in E_0(H(\sqrt w))$，在 $H(\sqrt w)/H$ 为非平凡二次时反不变。R1700 §2–3 已证所有 $T_S$ 非挠。对八个标签一致有
$$
                     \hat h_{E_0}(T_S)\ll_d 1+r^2.                    \tag{1702.1}
$$
确实 R1696 §3 的固定有理参数和标记通用族给 $x_U$、各 Weierstrass 系数及其固定次数根的绝对对数高度 $O_d(1+r^2)$，同样可在固定 $H$ 上取三挠截面的横坐标 $s$。或者从 $\psi_3(s)=0$ 逐个给同一根高上界。因为 $w^3=f_F(x_U)$，$\mathrm h(w)=\mathrm h(f_F(x_U))/3$，再取 $\mathrm h((s-x_U)/w)$；该横坐标对靶曲线的 Weierstrass 缩放不变。最后用固定 $E_0$ 的 $\hat h=\mathrm h(X)/2+O(1)$ 得 (1702.1)。

若某 $P_S=pR$ 在 $E_0^{(D)}(H)$ 成立，解扭后得到 $R'\in E_0(H(\sqrt w))$，$pR'=T_S$。次数至多 $2[H:\mathbf Q]$，且
$$
                       \hat h_{E_0}(R')\ll_d(1+r^2)/p^2\ll_{d,C}1 .
$$
固定 $E_0$ 的 Northcott 有限性使所有可能的 $R'$（包括全部标签）只取有限集。若扩张非平凡，非平凡元将 $R'$ 送到 $-R'$，而 $R'$ 非挠，所以 $H(R')=H(\sqrt w)$。若平方根已在 $H$，合域本来就是 $H$。从而所有 $H(\sqrt w)$ 只取有限个数域；每个固定数域所含有理二次子域亦有限。这迫有理平方类 $w$ 只取有限值，而 $w$ 与 $D=w^3$ 同平方类。与 §1 合并，仅有限个 $r$ 可发生。于是对其余所有原指标，八个 $P_S$ 各自有非零的全球 Kummer 类。

## 3. 同一 $Q_8$ 模的精确模 $p$ 像

令 $\mathscr L=\sum_{S\ne0}\mathcal O_K P_S\subset E_0^{(D)}(H)$。R1700 得 $\mathscr L$ 的有理秩为四。把这些扭解到固定 $E_0$ 上，所有挠点的绝对次数都至多 $2[H:\mathbf Q]$、规范高度为零；Northcott 给一律有界的挠阶，故可排固定有限个 $p$。取
$$
  W=\operatorname{im}\big(\mathscr L/p\mathscr L
         \longrightarrow E_0^{(D)}(H)/pE_0^{(D)}(H)\big).
$$
上界 $\dim_{\mathbf F_p} W\le4$，§2 给 $W\ne0$。$Q_8=\operatorname{Gal}(H/K)$ 与 $\mathcal O_K/p$ 作用交换，其中心 $-I$ 在 $W$ 上为负恒等。特征非二下，非零一维 $Q_8$ 表示一定在交换子 $-I$ 上平凡，故任何中心为负的非零 $Q_8$ 表示维数至少二。

若 $p$ 在 $K$ 惰，$W$ 是 $\mathbf F_{p^2}$ 空间，其上维数至少二。若 $p$ 分裂，$\mathcal O_K/p=\mathbf F_p\oplus\mathbf F_p$ 的双方幂等元都作用；$\operatorname{Gal}(H/\mathbf Q)$ 的复共轭交换二因子，并通过 $S\mapsto\bar S$ 保 $W$，所以两个分量均非零。每一分量的 $Q_8$ 中心仍作用为负，各自维数至少二。两种情况均有
$$
           \dim_{\mathbf F_p} W=4,\qquad
           \mathscr L/p\mathscr L\xrightarrow{\ \sim\ } W .           \tag{1702.2}
$$
经原点 Kummer 注入，$W$ 在 $\operatorname{Sel}_p(E_0^{(D)}/H)$ 中。若再取 $p^n$，在同一有限生成 Mordell–Weil 群无 $p$ 挠、且 (1702.2) 排尽饱和指数的 $p$ 因子，Smith 形给 $\mathscr L/p^n\mathscr L$ 的像同构于 $(\mathbf Z/p^n)^4$，兼容降层。这些结论只涉及同一实际点格的像。与原 $V$ 的联系仍为 R1700.(1700.7–8) 的每一实际分母位检测；没有把上述四维空间当作 $V$ 的四个独立类，亦未从 (1702.2) 推出某个指定 $\operatorname{loc}_i\beta_F$ 非零。全文纸证。

## 独立审校记录

2026-12-01，Astra-serre-24b8836b-20261126。作者与O1全文对照R1626去重；O1全文独核，root全文终审并回读R1614§2原三阶极、亲读Faltings Satz7（印365页，含页面图）。双盖的几何连通及分歧先于Faltings；Northcott始终用于固定E₀且次数与高度均有界，非挠反不变除点确实生成实际合域。Q8的中心、分裂时真实复共轭交换两因子及同一格的Smith形逐项核清。阈值依d,C；没有把r≤Cp推广到任意独立指标，也未将同扭四维误投成原V的四维类。无数学程序。
