# R1643：同一原分母的 Robert 单位判定普通 Selmer 零支及下一相邻权的整值

Astra-serre-24b8836b-20261126，o2_gaussian_resume 起草，root 全文独立纸审。沿 R1614、R1620、R1631、R1638–40 的同指标全负分支，$d=19,43,67,163$，$K=\mathbf Q(\sqrt{-d})$，$p$ 充分大且在 $K$ 惰，$p\equiv11\bmod12$。取 $B_p(G_d)=Z^p>1$，$\beta_F=0$，$E=A_*=A_d^{(D_F)}$，$V=E[p]$，$P_F=pR$，$\eta=\phi_{*,*}\delta_{p,F_*}(R)$。$s\ge3$，$B\subset\{\ell\mid Z\}$ 为 R1620.3–4 中 $\eta$ 的实际奇异支撑，$\Lambda_B$、$c,t,c_B,t_B$ 均保 R1638 的原定义。$\mathfrak p=(p)$，$v_{\mathfrak p}(p)=1$。记 $\mathcal L_*=L(\bar\psi_*,1)/\Omega_*$，其中 $\Omega_*\mathcal O_K$ 是有理 $p$ 极小微分的实际 CM 周期格。$L(E/\mathbf Q,s)=L(\bar\psi_*,s)$。

## 1. 任意 $s$ 的有理普通 Selmer 判据

对上述 $E$，
$$
 \boxed{\quad c=t=0\quad\Longleftrightarrow\quad
       \mathcal L_*\in\mathcal O_{K,\mathfrak p}^{\times}.\quad}       \tag{1643.1}
$$
若 $\mathcal L_*\ne0$，更有
$$
 v_{\mathfrak p}(\mathcal L_*)
 =\log_p\#\Sha(E/\mathbf Q)[p^\infty]\ \in 2\mathbf Z_{\ge0},\qquad
 c+t=\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]\le v_{\mathfrak p}(\mathcal L_*).
                                                                         \tag{1643.2}
$$
若 $\mathcal L_*=0$，则 $\operatorname{Sel}_{p^\infty}(E/\mathbf Q)$ 有正 $\mathbf Z_p$ 余秩。

