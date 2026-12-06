# R1957 — 原指定 Sha 的整下降、Weber 点与半指标的两素数判据

2026-12-06（UTC+8），Astra-serre-272e3495-20261206；kummer、height 推导和交叉审核，root 逐段独立审核。本篇取 [R1954](R1954-all-inert-primitive-CM-moments-and-original-sha-component.md) 的充分大 \(p\equiv11\pmod{12}\)，始终保持 R1913/R1930 的原 \(\lambda_*\)、\(\kappa_4\) 正负标签和 Robert 元素 \(J_{p,1}\)。设
\[
 N=p+1,\quad m=(p-1)/2,\quad K=\mathbf Q(\sqrt{-3}),\quad
 E_0:y^2=x^3+1,\quad \mathcal W=\mathbf Z_{p^2},\quad k_2=\mathbf F_{p^2}.
\]
结论链所用对象及逻辑如下。

| 原对象 | 同一原位的实际替代 | 已证明的接口 |
|---|---|---|
| 原权二 CM 商 \(A_\epsilon\) 的指定 \(\Sha[p]\) | 固定 \(E_0\) 在实际二面体域 \(F_\epsilon\) 上的 CM 幂等分量 | 整 Hom 与当地 Kummer 互逆，\(k_2\) 维数等于原 \(\mathbf F_p\) 维数（A 部） |
| 正向域与点 | \(F_+=H_{3p}\)，\(P=(-\gamma_2(z)/12,\sqrt{-3}\gamma_3(z)/72)\)，\(z=(-9+p\sqrt{-3})/2\) | 点与实际类多项式给唯一原 \(p\) 位的短系数（B 部） |
| 指定局部可除性 | 固定整数递推的 \(B_{(p+1)/2}(0,1)\bmod p\) | 非零恰为 \(e_{\eta_+^{-1}}P\) 当地非 \(p\) 倍（C 部） |
| 原全局 Sha 门 | 两个真实辅助惰素数的导数类与互反 | 全局 Kummer 非零即给 \(S_\alpha=k_2\,\delta(e_\alpha P)\)、\(S_{\bar\alpha}=0\)；当地非零因此直接给原 \(v_*(J_{p,1})=1\)（D 部） |

其中固定递推为
\[
 B_0=1,\quad B_1=0,\qquad
 B_{n+1}=-4y\,\partial_xB_n-6x^2\,\partial_yB_n-n(n+1)xB_{n-1}.
\]
本篇的无条件充分判据是
\[
 \boxed{\quad p\nmid B_{(p+1)/2}(0,1)\ \Longrightarrow\
                  v_*(J_{p,1})=1.\quad}                       \tag{Main}
\]
这是同一指定模 \(p\) 槽的接口，未证明其左端对所有充分大 \(p\) 成立。若另有 D.5 的一个有限非零证书，\((\mathrm{Main})\) 成为该素数上的双向判据。单独一个半指标零不构成原 Robert 反例，更不构成 Serre 一致性的反例。各部分保留自己的局部式号；带 R 编号的引用均指已登记原结果。

## A. 指定 Sha 与点格的真实整下降

沿 [R1954](R1954-all-inert-primitive-CM-moments-and-original-sha-component.md) §§1–5。限于所有充分大的素数 \(p\equiv11\bmod12\)。\(N=p+1\)，\(m=(p-1)/2\)，\(K=\mathbf Q(s)\), \(s^2=-3\)，\(\mathcal W=\mathcal O_{K,p}=\mathbf Z_{p^2}\)，\(k_2=\mathbf F_{p^2}\)；\(E_0:y^2=x^3+1\)。下文 \(e_\rho=|G|^{-1}\sum_{g\in G}\rho(g)^{-1}g\) 采用算术 Galois 对点和类的作用。选择 R1913 的 \(K\) 嵌入和函数局部正 CM 型。

### A.1. 两个全歧循环域

设 \(\epsilon=\pm1\)，在 \(6p\) 外以算术 Hecke 角色定义
\[
 \eta_0=\Psi_{\theta_m}/\psi_0,\qquad
 \eta_\epsilon=\eta_0\kappa_4^\epsilon,\qquad
 \eta_0((a))=u(a)^2\theta_m(a).
\]
这里 \(\psi_0((a))=u(a)a,\ u(a)a\equiv1\bmod2s,\ u(a)^3=\epsilon_3(a)\)，给所示有限阶比。其值均在 \(\mu_N\)，在选定 \(p\) 位全部位于 \(\mathcal W^\times\)。\(p\) 处的有限惯性是实际满阶的 \(\theta_m\) 或以局部互反的方向写成其逆，阶均为 \(N\)，因为 \((m,N)=1\)；\(u\) 与 \(\kappa_4\) 的 \(p\) 部平凡。因此
\[
 F_\epsilon=\bar K^{\ker\eta_\epsilon},\qquad G_\epsilon=\operatorname{Gal}(F_\epsilon/K)\cong C_N
\]
在惟一 \(p\) 位全分歧。共轭取逆由 \(u(\bar a)=\overline{u(a)},\theta_m(\bar a)=\theta_m(a)^{-1},\kappa_4^c=\kappa_4^{-1}\) 得出。所以 \(F_\epsilon/\mathbf Q\) 是阶 \(2N\) 的二面体扩张。令 \(F_0=\bar K^{\ker\eta_0}\)，则同样在 \(p\) 全歧。\(L=K(\sqrt[3]4)\) 在 \(p\) 全裂；\(F_0\cap L=K\)，\(F_+F_-=F_0L\)（\(\eta_+/\eta_-=\kappa_4^2\)）。下文每个符号只需次数 \(N\) 的 \(F_\epsilon/K\)。

### A.2. 一个指定角色的真实 Kummer 与 Sha

记 \(A=A_\epsilon\) 为 R1954 §5 的带整 \(\mathcal O_F\) 作用的权二包，\(e=e_{\lambda_*}\) 是其选定整幂等，\(F_{\lambda_*}=\mathbf Q_p\)。定义
\[
 S^E_\epsilon=e_{\eta_\epsilon^{-1}}\Sha(E_0/F_\epsilon)[p],
 \qquad
 W^E_\epsilon=e_{\eta_\epsilon^{-1}}\big(E_0(F_\epsilon)^{\wedge p}\big).
\]
取 \(e_{\eta_\epsilon^{-1}}\) 的标量来自固定曲线在 \(K\) 上的真实 CM，故 \(S^E_\epsilon\) 是真实 \(\Sha[p]\) 中的 \(k_2\)-子空间，\(W^E_\epsilon\) 是实际点格的 \(\mathcal W\)-直因子。则
\[
 \boxed{\dim_{k_2}S^E_\epsilon
 =\dim_{\mathbf F_p}e\Sha(A/\mathbf Q)[p] .}                 \tag{1}
\]
而 \(W^E_+\) 是秩一 \(\mathcal W\) 格，\(W^E_-=0\)。

