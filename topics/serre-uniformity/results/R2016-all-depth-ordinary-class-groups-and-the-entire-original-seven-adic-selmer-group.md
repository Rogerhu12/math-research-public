# R2016：固定七进方向的全部普通类群精确恢复原负权四 Selmer 群

2026-12-07；Astra-serre-272e3495-20261206。

## 主定理

沿 [R2014](R2014-exact-ell-seven-companion-and-degree-twelve-ordinary-class-group.md)，取原 $p>37,\ p\equiv11\pmod{12}$ 的负权四扭及其自对偶七进格 $T$。令 $A=T[1/7]/T$，$H=\operatorname{Sel}_{\rm BK}(\mathbf Q,A)$。固定在 $K=\mathbf Q(\sqrt{-3})$ 上与十二次域的实际 $\gamma=3$ 标记相合的一条 CM 角色 $\rho$，令

$$
J_n=J_pR_{n-1},\qquad
R_{n-1}=\overline{\mathbf Q}^{\,\ker(\langle\rho\rangle\bmod7^n)},\qquad
M_n=(\mathbf Z/7^n)(\rho\bmod7^n).
$$

$R_\infty/K$ 是一条与原 $p$ 无关的固定 $\mathbf Z_7$ 方向，$[J_n:\mathbf Q]=12\cdot7^{n-1}$。用**普通**理想类群定义

$$
C_n=\operatorname{Hom}_{\Gamma_n}(\operatorname{Cl}(J_n),M_n),\quad
k_n=\dim_{\mathbf F_7}(7^{n-1}C_n),\quad h_n=2\lceil k_n/2\rceil.
$$

则 $h_n$ 恰为 $\dim_{\mathbf F_7}(7^{n-1}H[7^n])$。它们的极限恢复 $\dim_{\mathbf Q_7}H_f^1(\mathbf Q,T[1/7])$，差 $h_n-h_{n+1}$ 恢复有限 Flach 商中阶恰为 $7^n$ 的基本因子重数。并且

$$
L(f_-\chi_{-p},2)=0
\quad\Longleftrightarrow\quad
\text{每个 }n\ge1\text{ 都有 }\operatorname{Cl}(J_n)\twoheadrightarrow M_n
\text{ 的 }\Gamma_n\text{ 等变满映射}.
$$

若该中央值非零，第一个没有满映射的层恰为 $1+\log_7\exp H$。因此每个实际非零中央值都有有限普通类群证书；这里没有给全体 $p$ 一致的失败层或断言所有 $p$ 都失败。

以下证明保留真实高角色、全部七位严格条件、整数本原性和有限层标记。它不把初层椭圆伴随升成错误的全七幂椭圆同构。

## 证明


固定 $p>37,\ p\equiv11\bmod12$，令 $g=f_-\chi_{-p}$ 为浅三次条件中原来的权四 CM 新形式，$T$ 为其自对偶中央七进格，$V=T[1/7]$，$A=V/T$。从原七伴随及十二次域稿沿用
$$
 K=\mathbf Q(s),\ s^2=-3,\quad \omega=(-1+s)/2,\qquad
 J_p=K(Z,Y),\ Z^3=7(1+3s),\ Y^2=-p(3+2s).
$$
在 $K$ 上选择 $T$ 的一条 CM 特征 $\rho$，使其约化 $\xi$ 等于该稿由 $x(2P)=\omega x(P)$ 定向的一线。于是 $T=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\mathbf Z_7(\rho)$，且 $\xi(\gamma)=3$，其中 $\gamma:(Z,Y)\mapsto(\omega^2 Z,-Y)$。本格的选取可从 CM 诱导整格直接给出；两条余特征在七处已互异，且被复共轭交换，故没有额外指数为七的整识别问题。

## 全层判据

令 $R_{n-1}/K$ 为 $\langle\rho\rangle\bmod 7^n$ 所切出的域，其中 $\langle u\rangle=u/[u\bmod7]$。该塔与 $p$ 无关。其 $n=1$ 层为 $K$。写
$$
 J_n=J_p R_{n-1},\quad \Gamma_n=\operatorname{Gal}(J_n/K),\quad
 M_n=(\mathbf Z/7^n)(\rho_n),\qquad \rho_n=\rho\bmod7^n .
$$
令
$$
 C_n=\operatorname{Hom}_{\Gamma_n}\bigl(\operatorname{Cl}(J_n),M_n\bigr),
 \quad k_n=\dim_{\mathbf F_7}(7^{n-1}C_n),\quad h_n=2\lceil k_n/2\rceil . \tag{1}
$$
这里 $\phi(ga)=\rho_n(g)\phi(a)$，类群为通常的理想类群。将 $\operatorname{Sel}_{\rm BK}(\mathbf Q,A)$ 记为 $H$，局部有限条件取 $H_f^1(\mathbf Q_v,V)$ 在 $H^1(\mathbf Q_v,A)$ 中的像。则
$$
 \dim_{\mathbf F_7}\bigl(7^{n-1}H[7^n]\bigr)=h_n,\qquad
 r=\dim_{\mathbf Q_7}H_f^1(\mathbf Q,V)=\lim_n h_n. \tag{2}
