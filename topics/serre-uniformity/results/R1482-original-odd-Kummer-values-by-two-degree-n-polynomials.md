# R1482　原四点两个奇权大导数的 Frobenius 下降与无费马商的次数 n 判据

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。全文为纸面证明。

沿 R1480、R1479 的同指标完幂四分支。$p=6n+5\equiv-1\bmod12$ 充分大，$m=(p-1)/2,\ h=n+1,\ e=p^2-1$。在原 $E_0:Y^2=X^3+1$ 上 $\partial X=2Y,\ \partial Y=3X^2,\ B=\partial^p/p\bmod p$；$B$ 是整提升降模所得的加性算子。$J=X^3,\ C=\partial^{p-1}X,\ W=\partial^{p-2}X$。所求两个原函数是
$$
 H_e=B^{p-2}\partial^{p-3}X,\qquad
 H_l=B^{p-1}\partial^{p-4}X .
$$
在 [R1469](R1469-original-oriented-linear-translation-and-odd-local-layers.md) (OR.4) 中，它们分别带精确单位 $+2e,-2e$，对应早层 $e-p$、晚层 $e-1$。R1479 证明，原有向平面 $H(P)$ 在 $p$ 全部为 $p$ 次幂，与这两读数在原点 $\bar P$ 都零等价。现在在同一标记上把两个读数降到次数 $n$ 有限多项式。无须输入 $\tau_P$ 或普通费马商。

## 1　四个次数不超过 n+1 的多项式

在 $\mathbf F_p[J]$ 写
$$
 b_i=\binom mi,\qquad B_n(J)=\sum_{i=0}^n B_iJ^i,\quad B_i=b_{n-i},\qquad
 T(J)=\sum_{i=0}^n b_i\,J^{h-i}/(1-6i).
$$
这是 [R1363](R1363-original-equal-index-truncated-primitive-and-Legendre-Hasse-condition.md) 的 $B_n,T_h$，且 $C=-2b_n\ne0,\ W=-XYB_n(J)$。$B_n$ 是多项式，与整算子 $B$ 用下标区分。另定义两个次数至多 $n$ 的多项式
$$
 S(J)=\sum_{i=0}^n B_i J^i
                \sum_{a=1}^{i}\frac1{6a(3a-1)},\qquad
 L(J)=\sum_{i=0}^n L_iJ^i,
$$
其中空和为零，$L$ 从高次往低次的递推为
$$
  L_n=\tfrac12,\qquad
  L_{i-1}=\frac{B_{i-1}/(6i)-(6i+4)L_i}{6i+1}
            \quad(i=n,n-1,\ldots,1).                                \tag{FD.1}
$$
所列分母都不被 $p$ 除。取同一个 $\bar P=(A,Y)\in E_0(\mathbf F_p)$，$J=A^3,\ V=W(\bar P)$，$A=8,80,440,53360$ 之一。这里 $A,Y$ 非零，所排为固定有限素数。以下同一行中各多项式都在 $J=A^3$ 取值。**已证明**：
$$
\begin{split}
 2C^2H_e(\bar P)&=V(2T-V^2-A)+2C A Y S,\\
 2C^2H_l(\bar P)&=V^3+2A^2Y L.                                      \tag{FD.2}
\end{split}
$$
特别原有向平面当地为零的充要条件是
$$
 2L=A(J+1)B_n^3,\qquad
 2CS=2B_n T-A(B_n+2L).                                               \tag{FD.3}
$$
这两条件在 $V=0$ 时成为 $L=S=0$。$V^2=A$、$\tau_P=0$ 以及 R1474 的 $c=1$ 均可直接使用，未假定某个读数、Hilbert 行列式或固定单位对数非零。尚未证明四个指定点上两条件不能同时成立。

## 2　整算子的积法则及两个真实 p 次根

