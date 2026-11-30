# R150：原零点二次式的线性回填、theta 零面的原二次恢复与 j 等于负二整面排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**登记说明（root，2026-11-30 UTC）。** 本独立补充在 κ 整支关闭前已完成。现[两个完整原必要覆盖互素的整支证明](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-entire-branch-coprime-ordinary-covers.md)已经刊入，θ 与 j+2 子面不再是开放任务。本篇保留先前形成的真实短式和普通来源；正文对自身未闭范围的说明仅界定这一独立子证明，不改变整支已闭状态。

**范围。** 本篇在三邻、原 $m\ne0$、完整活动 $K_4$ 的 $n=0,\kappa=0,\mu=1$ 真恢复商中工作。原定义来自[正确双参数模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-two-parameter-curve-and-original-node-input.md)；原邻值与二次常数单位来自[正向二次恢复及零常数面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-original-neighbor-monic-quadratic-and-zero-constant-face-exclusion.md)。

本篇不改变已登记正向十六源程序或新 C65 全域 FIRST。先把同一个原 $N_w$ 写成完整短式并回到既有原标签，再在 $\theta=0$ 整面得到一个原二次关系。最后用真 mean 排除其 $j+2=0$ 整子面。**整个 $\theta=0$ 面仍未由本篇排空；$j+2$ 只在该面付为单位。** 全文为纯证明，数学程序执行数为零。

## 1. 原四点定义及本篇使用的单位

沿用真实三点代数
$$
K=\mathbb Q(r,t)[x]/(x^3-ax^2-bx-\omega),\qquad e=x^2-ax-b,
$$
$$
x^2=b+ax+e,\quad xe=\omega,\quad
e^2=-a\omega+\omega x-be.
\tag{1}
$$
三点迹 $\tau_\triangle$ 取 $(1,x,e)$ 基的 $x$ 系数；完整四点迹是此系数加 D 坐标。原 D 点权重为 $1$。

参数保持
$$
\delta=1-c,\quad a=2-3c,\quad b=3c\delta,\quad R=bc/\omega,
$$
$$
s=1-r,\quad M=\lambda+1=s^{-1},\quad \lambda=r/s,\quad
h=t/(cs),\quad R=-r^2-4t,
$$
$$
p=(2c-1)\lambda+c/2,\qquad F=1+\lambda/2.
\tag{2}
$$
这里 $c,\delta,\omega,s,M,3-R$ 都已经由原普通来源付款。无须在本篇反演 $\lambda$、$\theta$ 或 $j+2$。

原三点 Gram 为
$$
H=\begin{pmatrix}0&1&0\\1&a&0\\0&0&\omega\end{pmatrix}.
$$
若 $\mathsf A$ 是既刊实际三点内部算子，则
$$
H\mathsf A=
\begin{pmatrix}
\lambda&p+a\lambda&\omega h\\
p+a\lambda&-b\lambda-2\omega h&
a\omega h-bp-(\omega+ab)\lambda/2\\
\omega h&a\omega h-bp-(\omega+ab)\lambda/2&
-\omega(2p+a\lambda)
\end{pmatrix}.
\tag{3}
$$
完整 $\mathsf D$ 的右上列为 $(c,1,0)^{\mathsf T}$、最后一行为 $(1,a+c,0,0)$，因此
$$
d=\mathsf D1=(p+c,M,h,1),\qquad F=\tau d/2.
$$
原二次式是
$$
N(X)=\frac12\tau((d-F1)X^2)-(\tau X)\tau(dX)
+F(\tau X)^2+\frac14\tau(X\mathsf DX).
\tag{4}
$$

设原邻值 $v=U/(2m)$。原前两矩的线性普通恢复给
$$
v=A+\frac12x+\zeta e,\qquad A=3c/4-\omega\zeta^2.
$$
保全部原三矩及同一个 $m$，既刊定义为
$$
T=16\omega^2\zeta^4+32c\delta\omega\zeta^3
+8a\omega\zeta^2-8\omega\zeta+c^2
=-32\epsilon_3/3,
$$
$$
Q=\zeta-2\delta\zeta^2-\ell,\qquad
\theta=1-2\delta\ell.
\tag{5}
$$
$\ell$ 是已付原单位，$Q$ 的完整误差已由原 $F_N$ 常数项、$e$ 项和第三矩返还。$N_w$ 始终指实际完整四点
$$
N_w=N(A,1/2,\zeta,0).
$$
它不是只在三点子空间重定义的二次式。

## 2. 原 N 的完整短式