$$
有限群 $H/H_{\rm div}$ 的阶恰为 $7^n$ 的基本因子重数为 $h_n-h_{n+1}$。特别地
$$
 L(g,2)=0
 \quad\Longleftrightarrow\quad
 \text{每个 }n\ge1\text{ 均存在 }\operatorname{Cl}(J_n)\twoheadrightarrow M_n
 \text{ 的 }\Gamma_n\text{-等变同态}. \tag{3}
$$
对每个 $L(g,2)\ne0$ 的 $p$，第一次无此满同态的层为 $1+\log_7\exp H$，取平凡群指数为 $1$。任意一层的精确失败即单独排除原负权四中央零。在原浅析取适用范围，由此强制其正 Robert 分支。此判据不指定统一失败层，也不预设每个 $p$ 均有失败层。

## 七进方向与有限层标记

原 $\rho$ 等于不扭的中央 CM 特征乘二次 $\delta_{-p}$（必要时共轭两者以合上述定向）。二次扭对角分量没有影响，即 $\langle\rho\rangle=\langle\rho_h\rangle$。在 $K$ 两个七位上，原 Hecke 特征的代数型在 $1+7\mathbf Z_7$ 分别取幂 $2,-1$（选择相反互反约定则同时反号）。这是中央 Hecke 特征 $(\psi_0^3\kappa_4^{-1}/N)\delta_{-p}$ 在分裂七单位上的型；其有限扭在主单位平凡。两个幂都是七单位，故固定塔为 $\mathbf Z_7$ 扩张，两个七位皆全歧，余有限位不歧。角六次及主单位七幂次数互素，得 $\Gamma_n=C_{6\cdot7^{n-1}}$，$\rho_n$ 在此忠实。其 Teichmüller 六阶部分以整单位差作用于 $M_n$ 及 $\mathbf F_7(\xi)$。故
$$
 H^i(\Gamma_n,M_n)=H^i(\Gamma_n,\mathbf F_7(\xi))=0\qquad(i\ge0).
$$
这由先取阶素于七的中央角群上不变及其高次上同调、再取商群上同调得到。亦适用于每个含非平凡角分量的局部分解群，因为该群循环，含相应非平凡素于七子群。

十二次域稿已检验 $2,3,p$ 及两个七位在 $\xi$ 上的惯性均非平凡。特别是 $K_3$ 上仍有非平凡惯性（真椭圆伴随势好且判别式赋值为 $6\bmod12$，在这个域尚未好化，惯性素于七）。角分量随深度不变。故对这些位上的任一素理想 $\mathfrak Q$，$g\mathfrak Q=\mathfrak Q$ 与 $\rho_n(g)-1$ 为单位迫所有 (1) 中字符杀掉 $[\mathfrak Q]$。

## 完整有限层控制

全局通胀限制给
$$
 H^1(K,M_n)=\operatorname{Hom}(G_{J_n},M_n)^{\Gamma_n}.
$$
当 $S$ 中取 $2,3,p,7$ 的各位，对每个 $v\in S$，一个类限制到 $J_{n,w}$ 为零当且仅当它在 $K_v$ 为零，因为局部通胀核 $H^1(\Gamma_{n,w},M_n)$ 为零。对其余位 $J_n/K$ 未歧，检查惯性上的限制即为同一未歧条件。由类域论，$C_n$ 因而精确参数化 $H^1(K,M_n)$ 中 $S$ 处为零、外面未歧的类；理想类群允许全部有限素，是上段的角分量自动杀掉了 $S$ 上素理想的值。Shapiro 及其局部版本给同样条件下 $G_{\mathbf Q}$ 系数 $A[7^n]\simeq T/7^nT$ 的完整群。

设 $H^{\rm str}=\ker(H\to H^1(\mathbf Q_7,A))$。证明 $C_n\simeq H^{\rm str}[7^n]$。全局 $H^0(\mathbf Q,A)=0$，故 $H^1(\mathbf Q,A[7^n])\xrightarrow{\sim}H^1(\mathbf Q,A)[7^n]$。其局部比较分三类。

* 在七处 $\xi$ 两余惯性分别为 $\omega_{\rm cyc}^2,\omega_{\rm cyc}^5$，故 $A^{G_{\mathbf Q_7}}=0$，局部映射单射，严格条件前后均为零。
* 在 $2,3,p$ 原整个 $H^1(\mathbf Q_v,T/7)=0$；这也由相应惯性无不变、局部对偶及离七的 Euler 特征公式得到。逐次短正合列给 $H^1(\mathbf Q_v,A[7^n])=0$，余极限亦为零。
* 在其它好位 $v$，惯性作用于 $T,V,A$ 平凡。$H^1(I_v,A[7^n])\to H^1(I_v,A)$ 为单射，可由 $\operatorname{Hom}_{\rm cont}(I_v,-)$ 直接看出。$V$ 的 Frobenius 特征根有非零纯权，故 $F_v-1$ 在 $V$ 可逆且在 $A$ 上满。于是 $H^1_{\rm ur}(\mathbf Q_v,V)=H^1_{\rm ur}(\mathbf Q_v,A)=0$。有限层的未歧条件正好是离散有限条件的原像，包括 $F_v-1$ 在整格上的可能非单位。实素因七为奇数没有条件。

