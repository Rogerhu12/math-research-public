# R12. 原首分点的完整 beta 插值与真实 Mellin 阶的有限深度证书

**已证明。** 对 [R6](R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md) 的同一个原有理单位，下面构造整个闭权盘上的刚性解析 beta 函数，算出其完整正整数尾，并与原负权 syntomic 坐标精确比较。对充分大的惰素数 $p>1000$，得到
$
 \boxed{\quad e_J(p)\le3
 \quad\Longleftrightarrow\quad
 \exists a\ge0:\ v_p(D_a)<4(a+1).\quad} \tag{1}
$
这里 $D_a$ 正是 R6 的原联合最高临界值，不是修改过的局部群或另一个 Euler 系统。本结论加强了单个证书所识别的对象，仍未证明这样的证书在无穷多个 $p$ 存在。

## 1. 同一原单位的首分点坐标

令 $q=p^2$、$N=q-1$，取 R6 的严格 Lubin–Tate 坐标 $w$：
$
 [-p]w=-pw+w^q,\qquad [\epsilon]w=\epsilon w\quad(\epsilon\in\mu_N).
$
其对数写成 $Z(w)$，切向为 $w$，并且
$Z=\bar\lambda\ell$、$\lambda=(1+i)^3$、$d\ell=dx/(2y)$。
所有符号属于同一个 $R_*$；没有比较不同曲线的 Fourier 周期。

设
$
 a_n=[w^{n-1}]\frac{d\log R_*}{dw},\qquad
 s=w^N/p,\qquad
 F(s)=\sum_{k\ge0}p^ka_{1+Nk}s^k,
$
$
 L(s)=Z(w)/w,\qquad V(s)=L(s)/(1-s).
 \tag{2}
$
$F(s)\,dw$ 是原微分在
$N^{-1}\sum_{\epsilon\in\mu_N}\epsilon^{-1}[\epsilon]^*$
下的投影。$R_*$ 是原整 norm-fixed 单位，所以全部 $a_n$ 整。其系数域为 $\Phi=\mathbf Q_{p^2}$，原两个字符仍在系数中。

母题的原首分点公式已经证明，下列界仅使用这个严格形式群与实际整单位，因而适用于 R6：
$
 v_p([s^t]L)\ge t-v_p(1+tN),\qquad
 v_p([s^t]L)\ge t/2\quad(t\ge2).
 \tag{3}
$
第二个界对 $p\ge7$ 也直接由第一个界得到：$2\le t\le p$ 时分母为单位；$t\ge p+1$ 时有 $1+tN<p^{t/2}$。后一不等式在 $t=p+1$ 由 $(p+1)p^2<p^{(p+1)/2}$ 成立，其后指数函数相邻项的比 $\sqrt p$ 大于 $(t+1)/t$，故递推保持。
全部第一非零分点满足 $w_0^N=p$，而 $Z(w_0)=0$。微分
$Z([-p]w)=-pZ(w)$ 得 $Z'(w_0)=1-q$。所以
$
 L(0)=1,\quad L(1)=0,\quad V(0)=V(1)=1.
$
若 $V=1+\sum_{n\ge1}v_ns^n$，则
$
 v_n=-\sum_{t>n}[s^t]L,\qquad
 v_p(v_n)\ge(n+1)/2. \tag{4}
$

这里还具有精确的 $F(0)=0$。母题 primitive Mellin 恒等式对任一原 norm-fixed 单位给
$M_{R_*}(0)=(1+p^{-1})a_1$；而 R6 证明
$M_{R_*}=-4M_J$、$e_J\ge2$。故
$
 F_0=a_1=0,\qquad F_k\in p^k\mathcal O_\Phi\quad(k\ge1).
 \tag{5}
$
这不是只模 $p$ 的消失。

## 2. 消去所有权盘极点后的完整函数

定义
$
 b_k(U)=[s^k]F(s)V(s)^{-1-NU}.
$
对 $k\ge1$，令
$
 P_k(U)=\prod_{h=1}^{k-1}\frac{1-U/h}{1-qU/h},
 \qquad P_1=1,
$
并始终将它视为约去共同因子后的有理函数。置
$
 \mathcal B(U)=q b_0(U)+\sum_{k\ge1}b_k(U)P_k(U).
 \tag{6}
$

