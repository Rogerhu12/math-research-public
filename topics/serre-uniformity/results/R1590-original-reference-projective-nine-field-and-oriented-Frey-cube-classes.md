# R1590　原参考曲线的射影九挠就是指定半点单位的三次根，及可变 Frey 曲线的三条实际 Kummer 列

2026-11-30，会话 Astra-serre-24b8836b-20261126，o2_gaussian_resume / root。沿 R1582、R1585、R1588 的同一原模六标记、原 $\zeta$ 与算术 Artin。$A=A_d$ 为四个固定最大整环 CM 曲线，$K=\mathbf Q(\sqrt{-d})$，$H=\mathbf Q(\mathbb P A[3])=\mathbf Q(\zeta,r_1,r_2)$，$D=\mathbf Q(r_1r_2)$。对曲线 $E=A,F$，写 $P_E(g)$ 为 $g\in G_H$ 的实际射影模九矩阵在第一同余核中的值：去掉剩余标量，除三约三，按 $M\mapsto M-(\operatorname{tr}M)I/2$ 去除标量。这是到 $\mathfrak{sl}_2(\mathbf F_3)$ 的同态，且 $P_F-P_A$ 是 R1582 (K9.3) 的原差。以下全为纸证。

## 1　固定单位的射线类与实际 CM 域

置 $\beta=\sqrt{3d}/(\zeta-\zeta^2)\in K$，其中 $\sqrt{3d}$ 是固定正实根，$\beta^2=-d$。$l=r_1r_2/\sqrt{3d}$ 四行分别为 $1,7,31,2413$，均为三进单位且模三为一（平方直接为 $(A_X^2-A_X+1)/(3d)$，$A_X=t^2-1$）。沿 R1588，$U=U_0$ 是 $D$ 中实际的范数一单位，三处 $v_3(U-1)=1/2$。故 $M=H(\sqrt[3]U)$ 对 $H$ 真为三次。R1579 §1、R1581 给 $H/K$ 循环四次，唯一 $w\mid3$ 处 $L=H_w$ 在 $\mathbf Q_3$ 上的分歧指数四、剩余次数二；$K_3/\mathbf Q_3$ 未分歧二次，$L/K_3$ 全驯分歧四次。因 $U$ 的共轭为 $U^{\epsilon_D}$，$\zeta$ 权为 $\epsilon_{K_0}$（$K_0=\mathbf Q(\zeta)$），核 $\operatorname{Gal}(M/H)$ 的共轭作用为 $\epsilon_D\epsilon_{K_0}=\epsilon_K$。这是从比值 $g\sqrt[3]U/\sqrt[3]U$ 直接得到的扭。于是 $M/K$ 是四阶循环群的三阶中心扩张，故为循环十二次（取商生成元的提升与中央元，二者生成阿贝尔群，四与三互素）。写 $J/K$ 为其唯一三次子域。非三位因 $U$ 是真正单位，$M/H$ 均未分歧；$[H:K]=4$，故 $J/K$ 在非三位全未分歧，包括 $2,d$。

给出三处的精确分歧及方向。取 $\lambda=\zeta-1$、$A_0=U-1$。归一 $v_L(3)=4$，则 $v_L(\lambda)=v_L(A_0)=2$、$\lambda^2=-3\zeta$。定义
$$
 H_L(a,b)=\log_\zeta\big(\mathrm{Art}_L(a)\sqrt[3]b/\sqrt[3]b\big),
$$
统一使用均匀元送算术 Frobenius 的互反。若 $v_L(y)\ge6$，$1+y$ 给未分歧三次类，其算术 Frobenius 指数为 $\operatorname{Tr}_{\mathbf F_9/\mathbf F_3}\overline{y/\lambda^3}$。确实，代入 $\sqrt[3]{1+y}=1+\lambda T$，约化为 $T^3-T=\overline{y/\lambda^3}$，简单根 Hensel 提升，$\mathrm{Fr}(T)-T$ 的首剩余为所写迹；深于六即已在本地为立方。

对 $v_L(b)\ge4$，令 $c=A_0 b/(1+A_0)$。将 Steinberg 关系用于 $1+A_0(1+b)$ 和 $-A_0(1+b)$，与 $1+A_0,-A_0$ 的同一关系相减；$H_L(1+c,1+b)=0$，因第一项是未分歧 Kummer 类而第二是单位，交换号后为零。得到
$$
 H_L(1+b,U)=-H_L(-A_0,1+c)
  =-2\operatorname{Tr}_{\mathbf F_9/\mathbf F_3}\overline{c/\lambda^3}.       \tag{1}
