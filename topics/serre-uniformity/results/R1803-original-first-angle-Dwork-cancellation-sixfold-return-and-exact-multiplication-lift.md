# R1803　有向第一角的 Dwork 消去、六角原函数与实际乘法提升

**可信度：已证明（原文明确前提内）；指定四点的全素数排除与主问题尚未解决。**

2026-12-01，Astra-serre-24b8836b-20261126。

保持 R1795、R1797、R1801 的同素 $r=p$、固定四 $(d,c)$、原 $p$ 挠标记、$e=p^2-1,\ q=p^2,\ m=(p-1)/2$。$p>37,\ p\equiv11\bmod12$，原单位 $a=c^2-1$ 满足相同惰性及分母完幂假设。四次曲线与微分为
$$
 h^2=P(C)=C^4-3C^2+3,\qquad dz=dC/h .
$$
取 $Y=1/C$，原点是 $Y=z+O(z^3)$ 的无穷点。写 $P_0(Y)=1-3Y^2+3Y^4,\ H=P_0^{-1/2},\ z(Y)=\int_0^YH\,dY,\ F=z(Y)/Y$。同一 Lubin–Tate 整参量 $X$ 满足 $[-p]X=X^q-pX$，不变对数为 $\mathscr L(X)=X+c_1X^q+\cdots,\ c_1=(-p-(-p)^q)^{-1}$。设 $Y_X=Y(\mathscr L(X))$，$X(Y)$ 是其切向一反函数。所有 $q$、$p$ 的截断均为形式截断。原 R1490.(RC.5–6) 的 $Q_i=4^i\mathcal L^i C$ 给 $b_n=-2^nh_{1,n}$（奇 $n$）；$2^q\equiv2^p\bmod p^2$，$2^{q+p-1}\equiv2^p\bmod p$，故该旧第一角与 R1797.(5) 读取同一算术约束。以下消去第二次回返中的两个未知整槽，并把真实乘法提升的全部 $p$ 倍极槽校准到有限短表。

## 1　终深的相对 Cartier 读数

沿 R1801 令 $\rho(C)=[z^p]Y(z)/(1-CY(z))$，$V(C)=\overline{[X^{e+p}]\log(1-CY_X)}$。该系数本身是整的未校准 AH 槽，因为 $p\nmid e+p$。令 $I$ 为 $P^m$ 的规范奇多项式原函数，常项及 $C^p$ 项取零。原超奇二同源付 $[C^{p-1}]P^m=0$。R1801.(10–11) 给
$$
             V=-I\rho^p+J^p.                                       \tag{1}
$$
由于 $I$ 无 $p$ 倍次幂，$J^p$ 恰由 $V$ 自身的 $C^{pi}$ 项组成。置 $\psi_i=\overline{[Y^{pi}]X(Y)}$，$\psi(Y)=\sum_{i=1}^p\psi_iY^i$，则
$$
 J(C)=C[Y^p]\frac{\psi(Y)}{F(Y)(1-CY)},\qquad
 \rho(C)=[Y^{p-1}]\frac{H(Y)}{F(Y)(1-CY)}.                       \tag{2}
$$
其中 $1/F$ 实需的最高次数是 $p-1$。

