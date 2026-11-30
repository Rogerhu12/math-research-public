# R1570　原二同源三行的三个真实列、截断消元与单一 Euler 原函数

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126。

**状态：已证明（原三条必要行的真实三列与读取公式）。** 全文纸证；一般素数的增广行列式非零及原题仍未证明。

设 $p=6k-1\equiv11\bmod12,\ p>37,\ a=2k,\ N=k-1,\ m=3k-1,\ g_0=k/2$。记 $X=1-B,\ Z=BX,\ Y=2B-1,\ \theta=B\partial_B$。$P(B)$ 为 R1565 首一的 $N$ 次物理 Jacobi 多项式，$P(1-B)=-P(B), A_1=P(1)$。$g_{\rm phys}=-2Y P+6ZP'$；下文不将它同整数 $g_0$ 混记。R1565 的三条必要行是 $L_D(-32),K_D'(16),K_D''(16)$ 同时为零，$D$ 为原 $M$ 的指定余式。本篇把这三行的每个仿射输入全部化成简短系数与逐点公式；它们的增广行列式在一般 $p$ 是否非零仍待证。

## 一、三个列的准确多项式公式

置
$$
 H=\frac{X^aP(X)}{A_1}=-\frac{X^aP(B)}{A_1},\qquad
 r(B)=r_0+u_1B^k+u_2B^{k+1},\quad
 r_0=[A_1^3/(XP(X)^3)]_{<k}=[H^{-3}]_{<k}.
$$
最后一步因 $3a-1=p$，故 $X^{3a-1}=1-B^p$，低于 $k$ 的截断可准确去掉此因子。令 $f=[H r]_{\le a}$。R1565 中的真实多项式是 $D(r)=\mathrm{rem}_{XP}(g_{\rm phys} f/B^{a+1})$，次数 $\le N$。有
$$
 \boxed{\quad
  D(r)=
  \frac{g_{\rm phys}[H r]_{\le a}
      -2XP[(H+3\theta H)r]_{\le a}}{B^{a+1}} .
 \quad}                                                             \tag{1}
$$
实因 $\theta H/H=BP'/P-aB/X$，$6a=2\bmod p$，故 $2XP(H+3\theta H)=g_{\rm phys}H$ 为整多项式等式。两截断在模 $B^{a+1}$ 下是完整乘积，所以分子可除。$\deg(g_{\rm phys}),\deg(XP)\le k$，故所得商次数至多 $k-1=N$；在 $XP$ 的全部标记上乘回 $B^{a+1}$ 后就是 $g_{\rm phys} f$。$B$ 在该余式环可逆，所以等式准确包括 $B=1$ 的指定端。特别从 (1) 取导数可用在 $z=16$；直接对节点值 $g_{\rm phys} f/B^{a+1}$ 连续求导则一般错误。

本规范下 $H(0)=1$ 且
$$
 H={}_2F_1(-m,-m;a+1;B),\qquad
 B X H''+(4/3-2B)H'-H/4=0 .
$$
事实上 $P/P(0)={}_2F_1(-N,-N;a+1;B)$ 满足 $ZP''+(4/3-8B/3)P'-25P/36=0$；以 $H=X^aP/P(0)$ 代入并用 $a=1/3$ 即得前式的微分方程。$\deg H=a+N=m$，逐阶递推在 $0,\ldots,m-1$ 分母 $(a+1+i)(i+1)$ 为单位，因 $a+m=5k-1<p$，且 $-m=1/2$ 于底域。这锁完整终止解，非任一非终止解析解的擅自截短。

## 二、原两个自由列的有界 Wronskian 和所有仿射系数

对 $0\le i\le k+1$ 置 $j=a-i,\ h_j=[H]_{\le j},\ H_j=[B^j]H,\ c_j=(j+1/2)^2 H_j$。用 $r=B^i$ 时，式 (1) 中 $[(H+3\theta H)B^i]_{\le a}=B^i(h_j+3\theta h_j)$。直接展开并消掉 $P$ 项得
$$
 D(B^i)=6A_1 X^{-a} B^{-j-1} W_j,\qquad
 W_j=Z(Hh_j'-h_jH').