$$
所用 Steinberg 零也可从 $1-a$ 是 $K(\sqrt[3]a)$ 的范数得出。$v_L(b)>4$ 时 (1) 为零。若 $b=3x,\ x\in\mathcal O_{K_3}$，R1588 (3) 的 $B=2t^2-3,\ C=2l\sqrt{3d}$ 给
$$
 \overline{A_0/\lambda}
 =\overline{\,2(B/3)(C/\lambda)\,}=\bar l\bar\beta.
$$
这里 $B/3\equiv-1$，$(\zeta-\zeta^2)/\lambda\equiv2$，$3/\lambda^2\equiv-1$。所以
$$
 \kappa_U(\mathrm{Art}_L(1+3x))
       =2\operatorname{Tr}_{\mathbf F_9/\mathbf F_3}
                                  (\bar l\bar\beta\,\bar x),\qquad
 \kappa_U(\mathrm{Art}_L(1+3\beta))=-\bar l.                         \tag{2}
$$
末式用 $\beta^2=-d,\ d\equiv1\bmod3$。故 $M_w/L$ 的导子指数为五、唯一 Serre 上跳为四。由局部互反的范数相容，$1+3\beta$ 之范数是 $(1+3\beta)^4$，给 $J/K$ 在 $1+3\mathcal O_{K_3}$ 上非零；反之 $1+9\mathcal O_{K_3}$ 中每元有同组内的四次根，它的范数即原元，而 (1) 对这四次根为零。因此 $J/K$ 的精确导子为 $(9)$。

$K$ 的普通理想类数为一，单位为 $\{\pm1\}$。模 $(9)$ 射线类群的三部分由 $(1+3\mathcal O_K)/(1+9\mathcal O_K)\simeq(\mathbf F_9,+)$ 给出；复共轭在这一层分出各一维的正、负线，有限全局单位无三部分。故仅有一个反圆分循环三次子域。$J$ 正是它。

在 $A$ 上，嵌入 $\mathcal O_K\to\operatorname{End}_K(A)$ 取其在物理 Lie 线上作用为所写 $K$ 标量的那个；特别 $[\beta]$ 的微分为 $\beta$。三进 Tate 格是 $\mathcal O_{K_3}$ 自由秩一。Serre–Tate, *Good reduction of abelian varieties* (1968), §7，印刷 pp.510–512，特别 Lie 行列式映射 $\psi$ 的定义与 Th.10–11，对底域和 CM 系数域都取 $K$，其 Lie 行列式范数 $\psi$ 是恒等；紧局部单位上的离散有限相位在 $\mathcal O_K^\times=\{\pm1\}$ 中，射影后消失。故 $K_3$ 的局部单位 $x$ 在实际 Tate 格上射影作用为乘 $x^{-1}$，惯性给整个 $(\mathcal O_K/9)^\times/(\mathbf Z/9)^\times$，其阶十二。非三位单位的射影作用平凡。整个 $K$ 上的射影像包含于同一个乘法商，故就是该商。其四次子域是已有的 $H/K$，三次是导子 $(9)$ 的反圆分子域（共轭在乘法商中取逆，因为范数为有理标量）。因此作为指定代数闭包中的域，
$$
                   H(\mathbb P A[9])=H(\sqrt[3]{U}).                   \tag{3}
