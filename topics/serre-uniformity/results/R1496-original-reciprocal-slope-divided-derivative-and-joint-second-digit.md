# R1496　同一 Mordell 余点的倒数标记斜率、早槽多项式与三个角色的第二位消元

日期 2026-11-30。会话 Astra-serre-24b8836b-20261126，o2_gaussian_resume / root。**已证明下述真实斜率的原早槽多项式商表达及三个角色的共同第二位消元。** 全文纸证；原四指定点的统一排除仍待。

沿 [R1490](R1490-original-rank-zero-reciprocal-torsion-packet-and-deep-integer-test.md)、[R1494](R1494-original-reciprocal-differential-three-truncations-and-second-digit-slope.md) 的原同指标分支、$t=3,9,21,231$ 与 $A=t^2-1=8,80,440,53360$。$p\equiv-1\bmod12$ 充分大且在指定负二次域惰；$P=2R$ 是原生成元的扭像，$\bar P\in E_0(\mathbf F_p)$，$E_0:Y^2=X^3+1$，$\partial X=2Y$。用 $m=(p-1)/2$。小量 $t$ 指半点的 $w(R)$，$w=(\partial\log g)/2$、$g=Y/(X+1)$。与 R1363 §4 的 Legendre 参数区别。以下均在同一 $p$ 位，约去固定有限例外 $p\mid tA(A^2-A+1)$。

## 1　另一半微分及真实倍法

在 $O$ 用 $s=X(S)^{-1/2}$、$Y(S)=-s^{-3}\sqrt{1+s^6}$、$z=s^2$ 与 $\lambda=\int_0^s du/\sqrt{1+u^6}=sL(z)$。R1494 用 $\partial\log g(R\pm S)$ 的和。本篇取差以算原斜率。记 $T_i\in E_0[2]$，$X_i=X(R+T_i),Y_i=Y(R+T_i)$，$n_i=\operatorname{ord}_{T_i}g=-\epsilon_i$；四横坐标的首一多项式 $D_A(x)=x^4-4Ax^3-8x-4A$。有
$$
 w(R+S)-w(R-S)=\sum_i n_i\frac{Y(S)}{X(S)-X_i}.
$$
确实 $S=R+T_i$ 时两边对不变局参的留数为 $n_i/2$，在其负点同样；$\sum n_i=0$ 消掉 $O$ 的可能极。差为奇的正则函数，故为零。

令 $d_R=\partial w(R)=2Y(P)/t$。两个 $n_i=-1$ 的横坐标为 $Q_+$ 的根，两个 $n_i=+1$ 的为 $Q_-$ 的根，其中
$$
 u_\pm=2t^2-3\pm d_R,\qquad Q_\pm(x)=x^2-(1+u_\pm)x+1-u_\pm .
$$
给出定向验证。$v=g(R)^2=(X(R)^2-X(R)+1)/(X(R)+1)$。设置 $x_0=X(R)+1$，$E_0$ 写为 $Y^2=x_0(x_0^2-3x_0+3)$。沿核 $T_0=(-1,0)$ 的商坐标为 $(v,v_1)=(x_0-3+3/x_0,Y(1-3/x_0^2))$，满足 $v_1^2=v(v^2+6v-3)$。原微分给 $\partial v=2v_1=4vt$。其对偶的坐标为 $x_0(P)=(v+6-3/v)/4$、$Y(P)=v_1(1+3/v^2)/8$，可直接代入原倍法验证。因此 $v-3/v=4t^2-6$、$v+3/v=4Y(P)/t$，即 $v=u_+$。同一核上的另半点保持 $g^2$；另外两半点有 $w=-t$ 且同一 $P=2(R+T_i)$，故 $v=u_-$。从横坐标和 $v$ 的方程得所列二次式。由
$$
 Q_-'/Q_--Q_+'/Q_+= -2d_R(x^2+2x-2)/D_A(x)
$$
及上式的奇部分得到
$$
 \Phi(s)=\frac{w(R+S)-w(R-S)}{2d_R}
     =s\sqrt{1+z^3}\frac{1+2z-2z^2}{1-4Az-8z^3-4Az^4}.               \tag{SL.1}