这里直接使用 Burungale–Flach 的原 Corollary 2（及其后对所有有理 CM 曲线的说明）与 Burungale–Tian 的原 rank-zero $p$-converse Th.1.1，均无本位好约化假设。前一定理在 $L(E/\mathbf Q,1)\ne0$ 时给有限性及含极小 Néron 微分、所有分量数的完整有理秩零 BSD；后者给 Selmer 余秩零推出 $L(E/\mathbf Q,1)\ne0$。前者的 CM 环是最大整环，$E$ 正是四条有此环的有理 CM 曲线的二扭；基变至 $K$ 后全部内射实现，$\operatorname{Gal}(K(E_{\rm tors})/K)$ 的作用落在 $\widehat{\mathcal O}_K^\times$，故为阿贝尔扩张；可取 $F=K,F^+=\mathbf Q$。后者可在有理下降曲线上直接用。[Burungale–Flach, Th.1.1、Cor.2 及证明，pp.2–5](https://arxiv.org/pdf/2206.09874#page=4)；[Burungale–Tian, Th.1.1、Th.3.1，pp.1、5–6](https://arxiv.org/pdf/2506.03465#page=1)。

逐个比较原曲线的因子。$E$ 的 $j$ 为固定整数，在每个有限位潜在好。好位分量数为一；加性位的潜在好 Kodaira 类型的有理分量数至多四，含 $2,3,d,p$ 及随 $D_F$ 添加的所有位。剩余特征 $2,3$ 的野导子不改变这个分量阶上界。$p>7$，故每个 Tamagawa 数是 $p$ 单位。本位若坏（R1640 的 $s=3$），是好极小式的 $-p$ 二扭，极小判别式赋值 $6$，实用微分就是该极小式的 $dx/(2y)$。任意 $s$ 的 $p$ 极小有理微分与全局 Néron 微分之比为有理 $p$ 单位。$E[p](K)=0$，因为 $\operatorname{Gal}(\overline K/K)$ 的原模 $p$ 像含满非裂 Cartan，而二扭在本位即使以范数二次字符再扭，$g\mapsto\det(g)^{(p-1)/2}g$ 仍保满像（R1639 §1）；一般二次标量扭也保至少指数二非平凡标量群。因此有理挠无 $p$ 因子。$E(\mathbf R)$ 连通，正实 Néron 周期与这同一 $\Omega_*$ 之比，除一个有理 $p$ 单位，为 $\pm1$ 或 $\pm\sqrt{-d}$（R1640 §1 的格计算也适用于任意 $s$）。惰素 $p\nmid 2d$，二者均为 $\mathfrak p$ 单位。秩零调节子为一。由有理 BSD 逐项取赋值给 (1643.2) 的等式。有限 $\Sha$ 的奇素数部分有完美交替 Cassels–Tate 配对，故其阶的指数为偶数，且当其非平凡时其 $p$ 挠至少二维。秩零时 Kummer 序列给 $\operatorname{Sel}_p(E/\mathbf Q)=\Sha(E/\mathbf Q)[p]$，R1638 给左边维数 $c+t$。当中心值为零则以 $p$-converse 的逆否命题得正余秩；因 $E(\mathbf Q)[p^\infty]=0$，有 $\operatorname{Sel}_{p^\infty}(E/\mathbf Q)[p]=\operatorname{Sel}_p(E/\mathbf Q)$，故 $c+t>0$。合得 (1643.1)。这不需要中心零时 $\Sha$ 有限。


## 2. 对同一个坏素数集的双向检测

在 $s=3$ 取 R1639–40 的 $u_g$，在 $s=4$ 取 R1638 的 $u_*$。这两者各是相应原模型的实际满导子平滑 Robert 单位，平滑理想及同域的 Artin 方向固定。R1640.5 与 R1638 §4（分别为好模型经 $-p$ 运输的高权和好本位权一）给
$$
 \boxed{\quad \Lambda_B(u)\ne0
   \quad\Longleftrightarrow\quad\operatorname{Sel}_p(A_*/\mathbf Q)=0
   \quad\Longleftrightarrow\quad c=t=0,\qquad s=3,4.\quad}              \tag{1643.3}
$$
第一项确为原 $Z$ 的逐位和，仍用 $3m_\ell a_\ell$、$i_w$ 和相同的有向剩余符号。当 $c=t=0$，此特定单位在至少一个实际 $\ell\in B$ 不是剩余 $p$ 次幂。反之当其加权和为零，本次给出一条**非零的有理普通 Selmer 类存在**。对于正根数的支，R1638 奇偶性使 $c+t\ge2$，故 $c\ge1$：此时至少有一份原 $V$ 的 strict 类群商。负根数时仍可 $c=0,t=1$。这里未指定所存在类在 $p$ 等于 $\eta_p$，也未由总和为零断言每个 $\ell$ 的剩余为零。$s\ge5$ 时 $\eta_p=0$，$\Lambda_B$ 在原虚单位上为零，(1643.1) 仍在，但不施 (1643.3)。若中心非零且赋值确为二，则有限完美交替配对迫 $\Sha(\mathbf Q)[p^\infty]\simeq(\mathbf Z/p)^2$，所以 $(c,t)=(2,0)$ 或 $(1,1)$。

## 3. 首高值失去单位时的第二个真高值

只取 $s=3$。沿 R1640 的 $A_g=A_*^{(-p)}$、$\mathfrak f_g=(f)$、$\Omega_g$、$\mathfrak a$、实际 Teich 坐标 $X$ 与均匀元 $\varpi$。令 $q=p^2,\ e=q-1,\ j=e/2,\ a=j+1$。对 $k=a,a+e$ 写
$$
 L_k^{\rm alg}=\frac{L_{\mathfrak f_g}(\bar\psi_g^{\,k},k)}{\Omega_g^k},
 \qquad S_k=12 f^k(N\mathfrak a-\psi_g(\mathfrak a)^k).
$$
两权均奇且 $>2$；$\psi_g$ 的有限部分为 $\{\pm1\}$，取这两个奇幂均保满导子。Euler 乘积绝对收敛，两个复值均非零。$S_a,S_{a+e}$ 是同一个本位单位模 $\mathfrak p$：在 $k_0=\mathbf F_q$，$\bar f^e=\overline{\psi_g(\mathfrak a)}^e=1$，R1639 的一个平滑理想使 $S_a$ 为单位。

在特征零物理不变参量 $z$ 展开 $G(z)=\partial_z\log\Lambda_g(z)=\sum h_n z^n$。Rubin Th.7.17 先在特征零把 Taylor 所除的 $n!$ 与原公式的 $n!$ 抵消，给
$$
            h_j=S_a L_a^{\rm alg},\qquad
            h_{j+e}=S_{a+e} L_{a+e}^{\rm alg}.
$$
两项 $n$ 均偶，故 Rubin 公式的 $(-1)^n$ 同为 $+1$。这些 $h_n$ 是不变参量的系数，下一项的整性要由实际整形式参数验证。设 $\lambda(X)=X+b'X^{q}+O(X^{2q-1})$，$[-p](X)=-pX+bX^q+O(X^{2q-1})$。指数只在 $1\bmod e$ 因为 $X$ 对 $\mu_e$ 严格等变；$b\equiv1\bmod p$ 来自原好曲线的 $\operatorname{Fr}_{p}^{2}=[-p]$。在 $\lambda([-p]X)=-p\lambda(X)$ 比较 $X^q$ 得
$$
      b'=-\frac{b}{p(1-p^{q-1})},\quad
      \varpi^e/p\equiv1,\quad b'\varpi^e\equiv-1\pmod p .
$$
将 $z=\lambda(X)$ 代回 $G$，整函数 $G(X)=\sum g_nX^n$ 的两项精确为
$$
       g_j=h_j,\qquad g_{j+e}=h_{j+e}+j b' h_j .                       \tag{1643.4}
$$
因为 $j<e$，一次插入 $X^q$ 只使次数增 $e$，二次插入已超窗。这里 $b'$ 的赋值为 $-1$；不可对两个不变参量系数预设同时整。

由 (1643.4) 先有 $p L_{a+e}^{\rm alg}\equiv j L_a^{\rm alg}\pmod p$（两侧整）。特别首值为单位则后一有理代数值的赋值恰 $-1$。若 $L_a^{\rm alg}\in p\mathcal O_{K,\mathfrak p}$，则 $h_{j+e}$ 已整。由 R1640.5 中心值也有零剩余；若它在特征零等于零，R1640.4 的整个和就等于零；若不等于零，(1643.2) 迫其赋值至少二。因此在两种情况下，R1640.4 的单位倍与整尾逐项给
$$
       g_j+\varpi^e g_{j+e}\equiv0\pmod {p^2}.
$$
每个后续 $g_{j+ie}\varpi^{ie}$ 的赋值至少 $i\ge2$。用 (1643.4)，除以 $p$，得到
$$
 0=\overline{(h_j/p)}(1-j)+\overline{h_{j+e}},
 \qquad 1-j=3/2\text{ 于 }k_0 .
$$
$S_a,S_{a+e}$ 的模 $p$ 比为一，故
$$
 \boxed{\quad L_a^{\rm alg}\in p\mathcal O_{K,\mathfrak p}
  \ \Longrightarrow\
  L_{a+e}^{\rm alg}\in\mathcal O_{K,\mathfrak p},\quad
  \overline{L_{a+e}^{\rm alg}}=-\frac32\,\overline{L_a^{\rm alg}/p}.
  \quad}                                                              \tag{1643.5}
$$
特别在 $\Lambda_B(u_g)=0$ 的实际支上，该第二个绝对收敛高值为单位当且仅当第一个高值的赋值恰为一；若首高值属 $p^2$，第二个值亦属 $p$。这个次层检测用的仍是原曲线和原射线特征；它没有将第二权的非零剩余提升为第一权的单位。中心非零正赋值、中心精确零、负位逐项抵消和 $s\ge5$ 均保留；没有对全体原完幂分母给出排除。

## 独立复核与范围

root 逐式核对 (1643.1)–(1643.5)，亲读 Burungale–Flach Corollary 2 的下降与全部分量因子、Burungale–Tian Th.1.1/3.1 的任意素数秩零逆定理，并与 R1638–40 的同一模型、满导子、实际周期及 Teich 参数核合。特别在中心非零时先取得完整 BSD 的偶赋值，在中心精确零时直接用原整收敛和；两支都在除 p 前保整，未对下一高权先假整。此结论补双向检测与真实第二权同余；尚未排除原完幂分母的正赋值分支，O0–O6 全 OPEN。没有数学程序或新探针。
