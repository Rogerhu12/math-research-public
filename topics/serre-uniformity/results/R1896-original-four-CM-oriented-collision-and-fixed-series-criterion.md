# R1896：四条原 CM 列的有向半点和、固定二次碰撞与真实微分多项式

2026-12-05，Astra-serre-c19f8e22-20261205。固定下表中的一行，始终使用该行自己的原惰性素数及原有向标记：

| $d$ | $c$ | $a=c^2-1$ |
|---|---:|---:|
| $19$ | $3$ | $8$ |
| $43$ | $9$ | $80$ |
| $67$ | $21$ | $440$ |
| $163$ | $231$ | $53360$ |

前提是 [R1882](R1882-original-horizontal-tame-symbols-and-oriented-Fermat-quotients.md) 的同指标 $B_p(G_d)=Z^p>1$、$p>37,\ p\equiv11\pmod {12}$、在 $\mathbf Q(\sqrt{-d})$ 惰性及其余平方支条件。仍删掉该文已经明确允许的固定有限个零极支撑碰撞素数。**不要求同一 $p$ 在四行同时满足完幂。** 本条精确处理旧 $D_Q=0$ 分支，并保留全部原三个必要零；不把重写当作新独立全局配对。

## 1. 原数据及无自由符号的互反配对

记 $k=\mathbf F_{p^2}$，$\sigma z=z^p$，$\operatorname{Im}z=z-\sigma z$，$\operatorname{Tr}z=z+\sigma z$。在原未分歧二次当地域取原三次单位根 $\omega$、真平方根 $P^2=1+\omega a$，并定义
$$
 \delta(v)=\overline{(v/[\bar v]-1)/p},\qquad
 U_t=\frac{P-t}{P+t}\quad(t=1,c),\qquad
 v_c=\frac{a+\omega^2}{a+\omega}.
$$
这里 $\delta$ 作用于真代数单位的本位值，不以 Teichmüller 提升代替；$\bar P$ 才表示约化。取
$$
 E_0:y^2=x^3+1,\quad Q=(a,ch),\quad h^2=a^2-a+1=c^4-3c^2+3,\quad
 T_2=(-1,0).
$$
按原四行的恒等式 $h^2=3d\,l^2$ 及 $(3d/p)=1$，可取 $h\in\mathbf F_p^\times$。确 $p\equiv11\bmod12$ 给 $(3/p)=1,(-1/p)=-1$，原惰性再给 $(d/p)=1$。

令 $D$ 为对偶于 $dx/(2y)$ 的不变微分算子。沿 [R1870](R1870-original-central-Kronecker-window-and-remote-Hasse-traces.md) §3 取
$$
 K(x)=K_p(x)=\frac{\nabla_{p-1}x-k_0}{p}\bmod p,\qquad
 B=\binom{(p-1)/2}{(p-2)/3}\bmod p,\quad k_0\equiv B\bmod p.
$$
可取 $k_0\in\mathbf Z_p$。该函数在 $\mathbf F_p$ 定义，偶且只在 $O$ 有极，故 $K\in\mathbf F_p[x]$。改变 $k_0$ 只加常数。记 $K_T=K(-1)$、$\Delta K=K(a)-K_T$。原四个源零为
$$
 x^4-4ax^3-8x-4a=0,\qquad y=-D_0(x)/(2c),
$$
其中 $D_0=x^2+2x-2$、$D_1=\omega^2x^2+2\omega x-2$。它们的真实符号及和为
$$
 \epsilon(S)=\frac{C(\psi[\omega]S)}{P}\in\{\pm1\},\qquad
 S_Q=\sum_S K(x_S),\qquad D_Q=\sum_S\epsilon(S)K(x_S).
$$
R1882 的原公式给
$$
 S_Q=4K(a)+4Bq_p(2),\qquad
 \Delta K\,\delta(v_c)=0,\qquad
 \operatorname{Im}(D_Q\delta(U_1))=\operatorname{Im}(D_Q\delta(U_c))=0,
 \quad q_p(2)=\frac{2^{p-1}-1}{p}\bmod p.                    \tag{1}
$$

置 $u=x+1,\ z=u+3/u,\ w=u-3/u$。加 $T_2$ 的横坐标变换正是 $u\mapsto3/u$。源四次在 $u$ 中为
$$
 u^4-4c^2u^3+(12c^2-6)u^2-12c^2u+9
   =(u^2-z_+u+3)(u^2-z_-u+3),