先在整个函数域工作。设 $K_p=(\Phi-1)/p\bmod p$，其中 $\Phi=\Psi_p/\Psi_p(2)$，$\mathfrak q=q_p(3)\in\mathbf F_p$，$M(J)=T(J)-C\mathfrak q/4$。R1363 (PL.1) 给 $CK_p=M^p-W^{p+1}$、$6M'=B_n$（此处撇指 $J$ 微分），故 $\partial M=-XW$。记 $F_2=\partial^{p-3}X=(W^2-X^p)/(2C)$，用 [R1357](R1357-original-fixed-complementary-weights-at-four-Mordell-points.md) (FW.3)。由 R1480 的全函数归一、[R1441](R1441-original-high-norm-virtual-units-and-integral-deformation-operator.md) §4 的 $B^p=\partial,\ BW=X^p$，得
$$
 \partial H_e=F_2^p,\quad BH_e=K_p,\quad
 \partial H_l=K_p,\quad BH_l=F_2,\quad BK_p=W,\quad\partial K_p=-W^p .
$$
这里 $\partial W=C$。故存在函数 $g_e,g_l\in\mathbf F_p(E_0)$ 使
$$
 H_e=W F_2^p/C+g_e^p,\qquad
 H_l=W K_p/C+W^{p+2}/(2C^2)+g_l^p.                                 \tag{FD.4}
$$
确实，各差的 $\partial$ 为零；特征 $p$ 的光滑函数域在完美底域上的这一核即为 $p$ 次幂子域。两个 $p$ 次根作为函数唯一。

明确对 (FD.4) 施 $B$ 的尺度。对任意函数的整局部提升，特征零 Leibniz 展开、除 $p$ 再降模给
$$
 B(fg)=B(f)g+fB(g)
 +\sum_{i=1}^{p-1}\overline{\binom pi/p}\,
             (\partial^i f)(\partial^{p-i}g).
$$
此式与提升无关，因 $\partial^p=0$ 在该超奇异特殊纤维；对任意整数分母不含 $p$ 的常数用其通常像。又 $B(g^p)=-(\partial g)^p$：可在平移的整 Hasse 展开取第 $p$ 系数再乘 $(p-1)!\equiv-1$，模 $p$ 时 $g^p$ 的该系数就是 $(\partial g)^p$；同见 R1441。故 $B(fg^p)=B(f)g^p-f(\partial g)^p$。对 $W K_p$，各混项因 $\partial^2W=\partial^2K_p=0,\ p>3$ 而全零；同理 $B(W^2)=2WX^p$。于是
$$
 B(W F_2^p)=(XF_2)^p-W^{p+1},\quad
 B(WK_p)=X^pK_p+W^2,\quad
 B(W^{p+2})=2W^{p+1}X^p-CW^2 .
$$
代 (FD.4) 并用 $C K_p=M^p-W^{p+1}$，在函数域中开 $p$ 次根，得
$$
           C\partial g_e=XF_2-M,\qquad
           C^2\partial g_l=X(M+C/2).                                  \tag{FD.5}
$$
特别用 $BK_p=W$ 时为 R1480 的同一**全函数**，单个 $\bar P$ 上 $K_p=0$ 不足以作此步。

## 3　极界、六次对称与端点

所有函数在仿射部分正则。不变导数每次最多增加一阶 $O$ 极，先除整常数再约化仍保其特征零 Laurent 极界。故 $H_e,H_l$ 的极阶分别至多 $p^2-p-1,\ p^2-2$；$W,F_2,K_p$ 的极阶至多 $p,p-1,p^2-1$。从 (FD.4) 得 $g_e,g_l$ 的极阶至多 $p,p+2$。用 [R1357](R1357-original-fixed-complementary-weights-at-four-Mordell-points.md) 同一切向归一，$\mu_6$ 把 $X,Y$ 分别乘 $\xi^{-2},\xi^{-3}$。$H_e,H_l$ 的变换指数分别是 $-(p^2-p-1),-(p^2-2)$；在 (FD.4) 中相减的两项各有对应角色。开 $p$ 次根且 $p\equiv-1\bmod6$，$g_e$ 的单项式极阶只可为 $5\bmod6$，$g_l$ 只可为 $1\bmod6$；两者均为奇函数。曲线仿射坐标环的奇部正是 $Y\mathbf F_p[X]$，故可唯一写
$$
 g_e=XY\,E(J)/C,\qquad g_l=X^2Y\,L(J)/C^2,\qquad
              \deg E,\deg L\le n.                                    \tag{FD.6}