这一次整个无穷和在闭盘 $|U|\le1$ 刚性解析，不只具有沿 $p^a$ 的逐阶渐近展开。证明如下。令 $K=k-1$。分母中每个 $q\mid h$ 的因子正好与分子的 $h/q$ 因子相消，故
$
 P_k(U)=
 \frac{\displaystyle\prod_{\lfloor K/q\rfloor<h\le K}(1-U/h)}
      {\displaystyle\prod_{\substack{1\le h\le K\\q\nmid h}}(1-qU/h)}.
 \tag{7}
$
分母的每个因子在闭权盘都是 Gauss 单位；其 $U$ 系数被 $p$ 整除。分子的 Gauss 赋值因而给精确界
$
 v_G(P_k)=
 -v_p(K!)+v_p(\lfloor K/q\rfloor!)
 =-\lfloor K/p\rfloor-\lfloor K/q\rfloor. \tag{8}
$

在闭 $s$ 盘 $|s|\le p^{1/4}$ 上，(4) 给
$v_G(V-1)\ge3/4>1/(p-1)$。因此
$V^{-1-NU}=\exp((-1-NU)\log V)$
在这两个闭盘上一致收敛且范数至多一。由 (5) 同样有 $\lVert F\rVert\le1$，故
$
 v_G(b_k(U))\ge k/4. \tag{9}
$
结合 (8)，每个第 $k$ 项的闭盘 Gauss 赋值至少为
$
 \frac{k}{4}-\left\lfloor\frac{k-1}{p}\right\rfloor
              -\left\lfloor\frac{k-1}{p^2}\right\rfloor
 \longrightarrow+\infty\quad(p\ge7).
 \tag{10}
$
这证明 (6) 在 $\Phi\langle U\rangle$ 中收敛，也支付了后续交换取系数与求和。

## 3. 正整数上未截掉的尾恰有一个原范数因子

本节让 $m$ 为任意正整数，$j=Nm$。令
$
 \mathcal L_m=q b_0(m)+\sum_{1\le k\le m}b_k(m)P_k(m),\qquad
 \mathcal T_m=\sum_{k>qm}b_k(m)P_k(m),\qquad
 B_m=\binom{qm}{m}.
$
约分后在 $U=m$ 代值，得到三个范围：
$
 \begin{cases}
 \text{第 }k\text{ 项权}
 =q\binom{qm-k}{j}/B_m,&0\le k\le m,\\
 P_k(m)=0,&m<k\le qm,\\
 P_k(m)=\binom{k-m-1}{j}/B_m,&k>qm.
 \end{cases} \tag{11}
$
第一行在 $k=0$ 指 (6) 中 $q b_0$ 的权。对最后一行，可从未约分乘积中同时删去 $h=m$ 与 $h=qm$ 的相同零因子，剩余阶乘化简；其符号为
$(-1)^{(q-1)m}=1$。所以不存在未经定义的 $0/0$ 代值。

写
$
 A=\sum_{k=0}^m b_k(m)\binom{qm-k}{j}
       =B_m\mathcal L_m/q,
$
$
 K=[t^j](1+t)^{-m-1}F(1+t)V(1+t)^{-j-1}.
$
(9) 允许在 $s=1+t$ 附近逐项展开。由
$\binom{k-m-1}{j}=\binom{qm-k}{j}$（$k\le m$、$j$ 偶），以及中段二项式为零，
$
 K=B_m(\mathcal L_m/q+\mathcal T_m). \tag{12}
$

下面用**同一个原微分**证明这个尾的值。在原点及第一非零分点处，以局部对数 $Z$ 为坐标，记该投影微分在不变框架下的 $Z^j$ 系数为 $h_O,h_T$。它们是
$F(s)dw/Z^{j+1}$ 的相应留数。原点处代入 $s=w^N/p$，映射在原点的次数 $N$ 与 $dw/w=ds/(Ns)$ 中的 $N$ 相消，给
$
 h_O=p^{-m}A.
$
在任一非零分点，令 $t=s-1$。因
$Z=-wtV(1+t)$，同一留数等于
$
 h_T=-p^{-m}K/N. \tag{13}
$
其值与分点的 $\mu_N$ 旋转无关；$j$ 为 $N$ 的倍数是必要的。

R6 的完整范数微分恒等式是
$
 \sum_{T\in E_1[p]}\tau_T^*d\log R_*=[-p]^*d\log R_*.