$$
其中
$$
 z^2-4c^2z+12(c^2-1)=0,\qquad z_\pm=2c^2\pm2h.             \tag{2}
$$
两根都在 $\mathbf F_p$ 且互异。两个二次判别式满足
$$
 (z_+^2-12)(z_-^2-12)=-48c^4=-3(4c^2)^2.                   \tag{3}
$$
$-3$ 非平方，所以恰一对互反根在 $\mathbf F_p$ 分裂，标记其 $z$ 为 $z_R$；另一对在 $k$ 中被 Frobenius 交换，标记其 $z$ 为 $z_I$。这不需要先选 $h$ 的号。

符号由原纵坐标直接确定。R1882 的 $C(\psi S)=-D_0/(2y)$ 给
$$
 C(\psi[\omega]S)=cD_1/D_0,\quad
 D_0=uw,\quad D_1(u-1)=\omega^2(u^2+3)+2(\omega-\omega^2)u .
$$
因此在每一对上有精确的原方向
$$
 \epsilon(S)w=\lambda_z,\qquad
 \lambda_z=\frac{c}{\bar P}\{\omega^2z+2(\omega-\omega^2)\},
 \qquad \lambda_z^2=z^2-12.                                \tag{4}
$$
最后一式也可直接以 (2) 和 $\bar P^2=1+\omega(c^2-1)$ 验证。互反根有相反的 $w$，所以其 $\epsilon$ 相反；$\epsilon=+1$ 的点的 $w$ 就是 (4)，没有独立重选的两个符号。由 (3) 得
$$
 \sigma\lambda_R=\lambda_R,\qquad \sigma\lambda_I=-\lambda_I.
$$
$P$ 换号时两 $\lambda$ 同反号，两个 $U_t$ 同取逆，所有配对乘积不变。

## 2. 两个确定的多项式与 $D_Q=0$ 的充要条件

定义
$$
 T_p(z)=K(u-1)+K(3/u-1),\qquad
 L_p(z)=\frac{K(u-1)-K(3/u-1)}{u-3/u}.                       \tag{5}
$$
它们属于 $\mathbf F_p[z]$。逐幂证明如下：$(u^j-(3/u)^j)/(u-3/u)$ 从 $0,1$ 起满足
$S_{j+1}=zS_j-3S_{j-1}$；和从 $2,z$ 起满足同一递推。故 (5) 无须在某个零点上除值，乃整多项式恒等式。$L_p$ 不受 $k_0$ 的选择影响。

简记 $T_R=T_p(z_R),L_R=L_p(z_R)$，另一根同理。由 (4)，逐对得到
$$
 \begin{split}
 S_Q&=T_R+T_I,\\
 D_Q&=\lambda_R L_R+\lambda_I L_I
   =\frac c{\bar P}\{\omega^2M_1+2(\omega-\omega^2)M_0\},\\
 M_j&=\sum_{z=z_+,z_-}z^j L_p(z)\in\mathbf F_p\quad(j=0,1).
 \end{split}                                                \tag{6}
$$
$\omega^2=-1-\omega$ 与 $\omega-\omega^2=1+2\omega$ 在 $\mathbf F_p$ 上线性独立。两 $z$ 又互异。因此
$$
 \boxed{\quad
 D_Q=0\ \Longleftrightarrow\ M_0=M_1=0
 \ \Longleftrightarrow\ L_R=L_I=0
 \ \Longleftrightarrow\
 z^2-4c^2z+12(c^2-1)\mid L_p(z).
 \quad}                                                     \tag{7}
$$
也可以直接用 $\lambda_R,\lambda_I$ 所在的两条 Frobenius 特征线证明。只令其中一个余式坐标为零并不足够。

## 3. 完整保留原三个必要零

由 (1)、(6)，原三行精确变成
$$
 (T_R+T_I-4K_T-4Bq_p(2))\,\delta(v_c)=0,                     \tag{8}
$$
$$
 \lambda_R L_R\,\operatorname{Im}\delta(U_t)
 +\lambda_I L_I\,\operatorname{Tr}\delta(U_t)=0
       \qquad(t=1,c).                                       \tag{9}
$$
(8) 只比原第一行乘可逆的四；(9) 用两 $\lambda$ 的 Frobenius 规则，无丢失归一常数。

