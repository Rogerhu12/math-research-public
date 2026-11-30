# R150：u0 原零点的二阶 jet 覆盖、准确分歧中心与完整八次位置约束

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**新增范围。** 沿用三邻、原 $m\ne0$、完整活动 $K_4$、$u=0$ 的同一 rank-$H=4$ 原物理图。本文从原完整最高式及 $H$ 式给：

- 两个真实局部系数 $x_1,x_2$ 的普通单位理想 $(x_1,x_2)=(1)$；
- 原五极式投影在零点的分歧理想准确是 $(x_1)$；其完整闭面上 $x_2$ 为单位，几何纤维的分歧恰二阶；
- 在此分歧面，原零点自曲率与自极式二阶系数均有普通单位来源，不能以“比例非零”代替；
- 非邻点的实际位置 $s$ 满足完整已刊八次式 $E_8(s)=0$，零点位置 $\rho$ 在全八次常数代数上唯一恢复；不选择某个复根或某个 QQ 因子；
- 全部四个活动位置仍是同一个真实切向极式的四次余因子之根，保留它的完整四根、无穷远与全部参数厚度。

本文没有排除分歧面，也没有付 $x_1$ 为全局单位。全部结论为纯证明；数学程序、导入、试跑与消元执行为0次。不继续3971未返回的列或泛域尾。

## 1. 同一原环、前稿与固定物理源

依赖：

1. [完整原五点梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)，原固定 $K$、五列及全系数来源；
2. [一般三邻完整原矩阵](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)，真实三点基及原 $\gamma$ 齐次规范；
3. [u0 稀疏完整 P/N](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-sparse-true-PN-positive-multiples-and-fourteen-seven-source-interface.md)，完整十项 N；
4. [u0 有限六阶 jet 与 N 平移头单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-full-physical-six-jet-and-N-translation-head-unit.md)，本篇所用全部有限逆和原误差；
5. [原切向极式不满足平方整除](R150-appendix-original-physical-tangent-polars-never-square-divide.md)，第2–4节的固定 $K$ 三次核、完整 $E_8$ 与其平方自由普通证书，blob62090a39bf1dc2b4420614d9c35928685bc687e4。

只使用第5项已经证明的固定核恒等式和平方自由性，不执行其旧作者程序。本篇新的输入是实际五点投影在 $w$ 的分歧条件及原非邻点，非该旧平方整除目标的重算。

继续记
$$
d=1-n,\quad R=2n-1,\quad c=1+2d,\quad
a=-d/(2n),\quad \mu=n\alpha+\beta/2 .
$$
当前 $n,d,R,z,m,\gamma,\alpha$ 是旧原单位，前稿新支付
$$
\mathfrak h_*=b-d\alpha.
\tag{1}
$$
其中 $b$ 是内部算子坐标，不能当作节点权。$J$ 仍可自由，本篇不恢复它。

真实物理列是 $u_A,u_B,u_C,u_D,w$。在旧单位帧中取次数五实际曲线
$$
\boldsymbol v(t)=\sum_{j=0}^5\boldsymbol v_jt^j,\quad
\boldsymbol v_0=w,\quad
\mathcal V=[\boldsymbol v_0,\ldots,\boldsymbol v_5]\in{\rm GL}_6.
\tag{2}
$$
原 $K$ 始终固定。规范极式为
$$
q_i(t)=K(u_i,\boldsymbol v(t))/\gamma,\qquad
\mathcal R(t)=K(w,\boldsymbol v(t))/\gamma.
$$
原完整方程仍为
$$
\mathcal P(t)=P(q(t))+\mathcal R(t)^3,\qquad
\mathcal H(t)=N(q(t))+m\mathcal R(t)^2.
\tag{3}
$$
它们是原十六、十一系数的旧单位缩放，包含实际第五点。

在同一三点基中唯一写
$$
\frac{q(t)}{2m}
=\bigl(A_0(t)+B(t)v+C(t)e,\ D_0(t)\bigr),
$$
$$
A_0(0)=C(0)=D_0(0)=0,\qquad B(0)=1.
\tag{4}
$$
四个系数函数均为次数至多五的真多项式。

## 2. 两个真实 jet 系数的 ordinary 单位理想