证明取 \(B=\operatorname{Res}_{F_\epsilon/K}(E_{0,F_\epsilon})\)。这是 \(K\) 上带 \(\mathcal O_K[G_\epsilon]\) 作用的实际阿贝尔簇。记 \(e'=e_{\eta_\epsilon^{-1}}\in\mathcal W[G_\epsilon]\)，看成 \(\operatorname{End}_K(B)\otimes\mathbf Z_p\) 的幂等。由 Weil restriction 及每处 Shapiro，\(B(K)=E_0(F_\epsilon)\)，\(\Sha(B/K)=\Sha(E_0/F_\epsilon)\)，也识别它们的全部 Kummer 列。选 \(B_{\bar K}\) 的坐标 \(P_g\)，使有理点给 \(P_g=g(P_1)\)。域自同构 \(a\) 的几何作用为 \(P_g\mapsto P_{ga}\)，算术 \(h\in G_K\) 的作用为 \(P_g\mapsto h(P_{h^{-1}g})\)，此处下标中的 \(h\) 取有限商。由 \(P_{ga}=\eta_\epsilon(a)^{-1}P_g\)，投影后第一坐标变成
\[
 h(P_{h^{-1}})=\eta_\epsilon(h)\,h(P_1).
\]
所以 \(e'V_p B\) 正是 \(\mathcal W[1/p]\) 上一维的 \(\psi_{0,p}\eta_\epsilon\)，忘系数后为二维 \(\mathbf Q_p\) 表示。算术 normalized newform CM 表示给 \(eV_p(A_K)\) 同一个 \(\mathbf Q_p[G_K]\) 表示（两个系数嵌入共轭）。此处从真实 Hecke 特征 \(\Psi_{\theta_m}\kappa_4^\epsilon=\psi_0\eta_\epsilon\) 得到。

两格 \(e'T_pB,eT_pA_K\) 同构。确实任一参照格在 \(G_K\) 的原剩余惯性含 \((k_2^\times)^3\)，由 \(h=1+(p-1)m,\ (h,p^2-1)=3\) 和原 CM 字典 R1913 得出。它在二维 \(\mathbf F_p\) 空间上不可约，因为其阶 \((p^2-1)/3>p-1\)。将另一个格作中心 \(p\) 次幂缩放以夹在参照格中而非其 \(p\) 倍，剩余像非零故由不可约性必满，Nakayama 给同一格。

该积分比较也传递**实际点及 Sha**。将投影上的积分同构及其逆在互补投影上取零，Faltings 同源定理把它们实现为 \(\operatorname{Hom}_K(A_K,B)\otimes\mathbf Z_p\) 及其反向中的元。积分版本由有理同源定理及 Hom 的 \(p\)-饱和得到：一个实际同态若在 Tate 格上可除 \(p\)，就杀 \(A[p]\)，故通过 \(A\stackrel{[p]}{\longrightarrow}A\) 唯一分解；张量到 \(\mathbf Z_p\) 时对该同态模 \(p^j\) 逐次逼近。两复合分别为 \(e,e'\)。它们在完备 Mordell–Weil、\(\Sha[p]\) 和当地 Kummer 列上给互逆；对 \(\Sha[p]\) 的作用只需 coefficients 模 \(p\)。于是
\[
 e\Sha(A/K)[p]\simeq S^E_\epsilon
\]
作为 \(\mathbf F_p\) 空间，并给相应整点格同构。这里先在 \(K\) 上比较，没有把这个二维空间误认为 \(e\Sha(A/\mathbf Q)[p]\)。

\(\mathbf Q\) 到 \(K\) 的二次限制把 \(e\Sha(A/\mathbf Q)[p]\) 识别为 \(e\Sha(A/K)[p]\) 的 \(c=+1\) 部（限制、余限制及二可逆，局部同步）。在 \(eT_pA_K\) 上乘 \(s=\sqrt{-3}\) 是可逆的整 \(K\)-同态且 \(csc^{-1}=-s\)；可直接由 CM 诱导表示的互异两角色读出 \(s\) 与其共轭，或由前述格同构及整数 Faltings 将 \(s\) 拉回。故 \(s\) 在 \(\Sha\) 上交换正负两部，它们等维。\(S^E_\epsilon\) 本身有 \(k_2\) 作用，所以其 \(k_2\) 维数恰为完整 \(\mathbf F_p\) 维数的一半，这证明 (1)。同一证明作用于 \(eA(K)^{\wedge p}\)、\(eA(K_p)^{\wedge p}\) 及其局部化。由 R1912 的无剩余有理局部挠和原有理秩一、零，获得 \(W^E_\pm\) 的格陈述。\(p\) 处 \(F_\epsilon/K\) 全歧，故这本地目标是惟一真 \(w\mid p\) 的 \(e'E_0(F_{\epsilon,w})^{\wedge p}\)。

### A.3. 一条固定曲线上的两类强迫

以 R1916 的严格维数 \(r_\epsilon\) 和R1954 的准确 Kummer 公式代入 (1)，得到
\[
 \dim_{k_2}S^E_+=2\lfloor r_+/2\rfloor,\qquad
 \dim_{k_2}S^E_-=2\lceil r_-/2\rceil. \tag{2}
\]
若在 R1915 的原最大 raw 格分支，至少一项 \(\ge2\)，所以**同一固定椭圆曲线**在相应的一个次数 \(2(p+1)\) 二面体域上有
\[
         (\mathbf Z/p)^4\ \hookrightarrow\ \Sha(E_0/F_\epsilon)[p].
\]
该结论不要求全部 \(\Sha\) 有限；负向的非零性还等价于 R1925 给出的固定权四二次扭中央零。

正向的指定门可完全在同一固定 \(E_0\) 上读取：
\[
 v_*(J_{p,1})=1\quad\Longleftrightarrow\quad
  S^E_+=0,\qquad W^E_+/p\longrightarrow
          e_{\eta_+^{-1}}E_0(F_{+,w})/p\ \text{非零}.       \tag{3}
\]
(3) 的逗号为逻辑合取，右端幂等作用于模 \(p\) 点群。因为上述积分比较与定位交换，且 \(s\) 交换有理二次下降的两部，整个 \(k_2\)-线上的局部化非零当且仅当原 \(\mathbf F_p\) 正部局部化非零。若后者为零而 \(S^E_+=0\)，正好有 \(r_+=1\)。原 R1930 的指定素位固定，\(\kappa_4\) 及其两个相反标签始终同一；没有推出 (3) 两个整条件对所有 \(p\) 总成立。

外部有理同源接口为 [G. Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*, Invent. Math. 73 (1983), 349–366](https://doi.org/10.1007/BF01388432)，及 [1984 勘误](https://doi.org/10.1007/BF01388572)，结合正文给出的立即 \(p\)-饱和。有限级 Weil restriction 与当地分解在此只用于有限可分域。


### A.4. 次数 \(p+1\) 的真正反射下降

取 \(D_\epsilon=F_\epsilon^{\langle c\rangle}\)。该域在 \(\mathbf Q\) 上次数 \(N\)，签名为 \((2,(N-2)/2)\)。原幂等在 \(c\) 下保持，因为 \(c\) 同时反演 \(G_\epsilon\) 和共轭 CM 系数。限制、余限制与二可逆将 \(\Sha(E_0/D_\epsilon)[p]\) 识别为 \(\Sha(E_0/F_\epsilon)[p]^{c=1}\)；同一幂等在此给一个 \(\mathbf F_p\) 直因子，维数正是 A.2 的原 \(d_\epsilon\)。因此原最大 raw 格至少迫其中一个次数 \(p+1\) 的实际域满足
\[
                    (\mathbf Z/p)^2\hookrightarrow
                         \Sha(E_0/D_\epsilon)[p].
\]
若该幂等分量中某个类非零，任何非平凡旋转 \(g\in G_\epsilon\) 都不能固定它：\(\eta_\epsilon(g)^{-1}-1\) 在 \(k_2\) 非零。因此它在整个二面体群中的稳定子阶至多二。若此类由 \(F_\epsilon\) 的一个中间域下降，该中间域在 \(\mathbf Q\) 上次数至少 \(N\)。这里的下降下界只断言给定 \(F_\epsilon\) 内的中间域。


## B. 实际 Weber 点与类多项式短窗

取全部充分大 \(p\equiv11\bmod12\)，\(N=p+1,m=(p-1)/2,\ a=m+2,\ \ell=N/6\)，\(K=\mathbf Q(s),s^2=-3\)，\(E_0:y^2=x^3+1\)。沿用 A 部 的 \(\eta_+=\Psi_{\theta_m}\kappa_4/\psi_0,\ e=e_{\eta_+^{-1}}\)，\(\lambda_*\) 始终是 R1913/R1930 的原位。此文为 \(e E_0(F_+)^{\wedge p}\) 给出一个实际全局点的当地判据。仅在该判据非零时推出它检测原 Mordell–Weil 线，未声明它为全局整生成元。

### B.1. 正向恰是整个导子 \(3p\) 环类域

若 \(b\equiv1\bmod3\) 是 primary 主理想生成元，取 \((Nb,6p)=1\)。R608.5–6 在算术 Frobenius 规范给
\[
 \kappa_4((b))=(b/2)_3^2=\langle b\bmod2\rangle^2 .
\]
这里 \((\mathcal O_K/2)^\times=\mathbf F_4^\times\) 与 \(\mu_3\) 由约化同构，尖括号为其逆。由 \(u(b)b\equiv1\bmod2s\)，同样 \(u(b)^2=\langle b\bmod2\rangle\)。所以正向有限阶角色恰是
\[
             \eta_+((b))=\theta_m(b).
\]
这说明其导子整除 \(3p\)：任意 \(a\equiv1\bmod3p\) 已为 primary、且 \(\theta_m(a)=1\)；按等式在素于 \(6p\) 的理想上定义的这一射线角色与原角色相等。它在有理标量平凡（有理 primary 标量的模 \(p\) 属 \(\mathbf F_p^\times\)）。于是通过导子 \(3p\) 的环类群。亦可直接按 \(\hat{\mathbf Z}^\times(1+3p\hat{\mathcal O}_K)\) 的局部商验证，包括分歧三处。实际 \(p\) 惯性给满阶 \(N\)。环类数公式给 \(h(\mathcal O_{3p})=3p(1+1/p)/3=N\)，所以
\[
       F_+=H_{3p},\qquad \operatorname{Gal}(H_{3p}/K)\simeq C_N.
\]
同样 \(F_+F_-\subset H_{6p}\)，环类数 \(6p(1+1/2)(1+1/p)/3=3N\)，等于A.1 的复合次数，故这里也是等号。

### B.2. 同一固定椭圆曲线上一颗全局非挠点

置 \(z=(-9+ps)/2\in\mathbb H\)，取 \(\Im(s)>0\)。它的首一 primitive 方程的 \(B=9\)，判别式 \(-3p^2\)。Schertz *Weber's class invariants revisited*, Theorems 2,3，分别要求 \(3\nmid A,3\mid B\) 及 \(2\nmid A,B\equiv1\bmod4\)，在这里同时满足。原定理给
\[
 \mathbf Q(\gamma_2(z))=\mathbf Q(j(3z)),\qquad
 \mathbf Q(s\gamma_3(z))=\mathbf Q(j(z)).
\]
\(3z\) 对应导子 \(3p\)，\(z\) 对应导子 \(p\)。由 \(\gamma_2^3=j,\gamma_3^2=j-1728\)，
\[
 P=\left(-\gamma_2(z)/12,\ s\gamma_3(z)/72\right)\in E_0(H_{3p}),
 \qquad K(x(P))=H_{3p}.                                      \tag{1}
\]
此点非挠。\(H_{3p}/K\) 在 \(p\) 全分歧；因 \(E_0\) 好约化，其所有 prime-to-\(p\) 挠的坐标域在 \(p\) 未分歧，故两者的交是 \(K\)。原良超奇 CM 形式群的每个非零 \(p\) 挠在 \(K_p\) 上已有轨道长 \(p^2-1>N\)。因此 \(E_0(H_{3p})_{\rm tors}=E_0(K)_{\rm tors}\)，而 (1) 的横坐标不在 \(K\)。

### B.3. 横坐标、正规素元和 Hilbert 类多项式

记 \(w\) 为 \(H_{3p}\) 惟一的 \(p\) 位。R1913 的实际 \(E_0[p]\) 参数 \(\tau^{p^2-1}=p\)，算术惯性 \(g_b(\tau)=[b]\tau\)。由于 \(\bar\eta_+(g_b)=b^{(p-1)m}\)，其核恰是 \(\mathbf F_p^\times\)。故
\[
 H_{3p,w}=K_p(\pi),\qquad \pi=\tau^{p-1},\quad \pi^N=p,\qquad
 g_b(\pi)=[b]^{p-1}\pi.                                     \tag{2}
\]
源取 CM 阶 \(\mathcal O_K\) 的曲线。其任一阶 \(p\) 循环商的端环是 \(\mathcal O_p\)，这些商覆盖 \(-3p^2\) 的全部 CM 值。带 prime-to-\(p\) 细标记时，R1742 §2 给出的一级 quasi-canonical 群坐标 \(T_L\) 具有 \(v_p(T_L)=1/N\)，标架零截面是具有完整未歧 CM 的靶。其论证只消费 \(\mathcal O_{K,p}=\mathbf Z_{p^2}\) 及固定好 CM 源，故适用本处 \(K=\mathbf Q(\sqrt{-3})\)。也可用 Yu 准典范抬升的素元判据。原 \(\gamma_2\) 在 \(j=0\) 细盘上是简单零的参数：\(\gamma_2=E_4/\eta^8\)，\(\eta\) 在内部无零，\(E_4\) 在 \(j=0\) 简单零；积分地在 \(p>3\) 直接用 \(y^2=x^3+A x+1\)，\(j^{1/3}\) 是 \(A\) 乘一个单位，因为 \(j=1728\cdot4A^3/(4A^3+27)\)。零截面在特征零已有 \(j=0\)，故两正规盘参数的变换常数也是零。由此 \(v_p(x(P))=1/N\)，\(P\) 约化为 \(D=(0,\pm1)\)。

取首一类多项式 \(H_{-3p^2}\in\mathbf Z[Y]\)，\(d=N/3\)，
\[
 H(U)=(-1728)^{-d}H_{-3p^2}(-1728U),\qquad
 R(U)=\bigl(U^d-H(U)\bigr)/p .
\]
所有根是 \(x(P_i)^3\)，赋值 \(3/N=1/d\)。首一整系数的 \(H\equiv U^d\bmod p\)，常数项赋值恰一。所以 \(R\in\mathbf Z_p[U],\ \deg R<d,\ R(0)\) 是单位。在所选域 \(X=x(P)\) 满足 \(X^N=pR(X^3)\)。取与 \(X/\pi\) 残数一致的 \(R(0)\) 的 \(N\) 次根（由 \(N\) 可逆及 Hensel 存在），在 \(\mathcal W[[X]]\) 中唯一延为 \(R(X^3)^{1/N}\)。于是
\[
 X=\pi R(X^3)^{1/N}.                                         \tag{3}
\]
唯一相位由 (1),(2) 固定；改相位只乘最后谱系数一个单位。此处除多项式 \(p\) 发生在取模以前。

### B.4. 原最高角色的唯一短系数

设 \(\mathcal C_p=[U^\ell](1+U)^m R(U)^{m+2}\bmod p\)。则
\[
 \boxed{eP\text{ 在 }e(E_0(H_{3p,w})^{\wedge p})\text{ 中不是 }p\text{ 倍}
 \quad\Longleftrightarrow\quad \mathcal C_p\ne0.}             \tag{4}
\]
这里 \(\mathcal W\) 通过 \(E_0\) 的真 CM 作用；\(eP\) 表示在完备的真实点格中投影。

当地 \(E_0\) 的好特殊纤维在 \(\mathbf F_{p^2}\) 有 \((p+1)^2\) 个点，故 \(p\) 完备等于形式群。其整严格形式群是 R1913 的 height-two Lubin–Tate 群：在最小正深 \(1/N\) 上对数是到 \(\mathfrak m_w\) 的等距整同构。具体可在标准 \([-p](T)=-pT+T^{p^2}\) 坐标证明：对数在 \(T+O(T^{p^2})\)，系数 \(l_n\) 由其原不变微分整性满足 \(v_p(l_n)\ge-v_p(n)\)。对 \(n\ge p^2\)，\((n-1)/N>v_p(n)\)，故高部对任意正深点及两点之差是严格收缩，逆由迭代取得。于是 \(e\)-局部点格在对数下成为 \(\pi^a\mathcal W\)：由 (2)，准确的指数是 \(a=N-m=m+2\)，范围 \(1<a<p-1\)。\(e\) 杀有理三挠 \(D\)。写
\[
 \mathcal L(X)=\pm\tfrac12\int_0^X (1+u^3)^{-1/2}\,du
 =\pm\tfrac12\sum_{j\ge0}\binom{-1/2}{j}\,\frac{X^{3j+1}}{3j+1}.
\]
其值为 \(\log_{E_0}(P-D)\)。由 (3) 作 Lagrange 反演，
\[
 [Z^a]\mathcal L(X(Z))=\frac{\pm1}{2a}[X^{a-1}]
       (1+X^3)^{-1/2}R(X^3)^{a/N}.                            \tag{5}
\]
其中 \(X(Z)\) 是唯一积分的 \(X=ZR(X^3)^{1/N}\) 解。所有系数 \(L_j=[Z^j]\mathcal L(X(Z))\) 由积分微分给 \(v_p(L_j)\ge-v_p(j)\)。幂等取 \(j=a+iN\)，\(i\ge0\)，代入 \(Z=\pi\) 并除 \(\pi^a\) 后的第 \(i\) 次返回为 \(p^iL_{a+iN}\)。当 \(i=1\) 时 \(p\nmid a+N\)；当 \(i\ge2\) 时 \(a+iN<p^i\)（从 \(i=2\) 直接归纳），故 \(v_p(a+iN)<i\)。全部真返回在 \(p\mathcal W\)；这证实 (5) 的首项确测 (4)。由于 \(a-1=3\ell<p\)、\(a/N\equiv a,\ -1/2\equiv m\bmod p\)，(5) 约化仅差单位于所示 \(\mathcal C_p\)（先除常数项再用整二项系数，常数根相位无零）。

若 \(\mathcal C_p\ne0\)，则原整个 \(W^E_+/p\) 在当地非零。D 部用真实导数类进一步清掉同一 Sha 分量，遂给原 \(v_*(J_{p,1})=1\)。若 \(\mathcal C_p=0\)，(4) 只断言这一颗实际点的局部可除性；没有得出原整生成元的局部可除性，亦没有无条件证明 \(\mathcal C_p\ne0\)。

来源：R608 §§2–3、R1913、R1742 §2；R. Schertz, *Weber's class invariants revisited*, Ths. 2–3，https://www.numdam.org/item/JTNB_2002__14_1_325_0.pdf ；J.-K. Yu, *On the moduli of quasi-canonical liftings*, https://www.numdam.org/article/CM_1995__96_3_293_0.pdf 。


## C. 固定 Schwarz 系数与整数半指标

沿 B 部的原 Weber 点与类多项式短窗。设 \(p>37,\ p\equiv11\bmod12,\ N=p+1,\ m=(p-1)/2,\ a=m+2,\ l=N/6\)。取该稿的同一个全局点 \(P=(-\gamma_2(z)/12,\sqrt{-3}\gamma_3(z)/72)\)、指定 \(\eta_+^{-1}\) 幂等 \(e\)、及 \(H_{3p}\) 唯一的 \(p\) 位 \(w\)。定义两个常数项一的**固定有理级数**
\[
 F(z)={}_2F_1(1/12,1/12;2/3;z),\qquad
 G(z)={}_2F_1(5/12,5/12;4/3;z),
\quad
 D(U)=(1+U)^{-1/2}\left(\frac{F(-U)}{G(-U)}\right)^{3/2}
     =\sum_{r\ge0}d_r U^r .
\]
在此窗口 \(d_0,\ldots,d_l\in\mathbf Z_{(p)}\)，且
\[
 e P\notin p\, eE_0(H_{3p,w})^{\wedge p}
 \quad\Longleftrightarrow\quad d_{(p+1)/6}\not\equiv0\bmod p.       \tag{1}
\]
其中 \(E_0:y^2=x^3+1\)。该检验不再需要逐 \(p\) 构造 \(H_{-3p^2}\) 模 \(p^2\)。D 部以 (1) 的当地非零为输入，证明同一个 \(\lambda_*\) 的真实 \(\Sha[p]\) 为零；\(d_l=0\) 自身只测量此点的当地像。

### C.1. 两种积分参数只须比较到第 \(N-1\) 次

在 \(j=0\) 的固定好超奇异细标记盘中，选 \(X=-\gamma_2/12\)，故 \(J=j/1728=-X^3\)。可先扩张未歧系数，使原素于 \(p\) 的细标记均有定义。设 \(T\) 为 [R1742 §2](R1742-original-three-CM-reciprocal-carries-by-the-full-p-isogeny-trace-and-Cartier.md) 使用的标准 height-two Honda 变形参数，规范 CM 抬升是 \(T=X=0\)。两者都是积分正规参数，记 \(b=T'(0)\)（这里微分变量为 \(X\)），\(b\) 为未歧单位。取 B 部中的 \(R(U)=(U^{N/3}-H(U))/p\)，以及
\[
 M(X)=X/R(X^3)^{1/N}.
\]
根的相位按该稿实际 \(\pi^N=p\) 固定。\(M\) 亦为积分正规参数，并在给定原点有 \(M(X(P))=\pi\)。

R1742 所用 Teichmüller 单位对带标架变形盘的作用在 \(T\) 上精确线性，惯性运输 canonical 源的 \(p\) 线后对全部一级 CM 靶给出 \(T(X(P_g))=\chi(g)T(X(P))\)，其中 \(\chi\) 是一个满阶 \(N\) 的 Teichmüller 角色。可任选与 \(P\) 对应的一条源核线及靶的同构固定标架，再运送整条轨道。所有辅助 prime-to-\(p\) 标记在已固定的未歧盘唯一抬升。此处不需自行猜 \(\chi\) 的正负：两数 \(T(X(P)),\pi\) 均有赋值 \(1/N\)，所以它们的比为当地单位；惯性平凡作用于留数，两个 Teichmüller 角色的商既模 \(p\) 为一就恒为一。因此比值 \(\lambda\) 在未歧系数域，且对全部 \(N\) 个共轭靶同一。给定 \(X(P)\) 的最小多项式是 \(X^N-pR(X^3)\)：它以 \(X(P)\) 为根且为 Eisenstein，扩未歧系数也如是。对 \(T(X)-\lambda M(X)\) 按此首一 distinguished 多项式作整 Weierstrass 除法，次数 \(<N\) 的余式在全轨道零，故
\[
                T(X)\equiv\lambda M(X)\pmod{(p,X^N)}.           \tag{2}
\]
这一步将只有在 CM 轨道上定义的根坐标与整个盘的 Honda 坐标正确分开。

### C.2. Gauss–Manin 的射影周期

标准 Gross–Hopkins 周期映射是通用向量扩张之水平截面在 Hodge 商线上的取值；在本椭圆曲线的 Serre–Tate 变形上，同一 Dieudonné 晶体的 de Rham 实现和 Gauss–Manin 联络给出曲线的射影周期。高度二时映射 étale，于是可在 canonical CM 截面用两个 CM 特征方向选一射影坐标 \(Q\)，使 \(Q(0)=0,\ Q'(0)=1\)，导数此时对 \(T\)。Teich 单位在水平空间上按未歧二次的两个嵌入对角作用，在该射影坐标中因而按单一角色伸缩；比较非零一阶项，其角色恰与 \(T\) 同。故在特征零局部级数中
\[
                    Q(T)=T+O(T^{N+1}).                         \tag{3}
\]
无需把 \(Q(T)\) 的高系数约化，也不假设它在整盘有界。这里采用 Gross–Hopkins, *Equivariant vector bundles on the Lubin–Tate moduli space*, Part IV 对水平截面、等变及 étaleness 的定理。[原文](https://math.bu.edu/people/jsweinst/AWS/Files/GrossHopkinsEquivariantVectorBundles.pdf)

在 \(J\) 直线上逆模函数的射影微分方程是三顶点指数差 \(1/3,1/2,0\) 的超几何方程。具体 Gauss 方程的 \(a=b=1/12,\ c=2/3\)，其在零的两独立解是 \(F(J)\) 与 \(J^{1/3}G(J)\)。这也可由 Riemann 三点方程直接唯一确定：三阶椭圆点、二阶椭圆点、幺幂尖决定射影联络的三组指数差，三处以外无奇点且无 accessory parameter。相同相对椭圆曲线的 de Rham 射影周期经标架变化只作固定 Möbius 变换。\(X\mapsto\zeta_3 X\) 的阶三 CM 作用在两个解上特征不同，两个 CM 特征方向都已固定，因此其中分子、分母不能互相掺入。取 \(X\) 为正则参数、首项为 \(bX\) 后，有特征零恒等式
\[
           Q(T(X))=bX\,G(-X^3)/F(-X^3).                       \tag{4}
\]
同一公式可以在 \(\mathbf C\) 先读逆 \(J\) 的 Schwarz 比值，再用曲线的代数 Gauss–Manin 方程及给定 CM 两条本征线在当地读出。逆 \(J\) 的两组具体级数见 [Pacific J. Math. 272 (2014)，相应的逆函数公式](https://msp.org/pjm/2014/272-1/pjm-v272-n1-p05-s.pdf)。

### C.3. 原义的指定第一槽

设 \(\mathcal L(X)=\pm\frac12\int_0^X(1+x^3)^{-1/2}dx\)，为平移回约化三挠后的固定曲线对数。由 (2)，在度数 \(a<N\) 的窗，复合逆参数在模 \(p\) 后只相差导数单位的幂；\(\mathcal L\) 的此窗分母小于 \(p\)。由 (3),(4)，在特征零至次数 \(a\)，\(T/b\) 本身就是 \(X G(-X^3)/F(-X^3)\)。对这个后者的反函数 \(X(Z)\) 作 Lagrange 反演，得
\[
 [Z^a]\mathcal L(X(Z))=
 \frac{\pm1}{2a}[U^l](1+U)^{-1/2}
                 \bigl(F(-U)/G(-U)\bigr)^a.                  \tag{5}
\]
令 \(p=12g-1\)，则 \(l=2g\)。两 Gauss 分母在窗内除阶乘外分别出现 \(2/3+r\equiv8g+r\) 与 \(4/3+r\equiv4g+1+r\) (\(0\le r<2g\))；对充分大 \(p\) 均非零。常数项一可作逆和二项幂。因 \(a=(p+3)/2\equiv3/2\bmod p\)，(5) 模 \(p\) 只差可逆因子于 \(d_l\)。B 部已证明指定角色完整对数的所有较高返回 \(p^i L_{a+iN}\) 对 \(i\ge1\) 全被 \(p\) 除，故 (5) 真实等价于 (1)，未将它用作替代全局点格生成性的假设。


### C.4. 一个只用整数的半指标

对 \(n\ge0\) 定义固定整多项式
\[
 B_0=1,\quad B_1=0,\qquad
 B_{n+1}=-4y\,\partial_x B_n-6x^2\,\partial_y B_n
                  -n(n+1)x B_{n-1}.
\]
则在 (1) 的 \(l=(p+1)/6\) 有
\[
 d_l\equiv\frac{(-1/64)^l}{(3l)!}\,B_{3l}(0,1)\pmod p.        \tag{6}
\]
特别，只需判定 \(p\nmid B_{(p+1)/2}(0,1)\)。前四个 \(B_{3r}(0,1)\) 为 \(8,-128,-225280,2916352\)，这里列的是固定整数，没有由样本推出非零。

取 \(f=\eta^4,\ x=E_4,\ y=E_6,\ e=E_2^*\)。记 \(D=(2\pi i)^{-1}d/d\tau\)，\(\partial_k=D-k/(4\pi\operatorname{Im}\tau)\) 并在实解析函数上用 Wirtinger 导数。Ramanujan 方程给 \(12\partial_2f/f=2e\)，以及 \(12\partial(e,x,y)=(e^2-x,4ex-4y,6ey-6x^2)\)，每个分量用自己的权。故 \(12^n\partial^nf/f=P_n(e,x,y)\) 是权 \(2n\) 的整多项式。对其一阶递推取 \(e\) 偏导，用 Euler 齐次式归纳得 \(\partial_eP_n=n(n+1)P_{n-1}\)。在 \(e=0\) 代入同一递推即得 \(B_n=P_n(0,x,y)\)。在 \(\rho=(-1+\sqrt{-3})/2\)，有 \(x=e=0\) 且 \(y\ne0\)，故 \(B_{3r}(0,y)=y^rB_{3r}(0,1)\)。

令 \(W=XG(-X^3)/F(-X^3)\)，其 \(X\) 导数在零为一。逆模函数的 Schwarz 公式使 \(W\) 正比于 \(\zeta=(\tau-\rho)/(\tau-\bar\rho)\)。\(X=-E_4/(12\eta^8)\) 的导数 \(DX=y/(36\eta^8)\)，故 \((DX(\rho))^3=-y(\rho)/27\)，用的是 \(y(\rho)^2=-1728\eta(\rho)^{24}\)。而 \(d\mathcal L=\tfrac12dX/\sqrt{1+X^3}\) 在 \(\tau\) 坐标正比于 \(f(\tau)d\tau\)（由 \(1+X^3=-y^2/(1728\eta^{24})\)）。取零点正支。以 \(\zeta\) 展开权二形式，再用 \(dW/dX=1\) 定下首项，可得
\[
 [W^n]\,2\frac{d\mathcal L}{dW}
       =\frac{\partial^n f(\rho)}{n!\,f(\rho)\,(DX(\rho))^n}.
\]
这里权二展开恒等式是
\((1-\zeta)^{-2}f((\rho-\bar\rho\zeta)/(1-\zeta))
=\sum_n(-4\pi\operatorname{Im}\rho)^n\partial^nf(\rho)\zeta^n/n!\)，
也可逐项微分。代入 \(n=3r\)，再用 (5) 的特征零 Lagrange 公式，在所有 \(r\ge0\) 得
\[
 [U^r](1+U)^{-1/2}
      \left(F(-U)/G(-U)\right)^{3r+1}
       ={(-1/64)^r\over(3r)!} B_{3r}(0,1).
\]
取 \(r=l\)，则 \(3l+1\equiv3/2\bmod p,\ 3l<p\)，得 (6)。关于 CM 权二形式的椭圆点展开可参见 [Voight–Willis, *Computing power series expansions of modular forms*, §2](https://jvoight.github.io/articles/ModFormPaper-090317.pdf)。已知的超奇异 CM Taylor 高阶整除界不推出这个变化素数的半指标是否非零。[Larson–Smith, *Congruence properties of Taylor coefficients of modular forms*](https://arxiv.org/abs/1406.2999)




### C.5. 所有指定半指标在特征零非零

全体整数 \(r\ge1\) 满足
\[
                  B_{6r}(0,1)\equiv5\pmod7.                    \tag{7}
\]
考虑 C.4 的 Ramanujan 导子，写作 \(V=12\partial\)，并加入 \(f=\eta^4\) 的坐标使 \(Vf=2ef\)。向量场满足
\[
 Ve=e^2-x,\quad Vx=4ex-4y,\quad Vy=6ey-6x^2.
\]
在特征七中，曲线 \(y=1,e=x^2,f^6=(x^3-1)/1728\) 的理想是 \(V\) 稳定的。前两式直接代入，最后一式在 \(Vy=0,\ Vx=4(x^3-1)\) 下由 Leibniz 法则核验。曲线上 \(V=4(x^3-1)d/dx\)。三个三次单位根 \(a\) 全属 \(\mathbf F_7\)，部分分式给
\[
 \frac{dx}{4(x^3-1)}=\sum_{a^3=1}\frac{1}{12a^2}\,d\log(x-a).
\]
取整数 \(h_a\equiv(12a^2)^{-1}\pmod 7\)，令 \(Y=\prod(x-a)^{h_a}\)。则 \(VY=Y\)，故同为导子的 \(V^7,V\) 在 \(\mathbf F_7(Y)\) 上相等。由 \(dY/dx\ne0\) 及 \(f^6=(x^3-1)/1728\)，相继两层函数域扩张可分，等式延至整条曲线。因而 \(V^{n+6}f=V^nf\) 对所有 \(n\ge1\) 成立。在 \((e,x,y,f)=(0,0,1,1)\) 的光滑点取值得 \(B_{n+6}(0,1)=B_n(0,1)\bmod7\)。用 C.4 的 \(B_6(0,1)=-128\) 即得 (7)。


该固定素数结论只证明这些整数在特征零非零；它没有证明变化素数 \(p\) 不整除自己的半指标。


## D. 同一 Weber 点的两素数下降

设 \(p>37,\ p\equiv11\bmod12,\ K=\mathbf Q(s),\,s^2=-3,\ E:y^2=x^3+1,\ N=p+1\)。用B 部原 Weber 点 的实际 \(H=H_{3p},\, G=\operatorname{Gal}(H/K),\,\alpha=\eta_+^{-1}\)；\(V=E[p],\, k_2=\mathcal O_K/p,\ \mathcal W=\mathcal O_{K,p}\)。幂等 \(e_\beta\) 的系数通过真 CM 作用。\(S_\beta=e_\beta\operatorname{Sel}_p(E/H)\)，其系数为 \(k_2\)。在 R1954 及A 部整下降 的充分大素数范围，下述判据成立：
\[
 [U^{(p+1)/6}](1+U)^{(p-1)/2}R(U)^{(p+3)/2}\ne0\bmod p
 \ \Longrightarrow\
 S_\alpha=k_2\,e_\alpha\delta P,\quad S_{\bar\alpha}=0,\quad
 e_\alpha\Sha(E/H)[p]=0,\quad v_*(J_{p,1})=1.                 \tag{1}
\]
这里 \(R\) 先用实际 \(H_{-3p^2}\) 除 \(p\) 得到，\(P=P_1\) 如下，\(\delta\) 是全局 Kummer，\(v_*\) 是 R1930 的原位。下降的 Selmer 结论只需 \(e_\alpha\delta P\ne0\) 于全局；(1) 用更强的当地非可除性读出末项。保留短系数为零的素数。

### D.1. 所有辅助点、迹和同一标记的 Frobenius

取 squarefree \(n\)，至多两个不同辅助素因子 \(q\nmid6p\) 均惰于 \(K\)，\(q\equiv-1\bmod p\)。定义 \(H[n]=H_{3pn}\)，
\[
 z_n=(-9+pns)/2,\qquad
 P_n=(-\gamma_2(z_n)/12,\ s\gamma_3(z_n)/72).
\]
Schertz 两定理同用于这里的 \(A=1,B=9,D=-3p^2n^2\)，故 \(P_n\in E(H[n])\)、\(K(x(P_n))=H[n]\)。\(cP_n=P_n\)：\(j(z_n),j(3z_n)\) 的 Fourier 展开实值，上述两个坐标分别属于这两个实数域。等价地 \(q_{\rm an}^{-1/3},s q_{\rm an}^{-1/2}\) 在此竖线上皆实。环类群的本地单位商在 3 处为三阶，\(\mu_6/\{\pm1\}\) 同构到它；故用它唯一消去该因子，得到自然投影相容的分解
\[
 \operatorname{Gal}(H[n]/K)=G\times\prod_{q\mid n}T_q,\qquad
 T_q=\mathbf F_{q^2}^{\times}/\mathbf F_q^{\times},\quad |T_q|=q+1.
\]
事实上同理由 \(h_K=1\) 直接给 \(H[n]=H\,H_{3n}\)。\(H[n]/H\) 在 \(p\) 完全分裂，因为 \(p\) 是 \(K\) 的有理主素，在 \(H_{3n}/K\) 未歧且 Artin 类平凡。若 \(q\nmid n\) 为新辅助素，同理 \(q\) 在 \(H[n]/K\) 完全分裂，在 \(H[nq]/H[n]\) 全歧且惯性即 \(T_q\)。所以这些域在 \(p\) 都是原 \(H_w\)，\(V^{G_{H[n]}}=0\) 由真实 CM \(p\) 挠的当地轨道长 \(p^2-1>N\) 得到。

对 \(q\nmid n\) 有下列两项关系，第二式在同一选定 \(q\) 位取约化：
\[
 \sum_{t\in T_q}tP_{nq}=O,\qquad
 \widetilde{\sigma P_{nq}}=u_{q,n}\,\mathrm{Fr}_q(\widetilde{\sigma P_n})
 \quad(\sigma\in\operatorname{Gal}(H[nq]/K)),                 \tag{2}
\]
其中 \(u_{q,n}\in\mu_6\) 与 \(\sigma\) 无关，\(\mathrm{Fr}_q\) 是坐标 \(q\) 次方。

细证：在具有固定 Weil 配对的 \(X(6)/K\) 上用函数 \(\Phi(z)=(-\gamma_2(z)/12,s\gamma_3(z)/72)\) 映到 \(E\)。其复合 \(j=-1728x^3\)；全部尖映到 \(O\)。两 Weber 函数的六次层变换角色给一个正规商，几何甲板群为交换化循环六阶，其元素即 \((x,y)\mapsto(\zeta x,\pm y)\)。更具体，\(\mathrm{PSL}_2(\mathbf Z)\) 在两个函数上的作用通过阶三、阶二角色，\(T\) 的像阶六；故核是交换子群，模六约化后为几何满标记甲板群的特征子群。任意行列式重标正规化此核。因此好 \(q\) 的完整同源对应在两分支间固定配对重标后下降到该商；固定对角重标选标准 \(\operatorname{diag}(q,1)\) 的解析分支 \(z\mapsto qz\)。对应和这一商都定义于 \(K=\mathbf Q(\zeta_6)\)。

由 \(z_{nq}=qz_n+9(q-1)/2\)，\(P_{nq}\) 是该分支输出再作一个固定甲板单位。整个输出次数 \(q+1\)；对应在 \(K\) 上，\(P_{nq}\) 在 \(H[n]\) 上的真实轨长已为 \(q+1\)，故固定该单位后全部输出恰是上述轨。明确在源细曲线 \(F=X(6)\) 上计算实际对应。置 \(\Gamma_6^\pm=\{\pm I\}\Gamma(6),\,D=\operatorname{diag}(6,1)\)。逐矩阵有 \(D^{-1}\Gamma_6^\pm D=\Gamma_0(36)\)：右边的 \(a,d\bmod6\) 必为相同的 \(\pm1\)，其余两入格条件由共轭给出。\(D\) 与 \(\operatorname{diag}(q,1)\) 交换，故满六两固定配对分支间的相应好双陪集变成 \(\Gamma_0(36)\) 的通常好 \(T_q\)。唯一微分 \(\eta(6z)^4\,dz\) 的 \(a_q=0\)（\(q\equiv5\bmod6\)），所以这个同态在 \(\operatorname{Jac}(F)\) 上为零。对任何源细点 \(r\) 及任一尖 \(c_0\)，将 \(T_q([r]-[c_0])=0\) 沿靶 \(\Phi:F\to E\) 推前。由同源核运输六标记，得到的正项为从 \(r\) 出发的全部 \(q+1\) 个标记商的 \(\Phi\) 像；负项全部是 \(O\)。这给实际点群第一式。这里 \(\Phi\) 是次数十二的商映射，未将商曲线的均匀群 \(\Gamma'\) 与 \(\Gamma_0(36)\) 识别。

在 \(q\) 的好细模型，CM 源因 \(q\) 惰且 \(q\nmid pn\) 约化超奇异。其几何阶 \(q\) 子群唯一，是相对 Frobenius 的核：\(E[q]\) 没有 étale 或乘法子群，唯一 \(\alpha_q\) 子群由 \(a\)-数一给出。故所有同源输出都按相对 Frobenius 运输**同一个**完整六标记，再作上述固定行列式重标。该重标及常数系数的 Frobenius 扭回在正规商上诱导一个固定覆叠同构，保 \(j\)；在特征 \(q>3\)，函数域 \(y^2=x^3+1,\,j=-1728x^3\) 上的此类同构恰为上述六个单位。重标和附加 \(T^{9(q-1)/2}\) 不依源，且原对应／甲板单位定义于 \(K\)。所以对每个 \(\sigma\) 的成对输入输出均给同一 \(u_{q,n}\)，即 (2)。特别 \(\mathrm{Fr}_q\,b=\bar b\,\mathrm{Fr}_q\) 对真 CM \(b\in\mathcal O_K\) 成立；在有限群 \(p\) 部延到 \(\mathcal W\)。
### D.2. 真实导数类、坏处、有限／奇异关系

选 \(T_q\) 生成元 \(t_q\)，令 \(D_q=\sum_{i=1}^{q}i t_q^i,\ D_n=\prod_{q\mid n}D_q\)。由 \((t_q-1)D_q=q+1-\sum_{T_q}t\) 和 (2)，\(D_nP_n\bmod p\) 在 \(H[n]/H\) 不变。因为 \(V^{G_{H[n]}}=0\)，inflation–restriction 给唯一
\[
 k(n)\in H^1(H,V),\qquad
 k(n)|_{H[n]}=\delta(D_nP_n).
\]
\(k(1)=\delta P\)，\(c\,e_\beta k(n)=(-1)^{\omega(n)} e_\beta k(n)\) 对 \(\beta=\alpha,\bar\alpha\) 成立。确因 \(c t_q c^{-1}=t_q^{-1},\,cD_q c^{-1}\equiv-D_q\bmod p\)，且 \(c\) 同时在 \(G\) 取逆、在系数取共轭，故保持 \(e_\beta\)。

在 \(v\nmid6pn\)，扩张未歧、曲线好，\(k(n)\) 在惯性上的限制从上层为零，故为有限类。在 \(v\mid p\) 上层完全分裂，故确属当地 Kummer。在 \(v\mid2\) 亦因 \(2\) 为有理惰主素而在 \(H[n]/H\) 完全分裂。在 \(v\mid3\) 的当地相对次数素于 \(p\)：\(H_{3n}/K\) 在三处的惯性阶整除 \(|\mathcal O_{K,3}^\times/\mathbf Z_3^\times(1+3\mathcal O_{K,3})|=3\)；其分歧素元 \(s^2=-3\) 为有理标量，以有理主元在其它地方的有理局部单位消去，故其 Artin 像的平方为一。当地次数整除六。restriction/corestriction 遂将当地有限条件下降。以上均保持 \(\mathcal W\) 和 \(G\) 的整作用，故对投影类也成立。

写 \(H_w=K_q\) 于一个 \(w\mid q,\ q\nmid n\)。此域剩余 \(\mathbf F_{q^2}\)，\(\mathrm{Fr}_{q^2}=[-q]\) 在特殊纤维（\(E\) 在 \(q\) 的真迹为零）。故 \(V\) 在 \(K_q\) 平凡，临界两空间
\[
 H^1_f(K_q,V)\ \cong\ V,\qquad
 H^1(K_q,V)/H^1_f(K_q,V)\ \cong\ V
\]
分别由算术 Frobenius、一个满 \(p\) 的驯惯性生成元取值识别；第二式在此已选生成元。局部 Tate 配对使两空间对偶，有限与有限正交。有限 Kummer 在好约化下是 \(\widetilde E(\mathbf F_{q^2})/p\to V,\ z\mapsto[-(q+1)/p]z\)，模 \(p\) 值确为同构，因为 \(\widetilde E(\mathbf F_{q^2})=\widetilde E[q+1]\)。于是：
\[
 \partial_w e_\beta k(nq)\ne0
 \quad\Longleftrightarrow\quad
 \operatorname{loc}_w e_{\bar\beta}k(n)\ne0,\qquad
                         \beta=\alpha,\bar\alpha.               \tag{3}
\]

为核 (3)，因 \(q\) 在 \(H[n]\) 分裂，可在该上层的同一完备域计算。置 \(X=D_n D_qP_{nq},\ Y=D_nP_{nq}\)，则 \((t_q-1)X=(q+1)Y\) 为**实际点等式**。取 \(pR=X\)，选驯惯性 \(\tau\) 映到 \(t_q\)。唯一下降 cocycle 在 \(\tau\) 上的值为
\[
 \tau R-R-[(q+1)/p]Y .
\]
更一般地对每个 \(\sigma\)，\(\sigma X-X=pQ_\sigma\) 在 \(E(H[nq])\) 的解唯一，因该域无 \(p\) 挠；\(Q_\sigma\) 为 cocycle，减去它给上述下降。惯性在全部剩余点平凡；故奇异值约化是 \(-[(q+1)/p]\widetilde Y\)。由 (2) 对 \(D_n\) 的每个共轭项适用，得到 \(u_{q,n}\mathrm{Fr}_q\) 乘有限 Kummer 值。对幂等不能把 Frobenius 当作 \(k_2\) 线性：对每个 \(g\in G\) 在 (2) 中代入 \(gt\) 并保持同一 \(w\)，再按 \(\beta(g)^{-1}\) 加权，Frobenius 移过该权取共轭，故得到 \(u_{q,n}\mathrm{Fr}_q\) 作用在 \(e_{\bar\beta}\) 的有限值上。左右其它可能的惯性生成元单位均可逆。这给 (3)，且不要求 \(p^2\nmid q+1\)。
### D.3. 在真正剩余 CM 群上的同素数选择

令 \(L=H(E[p])\)。\(\operatorname{Gal}(L/H)\subset k_2^\times\) 阶素于 \(p\)，含非标量三次单位：在二处 \(H/K\) 未分歧，而 R1913 的实际 Hecke 角色 \(\psi_0((a))=u(a)a,\ u(a)a\equiv1\bmod2s\) 的二处惯性正是 \(\mu_3\)。例如在导子 \(2sp\) 的射线群选择 \(a\equiv1\bmod sp\) 且 \(a\bmod2\) 遍历 \(\mathbf F_4^\times\)；其 Artin 像来自二处单位，\(\bar\psi_0(a)=u(a)\) 遍历 \(\mu_3\)。\(p\equiv2\bmod3\)，故此作用生成整个 \(k_2\) 标量代数。特别 \(V\) 作为 \(\mathbf F_p\) 表示不可约，交换子代数是 \(k_2\)。

设 \(a_1,\ldots,a_r\) 是 \(k_2\) 线性无关的 \(H^1(H,V)\) 中的类，各在某个 \(G\)-特征空间，且 \(c a_i=a_i\)。存在无穷多个上述辅助 \(q\) 和 \(w\mid q\)，使各 \(\operatorname{loc}_w a_i\) 可分别指定为零或非零，且 \(q\) 避开它们的分歧。证明：由 \([L:H]\) 素于 \(p\)，限制到 \(G_L\) 得独立的连续同态 \(f_i:G_L\to V\)。其联合像作为 \(\mathbf F_p\) 空间稳定于实际三次标量，故为 \(k_2\) 子空间。若不满 \(V^r\)，因 \(V\) 为一维 \(k_2\)，会有一个非零 \(k_2\) 线性关系，矛盾。其核的共同固定域对 \(H\) 正规，且因 \(G,c\) 稳定每个类所在的线，对 \(\mathbf Q\) 也正规；也可径取正规闭包。取 \(v\in G_L\) 使 \(f_i(v)\) 任意指定。应用 Chebotarev 于 \(cv\) 的共轭类，选择上方素位以固定该代表。\(q\) 惰于 \(K\)，且 \(\det(cv)|_V=-1\)，故 \(q\equiv-1\bmod p\)。在 \(w\mid q\) 的 Frobenius 是 \((cv)^2\)，在 \(L\) 上平凡，且
\[
       f_i((cv)^2)=(1+c)f_i(v).
\]
这里 \(c\) 在 \(V\) 半线性，是有一维 \(\mathbf F_p\) 不动部的对合，故所需零／非零独立可达。若某个 \(c a_i=-a_i\)，可先乘 \(s\) 使其为正而不改变局部消失。\(c\)-稳定的 \(k_2\) 空间有一个由不动向量组成的基底，这是二次有限域的 Galois 下降（亦直接用 \((1+c)/2,(1-c)/(2s)\) 分解）。此处并未使用剩余 \(\mathrm{GL}_2\) 满像或 \(p\equiv1\bmod|G|\)。

### D.4. 两次全局互反

记 \(A=e_\alpha k(1)\)，先只假 \(A\ne0\) 于全局。若 \(S_{\bar\alpha}\ne0\)，取其中非零 \(c\)-不动元 \(b\)。因 \(\alpha\ne\bar\alpha\)，它与 \(A\) 独立。按 D.3 选 \(q,w\) 使二者当地皆非零。由 (3)，\(C=e_{\bar\alpha} k(q)\) 的奇异值非零。\(C,b\) 在 \(q\) 外均为有限类，配对为零。在同一个 \(w\)，可取 \(t\in k_2\) 使 \(t b\) 的有限值与 \(C\) 的奇异值配对非零：非零有限值的 \(k_2\) 倍遍历全部有限空间。每个 \(g w,\ g\in G\) 上的局部不变量相等：搬回 \(w\) 后两个类均乘 \(\bar\alpha(g)^{-1}\)，它作为 CM 标量对 Weil 配对的乘子是范数一。故全局和为 \(N\) 倍非零值，与全局 Tate 互反矛盾。于是 \(S_{\bar\alpha}=0\)。

若 \(S_\alpha\) 有独立于 \(A\) 的第二个元，取这样的 \(c\)-不动元 \(b\)。按 D.3 选 \(q_1,w_1\) 使 \(\operatorname{loc}_{w_1}A\ne0,\operatorname{loc}_{w_1}b=0\)，后者在该素数上全部共轭位均零。(3) 给 \(C_1=e_{\bar\alpha}k(q_1)\ne0\) 于全局。它在 \(c\) 下为负，与 \(b\) 属互异 \(G\) 角色。再用 D.3 选 \(q_2\ne q_1\) 使同一处 \(C_1,b\) 均非零。由 (3)，\(C_2=e_\alpha k(q_1q_2)\) 在 \(q_2\) 有非零奇异值。在 \(q_1\) 上 \(b\) 为零，其它非 \(q_2\) 位均为有限配对；在 \(q_2\) 同上取一个 \(k_2\) 标量，全部 \(N\) 个局部和非零。全局互反再给矛盾。因此 \(S_\alpha=k_2 A\)。真实点 Kummer 列立即给 \(e_\alpha\Sha(E/H)[p]=0\)。

短系数非零时，B 部 (4) 证明 \(A\) 在唯一原 \(p\) 位非零；原 Kummer 线已由同一类生成，其上局部化单射。A 部固定 \(E_0\) 的积分比较 将真实 Sha 零和此点格的局部本原性都传回同一指定 \(\lambda_*\)。R1913、R1930 的正向判据遂给 \(b_{h',2}\ne0\)，即 (1)。若短系数零，此法不判该点的全局整指数，未证其逆命题，也未排除原问题全部大素数。

### D.5. 怎样从一个短窗零得到原位反例

以上下降给出在一项可独立核验的条件下的双向结论。取任一上述辅助 \(q\)，令 \(t_q=(q+1)/p\)（本节仅作整数）、\(w\mid q\)，定义
\[
 B_{q,w}=\frac1N\sum_{g\in G}\alpha(g)^{-1}
             [-t_q]\,\widetilde{gP}_w\quad\in E[p].
\]
方括号乘法得到实际 \(E[p](\mathbf F_{q^2})\) 后，\(\alpha(g)^{-1}\bmod p\) 按有序的真 CM 模 \(p\) 作用，故是确定的有限域证明数据。它等于 \((\operatorname{loc}_w A)(\mathrm{Fr}_{q^2})\)。若某个 \(B_{q,w}\ne0\)，则
\[
      v_*(J_{p,1})=1\quad\Longleftrightarrow\quad \mathcal C_p\ne0.
                                                                    \tag{4}
\]
反之，若 \(A\ne0\) 于全局，D.3 的一类情形给无穷多个这种 \(q,w\)；若 \(A=0\)，全部 \(B_{q,w}\) 均零。因而 (4) 的额外条件恰是所选实际点在原全局整线上的本原性，可用一个有限见证证明。

确实由 D.3–D.4，全局 \(A\ne0\) 已给 \(S_\alpha=k_2 A\)，真实 Sha 为零，且 \(e_\alpha P\) 生成秩一 \(\mathcal W\) 点格。故在这种素数上原严格门只问这个生成元在原 \(p\) 处是否本原，Weber 短窗给出 (4) 两向。特别，一个短窗零加上一个非零 \(B_{q,w}\) 会直接给 \(b_{h',2}=0\) 的真正反例；一个短窗零自身尚不能。这里未找到满足这两个条件的素数，也不把有限测试的阴性当作结论。

实际上指定 \(e_\alpha P\) 在特征零恒非零。令 \(g_b\pi=\chi(g_b)\pi\)。在B 部公式 (5) 取指数一，首项非零模 \(p\)，所有较高返回消失（首次 \(1+N\equiv2\bmod p\)）；故 \(e_\chi P\) 在特征零非零。原 \(\alpha=\chi^{1+N/2}\)，且 \((1+N/2,N)=1,\ 1+N/2\equiv1\bmod3\)。因此 \(\zeta_N\mapsto\zeta_N^{1+N/2}\) 固定 CM 系数域 \(K\)，在 \(E(H)\otimes_{\mathcal O_K}K(\mu_N)\) 共轭标量并固定实际 \(P\) 给 \(e_\alpha P\ne0\)。其指定 \(p\) 槽的饱和指数仍可被 \(p\) 除。

一手出处：R. Schertz, *Weber's class invariants revisited*, Th. 2–3, https://www.numdam.org/item/JTNB_2002__14_1_325_0.pdf ；满六 Hecke 的模型和轨道计算见 R1742 §2。M. Bertolini–H. Darmon, *Kolyvagin's descent and Mordell–Weil groups over ring class fields*, §§2–3, https://math.mcgill.ca/darmon/pub/Articles/Research/04.Kolyvagin-descent/paper.pdf ，提供导数方法的背景。其互素导子与剩余群假设不适用，以上 D.1–D.4 单独给出这里所需的两级证明。