$$
[Serre–Tate §7 原文](https://wstein.org/papers/bib/Serre-Tate-Good_Reduction_of_Abelian_Varieties.pdf)

## 2　实际矩阵与标记系数

令 $B_\beta$ 为实际 $[\beta]$ 在 $A[3]$ 的矩阵；其迹为零。由同一个 CM 算术互反，在 $\mathrm{Art}_L(1+3\beta)$ 上的乘子模九为 $(1+3[\beta])^{-4}\equiv 1-3[\beta]\bmod9$（有限符号射影消失）。与 (2) 比较，且 (3) 两同态具有同一三阶商，得到
$$
                    P_A=\bar l^{-1}B_\beta\,\kappa_U.                   \tag{4}
$$
特别 (4) 的比例是通过同一个非零局部群元确定的。

还可将矩阵本身锁回 R1582 的 $K_0$（本段此符号指矩阵）。取 $\zeta=e^{2\pi i/3}$ 的复嵌，则 $\beta=-i\sqrt d$，$\tau=(1-\beta)/2$ 有正虚部。$\mathcal O_K=\mathbf Z+\mathbf Z\tau$，类数一给实际 $A(\mathbf C)=\mathbf C/c\mathcal O_K$ 且按所用 Lie 嵌入 CM 作用为乘法。复共轭在该格的坐标为 $\pm$ 共轭，因为 $\bar c/c\in\mathcal O_K^\times$（以实不变微分统一化）。原 $v_O$ 是复共轭保持的射影直线：其实际 $x$ 根为实数 $\sqrt{3d}(t+r_1+r_2)$。所以 $v_O=cz/3$ 对某个 $z\bmod3$，它位于 $\mathbf F_3^\times$ 或 $\mathbf F_3^\times\bar\beta$，两种均有 $N(z)=1$ 于 $\mathbf F_3$。R1582 的 Tate 约定 $e_3(\zeta,q_T^{1/3})=\zeta$ 在 $(1,\tau)$ 顺序格基上给行列式配对，从而
$$
 \log_\zeta e_3(v_O,[\beta]v_O)
    = N(z)\det(1,\beta)= -2=1\qquad(\bmod3).
$$
用另一复嵌同时共轭 $\zeta,\beta$ 和配对，等式不变。R1582 (K9.2) 给矩阵 $K_0=-\alpha j$，$v_O=1$、$\log_\zeta e_3(1,j)=-\alpha$，故 $\log_\zeta e_3(v_O,K_0v_O)=1$。两矩阵都在固定无迹 CM 乘法线中，此非零线性泛函使它们相同。$\bar l=1$ 于四种实际输入，(4) 遂准确为
$$
                           P_A=K_0\,\kappa_{U_0}.                      \tag{5}
$$

## 3　原可变曲线自身的三个三次根

将 (5) 与 R1582 (K9.3) 及 R1588 (4) 相加，不更换矩阵基，得
$$
 P_F=K_0\big((a_0+1)\kappa_{U_0}-\kappa_{z_0}\big)
                       -K_1\kappa_{z_1}-K_2\kappa_{z_2}.
$$
因此
$$
 H(\mathbb P F[9])
  =H\big(\sqrt[3]{z_0U_0^{-a_0-1}},\sqrt[3]{z_1},\sqrt[3]{z_2}\big),
 \qquad
 H(\mathbb P A[9],\mathbb P F[9])
  =H\big(\sqrt[3]{U_0},\sqrt[3]{z_0},\sqrt[3]{z_1},\sqrt[3]{z_2}\big).       \tag{6}
$$
真 $R_3>1$ 取自 R1579；在其任一素数上，R1548 的四个零极标号给三个 $z_i$ 的模三赋值列满秩，而 $U_0$ 是单位。由 (3) 或 (2)，$[U_0]\ne0$，所以 (6) 两域对 $H$ 的次数分别为 $27,81$。$a_0\equiv-1\bmod3$ 时第一根为原 $z_0$ 至立方类；一切原 $p$ 处标量或调节子为零仍适用。全负且 $v_3(p+1)=1$ 时 R1585 强迫的同一 $w$ 在 (6) 左式的局部子域次数为九，固定参考线在该 $w$ 为零。本篇不以这些有限扩张的存在排除所有 $Z$。

**root 复核。** 亲读 Serre–Tate §7 印刷 pp.510–512 的 Lie 行列式、Theorem 10 的离散有限相位及 Theorem 11 的 $\rho_\ell(a)=\varepsilon(a)\psi_\ell(a_\ell^{-1})$，其均匀元方向为算术 Frobenius。独立展开 Steinberg 两式相减和 $\lambda$ 的 Artin–Schreier 约化，核准 (1) 的负号、(2) 的 $-l$、范数四次幂及精确导子 $(9)$。复格由实际实微分稳定，故 $\bar c/c=\pm1$；两条实射影线的范数都为一，原 Tate 配对定向确给 $B_\beta=K_0$。最后用原四个赋值行核三/四根分别独立，域等式与带标记矩阵等式分别证明，保留 $a_0=-1$ 和全部局部零。

**后续范围收紧。** [R1591](R1591-original-prime-seventeen-witness-excludes-first-three-adic-index-layer.md) 用同一个素数十七证明：在四条原固定曲线的充分大同指标支，$9\mid p+1$。故本篇关于 $v_3(p+1)=1$ 的局部条件保持为已证条件命题，但该同指标分支已被随后排除；更深三进层和全部无 CM 曲线的主目标并未因此完成。