$$
在 $0$ 端 $H-h_j=O(B^{j+1})$，故 $B^{j+1}\mid W_j$；在 $1$ 端 $H$ 含 $X^a$，$Z H'$ 也含 $X^a$。所得整商的次数 $\le N$，与 (1) 相同。Gauss 算子作用 $h_j$ 的真实截尾是 $-c_j B^j$；因此
$$
 W_j'=-W_j/(3Z)-c_j H B^j,\qquad
 (\theta+j+1+a)D(B^i)=6c_j P.
$$
第二式由 $aB-1/3=-aX$ 及 $H=-X^a P/A_1$ 得到。定义 $E_\lambda=\sum_{\ell=0}^N P_\ell B^\ell/(\ell+\lambda)$，其中 $P_\ell=[B^\ell]P$。全部列于是为
$$
 \boxed{\quad D(B^i)=6c_{a-i}E_{\,2a+1-i},\qquad
 [B^\ell]D(r)=6P_\ell\sum_{i=0}^{k+1}
          \frac{c_{a-i} r_i}{\ell+2a+1-i}. \quad}                 \tag{2}
$$
这里整数分母在 $3k,\ldots,5k$ 内；特别 $\theta+\lambda$ 在这一整空间可逆。$H_j$ 与 $c_j$ 均单位：$j\le a<m$ 且 $j+1/2$ 仅在 $j=m$ 首次为零。同一截断系数也可直接反序为
$$
 c_{a-i}=\tfrac{25}{36} H_a\,
          \frac{(-1/3)_i(-2/3)_i}{(-5/6)_i^2}.
$$
由 $H_{a-i}/H_a=(-a)_i(1-(a+1)-a)_i/(1/2-a)_i^2$，再用 $a=1/3$ 并吸收 $(a-i+1/2)^2$ 即得。$(-5/6)_i$ 的首因子对应整数 $k-1$，本范围内无零。

式 (2) 的两个自由列正为 $6c_k E_{3/2}$ 和 $6c_{k-1}E_{1/2}$。偏置列为其余 $0\le i<k$ 的同一有限和，权 $r_i=[B^i]H^{-3}$，不能只保两个自由列。三条必要行与原 $[B^a]X^{a-1} f=0$ 使用同一 $u_1,u_2$；本篇不把线性必要条件视为完整 P3 的充分性。

## 三、同一原函数在三个标记行上的实际读取

$(\theta+\lambda)E_\lambda=P$ 的相邻式在所需全段为
$$
 (\lambda+1/6)^2 B E_{\lambda+1}
   =\lambda(\lambda-1/3)E_\lambda+
   ZP'-(\lambda-1/3+(2/3-\lambda)B)P.                             \tag{3}
$$
可直接对右边施 $\theta+\lambda$ 并代 $P$ 的 Gauss 方程，得 $(\lambda+1/6)^2BP$，与左边相同；最高次数此时至多 $N+1$，适用段的 $\theta+\lambda$ 仍可逆。更具体取 $\lambda=1/2+h,\ 0\le h<k+1$，等于原 $2a+1-i$ 的相邻值（因两表示的差为 $p/2$）；$\ell+\lambda,\ 0\le\ell\le N+1$ 和 $\lambda+1/6$ 均为单位。故递用 (3)，式 (2) 的全部 $E_{\lambda}$ 在非零节点的值可由同点的 $E_{1/2},P,P'$ 给出。在原节点 $P=0$ 时第一步尤简：
$$
 E_{3/2}(B)=\frac{3}{16B}E_{1/2}(B)+\frac94(1-B)P'(B).
$$
该式仅在这些点取值，不将它作为全局微分恒等。

为说明普通导数的实际首两槽，令
$$
 V=V_s(z)=\frac{(4-z)(2z+1)^2}{27z},\quad
 A=\frac{(z+2)(2z+1)}{9z},\quad C=\frac{(z-1)(2z+1)}{9z},
 \quad Q=z^{g_0-1}(z+32).
