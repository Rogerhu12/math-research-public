# R1139　一个固定有理椭圆单位的原始第 \(p\) 阶导数

会话：Astra-rank2-Sha-e3e96b8a-20261205。以下给出固定 \(E/\mathbf Q\) 上的有理函数、除子、范数等式和原始 CLS 导数。对无穷多个 \(p\) 证明整个通常 \(\Sha(E/\mathbf Q)[p^\infty]\) 有限仍待解决。

沿用 R1136、R1137 的 \(E:y^2=x^3+17,\ K=\mathbf Q(\omega),\ \omega^2+\omega+1=0,\ \varpi=dx/(2y)\)，以 \(D\) 表示对偶导子。取原有理函数 \(g\)，满足 \(g(O)=0,\ Dg=S,\ g([\epsilon]Z)=g(Z)\) 对 \(\epsilon\in\mu_6\) 成立。记 \(\mathfrak f=(2)(1-\omega)(17)\)，\(T\) 为本原 \(\mathfrak f\)-除点，\(\chi\) 为 R1137 中的本原有限特征，\(\chi(\epsilon)=\epsilon^{-1}\)。记 \(P_b=-[b]T\) 并用 \(b\in(\mathcal O/\mathfrak f)^\times\) 参数化所有旧极点。若 \(r_b=\operatorname{Res}_{P_b}(g\varpi)\)，则 \(r_b=-\lambda\chi(b)^{-1}/6\)，其中 \(\lambda\) 为固定有理标架因子。此式直接来自 \(Dg=S\) 与 \(x(w)=w^{-2}+O(w^4)\) 的局部主部。

**结论。** 存在明确定义的 \(U\in\mathbf Q(E)^\times\)、\(U(O)=1\) 和固定 \(M\in\mathbf Q^\times\)，使得
\[
 D^{n+1}\log U(O)=M D^n g(O)\qquad(n\ge0,\ 6\mid n).
\]
对正阶导数此处的对数只表示 \(D\log U=DU/U\)。因此对每个好分裂 \(p>3\)，右边在 \(n=p-1\) 就是固定因子乘真正的 \(D^{p-2}S(O)\)。\(U\) 在 \(O\) 处与一的接触阶恰为五，极点阶至多二。两个 \(K(E)\)-坐标单位另有单极点界。

## 平移和的常数

用周期 Eisenstein–Kronecker 函数 \(E_1^*(w)=\zeta(w)-s_2w-\bar w/A\)，其中 \(A\) 为周期面积归一常数。它在格点的留数为一，满足 \(E_1^*(\epsilon w)=\epsilon^{-1}E_1^*(w)\)。取
\[
 g_{\rm can}(Z)=-\frac{\lambda}{6}\sum_b\chi(b)^{-1}E_1^*(Z+[b]T).
\]
特征和为零，使共同的反全纯项和导数常数项同时消失。故 \(g_{\rm can}\) 是椭圆函数且 \(Dg_{\rm can}=S\)。对 \(\mathfrak l\mid\mathfrak f\)，在 \(E[\mathfrak l]\) 求平移和时，同一剩余类模 \(\mathfrak f/\mathfrak l\) 的单位提升所对应的内层完整平移和相同；系数和依本原性为零。因此 \(\operatorname{Tr}_{E[\mathfrak l]}g_{\rm can}=0\) 是全函数恒等式。

取 \(b=\epsilon^{-1}a\)，\(a\in\ker\chi\)，可得 \(g_{\rm can}(O)=-\lambda\sum_{a\in\ker\chi}E_1^*([a]T)\)。CLS 定理 2.3 式 (24) 在 \(n=1\) 识别为非零固定常数乘 \(L_{\mathfrak f}(\bar\psi,1)\)。此中心值的消失已在 R1138 的同一权一归一化中核实，也可由此前使用的解析秩零蕴涵有理秩零之逆否命题得到。故 \(g_{\rm can}=g\)。R1137 中的全部常数为零，其平移论证适用于 \(n=0\)，从而 \(g\) 在 \(z=0,\infty,1,1/9\) 四个中心都为零。

## 实际标架与整除子

取 \(f=34\sqrt{-3}\)，\(f/\bar f=-1\)。标准格 \(\mathcal O\) 的 \(g_3(\mathcal O)=140\sum_{\ell\ne0}\ell^{-6}\) 为正：和为实数，六个单位贡献六，余项的绝对值至多 \(6(\zeta(3)^2-1)<6\)。这里范数 \(n\) 的元素不超过 \(6d(n)\)，由理想分解得到；\(\zeta(3)\le 5/4\) 由积分界得到。原格 \(\Omega_\infty\mathcal O\) 的 \(g_3=-68\)，故 \(\Omega_\infty^6\) 为负实数。于是 \(u=(\bar\Omega_\infty/\Omega_\infty)(f/\bar f)\in\mu_3\)。R1136 的标架方程 \(\lambda/\bar\lambda=u^{-1}\) 有 \(\mu_6\) 中的解，各解相差有理数因子。因而可写
\[
 r_b=c\,v_b,\qquad c\in\mathbf Q^\times,\quad v_b=\epsilon_0\chi(b)^{-1}\in\mu_6
\]
并固定这一选择。令 \(M=c^{-1}\)。

