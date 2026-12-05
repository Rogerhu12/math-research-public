# R1951：原三辅助层的大阶尖类型与近线性完整高度

2026-12-06，Astra-serre-272e3495-20261206。沿 R1931 的同一原三层点；有限位先由 [R1950](R1950-original-three-level-principal-moments-and-integrality.md) 支付，短整对应使用 [R1947](R1947-short-integral-hecke-operators-and-near-linear-original-height.md)。

## 结论

设非CM \(E/\mathbf Q\) 的原模 \(p>37\) 像入非裂正规化子，\(j(E)=t^3\in\mathbf Q\)。令原实角色
\[
 \eta=\chi_{(t+6)^2+108},\quad D=\operatorname{cond}\eta,\quad (D,3p)=1.
\]
对每个固定 \(0<\epsilon<1/2\)，当 \(D\le p^{3/2-\epsilon}\) 且 \(p\) 充分大时，
\[
 j(E)\in\mathbf Z,\qquad
 h(j(E))\ll_\epsilon p(1+D/p)\log^2(2p)\log(2pD). \tag{1}
\]
特别 \(D\le p\) 时 \(h(j)\ll p\log^3p\)，R1838 的真实深度乘积界使同一原曲线全部 \(q\ge p\) 异常素数的最高深度和至多一。仍未排跨曲线变化的单个首层。

R1950 的阈值包含本条全部导子窗，所以这里是完整有理高度，不再留下有限位分母项。不预选 Le Fourn 一次矩找到的 \(p\) 型；下文对全部大阶主系列及尖类型支付同一实际尖点首项。

## 1. 同一固定尖点的大阶尖类型均方

令 \(G=\operatorname{PGL}_2(\mathbf F_p)\)，
\(C=\mathbf F_{p^2}^{\times}/\mathbf F_p^\times\)，\(N=C\rtimes\langle j\rangle\)。
在实际尖点，用 \(C\) 的传递作用把幺幂群写成标准 \(U\)，保留任意一个固定非平凡
\(\psi_a(x)=e_p(ax)\)。置
\[
 u_\psi=\frac1p\sum_{x\in\mathbf F_p}\overline{\psi_a(x)}u_x,\qquad
 e_b=\frac1{|N|}\sum_{n\in N}b^{[n\notin C]}n.
\]
在所需不可约型中，\(N\) 线投影与非平凡 \(U\) 槽都秩一，
\(\operatorname{tr}(u_\psi e_b)\ge0\) 是两线内积平方。

对主系列 \(\pi_\mu\)，若 \(m=\operatorname{ord}\mu\ge p^{1/2+\delta}\)，
R1947 的固定尖范数二次式Gauss–Kloosterman二矩给：同一型域的绝对共轭中有一个在该固定首槽的迹至少 \(c/p\)。
现在补尖类型。取 \(C\) 角色 \(\nu,\ \nu^2\ne1\)，
\(m=\operatorname{ord}\nu\)，\(\pi_\nu=\pi_{\nu^{-1}}\)。
其 \(C\) 固定线的外号为 \(b=-\nu(-1)\)；原 R1931 使用 \(b=+\)。

