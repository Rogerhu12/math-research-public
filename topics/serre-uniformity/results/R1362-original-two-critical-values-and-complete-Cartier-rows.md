# R1362　实际三挠坐标上的双临界值多项式、两条完整 Cartier 行及第四端的线性输出

2026-11-29。**已证明。** 取 $p=6k-1,\ N=k-1,\ m=3k-1=(p-1)/2,\ M=2k-1$，$p>37$。原固定盖及微分为
$$
 Y^2=X^3+4,\quad Z^2=X^3+16,\quad T=X^3,\qquad
 \omega_1=dX/Y,\quad\omega_2=dX/Z,\quad\omega_3=dX/(YZ).
$$
R1348 的 $F_1=XYA(T)/4$ 满足 $dF_1=\omega_1$。以下 $\mathcal B(z)$ 是新的次数 $m$ 多项式；它和 R1354.20 中由 $F_1^2$ 所取的 $B(T)$ 是不同的输入。本文将原 $e$ 及 $e=0$ 时原 $K_4$ 分别读为 $\mathcal B^2,\mathcal B^5$ 的无附加权系数，并留住第二个实际角色的全部系数。

## 1. 标记、全部原函数及两个临界值

取 $X_*^3=-16$ 的唯一 $\mathbf F_p$ 根，选 $Y_*^2=-12$，则 $Y_*^p=-Y_*$，因为 $p=2\bmod3$。$P=(X_*,Y_*)$ 是 R1359.7 的 $E_4$ 三挠；其上 $Z=0$。置
$$
 w=Z/Y,\quad z=w^2=(T+16)/(T+4),\quad
 \alpha=X_* /(4Y_*),\quad g=\frac{X_*Y}{Y_*X},\quad
 G=-\alpha g=\frac{X_*^2}{48}\frac{Y}{X}.
$$
$G$ 在 $\mathbf F_p$ 核心模型上，$G^p=\alpha g^p$。定义
$$
 \mathcal B(0)=0,\qquad \mathcal B'(z)=(1-z)^N(1-z/4)^M,\qquad
 \deg\mathcal B=m .
$$
该原函数逐项只积分至 $m<p$。在 $P$ 上的展开中 $X/X_*=(1-z/4)^{1/3}(1-z)^{-1/3},\ Y/Y_*=(1-z)^{-1/2}$，取在零为一的根；这是由两个曲线方程及 $T=-16(1-z/4)/(1-z)$ 得到的实际代数函数。直接求导，
$$
 dX/Y=\alpha(1-z/4)^{-2/3}(1-z)^{-5/6}dz=G^p\mathcal B'(z)\,dz .
$$
末式用 $g=(1-z)^{-1/6}(1-z/4)^{-1/3}$、$N+5/6=p/6$、$M+2/3=p/3$，先在所标局部环核验即给整个函数域等式。

$F_1/G^p$ 是常数单位乘
$T^{2k}A(T)/(T+4)^m$，因 $X^{p+1}=T^{2k},Y^{p-1}=(T+4)^m$；换成 $z$ 后是 $(1-z/4)^{2k}(1-z)^NA(T)$ 的常数倍，为次数至多 $m$ 的多项式。在 $z=4$ 至少有 $2k$ 阶零。其导数为 $\mathcal B'$，所以全函数和两个微分精确为
$$
 \boxed{\quad F_1=G^p(\mathcal B(z)-b_4),\qquad
 \omega_2=2G^p\mathcal B'(w^2)\,dw,\qquad
 \omega_3=2G^p\mathcal B'(w^2)\,dw/Y,\quad b_j=\mathcal B(j).\quad} \tag{1362.1}
$$
在 $P$ 有 $g=1$，故 $b_4=-F_1(P)/\alpha=-Y_*^2A(-16)=12A(-16)$。取 R1354 的真实 Hodge 系数 $a,b$ 及 R1359 的 $\upsilon=2^{4N+3},\upsilon^3=2$，得到
$$
 b_4=-4\upsilon(a-7b)\ne0,\qquad b_1=-b_4/2.                    \tag{1362.2}
$$
为核第二个值，将导数从 $1$ 积分至 $4$，置 $z=1+3t$。特征零多项式积分后约化给
$$
 b_4-b_1=3^m(-1)^N 4^{-M}\frac{N!M!}{m!}.
$$
所有分母小于 $p$，$m=N+M+1$。用 $(M+1)\binom mN=m!/(N!M!)$、$M+1=1/3\bmod p$ 以及 R1354.18 的 $a-7b=-(9/4)(-27/4)^N/\binom mN$，得 $(b_4-b_1)/b_4=3/[4^{N+1}\upsilon]=3/2$；因 $4^{N+1}\upsilon=2^{6N+5}=2$。这给包含原标记 $z=0$ 的完整归一。$\mathcal B$ 的有限分歧仅在 $1,4$，指数依次为 $k,2k$，无穷指数 $m$；均素于 $p$。

## 2. 两条整系数行来自两个实际微分

对 $P(z)\in\mathbf F_p[z]$ 置
$$
 \mathscr L(P)(x)=\sum_{h\ge0}[z^{m+1+hp}]P(z)\,x^h .
$$
只取实际次数内的项；$x$ 是输出的平方坐标。在相同 $\mathbf F_p$ 模型上识别 Cartier 目标的变量 $w'$，令 $x=(w')^2$。对额外标量可先在几何完美域用绝对 Cartier；所有最后保留的系数皆属 $\mathbf F_p$，等价于原相对读取。$w$ 是可分变量：$w^2=(T+16)/(T+4)$ 的反演是 Möbius，随后的开根和开立方阶素于 $p$。故 $\mathbf P^1_w$ 的 Cartier 读取在原盖的函数域中准确拉回，非零的有理输出不会在拉回后消失。