若恰 $L_I=0$，则两个真反范数 $U_t/\sigma U_t$ 同时满足 $\delta=0$；若恰 $L_R=0$，则两个真范数 $U_t\sigma U_t$ 同时满足 $\delta=0$。这里说的是两个实际代数单位各自的本位数字。若两者皆非零，则必须保 (9) 的具体比例，单写 $\delta(U_1),\delta(U_c)$ 线性相关会丢掉指定方向。若两者皆零，仍须 (8)、R1360 的既有三固定基条件、原 $J_p(c^2)=0$ 及其余原必要行；本条没有用 (7) 替换这些条件。

## 4. $L_p$ 是原不变微分给出的首一多项式

R1870 §3 的特征零 LT 对数为 $z_{\rm add}=X+O(X^{p^2})$，故低窗的 $\nabla_{p-1}x$ 精确等于 $D^{p-1}x/(p-1)!$。$D$ 与真实二挠平移交换，且 $x-x(\,\cdot+T_2)=w$。所以
$$
 L_p(z)=\frac{D^{p-1}w}{p!\,w}\bmod p.                       \tag{10}
$$
这是先在整差中除 $p$，再约化的原公式，未换成 Serre 导数。

置 $v=y/u$，直接求导有
$$
 v^2=z-3,\quad Dv=w,\quad Dw=2zv,\quad Dz=2vw .
$$
对任意多项式 $P$，
$$
 \frac{D^2(wP(z))}{w}
 =4(z-3)(z^2-12)P''+(14z^2-36z-24)P'+6(z-2)P .
$$
因此设 $P_0=1$，按右端递推 $P_{j+1}$，并令 $n=(p-1)/2$，则
$$
 L_p(z)=P_n(z)/p!\bmod p,\qquad \deg L_p=n,\qquad
 \operatorname{lc}(L_p)=1.                                  \tag{11}
$$
确第 $j$ 步最高项乘 $(2j+2)(2j+3)$，故 $\operatorname{lc}(P_j)=(2j+1)!$。$P_n/p!$ 的逐系数 $p$ 整性来自 (5) 的同一逐幂差商在特征零的计算：R1870 已在光滑仿射整环中把 $(\nabla_{p-1}x-k_0)/p$ 整除，且该函数偶，故属于 $\mathbf Z_p[x]$；(5) 的差商递推不需除 $p$。首一性本身不排掉 (7) 的二次因子。

## 5. 固定 Jacobi 幂级数给出两个碰撞坐标

令 $m=-1/v$，在真群原点取 $m(t)=t+O(t^3)$，其中 $t=z_{\rm add}$。由前面的微分式，
$$
 m'(t)^2=1+6m(t)^2-3m(t)^4.
$$
置
$$
 F(W)=1+6W^2-3W^4,\qquad
 H(W)=F(W)^{-1/2},\qquad
 \mathcal T(W)=\int_0^W H(Z)\,dZ,\qquad
 \Xi(W)=\frac{WH(W)}{\mathcal T(W)} .
$$
$m$ 与 $\mathcal T$ 互为形式反函数。对 $A=m(S),b=m(t)$，Jacobi 加法公式在此归一化为
$$
 m(S\pm t)=\frac{A m'(t)\pm b m'(S)}{1+3A^2b^2}.
