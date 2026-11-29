# R1349：惰分母处三个非零 Hecke 临界值的二阶同余

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

沿用 [R1346](R1346-original-denominator-prime-split-class-quotients-and-CM-elliptic-units.md) 的四个 \(M=M_d\)、同一素指标完幂 \(B_r=Z^p>1\)。取任一在 \(L=\mathbf Q(\sqrt{-3})\) 惰性的原分母素数 \(q\mid B_r\)。令 \(\psi\) 为 \(M/L\) 的 Hecke 角色，\(\mathfrak f=(f)\) 为其导子，\(\Omega\mathcal O_L\) 为相对于 \(dx/(2y)\) 的周期格。固定同一平滑理想 \(\mathfrak a=(5)\)。沿用 Rubin §7 的去导子 Euler 因子记号，以
\[
 b_m=\frac{12(-1)^{m-1}}m\, f^m\bigl(25-(-5)^m\bigr)
                \Omega^{-m}L_{\mathfrak f}(\bar\psi^{\,m},m),\qquad
                   j=q^2+q-1                                                   \tag{LV.1}
\]
定义 \(L\) 中的代数数。于 \(K=L_{(q)}=\mathbf Q_{q^2}\) 记 \(\sigma\) 为非平凡未分歧自同构。则
\[
  b_q,\ b_j,\ q b_{q^2}\in\mathcal O_K,\qquad
              q b_{q^2}\equiv \sigma(b_q)+q\,\sigma(b_j)
                          \pmod{q^2\mathcal O_K}.                              \tag{LV.2}
\]
三个 \(L\) 值本身均非零，因 \(m>2\) 时 Euler 积在 \(s=m\) 绝对收敛且无零，平滑因子也非零。相反，\(b_1=0\) 已由 \(G\) 非挠和 Coates–Wiles 定理支付。(LV.2) 是 R1346 第一层全局单位幂条件在该惰位的剩余局部坐标，适用范围没有要求 \(q=r\) 或 \(r\equiv2\bmod3\)。

## 1. 同一曲线、平滑与 tame 参数

