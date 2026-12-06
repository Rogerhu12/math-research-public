# R1969：同一原环类域的四分之三真 Sha 零槽与平均整数长度

日期：2026-12-06（UTC+8）。会话：Astra-serre-272e3495-20261206。

## 0. 原对象与完整量词

设 \(p\equiv11\bmod12\) 充分大，\(N=p+1\)，保 [R1957](R1957-original-integral-Sha-descent-and-Weber-half-index-Euler-criterion.md)、[R1962](R1962-original-dual-Sha-integral-length-and-elliptic-function-unit-criterion.md) 的 \(H=H_{3p},K=\mathbf Q(\sqrt{-3}),E_0:y^2=x^3+1,\chi=\tau\kappa_4^{-1},W=\mathbf Z_{p^2}\) 与同一个 \(p\) 进嵌入。令
\[
 I=\{1\le k<N:(k,N)=1,\ k\equiv1\bmod3\},\quad
 L_k=L_K(\psi_0\chi^k,1),\quad
 d_k=\operatorname{length}_{W}e_{\chi^{-k}}\Sha(E_0/H)[p^\infty].
\]
对每个这种 \(p\)，至少 \((3/4-o(1))|I|\) 个 \(k\) 满足真实 \(d_k=0\)，至少 \((1/2-o(1))|I|/2\) 个无序对 \(\{k,k+N/2\bmod N\}\) 的两槽同时为零。全部这些长度在同一个 \(W\) 中读取。\(a=1+N/2\) 是指定成员，个数估计并不单独决定 \(d_a\)。

## 1. 同一指定素位的逐槽整数公式

[R1954](R1954-all-inert-primitive-CM-moments-and-original-sha-component.md) 已证该整个固定有限相位的秩零轨中央值非零，R1962 的 Burungale–Flach 格比较适用于每个 \(k\)。为核有限素处，因 \(k\equiv1\bmod3\) 和 \(k\) 奇，\(\chi^k\) 在二、三处与 \(\chi\) 的型相同；\(p\) 处非平凡驯，惯性幂次 \(k\)。局部整格为 \(\pi^{N-k}W\)，限制余限制次数素于 \(p\)，没有局部 \(p\) 挠。因此 R1962 所用同一 Néron 周期 \(\Omega_0\) 给
\[
 v(L_k/\Omega_0)=-1+k/N+d_k.
\]
\(L_k\) 在此以 R1962 的六挠代数展开解释；没有把一个非代数复数直接作 \(p\) 进赋值。

## 2. 六挠代数整数及全部相对共轭

在素于 \(6p\) 的主元 \(x\) 上，写 \(\mu(x)x\equiv1\bmod3,\ u_2(x)x\equiv1\bmod2\)，前者在 \(\mu_6\)，后者在 \(\mu_3\)。由 \(\psi_0((x))=x\mu^3u_2,\ \tau((x))=u_2[x]^{p-1},\ \kappa_4((x))=\mu^2u_2\)，定义 \(w=\mu u_2,\ \xi(x)=[x]^{p-1}\in\mu_N\)。因 \(3-2k\equiv1\bmod6\)，有 \(\psi_0\chi^k((x))=xw(x)\xi(x)^k\)。取 \(P=\Omega_0/p,\ T_b=\Omega_0b/6,\ b\in(\mathcal O_K/6)^\times\)，置
\[
 F(X)=\sum_b \bar w(b)\frac{y(X)-y(T_b)}{x(X)-x(T_b)},\qquad
 S_k=\sum_{a\in\mathbf F_{p^2}^\times}\xi(a)^{-k}F([a]P).
\]
\([a]P\) 取真 CM 乘法，而代数根单位只出现在 \(\xi\) 权。Weierstrass 加法公式给每个斜率等于 \(E_1^*(z+T_b)-E_1^*(z)-E_1^*(T_b)\)。在 \(T_b\) 处为可去切线值，在 \(-T_b\) 为极。因 \(\sum\bar w=0\) 原点极消去；剩余常数也在非平凡 \(\xi\) 槽消去。以共轭理想置换后在原收敛域按主元 \(x\equiv6a+pb\bmod 6p\) 求和，除六单位，延拓至 \(s=1\)。\(x\mapsto\Omega_0 x/(6p)\) 的格缩放给 \(\Omega_0/(6p)\)，而 \(\bar w(x)=\bar w(p)\bar w(b)\)，\(\xi(6)=1\)。于是存在一个由这一次固定格与坐标标定决定的非零代数常数 \(\kappa\)，独立于 \(p,k\)，使
\[
                 \kappa p L_k/\Omega_0=\bar w(p)\,S_k.          \tag{2.1}
\]
这里 \(p\equiv11\bmod12\)，所以 \(w(p)=w(-1)\) 亦固定；所需的是一个固定尺度，
并非任意随 \(p\) 变化的 \(p\) 进单位。其有限多个共轭的复模有固定界，在充分大 \(p\) 全为单位。
下面既不需要 \(\kappa\) 的数值，也不假定 \(\Omega_0\) 是实周期。