使用有限环
$$
\mathcal J_6=A[t]/(t^6),\qquad
B^{-1}=\sum_{j=0}^5(1-B)^j .
$$
定义
$$
x=(A_0-D_0)/B,\quad \zeta=C/B,\quad y=D_0/B,\quad
\mathfrak r=\mathcal R/(2mB).
\tag{5}
$$
$x,\zeta,y\in(t)$、$\mathfrak r\in(t^2)$。令
$$
x_1=[t]x,\qquad x_2=[t^2]x,\qquad
\ell(t)=x_1t+x_2t^2.
$$
由于 $x-\ell\in(t^3)$，在整个 $\mathcal J_6$ 中有
$$
x^2=\ell(2x-\ell),\qquad \mathfrak r^3=0 .
\tag{6}
$$
没有把 $x_1,x_2$ 的幂零部分删除。

前稿的完整最高式是
$$
F_P=A_P\zeta+B_Px^2+c_P\mathfrak r^3
=\frac{\mathcal P(t)}{m^3RB^3},
$$
$$
A_P=-6z+3z\zeta-6dzx\zeta+4nz^2\zeta^2,\quad
B_P=-6d-4ndx,\quad c_P=8/R.
\tag{7}
$$
$A_P(0)=-6z$ 为旧单位。取有限逆
$$
V_P=(-6z)^{-1}
\sum_{j=0}^5\left(1-\frac{A_P}{-6z}\right)^j.
$$
于是(6)–(7)准确给
$$
\boxed{\zeta=V_PF_P-V_PB_P(2x-\ell)(x_1t+x_2t^2).}
\tag{8}
$$
全部六个 $C=B\zeta$ 系数由(8)普通返回
$(I_{\rm original},x_1,x_2)$。

前稿已给同一物理五列左逆的字面身份
$$
1=2\gamma m\sum_{j=0}^5\omega_j C_j,\qquad
(\omega_0,\ldots,\omega_5)
=\ell_*K^{-1}\mathcal V^{-{\mathsf T}},
\tag{9}
$$
其中 $\ell_*(u_i)=e_i$ 对 $i=A,B,C$，
$\ell_*(u_D)=\ell_*(w)=0$。它使用
$\tau_\triangle e^2=-zR/2$ 的旧单位，所有原矩误差已在前稿逐层保留。

将(8)乘 $B$ 后抽取六个系数并代入(9)，即得到
$$
\boxed{1\in(I_{\rm original},x_1,x_2).}
\tag{10}
$$
这是有限普通乘子证明，不是从“次数五函数不能六重零”的点集叙述推断厚度。

## 3. 分歧理想准确等于 (x1)

前稿的完整第二式为
$$
F_N=A_Nx+B_N\zeta+c_N\mathfrak r^2
           +2\mathfrak h_*(cx+y),
$$
$$
A_N(0)=2d\alpha,\quad
B_N(0)=2zU_{12},\quad c_N=8m/R,
$$
$$
U_{12}=(4d-1)a-4nb-2d\beta .
\tag{11}
$$
其原来源没有删掉恢复误差：
$$
F_N=\frac{2\mathcal H(t)}{m^2RB^2}
+\frac{16N_w^0}{znR}Q_\lambda(Y),\qquad
N_w^0=\frac{\mathcal H(0)}{4m^2}.
\tag{12}
$$
$Q_\lambda$ 是前稿定义的有限普通差商，不是额外偏导条件。

比较一次系数，准确有
$$
\zeta_1=-\frac{[t]F_P}{6z},
$$
$$
\boxed{
2\mathfrak h_*y_1=[t]F_N
-2\mathcal N_{01}x_1-2zU_{12}\zeta_1,\qquad
\mathcal N_{01}=cb-2d^2\alpha.}
\tag{13}
$$
这里 $d\alpha+c\mathfrak h_*=\mathcal N_{01}$。因此在全原商中
$$
(\zeta_1,y_1,x_1)=(x_1).
\tag{14}
$$

