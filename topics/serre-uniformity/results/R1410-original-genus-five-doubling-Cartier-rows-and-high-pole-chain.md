# R1410　原属五倍二覆盖上的 Cartier 留数、同一 Fourier 标量的双行与较高单极的导数链

2026-11-29。设 $p=6k-1>37,\ N=k-1,\ m=3k-1,\ M=2k-1,\ L=4k-1$，$v^2=-108,\ v^p=-v$，令 $c\in\mathbf F_p$ 为 $c^3=v^4$ 的唯一解。几何底域记 $\mathbf k$。首椭圆 $E:a=(X,Y),\ Y^2=X^3+v^2$、第二椭圆 $E_2:b=(W,Z),\ Z^2=W^3+v^2$ 均保原不变微分 $\omega_a=dX/(2Y)$、$\omega_b=dW/(2Z)$。原 $Q=(0,v)$、$D=d/\omega_a$、$D\Psi=\delta$，$t_f(r)=\Phi(X^m)(r)=X(r)H_p(X(r)^3)$。写 $F$ 为相对 Frobenius，$u=-Fr$ 为对偶同源像；$r$ 是目标上的外参数。R1061.17–19、.46–57 已支付固定属二双盖、原三挠 Petri 点、单椭圆核及 Fourier 线。R1286 §§2–3 处理另一属四曲线的第二椭圆商及两极留数；R1344 §§1–3 处理原三次 étale 盖的两个实际三挠角色。以下源是 R1407 的属五乘二盖。本文构造同一度四 étale 倍二盖在两个椭圆的方程，并把全部第二椭圆的 Cartier 真正消去，保留所得两条单椭圆行及实际首非零阶。

## 1. 原倍二盖和三个实际规范

在 $E\times E_2$ 取 $g=XW+2c$ 的齐次零除子 $\mathcal D$；一般点 $W=-2c/X$。因此 $\mathcal D$ 是两个二次覆盖沿 Möbius 同构的纤维积。第一支集为 $\{\infty,a:a^3=-v^2\}$，第二支集在 $X$ 线上为 $\{0,a:a^3=8v^2\}$，全部八点互异。局部一次 étale 拉回保持单分歧，故 $\mathcal D$ 光滑，两个平方类不同给连通；Riemann–Hurwitz 给属五。以原 $C:y^2=U,\ V^2=U^3+v^2$，定义
$$
 \pi:\mathcal D\to C,\qquad y={X^2 Z\over 2vY},\quad (U,V)=[2]a .
$$
确有 $y^2=X(X^3-8v^2)/(4(X^3+v^2))=X(2a)$；反之由 $a,y$ 在一般点取回 $W,Z$。故两光滑完备曲线给原 $C\times_{E,[2]}E$，$\pi$ 有限 étale。此法也固定 $y$ 的符号。目标 twist 上用 $v^p$、$c^p$。设 $\Omega=\omega_a\wedge\omega_b$，并写
$$
 g_s=X(a-s)W+2c,\qquad d_s(a)=\frac{X(a)-X(a-s)}{Y(a)}.
$$
对一般 $s$，$d_s$ 的零来自 $2a=s$，其余由两处 $X$ 的双极及 $Y$ 的三二挠单零给
$$
 \operatorname{div}d_s=[2]^*[s]-[2]^*[O]-2[s]+2[O],\qquad
 d_s(a)\sim-t_a\quad(a=O),\quad t_a=-X/Y .
$$
上述式子均为函数族，之后直接有理延拓。采用将 $dg/g$ 放在最右的留数规范，在 $g=0$ 有 $\operatorname{Res}(\Omega/g)=\omega_a/(2XZ)$。由 $[2]^*\omega=2\omega_a$ 代入所固定的 $y$ 得
$$
 \operatorname{Res}_{\mathcal D}(g_s\Omega/g)
       ={c\over4v}\,d_s(a)\,\pi^*(\omega/y).                         \tag{1410.1}
$$
若改用把对数微分放在最左的规范，源与目标各变一次号。