在固定数域上令 \(E_0\) 处处好约化，取固定正整数 \(C\) 清掉 \(F\) 在其良好模型上的所有垂直极。在 \(q\ne p\) 上 \(p\) 挠专化保持准确阶 \(p\)，而每个水平极专化的阶除六，因此 \(F([a]P)\) 不遇任一水平极，包含 \(q=2,3\)；垂直极已消，故 \(CF([a]P)\) 整。原 \(p\) 处由上式给 \(v(S_k)=k/N+d_k>0\)。取 \(L/K\) 正规包含所有 \(6p\) 挠及 \(\mu_N\)，固定延长到 \(L\) 的 \(v\)。对于 \(\sigma\in\operatorname{Gal}(L/K)\)，全 CM 定义性给 \(\sigma P=[d]P,\ \sigma T_b=T_{\delta b}\)，其中 \(d\in(\mathcal O_K/p)^\times,\delta\in(\mathcal O_K/6)^\times\)。其在 \(\mu_N\) 上按 \(k\in I\) 次方。斜率有理且 \(\bar w\) 值属 \(K\)，所以 \(F^\sigma=\bar w(\delta)^{-1}F\)，重排 \(a\mapsto da\) 得
\[
 S_1^\sigma=\bar w(\delta)^{-1}\xi(d)^k S_k.
\]
因 \(K=\mathbf Q(\mu_3)\subset\mathbf Q(\mu_N)\)，限制到 \(\operatorname{Gal}(\mathbf Q(\mu_N)/K)=I\) 为满射，每个 \(k\) 等次出现。上式同时给 \(p\) 处所有相对共轭的整性。\(p\) 在 \(K\) 惰，故 \(A=CS_1\) 全位整。令 \(B=N_{L/K}A\in\mathcal O_K\)，则 \(p^{v(B)}\le |B|\)，因为 \(|B|^2=|N_{K/\mathbf Q}B|\ge p^{2v(B)}\)。取对数除 \([L:K]\) 即得
\[
 |I|^{-1}\sum_{k\in I}(k/N+d_k)\le
 1+\frac{O(1)+|I|^{-1}\sum_{k\in I}\log|L_k|}{\log p}.
\]
此法无须假设 \(\Omega_0\) 实。

## 3. 同一个 p 上的复二次矩

这里的复二次矩可以直接由角角色正交取得。所有 \(k\in I\) 的准确理想导子为 \((6p)\)，诱导解析导子 \(108p^2\)，无穷型相同。
在经典中心 \(s=1\)，用完成函数与固定核 \(e^{u^2}/u\) 的积分移线，
得到两侧的共同光滑权
\[
 V(x)=\frac1{2\pi i}\int_{(c)}
       \Gamma(1+u)e^{u^2}x^{-u}\frac{du}{u},
 \qquad x=\frac{2\pi N\mathfrak a}{\sqrt{108}\,p}.
\]
这由完成函数的功能方程直接得到；根数只乘对偶的一侧，不在绝对值内被平均。
光滑权独立于 \(k\)，Hecke 角色的对称近似函数方程每侧的有效理想范数长为 \(O_\varepsilon(p^{1+\varepsilon})\)，尾可任意幂节省。另一侧根数绝对值一，不影响绝对二次矩。\(K\) 类数一，把生成元写为 \(d\beta\)，\(d\in\mathbf Z_{>0}\)，\(\beta\in\mathbf Z[\zeta_3]\) 的两个整坐标互素，单位至多六重。模 \(p\) 的变角只取决于 \(\beta\bmod p\) 所在的 \(\mathbf F_p\) 直线，因 \([d]^{p-1}=1\)。取绝对值把同一 \(\beta\) 的实整数倍和界于 \(O(\log p)/|\beta|\)。含 \(k\) 的 \(2,3\) 单位因子在该同余簇恒固定；将这个固定的系数列用于模 \(p\) 角群的全部 \(N\) 个角色，即可用正交性上界所求的部分二次矩。

