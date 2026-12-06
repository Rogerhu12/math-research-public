# R1954 — 全部惰性素数的原始 CM 均值、原点秩与指定 Sha 分量

2026-12-06（UTC+8），Astra-serre-272e3495-20261206；kummer 推导，height 核指定整格与 Sha，root 核全角色计数、原点输运及全文。

## 1. 原家族

设素数 \(p>37,\ p\equiv5\bmod6\)，\(N=p+1\)，\(K=\mathbf Q(\zeta_3)\)，\(\chi=\chi_{-3}\)。\(T=(\mathcal O_K/p)^\times/\mathbf F_p^\times\) 以 \(a\mapsto\bar a/a\) 同构于阶 \(N\) 的范数一环面。保留 R390 的 \(\theta_k(a)=[a]^{(p-1)k}\) 及复数识别，\(k\bmod N,\ k\equiv5\bmod6\)。令 \(\Theta^*=\{k:k\equiv5\bmod6,\ (k,N)=1\}\)，\(|\Theta^*|=\varphi(N)/2\)。原对象为
\[
g_{k,\pm}=\operatorname{AI}_{K/\mathbf Q}(\Psi_{\theta_k}\kappa_4^{\pm1}),\qquad
\Psi_{\theta_k}((a))=a\epsilon_3(a)\theta_k(a),\quad
\kappa_4(\sigma)=\sigma(\sqrt[3]4)/\sqrt[3]4.
\]
R575/R616 给准确级 \(108p^2\)，正扭向根号为 \(-1\)，负扭向根号为 \(+1\)。定义 \(A_+(p)\) 为 \(L'(g_{k,+},1)\) 在 \(\Theta^*\) 上的算术平均，\(A_-(p)\) 为 \(L(g_{k,-},1)\) 在同一集合的平均。证明
\[
 A_-(p)\to\pi/\sqrt3,\qquad A_+(p)/\log p\to\pi/\sqrt3. \tag{1}
\]
包括 R726 没有处理的 \(9\mid N\)。R726 已覆盖其余 \(p\) 的所需两重非零。本次保留原点、真实三次相位及两个不同的原函数。

## 2. 直接在整个环面上的选择性迹

令 \(\vartheta:T\to\mu_N\) 为定义原标记的忠实角色。对 \(x\in T\)，令 \(x_3\) 是其三初等部分，\(x'=x/x_3\)，\(o'=\operatorname{ord}(x')\)，\(d=\operatorname{ord}(x^3)\)。则
\[
{\cal K}(x)=|\Theta^*|^{-1}\sum_{k\in\Theta^*}\vartheta(x)^k=
\begin{cases}
\vartheta(x_3)^{-1}\mu(o')/\varphi(o')&\operatorname{ord}(x_3)\le3,\\
0&\operatorname{ord}(x_3)>3.
\end{cases} \tag{2}
\]
将 \(N=3^aM,\ 3\nmid M\) 分解。\(k\bmod3^a\) 恰遍取 \(-1+3u\)，\(k\bmod M\) 遍取全部单位，由偶数 \(M\) 的单位性已自动给奇性。三部等比平均产生所示相位和零；余部为随 \(k\) 遍单位的归一 Ramanujan 和。非零支撑上 \(d=o'\) 平方自由，且 \(3\nmid d\)。这不假设 \(a=1\)，也没有以阶三角色去扭在 \(a>1\) 时非平凡的高三次部分。

## 3. 原始射线及消去误差

令 \({\cal V}\) 是 R726 的 primary 可见 \(\beta=a+b\zeta\equiv1\bmod3\)，\((a,b)=1,(N\beta,6p)=1\)。每个素于 \(6p\) 的整理想的唯一 primary 生成元为 \(\chi(n)n\beta\)，其中 \(n>0,(n,6p)=1\)。三次角色在有理标量平凡，\(\epsilon_3\) 在 primary 上为一。置 \(c=\pi/(3\sqrt3)\)，\(t=c/p\)，
\[
F(u)=\sum_{(n,2p)=1}\chi(n)e^{-un^2}/n,\quad
G(u)=\sum_{(n,2p)=1}\chi(n)E_1(un^2)/n,\quad
E_1(u)=\int_u^\infty e^{-y}\,dy/y .
\]
权二 Mellin 变换在中心按根号拆分给 R348/R600 的两核。代上述唯一射线分解，令 \(x(\beta)=\bar\beta/\beta\bmod p\)，则
\[
 A_\pm=2\sum_{\beta\in{\cal V}}
 \frac{\beta\,\kappa_4((\beta))^{\pm1}}{N\beta}{\cal K}(x(\beta))\,
 H_\pm(tN\beta),\qquad H_+=G,\quad H_-=F. \tag{3}
\]
这里用 \(\vartheta(x(\beta))=\theta_1(\beta)\)；相反的生成元同时改变 \(\vartheta\) 及参数化。若 \(\beta=1\)，源相位、核均为一。R614 的有符号倍数估计及 R726.31 给
\[
 |F(t|\beta|^2)|\le2e^{-t|\beta|^2},\qquad
 |G(t|\beta|^2)|\le2(\log p+2)e^{-t|\beta|^2}.
\]

\(d>2\) 的全部绝对误差（导数先除以 \(\log p\)）由常数乘
\[
 \sum_{\substack{d\mid\operatorname{rad}(N/3),\ d>2\\3\nmid d}}
 \frac{1}{\varphi(d)}
 \sum_{\beta\in{\cal V}:\,\operatorname{ord}(x(\beta)^3)=d}
 \frac{e^{-c|\beta|^2/p}}{|\beta|} \tag{4}
\]
控制。(4) 一致趋于零：R726 §§2–7 的**计数证明**只需 \(d\mid N/3\)、每个 \(d\) 阶元素有三份原像、整格减模以及 \(\operatorname{rad}(N/3)<p\)。这三点对 \(9\mid N\) 也成立。具体地，各阶 \(N_d(H)\le\min(9H^2,\varphi(d)(12+18H^2/p))\)，低高证明的独立单项式约化全落在阶 \(3d\mid N\) 的子群。小球短方向的下界亦可直接取 \(2|\beta|^{3d}\ge p\)：否则 \(\bar\beta^{3d}=\beta^{3d}\) 在 \(K\)，从而 \(\bar\beta/\beta\in\mu_6\)，与 \(d>2\) 冲突。这把 R726.23 的分母常数改为 \(\sqrt3\)，不改其趋零结论。中间壳及大阶的 reciprocal-totient 产品可直接用 \(\operatorname{rad}(N/3)\)，删掉 \(3\mid d\) 只降低上界。由此 (4) 的证明不使用 R616 的 \(p\equiv2,5\bmod9\) 角色分裂步骤。

这里给出复用计数的定量接点，以便核对任意三次幂因子的量词。写 \(L=\log p\)，\(Y_0=L^{1/4}\)，\(X=\exp(302\sqrt L)\)，\(Y=\exp(303\sqrt L)\)，\(R=\operatorname{rad}(N/3)\)，\(J=2^{\omega(R)}=p^{o(1)}\)。在 \(|\beta|\le Y_0\) 上，刚才的 \(3d\) 次差给
\[
 d\ge\frac{L-\log2}{3\log Y_0},\qquad
 \varphi(d)\ge\sqrt{d/2},\qquad
 \sum_{|\beta|\le Y_0}|\beta|^{-1}\le18Y_0.
\]
所以贡献为 \(O(L^{-1/4}\sqrt{\log L})\)。在中间二进壳，\(d>H^4\) 结合全平面计数给 \(O(H^{-1})\)。对 \(d\le H^4\)，R726 §4 的约化单项式取
\(k=\lfloor(L-\log4)/(2\log H)\rfloor\)，其像均在同一阶 \(3d\) 群，故 \(\binom{k+r}{r}\le3d\)，进而 \(r\ll_{304}\log H\)。可见主理想的分裂素赋值坐标及该文的生成函数计数给 \(N_d(H)\ll_{304}H^{1/2}\)。倒 Euler 函数的乘积界仍为 \(\sum_{d\mid R}\varphi(d)^{-1}\ll(\log L)^8\)。大阶的倒平方根乘积界和每线估计，再加半径尾，给 (4) 的统一上界
\[
\begin{split}
 C L^{-1/4}\sqrt{\log L}+C L^{-1/4}
 +C_{304}L^{-1/8}(\log L)^8
 +30e^{-2\sqrt L/\log L}\\
 +CJ e^{-L/2}+12e^{-\sqrt L}
 +Ce^{302\sqrt L-L/2}=o(1).
\end{split}
\]
这些是 R726.26–28 的相同界，唯一短方向改动已在首式明确支付；没有用 \(v_3(N)=1\) 的解析家族分解。

对非零核的 \(d\le2\)，\(x^6=1\bmod p\)，共至多六条 \(\mathbf F_p\) 直线。若 \(\bar\beta^6=\beta^6\) 在 \(K\)，则两主理想相等。可见性排除惰素因子和任一对分裂素因子，范数素于 \(6\) 亦排除三上分歧因子，所以 \(\beta\) 是单位；六单位到 \((\mathcal O_K/3)^\times\) 同构及 primary 迫 \(\beta=1\)。反之 \(\beta\ne1\) 时，\(p\mid\bar\beta^6-\beta^6\ne0\)，故 \(|\beta|\ge (p/2)^{1/6}\)。每线可见点数 \(\ll1+H^2/p\)；按 \(e^{-tH^2}/H\) 分部求和，在此下限以外给 \(O(p^{-1/6}+p^{-1/2})\)。到此两平均中的非单位射线均为 \(o(1)\)（导数除以 \(\log p\)），包括全部原低阶相位。

原唯一主项为 \(2F(t)\)、\(2G(t)/\log p\)。\(\chi(n)1_{(n,2)=1}\) 是均值零的周期函数，部分和有绝对常数界。删除 \(p\mid n\) 后部分和仍一致有界，由完全乘性其修正为一条相同型的部分和。对 \(n>B\) 用分部求和，两个已归一核的尾均 \(O(1/B)\)，因两核除以 \(n\) 单调下降，且 \(E_1(t)/\log p\ll1\)。先固定 \(B\) 令 \(p\to\infty\)，每项热核或归一 \(E_1\) 均趋一，再令 \(B\to\infty\)。两主项限值为
\[
 2\sum_{2\nmid n}\frac{\chi(n)}n=3L(1,\chi_{-3})=\pi/\sqrt3,
\]
这里 \(L(1,\chi)=\int_0^1(1+x+x^2)^{-1}dx=\pi/(3\sqrt3)\)。证明 (1)。所有计数、核和尾的常数有效。

## 4. 同一有理商和指定素位

对 \(k,k'\in\Theta^*\)，\(a=k'/k\bmod N\) 是单位且 \(a\equiv1\bmod3\)，故 \(\mathbf Q(\mu_N)\) 的 \(\sigma_a\) 固定 \(K,\kappa_4^{\pm1}\) 的全部值，把 \(g_{k,\pm}\) 送到 \(g_{k',\pm}\)。每个扭向只涉及一个有理包。充分大的 \(p\) 有两个复平均均非零。先对相反扭向以 Shimura 权二中央临界值的代数性和系数共轭相容性，从一个 \(L(g_{k,-},1)\ne0\) 得到每个 \(k\in\Theta^*\) 非零。故正扭导数非零的那个 \(k\) 的两因子乘积确实非零。R616 定理 616.1 对每个 \(p\equiv5\bmod6\) 的两重 Gross–Zagier 等价及其同有理商 \(F\)-直线，现在给所有原始标记同时
\[
 L'(g_{k,+},1)L(g_{k,-},1)\ne0,\quad
 A_{k,1}(\mathbf Q)\otimes\mathbf Q=F\,q_1[c_1-c_0],\quad
 \operatorname{rank}A_{k,1}(\mathbf Q)=[F:\mathbf Q].
\]
只对临界值使用代数性；导数的同时非零用同一原点差的正极化高度。此处外部接口为 Shimura, *The special values of the zeta functions associated with cusp forms* (1976), 及 Cai–Shu–Tian 的 §2.3 (2.4)，结合 Yuan–Zhang–Zhang 勘误和 R616 对实际各局部向量的核对。

这里的中央零性共轭不变也可直接看成一个模符号事实。将从尖点 \(0\) 到 \(\infty\) 的路径推至同一有理新商；其端点差为挠，乘某个非零整数后成为闭路。因此给出 \(H_1(A,\mathbf Q)^+\) 中的有理类。这个空间在全实 Hecke 域 \(F\) 上一维，将该类写成 \(a\gamma\)，\(a\in F\)。每个嵌入 \(\sigma:F\hookrightarrow\mathbf R\) 下，Mellin 积分为 \(\sigma(a)\Omega_\sigma\)，其中 \(\Omega_\sigma\ne0\) 是相应实周期。故一个中央值非零等价于 \(a\ne0\)，也等价于全部共轭中央值非零。这只处理权二临界值；导数仍按上面的原点高度论证，不以导数的形式 Galois 共轭替代。

在 R1912/R1930 的 \(p=12g-1\) 支，\(m=(p-1)/2=6g-1\)，\((m,p+1)=(m,2)=1\)；\(\sigma_{-m}\) 固定 \(K\)，从 \(\theta_{-1}\) 正好得到原 \(\theta_m\)。故原最高标签的几何非挠现在也覆盖 \(p\equiv8\bmod9\)。复非零与秩给出有理直线；R1930 的 \(v_*(J_{p,1})=1\) 仍需该指定局部位的整本原信息，不能从这些平均推出。此结论未缩小全部异常素数投影。

Sources: https://doi.org/10.1002/cpa.3160290618 ; https://arxiv.org/pdf/1408.1733 ; https://faculty.bicmr.pku.edu.cn/~yxy/preprints/erratum-GZSC.pdf .



## 5. 指定整格的实际 Tate–Shafarevich 群和局部除法

本节限于所有充分大的 \(p\equiv11\bmod12\)。记 \(F\) 为原始权二形式的全实 Hecke 系数域。在原固定的 \(p\) 嵌入，\(\lambda_*\) 是最高 \(\theta_m\) 的素位。从主理想系数及共轭理想之和知 \(F\subset\mathbf Q(\mu_N)^+\)；因为 \(p\equiv-1\bmod N\)，已经有 \(F_{\lambda_*}=\mathbf Q_p\)。无须将不同的 \(p\) 位合并。两扭向各取实际有理模因子的一个带 \(\mathcal O_F\) 作用的同源代表 \(A_\pm\)。可在原有理同源类的复格中把格 \(\Lambda\) 扩为 \(\mathcal O_F\Lambda\)：若 \(c\mathcal O_F\) 包含于实际整端环，则该扩大是商去由定义于 \(\mathbf Q\) 的这些端同态作用于原 \(c\) 挠的像所生成的有限 Galois 稳定群所得。由此饱和模型仍定义在 \(\mathbf Q\)，指定 \(p\) 幂等 \(e_{\lambda_*}\) 整作用于所有 \(p\) 完备和 \(p\) 挠群。下面只写这个实际投影。

这项同源选择保持 R1912 的有限结构：原二维 CM 表示对 \(G_\mathbf Q\) 绝对剩余不可约，在 \(G_K\) 上是 \(k_2(\chi_\epsilon)\) 与其不同共轭，区别已由 R1913 的 \(h\not\equiv ph\bmod(p^2-1)\) 在 \(p\) 惯性上检测。当前与原来的 \(G_\mathbf Q\)-稳定 \(\mathbf Z_p\) 格因而只差同位缩放：将第二格放入第一格而不包含在其 \(p\) 倍，剩余非零稳定像必满，再用 Nakayama。由此得到两个实际整格的同构。当地 \(p\) 可除点群的完备在 \(H^1(\mathbf Q_p,T)\) 中饱和，因余商注入 \(T_pH^1(\mathbf Q_p,A)\) 无 \(p\) 挠，其有理张成是 \(H^1_f(\mathbf Q_p,V)\)。故缩放同构识别两边整有限部分及其模 \(p\) Kummer 像。良处是未分歧条件，二、三处 \(H^1(\mathbf Q_v,\bar V_\epsilon)=0\)，且 \(H^0(\mathbf Q_p,\bar V_\epsilon)=0\)。因此本模型的通常 \(e_{\lambda_*}\)-点 Selmer 群就是 R1912 的实际模 \(p\) 群 \(S_\epsilon\)；这里没有假设原未饱和 Hecke 序内所有 \(p\) 幂等已经整。

令
\[
 r_\epsilon=\dim\operatorname{Strict}(\mathbf Q,\bar V_\epsilon),\quad
 s_\epsilon=\dim S_\epsilon,\quad
 d_\epsilon=\dim_{\mathbf F_p}e_{\lambda_*}\Sha(A_\epsilon/\mathbf Q)[p].
\]
通常 Kummer 正合列在该整幂等上仍正合。原两权二包现在有全充分大 \(p\) 的真解析秩一、零。由 R616 任意水平 Heegner 秩结论及 R471 的相反扭向秩零结论，\(e_{\lambda_*}(A_+(\mathbf Q)/p)\) 维一、负向维零；两边无剩余有理 \(p\) 挠。因此
\[
 d_+=s_+-1,\qquad d_-=s_- .
\]
R1912 §§3–5 与 R1915 §3 给 \(s_+\) 奇、\(s_-\) 偶，且准确的当地有限点空间只一维，于是 \(s_\epsilon-r_\epsilon\in\{0,1\}\)。两项合并便得准确全局公式
\[
 \boxed{d_+=2\lfloor r_+/2\rfloor,\qquad
        d_-=2\lceil r_-/2\rceil .} \tag{5}
\]
这不以前验的全部 \(\Sha\) 有限或 BSD 特殊值公式为假设。

R1925 与 (5) 立即给
\[
 e_{\lambda_*}\Sha(A_-)[p]\ne0
 \ \Longleftrightarrow\ r_->0
 \ \Longleftrightarrow\ L(f_-\chi_{-p},2)=0 ,
\]
其中右侧用固定权四 \(f_-\)，左侧是变化权二的相反扭向。若落在 R1915 的同一原**最大 raw 格**，(1915.4) 迫两种实际 \(e_{\lambda_*}\Sha(A_\pm)[p]\) 至少一个维数 \(\ge2\)。特别，某一原有理同源代表的真实 \(\Sha[p]\) 含 \((\mathbf Z/p)^2\)。

令 \(M_+=e_{\lambda_*}(A_+(\mathbf Q)^{\wedge p})\)，取它作为 \(\mathbf Z_p\) 格的一个生成元而不预设原 Heegner 点本原。若 \(d_+=0\)，则 \(S_+=M_+/p\)，此时 \(r_+=0\) 恰当该实际生成元在 \(e_{\lambda_*}A_+(\mathbf Q_p)^{\wedge p}\) 非 \(p\) 倍。反过来 \(r_+=0\) 强制 \(d_+=0\) 且此局部秩一映射非零。R1913、R1925 与 R1930 的同一指定 prime 因而给
\[
 v_*(J_{p,1})=1 \iff d_+=0\ \text{且}\ 
 M_+/p\longrightarrow e_{\lambda_*}(A_+(\mathbf Q_p)/p)
 \text{非零}.
\]
若 \(r_+=1\)，(5) 仍给 \(d_+=0\)，唯一严格类来自所有有理 MW 生成元的本地可除性。这两道整条件仍未无条件证明。从一般复包秩一不能跳到此位的原 \(p\) 本原性。


## 依赖的已登记精确接口

- [R575](R575-correct-actual-sixfold-CM-deck-and-cubic-twist.md)：两个实际三次方向。
- [R616](R616-original-CM-point-difference-and-explicit-height-basis.md)：同一原点差与全部局部向量。
- [R614](R614-actual-primitive-visible-ray-radical-bound.md)：有符号射线核。
- [R726](R726-uniform-original-primitive-nonvanishing.md)：可见点、乘性秩和完整尾计数。
- R1912、R1913、R1915、R1925、R1930：本节明确保留的指定剩余格、有限与严格条件及原素位等价；没有替换这些对象。