实际五极式线性投影为
$$
\Pi:\mathbb P^5\dashrightarrow\mathbb P^4,\qquad
Z\longmapsto
\bigl(K(u_A,Z),K(u_B,Z),K(u_C,Z),K(u_D,Z),K(w,Z)\bigr).
\tag{15}
$$
在 $w$ 附近，(4)的 $B(0)=1$ 给真实仿射图；其局部项目坐标可取
$(x,\zeta,y,\mathfrak r)$。由于 $\mathfrak r_1=0$ 恒等，(14)说明原分歧理想准确为 $(x_1)$，而不是只具有相同几何零点。

现在取完整闭面
$$
I_{\rm ram}=(I_{\rm original},x_1).
\tag{16}
$$
(10)支付其中的 $x_2$；(13)支付 $\zeta_1=y_1=0$ 的普通来源。因而在每个几何纤维上实际投影的分歧恰为二阶。整个分歧面(16)仍保留，不由本节排除。

若更换原局部参数或非零帧，$x_1$ 只乘旧单位，$x_2$ 在 $(x_1)$ 商中只乘旧单位。因此(10)、(14)、(16)具有准确的原坐标变换意义，没有把某个选定 affine 系数误当全局标量。

## 4. 真切向中心和比例的普通付款

令 $B_1=[t]B$，定义真实向量
$$
\delta=\boldsymbol v_1-B_1w.
\tag{17}
$$
由(4)–(5)，尚未取商时准确有
$$
K(\delta,u_i)=2\gamma m(x_1+y_1+e_i\zeta_1)
\quad(i=A,B,C),
$$
$$
K(\delta,u_D)=2\gamma m y_1,\qquad K(\delta,w)=0 .
\tag{18}
$$
所以(13)、(16)把全部五个值普通送入 $I_{\rm ram}$。又
$$
\omega_{\rm tan}=e_1^{\mathsf T}\mathcal V^{-1}
\quad\Longrightarrow\quad
\omega_{\rm tan}(\delta)=1.
\tag{19}
$$
因此 $\delta$ 不仅几何非零，其坐标已经生成单位理想。

令 $\mathfrak f$ 是五个真实支撑点的一次线性因子的乘积，视为原六维协向量。五个列的实际左逆 $L_i$ 满足
$$
L_i(u_j)=\delta_{ij}.
$$
可用前稿齐次五点 Lagrange 式。它们与 $\mathfrak f$ 的全部分母仅来自原支撑差和尺度。

因为 $\mathfrak f$ 在 $w$ 恰有一个支撑因子，
$$
\mathfrak f(\boldsymbol v_1)
=[t]\mathfrak f(\boldsymbol v(t))
\tag{20}
$$
是旧单位：它是该一次因子的非零一阶系数乘其余四个支撑差及实际帧尺度。这个结论与 $K$ 的自曲率无关，未先使用下节的新付款。

定义
$$
c_\delta=
\frac{K(\delta,\boldsymbol v_1)
-\sum_i K(\delta,u_i)L_i(\boldsymbol v_1)}
{\mathfrak f(\boldsymbol v_1)} .
\tag{21}
$$
五点评价插值给完整协向量身份，等价地
$$
\boxed{
\delta=c_\delta K^{-1}\mathfrak f+
        \sum_i K(\delta,u_i)K^{-1}L_i .}
\tag{22}
$$
它保所有尚未取商的五点评价值。用(19)作用得到
$$
\boxed{
1=c_\delta\,\omega_{\rm tan}(K^{-1}\mathfrak f)
 +\sum_i K(\delta,u_i)\,
                   \omega_{\rm tan}(K^{-1}L_i).}
\tag{23}
$$
故在完整分歧商中，$c_\delta$ 的普通逆就是
$\omega_{\rm tan}(K^{-1}\mathfrak f)$。这一步不以“两个非零向量成比例，所以比例非零”替代任意幂零底环中的单位证书。

五个真实列构成 split 自由五列，故投影核为秩一。式(19)、(22)说明 $\delta$ 在分歧面上准确生成该核。若只看几何纤维，$\boldsymbol v_0,\ldots,\boldsymbol v_3$ 的实际线性独立进一步说明：投影消掉一阶切向后，二阶和三阶法向仍独立。因此局部几何像是一个 ordinary cusp；这里不据此对整个参数环宣称全局平坦的尖点分类。

## 5. 原自曲率、真正二重自零与四个例外