$
它与 tame 投影交换。取 $Z^j\,dZ$ 的系数，得到
$h_O+\sum_{T\ne O}h_T=(-p)^{j+1}h_O$。
代入 (13) 给 $K=(1+p^{j+1})A$，再代入 (12)，完整尾正是
$
 \boxed{\quad
 \mathcal T_m=p^{Nm-1}\mathcal L_m,\qquad
 \mathcal B(m)=(1+p^{Nm-1})\mathcal L_m .
 \quad} \tag{14}
$
这个证明没有把同一权的传输误作不同权之间的额外非消失约束。

当 $m=p^a$，原首分点低块公式（母题式 (1)）给
$\mathcal L_m=pA_m(R_*)$。也可直接由
$B_m=q\binom{qm-1}{m-1}$、$h_O=p^{-m}A$
代入 R6 的 $A_m$ 定义得到。R6 的同一源满足
$h_{1+Nm}(R_*)=-4J_{1+Nm}$，所以
$
 \boxed{\quad
 \mathcal B(p^a)
 =-4p(1+p^{Np^a-1})D_a.
 \quad} \tag{15}
$
这是每个 $a\ge0$ 的等式，包含 $a=0$。

## 4. 真正负权坐标及阶数识别

式 (6) 也准确给原负权值，而不是任意插值函数。令
$\mathcal E_j$ 为 R10 的原 signed BKT 坐标。对每个正整数 $m$、$j=Nm$，有
$
 \boxed{\quad
 \mathcal E_j=
 -\frac{p^m\bar\lambda^{\,1-j}}{q(j-1)!}
 \int_0^1 s^{m-1}(1-s)^{j-1}F(s)V(s)^{j-1}\,ds
 \quad} \tag{16}
$
及
$
 \boxed{\quad
 \mathcal E_j=
 -\frac{p^m\bar\lambda^{\,1-j}}{q^2}
 \frac{(m-1)!}{(qm-1)!}\mathcal B(-m).
 \quad} \tag{17}
$
(16) 的积分是过收敛幂级数原函数的端点差；没有奇异端点的正则化选择。

为证明 (16)，取 $f=(d\log R_*)/d\ell$，并令 $U_j$ 为其对 $\partial=d/d\ell$ 的 $j$ 次原函数，每次在 $O$ 取常数零。原函数都在开形式盘解析：一次积分只使第 $n$ 项失去 $v_p(n)$，不改变收敛半径。R10 的 Fourier 核为
$\exp(x\ell/\Omega_B)$，其中
$\Omega_B=(\bar\lambda\Omega_{*,p})^{-1}$。Fourier 微分规则给
$\mu_f=(x/\Omega_B)^j\mu_{U_j}$。
单位群限制及原有限加性正交性因而给
$
 \mathcal E_j=-\mu_{U_j}(1_{\mathcal O_\Phi^\times})
             =q^{-1}\sum_{T\in E_1[p]}U_j(T).
$
这里使用 R10 的原 signed 分布；$j\equiv0\bmod N$ 保证先投影与否相同。

因为 $\ell(T)=0$、$j$ 偶，重复积分给
$
 U_j(T)=-\frac1{(j-1)!}\int_O^T\ell^{j-1}d\log R_*.
$
所有非零第一分点是 $w_0$ 的 $\mu_N$ 旋转。旋转求和恰将微分变成 $N F(s)dw$。再用
$\ell=\bar\lambda^{-1}w(1-s)V$ 与
$w^{Nm-1}dw=p^ms^{m-1}ds/N$，便得到 (16)。

把 $F(s)V(s)^{j-1}=\sum b_k(-m)s^k$ 代入。初等 beta 恒等式
$
 \int_0^1s^{m+k-1}(1-s)^{j-1}ds
       =\frac{(m+k-1)!(j-1)!}{(qm+k-1)!}
$
对各项适用，积分收敛由 (9) 的过收敛性支付。相对 $k=0$ 的比例在 $k\ge1$ 时恰为 $P_k(-m)/q$。这就给 (17)，其中所有常数与符号明确。

以下阶数识别实际上只需正权公式 (15)，无需假设某个 Fourier 周期的 $U$ 次幂在闭盘解析。R6 已给
$
 D_a=H_aM_J(p^a),\qquad H_a\longrightarrow p,\qquad
 v_p(D_a)=ae+v_p(C_e)\quad(a\gg0),
$
其中 $e=e_J$、$C_e=p[U^e]M_J$。结合 (15) 与 $\mathcal B$ 的刚性解析性，
$
 \operatorname{ord}_0\mathcal B=e,\qquad
 [U^e]\mathcal B=-4pC_e. \tag{18}