\(5\nmid6d\) 在 \(L\) 惰性。立方在 \(\mathbf F_5\) 双射，故 \(M/\mathbf F_5\) 的迹为零，Frobenius 平方为 \([-5]\)，于是 \(\psi((5))=-5,\ N(5)=25\)。对 \(q> 7,\ q\nmid6d\)，此平滑理想符合 [Rubin Proposition 11.6 证明、Definitions 7.16、8.1 与 Theorem 7.17](https://swc-math.github.io/aws/1999/99RubinCM.pdf) 的单位生成条件，因为 \(25-(-5)=30\) 为 \(q\) 单位。该 Proposition 的分布式表明在自然 \(\chi\) 上，其他允许平滑的相容单位序列皆属 \((5)\) 对应序列生成的群环子模。本文只须用这个选定的真实单位。

令 \(\Lambda=\Lambda_{M,(5),S}\in L(M)^\times\) 为 R1346 §4 的完整导子平移乘积。写 \(z=-x/y\)，Rubin Theorem 7.22(i) 给 \(\Lambda(z)\in\mathcal O_K[[z]]^\times\)。定下 \(\psi((q))^{-1}\Omega\) 的同一复均匀化标记 \(T\in M[q]\setminus\{0\}\)，于惰位的好超奇特殊纤维它属于形式群。\(F=K(M[q])\) 是度 \(E=q^2-1\) 的全分歧 tame 扩张；\(\Delta=(\mathcal O_K/q)^\times\) 通过自然乘法作用，\(v_q(z(T))=1/E\)（Rubin Corollary 5.20 与 Lemma 7.3）。取 Teichmüller 单位 \(\mu_E\subset\mathcal O_K^\times\)，并按它在形式群上的真实 CM 作用记 \([a]\)。此作用由 \(\mathcal O_L\) 完备化而来：等价地在形式对数下 \([a](z)=\log_M^{-1}(a\log_M(z))\)，每个固定系数是 \(a\) 的连续多项式函数，\(\mathcal O_L\) 的整自同态给出整系数极限。设
\[
               t_0(z)=E^{-1}\sum_{a\in\mu_E}a^{-1}[a](z).
\]
\(t_0'(0)=1\)，\(t_0([b]z)=b t_0(z)\)。\(\varpi_0=t_0(z(T))\) 还是均匀子，并有 \(\varpi_0^E/q\in\mathcal O_K^\times\)，因 \(\Delta\) 固定其 \(E\) 次方。由同样的立方双射，所有惰性 \(q\) 满足 \(a_q(M)=0\)，故特殊纤维 Frobenius 平方是 \([-q]\)。在 \(t_0\) 中 Frobenius 平方给 \(t_0^{q^2}\)，因为其系数模 \(q\) 属 \(\mathbf F_{q^2}\)；\([-1]\) 为 \(t_0\mapsto-t_0\)。所以 \([q](t_0)\equiv-t_0^{q^2}\bmod q\)。该幂级数与 tame 乘法交换，仅含次数 \(1\bmod E\) 的项。将 \(T\) 代入后除以 \(\varpi_0\)，得 \(0=q+\kappa\varpi_0^E+O(\varpi_0^{2E})\)，\(\kappa\equiv-1\bmod q\)。因此 \(h_0=\varpi_0^E/q\equiv1\bmod q\)。在 \(1+q\mathcal O_K\) 内用 Hensel 取唯一 \(u\) 使 \(u^E=h_0^{-1}\)。以后 \(t=u t_0,\ \varpi=t(z(T)),\ \varpi^E=q\)。未改变当地底域。

设 \(\lambda(t)=\log_M(z(t))\)。它的形式线性项 \(c=u^{-1}\equiv1\bmod q\)，满足 \(\lambda([a]t)=a\lambda(t)\)，因此
\[
 \lambda(t)=ct+v t^{q^2}+O(t^{2q^2-1}),\qquad qv\equiv-c\bmod q.                \tag{LV.3}
\]
确实 \(\lambda'\) 整，\(m[t^m]\lambda\in\mathcal O_K\)，而 \(\lambda(\varpi)=0\) 因 \(T\) 为扭点。将此等式除以 \(\varpi\)；后续项 \(m=1+sE,\ s\ge2\) 的赋值至少 \(s-v_q(m)\ge1\)。这里 \(s=2,3\) 从 \(m\bmod q\) 直接核，其余由 \(m<q^2s\)、\(q>7\) 得到。故 \(qv\in\mathcal O_K\) 并有 (LV.3)。

## 2. 第一层自然型单位对数的整格

令 \(U_i=1+\varpi^i\mathcal O_F\)。自然 \(\mathbf F_q\)-不可约型 \(\chi\) 由 Teich 角色 \(a,a^q\) 的整轨道组成。用 \(e_\chi\in\mathbf Z_q[\Delta]\) 投影。\(U_i/U_{i+1}\cong\mathbf F_{q^2}\)，\(\sigma_a\) 在其上乘 \(a^i\)。所以其 \(\chi\) 部恰在 \(i\equiv1,q\bmod E\) 时为整层，其他层为零。R1346 已付 \(\mu_F^\chi=0\)，当地的 \(q\) 次根单位也属范数特征 \(a^{q+1}\)，更高 \(q\) 次根不在 \(F\)。故普通当地对数在 \(e_\chi U_1\) 上单射。

用 Artin–Hasse 级数 \(A_q(X)=\exp(\sum_{n\ge0}X^{q^n}/q^n)\in1+X\mathbf Z_q[[X]]\)。其整性亦由乘积 \(\prod_{q\nmid m}(1-X^m)^{-\mu(m)/m}\) 逐系数得出。对每个 \(x\in\mathbf F_{q^2}\) 记 \(\widehat x\) 为 Teich 提升。下列两组投影单位拓扑生成 \(e_\chi U_1\)：
\[
        e_\chi A_q(\widehat x\varpi),\qquad
                       e_\chi A_q(\widehat x\varpi^j).
\]
其首层分别为 \(1,j\) 的所有剩余系数。若 \(w\in U_i\setminus U_{i+1}\)，\(qi\ne E+i\)，则 \(w^q\) 的首层为 \(\min(qi,E+i)\)，剩余系数映射是 Frobenius 或恒等，均双射。第一组幂依次覆盖 \(1,q,q^2,q^2+E,\ldots\)，第二组覆盖 \(j,j+E,\ldots\)，恰穷尽上述两余类。逐层相消并完备化即证。

在 \(e_\chi F\) 中以 \(\varpi,\varpi^q\) 为 \(K\) 基写 \(\log w=A\varpi+B\varpi^q\)。两组 Artin–Hasse 对数在投影前已经仅有这两个坐标。所有可能的 \((A,B)\) 正是
\[
 A=a x+a' y^\sigma,\qquad B=b x^\sigma+b'y,
                               \qquad x,y\in\mathcal O_K.
\]
这是因为 Teich 元张成 \(\mathcal O_K\) 的 \(\mathbf Z_q\) 格，且 \((\widehat x)^q=(\widehat x)^\sigma\)。用 \(\varpi^E=q\) 直接取前项得
\[
 a=q^{-1}+1+O(q^2),\qquad b=q^{-1}+O(q^2),\qquad
                 a'\in q^q\mathcal O_K,\qquad b'=q+O(q^3).                     \tag{LV.4}
\]
前两项来自幂次 \(1,q,q^2\)；后续的 \(q^3\) 项在 \(\varpi^q\) 坐标已有赋值 \(q-3\)，\(q^4\) 项在 \(\varpi\) 坐标有赋值 \(q^2-3\)。第二组首两项是 \(\varpi^j=q\varpi^q,\ \varpi^{qj}/q=q^q\varpi\)，以后幂次的赋值严格超过所列界。这四个常数都在 \(\mathbf Q_q\)。矩阵 \(\left(\begin{smallmatrix}a&a'\\ b&b'\end{smallmatrix}\right)\) 把 \((x,y^\sigma)\) 送到 \((A,B^\sigma)\)，行列式为单位。\(A\in\mathcal O_K\) 等价于 \(x\in q\mathcal O_K\)，此时 \(B\) 也整。再用逆矩阵第二行与 (LV.4) 得，当 \(A\) 整时，
\[
 w\in(e_\chi U_1)^q
       \ \Longleftrightarrow\
                   A-(1+q)B^\sigma\equiv0\bmod q^2.                            \tag{LV.5}
\]
这里的两个格基及幂映射保留了 \(\varpi^{q^2}/q^2\) 一项的实际分母。

## 3. 真单位的三个系数

置 \(f_*(t)=\Lambda(z(t))/\Lambda(0)\in1+t\mathcal O_K[[t]],\ H(t)=\log f_*(t)=\sum H_m t^m\)。由 [Rubin Theorem 7.17 及 7.22](https://swc-math.github.io/aws/1999/99RubinCM.pdf) 与 \(dx/(2y)\) 的不变微分归一，
\[
                        H(t)=\sum_{m\ge1} b_m\,\lambda(t)^m.
\]
CW 的 Theorem 10.1 和 \(G\) 非挠给 \(b_1=H_1=0\)。Rubin 的真实单位在 \(F\) 是 \(\Lambda(z(T))\)，分掉的常数在 \(K\)，被非平凡 \(e_\chi\) 所杀。所以把 \(H(\varpi)\) 投影正好是 R1346 (DU.3) 的当地对数。可逐项投影因正参数上对数收敛。写其坐标如 §2，则
\[
 A=\sum_{s\ge0}q^s H_{1+sE}\equiv qH_{q^2},\qquad
 B=\sum_{s\ge0}q^s H_{q+sE}\equiv H_q+qH_j\pmod {q^2}.                       \tag{LV.6}
\]
确切地，\(mH_m\in\mathcal O_K\) 因 \(f_*'/f_*\) 整。在两和的 \(s=2,3\) 时相应指标模 \(q\) 非零；\(s\ge4\) 时指标小于 \(q^2(s+1)\)，故 \(s-v_q(m)\ge2\)。又 \(f_*=1+O(t^2)\)，直接展开 \(\log(1+(f_*-1))\)，计算 \(H_q\) 时参与的分母均小于 \(q\)，计算 \(H_{q^2}\) 时均小于 \(q^2\)。故 \(H_q,H_j,qH_{q^2}\) 均整。于是 (LV.5) 适用，给
\[
                 qH_{q^2}\equiv (1+q)(H_q+qH_j)^\sigma\bmod q^2.
\]
由 (LV.3) 及 \(b_1=0\) 恰有 \(H_q=c^q b_q,\ H_{q^2}=c^{q^2}b_{q^2},\
H_j=c^j b_j+q c^{q-1}v b_q\)。这也付清 (LV.1) 所需整性。由于
\(c^q,c^{q^2}\equiv1\bmod q^2\)、\(c^j\equiv1\bmod q\)，而
\((1+q)(1+q^2v/c)\equiv1\bmod q^2\)，代入即得 (LV.2)。

## 4. 局部范数与实际全局范围

仅有局部范数相容性和一阶导数为零尚容许 (LV.5) 失败。取 §2 第二组的 \(w=e_\chi A_q(\varpi^j)\)。其深度为 \(j\)，第一坐标整，但格基中 \(y=1\)，故不是 \(q\) 次幂。令 \(K_\infty/K\) 为同一 CM 形式群的全部 \(q\) 幂扭点塔；当地它是阿贝尔扩张。\(N_{F/K}w=1\)，由当地互反的范数函子性，\(w\) 是每个有限高层到 \(F\) 的范数。塔全分歧，单位的范数原像可取为单位。紧致性、再施 \(e_\chi\) 给范数相容提升 \(\mathbf w\)。[Rubin Theorem 12.3、Remark 12.5 及 Lemma 12.14](https://swc-math.github.io/aws/1999/99RubinCM.pdf) 给其当地 Coleman 幂级数和满射 \(\delta_\infty:U_\infty^\chi\to T_qM\)，其值为 \((\psi((q))-1)(f_{\mathbf w}'(0)/f_{\mathbf w}(0))\) 乘固定的扭模生成元。因 \(w\in U_j\)，在 \(\varpi^2\) 之前看 \(f_{\mathbf w}(z(T))\) 即得 \(f_{\mathbf w}'(0)\equiv0\bmod q\)：常数在 \(K\)，且 \(v_F(q)=E>1\)。故 \(\delta_\infty(\mathbf w)\in qT_qM\)。取高层自同构 \(\gamma\) 在扭模以 \(1+q\) 作用，固定 \(F\)。以 \((\gamma-1)\mathbf y\) 修正提升，其中 \(\delta_\infty(\mathbf y)=-\delta_\infty(\mathbf w)/q\)。得到一阶对数导数严格为零的范数相容单位，其第一层仍为 \(w\)。

这说明仅当地分布及首导数不能推出二阶条件。式 (LV.2) 所用的全局输入是 R1346 在真实单位上的 \(q\) 次幂；它仅使用第一扭层，未把较高扭层的类群商当作第一层中更高的单位幂。三个非零临界值是否对给定 \(d,q\) 违反这个同余仍须独立判断。