其有限群角色在恒等元为 \(p-1\)，非平凡幺幂为 \(-1\)，正则分裂元为 \(0\)，正则非裂特征值比 \(\gamma\) 处为
\(-\nu(\gamma)-\nu(\gamma^{-1})\)，在非裂射影对合处为 \(-2\nu(-1)\)。
见 [Mercuri–Schoof 的尖类型表及 §5](https://reneschoof.github.io/mcom3503.pdf)。

固定非平方 \(u\)。正规化子由
\[
 h_y=\begin{pmatrix}y&u\\1&y\end{pmatrix},\quad
 h_yj=\begin{pmatrix}y&-u\\1&-y\end{pmatrix}\quad(y\in\mathbf F_p),
 \quad I,\quad j=\operatorname{diag}(1,-1)
\]
给出。展开
\[
 p|N|\operatorname{tr}_{\pi_\nu}(u_\psi e_b)
 =\sum_{x,n}\overline{\psi_a(x)}
 b^{[n\notin C]}\chi_{\pi_\nu}(u_xn). \tag{2}
\]
对所有 \(\operatorname{ord}\nu=m\) 求和，允许 \(\nu,\nu^{-1}\) 重复。
\(I,x=0\) 给 \((p-1)\varphi(m)\)；\(I,x\ne0\) 的加性和有界，\(j\) 总为分裂对合。

对通用非裂比 \(\gamma\ne\pm1\)，置
\(v=2+\gamma+\gamma^{-1}\ne0,4\)。两陪集的迹行列式条件分别为
\[
 (x+2y)^2=v(y^2-u),\qquad x^2=v(u-y^2). \tag{3}
\]
固定 \(\gamma\) 时，加性和为 \(O(\sqrt p)\)，常数绝对：
两式都是非退化二元二次型且右端非零；用加性正交、两个Gauss和后，剩下Kloosterman和或一端为零的退化和。零频因 \(a\ne0\) 消失。

Ramanujan和 \(R_m(\gamma)=\sum_{\operatorname{ord}\nu=m}\nu(\gamma)\) 在整个 \(C\) 的绝对值和至多
\[
 \sum_{\gamma\in C}|R_m(\gamma)|\le(p+1)\tau(m);
\]
由 Möbius 反演逐个 \(d\mid m\) 计 \(\gamma^{(p+1)/d}=1\) 即得。
故通用项误差为 \(O(p^{3/2}\tau(m))\)。

幺幂 \(v=4\) 的内层为 \(x^2+4xy=-4u\)，\(x\ne0\) 时 \(y\) 唯一，
加性和有界；外层为 \(x^2+4y^2=4u\)，同样给 \(O(\sqrt p)\)。
对合 \(v=0\) 的内层为 \(x=-2y\)，并要求 \(u-y^2\) 非平方；
以二次角色取指示后为 \(O(\sqrt p)\)。
外层恰 \(x=0\)，而 \(y^2-u\) 非平方有 \((p+1)/2\) 个。
每个贡献 \((-2\nu(-1))b=2\)，于是这一项为
\((p+1)\varphi(m)\)。因此
\[
 \sum_{\operatorname{ord}\nu=m}
 p|N|\operatorname{tr}_{\pi_\nu}(u_\psi e_b)
 =
 2p\varphi(m)+O\!\left(p^{3/2}\tau(m)+\varphi(m)\sqrt p\right). \tag{4}
\]
若 \(m\ge p^{1/2+\delta}\)，主项支配。因 \(|N|=2(p+1)\)，每个这样的完整型域轨至少一个共轭在同一 \(\psi_a\) 处有迹 \(\ge c/p\)。

型域为 \(\mathbf Q(\nu+\nu^{-1})\subseteq K_f\)，该共轭延拓到同一 \(f\) 的系数嵌入。角色阶素于 \(p\)，因此可兼容固定 \(\mathbf Q(\zeta_p)\) 的原尖点嵌入；没有为取得大首系数另换尖点。

## 2. 原有挠谱的数量及短整对应

Le Fourn 的 [Theorem 1，取 \(d=3\)](https://arxiv.org/pdf/1506.08723)
给准确 \(3p^2\) 新、\(W_{p^2}=+\) 的谐和中央一次矩
\[
 2\pi+
 O\!\left(\frac{\sqrt D(1+\log D)^3(\log p)^2}{p^2}\right)\gg1. \tag{5}
\]
它没有预定 \(p\) 型。所有 \(g\) 在 \(3\) 为未分歧扭Steinberg，故非CM且
\(\operatorname{Ad}g\) 是真三维尖表示。
Hoffstein–Ramakrishnan 的平凡中心角色 [Theorem D](https://www.its.caltech.edu/~dinakar/papers/siegelZeros%26CuspForms-HR.pdf)，及
Hoffstein–Lockhart [Theorem 0.1 与全纯权备注](https://www.math.columbia.edu/~goldfeld/CoeffMaassForms.pdf)，给
\[
 L(1,\operatorname{Ad}g)\gg1/\log p,\qquad
 \|g\|^2_{3p^2}\gg p^2/\log p. \tag{6}
\]
这里 \(g\) 本身平凡nebentypus；Rankin–Selberg范数公式的 \(3,p\) 新向量局部修正有绝对界，未使用非平凡二次中心角色的有条件版本。

母空间层为 \(M=3p^2\)，指数AFE长度 \(x=\sqrt3pD\)。负根数项中央值为零；正根数项使用
\(2\sum\eta(n)a_n(g)e^{-2\pi n/x}/n\)。
R1947 的Petersson对偶第二矩给
\[
 \sum_g\frac{|L(g\eta,1)|^2}{\|g\|^2}
 \ll (1+x/M)\log(2x)
 \ll(1+D/p)\log(2pD). \tag{7}
\]
具体取 \(y_0=1/(2x)\)，条带在 \(\Gamma_0(M)\) 商上的重复次数为
\(O(1+1/(My_0))\)：数 \(M\mid c\)、\(|c|\le1/\sqrt{yy_0}\) 和
长度 \(\le1+2\sqrt{y/y_0}\) 的 \(d\) 区间，再作Fourier Parseval。
\(\sum n^{-1}e^{-O(n/x)}\ll\log(2x)\)。全母空间的Bessel不等式控制所需子集，不假设条带为基本域。

由 (5)–(7) 和 Cauchy，非零复本征系统数至少
\[
 t_{\rm total}\gg
 \frac{p^2}{(1+D/p)\log p\log(2pD)}. \tag{8}
\]
令 \(f=g\chi_{-3}\)。R1931 的原 \(\varepsilon_3\) 反投影在真实 \(A_f\) 上有挠；
中央代数化与Kato保整个有理共轭包。

小于 \(p^{1/2+\delta}\) 阶的全部主、尖类型共
\(O_\delta(p^{1/2+2\delta})\) 个：阶分别整除 \(p-1,p+1\)，累加
\(\varphi(m)\le p^{1/2+\delta}\tau(p\pm1)\)，扭Steinberg等有界例外另计。
准确 \(9p^2\) 满标记的每个绝对 \(p\) 型所见Hecke系统数 \(s\ll p\)；
R1931 的图链由两份正则表示及维三的 \(3\) 型给上界 \(6(p+1)\)。
小阶型因此只含 \(O(p^{3/2+2\delta})\) 系统。

在 \(D\le p^{3/2-\epsilon}\) 取 \(0<\delta<\epsilon/4\)，(8) 中至少固定比例落在大阶型。抽屉给一个绝对型 \(\pi\)，其实际有挠系统数
\[
 t\gg \frac{p}{(1+D/p)\log p\log(2pD)},\qquad s\ll p. \tag{9}
\]
有挠条件在整个有理包上Galois闭合，全部型域共轭有同样的计数。

按 R1947 的整Hecke格证明，先以三反型 \(1-s_3\) 及 \(\pi\) 全部绝对共轭的未除分母整中心幂等和构造 \(B\)，其Hodge算子范数为 \(\operatorname{poly}(p)\)。
在 \(sd\) 个系统上取 \(sd\) 个Sturm线性独立的 \(BT_n\)，\(n\ll p^2\)；
准确 \(9p^2\) 的 \(3,p\) Fourier系数为零，故可用远Hecke指标。
整网格两组合在 \((s-t)d\) 个完整共轭补谱上碰撞，非同值的代数整数共轭向量必有一坐标模至少一。
得到非零整对应 \(V\)，在所有补谱为零，只保原有挠包，并满足
\[
 \log\|V\|\ll(s/t)\log p
 \ll(1+D/p)\log^2p\log(2pD). \tag{10}
\]
每个幸存有理包仍有完整大阶型轨，所以 §1 在同一实际首槽给 \(\ge c/p\)；
三处因子为 \(1/3\)。

## 3. 圆分尖点的消挠及无穷位

保留原尖 \(C\) 与 \(d_C=[C-sC]\)。以Linnik定理取
\[
 \ell\equiv1\pmod {3p},\qquad \ell\ll p^{C_0}.
\]
可取绝对指数；例如 [Xylouris, Acta Arith. 150 (2011), Theorem 1.1](https://www.impan.pl/shop/en/publication/transaction/download/product/83078)
给指数 \(5.18\)。这里仅需存在某个绝对 \(C_0\)。

\(\mathbf Q(\zeta_{3p})\) 在 \(\ell\) 完全分裂，原二次标记域的
\(e,f\le2\)，合成后仍如此，且 \(\ell>3p\) 使形式约化核无挠。
\(V(d_P-d_C)\) 是原合成域的挠点。
Eichler–Shimura \(T_\ell=F+\ell F^{-1}\) 和 \(F^2=1\) 于该约化点给
\[
 W=(T_\ell^2-(\ell+1)^2)V,\qquad W(d_P-d_C)=0. \tag{11}
\]
Deligne界 \(|a_\ell|\le2\sqrt\ell<\ell+1\) 保证此多项式不杀任何幸存包，
额外算子范数只是 \(\operatorname{poly}(p)\)，不增 (10) 的量级。

沿原固定路径
\[
 z_P(\omega)=\int_C^P(1-s^*)\omega,
\]
\(Wz_P\) 是实际全Jacobian整周期。R1928/R1931 的整周期下界为
\(c/\deg_j\gg p^{-2}\)，且 \(\|z_P\|\ll|x(P)|\)。
若
\[
 |x(P)|<
 \exp\{-C(1+D/p)\log^2p\log(2pD)\},
\]
则由 (10)、(11) 必有 \(Wz_P=0\)，幸存微分本身的路径积分为零。
但在同一固定尖取首项 \(\ge c/p\)、半径 \(1/2\) 上界
\(\operatorname{poly}(p)\) 的目标微分，Cauchy估计给积分
\(a_1x+O(\operatorname{poly}(p)|x|^2)\ne0\)，矛盾。
由原长尖 \(j=x^{-3p}+O(1)\) 得 (1) 的无穷位界；R1950 已给分母为一，故为全高度。

这是对变化的原三挠实导子的高度改进，没有把 \(p\log^3p\) 误称为 \(o(p)\)。
全 \(D\)、\(3p\mid D\) 及所有原整数点的首层仍需继续处理。
