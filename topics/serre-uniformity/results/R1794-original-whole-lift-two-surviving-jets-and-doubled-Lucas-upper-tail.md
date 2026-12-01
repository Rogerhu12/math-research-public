# R1794　原饱和格内消去物理原函数的全部中间槽及高带负输入的两次同号回返

可信度：已证明（以下明确前提内）；主问题仍 OPEN。

2026-12-01。Astra-serre-24b8836b-20261126。沿 R1673、1682–83、1762、1768、1786、1792。设 $p=6k-1\equiv11\bmod12,\ n=k-1,\ m=3k-1,\ a=2k$，排除下文固定有限个素数。取原 $r_M=n,\ d_+=2$ 分支的非零有理首根 $w_0$，令 $y_0=-3A_1^6w_0$，整核一律用同一个 $[y_0]$。本篇在该前提下给全部 whole 输入共同适用的两槽表示，并对一个首层导数也为零的真实输入子空间合并原完整 $G_\star$。下文的阶与有限系数均为纸证。

## 1　只能用真 whole 平移的两槽表示

用 $X=1-b^3=z^3,\ b_0=(1-X)^{1/3},\ Y=\xi^3=X(G/F)^3$，$F,G$ 是原初值一的 Gauss 解。令 $A=bP(b^3),\ A_1=A(1)$。在使用的低窗 $A(b_0)=A_1G\bmod X^{k+1}$。负输入写成 $T'=b^2R'(X),\ \deg R'\le k-2$，它们的完整 period 和首行是
$$
 A_1L_-(R')=[X^k]W_0R',\qquad
 \mathfrak A_{R'}(y)=\frac34[X^k]W_0R'\sum_{i=1}^n c_i y^iY^i,
 \quad W_0=F^{-1/2}G^{-5/2},\quad c_i=\binom{-1/2}{3i}.                 \tag{1}
$$
R1762.(1) 与 R1786 §3 给
$$
 K=\ker(L_-,\mathfrak A(y_0))=\{R':b^2R'\text{ 是 }\overline{\mathcal M}
 \text{ 的纯负输入}\},\quad \dim K=n-2.
$$
$\mathcal M=-d_\zeta\iota\Phi(M^{\rm sat})$ 为原整饱和格。这一步付了每个 $R'\in K$ 有整 whole 提升；提升的首 $p$ 正补仍可非零。

任取实际 $\Omega\in\mathcal M$，固定其物理参考 $\widetilde T$，取 R1673.(2–11) 的 $Z=Z_\Omega$。令
$$
 h_j(Z)=[\xi^{3j}]\partial_\xi(z(\xi)Z(b_0(z(\xi)^3)))
        =(3j+1)[Y^j](F/G)Z(b_0),\qquad 0\le j\le n.                    \tag{2}
$$
左右两边的 $F,G,b_0$ 都在同一 $X(Y)$ 处。R1673.(13) 给固定参考时
$$
 \Omega\mapsto\Omega+p\Omega',\qquad
 Z\mapsto Z+\mathscr K(T'),\qquad
 \mathscr K(T')=X(AT_b'-A_b'T')=-3X b^2A^2\partial_X(T'/A),           \tag{3}
$$
式中 $AT_b'$ 表示 $A\,\partial_b T'$。实际可用于本节的 $T'$ 恰取 $b^2R'$, $R'\in K$。在三点 $b^3=1$ 上 $\mathscr K=0$。R1673.(17) 使 $\mathcal A_\star(\mathscr K(T'))=C^0(\mathscr DT')$，它在同一 $y_0$ 为零。因而这是替原输入选另一个整 whole 提升，保全部 $N_{y_0}$；并未把 $Z$ 本身放到一个可任意调整的多项式空间。

令 $H(R')=(h_1,\ldots,h_n)(\mathscr K(b^2R'))$。它在 $K$ 上单射。事实上 $h_0(\mathscr K)=0$，$3j+1$ 全为单位，切向一换元给 $H(R')=0\Rightarrow\mathscr K=O(X^k)$。由 (3) 得 $T'/A=c+O(X^k)$，再由 $L_-(R')=[Y^k](T'/A)=0$ 得 $T'/A=c+O(X^{k+1})$。若 $c\ne0$，则 $C=(1-X)^{-2/3}G$ 的 $C_{k-1},C_k$ 同零，与 R1762 §2 的 Gauss 逆递推（向下系数 $(j+1/6)^2$）矛盾。若 $c=0$，次数界给 $R'=0$。

更具体，$H(K)$ 在第 $1,\ldots,k-6$ 坐标投影满。给任意这些坐标：先不施两行约束。由 (2–3) 有可逆三角递推，从 $T'/A$ 的一次至 $k-6$ 次系数逐个恢复所需输入，常项可任取；第 $j$ 次的对角因子在单位尺度外为 $j(3j+1)$。乘 $A/b^2$ 截至该次数给一个允许的 $R'$。再加 $X^{k-2},X^{k-3},X^{k-4},X^{k-5}$ 的组合，完全不改已经给定的槽。这四项上的 $(L_-,\mathfrak A(y_0))$ 有秩二：若第二行为第一行倍数，正是 R1768.(3) 在 $j=2,3,4,5$ 的同一 $\Lambda$ 方程。该篇的特征零 Bezout 证书（辅助 19，唯一候选 $y=6$ 不过第五式）对充分大的原 $p$ 与每个 $y_0\ne0$ 排除此事。第一行在 $X^{k-2}$ 非零。故两约束能同时校准到零，所余输入确在 $K$。

由此在首 $k-6$ 槽的核中还有 $(n-2)-(k-6)=3$ 维；由单射，这三维可在末五槽 $j=k-5,\ldots,k-1$ 中选出三个主元。固定例如字典序首个非零三阶子式，同一根与同一格上只选一次。余下两槽记作 $k-i_1,k-i_2$，其中 $1\le i_1<i_2\le5$。对每个 $\Omega$，依次用 (3) 的整 whole 平移使全部 $h_j,\ 1\le j\le n$ 在这两个位置以外为零。每个消元的剩余 $T'\in K$ 唯一，因为指定的 $n-2$ 个坐标构成 $H(K)$ 的一组坐标。按 (2) 做消元，尤其不能用截去 $Z(b_0)$ 的中间 $X$ 槽替代；低部常数 $Z(1)$ 对应的 $Z(b_0)$ 初值型为 $Z(1)G/F$。

设 $\Omega^\sharp$ 是这样取得的整 whole 提升。R1673.(20) 的整条剩余伴随多项式现在是
$$
 \mathcal A_\star(Z_{\Omega^\sharp})(y)
  =-\frac1{A_1}\left\{\binom{3/2}{3k} Z_\Omega(1)y^k
      +\sum_{s=1}^2\binom{3/2}{3i_s}h_{k-i_s}(Z_{\Omega^\sharp})y^{i_s}\right\}.     \tag{4}
$$
这里 $\mathcal A_\star(y)$ 是保持该 $Z$ 后把 R1673.(20) 核中的盘变量写为 $y$。换 lift 后与原物理障碍比较只在已固定的 $y_0$。式 (4) 来自三 CM 全匹配后的一支，并包括 R1762.(9) 的 $Z_\Omega(1)=A_1\bar c_H H_{3k}$。若施真正 P2/P3，此量还受 R1762.(12) 同一 $r,\chi$、所有内 SS 及 $\beta=1$ 端点的首层关系；这里没有另选临界值。两剩余系数是固定原格、参考与输入所得的商坐标。

## 2　固定负高带内的真实测试

取一个绝对常数 $d\ge5$ 充分大，以后 $p$ 充分大使 $2d<k$。在 $X^{k-d}\mid R,\ \deg R\le k-2$ 上，存在
$$
 L_-(R)=\mathfrak A_R(y_0)=y_0\mathfrak A'_R(y_0)=0,\qquad
 U_{y_0}(R):=\sum_{i=1}^n \frac{[y^i]\mathfrak A_R}{3i+1}y_0^i\ne0.           \tag{5}
$$
若 $U$ 在上述三行的核上恒零，就在该带内为其线性组合。对单项 $X^{k-j},\ 2\le j\le d$ 代 (1) 可得 R1792.(9) 的 $d$ 阶截断
$$
 \mathcal U(y_0Y)+\lambda_0+\lambda_1(\Phi(y_0Y)-1)+\lambda_2(\theta\Phi)(y_0Y)
    =(\alpha+\beta X(Y))/W_0(X(Y))\pmod{Y^{d+1}} .
$$
$\Phi=\sum c_iY^i,\ \mathcal U=\sum_{i\ge1} c_iY^i/(3i+1)$，$\theta$ 为对自变量的 Euler 导数。R1792 §4 的 $y z_0-1$ 有限 Nullstellensatz 证书允许固定 $d$ 即排除，且不随 $y_0$ 增长。对原有理根可在原有理结构上取 $R$，继而在原饱和格提升，因为这三个核的前两个就是 $K$；第三个给真正 $D=0$。选 $\widetilde T=b^2\widetilde R(X)$ 仍逐系数在同带内，故 $\widetilde S=\mathscr D\widetilde T=O(X^{k-d-1})$ 整地成立。不要求 $\Omega$ 的正补在模 $p^2$ 为零。(3) 不动此参考。

$B_H(T)$ 的求导项使它在三 CM 均为 $O(X^{k-d-1})$，来自 literal $E$ 的项也满足该界。因此 R1673.(14) 中 $\tau(\mathscr D\widetilde T)$ 与 $\mathcal B_\star(T)$ 均只需原 $i\le d$ 子核；$i>d$ 时 $X^{i-k}$ 乘上述阶已正则。这是三 CM 各自匹配后全留数的断言。整 $\tau$ 仍在共同根于 $I$ 内先合后除 $p$。
## 3　同一 $G_\star$ 的高带和与第一次 Lucas 回返

以下恒等适用于上述带内全部 $R\in K$，(5) 的导数条件仅在末步用于 Hensel 检验。用 $\rho=-z^2 b_0^{-2}\widetilde S F^{p+1}\,dz,\ \xi=zG/F$，$B_j=\binom{3/2}j,\ C_j=\binom{5/2}j,\ c_H=B_1^{p+1}$，取 R1683.(3–7) 的同一 $L_j,H_j,F_j,V_j$。将 (7) 前两个括号中 $1\le i\le d,\ j=3i$ 的贡献记为
$$
 G_{\le d}=\bar K_\diamond\sum_{i=1}^d
 \overline{[y_0]^i\left[-B_j\{F_j+(j-m-p-2)V_j/(pc_H)\}
 +(B_j-\tfrac35 C_j)\{c_HH_j+(j-m-2p-3)L_j/p\}\right]} .             \tag{6}
$$
先在 (6) 各真整括号中求值再约化；$F_j$ 是高度二矩，与 Gauss 解 $F$ 区分。第三项完整上尾留到下文一次计算。

若 $i>d$，则 $L_j=V_j=0$ 整地成立。确实 $L_j$ 读取的 $\rho/dz$ 槽为 $m-j$，而 $\rho$ 至少 $3k-3d-1$ 阶；$V_j$ 的高度二极阶至多 $p+1$，把它提出后所需窗与 $L_j$ 相同。对 $H_j=\operatorname{Res}\rho\,\xi^{j-m-p-2}$，超出 $\rho$ 最低项所需的相对 $z$ 次数最多为
$3(2k+d-i)<p+1$；$F_j$ 在提出其极后也是该窗。$F(X)$ 的首个不整槽是 $X^{2k}=z^{p+1}$。R1683.(1–6)、R1762 §4 的原 display
$\mathfrak f(\mathcal S(t))=t^{-p-1}+Z_{\rm disp}-Z_{\rm disp}^p$ 给 $\xi^{p+1}\widetilde f\equiv\bar c_H$ 在这些有限窗成立，故 $\bar F_j=\bar c_H\bar H_j$。$Z_{\rm disp}$ 是 display 的正则函数，并非第一节的实际 $Z_\Omega$。所以每个余项正为
$-\frac35\bar K_\diamond \bar c_H C_{3i}y_0^i\bar H_{3i}$。

令 $\ell=3k-i$。有 $j-m-p-2=-3\ell$。在对应的整短窗使用
$YX'(Y)/X=b_0^2FG$，从 $\rho\,\xi^{-3\ell}$ 的留数得
$$
 \bar H_{3i}=-[Y^{\ell-1}](f^5/h^2)S(b_0),\qquad f=F(X(Y)),\quad h=G(X(Y)).
$$
这与 R1786.(7) 同样由 $z^2dz$ 取槽，没有附加三倍。原水平式
$(\xi T/(A_1h))''=(\xi^2/A_1)(f^5/h^2)\mathscr DT$
给
$$
 \bar H_{3i}=-(3\ell)(3\ell+1)[Y^\ell]T/h
   =-(3\ell)(3\ell+1)[X^\ell]R F^{3\ell-1}G^{-3\ell-2}.             \tag{7}
$$
中式以特征零水平 $h$ 取导，随后约简；不是将 $A=A_1G$ 任意延伸至 $\ell$。末式用 $(T/h)(F/G)^{3\ell}(d\log Y/d\log X)$，且 $T=b_0^2R$。首个式子只取到 $2k+d-i-1$ 阶的单位因子，末式只取到 $2k+d-i$ 阶；故两处均在安全窗。保留 $i=k$ 的 $\ell=2k$ 项。

因为 $3\ell\equiv3/2-3i\pmod p$，
$(3\ell)(3\ell+1)C_{3i}=(15/4)c'_i,\ c'_i=\binom{1/2}{3i}$。
在同一安全窗以 $F^{3\ell-1}G^{-3\ell-2}$ 转换为 $F^{1/2}G^{-7/2}(G/F)^{3i}$。用 $R$ 的阶与 $Y^i$ 取到 $X^{3k}$ 得两括号的 $d<i\le k$ 总和
$$
 \frac94\bar K_\diamond\bar c_H [X^{3k}] R F^{1/2}G^{-7/2}
                          \sum_{i=d+1}^k c'_i (y_0Y)^i.                \tag{8}
$$
定义特征零代数 germ
$$
 \Psi(v)=\sum_{i\ge0}c'_i v^i=
       \tfrac13\sum_{j=0}^2(1+\zeta_3^j v^{1/3})^{1/2}.
$$
下面只用 $\Psi(v)-\Psi_{\le d}(v)$ 这个完整有低零的组合。因为它从 $i=d+1$ 起，取 (8) 的系数时从未把单独不整的 $F_{2k}$ 等先约化。

$3i$ 属 $(3k,p)$ 时 $c'_i\equiv0$。这覆蓋 $k<i<2k$。当 $i=2k+j,\ 0\le j\le d$，有 $3i=p+1+3j$，而 $1/2$ 的头两个 $p$ 进数字是 $3k,3k-1$。因此
$$
 c'_{2k+j}\equiv-\tfrac12\binom{1/2}{3j+1}
                 =-\frac{c_j}{4(3j+1)}.                              \tag{9}
$$
更高 $i$ 不到 (8) 的次数。又
$F^{1/2}G^{-7/2}Y^{2k}=X^{2k}W_0(G/F)^p$；
此尾只用余下单位级数到次数 $d$，故 $(G/F)^p\equiv1$。记
$$
 \mathcal P_d(R;y)=[X^{3k}] RF^{1/2}G^{-7/2}
                           (\Psi(yY)-\Psi_{\le d}(yY)).
$$
(9) 给 $\Psi$ 比 (8) 的有限和多出的整个槽为
$-y_0^{2k}([X^k]W_0R+4U_{y_0}(R)/3)/4
=-y_0^{2k}U_{y_0}(R)/3$，其中常项由原 $L_-(R)=0$ 消。于是 (8) 等于
$$
 \tfrac94\bar K_\diamond\bar c_H\mathcal P_d(R;y_0)
             +\tfrac34\bar K_\diamond\bar c_H y_0^{2k} U_{y_0}(R).     \tag{10}
$$

这里两次 $U$ 的标度须各自从原式支付。由 R1682.(4)
$\bar c_H=-A_1^{-2},\ y_0=-3A_1^6w_0,\ A_1\in\mathbf F_p^\times$。
$12k=2(p+1)$ 故 $y_0^{2k}=3^{2k}A_1^4 w_0^{2k}$。
因此 (10) 最后一项是
$-\bar K_\diamond C_{\rm high}w_0^{2k}U_{y_0}(R)$，
$C_{\rm high}=3^{2k+1}A_1^2/4$。另一方面 R1683.(7) 的**原第三项**
为 $+\bar K_\diamond C_{\rm high}w_0^{2k}
 \sum_{i=1}^k B_{3i}\bar L_{3i}y_0^i/(3i+1)$；
R1786.(7) 给 $B_{3i}\bar L_{3i}=-[y^i]\mathfrak A_R$，$L_{3k}=0$。
故此项也为 $-\bar K_\diamond C_{\rm high}w_0^{2k} U_{y_0}(R)$。实际总式是
$$
 \boxed{G_\star(S)=G_{\le d}+
       \tfrac94\bar K_\diamond\bar c_H\mathcal P_d(R;y_0)
       -2\bar K_\diamond C_{\rm high}w_0^{2k}U_{y_0}(R).}             \tag{11}
$$
这保留了 critical 矩、两个原整有极括号与完整 upper 的归一。

## 4　共同下一位在该带上的实际约束

用 R1673.(16–21)、1682.(5)，对 (5) 的测试，若原非零共同首根有共同下一位，就必须
$$
 -\bar K_\diamond\{\overline{\tau(\mathscr D\widetilde T)/p}
  -\mathcal B_\star(T)+\mathcal A_\star(Z_{\Omega^\sharp})(y_0)\}
 +G_{\le d}+\tfrac94\bar K_\diamond\bar c_H\mathcal P_d(R;y_0)
   =2\bar K_\diamond C_{\rm high}w_0^{2k} U_{y_0}(R).                 \tag{12}
$$
无导数条件的一般输入仍须加同一 $\delta D$，$\delta\in\mathbf F_p$。采用字面盘的 $u_\ell w_0D$ 按 R1682 同步，(5) 上两者都为零。(4) 的两余系数、固定 $Z(1)$、$\tau/p$ 的完整 Hecke 首位、以及 (6) 不可分别拟合。改固定参考 $\widetilde T+p\widetilde U$ 使 $\tau/p$ 增 $C^0(\mathscr DU)$、$Z$ 减 $\mathscr K(U)$；这和 (3) 的动作是两个不同的变化。特别 (12) 右系数为单位，(5) 可使右端非零，左端对这个原指定输入是否恰补偿它仍待证明。此次付清的是将真实全局 $Z$ 的内部读数压到至多两个末槽，以及原高带整数回返精确加倍；没有把这两件事单独当成原 whole 障碍非零。