对任意 $X=(A_0,B_0,C_0,0)$，直接由 (1)、(3)、(4) 得
$$
\boxed{\begin{aligned}
4N(X)={}&(2+3\lambda)A_0^2-c(5+6\lambda)A_0B_0
+6\omega hA_0C_0+3c^2M B_0^2\\
&+\omega[(4-R)+(3-R)\lambda-6ch]B_0C_0\\
&-\omega\delta[2+3\lambda+6ch]C_0^2.
\end{aligned}}
\tag{6}
$$
为明确 D 点并未丢掉，计算中使用
$$
\tau(dX)=MA_0+(p+c+aM)B_0+\omega hC_0,
$$
以及 (3) 的完整二次型；$d$ 中的 $c,M=\lambda+1$ 均包括真实 D 行贡献。例如 $A_0^2$ 的系数是 $M/2+\lambda/4$，$A_0C_0$ 的系数是 $\omega h+\omega h/2$。其余四个系数直接展开给 (6)，只用 $2p+a\lambda=cM$、$b=3c\delta$ 与 $R=bc/\omega$。

将 $A_0=3c/4-\omega\zeta^2$、$B_0=1/2$、$C_0=\zeta$ 代入并保第三矩误差，严格有
$$
\boxed{4N_w-\frac{3\lambda}{16}T=\omega\zeta L_3,}
\tag{7}
$$
其中
$$
\begin{aligned}
L_3={}&\lambda\left[\frac{6-R}{2}-6\delta\zeta-6c\delta\zeta^2\right]
+\frac{4-R}{2}-(2\delta+c/2)\zeta+2\omega\zeta^3\\
&+6h\left[c/4-c\delta\zeta-\omega\zeta^2\right].
\end{aligned}
\tag{8}
$$
常数项之差在 (7) 中恰为零；$T$ 的常数项为 $c^2$，其系数正是 $3\lambda/16$。这也保留了原同一个 $\lambda$，没有引入新的节点尺度。

## 3. 对原 Q 的整余式及全部普通误差

定义
$$
\begin{aligned}
A_1={}&-3(2-c)\lambda-(2\delta+c/2)
+\frac{\omega\theta}{2\delta^2}
-6h\left(c\delta+\frac{\omega}{2\delta}\right),\\
B_1={}&\lambda\left[\frac{6-R}{2}+3c\ell\right]
+\frac{4-R}{2}-\frac{\omega\ell}{2\delta^2}
+6h\left[c/4+\frac{\omega\ell}{2\delta}\right],\\
K_1={}&3c\lambda+\frac{3\omega h}{\delta}
-\frac{\omega}{2\delta^2}-\frac{\omega}{\delta}\zeta,\qquad
L=B_1+A_1\zeta.
\end{aligned}
$$
逐次比较 $\zeta^3,\zeta^2,\zeta,1$，得到精确恒等式
$$
\boxed{L_3=L+K_1Q.}
\tag{9}
$$
再由 $\zeta(1-2\delta\zeta)=\ell+Q$，有完整普通回填
$$
\boxed{
\ell L=\frac{1-2\delta\zeta}{\omega}
\left(4N_w-\frac{3\lambda}{16}T\right)
-Q\,[L+(\ell+Q)K_1].}
\tag{10}
$$
这里只反演 $\delta,\omega,\ell$ 这些原单位。式 (10) 是同一个全正向模块内原 $N_w$ 的明确两系数表达；它并不把 $A_1$ 与 $B_1$ 分别置零，也不增加一个独立来源。

## 4. theta 零面的整个二次常数代数

现在仅在原理想加上 $\theta$ 的整个商中工作。置
$$
u=2\delta\zeta,\qquad j=\frac{\omega}{c\delta^2},\qquad
F_u=u^2-u+1.
$$
$u$ 可直接由下式付为单位，$j$ 由原单位定义：
$$
\boxed{F_u=\theta-2\delta Q.}
\tag{11}
$$
本篇始终保 $F_u=0$ 的整个有理二次代数，不选择两个复根中的任一个。

为避免与原能量 $F$ 混淆，定义新辅助多项式
$$
\mathcal F=1+2j-j(j+2)u,\qquad
\mathcal G=\mathcal F-4j.
$$
把 $\zeta=u/(2\delta)$、$\omega=c\delta^2j$ 代入原 $T$，精确有
$$
\boxed{
T=c(c\mathcal F-4j)+F_u
\left[c^2j^2(u^2+u)+4c^2j(u+1)+2acj\right].}
\tag{12}
$$
所以 $c\mathcal F=4j$；因 $c,j$ 是原单位，$\mathcal F$ 真为单位。又
$$
\delta\mathcal F-\mathcal G=-(c\mathcal F-4j),
$$
故 $\mathcal G$ 也是单位。由真实 $R=3c/(\delta j)$，
$$
\boxed{
\mathcal G R-12=(R+3/j)(c\mathcal F-4j).}
\tag{13}
$$
因而在整个商中
$$
c=\frac{4j}{\mathcal F},\quad
\delta=\frac{\mathcal G}{\mathcal F},\quad
R=\frac{12}{\mathcal G},\quad
\omega=\frac{4j^2\mathcal G^2}{\mathcal F^3}.
\tag{14}
$$
式 (13) 保留全部误差；没有先按点值替换后丢厚度。

