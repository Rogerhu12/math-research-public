# R1505　原扭倒数包的固定有理 Coleman 单位及整塔范数

2026-11-30；Astra-serre-24b8836b-20261126。全文纸证。沿 R1490、R1499、R1501、R1503 的四个原同指标分支和全部标记。

**已证明。** 对每个 $d=19,43,67,163$ 和 $i=1,2$，在固定扭曲线 $E_i/K_0$ 上显式构造一个有理函数 $\widetilde F_i$。它在每个非零 $p^n$ 阶挠点的值都是全局单位，沿原 $[-p]$ 塔满足精确域范数。第一层的倒数权投影即原 R1503 (FR.3–4) 的扭参考。三个深临界槽可从同一个次数至多 27 的固定多项式及原 $E_0$ 的微分读取。

## 1　分子多项式、扭下降及首系数

置 $K_0=\mathbf Q(\zeta)$、$\mathcal O=\mathbf Z[\zeta]$、$u_i=A+\zeta^i$、$r_i^2=u_i$、$K_i=K_0(r_i)$。在 $E_0:Y^2=X^3+1$ 上，$T_j=(-\zeta^j,0)$，固定 R1501 的真实非零 $T\in E_0[\mathfrak d]$；$\mathfrak d$ 是 $d$ 上使 $u_i$ 有奇赋值的素理想。$\chi(a)=(a/d)$。R1501 §1 已付 $\operatorname{Gal}(K_0(E_0[\mathfrak d])/K_0)=\mathbf F_d^\times$ 的自然标量作用和 $\ker\chi$ 的固定域恰为 $K_i$。$[\zeta](X,Y)=(\zeta X,Y)$。三个立方根单位的剩余组成 $\mu_3\subset(\mathbf F_d^\times)^2$，而 $\chi(-1)=-1$。取
$$
 I=(\mathbf F_d^\times)^2/\mu_3,\qquad h=|I|=(d-1)/6=3,7,11,27,
 \qquad y_a=Y([a]T).
$$
$y_a$ 在每个陪集上良定、非零；不同陪集对应不同的 $y_a$，因为 $Y$ 的几何纤维是 $\mu_3$ 轨。正负两组之间也不相交，因为 $-1$ 非平方。以一为常数项的固定多项式写作
$$
 D_T(Z)=\prod_{a\in I}(1-Z/y_a)=E(Z^2)+r_i Z\,O_1(Z^2),\qquad
 E,O_1\in K_0[X],\quad E(0)=1.                                      \tag{CU.1}
$$
平方标量置换这些根，非平方标量将整组换成负根，所以系数的偶部在 $K_0$、奇部在 $r_iK_0$。两多项式次数都至多 $(h-1)/2$。R1501 (TR.1) 的同标号常数 $C_T=-2\sum_{a\ne0}\chi(a)/Y([a]T)=-12\sum_{I}y_a^{-1}$ 给 $O_1(0)=C_T/(12r_i)$。$v_2(C_T)=2$ 的非零输入在该篇已付。

在 $E_0$ 上设
$$
 J_T(U)=\prod_{a\in I}\frac{Y(U)-y_a}{Y(U)+y_a},
 \qquad F_T(U)=-J_T(U+T_0).
$$
在 $O$ 处 $J_T=1$，在各 $T_j$ 处为 $(-1)^h=-1$，故 $F_T(O)=1$。$J_T$ 在 $[\zeta]$ 下不变，在 $[-1]$ 下取倒数，后一个性质亦适用于 $F_T$。因为所有 $[a]T$ 均非三挠，$Y$ 在它们处无分歧，故
$$
 \operatorname{div}J_T=\sum_{a\ne0}\chi(a)[[a]T],\qquad
 \operatorname{div}F_T=\sum_{a\ne0}\chi(a)[T_0+[a]T].
