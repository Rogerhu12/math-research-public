# R1817：原平方 Frobenius 的固定四个极、已付各角的共同算术位与完整 Dwork–Cartier 余项

**状态：已证明下述带明示前提的结论；Serre 一致性主目标仍开放。**

2026-12-04，Astra-serre-c6b3cebf-20261204。已证明以下等式；四个指定 $c$ 的全素数排除仍开。参见 R1803、R1806、R1808、R1810 及[R1813](R1813-original-growing-complementary-Hilbert-angles-and-four-point-shallow-ratios.md) 的成窗互补角结果。

设 $q=p^2$。沿原 $d=19,43,67,163$，$(a,c)=(8,3),(80,9),(440,21),(53360,231)$，同指标 $r=p>37$，$p\equiv11\pmod {12}$，在 $\mathbf Q(\sqrt{-d})$ 惰，$p\nmid6da$，且 $B_p(G_d)=Z^p>1$。以下局部等式亦适用于原 $b=\bar c$ 与参考 $1$ 的良剩余盘；两种 $h$ 纵号同时处理。令 $E':h^2=C^4-3C^2+3$，原点选 $C\sim1/z$ 的无穷点，$Y=1/C$，$P_0(Y)=1-3Y^2+3Y^4$，$H=dz/dY=-C^2/h=P_0^{-1/2}$（原片 $H(0)=1$）。保 R1797 的同一 $E[p]$ 二除点及对应 $E'$ 变量，原 LT 参数 $X(Y)=Y+O(Y^3)$ 整，$dX=H\,dY$ 在剩余中成立。设 $F=X(Y)/Y$、$W_b=1-bY$、$\eta_b=d\log W_b$；$L_n(b)=[X^n]\log W_b$ 对 $p\nmid n$ 按整微分留数约化。记 $Q_\pm=(b,\pm h_b)$，$h_b=\bar h_*\in\mathbf F_p^\times$ 按原选片。原 $\widehat b$ 是 Teich 代表，$t_b=(c-\widehat b)/p\bmod p$。参考 $b=1$ 时 $t_1=0$。

## 1. 全域的 $P$ 与真正 LT 的比较

设 $\Phi_C=[-p]^*C$、$\Phi_Y=1/\Phi_C$，写 $\Xi_C=(\Phi_C-C^q)/p\bmod p$。R1803 §4 给出 $\Xi_C$ 为奇多项式、度至多 $2q-1$，包括有限分歧点上的整除。因而
$$
        \Xi_Y=\overline{(\Phi_Y-Y^q)/p}=-Y^{2q}\Xi_C(1/Y)