$
严谨地，(15) 的值最终非零；两个非零解析函数在 $p^a\to0$ 上的赋值斜率必须相同，而首项极限给第二式。特别地
$\mathcal B_0=\mathcal B_1=0$；无条件有
$\mathcal B_2=-4pC_2$，若这项为零，则
$\mathcal B_3=-4pC_3$。
不在二阶非零时任意识别两函数的三阶项。

## 5. 整个闭盘的五位系数界

这一节取 $p>1000$，另照前文删去固定标记的有限例外。证明
$
 \mathcal B_2\in p^3\mathcal O_\Phi,\qquad
 \mathcal B_3\in p^4\mathcal O_\Phi,\qquad
 \mathcal B_n\in p^5\mathcal O_\Phi\quad(n\ge4). \tag{19}
$
后一个断言对所有次数成立，不是截断到 $n<p$。

先处理 $k\le40$。对 $1\le n\le40$，(4) 中的尾取
$n<t\le82$ 时，$1+tN\equiv1-t\not\equiv0\bmod p$，
故 (3) 给赋值至少 $t\ge n+1$。其余 $t\ge83$ 的赋值至少
$t/2>41\ge n+1$。于是
$
 v_p(v_n)\ge n+1\quad(1\le n\le40). \tag{20}
$
有限次数的乘法展开给
$
 v_p([s^n](V^{-1}-1))\ge n+1,\qquad
 v_p([s^n]\log V)\ge n+1\quad(1\le n\le40).
$
因为形成次数至多40的对数项仅有分母 $1,\ldots,40$，均为 $p$ 单位。$l$ 个正次数的 $\log V$ 相乘，若总次数为 $d\le40$，其赋值至少为 $d+l$。

结合 $F_0=0$、$F_i\in p^i\mathcal O_\Phi$，从
$
 b_k(U)=[s^k]FV^{-1}\exp(-NU\log V)
$
得到
$
 [U^l]b_k=0\ (l\ge k),\qquad
 v_p([U^l]b_k)\ge k+l\ (0\le l\le k-1,\ k\le40).
 \tag{21}
$
这里指数级数中的 $l!$ 也是单位，因为实际有 $l\le k-1\le39$；
没有对所有 $l$ 假设 $l!$ 为单位。

当 $k\le40$，$P_k$ 的分子是次数至多 $k-1$ 的整多项式。
分母的逆展开中，每增加一次 $U$ 就有一个 $q/h$，其赋值为二。
所以对**所有** $t\ge0$，
$
 v_p([U^t]P_k)\ge2\max(0,t-k+1). \tag{22}
$
令 $n=l+t$。直接分成 $t\le k-1$ 与 $t\ge k$ 两种情形，得到
$
 k+l+2\max(0,t-k+1)\ge n+1.
$
(21)–(22) 因而给每个 $1\le k\le40$ 的第 $n$ 系数赋值至少 $n+1$，次数 $n$ 不受限制。

对于 $k\ge41$，用整个闭盘的 (10) 即有
$
 v_G(b_kP_k)
 \ge k\left(\tfrac14-\tfrac1{1000}-\tfrac1{1000^2}\right)>10>5.
$
这些项在闭盘上一致被 $p^5$ 整除，故不会影响 (19)。最后 $b_0=0$，这完成全部系数界的证明。

## 6. 有限深度与真实低阶的等价

若 $e\ge4$，则由 (18)、(19)
$
 \mathcal B(U)\in p^5U^4\mathcal O_\Phi\langle U\rangle.
$
在 $U=p^a$ 代值，并使用 (15) 中的单位因子，得
$
 1+v_p(D_a)=v_p(\mathcal B(p^a))\ge5+4a,
$
即
$
 v_p(D_a)\ge4(a+1)\qquad\text{对每个 }a\ge0. \tag{23}
$
反之，若 $e\le3$，R6 的实际首项斜率
$v_p(D_a)=ae+v_p(C_e)$ 在充分大 $a$ 时严格小于 $4(a+1)$。
两方向合起来正是 (1)。

事实上 (14) 对任意正整数 $m$ 成立。若按同一公式定义
$$
 A_m(R_*)=\frac{p^{m-1}h_{1+Nm}(R_*)}{\binom{qm-1}{m-1}},
$$
则仍有 $\mathcal L_m=pA_m(R_*)$。所以 $e\ge4$ 还强迫
$$
 v_p(A_m(R_*))\ge4(1+v_p(m))
 \quad\text{对全部正整数 }m.