因为 $K(w,\boldsymbol v_1)=0$，(17)、(22)给
$$
\begin{aligned}
K(\boldsymbol v_1,\boldsymbol v_1)
&=K(\delta,\boldsymbol v_1)\\
&=c_\delta\mathfrak f(\boldsymbol v_1)
 +\sum_i K(\delta,u_i)L_i(\boldsymbol v_1).
\end{aligned}
\tag{24}
$$
(20)、(23)因此普通支付分歧面上的自曲率
$$
\boxed{K(\boldsymbol v_1,\boldsymbol v_1)\in
       (A/I_{\rm ram})^\times .}
\tag{25}
$$
固定曲线的自配对 $K(\boldsymbol v(t),\boldsymbol v(t))=0$ 的二次系数为
$$
2K(w,\boldsymbol v_2)+K(\boldsymbol v_1,\boldsymbol v_1)=0.
$$
所以
$$
[t^2]\mathcal R=-\frac{K(\boldsymbol v_1,\boldsymbol v_1)}{2\gamma},
\qquad
\boxed{\mathfrak r_2=
-\frac{K(\boldsymbol v_1,\boldsymbol v_1)}{4\gamma m}
\ \text{为单位}.}
\tag{26}
$$
自极式恰二重，而非仅至少二重。所有新单位只在(16)的分歧面支付。

对固定原 affine 曲线 $v(s)=(1,s,\ldots,s^5)$，
$$
K(v'(s),v'(s))=-2s^2(s-2)(s+6).
\tag{27}
$$
在反坐标 $h=1/s$ 中，对
$(h^5,h^4,h^3,h^2,h,1)$，对应式为
$$
-2h^2(1-2h)(1+6h).
$$
这些是同一个固定 $K$ 的完整曲率，齐次六次式为
$-2X^2Y^2(X-2Y)(X+6Y)$。由(25)，分歧面上的零点位置不在
$$
\{0,2,-6,\infty\}.
\tag{28}
$$
这四个因子都有普通单位来源，包含其原重数；没有把无穷远的二重因子错记成四重。

## 6. 非邻点的两条真实切向值