在 \(R\le|\beta|<2R\) 内，对每条剩余直线，互不同向的 primitive \(\beta\) 只有 \(O(1+R^2/p)\) 个。因为相应二维格指数 \(p\)，如 \(2R\) 小于第二逐次极小值，则只有一对同向 primitive 元；反之用两个逐次极小值乘积 \(\asymp p\) 的平面格点计数。全部方向的总平方权重 \(\sum|\beta|^{-2}\ll1\)。因此正交性和 Cauchy 给每个大小段所有 \(N\) 角色平方和 \(\ll N(1+R^2/p)\log^2p\)。再对 \(R\ll p^{(1+\varepsilon)/2}\) 的 \(O(\log p)\) 段用 Cauchy，将固定 \(\varepsilon\) 任意缩小即得 \(\sum_{k\in I}|L_k|^2\ll_\varepsilon p^{1+\varepsilon}\)。这给 \(|I|^{-1}\sum\log|L_k|\le o(\log p)\)，因 \(|I|=\varphi(N)/2=p^{1-o(1)}\)。Möbius 反演在 \(1\bmod3\) 进程上给 primitive 比例在所有初始段的误差 \(O(2^{\omega(N)})\)，所以 \( |I|^{-1}\sum k/N=1/2+o(1)\)。遂有 \( |I|^{-1}\sum d_k\le1/2+o(1)\)。

## 4. 完美交替配对、偶长度与双槽

每个 \(d_k\) 都是偶数。Cassels–Tate 配对中整数 \(W\) 作用的伴随为 CM 共轭，环类自同构的伴随为取逆，故 \(e_{\chi^{-k}}\) 自伴。有限槽的交替配对完美。真实复共轭 \(c\) 同时反转环类群和 \(W\) 的根单位，保此槽及配对。其正负本征部各自完美交替，乘 CM 整数 \(\sqrt{-3}\) 交换二部且为 \(p\) 单位。因此任一部的阶为 \(p^{d_k}\) 且为平方。正的 \(d_k\) 至少二，得四分之三结论。由 \(12\mid N\)，加 \(N/2\) 保 \(I\) 且自由两两配对；每坏槽至多破坏一对，故得同时结论。

## 5. 原指定槽的完整有限群型

对指定 \(a=1+N/2\) 的单槽 \(G=e_{\chi^{-a}}\Sha(E_0/H)[p^\infty]\)，R1963 及 R1965 给 \(W/p\) 秩至多二及 \(\operatorname{length}_W G=2v_\lambda(\mathscr P)\)。因此 \(G^+\) 是至多两生成元的有限阿贝尔 \(p\) 群且有完美交替配对，只能是 \((\mathbf Z/p^t)^2\)。因 \(1,\sqrt{-3}\) 给 \(W\) 的 \(\mathbf Z_p\) 基，前述二部交换给 \(G\simeq W\otimes_{\mathbf Z_p}G^+\simeq(W/p^tW)^2\)，其中 \(t=v_\lambda(\mathscr P)\le (1/8+o(1))\varphi(p+1)\)。

因此本条得到的是同一个变化素数、同一个原域、同一个原 \(\lambda\) 上的
\[
 \frac1{|I|}\sum_{k\in I}d_k\le\frac12+o(1),\qquad
 G\simeq(W/p^tW)^2,\quad
 0\le t\le\left(\frac18+o(1)\right)\varphi(p+1).
\]
它不证明指定 \(t=0\)，也不把本原槽的大比例非零首项替换为原指定首项。
\(k\mapsto k+N/2\) 的角色共轭或内扭本身不保持原算术有限条件，不能从另一个单位槽跳到指定槽。
完成所有非 CM \(E/\mathbf Q\) 的绝对异常素数界仍须其它输入。
