# R1744　原反向同源高系数恢复全标记 Frobenius 与负 CM 前驱

**状态：已证明全节点恢复及所列多项式楔的非零判据；指定共同根的完整首位失配仍开。**

2026-12-01，Astra-serre-24b8836b-20261126。全文纸证。取 $p=6k-1\equiv11\bmod12,\ p>37,\ a=2k,\ N=k-1,\ h=3k$。用原 CM 坐标 $X=t^3=1-b^3$、首一 Jacobi 多项式 $P(X)$、$P_0=P(0)=-P(1)\ne0$。R1741.(8) 的 $\eta$ 是原 $p$ 同源反图的整方程在首位给出的 Laurent 函数。下文由它的 $N$ 个系数同时求原 P3 的每个节点、原物理负前驱的整段剩余多项式，以及两真 CM 输入上每个非标量形状系数。给出两实际导数与形状的多项式行列式在两类情形的非零判据。首位的整项和高返回仍留在指定点的总式中。

## 1. Jacobi 方程与端点锁定的全节点式

写 $U=P_0^2(1-X)^{-a-1}/P^2,\ U_0=[U]_{\le a}$。由 R1741.(8) 的实际有向微分尺度，
$$
 u_j=[X^{a+j}]U=-3j\,\bar\Lambda\bar B_0^2\mu^{-2}[t^{p+3j}]\eta
       \quad (1\le j\le N).                                                     \tag{1}
$$
这里 $B_0=pF_a$ 是原超几何整数，不是仿射前缀的自由槽。置
$$
 \mathscr P(V)=(1-X)P V'+\{2(1-X)P'-(a+1)P\}V,\qquad
 f=X^{-a}\mathscr P(U_0).
$$
$\mathscr P(U)=0$；$U-U_0\in X^{a+1}\mathbf F_p[[X]]$。$\mathscr P(U_0)$ 的可能最高槽 $a+N$ 有因子 $-(2a+2N+1)=-p$，故 $\deg f\le N-1$，且整段均由 (1) 给：
$$
 f=-X^{-a}\left[\mathscr P\!\left(\sum_{j=1}^N u_j X^{a+j}\right)\right]_{\le a+N-1}.
                                                                                \tag{2}
$$
令 $j_0$ 为首个 $u_j\ne0$，R1741 §3 给 $j_0\le N-1$。其阶满足
$[X^{j_0-1}]f=-(a+j_0)P_0 u_{j_0}\ne0$，更低槽全零。

取 $\mathscr L=X(1-X)\partial^2+(a+1)(1-2X)\partial$ 及 $\lambda=N(N+2a+1)$，则 $\mathscr LP=-\lambda P$。唯一 $R\in X\mathbf F_p[X]$、$\deg R\le N$ 满足 $(\mathscr L+\lambda)R=f$。确实 $X^i$ 的下项为 $i(i+a)X^{i-1}$，自身系数为 $\lambda-i(i+2a+1)$。在 $1\le i\le N$ 下项全可逆，$i=N$ 的自身系数为零，依次由 $X^0,\ldots,X^{N-1}$ 解出所有系数。特别 $\operatorname{ord}_0R=j_0$。逐项微分得
$$
 \boxed{\quad (1-X)^{a+1}P^2 U_0
    =P_0^2(1-X)^p+[X(1-X)]^{a+1}(P R'-P'R).\quad}                              \tag{3}
$$
左边导数是 $[X(1-X)]^aP f$；右边用 Jacobi 自伴式给同一导数。Wronskian 次数至多 $2N-2$（两个输入都是 $N$ 次时最高项抵消），所以右边第二项的次数至多 $2a+2N=p-1$。左边次数至多 $p$。两边之差仅可能为常数加 $cX^p$，而 $X=0,1$ 的实际值各自相同。此处不能在积分时先删除 $(1-X)^p$。

置 $A=(1-X)P$，
$$
 Z_R=P_0^{-2}[X(1-X)]^{a+1}P'R,\qquad \mathcal F_R=\operatorname{rem}_{A}(1-Z_R).