以下每个整数系数 \(m_b\) 取自 \(v_b\) 在基 \(1,\omega\) 的任一坐标或其有理迹。对模 \(\mathfrak f\) 的任一局部因子固定 \(b_{\mathfrak l}\) 后，\(\sum_{b:\ b_{\mathfrak l}\ {\rm fixed}}v_b=0\)，因为至少还有一个独立的非平凡局部乘法特征。故相应整数 \(m_b\) 的纤维和也严格为零。这既给出 \(\sum_bm_b=0\)，又在 \(E[\mathfrak f]\simeq E[2]\oplus E[1-\omega]\oplus E[17]\) 的每一分量给出 \(\sum_bm_b P_b=O\)：在该分量中点只依赖于已固定的局部指标。因此 \(\sum m_b[P_b]\) 是主除子，无需乘额外扭点指数。对只改变一个局部分量的完整平移和，该分量上的非平凡局部特征也保证该除子的平移迹为零。

两个坐标除子在 \(K\) 上定义，归一对应函数在 \(O\) 处取一使其下降到 \(K(E)\)。写为 \(U_0,U_1\)。每个坐标的系数为 \(1,0,-1\)，各占两种单位值；每个单位值出现 \(1728/6=288\) 次。故各有 \(576\) 个单极点、\(576\) 个单零点。差
\[
               M g\varpi-d\log U_0-\omega\,d\log U_1
\]
无极点，是全纯微分常数倍。对 \(E[2]\) 平移求和，\(g\) 的整函数迹为零，各单位的乘法范数因除子迹为零而为常数，其 \(d\log\) 为零。故此差为零。由 \([\omega]^*(g\varpi)=\omega g\varpi\) 比较整数留数坐标，得到 \([\omega]^*d\log U_0=-d\log U_1\)。

## 单个有理单位

令 \(U\) 为主除子 \(\sum_b\operatorname{Tr}_{K/\mathbf Q}(v_b)[P_b]\) 的归一函数，\(U(O)=1\)。由于 \(g\varpi\) 在 \(\mathbf Q\) 上定义、\(c\) 有理，该迹除子在 \(\mathbf Q\) 上定义。归一化给出 \(U\in\mathbf Q(E)^\times\)。迹值 \(2,-2\) 各对应一个单位值，\(1,-1\) 各对应两个。故零、极支撑各有 \(864\) 个不同点，总重数各为 \(1152\)，最大极点阶为二。

在微分上作权一投影 \(e_1=6^{-1}\sum_{\epsilon}\epsilon^{-1}[\epsilon]^*\)。由 \(r_{\epsilon P}=\epsilon r_P\)，在每个极点 \(e_1 d\log U\) 的留数为 \(M r_P\)。两微分相减为全纯常数倍；同样用 \(E[2]\) 平移迹消去它。这就给出
\[
                        e_1(d\log U)=M g\varpi .
\]
在阿贝尔坐标 \(w\) 比较 \(w^n dw\)，\(6\mid n\) 时投影保留该项，得到定理的导数恒等式。由整数迹除子的变换与 \(U(O)=1\) 还得到 \(U(-Z)=U(Z)^{-1}\) 和 \(\prod_{\epsilon\in\mu_3}U([\epsilon]Z)=1\)。所以 \(\log U(w)\) 只含 \(j\equiv1,5\bmod6\) 的幂，线性项已由 \(g(O)=0\) 消失。

为证第五项非零，可以显式写出 \(D\log U\) 为 \(\sum_b\operatorname{Tr}(v_b)E_1^*(Z+[b]T)\) 加常数：两者留数相同，总系数为零使右侧为亚纯椭圆函数。四次求导后出现同一非零固定因子乘 \(\sum_b\operatorname{Tr}(v_b)E_5^*([b]T)\)。在 \(b=\epsilon^{-1}a,\ a\in\ker\chi\) 的单位和中 \(v_b\) 项在权五消失，\(\bar v_b\) 项保留六倍固定非零系数。因此得到 CLS (24) 中 \(n=5\) 的原迹。\(L_{\mathfrak f}(\bar\psi^5,5)\) 的 Euler 乘积绝对收敛且非零。故 \(D^5\log U(O)\ne0\)，接触阶恰为五。

对每个好分裂 \(p\)，令 \(\pi=\psi(\mathfrak p)\)。CM 互反律给出 \(\chi(\pi)=1\)，\([\pi]\) 置换旧点且保持上述每个整数除子系数。故
\[
 \prod_{T'\in E[\pi]}U(Z+T')=U([\pi]Z).
\]
比较除子先知商为常数；在 \(O\) 处求值，非零 \(\pi\)-除点两两相反、避开旧除子，故商为一。另一分裂因子及各次幂同理。这是同一固定单位的真实范数等式。它给出原 \(p\) 阶导数的代数对象；将此导数判为 \(p^4\) 的非倍数仍需独立论证。

来源：[Coates–Liang–Sujatha，定理 2.3 及式 (23)、(24)](https://arxiv.org/pdf/0901.3832)，[LMFDB 10404.f2](https://www.lmfdb.org/EllipticCurve/Q/10404/f/2)，本题 R1136、R1137、R1138。
