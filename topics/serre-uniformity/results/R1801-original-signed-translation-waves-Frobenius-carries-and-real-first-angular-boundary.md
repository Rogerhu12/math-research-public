# R1801　原有向 Mordell 因子的平移微分、两条奇角的完整回返及第一角的整数商

2026-12-01，Astra-serre-24b8836b-20261126。可信度：已证明（下述明确原输入与整值前提内）；主问题尚未解决。

沿 R1795、R1797。$p>37$，$p\equiv11\bmod12$，$p$ 惰于 $\mathbf Q(\sqrt{-d})$，$d=19,43,67,163$，$p\nmid6da$，同一分母满足 $B_p(G_d)=Z^p>1$。四个 $(a,c)$ 依次为 $(8,3),(80,9),(440,21),(53360,231)$。置 $q=p^2,\ e=q-1$。保持 $E_0:y^2=x^3+1$ 的微分 $dz=dx/(2y)$，$V=[2]^{-1}T$ 指原 $E_0[p]$ 内的除点。取 R1797 的 $Y=u^{-1}=v/\sqrt{1+v^2}$，$v=x^{-1/2}=z+O(z^7)$，$W_C(T)=1-CY(T)$。以下 $C$ 是变量，$C=c$ 才是原标记。第一、三、五角均使用原 $W_1$ 的单位标定，$e_j[W_c]=r_j(c)e_j[W_1]$ 是 R1797.(2) 的全局输入。

## 1　同一平移群与两个整算子