$$

## 2　斜率是一项普通多项式商

$J_p(t)=1+Q_m'(t)/p\bmod p$ 为 (RD.3) 的真实斜率。由 $\partial^p w=Q_m'(w)\partial w$，有 $[\lambda^p]\Phi=Q_m'(t)/p!$。算这个整数模 $p$ 时，写 $\Phi=\sum_j a_js^j$ 并用 Lagrange 反演。$j=p$ 留 $a_p$，而 $j<p$ 对 $s^{p-j}$ 有 $L^{-p}=1-p\log L\bmod p^2$。短窗中 $L,\log L$ 的相关系数皆 $p$ 整，因为此窗 $L$ 常数一且布于 $s^6$ 的幂。于是
$$
 [\lambda^p]\Phi
   =a_p-\sum_{j<p}j a_j [s^{p-j}]\log L
   =[s^p]\Phi\,(1+s\partial_s\log L)\pmod p.
$$
后一等号使用 $j\equiv-(p-j)\bmod p$。配 (SL.1)、$1+s\partial_s\log L=\lambda'/L$ 及 Wilson 得
$$
 1-J_p(t)=[z^m]\frac{1+2z-2z^2}{(1-4Az-8z^3-4Az^4)L(z)} .
$$
下面的倍法同时运输微分和局参，可再去掉这一四次分母。令 $s_2=X([2]S)^{-1/2}$ 首项 $2s$，$z_2=s_2^2=4z(1+z^3)/(1-8z^3)$，有 $\lambda(s_2)=2\lambda(s)$ 和 $ds/ds_2=\tfrac12\sqrt{(1+z^3)/(1+z_2^3)}$。上式是 $ds/s^p$ 乘被取系数的函数之余数。模 $p$ 替换 $s^{-p}=2s_2^{-p}(1+O(s_2^p))$，误差与余下正则微分相乘无余数。用 $L(z_2)=2sL(z)/s_2$，且
$(1+2z-2z^2)^2=(1-8z^3)(1+z_2)$，约后得
$$
      1-J_p(t)=[z^m]\frac{1}{(1-Az)\sqrt{1-z+z^2}\,L(z)} .          \tag{SL.2}
$$

令 $W=\partial^{p-2}X$，$C=\partial W\in\mathbf F_p^\times$，$F_2(X)=\partial^{p-3}X=(W^2-X^p)/(2C)$，均为 R1357、[R1480 §3](R1480-original-division-polynomial-operator-and-class-three-ramification.md) 的早槽原函数。$F_2$ 是 $X$ 的首一多项式，次数 $m$：在 $s=0$ 连续作 $p-3$ 次导数的首系数为 $(p-2)!=1\bmod p$，偶函数的极阶为 $p-1$。同理 $W$ 首项 $s^{-p}$，因 $(-1)^{p-2}(p-1)!=1$。模 $p$ 有 $dW=C\,d\lambda$；$W-s^{-p}$ 的所有其它负幂及常数分别由此微分和奇性消失。在 $s^p$ 以前的正幂系数由 $C\lambda$ 决定；$s^p$ 处的歧义也不存在，因为 $W$ 的幂次数均同余 $-p\equiv1\bmod6$，而 $p\equiv5\bmod6$（用 $\mu_6$ 及本原始参数）。所以在 $\mathbf F_p[z]/(z^{m+1})$ 中
$$
 z^m F_2(1/z)=L(z).
$$
具体地 $W=s^{-p}+C\lambda+O(s^{p+1})$ 代入 $F_2$ 即可。又 $(1-z+z^2)^{-1/2}=(1-z+z^2)^m\bmod z^{m+1}$，因为补的 Frobenius 因子自 $z^p$ 起。以唯一普通 Euclid 除法定义
$$
 (X^2-X+1)^m=F_2(X) S_p(X)+E_p(X),\qquad\deg E_p<m .