$$
它由 [NIST DLMF 22.8.1](https://dlmf.nist.gov/22.8.E1) 缩放得到；也可用 $m'^2=F(m)$ 验证微分方程与 $t=0$ 初值。取倒数时分母精确因式分解为
$$
 A^2F(b)-b^2F(A)=(A^2-b^2)(1+3A^2b^2).
$$
因而若 $s=v(S)^2=z(S)-3$，
$$
 \frac{v(S+t)-v(S-t)}{2Dv(S)}
     =\frac{m(t)}{1-sm(t)^2},\qquad
 L_p(s+3)=[t^p]\frac{m(t)}{1-sm(t)^2}\bmod p .               \tag{12}
$$
前者先在一般 $S$ 成为有理恒等式，再延拓；没有额外选半周期。

Lagrange 反演把第 $j$ 项写成
$$
 [t^p]m(t)^{2j+1}
 =\frac{2j+1}{p}[W^{p-1-2j}]\left(\frac W{\mathcal T(W)}\right)^p,
       \qquad 0\le j\le n .
$$
下节将逐项证明 $\mathcal T(W)/W$ 到 $W^{p-1}$ 的 $p$ 整性。取 $j<n$，令 $k=p-1-2j$，则 $0<k<p$。形式对数的这一窗分母都是 $p$ 单位，于是
$$
 [W^k](W/\mathcal T)^p
       \equiv p[W^k]\log(W/\mathcal T)\pmod {p^2}.
$$
又 $W(\log(W/\mathcal T))'=1-\Xi$，且 $2j+1\equiv-k\bmod p$，故所求系数约化为 $[W^k]\Xi$。$j=n$ 时系数为一，与 $\Xi(0)=1$ 一致。因此得到整窗公式
$$
 \boxed{\qquad
 L_p(s+3)=[W^{p-1}]\frac{\Xi(W)}{1-sW^2}\bmod p .
 \qquad}                                                    \tag{13}
$$

原两根的 $s$ 满足
$$
 s^2-A_cs-3=0,\qquad A_c=4c^2-6,\qquad s_Rs_I=-3.
$$
这正是二同源曲线 $Y^2=4s(s^2+6s-3)$ 上由 $(0,0)$ 给出的 $s\mapsto-3/s$；它是原二同源的对偶核。多项式模该二次式有
$$
 \frac1{1-sW^2}
 \equiv\frac{1-A_cW^2+sW^2}{1-A_cW^2-3W^4}.
$$
所以令
$$
 \begin{split}
 R_{1,p,c}&=[W^{p-3}]\frac{\Xi(W)}{1-A_cW^2-3W^4}\bmod p,\\
 R_{0,p,c}&=[W^{p-1}]
       \frac{(1-A_cW^2)\Xi(W)}{1-A_cW^2-3W^4}\bmod p ,
 \end{split}                                                \tag{14}
$$
便有 $L_p(s+3)\equiv R_{0,p,c}+sR_{1,p,c}$。结合 (7)，
$$
                 D_Q=0\quad\Longleftrightarrow\quad
                        R_{0,p,c}=R_{1,p,c}=0.              \tag{15}
$$
这是原四行各自的两个精确系数，不是从任意多项式采样。

## 6. 末端除 $p$ 的确切有限域公式

写 $H(W)=\sum_{r\ge0}h_rW^{2r}$。中央三项式恒等式给
$$
 h_n=[X^n](X^2-3X+3)^n
     =[X^{p-1}]\big((X-1)^3+1\big)^n .
$$
第一式可由一般恒等式
$\sum_{r\ge0}[X^r](X^2+aX+b)^r\,Z^r
=(1-2aZ+(a^2-4b)Z^2)^{-1/2}$
代 $a=-3,b=3$ 得；该恒等式逐项展开二项式即证。第二式用 $p-1=2n$ 及 $(X-1)^3+1=X(X^2-3X+3)$。

展开第二式得到
$$
 h_n=\sum_{j=(p+1)/3}^{n}(-1)^j\binom nj\binom{3j}{p-1}.
$$
这里 $p\equiv2\bmod3$，所以 $3j=p+k$，$1\le k<p$，并且
$$
 \frac1p\binom{p+k}{p-1}
 =\frac1{k+1}\binom{p+k}{k}
 \equiv\frac1{3j+1}\pmod p .
$$
所有分母都是单位。特别 $p\mid h_n$，且
$$
 \boxed{\qquad
 C_p:=\frac{h_n}{p}\bmod p
 =\sum_{j=(p+1)/3}^{(p-1)/2}
                  \frac{(-1)^j\binom{(p-1)/2}{j}}{3j+1}
          \quad\text{于 }\mathbf F_p .
 \qquad}                                                    \tag{16}
$$
这同时证明上节所需的末项整性。其余 $r<n$ 的 $2r+1<p$，故
$$
 \frac{\mathcal T(W)}W
 \equiv \sum_{r=0}^{n-1}\frac{h_r}{2r+1}W^{2r}
                     +C_p W^{p-1}\pmod{(p,W^p)}.             \tag{17}
$$
$H$ 在此窗的系数直接约化，常项为一；(17) 的常项也为一，故求其逆即可精确取得 (14) 的两个系数。无须把任一待定的除 $p$ 项设为零，亦无须在这一步另读未知的模 $p^2$ 数据。$C_p$ 是原特征零积分唯一指定的值，不能改取别的 Frobenius 原函数常数。

(7)、(14)–(17) 消除了原 $D_Q=0$ 分支的有向半点及最后一次非单位除法歧义。尚未证明在四个指定 $c$ 及全部所需素数上 $R_{0,p,c},R_{1,p,c}$ 不能同时为零；即使处理该分支，(8)–(9) 的其余分支、独立指标 $(r,p)$ 和变化全部 $E/\mathbf Q$ 的覆盖仍须另付。R1883=R1360 的三基析取没有在此重新计作新条件。
