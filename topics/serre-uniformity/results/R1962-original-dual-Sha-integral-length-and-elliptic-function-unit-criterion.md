# R1962：原 Weber 对偶 Sha 的整数长度与固定椭圆函数判据

2026-12-06，Astra-serre-272e3495-20261206。保持 [R1957](R1957-original-integral-Sha-descent-and-Weber-half-index-Euler-criterion.md) 的真实场、角色和所选素位；与 [R1959](R1959-original-dual-Selmer-line-and-low-weight-quadratic-twist.md)、[R1961](R1961-ramified-prime-Heegner-Selmer-line-and-original-CM-tangent.md) 的低权比较使用同一个对偶分量。

取素数 \(p\equiv11\bmod12,\ p>37\)，令 \(N=p+1,\ M=p^2-1,\ K=\mathbf Q(\sqrt{-3}),\ H=H_{3p}\)，
\(E_0:y^2=x^3+1\)，\(\mathcal O=\mathcal O_K\)，\(G=\mathrm{Gal}(H/K)\)。取 R1957 的算术特征 \(\chi\)，即 \(H/K\) 的 \(N\) 阶角色，在 \(p\) 的实际惯性上为 \([\rho_{E_0,K,p}]^{p-1}\)。
\([\cdot]\) 表示先 mod \(p\) 然后作 Teichmüller 提升。取 \(1\le k<N,\ (k,N)=1,\ k\equiv1\bmod3\)，置 \(m=(p-1)k,\ \nu=\chi^{-k}\)。在 \(K_p=\mathbf Q_{p^2}\) 的同一嵌入下取特征分量。定义有理数
\[
 z(t)=\int_0^t\frac{du}{\sqrt{1+u^6}},\quad t(z)=z+O(z^7),\qquad
 c_m=[z^m]\frac{t(z)^4(7-4t(z)^6+16t(z)^{12})}
                       {1+228t(z)^6+48t(z)^{12}+64t(z)^{18}},
\]
其中 \(t(z)\) 为 \(z(t)\) 的合成逆。本稿证明 \(c_m\in\mathbf Z_{(p)}\) 以及
\[
  e_\nu\operatorname{Sel}_p(E_0/H)=0
       \ \Longleftrightarrow\ e_\nu\Sha(E_0/H)[p]=0
       \ \Longleftrightarrow\ c_m\not\equiv0\pmod p.                    \tag{1}
\]
特别原对偶角色 \(\bar\alpha\) 取 \(k=1+N/2\)。此为必要充分判据，未预设 \(L'(E_4^{(-p)},1)\ne0\)，也不要求所选 Weber 点在原 \(p\) 位的 \(\alpha\) 投影本原。尚无 \(c_{(p-1)(1+N/2)}\) 对全部 \(p\) 的单位性证明。

**既有输入及本稿新增。** [R586](R586-actual-c0-marking-and-six-torsion-kernel.md)、[R589](R589-specified-type-three-coefficient-and-actual-CM-unit-criterion.md) 已算同一六挠核、严格 Teich 参数及最低系数，R589、[R594](R594-formal-log-decomposition-and-wide-prime-c0-obstruction.md) 与 [R1913](R1913-original-six-p-crossed-Robert-coefficients.md) 已付整窗。R589 的 \(c_0\) Abel 判据另一个指标是 \((p-1)^2\)；R1913 的两个 Robert 读数是 \(h,h'\)。本文目标指标是 \((p-1)(1+N/2)=h'-p\)。新增在于用全 \(K\)-轨的 \(H_{3p}\) CM 因子的 Néron 与 Betti 整格，证明 (2) 的单素位长度，并以既有六挠核的这一实际指标得到 (1)。

## 1. 一个真实的 CM 因子及其整周期

选算术 Frobenius 将 \(E_0/K\) 的 Tate 模角色记为 \(\psi_0\) 的 \(p\) 进化。取 \(W=\mathrm{Res}_{H/K}(E_0)_H\)，用 \(G\) 在 \(W(K)=E_0(H)\) 上的自然作用。在 \(W_H=\prod_{\sigma\in G}E_0\) 坐标依 \(\sigma(P)\) 编号，群中 \(g\) 的端同态把 \((x_\sigma)_\sigma\) 送到 \((x_{\sigma g})_\sigma\)。所以 \(e_\nu\) 线上 \(x_\sigma=\nu(\sigma)x_1\)，而 \(\tau\in G_K\) 的下降作用则为 \((\tau x_{\tau^{-1}\sigma})_\sigma\)，故 Tate 角色为
\[
                            \phi=\psi_0\chi^k .
\]
令 \(e\in K[G]\) 是 \(\nu\) 的全体 \(K\)-共轭所给的幂等。取 \(A=\mathrm{im}(Ne:W\to W)\) 和互补因子；\(Ne\in\mathcal O[G]\)，两个因子到 \(W\) 的加法为核被 \(N\) 杀死的同源。因 \(E_0\) 定义在 \(K\) 上且其全部几何端同态也在 \(K\)，坐标矩阵给 \(\operatorname{End}_K^0W=K[G]\)，所以 \(\operatorname{End}_K^0A=L=K(\mu_N)=\mathbf Q(\mu_N)\)。在 \(A\) 上真作用的群生成元产生 \(\mathbf Z[\zeta_N]=\mathcal O_L\)，已是最大序；\([L:\mathbf Q]=2\dim A\)。选择由 \(\nu\) 取值指定的 \(L\to K_p\)。因为 \(p\equiv-1\bmod N\)，在这个嵌入下 \(L_\lambda=K_p\) 并且 \(\mathcal O_{L,\lambda}=\mathcal O_{K,p}\)。以下所有长度均在其上取。

先付全部复中央非零。将本稿 \(E_0\) 送到 R586/R589 的 \(E^-:y^2=x^3-1\) 的同构是 \((x,y)\mapsto(-x,iy)\)，因而 \(z_-=i z\)。由 R589 (589.1) 可逐项核对 \(R_{0,\rm old}(-x)\) 正是本稿 (4) 去固定常数的分式。R589 (589.19) 已证 \([z_-^{p-1}]R_{0,\rm old}=(3/p)/(3\sqrt[3]4)\bmod p\)，立方根取唯一的 \(\mathbf F_p\) 选择，故本文 \(c_{p-1}=i^{p-1}(3/p)/(3\sqrt[3]4)=-1/(3\sqrt[3]4)\bmod p\)。下文 (3) 和 (5) 的证明完全独立于 BSD 和中央非零；取 \(k=1\) 即得真实 \(L(\overline{\psi_0\chi},1)\ne0\)。各 \(k\) 的 Hecke 系统在同一 \(\mathrm{Gal}(L/K)\) 轨，故权二临界值代数性给全部非零。自对偶性 \(\phi^c=\bar\phi\) 给所选复嵌入 \(L(\bar\phi,1)=L(\phi,1)\)（将理想换成共轭理想）。故 \(A/K\) 满足 Burungale–Flach 定理 1.2 的全假设，真实 \(A(K)\) 和 \(\Sha(A/K)\) 有限。对 \(W\) 用 Weil 限制（Shapiro 和点的局部条件）及上述 \(p'\) 同源，得到指定 \(\lambda\) 的真整群
\[
          \Sha(A/K)[\lambda^\infty]=e_\nu\Sha(E_0/H)[p^\infty].
\]
两边在 \(\lambda\) 的 Mordell–Weil 群亦相合，\(E_0(H)[p]=0\)（R1957 的好超奇异 \(p\) 处；惯性在 \(H_p\) 上仍含 \(\mathbf F_p^\times\)），所以 (1) 前两个条件等价。对偶 \(A^t\) 在 \(K\) 的 \(p\) 挠也为零，因 \(W^t\simeq W\) 并有对偶 \(p'\) 同源。Néron 特殊纤维成分的 \(p\) 部全为零：Weil 限制的 Néron 模型是原 Néron 模型的 Weil 限制，几何特殊纤维到相应余域分支上特殊纤维之积的核为连通幺幂群（局部厚化的逐层形式切空间）。原 \(E_0\) 处处潜好，椭圆曲线的几何加性成分阶至多四，好处为一。再用 \(p'\) 分解对 \(A\) 成立。

固定 \(E_0(\mathbf C)\simeq\mathbf C/\Omega_0\mathcal O\)，微分 \(dx/(2y)\) 对应 \(dz\)。在所选 \(K\to\mathbf C\) 上，\(W\) 的 Betti 格是正则 \(\mathcal O[G]\) 格；Lie 格在 \(p\) 上是 \(\mathcal O_{H,p}\) 乘 \(E_0\) 的不变切向。Néron 格的陈述直接来自 Weil 限制：沿 \(\mathcal O_{H,p}\) 的参数切向在 \(\mathcal O_{K,p}\) 上限制标量。选 \(e_\nu\) Betti 基为 \(e_\nu\) 作用于恒等坐标的周期，其复坐标 \((\nu(\sigma)\Omega_0/N)_\sigma\)。在 \(L\) 上选 \(e_\nu\) 的代数 Lie 向量，在 \(\lambda\) 为 Lie 格基；其复坐标为 \((\nu(\sigma)\beta)_\sigma\)，其中 \(\beta\in HL\) 可用 \(e_\nu\) 作用到一个全局 \(\mathcal O_H\) 元素再乘 \(L^\times\) 得到，整基选择由局部化及弱逼近给。\(H\cap L\) 不影响该描述，可在 \(\mathcal O_H\otimes_{\mathcal O}\mathcal O_L\) 先取再定嵌入。

当地 \(H_p/K_p\) 全驯分歧度 \(N\)，且有均匀化元 \(\pi_H\) 满足 \(g\pi_H=\chi(g)\pi_H\)：例如 \(E_0[p]\) 的 LT 素元取 §3 的整 Teich 参数的 \((p-1)\) 次方。当地 \(\chi\) 的残余立方修正 \(\kappa_4\) 平凡（\(4\) 在 \(\mathbf Q_p\) 是立方），上述 \(N\) 次子域由真惯性和环类良定；更一般直接对任一有正确惯性切向的均匀化元作 \(p'\) 特征平均即足够。本征 Lie 格的**恒等坐标**因而为 \(\pi_H^{N-k}\mathcal O_{K,p}\)，故 \(v_p(\beta)=(N-k)/N\)。

记 \(R=\mathcal O_{K,p}=\mathcal O_{L,\lambda}\)，\(S=\mathcal O_{H,w}=R[\pi_H]\)，\(a=N-k\)。比较 Burungale–Flach Definition 1 的微分格与整 Betti 上同调时，使用拉回作用 \(g^*\ell=\ell\circ g\)。Weil 限制的整余切格为 \(\operatorname{Hom}_R(S,R)\omega_0\)。以 \(\operatorname{Tr}_{S/R}\) 识别，这个格是 \(\mathfrak D_{S/R}^{-1}\omega_0=\pi_H^{1-N}S\omega_0\)，因为扩张全驯分歧。指定余切基可具体取为
\[
           \ell(x)=\operatorname{Tr}_{S/R}\bigl(x/(N\beta)\bigr).
\]
这里 \(v_{\pi_H}(1/\beta)=-a\) 是区间 \([1-N,0]\) 内属反特征 \(\nu^{-1}\) 的唯一指数。故 \(\ell\) 整，\(\ell(\beta)=1\)，并在其余 Lie 分量上为零。其拉回特征正是 \(\nu\)。这样相对不同理想的贡献已完整计入一次。对上述复乘积中的同一个代数基，\(\ell\) 的复分量是 \(\nu(\sigma)^{-1}/(N\beta)\) 乘 \(dz_\sigma\)。它在本原 Betti 基 \((\nu(\sigma)\Omega_0/N)_\sigma\) 上的积分为 \(\Omega_0/(N\beta)\)。两基的 \(N\) 分别来自整迹投影、Betti 幂等，求和共有 \(N\) 项。

Burungale–Flach (21) 取复积分的实迹，(22) 将 Néron 微分格张 \(\mathfrak D_{K/\mathbf Q}^{-1}\) 后比较整 Betti 上同调。原文 (42) 前将该式等价写成复值积分下的 \(\operatorname{Hom}_{\mathcal O_K}(H_1,\mathcal O_K)\) 比较，因 \(\mathbf Z\)-迹对偶两边均含同一个 \(\mathfrak D_{K/\mathbf Q}^{-1}\)。在 \(\lambda\)，\(K/\mathbf Q\) 与 \(L/\mathbf Q\) 的不同理想均为单位。上述两基均整且本原，可以以 \(L\)-基延拓使 (22) 的 \(\mathfrak a(\Omega)_\lambda=R\)。因此相对此处 \(\Omega_0\) 的整周期贡献为 \(-a/N\)。以下 \(v_p\) 在已固定的代数嵌入取。
\[
 v_p\!\left(L(\bar\phi,1)/\Omega_0\right)
           ={k\over N}-1+
            \operatorname{length}_{\mathcal O_{K,p}}
                         e_\nu\Sha(E_0/H)[p^\infty].                    \tag{2}
\]
此处比较的是 \(A/K\) 的 equivariant BSD；没有用全 \(H\) 上有秩的 \(W\) 代入秩零定理。[Burungale–Flach, Theorem 1.2 and Definition 1](https://arxiv.org/pdf/2206.09874)


## 2. 同一个中央值的十八项固定椭圆函数

对任意与 \(6p\) 互素的 \(a\in\mathcal O\)，令 \(\mu(a)\in\mu_6\) 使 \(\mu(a)a\equiv1\bmod3\)，并以 \(u_2(a)\in\mu_3\) 提升 \(a^{-1}\bmod2\)。因 \(\mu(b)\) 唯一，这些都是有限乘法角色。R1957 的 primary 算法给 \(\psi_0((a))=(\mu(a)a)\,u_2(\mu(a)a)\) 和 \(\chi((a))=[\overline{\mu(a)a}/(\mu(a)a)\bmod p]\)。这里的 Teichmüller 提升固定上述 \(L\to K_p\)；反转此嵌入会改变后面的指标。注意 \(u_2(\mu)=\mu^2\) 且 \(\bar\mu/\mu=\mu^{-2}\)。因 \(k\equiv1\bmod3\)，
\[
 \phi((a))=a\,w(a)\,[a\bmod p]^m,\qquad w(a)=\mu(a)u_2(a).
\]
两有限坏处的原导子是 \(2\) 及 \((3)\)：在二的剩余与三的主单位各有非平凡三次部分，三处模 \(3\) 已平凡；\(p\) 处剩余角色阶 \(N\)。因此在 Dirichlet 级数舍去非单位类正给原 \(L\) 因子。

令 \(\Lambda=\Omega_0\mathcal O\)，\(T_6\) 及 \(P_p\) 分别是 \(\Omega_0/6,\Omega_0/p\bmod\Lambda\)，为相应 \(\mathcal O\) 挠模生成元。由类数一，将 \(L(\bar\phi,s)\) 对全部主元求和、除六个单位，再按 \(6p\) 剩余类分解。中心处每类的续值由实解析的 \(E_1^*(z,\Lambda)\) 给出；按 \(\sum_{a\equiv a_0}\bar a/|a|^{2s}\) 的定义作同一缩放，再取 \(s=1\)，因子是 \(\Omega_0/(6p)\)。CRT 可用 \(6a+pb\) 表示剩余类，因此 \(p\) 局部的 \(6\) 因子在 \(m\) 次权下为一，模六的 \(p\equiv-1\) 仅给固定符号。两个有限角色 \(\bar w(b)\) 和 \([a]^{-m}\) 均非平凡，各自全和为零。故能从每一项 \(E_1^*(Z+T)\) 减 \(E_1^*(Z)+E_1^*(T)\)。由 \(E_1^*=\zeta-{\rm linear}(z,\bar z)\)，线性项完全相消；用 Weierstrass 加法、\((x,y)=(\wp,\wp'/2)\) 得
\[
 \frac{L(\bar\phi,1)}{\Omega_0}=
 \frac{\epsilon}{36p}\sum_{a\in\mathbf F_{p^2}^\times}[a]^{-m}R([a]P_p),
 \quad R(Q)=\sum_{b\in(\mathcal O/6)^\times}
           \bar w(b)\frac{y(Q)-y([b]T_6)}{x(Q)-x([b]T_6)},            \tag{3}
\]
其中 \(\epsilon=\bar w(p)\in\mu_6\)。\(R\) 的定义在无极点处使用，且在 \(O\) 正则。将 \(T_6\) 换为另一 \(\mathcal O/6\) 模生成元只给单位角色因子。局部 \([a]P_p\) 是实际椭圆的 \(\mathcal O/p\) 作用，可用任一整代表而定义；它不依赖随 \(a\) 选取的复周期代表。[Goldstein–Schappacher, Séries d'Eisenstein et fonctions L de courbes elliptiques à multiplication complexe, §1](https://irma.math.unistra.fr/~schappa/NSch/Publications_files/1981_CGNSchCrelle.pdf)

以下直接求 \(R\)。令 \(\delta^2=-3,\ d^3=4\)。任选 \(T_2=(-1,0),T_3=(-d,\delta)\) 并将 \(T_6\) 取为 \(T_2+T_3\)。\(T_3\) 是原始 \(\mathcal O/3\)-生成元，因三除多项式 \(3x(x^3+4)\)，而 \(\ker[\sqrt{-3}]\) 的非零点 \(x=0\)。取 \(r\in\mu_3\) 提升 \(b\bmod2\)，\(v\in\mu_6\) 提升 \(b\bmod3\)，则 \(\bar w(b)=vr\)。以 \(v=z\in\mu_3\) 取 \(b,-b\) 一对的代表；两权反号，二点有相同 \(x_b\)、相反 \(y_b\)。将三挠 \((-dz,\delta)\) 平移二挠 \((-r,0)\) 给
\[
 x_b=r\frac{2+d z/r}{1-d z/r},\qquad
 y_b=\frac{-3\delta}{(1-d z/r)^2}.
\]
因此二项合为 \(-2z r y_b/(x-x_b)\)。对 \(r\) 先和，使用
\(\sum_{r^3=1}r^2/(X-rh)=3hX/(X^3-h^3)\)，再记 \(u=d z/r,\ W=X^3\)，得
\[
  R(X)=\frac{18\delta}{d}X
       \sum_{u^3=4}\frac{u(u+2)}
                   {W(1-u)^3-(2+u)^3}
   =-\frac{72\delta}{d}\,
       \frac{X(7W^2-4W+16)}{W^3+228W^2+48W+64}.                    \tag{4}
\]
最后一式可在 \(\mathbf Q(W)[u]/(u^3-4)\) 取迹：分母 \(D=d_0+d_1u+d_2u^2\) 的系数是 \(d_0=d_1=-3(W+4), d_2=3(W-2)\)；其范数为 \(d_0^3+4d_1^3+16d_2^3-12d_0d_1d_2\)，所需迹为范数沿 \(2\partial_{d_1}+\partial_{d_2}\) 的对数微商。由 (4) 与原 \(\epsilon\) 的全部常数在 \(p>3\) 为单位。

## 3. 真 LT 素元与除法的 \(p\) 进整性

取 \(E_0\) 在 \(O\) 处的严格整参数 \(t=x^{-1/2}\)，规定
\(y=-t^{-3}\sqrt{1+t^6}\)。它与通常的 \(-x/y\) 有导数一的整变换；\(dx/(2y)=dt/\sqrt{1+t^6}\)，故形式对数正是本稿的 \(z(t)\)。设 \(E_0\) 的形式 CM 模上
\[
       X(t)=\frac1M\sum_{\xi\in\mu_M}\xi^{-1}[\xi]_{E_0}(t).
\]
在好超奇异惰性处的 CM 形式 \(\mathcal O_{K,p}\)-模中，各 \([\xi]\) 都是真整端同态。故 \(X=t+O(t^2)\) 为整参数，有整逆，且严格满足 \(X([\xi]P)=\xi X(P)\)。每个非零 \(P_p\) 在 good reduction 上落在形式群，\(Z=X(P_p)\) 的 \(v_p(Z)=1/M\)，由 \([p]\) 纽顿多边形（剩余高度二，且因 \(\mu_M\) 只容 \(1\bmod M\) 次幂，第一非线性项为 \(X^{p^2}\) 单位系数）。对 \(a\bmod p\) 与其 Teich 提升有 \([a]P_p=[[a]]P_p\)。因此 (4) 除去常数后作整展开 \(\sum h_i X^i\)，式 (3) 的 \(p\) 赋值为
\[
 -1+\frac mM+
 v_p\!\left(h_m+\sum_{j\ge1} h_{m+jM}Z^{jM}\right).                \tag{5}
\]
末和收敛，其所有高项属于 \(p\mathcal O_{\overline K_p}\)，因为 \(h_i\) 真整且 \(v_p(Z^{jM})=j\)。两个 \(p'\) 阶群的平均没有丢 \(p\) 因子。由于 \(h_m\) 在未歧系数整环，括号是单位当且仅当 \(h_m\not\equiv0\bmod p\)。

特征零的 \(\log_{E_0}(t(X))\) 在 \([\xi]\) 下乘 \(\xi\)，所以它的非零幂次**只能**为 \(1\bmod M\)，一次系数为一。于是直到次数 \(m<M\)，把严格参数 \(X\) 换为 \(z=\log_{E_0}(t)\) 的 Taylor 系数逐项完全相同；这里并未在 \(p\)-挠点上求形式对数。故 \(h_m=c_m\)。也可直接检查所有用到的对数分母：\(z(t)\) 在 \(t^{6i+1}\) 的系数为 \((-1)^i\binom{2i}{i}/(4^i(6i+1))\)；当 \(6i+1<p^2\) 且 \(p\mid 6i+1\) 时，\(i\bmod p=(5p-1)/6>p/2\)，中心二项式至少含所需的一个 \(p\) 因子。故通过该截断的 \(z,t(z)\) 均在 \(\mathbf Z_{(p)}\) 上。以 \(m/M=k/N\) 代 (5),(2)，即得 (1)。更高 \(p\)-进长度需要 (5) 的后续 Fourier 返回，不能从首系数为零推出具体长度。

还可写成单次 Lagrange 取系数。记
\(F(t)=t^4(7-4t^6+16t^{12})/(1+228t^6+48t^{12}+64t^{18})\)，则
\[
                c_m={1\over m}[t^{m-1}]F'(t)(t/z(t))^m .
\]
\(p\nmid m\)，故这个版本也只含可在上述整截断中完成的运算。对 \(k=1\)，最低切向及 Euler 证明已知 \(c_{p-1}\) 对全部这些 \(p\) 是单位。对 \(k=1+N/2\) 尚待确定，两个 \(k\) 的复中央值互为共轭而上面同一素位的整数比较没有相应的共轭对称。



## 4. 与原缺口的准确连接

令 \(\alpha=\chi^{1+N/2}\)，取本条 \(k=1+N/2\)，则 \(\nu=\alpha^{-1}\) 正是原 \(S_{\bar\alpha}\) 的实际角色。因为 \(N/2\) 为六的倍数，\(k\equiv1\pmod3\) 且 \((k,N)=1\)，上述每个假设均成立。于是
\[
 S_{\bar\alpha}=0
 \quad\Longleftrightarrow\quad
 [z^{(p-1)(p+3)/2}]
 \frac{t(z)^4(7-4t(z)^6+16t(z)^{12})}
 {1+228t(z)^6+48t(z)^{12}+64t(z)^{18}}
 \not\equiv0\pmod p .
\]
R1959 已把左侧精确写成低扭 \(E'_p:y^2=x^3-4p^3\) 的
\(\dim_{\mathbf F_p}\operatorname{Sel}_p=1\) 且原 \(p\) 处局部化非零。
R1961 给实际 CM 切向和非零是这个条件的充分证书，并在已知解析秩一的支给双向判据。本条不使用解析秩一作为输入。

式 (2) 的整数长度与式 (5) 的完整 Fourier 返回是同一个素位下的等式。不能把 \(k=1\) 的最低系数单位，经过改变系数域嵌入，宣布成此半指标在原素位也是单位。该半指标对所有变化 \(p\) 的非零仍是尚未支付的输入；本条没有完成 Serre 一致性的全局量词。