$$
置 $X=1/z$ 于 (SL.2)，有理函数的真分式部分乘 $1/(1-A/X)$ 在 $X=\infty$ 不贡献常数项，商部分则给 $S_p(A)$。这样得到
$$
        J_p(t)=1-S_p(A),\qquad
        E_p(A)=1-\frac{W(\bar P)^2-A}{2C}\big(1-J_p(t)\big).        \tag{SL.3}
$$
第二式用了 $A^2-A+1=Y(P)^2/t^2$ 是 $\mathbf F_p^\times$ 的平方，及 $A^p=A$。在早槽 $W(\bar P)^2=A$ 的实际分支，$E_p(A)=1$；$J_p(t)$ 仍由商直接读取。全式不以 $F_2(A)$ 或 $W(\bar P)$ 作分母。

## 3　原三个角色共用同一第二位

令 $\bar t,\bar A$ 为余值，$T=\widehat{\bar t},\ A_*=\widehat{\bar A}$ 是 $\mathbf Z_p$ 的 Teichmüller 提升，$\delta=(t-T)/p\bmod p$。置 $\mathcal N(\bar t)=\mathscr D_p(T)/p\bmod p$，这是已证整的函数。若取任何普通整数代表 $r$，(RD.3) 给
$$
 \mathcal N(\bar t)=\mathscr D_p(r)/p
        +2J_p(r)(r^p-r)/p \pmod p .
$$
因此 $\mathcal N$ 可从 (RD.1–2) 的小精度有理微分与 $\bar t$ 的任意一份提升计算，结果与选取无关。$\mathscr D_p(t)=0\bmod p^2$ 给 $\mathcal N(\bar t)=-2\delta J_p(t)$。

沿 [R1351 §§1、4](R1351-original-equal-inert-index-two-global-unit-characters.md)，令 $N=(p^2-1)/2$，$u_j=(-1)^{j-1}A^j$，$W_j=-A/(1-Az)+u_j/(1+z)$，
$$
 D_j=\frac{2}{2j-1}[z^{N+j-1}] W_j L_{<N}^{\,1-2j},
 \qquad L_j=[z^{jp-1}]W_j\log L\quad (j=1,2).
$$
以上只依赖 $\bar A$，$L_{<N}$ 是 $L$ 取 $z$ 次数 $<N$ 的部分。两个完整轨 $\{\lambda^{2j},\lambda^{2jp}\}$ 在同一原 $E_0[p]$ 惰位给 $D_j+2L_j=-A^j q_p(A)$。此处没有调换原横坐标扭同构或对换特征与其对偶。由于 $A=t^2-1$ 是整等式，$A_*=A^p\bmod p^2,T=t^p\bmod p^2$，二项式给
$$
 D_1+2L_1=(A-A_*)/p=2\bar t\delta-\mathscr L_1(\bar t^2),\qquad
 \mathscr L_1(x)=\sum_{i=1}^{p-1}x^i/i .
$$
确实 $((x-1)^p-x^p+1)/p$ 模 $p$ 的第 $i$ 系数是 $1/i$。所以原点须同时满足两条只含原余值的方程
$$
 \boxed{\quad D_2+2L_2=\bar A(D_1+2L_1),\qquad
  \bar t\,\mathcal N(\bar t)+
      (1-S_p(\bar A))\{D_1+2L_1+\mathscr L_1(\bar t^2)\}=0.\quad}  \tag{SL.4}
$$
第一条是 R1351 的旧消元。第二条付了倒数自然轨与原两偶轨的共同第二位，在 $J_p=0$ 时仍准确要求 $\mathcal N=0$。反过来，在固定原余盘任选整数第二位时，第一行 $D_1+2L_1$ 因 $2\bar t\ne0$ 确定唯一 $\delta$，(SL.4) 两行恰为其它两角色在这个提升上同时通过的条件；原先给定整数 $t$ 仍须具有这一第二位。R1363 的 $K_p(\bar P)=0$、Legendre 身份及 R1482 的两个有向低式作用于同一个 $\bar P$。本篇没有由任一有限窗口、任一斜率非零或商余式本身断言四点的全部分支已经排除。未执行数学程序。