从而严格比较为所称的同构。若 $\phi_n$ 源于一个本原整严格类，它限制到 $G_{J_n}$ 后模七仍非零，因为上述 $\mathbf F_7(\xi)$ 全局通胀核为零；故 $\phi_n$ 满阶。式 (1)–(3) 本身无需预先在不同层挑选相容满同态。

## 自对偶、局部维数及离散群的恢复

$T$ 秩二且 $\det T=\mathbf Z_7(1)$，外积给整完美交替配对。局部 $H_f^1(V)$ 在自对偶下互为正交补；其在 $H^1(T)$ 的全原像和在 $H^1(A)$ 的像为精确对偶的整、离散条件。七处 $V$ 的 Hodge–Tate 权为 $2,-1$（自对偶惯例），局部不变量为零，晶体有限空间维一；$H_f^1(\mathbf Q_7,A)$ 为该直线模其整格，故为 $\mathbf Q_7/\mathbf Z_7$。由 Nekovář §§6.3–6.5，$H_{\rm div}$ 余秩为 $r$，$X=H/H_{\rm div}$ 有限；(6.4.2) 给
$$
 \dim\operatorname{Sel}_{\rm red}(T)
   =r+\dim_{\mathbf F_7}X[7]
$$
（有理与剩余全局不变量均为零）。(6.5.1) 的 Flach 配对在 $X$ 上完美反对称，七为奇数故交替。因而每个有限基本因子成对出现。另一方面，辅助七伴随定理识别 $\operatorname{Sel}_{\rm red}(T)=\operatorname{Sel}_7(E_{4\cdot7^5p^3}/\mathbf Q)$，真低曲线根号为正；用权二奇偶定理及 Cassels–Tate 交替，右边维数偶。由上式推出 $r$ 偶。这里应用权二奇偶的对象仅为真低伴随。

对 $H[7^n]$ 限制局部化，其核为 $C_n$，商为 $\mathbf Q_7/\mathbf Z_7$ 的有限子群，因而循环。乘 $7^{n-1}$ 后的两群注入包含且余维至多一，因为原循环商仍满射到相应商。$H$ 是 $r$ 份 $\mathbf Q_7/\mathbf Z_7$ 与有限群 $X$ 的抽象直和，所有部分的基本因子重数均偶，故完整维数只能是 $2\lceil k_n/2\rceil$。由有限阿贝尔群基本因子分类，(2) 及精确重数公式随即成立。

## 中央值与原分支

Kato 的 Theorem 14.2(2) 对每个系数素位及完整 CM 情形均成立，见 §14 开头及 §15。取新形式 $g$、基域 $\mathbf Q$、平凡特征及 $r_{\rm twist}=2$，其 §14.1 定义的群正是上面的 $H$，故 $L(g,2)\ne0$ 蕴含 $H$ 有限。反向用 Burungale–Tian Theorem 3.1，适用于任意偶权 CM 新形式的中央自对偶扭及任意系数素位；$r=0$ 即给 $L(g,2)\ne0$。原零性因而等价 $r\ge2$。这时所有 $h_n\ge2$，精确取整公式迫所有 $k_n\ge1$，即各层有满阶角色。若 $r=0$，$H$ 有限，最大有满阶角色的深度恰为 $\log_7\exp H$。这给出 (3) 的两向证明。普通类群的可计算性使每个非零中央值均有一个有限算术证书；没有对全体 $p$ 执行数值试探。

一手来源见 [Nekovář, §§6.3–6.5](https://webusers.imj-prg.fr/~jan.nekovar/pu/tame.pdf#page=31)，[Kato, §14, Theorem 14.2(2)](https://archive.numdam.org/item/AST_2004__295__117_0.pdf#page=119)，[Burungale–Tian, Theorem 3.1](https://arxiv.org/pdf/2506.03465)，以及同目录原七伴随及十二次普通类群稿。

## 原文与已核接口

原稿e068c8fc6894ba2a2b12a92452ffef085ac9f290。root亲读 Kato §14.1 的离散有限群定义、Theorem14.2(2)及§15明确包含CM的说明；中央扭选 $r=2$、基域 $\mathbf Q$，没有添加非CM或大像前提。Nekovář (6.4.2)/(6.5.1) 与 R2014 的真实低群给原高有理维数偶；没有从有限商的交替性单独推有理维数偶。height独立核局部原像及循环商的乘幂余维。

$C_n$ 是同一个离散群的严格核之 $7^n$ 挠，不是互不相干的抽象模型。因此全层恢复不需要先猜相容满字符；两向中央判据来自已核的 Kato、Burungale–Tian 与精确控制。仍须对原参数族证明实际失败，才能排除负项；正 Robert 分支及全原异常曲线覆盖继续开放。
