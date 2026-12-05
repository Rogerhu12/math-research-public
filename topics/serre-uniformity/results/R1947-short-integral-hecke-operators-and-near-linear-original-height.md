# R1947 — 短整 Hecke 对应与同一原尖点的近线性高度

2026-12-06（UTC+8），Astra-serre-272e3495-20261206；height 推导，kummer 与 root 独立核验。令 \(p>37\) 为原非 CM \(E/\mathbf Q\) 的非裂 Cartan 正规化子异常素数。沿 R1923 记 \(\delta=\mathrm{sgn}(E[2]),\ \xi=\delta\varepsilon_p\)。任选一行，\(D=\operatorname{cond}(\omega)\)，\(a=\mathbf1_{p\mid D}\)，\(D_0=D/p^a,\ \omega_0=\omega(\cdot/p)^a\)。

| 原覆盖与角色 | \(D\) 奇 | \(D\) 偶 |
|---|---|---|
| R1917，\(\omega=\xi\) | \(\xi(-1)=-1\) | \(\xi(-1)=1\) |
| R330，\(\omega=\delta\) | \(\delta(-1)=1\) | \(\delta(-1)=-1\) |

**定理。** 有绝对 \(c>0,p_0\)。在适用行、\(p>p_0,\ D_0\le c p^2/\log^4p\) 下，\(j(E)\) 为整数，且
$
 h(j(E))\ll p\log p\ \min\{p,\ (1+D_0)\log p\,\log(2pD_0)\}.                  \tag{1}
$
尤其对 \(\delta=1,\chi_{-4}\) 有 \(h(j(E))\ll p(\log p)^3\)。若 \(D_0\le p^{1-\eta}\)，那么固定 \(\eta>0\) 时，对于充分大 \(p\)，\(\sum_{q\ge p}b_q\le1\)，其中 \(b_q\) 是原异常整层深度。对两个固定 \(\delta\)，同一曲线的全部充分大异常素数的深度总和至多一。这个深度结论仍容许曲线变化时出现无界单个素数。

R1923 已在上述导子区排除全部非整原点，所以有限位由已证整性支付。先前 R1928 给 \(O(p^2\log p)\)。以下给同一复尖上的定量改进。对单个未指型有挠商，不能通过 \(\mathbf Q(\zeta_p)\) 的最大共轭搬动实际频率：选定尖点首槽的 \(\psi\) 固定，有理 \(j\) 只使原点的至多二个共轭在同一基底纤维。满标记受 \(N\) 的改变同时共轭 \(e,u_\psi\)，不改变重叠。即使首槽很大，R1928 的大整对应范数仍独立产生 \(p^2\log p\) 门槛。

## 1. 指定首槽的原始角色二阶矩

取 \(\mathbf F_p^\times\) 的一个生成角色 \(\lambda\)。负正规化子号取 \(\mu=\lambda\)，正号取 \(\mu=\lambda^2\)，其阶 \(m\) 分别为 \(p-1,(p-1)/2\)。取 \(p\) 充分大。Mercuri–Schoof Proposition 3.1(c) 在主系列 \(V_\mu\) 的酉标准基 \(e_r,\ r\in\mathbf P^1(\mathbf F_p)\) 中给唯一 Cartan 不变线生成元
$
 v_\mu=e_\infty+\sum_{r\in\mathbf F_p}\mu^{-1}(r^2-u)e_r,\qquad
 \|v_\mu\|^2=p+1,
$
\(u\) 为非平方元。所取正规化子符号正好在此线上出现。一旦固定实际满级尖点，Cartan 传递于线，剩余上三角坐标变化把标准首槽变成某个 \(u_{\psi^b}\)，\(b\in\mathbf F_p^\times\)，平移至多乘相位。全部估计在这个 \(b\) 上进行。令
$
 S_\chi(b)=\sum_r\chi(r^2-u)e^{2\pi i br/p}.
$
因非平凡 \(U\) 槽的单位向量是 \(p^{-1/2}\sum_r e^{\pm2\pi i br/p}e_r\)，有
\(\mathrm{tr}(u_{\psi^b}e)=|S_{\mu^{-1}}(b)|^2/(p(p+1))\)，符号可因坐标 convention 改为 \(-b\)，和本身为偶函数。

