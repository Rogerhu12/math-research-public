# R1351：同一惰素指标与指数处两个全局单位角色及费马商消元

2026-11-29。**已证明（必要条件，尚未排空原分支）。**

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

沿用 [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md)、[R1337](R1337-original-CM-generators-of-four-Mordell-sequences.md) 的四条 \(M_d:y^2=x^3+(3d)^3\)，\(d=19,43,67,163\)。假设素指标真完幂 \(B_r=Z^p>1\) 发生于 \(r=p\)，且 \(p\equiv5\bmod6\) 充分大。令 \(L=\mathbf Q(\sqrt{-3})\)、\(E_0:Y^2=X^3+1\)，在 \(\sqrt{3d}\) 上以 \(X=x/(3d),Y=y/(3d)^{3/2}\) 运送原自由生成元到 \(P\)。取
\[
             A=X(P)=8,\ 80,\ 440,\ 53360
\]
中的相应值。对 \(F=L(E_0[p])\)、\(\Delta=\mathrm{Gal}(F/L)\)、任意非零 \(T\in E_0[p]\)，记 \(w=1/X(T)\)，\(\lambda:\Delta\to\mathbf F_{p^2}^{\times}\) 为自然乘法角色。对 \(h=1,2\) 置 \(u_h=(-1)^{h-1}A^h\)，\(\chi_{2h}=\{\lambda^{2h},\lambda^{2hp}\}\) 为同一个 \(\mathbf F_p\)-不可约型的整个轨道。则在 \(F^\times/F^{\times p}\) 中有
\[
             e_{\chi_{2h}}[(1-Aw)(1+w)^{u_h}]=0.                         \tag{FC.1}
\]
以下给出其在惟一 \(p\) 位的精确后果。取形式变量 \(x=s^2=1/X\)，规定
\[
 P_*(x)=\sum_{j\ge0}\frac{(-1)^j\binom{2j}{j}}{4^j(6j+1)}x^{3j},\quad
 W_h(x)=-\frac A{1-Ax}+\frac{u_h}{1+x},\quad N=(p^2-1)/2.
\]
以 \(P_{<N}\) 表示只取 \(x\)-次数小于 \(N\) 的项，\(\ell=\log P_*\)。在下式涉及的次数上系数均可取模 \(p\)。置
\[
 D_h=\frac{2}{2h-1}[x^{N+h-1}]W_h P_{<N}^{\,1-2h},\qquad
                  L_h=[x^{hp-1}]W_h\ell .
\]
则在 \(\mathbf F_p\) 中，原点必满足
\[
  D_h=-A^h\frac{A^{p-1}-1}{p}-2L_h\quad(h=1,2),\qquad
             D_2-A D_1+2(L_2-A L_1)=0.                                  \tag{FC.2}
\]
最后一式仅依赖剩余类 \(A\bmod p\)。第一式的 \(h=1\) 行在每个 \(\bar A\ne0,-1\) 上指定惟一 \(A\bmod p^2\)。这两行用同一原点及同一 \(p\) 位；下文未证明末式对四个指定整数恒非零。

## 1. 同一扭点函数在全部有限位的理想

设 \(F_a(T)=(X(T)-a)/(X(T)+1)\)。以下两个元素分别属于理想赋值全为 \(p\) 倍的虚单位群和整环单位群：
\[
                  \alpha=\tfrac14F_A(T)^3,\qquad
                  \beta=\tfrac{27}{16}F_0(T)^6.                            \tag{FC.3}
\]
各线性因子全非零。若 \(\ell\nmid6dp\)，\(E_0\) 好约化，\(F/L\) 及添 \(\sqrt{3d}\) 都在 \(\ell\) 未分歧。\(T\) 约化仍有阶 \(p\)，不会是无穷点、\(X=-1\) 的二挠或 \(X=0\) 的三挠。若 \(X(T)=A\) 模该位，则 \(\bar T=\pm\bar P\)。此处 \(Y\) 是单位，故 \(X-A\) 在这两个有穷点都是整局部参数。平移到原点后，\([p]\) 在形式群是整自同构；因 \([p]T=0\)，\(X(T)-A\) 的赋值等于 \([p]P\) 的形式参数深度。原曲线在此的短式为好模型，扭同构尺度为单位，故此深度就是 \(v_\ell(B_p)\in p\mathbf Z\)。若没有相遇则该赋值为零。