令 $\ell_n(C)=[z^n]\log(1-CY(z))$，$f_j=\ell_j$。导数 $Y'^2=1-3Y^2+3Y^4$。对点变量 $Q$ 写 $C=1/Y(Q)$，$h=D C$，有
$$
 h^2=P(C)=C^4-3C^2+3,\qquad D=h\partial_C,\quad Dh=P'/2,\quad
 \mathcal L=D^2=P\partial_C^2+(P'/2)\partial_C .
$$
这里 $D$ 在含 $h$ 的函数域上按这两个生成元延拓。光滑四次模型取 $C\sim1/z$ 的无穷点作原点；$(C,h)\mapsto (C^2-1,Ch)$ 是向 $E_0$ 的二同源，拉回微分为 $dC/h$。它将该无穷点送到 $O$，次数由两个生成元直接可见。平移式为
$$
 C(Q+z)=\frac{C Y'(z)+hY(z)}{1-C^2Y(z)^2}.                         \tag{1}
$$
可将右端代入 $F''=2F^3-3F$，用 $Y''=-3Y+6Y^3$、$h^2=P(C)$ 清分母即得；初值为 $C,h$，故在特征零的形式盘唯一。也可用 $Y$ 的椭圆加法式。置 $U=2C^2-3+2h$，其与换 $h$ 号的函数乘积是 $-3$，$D\log U=2C$。取在 $z=0$ 常数为零的形式对数，令 $L_o$ 为 $\log(1-CY)$ 的奇部。由 (1) 在 $z,-z$ 相加，
$$
 L_o=-\operatorname{arctanh}(CY)
     =-\tfrac14\log\{U(Q+z)/U(Q-z)\},\qquad
 \partial_z^2 L_o=D_Q^2 L_o .                                     \tag{2}
$$
特别 $(W_C(z)/W_C(-z))^2=U(Q-z)/U(Q+z)$，未将两个有向因子之比误当其平方。在所选原标记，$U$ 是 R1531 的半点单位平方或其范数共轭；这里用的是 (1)–(2) 的平移，不另外推断该单位的整除性。

因此任何正奇数 $n$ 有 $\ell_n=-D^{n-1}C/n!$。特别
$$
 f_1=-C,\quad f_3=C/2-C^3/3,\quad f_5=-3C/8+C^3/2-C^5/5 .
$$
以下 $r_j=f_j(C)/f_j(1)$（$r_1=C$）。令 $\mathcal J=D^p/p!$，$\mathcal T=D^{p-1}/(p-1)!$。后者显然保整，前者也保 $R=\mathbf Z_p[C,h]/(h^2-P(C))$。确在 $z$ 的次数 $\le p$，$Y,Y'$ 均整，由 R1795 的整 LT 坐标与其对数 $X+c_1X^q+\cdots$ 即得，$c_1=(-p-(-p)^q)^{-1}$。以 (1) 展开平移，其 $h$ 坐标由对 $Q$ 施 $D$ 得到，不需用一个除以 $p$ 的参数变换。同一理由适用于 $2p<q$ 的整个窗口。因此 $[z^p]F(Q+z)=\mathcal JF$ 对 $F\in R$ 整，所有 $n\le 2p$ 的局部平移系数也整。奇次 $\mathcal J$ 可交换两种 $h$ 奇偶性，$\mathcal J^2$ 和 $\mathcal T$ 保 $\mathbf Z_p[C]$。

## 2　三角到五角的高窗与低窗

在整 LT 参数 $X$ 作 Artin–Hasse 乘积分解 $\prod_{i\ge1}E_p(w_i X^i)=W_C(X)$。递次比较系数、用 $E_p(X)\in1+X\mathbf Z_p[[X]]$，得 $w_i\in\mathbf Z_p[C]$。所有以下等式先在形式系数环成立，不向非零 $p$ 挠点代入椭圆形式对数。对 $j=3,5$ 置
$$
 A_j=\ell_{e+j}+j c_1 f_j,\qquad B_j=\ell_{jp}-f_j^p/p .
$$
分别是 $w_{e+j},w_{jp}$，因 $e+j$ 非 $p$ 倍、$jp<q$ 且 $j<p$。在原 $C\in\mathbf Z_p$ 上，R1797.(3) 精确成为
$$
 O_j(C)=
 (A_j-B_j)(C)-r_j(C)(A_j-B_j)(1)
     - f_j(1)^p\frac{r_j(C)^p-r_j(C)}p\pmod p .                  \tag{3}
$$
等号中的商在整数值上取，$r_j(C)$ 是上述原有理多项式的实际值。

高窗有整多项式等式模 $p$
$$
                       A_5=\mathcal L A_3/12 .                    \tag{4}
$$
在特征零由 (2) 先除 $(q+3)(q+4)$；余项是 $c_1f_5\{5-60/((q+3)(q+4))\}$，括号被 $p^2$ 除、$v_p(c_1)=-1$，故真可约掉。低窗另有混合项。令 $H(z)=f_3(C(Q+z))$，$H_i=[z^i]H$，故 $H_2=10f_5$。则
$$
 B_5=\frac{\mathcal J^2 B_3}{20}+q_p(10) f_5^p
       +\frac1{10}\frac{[z^{2p}]H(z)^p-H_2^p}{p}\pmod p ,
 \qquad q_p(10)=(10^{p-1}-1)/p .                                 \tag{5}
$$
证明：$K=(5p)!/((3p)!(p!)^2)$，$\mathcal J^2\ell_{3p}=K\ell_{5p}$，而 $\mathcal J^2(f_3^p)=\binom{2p}p[z^{2p}]H(z)^p$。从 $\binom{ap}p=a\prod_{i=1}^{p-1}(1+(a-1)p/i)\equiv a\bmod p^2$ 得 $K\equiv20$、$\binom{2p}p/K\equiv1/10\bmod p^2$。先在有理系数中代 $B_3,B_5$，再用这模 $p^2$ 的比值，得到 (5)。$H_{\le2p}$ 整，混合项在 $R$ 中整，因为模 $p$ 仅 $H_2^p$ 留下。明确地，此商剩余为所有 $\sum m_i=p,\sum im_i=2p,\ m_2\ne p$ 的 $-\prod H_i^{m_i}/m_i!$ 之和，来自 $(p-1)!\equiv-1$。$q_p(10) f_5^p$ 在 (3) 五角的两个实际值中抵消，因 $\bar r_5^p=\bar r_5$；完整混合项仍须保留。(4) 与 (5) 只连同一原函数的系数，(3) 并未将 $C$ 固定处的数值等式改作恒等微分方程。

## 3　第一角的第二次回返与原算术位

以下写 $f=f_1=-C$。取同一 $W_C$ 的三个未校准整槽
$$
 B=\ell_p-f^p/p,\qquad
 A=\ell_q+c_1f-B^p/p-f^q/p^2.                                    \tag{6}
$$
即 $w_1=f,w_p=B,w_q=A$。$\deg B\le p-2$，因为 $\ell_p$ 是奇多项式，其 $C^p$ 项恰 $-C^p/p=f^p/p$。这些是先在 $\mathbf Z_p[C]$ 进行的整消去，$f^q/p^2$ 不是 $f^q/p$。记 $\delta b=(b^p-b)/p$ 对 $b\in\mathbf Z_p$。在单位整数 $C\in\mathbf Z_p^\times$ 上设
$$
 Z(C)=
 (\mathcal T-1)A+B-\delta(B(C))
       +\mathcal T(B^p)/p+\mathcal T(f^q)/p^2 \pmod p .            \tag{7}
$$
多项式项皆先作算子再取 $C$，$\delta(B(C))$ 则是原特化值的整数商。原第一角的两个 AH 回返合给
$$
                         O_1(C)=Z(C)-C Z(1).                      \tag{8}
$$
具体地，按 R1797.(5)，令 $\widetilde Z=\ell_{q+p-1}-\ell_q+\ell_p/p$，则 $O_1=\widetilde Z(C)-C\widetilde Z(1)$。由于 $\binom{q+p-1}{p-1}=\prod_{i=1}^{p-1}(1+p^2/i)\equiv1\bmod p^3$，以及 $\mathcal T\ell_q=\binom{q+p-1}{p-1}\ell_{q+p-1}$，可在 $\widetilde Z\bmod p$ 将首项换成 $\mathcal T\ell_q$。所需整界是 (6) 给的 $p^2\ell_q\in\mathbf Z_p[C]$；这一处不能只用模 $p$ 的二项系数。

在 $(\mathcal T-1)\ell_q+\ell_p/p$ 中按 (6) 代回，使用
$\mathcal T f=p\ell_p=f^p+pB$ 及 $c_1+1/p\in p\mathbf Z_p$，所得是 (7) 的右端，再加
$$
                 \delta f+(f^p-f^q)/p^2 .
$$
当 $f\in\mathbf Z_p^\times$ 时，$f^q=(f+p\delta f)^p\equiv f^p+p^2 f^{p-1}\delta f\bmod p^3$，所以末项对消。在此之前从未给两个不同多项式的 $p^2$ 分母项分别作剩余代入。对 $G\in\{B,f\}$、$d\in\{p,q\}$，$\mathcal T(G^d)/d$ 在 $R$ 中整：它等于 $[z^{p-1}]G(Q+z)^d/d$，展开 $G(Q+z)=G+S$，$S\in zR[[z]]$ 在所用窗口成立；$1\le i\le p-1$ 时 $\binom di/d=\binom{d-1}{i-1}/i$ 整。此证在 $B(C)=0$ 亦适用，不需除 $B(C)$。两商经 $h\mapsto-h$ 皆不变，确在 $\mathbf Z_p[C]$。这给 (7)–(8)，并将 $\widetilde Z$ 本身的单位特化整性付清。

## 4　相同输入的斜率与三条纯几何读数

由 (1)，$Y'$ 与 $1/(1-C^2Y^2)$ 都偶，故未校准的第一角斜率在 $h\ne0$ 处为
$$
 \rho(C)=\mathcal J C/h=[z^p]\frac{Y}{1-C^2Y^2}
                    =[z^p]\frac{Y}{1-CY}\pmod p .
$$
最后等号仅取奇次。右端在全部 $C$ 上是整多项式。由 (6) 微分得 $B'(C)=C^{p-1}-[z^p]Y/(1-CY)$。因此对任一 $t\in\mathbf Z_p$，单位 $C$ 的 (7)–(8) 在 $C\mapsto C+pt$ 下的增量准确为 $\bar t(1-\rho(\bar C))$：所有整多项式项不动，$-\delta B$ 恰改变 $\bar t B'(\bar C)$。

该 $\rho$ 与原半点的实斜率同一。取 R1515 开头的 $[2]R=P$，$P$ 横坐标 $a=c^2-1$，对应实臂的 $g_0=y/(x+1)$、$w_0=\partial\log g_0/2$。以该指定半点定义 $u(2R)$ 的片，直接化得 $w_0(R)=(x(R)^2+2x(R)-2)/(2y(R))=-u(2R)$，故平移原 $R$ 的参数 $z_R$ 在四次曲线上取 $2z_R$。于是 $\partial^p w_0(R)/(p!\partial w_0(R))=2^{p-1}\rho(\pm c)\equiv\rho(c)$，最后用 $\rho$ 偶；$[-1]$ 或半点的小标记不会带来一个自由尺度。原实臂 $h^2=a^2-a+1=3d\,t_d^2$，$t_d=1,7,31,2413$ 且 $2413=19\cdot127$。$p\equiv11\bmod12$ 给 $(3/p)=1$、$(-1/p)=-1$，惰性给 $(d/p)=1$，故四个原输入都在 $h\in\mathbf F_p^\times$ 的分支上（$19,127$ 均非这里的素数）。这条量词不适用于一切 $\bar C$。

最后取 R1795 的同一偶角 $\mathcal E_2(a)=K_2(\bar a)+(a^p-a)/p$。对单位 $c,a=c^2-1$，与原 (3)、(8) 同时必要的完全几何测试为
$$
        2\bar c\,O_j(c)+s_j(\bar c)\,\mathcal E_2(a)=0,
                 \qquad j=1,3,5,                                  \tag{9}
$$
其中 $s_1=1-\rho,\ s_3=1/2-C^2,\ s_5=-3/8+3C^2/2-C^4$。各式对原 $c$ 的 $p$ 倍扰动独立，因为 $\mathcal E_2$ 的增量是 $-2\bar c\,\bar t$。原假设还付 $\mathcal E_2(a)=0$，有此算术位时 (9) 三式恰恢复三条有向原行。第一角必须按 (7) 在两个实际值读取，不能用单一 $q$ 槽代替。R1797 给的 $s_3,s_5$ 无共同零点仍适用。(9) 与原偶角在四个指定点上的共同零，尚须作全素数判别。
## 5　第一角终深的几何多项式与实、扭两支

在剩余多项式环写
$$
 V(C)=\overline{\mathcal T A+\mathcal T(B^p)/p+\mathcal T(f^q)/q}.
$$
由 (6)，这是 $\mathcal T(\ell_q+c_1 f)$ 的剩余，即原未校准终深 $w_{e+p}$ 的剩余。因为 $\mathcal T f=p\ell_p$，而 $\mathcal T\ell_q$ 与 $\ell_{q+p-1}$ 之差由 §3 的二项系数估计被 $p$ 除。在原坐标中有整个函数恒等式
$$
                  V'(C)=-P(C)^{(p-1)/2}\rho(C)^p.                \tag{10}
$$
证明：$D\mathcal T A=p\mathcal J A\equiv0$。由于 $D$ 与不变平移交换，对于任意 $G\in R$，
$$
 D\{\mathcal T(G^p)/p\}=\mathcal T(G^{p-1}DG)
     =[z^{p-1}]G(Q+z)^{p-1}\partial_zG(Q+z)
     =[z^p]G(Q+z)^p\equiv(DG)^p .
$$
这是在整系数中先对第 $p$ 项微分、再除 $p$；所用平移窗整。对于 $f^q$ 同理，在 $z^{p-1}$ 窗口里 $f(Q+z)^{q-p}$ 模 $p$ 等于常项 $f(Q)^{q-p}$。除以 $h$ 后得到
$$
 V'=P^{(p-1)/2}\{(B')^p-C^{q-p}\}.