对 $1\le r<p$，幂 $w^{2i}dw$ 的 Cartier 槽是 $i=m+hp$，输出为 $(w')^{2h}dw'$。求导的 $(i+1)$ 在每个这样的槽均为 $m+1$，所以
$$
 \mathcal C\big(\mathcal B^{r-1}\mathcal B'(w^2)\,dw\big)
 =\frac{m+1}{r}\mathscr L(\mathcal B^r)(x)\,dw',
$$
这里 $\mathcal B,\mathcal B'$ 都在 $w^2$ 取值。第一读数由 (1362.1) 去掉幂 $G^{pr}$ 后即为这一行，保持所有低幂由 $(\mathcal B-b_4)^{r-1}$ 的二项式逐级消去。

对第二读数，$1/Y=(1-z)^{1/2}/Y_*$。以 $s_0=(1-z)^{1/2}=Y_*/Y$ 为实际平方根，有准确身份
$
 s_0=s_0^{-p}(1-z)^{m+1},\qquad
 \frac1Y=\frac1{Y_*}\left(\frac Y{Y_*}\right)^p(1-z)^{m+1}.
$
所以除去这个逆平方根的非零 $p$ 次幂和常数后，源乘法权恰为 $(1-z)^{m+1}$。对 $i=m+hp$ 和任意 $P$，
$$
 [z^i](1-z)^{m+1}P'
 =(i+1)[z^{i+1}](1-z)^{m+1}P+(m+1)[z^i](1-z)^mP
 =(m+1)[z^{i+1}](1-z)^mP.
$$
因而第二角色的完整输出，去掉上述非零因子后，正是 $(m+1)\mathscr L((1-z)^m\mathcal B^r)(x)\,dw'/r$。

设原 Fourier–Padé 缺陷为 $d$。R1305.1–2 给 $t_{U^m}$ 在原 $R_0=-Q$ 的阶为 $1+3d$。因此 $0\le j<1+3d$ 时原 $R$ 导数及第三类算子 $(D_R+h_Z)^j$ 的全部低项在此均零；$Z$ 先取一般点，故每个 $h_Z$ 系数正则。R1322.2 在原 $\mu=0$ 对两个实际角色分别成立，故其和差给 $\mathcal C(H^j\omega_2)=\mathcal C(H^j\omega_3)=0$。由原 R1348.16 的 $H=(\delta/2)F_1+(2Y/X)^p$ 从 $j=0$ 向上三角消去；须先用低级真实零项才能将两者换成 $F_1^j$。再用 (1362.1) 中的同一平移 $b_4$ 消低项。所以若 $d\ge2$，得到
$$
 \boxed{\quad \mathscr L(\mathcal B^r)=0,\qquad
           \mathscr L((1-z)^m\mathcal B^r)=0\qquad(1\le r\le7).\quad} \tag{1362.3}
$$
两式分别含所有 $m+1+hp\le rm,\ (r+1)m$ 的槽。$r=7$ 用的是第六次原 Picard 插入，来自实际阶至少七；$r$ 的除数不遇 $p$。两行对常数的读取亦都自动为零，因为 $m<m+1$。此处第一行没有外部乘法权，但它仍来自 R1313 的同一输入，不能视为独立新谱。具体置
$
 y=\left(\frac{Y-Y_*}{Z}\right)^2=\frac{Y-Y_*}{Y+Y_*},\qquad
 z=\frac{4y}{(1+y)^2}.
$
若 $C_{1313}(v)=\sum_{i=0}^{M}(-1)^i\binom Mi v^i/(3i+1)$ 是 R1313.1 的准确有限原函数，则
$
 (1+y)^p\mathcal B\!\left(\frac{4y}{(1+y)^2}\right)
       =4y\,C_{1313}(y^3).                                      \tag{1362.3a}
$
因为 $\mathcal B'(z)\,dz=4(1-y^3)^Mdy/(1+y)^p$，两边导数皆为 $4(1-y^3)^M$；左边由 $\mathcal B(0)=0$ 及 $\deg\mathcal B=m$ 为次数至多 $p-1$ 的多项式，右边次数 $3M+1=p-1$，且二者常项均零。这里全部 $3i+1<p$。这一恒等明确了实际有理换元及全部 $p$ 次补偿；本篇新增的是 (1362.1)、两临界值以及下一节原两端的确切读取。

## 3. 原第一及第四端的全部尺度

依 R1354.10 的 $d(F_1F_2)$ 及 R1348.17–18，有
$$
 \mathcal C(F_1\omega_2)=\kappa_e\omega_3',\quad \kappa_e=-4se/\delta,
 \qquad e=0\ \Longrightarrow\
 \mathcal C(F_1^4\omega_2)=\kappa_4\omega_2',\quad \kappa_4=64K_4/\delta^2,
$$
其中 $s^2=-3$ 为原相位。这两个比例在实际适用时皆属 $\mathbf F_p$，也可从源、目标均在该域定义立即验证。首式 $j=0$ 低项已零；第二式使用原 $e=0$ 时 R1348.17 所付全部 $j\le3$ 的零，故在这一行可用 $\mathcal B^4$ 取代 $(\mathcal B-b_4)^4$。分别比较 §2 的 $r=2,5$，将 $G'$ 和目标的 $G^p,\mathcal B'$ 分别作为目标上 $G,G^p,\mathcal B'$ 的同式读取，得到
$$
 \boxed{\quad [z^{m+1}]\mathcal B^2=16\kappa_e/X_*,\qquad
 e=0\ \Longrightarrow\
 \mathscr L(\mathcal B^5)(x)=\frac{23040\kappa_4}{X_*}(1-x/4).\quad} \tag{1362.4}
$$
具体地第一行的右侧为 $2\kappa_e G^{p-2}\mathcal B'/(Y(m+1))$。$g^{p-5}\mathcal B'=1-z/4$，而 $g^3=(1-z)^{-1/2}(1-z/4)^{-1}$，故 $g^{p-2}\mathcal B'/Y=1/Y_*$。$G=-\alpha g$ 且 $(-\alpha)^{p-2}=1/\alpha$，所以 $G^{p-2}\mathcal B'/Y=4/X_*$。第二行的右侧为 $5\kappa_4 G^{p-5}\mathcal B'/(m+1)$；$(-\alpha)^{p-5}=-\alpha^{-4}=2304/X_*$，因 $Y_*^2=-12,\ X_*^4=-16 X_*$。两者用 $m+1=1/2\bmod p$ 即成。$\deg\mathcal B^5=5m$，所以第二式确实只有 $m+1,3m+2$ 两槽，符号和比值均由实际 $\omega_2'$ 支付。特别 (1362.3) 也充分推出 $d\ge2$，由第一行的 $r=2,5$ 和 R1305 的原两端字典即可，不需将每一个必要行另作独立假设。

## 4. 两个低次数分歧商及其真实导数

置 $E_4=(\mathcal B-b_4)/(z-4)^{2k},\ E_1=(\mathcal B-b_1)/(z-1)^k$，它们是次数 $N,M$ 的多项式，且
$$
 (z-1)^kE_1-(z-4)^{2k}E_4=b_4-b_1=3b_4/2 .
$$
相应的两个全局整商为
$$
 U=\frac{(\mathcal B-b_4)^3}{(z-4)^p}=(z-4)E_4^3,\quad \deg U=m-1,\qquad
 V=\frac{(\mathcal B-b_1)^6}{(z-1)^p}=(z-1)E_1^6,\quad \deg V=2p-3 .
$$
在真实分母的 $p$ 次幂导数为零后，
$$
 U'=3(-1/4)^M(1-z)^N E_4^2,\qquad
 V'=6(-1)^N(1-z/4)^M E_1^5.
$$
尤其 $U'(4)=E_4(4)^3,\ V'(1)=E_1(1)^6$ 为单位，因为
$E_4(4)=(-3)^N(-1/4)^M/(2k)$、$E_1(1)=(-1)^N(3/4)^M/k$。两处都没有残余分歧因子。

若 $d\ge2$，由 $\mathscr L(D^p P)(x)=D(x)\mathscr L(P)(x)$ 和 (1362.3)，得到
$$
 \mathscr L(W U^iV^j\mathcal B^\ell)=0\quad
 \big(W=1,(1-z)^m,\quad 3i+6j+\ell\le7\big).
$$
先乘回两个原分母的 $p$ 次幂作多项式身份，再在无零因子的目标多项式环消去，故有极点的逐项替值没有介入。另 $m+3k=p$ 给
$(1-z)^m(\mathcal B-b_1)^3=(-1)^m(z-1)^p E_1^3$，从第二个实际角色亦得
$\mathscr L(E_1^3 U^i\mathcal B^\ell)=0$ 对 $3+3i+\ell\le7$。这保住分歧处整商的首值及全部输出槽。$U'(4)$ 与 $V'(1)$ 是相应多项式的指定非零导数；它们尚未给出 (1362.4) 的第四端系数非零。全文为纸面证明。