$$
也可直接看出 (FD.5) 在各自奇函数和上述极界中足以惟一确定原函数：若两者相差 $p$ 次幂，其根在 $O$ 至多单极，椭圆曲线上这样的函数必为常数，奇性迫零。

置 $F=XF_2$。因 $XW^2=J(J+1)B_n(J)^2$、$X^{p+1}=J^{2h}$，$F$ 是 $J$ 多项式；因 $XF_2$ 极阶至多 $p+1$，其次数至多 $h$。由 $\partial(F+M)=2Y F_2$ 得 $3J(F+M)'=F$，故 $F_0=0$ 且对 $1\le i\le h$，
$$
 [J^i]F=-\frac{3i}{3i-1}M_i,\qquad M_i=[J^i]M=\frac{B_{i-1}}{6i}.
$$
后一式直接用 $6h=p+1$，并有 $M_h=1,\ M_0=-C\mathfrak q/4$。以 (FD.6) 代 (FD.5)，用 $\partial(XY)=5J+2,\ \partial(X^2Y)=X(7J+4)$ 得准确的两式
$$
\begin{split}
 6J(J+1)E'+(5J+2)E &= F-M,\\
 6J(J+1)L'+(7J+4)L &= M+C/2.                                        \tag{FD.7}
\end{split}
$$
第二式的最高次数 $n+1$ 给 $(6n+7)L_n=1$，即 $L_n=1/2$；它的次数 $i$ 项为 $(6i+4)L_i+(6i+1)L_{i-1}=M_i$，给 (FD.1)。最低次项 $4L_0=C(1/2-\mathfrak q/4)$ 随真实原函数同时满足，不用其反推任何假设。

第一式的常数给 $E_0/B_0=-\mathfrak q/4$，此处 $E_0$ 指多项式 $E$ 的常数系数，$B_0=b_n=-C/2$。对 $1\le i\le n$ 有 $B_i/B_{i-1}=-(6i-1)/(6i+2)$。次数 $i$ 项遂给
$$
 \frac{[J^i]E}{B_i}-\frac{[J^{i-1}]E}{B_{i-1}}
                   =\frac{1}{6i(3i-1)},\qquad E=S-\mathfrak q B_n/4.
$$
这里每个 $B_i$ 都是单位，因 $0\le n-i\le m<p$。末次 $n+1$ 无额外未知数：左边系数 $(6n+5)[J^n]E$ 为零，右边 $F_h-M_h=0$，因为 $3h=1/2$ 在 $\mathbf F_p$。这一步保留了共振端，常数项由实际 $M_0$ 定好。

## 4　回到原四个有理剩余点

$A,Y\in\mathbf F_p$ 且 $Y^2=J+1$，故 (FD.4) 的各 $p$ 次幂在这个剩余点等于其底数。$K_p(\bar P)=0$ 是原完幂条件 [R1361](R1361-original-equal-index-division-polynomial-and-supersingular-derivative.md) (DP.1)；由 (PL.1) 即 $T(J)-C\mathfrak q/4=V^2$。将 (FD.6–7) 和 $V=-AYB_n(J)$ 代回 (FD.4)，恰得 (FD.2)。第二式为零等价于 $2L=A(J+1)B_n^3$，仅除 $A^2Y$ 固定单位。在这等式下，$V^2B_n=2AL$；第一式为零遂等价于 (FD.3) 的第二式，期间未除以 $B_n,S,L,V$。

所以 R1479 的两个不同深度和 $p$ 分裂判据可用这两个小次数多项式在同一个固定点原样读取。R1363 §4 的 $P_n(t)=0,\ t^2=1+A^{-3}$ 仍是另一个源自固定 CM 的约束，(FD.3) 没有用泛点根、实根交错或任何有限窗口代替这四个点的共同零问题。没有执行数学程序。