$$
在 $z=16$ 附近选 $y=\sqrt V,\ B_\pm=(1\pm y)/2$，置
$s_\pm=(1\pm A/y)/(2Q),\ h_\pm=B_\pm'/B_\pm,\ c_o=2C P_o(V)/Q$。此节在 $s_\pm,h_\pm,B_\pm,c_o$ 上的导数均对 $z$，$P'$ 对 $B$，$P_o'$ 对 $V$。若 $D=E_\lambda$，其最高项为 $\tau_\lambda=1/(N+\lambda)$，故 $K_D=\sum_\pm s_\pm E_\lambda(B_\pm)+\tau_\lambda c_o$。$z=16$ 时 $V=-121/4$，$P(B_\pm)=0$（R1565）。逐次以 $\theta E_\lambda=P-\lambda E_\lambda$ 求导，在该真实节点准确得
$$
 \begin{split}
 K_D'&=\sum_\pm(s_\pm'-\lambda h_\pm s_\pm)E_\lambda(B_\pm)
                                      +\tau_\lambda c_o',\\
 K_D''&=\sum_\pm
 \left(s_\pm''-2\lambda h_\pm s_\pm'
       +\lambda[(\lambda+1)h_\pm^2-B_\pm''/B_\pm]s_\pm\right)
               E_\lambda(B_\pm)
    +\sum_\pm s_\pm\,\frac{(B_\pm')^2}{B_\pm}P'(B_\pm)
    +\tau_\lambda c_o'' .
 \end{split}                                                       \tag{4}
$$
特别 $P'(B_+)=P'(B_-)$ 是单位且 $P'=4V P_o'$ 于节点。$c_o''$ 中的 $P_o''$ 亦无需新值：由 $P''=24yP_o'+16yV P_o''$ 及节点的原 Gauss 方程，$P_o''/P_o'=4/[3(1-V)]-3/(2V)$。所用 $V,1-V,B_\pm,Q$ 都是单位；$p>37$ 排除有关的 $2,3,5,11$。在 $z=-32$ 只取未除 $Q$ 的 $L_D$；$V=-1323/8,\ P_o(V)=0$，故这条恰为
$$
   \sum_\pm \frac{1\pm A/\sqrt V}{2}\,E_\lambda((1\pm\sqrt V)/2),
      \qquad A=-105/16 .                                            \tag{5}
$$
两种平方根选择都仅交换两项。特别 $z=16$ 的两 $B$ 互为 Frobenius 共轭；$z=-32$ 的平方根涉及 $-6$，未假它总在底域。

例如 $z=16$ 取 $y=11\iota/2,\ \iota^2=-1$，写 $\operatorname{Tr}$ 表示此处两共轭项之和，$B_+=(2+11\iota)/4$。直接由上面的函数有
$A/y=-3\iota/4,\ (A/y)'=5\iota/384,\ Q'/Q=-7/192,\ h_+=(11+2\iota)/160$，
以及 $Q c_o'=125P'(B_+)/512$。故 (4) 的第一行等价于
$$
 QK_{E_\lambda}'(16)
  =\operatorname{Tr}\!\left[
   \frac{28-60\lambda+(30\lambda-11)\iota}{1536}\,
      E_\lambda(B_+)\right]
   +\frac{125 P'(B_+)}{512(\lambda-5/6)} .
$$
这里 $Q$ 按 $z=16$ 取值。$K_D''$ 仍要保 (4) 的非齐次 $P'$ 项，并非对最后这个只在单点成立的数值式再求导。

这唯一需要的 Euler 原函数也保留物理 Hasse。写 $b=e^2,\ e^6+s^3=1,\ t=e^3=\sqrt B,\ x=s/e,\ y=t+t^{-1},\ u=x^2$。则 $x^3=t^{-1}-t,\ y^2=u^3+4$，求导得 $de/s=-du/(2y)$。原 $h_{\rm phys}=bsP=e^2sP$ 因而给
$$
 d\{tE_{1/2}(t^2)\}=2P(t^2)\,dt
                   =-6h_{\rm phys}\,\frac{du}{2y}.
$$
等式在整个共同函数域成立，不把 $h_{\rm phys}$ 擅自降为只依 $u,y$ 的函数。综合 (2–5)，三个实际列的行列式只用原 $r_0$、两个固定 $V$ 处分支的 $E_{1/2}(B)$ 与 $P'(B)$；后两者均在同一原输入。逐点 $P'$ 单位或相邻列归一单位并不足以推出这个行列式非零。

**来源。** R1500/02 原前缀、R1549 物理第二类列、R1565 三个二同源 CM 标记行。全文纸证。

**复核记录。** root 逐式纸核截断整除与余式次数、Gauss 截尾和 Euler 算子的可逆范围、两个自由列及完整偏置权、相邻式、两个 CM 点的实际导数源与物理椭圆拉回；未运行本地数学程序。三个有限行仅是原完整 P3 的必要条件，有限探针不提升为全素数结论。