再令
$$
C_*=j+2-u,\qquad W_*=(j+1)u+1,\qquad
D_*=j+2-3(j+1)u.
$$
有精确普通恒等式
$$
\boxed{\mathcal G-4=-C_*W_*-(j+1)F_u.}
\tag{15}
$$
由于 $3-R$ 已付，(13) 给
$$
3(\mathcal G-4)=\mathcal G(3-R)+(\mathcal G R-12).
$$
所以 $\mathcal G-4$、$C_*$ 和 $W_*$ 都在此整个商中是原单位。这里是乘积的普通逆来源，未选择一个因子非零的子开集。

## 5. theta 零面上的真 Nw 二次关系

原参数给精确
$$
4chM+\lambda^2+RM^2=0.
$$
结合 (12)–(14)，在整个商中
$$
h=-\frac{\mathcal F(12M^2+\mathcal G\lambda^2)}
        {16j\mathcal G M}.
\tag{16}
$$
所有分母已经付款。定义
$$
A_*=1-(j^2+2j+2)u,\qquad
B_*=j^2+j+1-(3j^2+7j+5)u.
$$
其精确短恒等式为
$$
\boxed{
B_*=C_*D_*-3(j+1)F_u,\qquad
3A_*-B_*=-(j-1)C_*.}
\tag{17}
$$

将 (14)、(16) 代入完整 (8)，仅用 (11)–(13) 约去已列误差，得到
$$
8\mathcal GMu L_3
=24\lambda M A_*+8M B_*
-(36M^2+3\mathcal G\lambda^2)C_*.
\tag{18}
$$
等式 (18) 在已明确的恢复理想中成立；其误差由 $F_u,c\mathcal F-4j$ 和原 (16) 左边生成。代入仅除 $c,\delta,\omega,s,j,\mathcal F,\mathcal G$ 等上述真单位，每次有限代换可用差幂式保完整原乘子，不取根理想。

乘 $s^2=M^{-2}$，再用 (17)，得
$$
8\mathcal G u s L_3
=-C_*\,q_N-24(j+1)F_u,
$$
其中
$$
\boxed{
q_N=3\mathcal G r^2+8(j-1)r
+20-8j+24(j+1)u.}
\tag{19}
$$
结合 (7)，其原来源可明确写为
$$
C_*q_N
=-\frac{64\mathcal G\delta s}{\omega}N_w
+\frac{3\mathcal G\delta s\lambda}{\omega}T
\quad\bmod(F_u,c\mathcal F-4j,\text{原恢复误差}).
\tag{20}
$$
$C_*$ 已由 (15) 付为单位。因此 (19) 是整个 $\theta=0$ 面上的真必要二次关系，来源是同一个完整原 $N_w$ 和第三矩。它没有用 $F_P$ 的单独系数猜测，也没有将两个复根拆开。

(19) 尚未连同其余原节点证明整个 theta 面排空；后续仍须保全这些原式。

## 6. 真 mean 的两个完整短式

为闭合下一整子面，保真四点 mean
$$
\mathscr E=e-2\mathsf Dd-2d^2+4Fd.
$$
记 $E_1=\mathscr E_x$、$E_2=\mathscr E_e$。从完整行核定义
$$
U=-acM-b\lambda-2\omega h,\quad
V=-\frac{RM+\lambda}{2},\quad J=-\frac{cM}{\omega},
$$
$$
R_0=U+px+Ve,\quad R_1=p+\lambda x+he,\quad
R_2=V+hx+Je.
$$
则实际平方均值为
$$
e_\triangle=2R_0R_1+aR_1^2+\omega R_2^2+(x+c)^2.
\tag{21}
$$
最后一项是原 D 点贡献，不能删除。并且
$$
(\mathsf Dd)_e=h(c-p+a)+VM,\qquad
(d^2)_e=2(p+c)h+M^2-bh^2.
$$
因此真 $-2d^2$ 的 $+2bh^2$ 明确保留。完整展开 (21) 及两项后得到
$$
\boxed{
E_1=-2b\lambda M+\frac{c(3c-4)}2
-2bcMh-6\omega\lambda h-6c\omega h^2,}
$$
$$
\boxed{\begin{aligned}
E_2={}&3\omega(R-1)h^2+b[(R+1)M-2]h+2R\delta M^2\\
&-\left[\frac{a(R+1)}2+2\right]M+\frac{a+2}{2}.
\end{aligned}}
\tag{22}
$$
这是原公式的直接恒等式，不是把旧有漏项版本乘一个新比例。