证明：$N=e+p=q+p-1\equiv-1\bmod p$。先对 $X$ 微分，再除以 $N$，在 $C$ 的 $p$ 倍幂列选出
$$
 J(C)^p=C^p[X^{N-1}]\,\frac{Y_X^{p-1}Y_X'}{1-C^pY_X^p}.
$$
乘 $X$，相对 $X$ 作绝对 Cartier；外变量 $C^p$ 拉出成 $C$，输出所需 $X^p$ 槽（$N=p(p+1)-1$）。在 $Y$ 标架，
$\mathcal C(XY^{p-1}dY)=(\sum_{i\ge0}[Y^{pi}]X(Y)\,Y^i)dY$，常数为零，系数均在 $\mathbf F_p$。因此 $J=C[X^p]\psi(Y_X)Y_X'/(1-CY_X)$。改变量作留数时 $X^{-p-1}=Y^{-p-1}(Y/X)^{p+1}$，而 $(Y/X)^p=1+O(Y^{2p})$。$Y/X=1/F$ 在该短窗成立，即得第一式。第二式由 $[X^p]Y_X/(1-CY_X)$ 同一留数换元；$dX=H\,dY$ 到所需 $p-1$ 次，且 $\mathscr L=X$ 到此窗。

## 2　Teich 点的完整第一角，只余一个整对数前缀

对给定 $b\in\mathbf F_p^\times$ 取唯一 Teich 整数 $\widehat b$。若 $G(Y)=\sum G_nY^n$，记 $\Delta_LG=\sum_{0\le n\le L} G_n(\widehat b^{-n}-1)$。$F=z/Y$ 到 $q-2$ 次为 $p$ 整：整反函数 $X(Y)=Y+\cdots$ 与 $z(Y)$ 首次区别在 $q$ 次。以任意整级数延拓这个有限前缀，再取
$$
             \mathcal A_F(Y)=\log F(Y)-p^{-1}\log F(Y^p).
$$
所需的 $\mathcal A_F$ 系数在 $\mathbf Z_p$ 且不依延拓：$F^p/F(Y^p)=1+pD$，故 $\mathcal A_F=p^{-1}\log(1+pD)$。$F$ 的常项是一，不在 $p$ 挠点或 $Y=1$ 对这个无限级数取值。则
$$
 \boxed{\quad O_1(\widehat b)=V(b)-bV(1)
   -b\sum_{n=p}^{q-2}\overline{[Y^n]\mathcal A_F}\,(b^{-n}-1).\quad}      \tag{3}
$$

确设 $h_n=[z^n]\{\log(1-\widehat bY(z))-\widehat b\log(1-Y(z))\}$。Lagrange 取 $n=q,p$，因为 $\widehat b^{n-1}=1$，有 $n h_n=-\widehat b\Delta_{n-1}(F^{-n})$。对 $q$ 项最末 $q-1$ 次的权恰零，**先**舍此项才可只用 $F_{\le q-2}$。到这个窗，在模 $p^3$ 下有
$$
 F^{-q}=1-p\mathcal A_F(Y^p)-p^2\mathcal A_F(Y)
              +\tfrac12p^2\mathcal A_F(Y^p)^2 .
$$
这是先用 $\log F=\mathcal A_F(Y)+\mathcal A_F(Y^p)/p$（$Y^q$ 起的余项在窗外）再在整指数中展开；三次以上估值至少三。同样，到 $p-1$ 次有
$F^{-p}=1-p\mathcal A_F(Y)+p^2\mathcal A_F(Y)^2/2\bmod p^3$。
因 $\widehat b^{-pi}=\widehat b^{-i}$ 且 $p(p-1)\le q-2$，两个 $1/p$ 前缀与两个平方混合前缀分别恰抵；结果是
$$
 h_q-h_p/p\equiv\widehat b\,\Delta_{q-2}\mathcal A_F,\qquad
 h_p\equiv\widehat b\,\Delta_{p-1}\mathcal A_F\pmod p.
$$
这里第一式先在 $\mathbf Q_p$ 合并。R1797.(4–5) 给 $h_{e+p}+pc_1h_p=V(b)-bV(1)\bmod p$，$pc_1\equiv-1$。代回便是 (3)。因此 R1801 的未校准 $A$ 与 $\delta B$ 不再作为两个另外的算术输入；首素数幂处的混合项通过上述两个完整前缀相消，不能分删。对固定原 $c=\widehat b+p t$，R1801 的真实增量为 $t(1-\rho(b))$，必须加回。

## 3　返回原偶角的六角母级数

令 $F_6(T)=\sum_{i\ge0}\binom{-1/2}{i}T^i/(6i+1)$，$M=e/6$，这是 R1795 已付到 $M-1$ 次整的原级数。取
$$
 t(Y)=Y^6/(1-Y^2)^3,\quad T=t(Y^p),\quad
 \Theta(Y)=\sum_{r\ge1,\ p\nmid r}Y^{2r}/r .
$$
令 $\mathcal A_6=\log F_6(T)-p^{-1}\log F_6(T^p)$ 按所需整截断定义（此定义中变量为 $T$）。到 $q-2$ 次有真剩余等式
$$
 \mathcal A_F(Y)=\mathcal A_6(t(Y))
      +\frac{\Theta(Y)}2\frac{(1+T)^{-1/2}}{F_6(T)}.              \tag{4}
$$
确由 $v=Y/\sqrt{1-Y^2}$ 知 $F=(1-Y^2)^{-1/2}F_6(t(Y))$。首因子的 Dwork 对数是 $\Theta/2$。另因 $t(Y)^p/T=((1-Y^{2p})/(1-Y^2)^p)^3$，其对数是 $3p\Theta$。在 $[\log F_6(t(Y)^p)-\log F_6(T)]/p$ 内，$T$ 的阶是 $6p$，只需 $\lfloor(q-2)/(6p)\rfloor=\lfloor p/6\rfloor<p$ 次，系数整，在模 $p$ 精确给出 $3\Theta\,T F_6'(T)/F_6(T)$。用 $F_6+6TF_6'=(1+T)^{-1/2}$ 即得 (4)。第一项只需 $i\le M-1$，$t(1/b)=(b^2-1)^{-3}$，与原偶角使用同一个物理横坐标。式 (3) 的取值顺序是先在 $Y$ 截断，再在两个剩余值取差；即使 $b=1$ 或参考端出现，亦不把截断的有理代换当成可在极点代入的无限函数。

这两个截断的端项也有全有限写法。写 $x=b^{-2}$，$B(x)=H(Y)/(2F(Y))$，为 $x=Y^2$ 的级数，令 $\lambda(x)=\sum_{j=1}^{p-1}x^j/j$。在模 $p$ 中 (4) 的第二项为 $\lambda(Y^2) B(Y^{2p})$：用 $\Theta=\lambda(Y^2)/(1-Y^{2p})$ 及 $1+t(Y)=P_0(Y)/(1-Y^2)^3$。于是其 $p\le n\le q-2$ 前缀在 $Y=1/b$ 精确给
$$
 \lambda(x)\sum_{u=0}^{m-1} B_u x^u
   + B_m x^m\sum_{j=1}^{m-1} x^j/j - B_0\sum_{j=1}^m x^j/j .
$$
这是因为 $n=2k$ 时上限 $k=pm+m-1$、所删下端 $k\le m$；参考端取 $x=1$ 同式。对于第一项中 $t^i,\ i\ge1$，令 $s=3i$，$s-1=pv+w,\ 0\le w<p$，再记 $U_j^d(x)=\sum_{l=j}^d\binom lj x^l$（空和零）。其 $n\le q-2$ 前缀为
$$
 x\bigl[U_v^{m-1}(x)\,x^w(1-x)^{p-1-w}
         +\binom m v x^m U_w^{m-2}(x)\bigr] .                    \tag{5}
$$
因 $t^i=(x/(1-x))^s$，第 $j$ 次项为 $\binom{j-1}{s-1}x^j$。将 $j-1\le pm+m-2$ 按 $p$ 进两位用 Lucas 展开，并用 $\sum_{l=w}^{p-1}\binom lw x^l=x^w(1-x)^{p-1-w}$ 得式。此处 (5) 是对 $x\in\mathbf F_p$ 的取值恒等，使用了 $x^p=x$，不把两个未取商的形式多项式宣为相等。在 $x=1,\ w=p-1$ 处末幂为常数一；再扣 $n\le p-1$ 的 $x U_{s-1}^{m-1}(x)$ 就是实际取差窗口。未消掉变换的高端余项。

## 4　非 étale 乘法核、唯一无穷极及全部 $p$ 倍主部

记 $\Phi(C)=[-p]^*C$，$\Xi_C=\overline{(\Phi-C^q)/p}$。这是同一实际曲线的提升。四次曲线上固定 $C$ 的对合是 $Q\mapsto T_2-Q$，其中 $T_2$ 为另一个无穷点；由 $p$ 奇可知此对合与 $[-p]$ 交换，故 $\Phi$ 是 $C$ 的有理函数。该椭圆曲线经前述二同源到 $E_0$，所以同样超奇，且剩余域上 Frobenius 平方是 $[-p]$（$E_0$ 在 $\mathbf F_p$ 迹零）。兹说明尽管特征零的同源有额外极，所得 $\Xi_C$ 在剩余仿射 $C$ 线上处处正则。四次曲线于 $p>37$ 有光滑良模型；对**任意几何有限点**的整数局部环，乘法态射把它的剩余点送到有限 Frobenius 平方像，故 $\Phi$ 在此局部环内。模 $p$ 两函数相同，其差即在 $p$ 倍该局部环内。此论证包括 $h=0$ 的二分歧点；特征零落在乘法核或其 $T_2$ 平移上的极，专化只能在两个无穷点，因为剩余乘法纯不可分。经对合固定域下降，任一有限 $C$ 位的负赋值都会在它的上位给负赋值，故不可能。于是 $\Xi_C\in\mathbf F_p[C]$。又因负号作用 $C\mapsto-C$，$\Xi_C$ 为奇多项式。在 $C\ne0$ 上，亦可直接由 R1514 的原 $x$ 坐标运输
$$
 2C^q\Xi_C=\Xi_x(C^2-1)+\big((C^2-1)^q+1-C^{2q}\big)/p .
$$

从微分 $\Phi'(C)h=-p\,[-p]^*h$ 及 $q/p=p$，得 $\Xi_C'=-P^{(q-1)/2}$。所以
$$
 \Xi_C=-I(P^m)^p+K^p,\qquad
 V=(\rho/P^m)^p\Xi_C+(J-\rho K/P^m)^p .                         \tag{6}
$$
第二式在 $P\ne0$ 用，首式系数是实际提升所定。其 $K$ 的全部系数以下明确。

在原点完成盘写 $S(X)=1/Y_X=X^{-1}+O(X)$，先在整 Laurent 系数中模 $p^2$ 求
$$
 S(X^q-pX)=S(X^q)-pX S'(X^q).
$$
严格地说，是先将 $p^2$ 置零、再在 $X$ 上取 Laurent 级数；例如倒数的几何展开只需首两项。这是在特殊纤维的形式穿孔邻域中读取上述真实有理函数的剩余极部，不使用特征零在 $X=0$ 的普通 Taylor 首项作为模 $p^2$ 首项。$-XS'(X^q)$ 的严格极部只有 $X^{1-2q}$；而 $S(X^q)$ 在 $X^{-q}$ 后的各势皆正。与 $C^q$ 相减再除 $p$ 时，后者与其高项的 Laurent 重写不改变负次项；具体可在整 $Y$ 坐标先取负幂投影再作除法。由 $(Y/X(Y))^{2q}=1+O(Y^{2q})\bmod p$，第二极部是 $\operatorname{PP}\{C^{2q}X(1/C)\}$。第一极部来自 $C^q((Y/X)^q-1)/p$；到 $Y^{q-1}$，取任一整 $G=Y/X(Y)$，$G^q\equiv G(Y^p)^p\bmod p^2$。其非恒定项除 $p$ 后，严格极部为 $-C^q\sum_{j=1}^{p-1} [Y^j]\log F\, C^{-pj}$，因低 $j<p$ 可直接展开，$G=1/F$ 在这段相同。$\Xi_C$ 既奇又没有有限极，严格极部已经决定常数在内的全多项式。

$I(P^m)^p$ 没有 $p$ 倍幂，故 $K$ 的完整式起初为
$$
 K=\sum_{i=1}^{2p-1}\overline{[Y^{pi}]X(Y)}\,C^{2p-i}
     -\sum_{j=1}^{p-1}[Y^j]\log F\, C^{p-j}.
$$
在 $pi\le p(2p-1)<2q-1$，反函数为 $X(Y)=z(Y)-c_1 z(Y)^q$ 到所需阶。这里 LT 的后续次数均为 $1\bmod(q-1)$，由原 $\mu_{q-1}$ 标记得。对 $i=p+j$, $1\le j<p$，第二项贡献是 $-c_1[Y^{pj}]F^q\equiv[Y^j]\log F$，因为在 $pj<q-1$ 的窗中 $F$ 整、$-c_1\equiv1/p$ 且 $F^q\equiv F(Y^p)^p\bmod p^2$。这与上述减去的整段严格抵消。最终
$$
 \boxed{\quad K(C)=\sum_{i=1}^{2p-1}\kappa_i C^{2p-i},\qquad
 \kappa_i=\overline{[Y^{pi-1}]H/(pi)}\ (i\ne p),\quad
 \kappa_p=\overline{[Y^q]z-c_1}.\quad}                          \tag{7}
$$
(2) 的 $\psi_i=\kappa_i$，$1\le i\le p$。$C=1,h=\pm1$ 的两个参考点映到 $(0,\pm1)$，其阶为三或六；$[-p]$ 在它们上字面固定，故 $\Xi_C(1)=0$。$P(1)=1$，由 (6) 得 $K(1)=I(1)$，即
$$
              \kappa_p=I(1)-\sum_{\substack{1\le i<2p\\i\ne p}}\kappa_i.
                                                                    \tag{8}
$$
如此保住了 $q$ 槽的 LT 回返，又不用任意选其剩余常数。

全部非例外 $\kappa_i$ 真能从短窗算出。定义整数选择算子 $\mathsf S(\sum a_nY^n)=\sum_{l\ge0}a_{pl+p-1}Y^l$，再令 $D_0=(P_0(Y^p)-P_0(Y)^p)/p$、$L_j=\mathsf S(P_0^mD_0^j)$，$\deg L_j\le4j$。模 $p^2$ 有
$$
 \mathsf S(H)=H\,\{L_0+pL_1/(2P_0)\}.
$$
因 $P_0^p=P_0(Y^p)-pD_0$，用 $H=P_0^m H(Y^p)(1-pD_0/P_0(Y^p))^{-1/2}$ 后选槽即可。$L_0=[Y^{p-1}]P_0^m$ 是被 $p$ 除的整 Hasse 系数（也由同一 $\mathcal C(dY/\sqrt{P_0})=0$ 证）。所以对 $i\ne p$，上式除 $p$ 再取 $[Y^{i-1}]/i$；$1\le i\le2p-1$ 的最高剩余窗口 $2p-2$，只需 $L_0,L_1$。$i=p$ 则按 (8)，绝不作模 $p$ 的除以 $p$。

## 5　固定四点的共享算术位

在原真实标记取 $Q$ 使 $(C(Q),h(Q))=(c,h_*)$，$\phi(Q)=P_*=(a,c h_*)$（选择相同纵号）。原 $h_*^2=3d\,t_d^2$，所以 $\bar h\in\mathbf F_p^\times$，且 $P(b)^m=1$。令
$$
 \tau(P_*)=\overline{\log_{E_0}([p+1]P_*)/p}.
$$
同一不变微分下，这也是四次曲线 $[p+1]Q$ 的值，因为二同源拉回微分不改变尺度，而 $\bar Q\in E'(\mathbf F_p)$、其群阶 $p+1$。$[-p]Q=Q-[p+1]Q$ 的真实深层平移给 $C([-p]Q)\equiv c-p h_*\tau(P_*)\bmod p^2$。同时 $c^q\equiv\widehat b\bmod p^2$，所以
$$
                         \Xi_C(b)=t-\bar h\,\tau(P_*).
$$
将此式代回 (6) 与 (3)，再加回 R1801 的原校准位移，**当前第一角落到原整数**的条件准确写成
$$
 \boxed{\quad
    t-\rho(b)\bar h\,\tau(P_*)+ (J-\rho K)(b)
     - b V(1)-
          b\sum_{n=p}^{q-2}\overline{[Y^n]\mathcal A_F}\,(b^{-n}-1)=0 .
       \quad}                                                       \tag{9}
$$
因此将 $\tau$ 按标记保留时，$t$ 的系数恰为一，即使 $\rho(b)=1$ 也适用。$\tau$ 本身随原 $p$ 进提升移动，不能据此把两个可自由指定的算术位分开。三、五角、原偶角及 (9) 必须在同一个固定 $c$ 上同时成立；若先取 $\widehat b$，须按相同 $t$ 运输。相反二次扭的 $P(b)^m=-1$ 会改变 (6) 的代入，不能直接延用 (9) 的实支符号。原 $t$、真实 $\tau$ 或全部归一剩余项可能为零。此前有限窗口已见某些超出 $0,\pm1$ 的几何三、五角共同根，包括原曲线上的点；本篇没有由仅两角或任一窗口推出四个指定点在全部原素数下均被排除。