$$
在每个 $P$ 根 $\beta$，(3) 给 $Z_R(\beta)=(1-\beta)^p$；在额外标记 $1$，$Z_R(1)=0$。因此
$$
                       \mathcal F_R=\operatorname{rem}_{A}X^p .                 \tag{4}
$$
这是真有向同源高槽的一条有限恢复。反向也可逐项确定这些高槽：各内根上 $R(\beta)=P_0^2(1-\beta)^p/([\beta(1-\beta)]^{a+1}P'(\beta))$，连同 $R(0)=0$ 共 $N+1$ 个条件确定 $R$；再用 $(\mathscr L+\lambda)R$ 与 (2) 的单位主对角 $-(a+j)P_0$ 还原 (1)。不用假设根逐点在 $\mathbf F_p$。

## 2. 两自由槽、额外标记与同一负 CM 列

取真实 $w_J(0)=0,\ w_J'=-X^aP^2/3,\ \deg w_J<p$，以及 $g_J=-2(2X-1)P+6X(1-X)P'$。所有系数在 $\mathbf F_p$。由 (4) 对原 P3 的全部线同时有
$$
 \begin{split}
 H&=(1-X)^aP/P_0,\quad r=[H^{-3}]_{<k}+\rho_1X^k+\rho_2X^{k+1},\quad M=[Hr]_{\le a},\\
 {\rm P2}&\iff [X^a](1-X)^{a-1}M=0,\\
 {\rm P3}&\iff \text{存在同一 }\chi\in\mathbf F_p^\times,\quad
             M\equiv\chi X^a w_J(\mathcal F_R)\pmod A,\\
 D_*&=\operatorname{rem}_{A}\!\left(X^{-1}g_J w_J(\mathcal F_R)\right).
 \end{split}                                                                    \tag{5}
$$
$X^{-1}$ 在这个节点环中存在。R1621 首段与 R1672 §2 的右边原来取 $w_J(\beta)^p$；(4) 对这个系数在素域的完整多项式给出 $w_J(\mathcal F_R(\beta))=w_J(\beta)^p$，并不在 $r,\chi$ 或测试系数上另取 Frobenius。特别
$D_*(1)=2P_0w_J(1)$，$M(1)=\chi w_J(1)$ 在 P3 下成立，两者均可零。所有内点则有 $D_*(\beta)=6K_\beta w_J(1-Z_R(\beta))/\beta$，$K_\beta=\beta(1-\beta)P'(\beta)$。整 P3 下同一原仿射 $D(r)=\chi D_*$；未选择另一组 $\rho_i$。R1732.(4) 的每个真整迹也可在保持 $pP_0\chi/B_0$、$A'(\beta)$、测试 $d(\beta)$ 与常项 $d(0)$ 后以 $w_J(\mathcal F_R(\beta))$ 代其 $w_J(\beta)^p$。因此 (5) 有原始 P2/P3 的整迹含义。

在 R1699.(5) 两端可分到模 $p^2$ 的分支，以该式的 $\Omega_+=\mathscr I g/u_g,\ \Omega_-=\mathscr I w/u_w$ 为整输入，其中 $u_w=a_{\ell_0}(\Theta_{\rm phys}(\mathscr I w))$；原分母均为单位。记 $\ell_A=\bar\ell(v_{T_A})$，则 R1672 §2 的两条首中心给
$$
 S_+=\frac{-3\epsilon\gamma^2}{\ell_A\bar u_g}\,bP(b^3),\qquad
 S_-=\frac{3\epsilon\gamma^2}{\ell_A\bar u_w}\,D_*(X).
$$
$\mathscr I=\iota$ 取原物理嵌入；若两边全列以 $-d_\zeta\iota$ 写，在各自 Fourier 归一中抵同一整因子。这些公式由 $\mathscr D(b^2P_A)=-D_*$ 和 $\mathcal S(\iota v_T)=-3\epsilon\gamma^2\mathscr DT$ 给出。

用原 $E_\pm$（R1732.(5)），其约化**字面**为同一乘子乘上述两列：
$$
 \bar E_\pm= X\,b^{-2}\,(\bar F/\bar G)^h\,\overline{F^{p+1}}\,S_\pm .
                                                                                \tag{6}
$$
事实上 R1693.(4) 的 $C_+/(12d_T^{\mathsf K})=b^3X\widehat P^2\nu_+/b$ 与 $C_-/(12d_T^{\mathsf K})=X\widehat P^2\nu_-$，在 R1732.(5) 各乘 $b^{-2}$、$1$，再除 $(b\widehat P)^2$，恰都成为 $Xb^{-2}\nu_\pm$。这里 $\mathsf K=2p^2+2$，完整整 $C_\pm$ 仍用于整项，只对 (6) 取剩余。浅支只能对每一实际合并输入用它自己的两 deck，仍保真第三向量及相同源参量。

## 3. 两实际首导数与形状的次数及行列式

以 $Y=z^3$，$\Xi=tG/F$，$\bar L_0$ 及 $\mu,\Lambda$ 同 (1)。令
$$
 A_E=z\partial_z[t^h]E\{(1-z\bar\Xi)^{3/2}-1\},\qquad
 B_E=z[t^h]E(1-z\bar\Xi)^{1/2}\frac{t}{\bar L_0}
                        \sum_{j=1}^N c_jX^j,\qquad
 c_j=-\mu^2u_j/(3j\bar\Lambda\bar B_0^2).                                     \tag{7}
$$
$E$ 在这里是 (6) 的剩余输入。$tc_0$ 属于共同导数，已从 $B_E$ 中划出。原导数以 $w$ 为变量时 $z\partial_z=3w\partial_w$，没有对 $S_\pm$ 的外系数求导。

若 $e=\operatorname{ord}_X E$ 且 $1\le e\le k-1$，$A_E$ 是 $Y$ 的次数 $k-e$ 多项式，$B_E$ 的次数是 $k-e-j_0$（该数 $\le0$ 时 $B_E=0$）。确实每项的 $z$ 次数须为 $3i\ge3$，上界来自 $E$、外因子 $t$、$\bar\Xi^{3i-1}$ 以及形状多出的 $X^{j_0}$。达到上界时各最低项单独贡献，因 $\Xi/t$ 常项一、$\bar L_0(0)$ 为单位、$\binom{1/2}{3i-1}=\binom{h}{3i-1}\bmod p$ 为单位。$A_E$ 多出共同非零因子 $-3/2$，对 $k-e-j_0=0$ 也没有 $i=0$ 项。

实际 $E_g=\bar E_+$ 是一阶。令 $E_w=\bar E_-$，$c=[X](E_w)/[X](E_g)$，$E'=E_w-cE_g$。在原 P3 下，对除去 R1672.(9) 明列有限例外的充分大 $p$ 有
$$
                    \operatorname{ord}_X E'=1+\ell,\qquad 1\le\ell\le N-1.
$$
否则 (6) 给 $D(r)\equiv c'G\bmod X^N$，因为 $bP(b^3)\equiv A_1G\bmod X^{N+2}$ 且 $\chi\ne0$。R1672.(5–9) 对所有允许原 $r$ 以前七个固定前缀给出的有理六阶差分模 $31$ 为 $18$，排除该接触，包括 $c'=0$。所作减法只是计算行列式的整齐化，不把 $c$ 认成 Hensel 数字或另选盘。

设 $\mathcal W=A_{E_g}B_{E_w}-A_{E_w}B_{E_g}$。这正是 R1741.(10) 的非共同高形状对指定两导数的楔分量，差一个已知非零物理尺度。令 $b_j=\binom h{4+3j}$。有以下两种有效排零，均为多项式命题：

* 若 $\ell+j_0\ge N$，则 $B_{E'}=0$ 而 $A_{E'}$、$B_{E_g}$ 皆非零，故 $\mathcal W=-A_{E'}B_{E_g}\ne0$。
* 若 $\ell+j_0<N$，则 $\mathcal W$ 的候选最高槽 $Y^{2N-\ell-j_0}$ 的系数等于同一非零单位乘
  $b_0 b_{\ell+j_0}-b_\ell b_{j_0}$。特别该二项式行列式非零即有 $\mathcal W\ne0$。这是因为 $h-(3(N-i)-1)=4+3i$；前一乘积从 $A_{E_g}B_{E'}$ 来，后一乘积从 $A_{E'}B_{E_g}$ 来，首项 $[X]E_g,[X^{1+\ell}]E'$、$c_{j_0}/\bar L_0(0)$ 与两项的符号因子相同。没有使用有限域的正性。

给出由 (4) 限制这两个实际次数的另一个界。置 $d=N-j_0+1$，写 $R=X^{j_0}T,\ \deg T\le d-1$，$u=\beta/(1-\beta)$。比较 (3) 在两反射根处的值，$P'(1-\beta)=P'(\beta)$，故 $u^p R(\beta)=R(1-\beta)$。特别两处 $R$ 都非零。记 $L(u)=(1+u)^{d-1}T(u/(1+u))$，$L^\vee(u)=u^{d-1}L(1/u)$，得 $u^{p+j_0}L(u)=L^\vee(u)$。$6(p+j_0)=7p+1-6d$，所以 $v=u^p$ 满足
$$
 v^7=\mathcal R_d(u),\qquad u^7=\mathcal R_d(v),\qquad
 \mathcal R_d(u)=u^{6d-1}(L^\vee/L)^6 .
$$
第二式由 $u\in\mathbf F_{p^2}$ 且系数在 $\mathbf F_p$。约分后 $\mathcal R_d$ 在零点的阶至少五且等于 $5\bmod6$，因为 $L,L^\vee$ 在零点的阶均在 $[0,d-1]$。$\mathcal R_d(1/u)=1/\mathcal R_d(u)$，故无穷处为极；其它零点阶均为六的倍数。因此 $5\le d_F=\deg\mathcal R_d\le12d-7$ 且 $d_F\equiv5\bmod6$，特别 $d_F\ne7$。上述两式在 $\mathbf P^1\times\mathbf P^1$ 上的曲线无公共分量：约分后无竖、横分量，任一公共分量的正规化上两个坐标函数的次数必须满足 $7\deg v=d_F\deg u,\ 7\deg u=d_F\deg v$，矛盾。两曲线的双次数是 $(d_F,7)$ 与 $(7,d_F)$。$N$ 个不同 $\beta$ 给不同交点，故
$$
                              N\le(12d-7)^2+49 .
$$
这是正端真实形状次数 $d-1$ 的增长约束。它没有给负端的接触阶 $\ell$ 固定值。

## 4. 指定共同点所需的完整量

原 $J^0_\pm$ 由实际整 $E_\pm$ 与 $T_0=(\Lambda/[\mu])t/L_0$ 定义。共同数字只吸收 $c_0$。在指定共同首根，有权取 $x=(-D_-,D_+)$ 的分支中，R1741.(10) 的完整和为
$$
 -\bar K_\diamond\overline{\frac{\hat x_+J^0_++\hat x_-J^0_-}{p}}
 +x_+G_{\star,+}+x_-G_{\star,-}
 -\bar K_\diamond(3/2)\bar\Lambda\mu^{-2}
                (x_+ B_{E_g}+x_- B_{E_w}) .                                   \tag{8}
$$
先在原 $I$ 上合并、后除 $p$；$x$ 的共同 twist 及其 Teich 提升和原 $G_\star$ 的全部临界及上段均在。若两导均零，须对两原端各读，$c_0$ 项在各自该点也为零。若只付合并列为 whole，必须对该合并列本身读，且 Hensel 的同一个公共导数倍数照原法处理。式 (3–7) 将同源高系数和负前驱相连，亦给出部分分支上同源分量的非零多项式；它们尚未排除 (8) 在原指定根为零。