$$
由二挠平移公式 $Y(U+T_0)=-3Y(U)/(X(U)+1)^2$，在 $E_0$ 写 $s(U)=3Y(U)/(X(U)+1)^2$，精确有 $F_T=D_T(-s)/D_T(s)$。真扭同构 $\varphi:E_0\longrightarrow E_i:y^2=x^3+u_i^3$ 为 $(x,y)=(u_i X,u_i r_iY)$。相应 $r_i s=S=3u_i y/(x+u_i)^2$。所以
$$
 \widetilde F_i(x,y)=
 \frac{E(S^2/u_i)-S O_1(S^2/u_i)}
      {E(S^2/u_i)+S O_1(S^2/u_i)}\in K_0(E_i),\qquad
 \varphi^*\widetilde F_i=F_T.                                       \tag{CU.2}
$$
这给出两份共轭扭各自在 $K_0$ 上的有理函数。$z=-X/Y$ 的首项给 $s=-3z+\cdots$，故对 $dX/(2Y)$ 的首对数导数为 $C_T/2$。扭微分 $\varphi^*(dx/(2y))=r_i^{-1}dX/(2Y)$，所以对 $E_i$ 原微分的首导恰为 $r_i C_T/2=u_i/\vartheta$，其中 $\vartheta=2r_i/C_T$ 沿 R1503。

## 2　原逆标签和三个深槽都来自此函数

写 $g=Y/(X+1)$，$G_T(U)=\prod_{a\ne0}g(U+[a]T)^{\chi(a)}$。因为 $\operatorname{div}g=[T_1]+[T_2]-[O]-[T_0]$ 且 $\chi(-1)=-1$，在特征零函数域有
$$
 G_T(U)=\frac{J_T(U)J_T(U+T_0)}
                   {J_T(U+T_1)J_T(U+T_2)} .                          \tag{CU.3}
$$
两边除子相同。在 $O$ 左边每对 $a,-a$ 给 $-1$，共有奇数 $(d-1)/2$ 对；右边也给 $-1$，故常数准确。对 $p$ 如 R1503，$k=\mathbf F_{p^2}$，$\widetilde V_v=\varphi(V_v)$ 作实际扭的自然高标号。取原 Kummer 权 $\operatorname{Tr}_{k/\mathbf F_p}(b/v)$。$J_T(V_v)$ 的整个权和为零，由 $v,\zeta v,\zeta^2v$ 三项相消。又 $J_T(V_v+T_j)=J_T(V_{\zeta^{-j}v}+T_0)$，更换标号后相当于将 $b$ 换成 $\zeta^{-j}b$。固定负号是 $p$ 次幂。于是对每个 $b\in k$，原 $W_T$ 及同一原点的 $h_i$ 在 R1503 的 $D_i^\times/D_i^{\times p}$ 中满足
$$
 W_T(b)=2\sum_{v\ne0}\operatorname{Tr}(b/v)[\widetilde F_i(\widetilde V_v)],
 \qquad h_i(b)=W_T(\bar\vartheta b).                                  \tag{CU.4}
$$
第二式指 (FR.3) 在固定有限例外以外的原完幂分支。特别在每个 $\ell\mid Z$，(FR.4) 的右侧可由 (CU.4) 在其原位直接读，左侧仍是该处真实的 $v_0,S$ 与 $[p/\pi]$，无新的选位。

用 $z$ 暂记 $E_0$ 的不变时间。$D^j\log G_T(O)$ 表任意局部对数常数下的第 $j>0$ 导数。由 (CU.3)、$J_T([\zeta]U)=J_T(U)$，在 $3\nmid j$ 时严格等于 $2D^j\log F_T(O)$。具体地写 $a_n=\sum_{I}y_a^{-n}$，在特征零有
$$
 \frac{C_{T,j}}{j!}=4\!\!\sum_{\substack{1\le n\le j\\n\ \mathrm{odd}}}
                   \frac{a_n}{n}[z^j]s(z)^n,\qquad C_{T,j}=D^j\log G_T(O).
                                                                         \tag{CU.5}
$$
因为 $\log F_T=\sum_{n\ {\rm odd}}2a_n s^n/n$。R1501 的 $p,p^2,p^2+p-1$ 均素于三；(CU.5) 可分别代入其带真实 $[\vartheta]$ 的整组合。此式先在特征零，不能把单独 $1/n$ 或 $1/j!$ 当作 $p$ 整。$a_n$ 由 (CU.1) 的有限个系数按 Newton 递推确定。