在 \(d\) 处，\(E_0\) 好，\(Y(P)^2=A^3+1\in\mathbf Z\) 的 \(d\) 赋值为正奇数，因为 \((3d)^3(A^3+1)=y(G_d)^2\) 且 \(d>3\)。故 \(P\) 约化为二挠，而 \(T\) 仍有阶 \(p\)，两分式均为单位。在 \(p\) 处 \(E_0\) 好超奇异，\(T\) 在形式群，\(X(T)\) 有负赋值，两分式均约化为一。

以下在好约化扩域内以 \(v_\ell(\ell)=1\) 计算，可直接限制回 \(F\)。在二处添 \(u^3=2\)，代 \(X=u^2 x',Y=2y'+1\) 得 \(y'^2+y'=x'^3\)，为好模型。约化中 \(x'=0\) 的两点阶三，于是 \(v_2(X(T))=2/3\)。由 \(8\mid A\)，得 \(v_2(F_A)=v_2(F_0)=2/3\)。在三处添 \(u^4=3\)，令 \(X+1=u^2x',Y=u^3y'\)，得 \(y'^2=x'^3-u^2x'^2+x'\)，亦为好模型。约化中 \(x'=0\) 的点阶二，所以 \(v_3(X(T)+1)=1/2\)。\(9\mid A+1\) 故 \(v_3(F_A)=0,v_3(F_0)=-1/2\)。这些赋值恰被 (FC.3) 的常数消去。

## 2. 固定分裂平滑及两个分别的一维单位空间

Rubin Corollary 5.20 给 \(\Delta=(\mathcal O_L/p)^\times\)，在当地全分歧。其两型都非平凡，亦不同于根单位的范数特征 \(\lambda^{p+1}\)。Rubin Lemma 9.1 给每个 \(e_{\chi_m}(\mathcal O_F^\times/\mathcal O_F^{\times p})\) 是一维 \(\mathbf F_{p^2}\) 空间，\(m=2,4\)。

为消去 \(F\) 类群的这两个分量，可对二者共用一固定分裂理想 \(\mathfrak a\mid7\)。令 \(\psi\) 为本节 \(E_0/L\) 的 Hecke 角色，\(\mathfrak f=(f)\) 为其导子；因 \(E_0\) 在七处好且 \(7\) 分裂，\(\mathfrak a\nmid6\mathfrak f\)。\(\psi(\mathfrak a)\) 生成 \(\mathfrak a\)，不为实数，故 \(7-\psi(\mathfrak a)^2\ne0\)；范数也给 \(7-\psi(\mathfrak a)^4\ne0\)。取 Rubin Definition 8.1 的 \(\eta_1^{(\mathfrak a)}=\Lambda(T_*)\)，其中 \(T_*\) 由同一 \(\psi((p))^{-1}\Omega\) 决定，\(\Omega\mathcal O_L\) 对应 \(dX/(2Y)\)。Theorems 7.17、7.22 给其 \(p\) 整可逆形式展开，常数项在 \(L_p\)，在不变积分 \(z\) 中的对数系数为固定代数数
\[
       b_m=\frac{12(-1)^{m-1}}m f^m(7-\psi(\mathfrak a)^m)
                       \Omega^{-m}L_{\mathfrak f}(\bar\psi^m,m).
\]
\(m=4\) 的 Euler 积绝对收敛且非零。\(m=2\) 则令 \(\vartheta=\bar\psi^2/N\)。\(\vartheta,\vartheta^2\) 无穷型均非平凡，Hecke 解析延拓在 \(s=1\) 全纯；可用 [郑维哲作者讲义，Theorem 2.3.8、Corollary 2.3.13](https://server.mcm.ac.cn/~zheng/ant2.pdf)：这两个有非平凡角向无穷型的角色均不在范数幂分量，故无所列的两种极点。去掉有限 Euler 因子仍全纯。对实 \(s>1\)，将 \(3+4\cos\theta+\cos2\theta=2(1+\cos\theta)^2\) 用到每个未删 Euler 因子的每次幂，得
\[
    \zeta_{L,\mathfrak f}(s)^3|L_{\mathfrak f}(s,\vartheta)|^4
                                |L_{\mathfrak f}(s,\vartheta^2)|\ge1 .
\]
若 \(L_{\mathfrak f}(1,\vartheta)=0\)，左边随 \(s\downarrow1\) 趋零，因第一个因子只含三阶极，矛盾。故 \(b_2,b_4\ne0\)，并在充分大 \(p\) 均为单位。

在 [R1349 §1](R1349-original-inert-denominator-three-critical-CM-values.md) 的同一 CM tame 参数 \(t\) 中，\(t(T_*)\) 为均匀子，\(\Delta\) 通过 Teichmüller 乘法作用，\(z=ct+O(t^{p^2}),\ c\equiv1\bmod p\)。此证明对当前 \(E_0\) 原样成立，因惰 \(p\) 处 Frobenius 平方同为 \([-p]\)。截至深度 \(m\) 可用截断对数，分母至多 \(m<p\)；各次 \(t^i\) 按真实角色 \(\lambda^i\) 作用。于是 \(e_{\chi_m}\eta_1^{(\mathfrak a)}\) 的首层在深度 \(m\)，系数 \(c^m b_m\) 为单位，而任何主单位的 \(p\) 次幂深度至少 \(p\)。Rubin Corollary 9.8 给 \(\mathrm{Cl}(F)[p]^{\chi_m}=0\)。这里允许排除的素数只由两个固定代数数及曲线决定。所用 CM 单位、整性和类群定理均见 [Rubin，§§5、7–9](https://swc-math.github.io/aws/1999/99RubinCM.pdf)。

由虚单位对类群的正合列，(FC.3) 的 \(\alpha\) 在各型的类都来自真正全局单位。此一维空间到深度 \(m\) 的剩余系数映射非零，因 \(\beta\) 给 \(6\log F_0=-6\log(1+s^2)\)，且 \(z=s+O(s^7)\)，故其 \(z^{2h}\) 系数为 \(6(-1)^h/h\)，是单位。该映射为两个相同不可约 \(\mathbf F_p[\Delta]\) 模间的同态，故单射。去掉 \(F^\times/F^{\times p}\) 中单位的整数指数 \(3,6\) 及被投影杀掉的底域常数，\(F_A,F_0\) 的类均落在此空间内。所取 \(F_A/F_0^{1+u_h}=(1-As^2)(1+s^2)^{u_h}\) 的 \(z^{2h}\) 对数系数为零，因为 \(-A^h+(-1)^{h-1}u_h=0\)。得到 (FC.1)。任一 \(T\ne0\) 都是 \(T_*\) 的 \(\Delta\)-共轭。

## 3. 两个当地 Kummer 整格及所有高次项

取 \(K=L_{(p)}=\mathbf Q_{p^2}\)、\(\sigma\) 为未分歧 Frobenius，\(E=p^2-1\)。沿用 R1349 §1 的实际归一 \(t(T)=\varpi,\ \varpi^E=p\)，以及
\[
                  z(t)=ct+v t^{p^2}+O(t^{2p^2-1}),
                  \qquad c\equiv1\bmod p .
\]
若改变标记，任选相应的共轭即可。以 \(j=2,4\) 记当前权，写局部 \(\chi_j\) 单位的对数为 \(C\varpi^j+D\varpi^{jp}\)。当地 \(p\) 次根单位的角色是 \(\lambda^{p+1}\)，故该型上对数单射。用 \(U_i=1+\varpi^i\mathcal O_{F_p}\) 记过滤（此处 \(F_p\) 表示 \(F\) 的惟一 \(p\) 进完备化）。该型的非零分次恰为 \(i\equiv j,jp\bmod E\)。以 \(\widehat x\) 表示剩余标量的 Teichmüller 提升，\(E_p(X)=\exp(\sum_{n\ge0}X^{p^n}/p^n)\) 表示 Artin–Hasse 整幂级数，则下列两族拓扑生成：
\[
                 e_{\chi_j}E_p(\widehat x\varpi^j),\qquad
                 e_{\chi_j}E_p(\widehat x\varpi^{E+j}) .
\]
确实第一族各次 \(p\) 幂的首层是 \(j,jp,jp+E,\ldots\)，第二族则是 \(E+j,2E+j,\ldots\)。这里 \(j<p+1<jp\)，从未碰到两同深项相消的临界 \(i=p+1\)；每次首系数转移均满。视 \(C,D^\sigma\) 为格坐标，两族的对数为实际的整线性组合
\[
             (C,D^\sigma)=(a x+a'y,\ b x+b'y),
                             \qquad x,y\in\mathcal O_K .
\]
两列分别由 Teich 元及其 Frobenius 张成；各系数皆在 \(\mathbf Q_p\)。根据 \(\varpi^E=p\)，第一列的 \(p^0,p^1,p^2\) 项分别贡献 \(1\)、\(1/p\)、\(p^{j-2}\) 至相应坐标，后续项在 \(p^2\) 内。第二列首两项贡献 \(p,p^{p-1}\)，后续项属于 \(p^3\)。因而
\[
  a=a_j+O(p^2),\quad a_2=2,\ a_4=1,\quad b=p^{-1}+O(p^2),
            \qquad a'=p+O(p^3),\quad b'\in p^{p-1}\mathcal O_K .          \tag{FC.4}
\]
行列式模 \(p\) 为 \(-1\)。当 \(D\) 整，必有 \(x\in p\mathcal O_K\)，而
\(C-a_jpD^\sigma=p y\bmod p^2\)。于是该单位是当地 \(p\) 次幂当且仅当
\[
                         C-a_jpD^\sigma=0\bmod p^2 .                       \tag{FC.5}
\]

设 \(h=j/2\)，将原函数 \(f_h=(1-As^2)(1+s^2)^{u_h}\) 在此参数的整可逆展开写成 \(f_h(t)\)，令 \(H(t)=\log f_h(t)=\sum H_i t^i\)。若 \(d_i=[z^i]\log f_h\)，则 \(H(t)=\sum d_i z(t)^i\)，且 \(H_j=d_j=0\)。因为 \(f_h'/f_h\) 整，有 \(i H_i\) 整。此外
\[
             H(t)-p^{-1}H^\sigma(t^p)\in\mathcal O_K[[t]]
\]
由 \(f_h(t)^p/f_h^\sigma(t^p)\in1+pt\mathcal O_K[[t]]\) 的对数得到。因此 \(H_{jp}\) 整，\(p H_{2p^2}\equiv H_{2p}^\sigma\bmod p\) 在 \(j=2\) 行成立。投影 \(H(\varpi)\) 逐次取余类得
\[
\begin{split}
 C&=\sum_{s\ge0}p^sH_{j+sE}\equiv pH_{j+E}
                      +{\bf1}_{j=2}p^2H_{2p^2}\pmod{p^2},\\
 D&=\sum_{s\ge0}p^sH_{jp+sE}\equiv H_{jp}\pmod p .
\end{split}
\]
具体地，第一式中的 \(s=2,3\) 除 \(j=s=2\) 外指标模 \(p\) 为单位；\(s=4,j=4\) 的指标为 \(4p^2\)，该项仍属 \(p^2\)。\(s\ge4\) 的其余指标满 \(s-v_p(j+sE)\ge2\)，可用 \(j+sE<(s+1)p^2\) 与 \(s+1<p^{s-3}\)（\(p>7,\ s\ge4\)）逐项得出。第二式中 \(s=1,2,3\) 相应指标均为单位，\(s\ge4\) 同上。这亦证明所有投影和收敛。将两式代入 (FC.5)，\(j=2\) 中 \(a_2=2\) 的额外一份恰被 \(2p^2\) 项抵消；两权的结果统一为
\[
                          H_{j+E}\equiv H_{jp}^\sigma\bmod p .
\]
由于 \(d_j=0\) 且 \(z(t)\) 仅含 \(1\bmod E\) 的幂，正好有 \(H_{j+E}=c^{j+E}d_{j+E}\)、\(H_{jp}=c^{jp}d_{jp}\)。两者整，所有 \(d_i\) 为有理数。于是
\[
                            d_{j+E}\equiv d_{jp}\bmod p .                  \tag{FC.6}
\]
这一步保留当地 \(p^2\) 取模所需的所有对数分母。

## 4. 两个原系数和同一费马商

取 \(X=s^{-2},\ Y=-s^{-3}(1+s^6)^{1/2}\)，不变积分在此等于
\[
                       z=sP_*(s^2),\qquad dz=ds/\sqrt{1+s^6}.
\]
\(s\) 是好模型的整参数，因 \(s=(-X/Y)(1+s^6)^{1/2}\) 且线性项为一。由 \(t=t(s)\) 的整可逆性和 \(z(t)=ct+O(t^{p^2})\) 知 \(P_{<N}\) 整。Lagrange 反演对任意 \(n\ge1\) 给
\[
                d_{2n}=\frac1n[x^{n-1}]W_h(x)P_*(x)^{-2n}.              \tag{FC.7}
\]

先取 \(n=N+h\)。当 \(h=1,2\) 时，\(P_*(x)\) 从 \(x^N\) 起只在 \(x^N\) 一个次数可影响该提取（\(N\equiv0\bmod3\) 且 \(P_*\) 仅含 \(x^{3i}\)）。该项出现一次，乘 \(W_h P_{<N}^{-2n-1}\) 的 \(x^{h-1}\) 系数；因 \(h-1\le1\)、\(P_{<N}=1+O(x^3)\)，此系数正是 \(-A^h+(-1)^{h-1}u_h=0\)。故可在特征零中先完全去掉可能不整的首项。其后 \(P_{<N}^{p^2}\equiv1\bmod(p,x^{N+h})\) 来自常数一及 Frobenius。又 \(n^{-1}\equiv2/(2h-1)\bmod p\)，得到 \(d_{j+E}\equiv D_h\)。

再取 \(n=hp\)。本次次数不超过 \(2p-1<N\)，且 \(\log P_*\) 的普通对数分母至多 \(\lfloor(2p-1)/3\rfloor<p\)，故参与系数均整。于是 \(P_*^{-2hp}\equiv1-2hp\ell\bmod(p^2,x^{hp})\)。利用 \(p\) 为奇数，
\[
 [x^{hp-1}]W_h=-A^{hp}+(-1)^{hp-1}u_h=-A^{hp}+A^h .
\]
取充分大 \(p\) 使 \(p\nmid A(A+1)\)，则
\[
  (A^h-A^{hp})/(hp)
         =-A^h\bigl((1+pQ_p(A))^h-1\bigr)/(hp)
         \equiv -A^hQ_p(A)\bmod p,\quad Q_p(A)=(A^{p-1}-1)/p .
\]
由 (FC.6) 即得 (FC.2)。其 \(D_h,L_h\) 都仅看 \(A\bmod p\)，而 \(Q_p(A+pt)\equiv Q_p(A)-t/A\bmod p\)。故模 \(p^2\) 的每个新提升给 \(h=1\) 右侧恰加 \(t\)，证明惟一性。第二行消掉同一整数 \(A\) 的费马商，给对原剩余点的必要方程。其对这四个固定点、随 \(p\) 变化的非消失问题仍保留。


## 核验与未付门

root 独立纸核 (FC.3) 全部有限位、原扭曲与好模型的尺度、Rubin 的满 Cartan/单位秩/Corollary 9.8 适用条件、两 Artin–Hasse 整格、权二的额外进位、全部尾项及 (FC.7) 两次提取；未运行数学程序。固定 \(A\) 的两行非消失仍未付，不能从每个剩余类只有一个第二 \(p\) 进位推出四个实际整数都被排除，也未先验判定消元行是否有进一步恒等退化。