例如 $e_\triangle$ 的 $x$ 系数先化成
$$
6p^2+4ap\lambda-2b\lambda^2
+4\omega h(V-\lambda)+2a\omega h^2+a+2c;
$$
代入原 $\mathsf Dd,d^2,F$ 后得第一式。对 $e$ 系数先保上面显示的 $(\mathsf Dd)_e,(d^2)_e$，再用 $2p+a\lambda=cM$ 和 $V=-(RM+\lambda)/2$ 得第二式。这两条短式全部回到原 mean 标签。

## 7. 整个 theta=0、j+2=0 子面为空

现在再加 $j+2=0$，仍不把任何平方零项删成线性零。由 (12) 有
$$
\mathcal F=-3,\quad \mathcal G=5,\quad
c=\frac83,\quad \delta=-\frac53,\quad
\omega=-\frac{400}{27},\quad R=\frac{12}{5}.
\tag{23}
$$
这些是对 $j+2$ 的普通线性代换与 (12)–(13) 的有单位除法；不需要选择 $u$，整个 $u^2-u+1$ 代数都保留。

由原 $4chM+\lambda^2+RM^2=0$，
$$
h=-\frac{3(5r^2+12)}{160s}.
$$
把这两个原恒等式代入 (22)，精确得到
$$
f(r)=12s^2E_1
=25r^4-100r^3+104r^2-48r+16,
$$
$$
g(r)=-320s^2E_2
=175r^4-800r^3+920r^2-576r+240.
\tag{24}
$$
为使回填可核，令 $K=5r^2+12$，则第一式展开前为
$$
K^2-20rK-16K+320r+64s^2,
$$
第二式展开前为
$$
7K^2-272K+160Ks+2560-2624s+640s^2.
$$
这两式直接给 (24)，没有参数试算。

取固定普通组合
$$
h_3=\frac{7f-g}{4}=25r^3-48r^2+60r-32,
$$
$$
q_2=-\frac{25f+(52-25r)h_3}{4}
=349r^2-680r+316.
\tag{25}
$$
系数矩阵按升幂、固定五列 $(h_3,rh_3,q_2,rq_2,r^2q_2)$ 为
$$
\mathcal S=
\begin{pmatrix}
-32&0&316&0&0\\
60&-32&-680&316&0\\
-48&60&349&-680&316\\
25&-48&0&349&-680\\
0&25&0&0&349
\end{pmatrix}.
\tag{26}
$$
只为证明这个固定整数矩阵的行列式是非零整数，可纯手模 $7$ 化简：
$$
\mathcal S\bmod7=
\begin{pmatrix}
3&0&1&0&0\\4&3&6&1&0\\1&4&6&6&1\\
4&1&0&6&6\\0&4&0&0&6
\end{pmatrix}.
$$
用前两个主元 $3,3$ 作不换行消元，余下三阶块为
$$
\begin{pmatrix}1&0&1\\1&1&6\\0&1&6\end{pmatrix},
$$
其行列式为 $1$。故
$$
\det\mathcal S\equiv 3\cdot3\cdot1=2\pmod7,
$$
所以 $\det\mathcal S\in\mathbb Z\setminus\{0\}$。

这一步给有理域上的 ordinary 常数返回：取 $\operatorname{adj}(\mathcal S)$ 的第一列，得到确切整数多项式 $A(r),B(r)$，次数分别不超过 $1,2$，满足
$$
\boxed{A(r)h_3(r)+B(r)q_2(r)=\det\mathcal S.}
\tag{27}
$$
它不是仅在有限域里排点；非零整数常数在 $\mathbb Q$ 中真可逆，(27) 是原整数矩阵的伴随恒等式。

将 (25)、(24)、(23)、(12)、(11) 逐步代回，所有误差都落在原 mean、原第三矩、原 $Q$、$\theta$ 和 $j+2$ 的普通理想中，所有除数仅为已付单位或非零有理常数。因此
$$
\boxed{1\in (I_{\rm original},\theta,j+2).}
\tag{28}
$$
完整原厚度已经保留；结论是**整个**指定子面为空。等价地，在 $\theta=0$ 的原商中，$j+2$ 是普通单位。它不付一般 theta 非零位置上的 $j+2$。

## 8. 与当前 C65 目标的关系和未付范围

本篇是独立纯原来源，不读取 C65 的某个字段、不挑旧 C51 因子，也不重建冻结的模数/厚化尾。式 (6)–(10) 只明确同一个实际零点二次式；式 (19) 是 theta 面的新低次恢复，式 (28) 是其一个整子面闭合。

已交 C65 全域 FIRST 的源码及支持保持不变。尤其本篇不会把 $\theta$ 付款，不会给整个 theta 面或整个 kappa 面一个预先成功结论。其余真正原 $F_N,F_P$、全部 mean 与其它节点仍须同时满足；普通 ISP 仍未完成。