$$
这里不要求该二项式是单位；这是精确等式与整 $\mathcal B$ 的结论。

结合 R11，(1) 也等价于同一原 signed 积分
$p^{-p^a}W_{Np^a}$ 的最终赋值斜率至多二。
结合 R2/R6 的通常群比较，一个满足 (1) 的有限深度确实给至少一条原曲线的整个通常主部有限。**没有反过来宣称通常主部有限必定有 $e\le3$**；(1) 识别的是特定 Mellin 函数的阶。

同样可以精确检出二阶。由 (19)，若 $e\ge3$，则
$\mathcal B\in p^4U^3\mathcal O_\Phi\langle U\rangle$，所以每个
$a$ 都有 $v_p(D_a)\ge3(a+1)$。反向仍用首项渐近，得到
$$
 \boxed{\quad e=2\quad\Longleftrightarrow\quad
       \exists a\ge0:\ v_p(D_a)<3(a+1).\quad} \tag{24}
$$
若一个原值满足这个严格阈值，次数至少三的尾在
$\mathcal B(p^a)$ 中的赋值至少 $4+3a$，故
$$
 v_p(C_2)=v_p(D_a)-2a.
$$
若已知 $C_2=0$，一个低于 $4(a+1)$ 的原值同样给
$e=3$ 及 $v_p(C_3)=v_p(D_a)-3a$。
这些都允许非单位首系数。

可以从两层原读数恢复低阶的严格精度。令
$
 Y_a=\mathcal B(p^a)/p^{2a}
     =-4p(1+p^{Np^a-1})D_a/p^{2a}.
$
由 (19)
$
 Y_a=\mathcal B_2+\mathcal B_3p^a+O(p^{2a+5}),
$
故
$
 \frac{pY_a-Y_{a+1}}{p-1}
       \equiv\mathcal B_2\pmod{p^{2a+6}},\qquad
 \frac{Y_{a+1}-Y_a}{p^a(p-1)}
       \equiv\mathcal B_3\pmod{p^{a+5}}. \tag{25}
$
两式的误差直接逐次项检查：第一式消掉三次项，次数至少四的因子
$p-p^{n-2}$ 又贡献一个 $p$；第二式的
$(p^{n-2}-1)/(p-1)$ 为单位。这些均为实际原值的等式或同余，没有未知周期倍数。

## 来源、查重与准确剩余问题

本会话 R6（119d0638ea05bfd790c5c394cc003e88db9a684e）、R10（bc323c5548b98e38ef65ee446fea126083879ef7）、R11（12f54ee01bbd58a81d425e310d89044985f7d547）给原函数、Mellin 最小阶、周期与 signed 积分。

母题以下已登记证明在公库读点 12f54ee01bbd58a81d425e310d89044985f7d547 又读全文，沿用其明确的严格形式群归一化：

- [原首分点 Taylor 展开](../../../rank2-sha-infinitely-many-p/results/R1082-the-genuine-arithmetic-point-taylor-expansion-of-the-complete-supersingular-elliptic-unit-on-its-first-division-disk.md)，blob ef9de31571b381ab68193bb349ed149dbd06df38，特别 “The exact normalization and first division trace” 和式 (1)。该文给逐阶渐近，未断言完整形式 Taylor 级数有正半径。
- [原 primitive Mellin 矩与有限零阶](../../../rank2-sha-infinitely-many-p/results/R1082-the-primitive-supersingular-mellin-moment-and-the-finite-order-of-the-original-arithmetic-zero.md)，blob b051c896f22d3149f949eace38dadd1f5d47a1a9，特别有限加性正交、式 (1)–(2) 和原尺度。
- [权 $p^2$ 与原二阶首位](../../../rank2-sha-infinitely-many-p/results/R1082-the-value-of-weight-p-squared-and-the-leading-digit-of-the-true-arithmetic-point-second-derivative.md)，blob e8754e1da56da20fbd696962e85fd081734905be，给原单首位比较；不与本文整个闭盘系数界混同。

有限证书作为一般逻辑已有母题其他 ordinary 对象的先例。本文新增的是同一 R6 源的 (6)、(14)、(16)–(19)、(23)，不主张这种证书思想首次出现。

主目标仍要求无穷多个研究素数上存在 (1) 的实际深度，或另给直接的原通常群证明。完整尾 (14) 是同一权的原范数传输；其极高整除本身不会对低块产生上估值。公式 (24) 是检出工具，不能把有限次数数值检出当成无穷素数论证。