对 \(d\mid m\)，按全部 \(\chi^d=1\) 正交，
$
 \sum_{\chi^d=1}|S_\chi(b)|^2
 =d\sum_{z\in(\mathbf F_p^\times)^d}
   \sum_{r^2-u=z(s^2-u)}e^{2\pi i b(r-s)/p}
 = d(p-1)+O(p^{3/2}).
$
\(z=1\) 的两直线 \(r=\pm s\) 交于零，贡献 \(p-1\)。其余 \(z\) 用非零加性乘子 \(v\) 正交，零乘子因 \(b\ne0\) 无贡献；两次完成平方后为单位相位乘
$
 \sum_{v\ne0}e_p\!\left(-(1-z)uv+
                 \tfrac14 b^2(z^{-1}-1)/v\right).
$
两参数非零，Weil 界 \(2\sqrt p\)。故以上误差对 \(d,b,u\) 一致。再作 Möbius 反演：
$
 \sum_{\operatorname{ord}\chi=m}|S_\chi(b)|^2
   =\varphi(m)(p-1)+O(\tau(m)p^{3/2}).                                       \tag{2}
$
因 \(m\asymp p,\ \varphi(m)\gg_\epsilon m^{1-\epsilon}\)、\(\tau(m)\ll_\epsilon m^\epsilon\)，充分大 \(p\) 时某一原始 \(\chi\) 满足 \(|S_\chi(b)|^2\ge p/3\)。全部原始 \(\chi^{\pm1}\) 是 \(V_\mu\) 的系数域共轭，且 \(F_\pi=\mathbf Q(\mu)^+\subseteq K_f\)（R1928 §1）。于是**任何一个具有所取型的有理 Hecke 简单包自身**，在同一实际尖、同一 \(b\) 都有某一系数嵌入，其 R1928 归一化微分的首项至少 \(1/(3(p+1))\)。不选 \(\zeta_p\) 的有利共轭。[Mercuri–Schoof, Proposition 3.1](https://reneschoof.github.io/mcom3503.pdf)；[Weil, On some exponential sums](https://doi.org/10.1073/pnas.34.5.204)。

## 2. 固定型的真实非零谱数

写 \(\nu=\mu(\cdot/p)^a\ne1\)。因 \(m\asymp p\)，不会进入 R1923 的二次取消特例。其 §3 在**固定** \(\mu\) 的权二、准确级 \(M=4p\)、nebentype \(\mu^2\)、二处 sign 母空间 \(V\) 中给 \(f=h\otimes\bar\mu\)。这是归一化母新形式到准确型系统的单射。真实自对偶扭中心值恰
$
 L_h=2\sum_{n\ {\rm odd}}\frac{\omega_0(n)\bar\nu(n)a_n(h)}n\,e^{-2\pi n/x},
 \qquad x=2pD_0\ (D_0\ {\rm odd}),\quad x=pD_0\ (D_0\ {\rm even}).
$
R1923 式 (8) 给 \(|\sum L_h/\|h\|_M^2|\gg1\)，只须取原常数 \(c\) 适当小。这里 Petersson 度量是未除指标的面积积分。上式右端在整个母空间定义一个线性泛函 \(\mathcal L\)。

取 \(y_0=1/(2x)\)。商 \(\Gamma_0(M)\backslash\mathfrak H\) 上条带 \(0\le\Re z<1,\ \Im z\ge y_0\) 的覆盖重数 \(\ll1+(My_0)^{-1}\)。确实，对 \(y=\Im z\ge y_0\)，若 \(\gamma z\) 仍在条带，则 \(|c_\gamma z+d_\gamma|^2\le y/y_0\)。非零 \(c_\gamma\) 为 \(M\) 的倍数，正负皆计最多 \(2/(M\sqrt{yy_0})\) 种；每种 \(d_\gamma\) 至多 \(1+2\sqrt{y/y_0}\) 种。给定原始底行后，模左平移唯一；\(c_\gamma=0\) 只给恒等。故对任意 \(v\in V\)，逐水平线 Parseval 并积分，得
$
 \sum_{n\ge1}\frac{|a_n(v)|^2}n e^{-4\pi n y_0}\ll(1+D_0)\|v\|_M^2.
$
再以 Cauchy 将 \(\mathcal L\) 的对偶平方范数界为
\(O((1+D_0)\sum_n n^{-1}e^{-4\pi n(1/x-y_0)})=O((1+D_0)\log(2pD_0))\)。
因 \(h/\|h\|_M\) 正交，Bessel 给
$
 \sum_{h\in V}|L_h|^2/\|h\|_M^2\ll(1+D_0)\log(2pD_0).                         \tag{3}
$

对一切所用母形式有绝对 \(\|h\|_M^2\gg p/\log(2p)\)。这里给出所需的水平一致性。Rankin–Selberg 展开把 \(\|h\|_M^2/[\mathrm{SL}_2(\mathbf Z):\Gamma_0(M)]\) 识别为 \(\mathrm{Res}_{s=1}\sum|\lambda_h(n)|^2 n^{-s}\) 的固定权二常数倍。在好处该级数是 \(L(s,h\times\bar h)/\zeta(2s)\)；两坏处 \(2,p\) 的修正为绝对有界且有界离零的因子，因为本地 tempered，导子处模的 Satake 参数至多一、阶数固定。在本案也可直接看二处 \(a_{2^k}=0\ (k\ge1)\)，\(p\) 处的局部新向量 \(L\) 因子为一个未分歧酉参数，\(|\lambda_h(p^k)|=1\)。所以范数平方 \(\asymp p L(1,\mathrm{Ad}\,h)\)。

这些 \(h\) 无非平凡二次自扭。在 \(p\) 处 Weil 参数为两条角色，惯性商的比值为 \(\mu^2\)，阶大于二；二次自扭若置换两线，比值必为该二次角色，矛盾；若固定则扭角色平凡。在二处 \(h\) 是未分歧二次诱导的 tame 三次型，野惯性为标量，惯性射影像 \(C_3\)。二次自扭在野惯性平凡，在惯性核也平凡，故在整个惯性平凡。其它球形处同样不许自扭角色分歧。非平凡二次域不能在所有有限素数都未分歧。于是 \(\mathrm{Ad}\,h\) 为平凡中心的尖点 \(\mathrm{GL}_3\) 表示。用 Hoffstein–Ramakrishnan Theorem D 的平凡中心无 Siegel 零部分，或 Goldfeld–Hoffstein–Lieman 的非二面体伴随平方零区，及 Hoffstein–Lockhart Theorem 0.1（其后 Remark 明确给全纯权 \(k\) 版本），得 \(L(1,\mathrm{Ad}\,h)\gg1/\log(2p)\)。其解析导子为 \(p^{O(1)}\)，权为固定的二。应用 Hoffstein–Lockhart 时也可直接取平凡 nebentype、级 \(4p^2\) 的 \(f=h\otimes\bar\mu\)：\(\mathrm{Ad}f=\mathrm{Ad}h\)，故不要求把该文主陈述对 nebentype 另作推广。[Hoffstein–Lockhart, Theorem 0.1](https://www.math.columbia.edu/~goldfeld/CoeffMaassForms.pdf)；[Hoffstein–Ramakrishnan, Theorem D](https://www.its.caltech.edu/~dinakar/papers/siegelZeros%26CuspForms-HR.pdf)。

若只采用 Hoffstein–Lockhart Theorem 0.2 的任意次幂界，以下结论仍给 \(h(j)\ll_\epsilon p^{1+\epsilon}(1+D_0)\)（\(D_0\ll p^2\)）。对主结论由一次矩、(3)、Cauchy 得非零项数
$
 t\gg \frac{p}{(1+D_0)\log(2p)\log(2pD_0)}.                                  \tag{4}
$
R1923 的 Shimura 临界值有理性与 Kato 给每个非零项的完整有理包上，原反型 \(d_P\) 的投影为挠。此处所数是固定型内的复系统，在其它型域嵌入的计数由同一有理包同步；不会把数值非零任意作域自同构。

## 3. 小整对应与同一复对数

固定这个复有限型 \(\rho=\mathrm{sgn}_2\boxtimes V_\mu\)，其域度 \(d=[F_\pi:\mathbf Q]\)。设 \(s\ll p\) 是该型内全部准确反型复系统数（R1928 §3 的两环图有限型重数界）。在整个型共轭轨上取 \(D'=sd\) 个复系统。称一个有理简单包为好，若原点的反型差在它上投影有挠。好集是完整有理包之并；每个型域嵌入上好系统数相同，记为 \(t'\ge t\)。其余 \(R'=(s-t')d\) 个系统作为总集在全部 Galois 作用下封闭。

取 R1928 §3 中 \((1-s_X)\sum_{\iota:F_\pi\hookrightarrow\mathbf C}B_{\rho^\iota}\) 的实际整对应 \(B\)，\(s_X\) 为覆盖对合。其作用恰是全轨反型块上的同一正整数倍，在其余块上零；\(\|B\|\le p^{C}\)，因为有限群阶、商映射度与型域度均为 \(p^{O(1)}\)。远对应 \(T_n,\ n\le K=Cp^2,\ (n,2p)=1\) 中可选 \(D'\) 个 \(n_i\)，使 \(BT_{n_i}\) 在上述全轨构成有理线性无关组。理由比两两分离稍强：取这 \(D'\) 个归一化新形式的复线性组合，所有 \(n\le K,(n,2p)=1\) 系数若零，则 \(2p\) 的倍数项原本因真实局部 Euler 为一而零；由权二 Sturm/价数界，该组合为零。不同新形式线性无关，故系数矩阵列满秩。每个 \(BT_{n_i}\) 均为实际整对应，范数 \(p^{O(1)}\)。

考虑整数系数 \(0\le x_i\le H\) 的组合 \(\sum_i x_iBT_{n_i}\)。它在补集的特征值向量落在 \([-p^C D'H,p^C D'H]^{R'}\)；两个不同的补谱向量的无穷范数距离至少一。事实上差中每个非零坐标是代数整数，且其所有共轭仍为这个向量的坐标；非零有理整数范数的绝对值至少一。长度小于一的盒子划分有至多 \((C'p^C D'H+1)^{R'}\) 格。若 \(R'>0\)，取 \(\log H\le C''(s/t')\log(2p)\) 使 \((H+1)^{D'}\) 严格超过格数；若 \(R'=0\)，直接用 \(V=B\)。在前一种情形，取同盒的两个组合之差，得到
$
 0\ne V\in\mathrm{End}_{\mathbf Q}(J_X),\quad
 V\text{ 消去所有非好成分},\quad \log(2+\|V\|)\ll(s/t')\log(2p).               \tag{5}
$
全轨的线性无关性保证该差本身非零。\(V\) 只需在至少一个存活的好包上为同源；这个包及其全部系数嵌入自动存活，因为 \(V\) 有理。原 \(Vd_P\) 为挠。R1928 §4 的 \(W=(T_5^2-36)V\) 消其实际挠点，在所有存活嵌入上仍非零；\(P\) 定义域次数至多二。其范数只乘绝对常数，两个覆盖的良约化、远 Hecke 相容性与 R1928 §§4、7 相同。

在实际复尖宽 \(2p\) 取统一路径对数 \(z_P\)，\(\|z_P\|\ll|x_P|\)。\(W z_P\) 为全 Jacobian 的整周期，非零时范数 \(\gg p^{-2}\)（R1928 §5）。如果 \(-\log|x_P|>C(s/t')\log p\)，由 (5) 得 \(W z_P=0\)，所以每个存活好包内所有系数嵌入在原路径的反型原函数都为零。按 §1，在任选一个存活好包即可选实际同尖首系数 \(\gg1/p\)。R1928 §6 的半径 \(1/2\) 圆估计仍是 \(p^{O(1)}\)，先验证充分小 \(x_P\) 时首项严格主导而得矛盾。于是
$
 \log^+|j|\ll p\,(s/t')\log(2p).
$
代入 (4) 及 \(t'\ge1\) 即 (1)。最后 R1838 的两个异常层深度乘积 \(\ll 1+h(j)\)；总深度若至少二，在 \(q\ge p\) 的范围选择两层，乘积至少 \(p^2\)。对 (1) 中的 \(D_0\le p^{1-\eta}\) 不能成立。两个固定符号对原曲线的每个充分大异常素均适用，可取其中最小的 \(p\)。

本证明同时缩减整周期门与同一尖点首系数门。它未给任意指定有挠单因子或任意变化大导子的近线性高度；单有共轭绝对值最大或 \(h(j)\ll p(\log p)^3\) 也没有排除唯一大异常素数。