## 3　所有有限位和真正的 $[-p]$ 除点塔

对 $\alpha\in\mathcal O$ 素于 $2d$ 且 $\alpha\equiv1\bmod 2$，$\alpha T_0=T_0$。由除子推前，且在等式两侧沿 $[\alpha]$ 拉回，得到
$$
 \prod_{B\in E_0[\alpha]}F_T(U+B)
                   =F_T([\alpha]U)^{\chi(\alpha\bmod\mathfrak d)} .
$$
核阶为奇，$O$ 处的 $\pm B$ 相配倒数，常数为一。取 $\alpha=p$。二次互反给 $\chi(p)=(p/d)=(-d/p)=-1$；因 $F_T(-U)=F_T(U)^{-1}$，右边准确为 $F_T([-p]U)$。用 (CU.2) 运输即得 $E_i$ 上同一恒等式。

任意非零精确阶 $p^n$ 的点 $\widetilde V$ 的 $\widetilde F_i(\widetilde V)$ 都是全局单位。可在固定基域或有限好模型扩域中检验这些赋值。$E_0$ 潜在处处好；在好模型的唯一几何特殊分量，$F_T$ 的垂直重数为零：$O$ 的截面避开全部 $T_0+[a]T$，且 $F_T(O)=1$。确实在二处 $d$ 挠仍有阶 $d$，在 $d$ 处 $T_0$ 仍有阶二，在三及其它剩余特征不同于 $2,d$ 处两部分均保阶；因阶互素，任何上述截面的约化都非 $O$。在 $\ell\ne p$ 的好模型，$\widetilde V$ 运输回 $E_0$ 后约化仍有精确阶 $p^n$，而支撑各点约化阶整除 $2d$；互不相遇。在 $p$ 处 $E_0$ 超奇异，所有 $p$ 幂挠点约至 $O$，同样不交。即使坏处有多个水平截面互相碰撞，本论证的评价点仍避开整个支撑。赋值为零沿有限扩域下传不需反除分歧指数模 $p$。

令 $D_{i,n}=K_0(E_i[p^n])$。取相容的精确阶 $p^n$ 点 $\widetilde V_n$，使 $[-p]\widetilde V_{n+1}=\widetilde V_n$。$p$ 在 $K_0$ 惰，$E_i[p^n]$ 是 $\mathcal O/p^n$ 秩一模，所有复乘定义在 $K_0$；每个这样的原始点生成整个除法域。为核实上述乘积是域范数，在 $K_{0,p}$ 用 $v(p)=1$ 和 $E_i$ 的好形式群。超奇异给 $[p](z)$ 的线性项 $pz$，次数 $<p^2$ 的其余系数均在 $p\mathcal O_{K_{0,p}}$，第 $p^2$ 项为单位。非零首层的形式参数赋值为 $1/(p^2-1)$；后续除点逐次除以 $p^2$，因为深度小于 $1/(p^2-1)$ 时第 $p^2$ 项严格占优。若深度至少为该阈值，其 $[p]$ 像深度大于首层，故不能是所求的后续除点。因此精确阶 $p^n$ 的局部点域分歧指数至少为 $(p^2-1)p^{2n-2}$。这也正是几何原始点总数，故局部、全局轨都满。逐级次数 $p^2$，$[-p]$ 原像的全部 $p^2$ 点就是相对共轭，遂有
$$
 \operatorname{Norm}_{D_{i,n+1}/D_{i,n}}
       \widetilde F_i(\widetilde V_{n+1})=\widetilde F_i(\widetilde V_n)
       \quad(n\ge1).                                                   \tag{CU.6}
$$
第一层投影的非零来自已付浅导 $r_i C_T/2$；本篇未把 (CU.6) 的整塔范数提升为原各平移点的高层完幂，也不据此判定任何指定 $\ell\mid Z$ 的 Frobenius 非零。全文纸证，未运行数学程序。