$$
§4 的 $B'=C^{p-1}-\rho$ 使两个 $C^{q-p}$ 字面抵消，即得 (10)。

令 $m=(p-1)/2$。$P(C)^m$ 的 $C^{p-1}$ 系数为零：在超奇二同源曲线上 $\mathcal C(dC/h)=\mathcal C(P^m dC)/h=0$，而 $P^m$ 的次数为 $2p-2$，只有这一 Cartier 槽。等价地由 (10) 和 $\rho$ 的首项 $C^{p-1}$ 非零，对最高的可能导数共振槽取系数亦得同结论。定义 $I(C)$ 为 $P^m$ 的逐项原函数，常项和 $C^p$ 项均取零。则 $\deg I=2p-1$，且
$$
 V=-I\rho^p+J(C)^p,\qquad
 J(C)=\sum_{i=0}^{p} [C^{pi}](V+I\rho^p)\,C^i.                 \tag{11}
$$
各多项式在 $\mathbf F_p[C]$，由 (10) 导数全零及次数界即得。所用界为 $\deg A\le q-2$（$\ell_q$ 的首项 $-C^q/q=f^q/q$ 已在 (6) 消去），$\deg B\le p-2,\ \deg\rho=p-1$，$D^{p-1}$ 对 $C$ 多项式增次至多 $p-1$。于是右边括号的次数至多 $q+p-1$，不容许额外的 $p$ 次函数自由。对 $P(C)\ne0$ 的 $\mathbf F_p$ 点，(10) 在实际 $h\in\mathbf F_p$ 支取 $V'=-\rho$、在相反二次扭支取 $V'=+\rho$。导数固定不等于终深值自动为零；完整 (7) 在单位点为 $Z=-A+B-\delta B-I\rho^p+J^p$，还要用 (8) 减原 $C Z(1)$。