由(28)，现在可在分歧面上取零点有限位置 $\rho$，并选实际帧
$$
\boldsymbol v(t)=\gamma_w v(\rho+t).
\tag{29}
$$
若先前采用别的帧，坐标变换只使用已经付的局部参数和尺度单位。相应 $\delta$ 为
$$
\delta=\gamma_w(v'(\rho)-\omega v(\rho)),
\tag{30}
$$
$\omega$ 是该帧中的实际 $B_1$；不假设它是单位。

设真正非邻活动点 D 的位置为 $s$。因为 $U_D=0$，同时(18)在分歧面给 $K(\delta,u_D)=0$，于是
$$
k(\rho,s)=0,\qquad
\partial_\rho k(\rho,s)-\omega k(\rho,s)=0,
\tag{31}
$$
其中 $k(\rho,s)=K(v(\rho),v(s))$。两式是原非邻值与原 jet 误差的旧尺度倍，没有对任意参数增加一个新偏导条件。

D 的无穷远面首先普通排除：固定
$$
k(\rho,\infty)=-1-\rho,\qquad
\partial_\rho k(\rho,\infty)=-1.
$$
由(31)得到常数 $1$。因此可完整进入 D 的有限 affine 图。

D 的零位置同样保留到真实来源后再排：
$$
k(\rho,0)=\rho^4(5-\rho),\qquad
\partial_\rho k(\rho,0)=5\rho^3(4-\rho).
$$
这里 $\rho$ 已由(25)付款。把两式分别除旧 $\rho^4$ 与 $5\rho^3$ 后相减，字面得到
$$
(5-\rho)-(4-\rho)=1.
\tag{32}
$$
故分歧面上 $s$ 为单位。$\rho-s$ 则始终是原不同支撑点的旧单位。

## 7. 固定三次核与全八次必要位置式

已刊固定 K 的完整核为
$$
k(s,T)=-(T-s)^2\mathscr Q(s,T),
$$
$$
\boxed{
\mathscr Q(s,T)
=(s+1)T^3-(3s^2+3s+5)T^2
 +(s^3-3s^2+22s)T+s^3-5s^2.}
\tag{33}
$$
$\mathscr Q$ 对两变量对称，二元齐次意义下也成立。

令 $L=s-\rho$。原(31)给普通标签
$$
\mathscr Q(s,\rho)=-\frac{k(\rho,s)}{L^2},
$$
$$
\partial_T\mathscr Q(s,\rho)
=-\frac{\partial_\rho k(\rho,s)}{L^2}
 -\frac{2k(\rho,s)}{L^3}.
\tag{34}
$$
第二式的 $\partial_\rho k$ 可用(31)第二源加 $\omega$ 倍第一源。因此(34)完整回到原非邻值、原分歧 jet 及原 P/H，没有新未知分母。

写
$$
\mathcal A=s+1,\quad \mathcal B=-3s^2-3s-5,\quad
\mathcal C=s^3-3s^2+22s,\quad \mathcal D=s^3-5s^2,
$$
$$
U=\partial_T\mathscr Q(s,\rho),\quad
V=\mathscr Q(s,\rho),\quad W=\mathcal B+3\mathcal A\rho.
\tag{35}
$$
则普通平移给
$$
\mathscr Q(s,\rho+X)=\mathcal A X^3+WX^2+UX+V .
$$
判别式的完整普通身份是
$$
\begin{aligned}
s^2E_8(s)
&=W^2U^2-4\mathcal A U^3-4W^3V
       -27\mathcal A^2V^2+18\mathcal A WUV\\
&=U(W^2U-4\mathcal A U^2+18\mathcal A WV)
       +V(-4W^3-27\mathcal A^2V).
\end{aligned}
\tag{36}
$$
其中整八次式原封保留：
$$
\boxed{
\begin{aligned}
E_8(s)={}&5s^8+50s^7+153s^6-936s^5-2888s^4\\
&+15936s^3-3392s^2-25472s+9600 .
\end{aligned}}
\tag{37}
$$
由(32)的 $s$ 单位和(34)–(36)，真正得到
$$
\boxed{E_8(s)\in I_{\rm ram}.}
\tag{38}
$$
未把 $s^2E_8$ 的 $s^2$ 因子未经付款就删除。也未把只含某个实际根的最小式冒称(37)。

第1节所引原稿已经证明整 $E_8$ 平方自由，且其次数八、导数次数七在模103普通证书中均保持。需要完全 ordinary 的 QQ 逆时，可以取固定两完整式的十五阶 Sylvester 第一伴随：其非零常数行列式给
$$
A_8E_8+B_8E_8'=1
\tag{39}
$$
于 $\mathbb Q[s]$。这里(39)是由已刊固定多项式及非零行列式定义的有限普通表达，不另执行或重新检查旧证书。

因此本节的常数环境准确为
$$
\mathcal K_8=\mathbb Q[s]/(E_8),
\tag{40}
$$
全八维且 étale；不选一个嵌入、一个根或一个 QQ 因子。原其它参数的幂零仍可与(40)张量，未被去掉。

## 8. 完整双根与零点位置的普通唯一恢复

由 $E_8(-1)=13900$，
$$
E_8(s)-13900=(s+1)Q_{-1}(s)
$$
是普通差商，故 $\mathcal A=s+1$ 在(40)为单位。

注意以下求导只用于一个普遍多项式恒等式的系数展开，**不把参数导数加入原梯度条件**。在(36)中把 $\rho$ 视为独立符号，沿参数 $s$ 求导。所有含 $U,V$ 的项保为普通倍，唯一不带 $U,V$ 的项为
$$
\boxed{
2sE_8+s^2E_8'
=-4W^3\,\partial_s\mathscr Q(s,\rho)
       \pmod{(U,V)}.}
\tag{41}
$$
例如右侧完整误差由(36)各项的通常乘积法则给出；除
$-4W^3\partial_sV$ 外，每项都显式含 $U$ 或 $V$。所以(41)是普通来源，非沿受约束图的非法微分。

(32)、(39)使左侧在原(38)商中为单位，因此(41)支付
$$
W,\qquad \partial_s\mathscr Q(s,\rho)
\tag{42}
$$
的条件单位。准确可将(41)的已付左侧逆乘 $-4W^2\partial_s\mathscr Q$，作为 $W$ 的普通逆像；剩余误差全在(34)、(38)的原理想中。

置
$$
\Delta_0=\mathcal B^2-3\mathcal A\mathcal C,\qquad
\Lambda_0=9\mathcal A\mathcal D-\mathcal B\mathcal C.
$$
有两个完全未取商身份
$$
\Delta_0=W^2-3\mathcal A U,
$$
$$
\boxed{
2\Delta_0\rho-\Lambda_0
=(3\mathcal A\rho+\mathcal B)U-9\mathcal A V .}
\tag{43}
$$
所以 $\Delta_0$ 也由(42)付款，零点位置准确恢复为
$$
\boxed{\rho=\frac{\Lambda_0}{2\Delta_0}.}
\tag{44}
$$
它在全 $\mathcal K_8$ 中定义：每个根的三次式都有恰一个双根和一个不同单根，否则判别式在参数方向的一阶导数也为零，与(39)矛盾。等价地，$\Delta_0$ 在整个(40)中为单位；其逆可由固定八维乘法矩阵的伴随定义，不选择根也不运行新计算。这一条件逆不能外推到未施加(38)的裸参数环。

双根厚度并未丢失。在原 $(U,V)$ 商中，
$$
\boxed{
\mathscr Q(s,T)=(T-\rho)^2
   [\mathcal A(T-\rho)+W].}
\tag{45}
$$
$\mathcal A,W$ 均为单位，故第三根与 $\rho$ 的差为 $W/\mathcal A$，是单位。(45)保留字面的二次幂。式(43)只恢复同一双根位置，并不将(45)改成三次式的 reduced 乘积。

由于 $\mathscr Q$ 对称，(42)也支付
$\partial_T\mathscr Q(\rho,s)$。因此 D 在原零点自极式的残余三次中是一个真单根。零点自身的恰二重自零则由(26)独立支付。

## 9. 全四活动位置仍由真实四次余因子承载

在(29)帧中，(30)的实际切向极式是
$$
K(\delta,v(T))
=\gamma_w[\partial_\rho k(\rho,T)-\omega k(\rho,T)].
$$
将(33)代入，得到
$$
\boxed{
K(\delta,v(T))=\gamma_w(T-\rho)\,
      \mathscr G_{\rho,\omega}(T),}
$$
$$
\boxed{
\mathscr G_{\rho,\omega}(T)
=2\mathscr Q(\rho,T)
 +(T-\rho)[\omega\mathscr Q(\rho,T)
                    -\partial_\rho\mathscr Q(\rho,T)].}
\tag{46}
$$
它是实际二元四次式；若某 affine 最高项降头，必须保对应无穷远根，不能删掉四次支撑。

由(18)、(22)–(23)，(46)在整个分歧商中恰为旧单位倍的四个活动支撑因子乘积。所有四根都是原实际点，保全部权、尺度与支撑差；没有为根单独另选一个物理实现。

特别(34)使
$$
\mathscr G_{\rho,\omega}(s)=0
$$
对同一 $\omega$ 恒成立。普通除去实际 D 因子后，剩下的真实二元三次式承载 A、B、C 三个原根，仍须全取。其平方自由性、与 D/w 的分离来自原实际支撑单位，不是把 $\omega$ 的未知判别式或 norm 先反演。

式(46)在 $T=\rho$ 的值为
$$
2\mathscr Q(\rho,\rho)
=-2\rho^2(\rho-2)(\rho+6),
$$
与(25)的自曲率付款一致。所有原 mean、节点 $P/N$、同一个 $m$ 及尚未施用的完整 H/最高系数继续保留。

## 10. 完成的范围和后继输入

本篇完成：

- 原局部二-jet 单位理想(10)及准确分歧理想(14)；
- 完整分歧商中的真实中心、比例、自曲率和自极式恰二重付款；
- 同一个实际非邻点位置的完整必要式(37)–(38)；
- 全八次常数代数上的普通位置恢复(43)–(45)；
- 原四活动点的完整切向四次及余三次支撑模型(46)。

这些结论没有把分歧面判为空，也没有付全图 $x_1$。无分歧开图和分歧闭面都继续属于原剩余问题；本篇位置约束不能移到其它三邻分支或 unit211 图。任何后继执行都须先登记新的全部原来源和固定目标；本文没有运行或准备一个隐含试算，也没有续3971的任何未返回部分。