R1061.57 的已刚化 $K(a,r)$ 对 $a$ 的除子为 $(p-1)O+[u]-F^*[r]$。比较两边除子并用 $K(a,r)\sim t_a^{p-1}$、$t_{2a}\sim2t_a$，得到不含待定乘数的身份
$$
 K(a,r)^2d_u(a)=K(2a,r)\,F^*d_r(a') .                              \tag{1410.2}
$$
具体两边除子同为 $2p[O]+[2]^*[u]-[2]^*[O]-2F^*[r]$，首项同为 $-t_a^{2p-1}$。这里和下文的沿源 $F^*$ 不对外标量 $r$ 取 $p$ 次幂。

## 2. 整曲面上带号的双参数行

原相对 Cartier 行给 $C_C(K(U,V;r)\omega/y)=t_f(r)\,\omega'/y'$，由 $1/y=U^m/y^p$ 即核。把 (1410.1–2) 代入，使用 $C_{\mathcal D}$ 与 étale $\pi$ 的相容性，得到
$$
 \boxed{\quad C_{E\times E_2,\mathrm{rel}}\!
          \big(g^{p-1}K(a,r)^2g_u\Omega\big)
             =-t_f(r)\,g_r(a',b')\,\Omega'.\quad}                  \tag{1410.3}
$$
证明其确为整个二形式，先分别除以 $g'$；在源即把 $\Omega$ 的输入换为 $K^2g_u\Omega/g$。两边在 $\mathcal D'$ 的留数相等，比例为 $(c/4v)/(c^p/4v^p)=-1$。Cartier 与光滑对数留数交换，可用局部参数 $g,s$ 在 $dg/g\wedge s^i ds$ 上取 $i\equiv p-1\bmod p$ 来核。除该对数极外，源可有的极由外扭因子 $F^*\mathcal O_E(2[r]-2[O])$ 控制：$g_u$ 的移动双极 $[u]\times E_2$ 由 $K^2$ 的双零消掉，第二无穷轴与 $g$ 的极相消；第一无穷轴给允许的实际零。故余下无留数差是该目标度零外扭上的全纯二形式。对一般 $r$ 此丛非平凡，$K_{E'\times E'_2}$ 平凡，故全纯差为零。作为有理恒等延拓；在个别扭变平凡的点不另丢或另加一列。两个目标 frame 分别是 $g_r$ 的常项 $2c$ 及 $W'$ 的系数 $X(a'-r)$。

写 $h(w)=w^3+v^2,\ w_0=-2c/X$，定义真实两个截段
$$
 A(w)=\sum_{3l<p}\binom ml(v^2)^{m-l}w^{3l},\qquad
 B(w)=\sum_{p\le 3l\le3m}\binom ml(v^2)^{m-l}w^{3l-p},
 \quad h(w)^m=A(w)+w^pB(w).
$$
对一般 $w$，$E_2$ 上第三类微分的完整相对读取为
$$
 {C_b(\omega_b/(W-w))\over\omega_b'}=
 B(w)+{h(w)^m\over W'-w^p}.
$$
将输入提出 $1/(2Z^p)$ 后，把 $h(W)^m/(W-w)$ 除成多项式与 $h(w)^m/(W-w)$。多项式次数 $3m-1<2p-1$，其 $W^{p-1}$ 槽正为 $B(w)$；简单极的 Cartier 准确是 $dW'/(W'-w^p)$。此外 $C_b\omega_b=0$，因为 $h(W)^m$ 没有 $p-1$ 次。以 $X_u=X(a-u)$，分解
$$
 {X_u W+2c\over XW+2c}
       ={X_u\over X}+{2c\over X}(1-X_u/X){1\over W-w_0},
$$
并从 $g^{p-1}g_u$ 提出 $g^p$。结果是
$2c X^{p-1}(1-X_u/X)(A(w_0)+W'B(w_0))\,\omega_b'$。因此 (1410.3) 的两行在首椭圆上严格为（$\mathcal C_a(H)=C_a(H\omega_a)/\omega_a'$）
$$
 \mathcal C_a\!\left(K^2X^{p-1}(1-X_u/X)A(w_0)\right)=-t_f(r),
 \qquad
 2c\,\mathcal C_a\!\left(K^2X^{p-1}(1-X_u/X)B(w_0)\right)
        =-X(a'-r)t_f(r).                                            \tag{1410.4}
$$
特别 $3l=p$ 不会出现，但全部 $l\ge2k$ 的整多项式部分须进入第二行。

## 3. 指定较高单极的准确导数链

在 $r=Q$，$u=Q$，$K(a,Q)=X/(Y+v)^{2k}$、$X(a-Q)=2v(Y+v)/X^2$。置 $z=(Y-v)/(Y+v)$。因 $X^3=4v^2 z/(1-z)^2$，(1410.4) 的第一输入在此是
$$
 P(z)=(v^2)^m z^M(2z-1)
        \sum_{l=0}^M\binom ml(-2)^l(1-z)^{2l}/z^l.                 \tag{1410.5}
$$
首系数 $2(v^2)^m\binom mM(-2)^M$ 为单位，次数恰 $2M+1=L$。只在 $-Q$ 有一处极，阶 $3L=2p-1$。第二行输入为 $P_B=K(a,Q)^2 X^{p-1}(1-X(a-Q)/X)B(w_0)$，保留整体定义。

R1061.65–67 的核微分是 $D_rK=(\Psi(a)-h_{a'}(r))K$，$h_{a'}(r)=(V(r)+Y')/(X(r)-X')$。$D_r(-Fr)=0$，故对 (1410.4) 的每一行迭代 $D_r+2h_{a'}$ 等于输入上逐次乘 $2\Psi$。以一般 $a'$ 在 $r=Q$ 作局部计算，第三类系数与有限次导数皆正则。由 R1305.1–2，$q=1+3d<p$，$c_q=q!(2v)^qH_{p,d}\ne0$ 是 $D_r^qt_f(Q)$，较低各次为零。因此
$$
 \mathcal C_a(P\Psi^j)=\mathcal C_a(P_B\Psi^j)=0\quad(0\le j<q),\qquad
 \mathcal C_a(P\Psi^q)=-c_q/2^q,\quad
 2c\,\mathcal C_a(P_B\Psi^q)=-X(a'-Q)c_q/2^q .                    \tag{1410.6}
$$
这两种末端不能视作两个任意独立的标量证书。以 $\Psi/\delta$ 作 $p$ 基，(1410.6) 或直接 R1305 第一节的逐槽 Leibniz 读取给 $\max\{i:D^iP\ne0\}=p-1-q=:h$ 且 $D^hP$ 是非零常量。

将 $a$ 替成 $a-Q$，$z(a-Q)=t=(Y+v)/(2v)$，于是 $P(t)$ 只在 $O$ 有同一极。$D$ 与平移交换。$\mathcal T=D^3$ 在 $Y^n$ 上最高升次系数是 $3n(3n+1)(3n+2)$（$DY=3X^2,\ DX=2Y$）；按 $t$ 代换只乘固定非零比例。$\mathbf k[t]_{\le L}$ 及 $\mathbf k[t]_{\le M}$ 均稳定。在商中 $n=M+1,\ldots,L-1$ 时该升次系数全部非零。$\mathcal T^{M+1}=0$ 因 $3(M+1)=p+1$，所以这个 $M+1$ 维商由 $t^{M+1}$ 生成一个完整零 Jordan 链。由于 $h=3(M-d)$，$\mathcal T^{M-d}P$ 已是常数，从而商中的 $\bar P\in\operatorname{im}\mathcal T^{d+1}$。

## 4. 第一个高槽恰为 $d+1$

写 $f_0=z^k=X^m K(a,Q)$，$\widetilde H=P+2^{-q}f_0$。R1061.67 给 $f_0$ 的第 $i$ 个插入为 $(D_r+h_{a'})^it_f(Q)$；(1410.4) 第一行给 $P$ 的第 $i$ 个插入为 $-2^{-i}(D_r+2h_{a'})^it_f(Q)$。$D_r^{q+1}t_f(Q)=D_r^{q+2}t_f(Q)=0$：实际 $\mu_3$ 作用 $X\mapsto\zeta X$ 固定 $Q$，$t_f$ 的权为一而 $D_r$ 每次减一；$q\equiv1\bmod3$。对任意乘子 $H$，$(D+H)^j$ 的次高两项为 $jH D^{j-1}$ 和 $\binom j2(DH+H^2)D^{j-2}$，由 Leibniz 归纳即得。因此 $\mathcal C_a(\widetilde H\Psi^i)=0$ 对 $i\le q+1$ 成立，而
$$
 \mathcal C_a(\widetilde H\Psi^{q+2})
 =2^{-q-1}\binom{q+2}2 c_q(D_r h_{a'})(Q)
 =-2^{-q-1}\binom{q+2}2 c_q X(a'-Q).                              \tag{1410.7}
$$
末等式用 $D_rX(Q)=2v,\ D_rV(Q)=0$ 直接导商并用三挠加法。$q\le m-1$，所有所列阶乘都是单位。

若 $g$ 的第一个非零插入为 $\mathcal C_a(g\Psi^n)=A_n$，R1305 §1 的 $p$ 基与 Leibniz 给 $D^{p-1-n}g=(-1)^{n+1}F^*A_n/(n!\delta^n)$。将 (1410.7) 与 $f_0$ 的 $A_q=c_q$ 比较，再平移 $a\mapsto a-Q$；因 $F(-Q)=Q$，右端的 $X(a'-Q)$ 拉回平移后正为 $X^p$。由 $f_0(a-Q)=t^k$ 得
$$
 D^{h-2}\big(P(t)+2^{-q}t^k\big)=C_* X^p,\qquad
 C_*=-2^{-q-2}\delta^{-2}D^h(t^k)\ne0.                             \tag{1410.8}
$$
置 $J(Y)=\tfrac13\int_0^Y(s^2-v^2)^M ds$；次数 $2M+1=L<p$，首系数 $1/(3L)$，且 $D J=X^p$。于是 $\mathcal T^{M-d-1}(P(t)+2^{-q}t^k)-C_*J$ 是 $D$ 常数，只在 $O$ 或有至多 $3L=2p-1$ 阶极。它是函数域 $p$ 次幂，其 $p$ 次根只有至多一处简单极，在椭圆上必为常数。$M-d-1\ge0$ 由 $d\le k-1$。取商消低段得到
$$
 \boxed{\quad \mathcal T^{M-d-1}\bar P=C_*\bar J\ne0,\qquad
             \operatorname{ord}_{\mathcal T}\bar P=d+1.\quad}         \tag{1410.9}
$$
这里的阶指在上述单 Jordan 链中 $\bar P$ 所在的最大 $\operatorname{im}\mathcal T^j$ 的 $j$。同时 $\mathcal T^{M-d}\bar P=0$ 已在 §3 证明。$\bar J$ 首次以较高极出现，落在该商真实 $\ker\mathcal T$ 中。

## 5. 三个实际无穷远余核行

对 $j=0,1,2$，构造 $\ell_j$ 使 $\ell_0(t^{M+1})=1,\ \ell_0\mathcal T=0,\ \ell_j\mathcal T=\ell_{j-1}$ ($j>0$)。在 $O$ 取零常项的局部正规原函数 $\tau$，$d\tau=\omega$；它由 $\Psi/\delta$ 减局部 $p$ 次主部及常数得到。设 $\xi=Y^{-1/3}$ 是选择使 $X=\xi^{-2}(1-v^2\xi^6)^{1/3}$ 的参数。则
$$
 \omega=-(1-v^2\xi^6)^{-2/3}d\xi,\qquad
 \tau=-\xi\,K(v^2\xi^6)\pmod{\xi^p},\qquad
 K(x)=\sum_i\frac{(2/3)_i}{i!(6i+1)}x^i .
$$
最后的 $K(x)$ 只取所需有限项，与椭圆双变量核 $K(a,r)$ 区分。置
$$
 \ell_j(H)=-4^{-M}v^{p-1-2M}\frac{(-1)^j}{(3j)!}
       \operatorname{Res}_O H(t)(X/Y)^p\tau^{3j}\omega .
$$
$H$ 极阶至多 $2p-1$，$(X/Y)^p$ 有 $p$ 阶零，故 $\tau$ 的 $\xi^p$ 及以后各项不贡献。导数分部三次给所需递推。又 $(X/Y)^p\omega=(Y^2-v^2)^M dY/(3Y^p)$。在 $t=(Y+v)/(2v)$ 的无穷远读留数，拉回分歧指数为 $3$，$(2t-1)^p=2t^p-1$；分子无穷远最高幂不超 $L+2M<2p-1$，所以分母倒数只取第一项。得到
$$
 \ell_j(H)=\frac{v^{-j}}{(3j)!}[t^{p-1}]
 H(t)[t(t-1)]^M(2t-1)^{-j}K((2t-1)^{-2})^{3j}.                   \tag{1410.10}
$$
系数在无穷远展开；最高只需 $i\le\lfloor(M-j)/2\rfloor$，故 $6i+1<p$，所有分母安全。这些行均杀 $\deg H\le M$，且 $\ell_0(t^{M+1})=1$。因此 $\ell_0,\ell_1,\ell_2$ 对链首三列给可逆三角矩阵，三者同时零当且仅当 $\bar H\in\operatorname{im}\mathcal T^3$。若要直接读 (1410.5)，置 $x=(2t-1)^{-1}$ 后等价地有
$$
 \ell_j(P)=\frac{(-1)^M(v^2)^m}{8^M v^j(3j)!}
 [x^{M-j}]\frac{(1+x)^M}{(1-x)^2}\,K(x^2)^{3j}
 \sum_{i=0}^M\binom m{k+i}
       \left(\frac{-x(1+x)}{(1-x)^2}\right)^i .                     \tag{1410.11}
$$
确实 $(1-x^2)^M(1-x)^{2M}=(1+x)^M(1-x)^{p-2}$，在所取槽可将后因子换成 $(1-x)^{-2}$。反序 $i=M-l$ 用 $\binom m{M-i}=\binom m{k+i}$，$dt=-dx/(2x^2)$ 与无穷远留数的号相消。(1410.9) 已付 $\ell_0(P)=0$，且原 $d\ge2$ 恰要求 $\ell_1(P)=\ell_2(P)=0$。两者是否能同时为零仍开放；全篇为纸面证明。