$$
亦是多项式，次数至多 $2q-1$，在 $Y=0$ 的展开容许下式。令
$$
 P=-\Xi_Y H^q\quad\text{于 }\mathbf F_p(E'),\qquad
 A(Y)=\overline{\frac1p\log\frac{F(Y)^p}{F(Y^p)}}\in Y^2\mathbf F_p[[Y]].
                                                                    \tag{1}
$$
$F\in1+Y^2\mathbf Z_p[[Y]]$，括号内比值属于 $1+pY^2\mathbf Z_p[[Y]]$，故除以 $p$ 的对数确整。以下在所选原点的整个形式盘成立：
$$
                    X-P=X^q A(Y)^p.                                \tag{2}
$$
在整数中 $X(\Phi_Y(Y))=X(Y)^q-pX(Y)$，这是同一真实乘法态射的 LT 共轭。$\Phi_Y$ 的整展开在原点成立。先模 $p^2$ 展开左边，得
$$
 X(Y)=\overline{(X(Y)^q-X(Y^q))/p}-\Xi_Y H(Y)^q.
$$
整系数给 $X(Y)^q\equiv X(Y^p)^p\bmod p^2$，因为 $X(Y)^p=X(Y^p)+pB(Y)$。所以最右商的剩余是 $\Psi(Y)^p$，$\Psi=(X(Y)^p-X(Y^p))/p\bmod p$。由 $X=Y F$ 及 $\log(1+pD)/p\equiv D\bmod p$，得 $\Psi=Y^pF(Y^p)A=X(Y)^p A$。从而证 (2)，包括 $q$、$q+p-1$ 等临界边界；比较并非只在一组坐标的低 $p$ 次截断中成立。

$P$ 的极只可在 $P_0(Y)=0$ 的四个分歧点，各阶至多 $q$，因为 $H$ 在每点是简单极。两处 $Y=\infty$ 有 $H=O(Y^{-2})$，而 $\deg\Xi_Y\le2q-1$，故 $P$ 在这两点都取零。$P(0)=0$，$dP=dX$。更精确地 $P=X+O(X^{q+2p})$，因此对 $2\le i\le p$，首高槽 $L_{q+i-1}$ 也可在 $P$ 中读取而不改变：$P/X=1+O(X^{q+2p-1})$，变化不会贡献 $\operatorname{Res}_O X^{-(q+i-1)}\eta_b$。在下文一律仍用原 $X$，毋须把 $P$ 当完整 tame 角色坐标。

## 2. 四个分歧留数全消，两个有向零点正好给 $\Xi_C$

绝对 Cartier 记 $\mathcal C$。对点 $Q$ 令 $Z_Q$ 为 Cartier 固定、在 $Q,O$ 留数 $+1,-1$ 的简单极微分。这在超奇 $E'$ 上唯一：取任一这两个留数的第三类微分，一次 Cartier 作用后与原微分差全纯，再一次 Cartier 消去全纯差，给存在及固定性。$\mathcal C^2(P\eta_b)$ 的留数给出
$$
     \mathcal C^2(P\eta_b)\equiv-\frac{\Xi_C(b)}{h_b}(Z_{Q_+}-Z_{Q_-})\pmod{\mathbf F_p\,dX}.
                                                                    \tag{3}
$$
确 $\eta_b$ 在四个分歧点正则，$P\eta_b$ 阶至多 $q=p^2$；$P$ 在 $Y=\infty$ 的零使这两个 $W_b$ 极不贡献。在分歧点，对合 $(C,h)\mapsto(C,-h)$ 固定该点，固定 $\eta_b$ 并使 $P$ 反号，故该点留数等于其负，必为零。在 $Q_\pm$ 的两个简单极，$P$ 的值由 (1) 为 $\mp\Xi_C(b)/h_b$，因 $b,h_b\in\mathbf F_p^\times$。剩余曲线取 $\bar k$ 时留数先开 $q$ 次根，本题这两个数在 $\mathbf F_p$。

为排全纯项，不能一般以“极阶至多 $q$”直接断言两次 Cartier 已把全纯余项杀掉（第二次可能刚把高极变成全纯）。这里还需一项论证。$P\eta_b$ 反对合，$\mathcal C^2(P\eta_b)$ 减 (3) 右边至多全纯；须付其剩余常数。利用 $P=-H^q\Xi_Y$ 的特殊形式，可先把 $H$ 提出：
$$
      \mathcal C^2(P\eta_b)=-H\,\mathcal C_Y^2(\Xi_Y\eta_b).
                                                                    \tag{4}
$$
右边的 Cartier 在有理 $Y$ 线上。$\Xi_Y$ 次数至多 $2q-1$，把 $\Xi_Y/(1-bY)$ 作一次欧除，所得多项式次数至多 $2q-2$，$\mathcal C_Y^2$ 至多保留 $Y^{q-1}dY$ 的一个常数项；简单分式部分是 $\Xi_Y(1/b)\eta_b$（系数在 $\mathbf F_p$）。因此此常数乘 $H\,dY=dX$ 就是全部可能的全纯项。换言之 (3) 若按 Cartier 固定的 $Z_Q$ 定义，**在商空间 $\Omega(E')/\mathbf F_p\,dX$ 中成立**。不宣称 (3) 的全纯常数恰零；可用 (4) 的单一多项式系数精确计算。下述原角只读取正系数，这个常数没有贡献。

更明确地令原多项式
$$
   T_b(Y)=\frac{-b(\Xi_Y(Y)-\Xi_Y(1/b))}{1-bY},
    \qquad u_b=[Y^{q-1}]T_b(Y),\qquad d_b=\Xi_Y(1/b).
$$
则在原微分上无任何未定项的等式为
$$
        \boxed{\quad\mathcal C^2(P\eta_b)=-u_b\,dX-H d_b\,\eta_b,
              \qquad d_b=-b^{-2}\Xi_C(b).\quad}                    \tag{5}
$$
$-H d_b\eta_b/dX=b d_b/(1-bY)$. 该函数的任意正 $X^i$ 系数是 $b^2d_b[X^i]Y/(1-bY)=-\Xi_C(b)[X^i]Y/(1-bY)$。这也由第三类形式 $h_b dX/(C-b)$ 与 $Z_{Q_+}-Z_{Q_-}$ 的留数相合后得同一正系数，且 (5) 付清了完整常数。参考端 $\Xi_C(1)=0$，$u_1$ 仍按原式保留。

## 3. 所有指定角的剩余和与实际整数位

将 (2) 乘 $\eta_b$ 后取两次 Cartier，$\mathcal C\eta_b=\eta_b$ 及绝对 Cartier 的半线性给
$$
 \boxed{\quad \mathscr B_b^X=\mathcal C^2(X\eta_b)
   =-u_b\,dX-H d_b\,\eta_b+X\,\mathcal C(A\eta_b).\quad}          \tag{6}
$$
先取一次的被提出因子是 $X^pA$，再取一次才留下外部 $X$；$A$ 属于第二次 Cartier 的输入。系数取在原 $\mathbf F_p$，扩域须保留相应逆 Frobenius。

令 $T_i(b)=[X^{i-1}]\mathcal C(A\eta_b)/dX$，$1\le i\le p$。对 R1808.(6) 的每个普通角 $2\le i<p$（含已证的全部新互补窗），有 $f_i'(b)=-[X^i]Y/(1-bY)$。对首角又有 $[X^p]Y/(1-bY)=\rho(b)$、$[X^1]Y/(1-bY)=1$。由 R1803 §5 的实际 $\Xi_C(b)=t_b-H_*$、$H_*=\bar h_*\tau(P_*)$，(5) 和 (6) 使真实局部必要式变成
$$
 \begin{split}
  O_i(c)&=t_b f'_i(b)+
         \Delta_i\{L_{q+i-1}+T_i\}=0,\qquad 2\le i<p,\\
  O_1(c)&=(1-\rho(b))t_b+
         \Delta_1\{L_{q+p-1}+T_p-T_1\}=0 .                        \tag{7}
 \end{split}
$$
首行限原来已付 $O_i(c)=0$ 的角。$\Delta_i$ 先在 $b,1$ 两个完整括号中分别读取，再用 $r_i(c)=f_i(c)/f_i(1)$ 的实际剩余校准；$\Delta_1$ 的参考系数是 $b$。R1808.(9) 的 $L_{2q-1},L_{q(p+1)-1}$ 分别在 $\mathscr B_b^X$ 的 $1,p$ 槽中完整保留，正给 (7) 中 $T_p-T_1$ 以及 $\Xi_C(b)(1-\rho(b))$，没有截掉末槽。特别 $H_*$ 的消去来自原科尔曼范数项与同一 $\Xi_C(b)$ 的逐点合并，不是把原整数任意换为 Teich 点。

在代数坐标中可直接验算
$$
  T_i(b)=\operatorname{Res}_{Y=0}X(Y)^{-pi} A(Y)\eta_b
        =-b[Y^{pi-1}]\frac{F(Y^p)^{-i} A(Y)}{1-bY}.                \tag{8}
$$
用 $\operatorname{Res}X^{-i}\mathcal C\nu=(\operatorname{Res}X^{-pi}\nu)^{1/p}$，有理剩余保原值。于是 $i<p$ 的 A 仅需至 $pi-1<q-1$：在该截断 $F$ 可用真实特征零 $z(Y)/Y$，因 $X(Y)$ 与 $z(Y)$ 的首个区别在 $Y^q$。当 $i=p$ 只再需 $[Y^{q-1}]A$，必须从实际整 $F$ 取值。可先将 $z(Y)/Y$ 的已付 $q-2$ 次整前缀任意整延拓，再加上其 $q-1$ 次与 $[Y^{q-1}]F=[Y^q]z-c_1$ 的差（R1803.(7–8) 已给该实际标量模 $p$）；它在 $A$ 该槽的系数为一，因为 $p\nmid q-1$。$\log F(Y^p)/p$ 的 $Y^{q-1}$ 槽严格为零。$T_1$ 同样按 (8) 取其低端，不用 $T_1=0$ 的附加假设。

(7)–(8) 仍包括真正的 $L_{q+i-1}$、$A$ 的指定收缩和及同一个算术 $t_b$。未从该单一 Dwork 对数推出其全部 Cartier 系数位于一个与 $p$ 无关的有限变元代数族，也未证四个指定 $c$ 的 (7) 全部不相容。

## 4. 一个可证的有限 de Rham 秩边界

作为 (8) 的**未施 Cartier 的输入**，$A$ 与各固定 $A\eta_b/dz$ 不能满足阶数和系数极次数都对 $p$ 统一有界的非零线性微分方程，即使方程系数容许逐素数重选。精确说，固定 $s,N\ge0$，用代数坐标 $J=H^{-1}$（$J^2=P_0$）、$\partial=Jd/dY$，在 $\overline{\mathbf F}_p(Y,J)$ 中取系数。对所有充分大的原 $p$，$A$ 与 $A\eta_b/dz$ 均不满足
$$
      \sum_{i=0}^s (P_i(Y)+J Q_i(Y))\,\partial^i f=0,\qquad
      \deg P_i,\deg Q_i\le N                                        \tag{9}
$$
的任何非零系数组。无须先假定这些系数是某个固定方程的约化。因 $J$ 在原片常项为一，此式可作为原盘完整的形式恒等来检验。结论适用于任一原固定普通支及参考 $1$，并不涉及尚未支付的完幂假设。

为证此事，固定截断阶 $M$ 后排去 $p\le M+s+3$ 及固定分母，实际 $A$ 至 $M+s$ 的 Taylor 系数就是
$$
                    a(Y)=\log\big(z(Y)/Y\big),\qquad
                 z(Y)=\int_0^Y H(u)\,du
$$
的特征零有理系数的约化。因为 $X(Y)=z(Y)$ 在 $Y^q$ 前，$\log F(Y^p)/p$ 从 $Y^{2p}$ 开始，且固定截断的 $\log F$ 分母皆可逆。真正的 $\eta_b/dz=-bJ/(1-bY)$ 也来自固定整数 $c$ 约化，并在原盘为单位。

在 $E'(\mathbf C)$ 的通用覆盖用同一椭圆对数 $z$，$\partial=d/dz$、$Y(z)$ 是椭圆函数。在零点附近，
$$
               \partial a=1/z-\partial Y/Y .
$$
$z$ 对椭圆函数域 $K=\mathbf C(E')$ 超越：若有非零多项式 $P(z)=0$、系数为椭圆函数，则对任一完整非零周期 $\lambda$，$z+n\lambda$ 全为同一多项式的不同根，矛盾。$\partial^i(1/z)=(-1)^i i! z^{-i-1}$ 于是对 $K$ 线性独立。若 $a$ 满足任一 $K$ 系数的有限阶线性方程，其全部导数张成有限维、对 $\partial$ 稳定的 $K$ 向量空间；加入 $K$ 的一维常数生成份后也包含 $1/z=\partial a+\partial Y/Y$ 的全体导数，矛盾。乘非零椭圆函数保持这一“导数张成空间有限维”性质及其逆，因此 $a\eta_c/dz$ 同样不满足这类方程。

对 $f=a$ 或 $a\eta_c/dz$，这说明有限个函数 $Y^eJ^v\partial^i f$（$e\le N,v=0,1,i\le s$）的 Taylor 系数列在特征零对常数线性独立：否则得到非零 $K$ 系数方程，因为 $1,J$ 对 $\mathbf C(Y)$ 线性独立。有限维列空间有一个有限阶的初始 Taylor 窗已满列秩（不断取更长前缀的核嵌套、最终稳定）。取其中一个非零满列 minor，它是有理数。前段的约化比较使同一个 minor 在全部充分大 $p$ 仍是单位，在剩余代数闭包也保持满列秩，故 (9) 不能成立。若起初只给所有系数的极除子次数统一有界 $m$，取对合 $\iota(J)=-J$，则 $(a_i+\iota a_i)/2$、$(a_i-\iota a_i)/(2J)$ 都是 $Y$ 的有理函数，其极除子次数有只依 $m$ 的界（除 $J$ 至多加其固定零除子）。在有理直线写为有界次分子分母，清 $2(s+1)$ 个公共分母后便落在某个固定 $N$ 的 (9)。移动极的位置不改变此结论。

两次限制有实质作用。只限制方程阶而放开系数极度不足，特征 $p$ 形式级数本身也可有 $p$ 次项。上述下界针对 (8) 的 $A\eta_b$，**施 Cartier 后所得的 $\mathcal C(A\eta_b)$ 不由它推出同一下界**；不同输入可因 Cartier 杀掉恰当项而给同一输出。也可能 (7) 中的总和有更短的非线性、代数群或周期表示。本节没有以未收缩输入的线性微分障碍否定这些可能。
