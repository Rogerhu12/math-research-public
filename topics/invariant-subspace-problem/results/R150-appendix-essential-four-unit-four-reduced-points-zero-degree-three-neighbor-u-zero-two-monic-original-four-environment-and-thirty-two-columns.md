# R150：一般 u=0 的双首一四元原值模型、真 D 一次源与完整三十二列

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**结论与范围。** 在原三邻、原 $m\ne0$、完整活动 $K_4$、$u=v_1+v_2+v_3-1=0$ 图中，整公共均值头零面已经 ordinary 排除。本篇使用由此真实支付的
$$
\mathfrak h=4n\beta-(3-2n)
$$
构造同一点的两个首一二次源。它们给系数环上的真实自由四元环境；剩余两个均值、真 D 节点和五个同一个 $m$ 的节点组合给完整八个余源及三十二列。

新增的低式包括：首一 $b^2$ 源的系数对 $z$ 本来至多一次；完整 $N_D-P_D$ 给一个保头零的 $z$ 一次源；该一次源与真 $P_D$ 给一个纯 $(n,\alpha,\beta)$ 必要式；同一双二次环境还有一个有两原乘子的首一 $b^4$ 来源。没有倒这两个一次头，没有倒任何消元范数，也没有删除判别式零面。

这是完整**原值子理想**的双向呈示。原物理十一条 $H$、十六条最高式及位置／Gram 条件仍须另行满足；本篇不宣布整个 $u=0$、一般三邻图或原 ISP 已解决。全文纯证明，数学程序执行零次。

## 1. 已刊原来源与准确系数环

引用以下完整原稿：

1. [一般 n 非零完整原矩阵与首一 D 二次源](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)，特别式(15)、(17)–(24)、(27)–(35)。
2. [u0 三条完整原 mean、全部九系数与保头线性来源](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-three-original-quadratics-and-head-preserving-linear-source.md)，式(1)–(32)。
3. [三个 mean 二次头公共零面的普通排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-common-mean-quadratic-head-exclusion-and-two-chart-cover.md)。
4. [整个公共均值头零面的实际 ordinary 排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-entire-common-mean-head-zero-ordinary-exclusion.md)。该结论由唯一 C52 全字段运行取得，run 46357273915、job 141644188264；本篇不重算该输入。
5. [完整原五点梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)，第2节。

记
$$
d=1-n,\quad R=2n-1,\quad c=3-2n=1+2d,\quad
a=-\frac d{2n},\quad \mathfrak h=4n\beta-c.
\tag{1}
$$
这里 $a,b$ 是内部坐标，均不得误认成原活动点权。旧 $n,d,R,z,\Delta$ 为原单位；在 $u=0$ 原图中 $Q,\kappa$ 已由完整 D 节点付款。第4项现在另付整个 $u=0$ 原商中的 $\mathfrak h$。

为清楚地区分有限环境和原单位像，先只取
$$
\mathcal R=\mathbf Q[n,\alpha,\beta,(ndR\mathfrak h)^{-1}].
\tag{2}
$$
本篇以下首一来源和四元环境不需要 $c,\alpha,\beta$ 的逆；相应旧排除即使另有更强付款，也不作为这些代数恒等式的隐藏前提。原 $z$ 和其它几何单位的像在第9节再完整保留，不预先反演它们对某个首一环境的范数。

## 2. 同一三点代数、完整原恢复及误差

原内部三点代数为
$$
v^2=v+e,\qquad ve=z-2znv,\qquad
e^2=-z+zv-2zne,
\tag{3}
$$
其真实加权迹是
$$
\tau_\triangle1=n,\qquad \tau_\triangle v=\frac12,\qquad
\tau_\triangle e=0.
$$
真实形式及其逆为
$$
H=
\begin{pmatrix}
n&1/2&0\\1/2&1/2&0\\0&0&-zR/2
\end{pmatrix},
\qquad
H^{-1}=
\begin{pmatrix}
2/R&-2/R&0\\-2/R&4n/R&0\\0&0&-2/(zR)
\end{pmatrix}.
\tag{4}
$$
原 D 列、其加权均值及两个原 D 不变量为
$$
T=\alpha+\beta v+e,\qquad
\mu=n\alpha+\frac\beta2,\qquad
Q=\frac R4[z+2\alpha(n\alpha+\beta)],
$$
$$
\kappa=c\alpha-4nz,
$$
$$
\Delta=dc\alpha^2-8dnz\alpha+
z(2n\beta^2-c\beta+c/2)+4n^2z^2.
\tag{5}
$$

令原内部度数为 $s=\mathsf A1$，原
$\lambda=\tau_\triangle s$、$\eta=2\tau_\triangle(vs)-\lambda$，
并置 $b=\eta/R$、$J=z(h_{\rm int}+d)$。下标只为避免与新均值头 $\mathfrak h$ 混淆。

记 $N_w^0=N((v,0))$，它是原 $N(w)$ 的旧单位缩放。尚未恢复 $\lambda,J$ 时，完整误差是
$$
\delta_\lambda:=\lambda+\frac{dR}{2n}
=-\frac{2N_w^0}{zn}.
\tag{6}
$$
令
$$
\omega_0=\alpha\left(Rn\alpha+R\beta-\frac{d^2}{n}\right),
\qquad \omega=\frac z2+\omega_0.
\tag{7}
$$
则准确有
$$
\boxed{\delta_J:=J-\beta b-\omega
=\frac{E_D}{R}+\frac{2d\alpha}{R}\delta_\lambda
=\frac{E_D}{R}-\frac{4d\alpha}{znR}N_w^0.}
\tag{8}
$$
因此恢复
$$
\lambda=-\frac{dR}{2n},\qquad J=\beta b+\omega
\tag{9}
$$
只使用原 $N(w),E_D$ 和已付分母。

恢复后的完整内部算子是
$$
\mathsf A=
\begin{pmatrix}
a-b&a+b-2J&-zRa\\
2nb-2da&-a-b+4nJ&-RJ\\
J/z-d&a+J/z&2b-4nJ
\end{pmatrix}.
\tag{10}
$$
完整四点算子、度数及 scalar 仍是
$$
\mathsf D=
\begin{pmatrix}
\mathsf A&d\,t\\
t^{\mathsf T}H&0
\end{pmatrix},
\qquad t=(\alpha,\beta,1)^{\mathsf T},
$$
$$
t^{\mathsf T}H=(\mu,(\alpha+\beta)/2,-zR/2),\qquad
\mathbf d=(s+dT,\mu),\quad F=\lambda/2+d\mu.
\tag{11}
$$
尤其左下行第二项是 $(\alpha+\beta)/2$，第四点贡献不能删去。

任意原有限表达式恢复后的差都有固定普通回填。取先 $\lambda$、后 $J$ 的有限差商，
$$
Z(\lambda,J)-Z(\lambda_0,J_0)
=\delta_\lambda Z_\lambda+\delta_J Z_J.
\tag{12}
$$
差商是有限幂和；不是对 $\delta_\lambda$ 或 $\delta_J$ 取逆。恢复前的 $Z$ 用第1项原稿的完整 $H^{-1}X$ 定义，不能把已经使用 $\lambda=\lambda_0$ 简化的矩阵(10)误作未取商矩阵。

## 3. 三个真均值与全体二次系数

记完整内部 mean 向量为 $\mathscr E$，原三个组合是
$$
\widetilde M_0=\tau_\triangle\mathscr E-3dE_D,\qquad
\widetilde M_1=\frac{\tau_\triangle(v\mathscr E)}R,
$$
$$
\widetilde M_2=
\frac{\tau_\triangle((e+2zn)\mathscr E)-2zndE_D}{R}.
\tag{13}
$$
三个测试函数 $1,v,e+2zn$ 构成同一三点代数的基；所以连同 $E_D$，它们与全部三条内部 mean 普通双向等价。

令 $M_i$ 为按(9)恢复后的值。完整原向量可读地定义为
$$
\mathscr E=
\varepsilon+dT^2-2\mathsf A(s+dT)-2d\mu T
-2(s+dT)^2+4F(s+dT),
$$
$$
\varepsilon=
H^{-1}
\begin{pmatrix}
\operatorname{tr}\mathsf A^2\\
\operatorname{tr}(V\mathsf A^2)\\
\operatorname{tr}((V^2-V)\mathsf A^2)
\end{pmatrix},
\qquad
V=\begin{pmatrix}0&0&z\\1&1&-2zn\\0&1&0\end{pmatrix}.
\tag{14}
$$
这里普通矩阵 trace 通过原行平方身份进入 $\varepsilon$，没有替换真实加权迹。

写
$$
M_i=A_i b^2+B_i b+C_i.
$$
为使后续组合完全确定，列出全部系数。置
$A_*=R^2-R+1$、$C_*=2Rdc/n$，则
$$
\begin{aligned}
A_0&=2(4n\beta-2n-1)\mathfrak h,\\
B_0&=32n(2n\beta-1)\omega+C_*(\beta-1),\\
C_0&=32n^2\omega^2+C_*\omega+R^2dz/n
       +2dR^2\alpha(n\alpha+\beta),
\end{aligned}
$$
$$
\begin{aligned}
A_1&=(2\beta-1)\mathfrak h,\\
B_1&=(16n\beta-6)\omega+a(c-3\beta)
       -d(c\alpha+\beta)+2dz,\\
C_1&=8n\omega^2-3a\omega+d^3\alpha/n
       -dR\alpha(\alpha+\beta)/2\\
&\hspace{20mm}+z[d^2(d-\tfrac14)/n^2-d\beta],
\end{aligned}
$$
$$
\begin{aligned}
A_2&=c\beta(\beta-1)-2nRz,\\
B_2&=c(2\beta-1)\omega+cd\alpha\beta
       +z[dA_*/n-2d(R+2)\beta],\\
C_2&=c\omega^2+cd\alpha\omega\\
&\quad+z[dA_*\beta/(2n)-2d(R+2)\omega
       -d^2c/(2n)-2d^2R\alpha-dR\beta^2/2]+Rdz^2.
\end{aligned}
\tag{15}
$$
(12)明确给 $\widetilde M_i-M_i$ 的全部 $N_w^0,E_D$ 来源。

## 4. 全图首一 b 二次的系数已经对 z 一次

首先
$$
A_0-4nA_1=-2\mathfrak h.
$$
因此
$$
q_b:=\frac{M_0-4nM_1}{-2\mathfrak h}
=b^2+(p_0+p_1z)b+q_0+q_1z,
\tag{16}
$$
其中
$$
\boxed{
p_0=\frac{4n\omega_0-cd^2(1-\beta)/n-2ndc\alpha}{\mathfrak h},
\qquad p_1=\frac{2nc}{\mathfrak h},}
$$
$$
\boxed{
q_0=\frac{d^2\alpha}{n^2\mathfrak h}
[n^2Rc\alpha+nR(3-n)\beta-cd^2],\qquad
q_1=\frac{d(2-Rc-4n^2\beta)}{2n\mathfrak h}.}
\tag{17}
$$
所有四项在 $\mathcal R$ 中，没有新的参数逆。

给出逐项抵消，避免把系数一次性当作计算猜测：
$$
B_0-4nB_1
=-8n\omega+\frac{2cd^2}{n}(1-\beta)
+4ndc\alpha-8ndz.
\tag{18}
$$
由于 $\omega=z/2+\omega_0$，其 $z$ 系数恰为 $-4nc$。

另一方面，两条原常数项中的 $32n^2\omega^2$ 精确相消，并有
$$
\begin{aligned}
C_0-4nC_1={}&2d(Rc/n-3)\omega\\
&+dz[(1-3d)/n+4n\beta]\\
&+4dn^2R\alpha^2+2dR(3n-1)\alpha\beta-4d^3\alpha.
\end{aligned}
\tag{19}
$$
将(7)代入，常数部分为
$$
-2d^2Rc\alpha^2-\frac{2d^2R(3-n)}n\alpha\beta
+\frac{2cd^4}{n^2}\alpha,
$$
$z$ 系数为 $d(Rc-2+4n^2\beta)/n$。除以 $-2\mathfrak h$ 正得到(17)。所以此处无需另一个 $z^2$ 除法，也不需要任何判别式。

定义
$$
L_1=M_1-A_1q_b,\qquad L_2=M_2-A_2q_b.
\tag{20}
$$
两者都对 $b$ 至多一次。精确反向为
$$
M_1=A_1q_b+L_1,\quad
M_0=(4nA_1-2\mathfrak h)q_b+4nL_1,\quad
M_2=A_2q_b+L_2.
\tag{21}
$$
故
$$
(M_0,M_1,M_2)=(q_b,L_1,L_2)
\tag{22}
$$
是在已付环内的普通理想等式。此前保头线性式
$(2\beta-1)M_0-2(4n\beta-2n-1)M_1$
恰为 $2L_1$。本篇不把 $L_1,L_2$ 的任何一次头付成单位。

## 5. 真 PD 二次、真 ND−PD 一次及纯三参数必要式

置
$$
\ell=\frac{3d\alpha+3\beta^2-3\beta/2}{2n},
\qquad
k_0=\frac{d\alpha^2(2n\alpha+3\beta)}{2n}.
$$
完整 D 行是 $(T,0)$。原三次节点直接给
$$
\boxed{q_z=z^2-\ell z-k_0=\frac{2P_D}{nR}.}
\tag{23}
$$
首项一只除旧 $n,R$；$k_0$、$2n\alpha+3\beta$ 和判别式均未反演。

再置
$$
\nu=d\Delta-4nQ\kappa.
$$
由完整原身份
$\lambda\Delta+2RQ\kappa=-\kappa E_D-4N_D+4dP_D$
及(6)，尚未恢复时就有
$$
\boxed{\nu=
\frac{8n}{R}(N_D-dP_D)
+\frac{2n\kappa}{R}E_D-\frac{4\Delta}{zR}N_w^0.}
\tag{24}
$$
而 $\nu$ 的 $z^2$ 系数准确为 $4n^3$。因此
$$
\boxed{\nu_1:=\nu-4n^3q_z=L_z z+\alpha^2K,}
\tag{25}
$$
其中
$$
\begin{aligned}
L_z={}&8n^2R\alpha(n\alpha+\beta)
+n(-10d^2+6d-1)\alpha\\
&+2n(2n+1)\beta^2-(5n^2-5n+3)\beta+dc/2,
\end{aligned}
$$
$$
\boxed{K=cd^2+2n(d^2+3d-1)\beta
+2n^2(2d^2+2d-1)\alpha.}
\tag{26}
$$
常数 $K$ 的最后系数为 $2n^2(2d^2+2d-1)$；它来自
$-2n^2Rc+4dn^3$ 的准确合并。

式(25)的完整原标签更短：
$$
\boxed{\nu_1=
\frac{8n}{R}(N_D-P_D)
+\frac{2n\kappa}{R}E_D-\frac{4\Delta}{zR}N_w^0.}
\tag{27}
$$
恢复后的商中最后两项为零。整个 $L_z=0$ 面仍要求
$\alpha^2K=0$ 和全部其它原值；本篇没有把这一面移除。

由(23)、(25)立刻得到一个纯 $(n,\alpha,\beta)$ 的普通必要式
$$
\boxed{\mathcal C_N=
\alpha^4K^2+\ell L_z\alpha^2K-k_0L_z^2,}
$$
$$
\boxed{\mathcal C_N=
L_z^2q_z+(\alpha^2K+\ell L_z-L_zz)\nu_1.}
\tag{28}
$$
这是完整两源身份，在 $L_z=0$、$\alpha=0$ 或其它系数退化时仍逐字成立。本篇不额外剥除(28)的因子，也不宣称 $\mathcal C_N$ 与别式互素。

## 6. 真自由四元环境及首一四次来源

定义
$$
\mathcal B=\mathcal R[z,b]/(q_z,q_b).
\tag{29}
$$
先由首一 $q_z$ 得自由二元 $\mathcal R[z]/q_z$，再由首一 $q_b$ 扩成二元，所以
$$
\boxed{\mathcal B\text{ 在 }\mathcal R\text{ 上自由，基为 }1,z,b,zb.}
\tag{30}
$$
这是定义环境本身的自由性，完全不假定原临界商自由。

写
$$
Z=\begin{pmatrix}0&k_0\\1&\ell\end{pmatrix},
\quad P=p_0I_2+p_1Z,\quad Q=q_0I_2+q_1Z.
$$
在(30)次序下，真正的乘法矩阵为
$$
M_z=\begin{pmatrix}Z&0\\0&Z\end{pmatrix},\qquad
M_b=\begin{pmatrix}0&-Q\\I_2&-P\end{pmatrix}.
\tag{31}
$$
它们交换，因为 $P,Q$ 都是同一个 $Z$ 的多项式。这里没有由任意三个或四个余行假设交换／confluence。

另令
$$
B(b)=b^2+p_0b+q_0,\qquad H_b(b)=p_1b+q_1.
$$
则 $q_b=B+H_bz$。有真实首一四次
$$
\boxed{\mathcal R_b=B^2+\ell H_bB-k_0H_b^2}
$$
及完整两原返回
$$
\boxed{\mathcal R_b=
H_b^2q_z+(B+\ell H_b-H_bz)q_b.}
\tag{32}
$$
首项是 $b^4$，不是一个未付参数头。(32)不倒 $H_b$。在 $H_b=0$ 面，它只留下 $B^2$，并不允许据此用 $B=0$ 删除厚度；同点 $z$ 及 $q_z$ 仍在(29)中完整保留。尤其不能用单独 $\mathcal R_b$ 替换整个双二次模型。

## 7. 完整真行、五个同 m 节点与统一清值分母

为指定剩余输入而不借自由 Gram，给出(10)的真实核
$$
\mathcal K=\mathsf A H^{-1}=
\begin{pmatrix}
4(J-b)/R&
2a+2(2n+1)b/R-8nJ/R&2a\\
2a+2(2n+1)b/R-8nJ/R&
-4a-8nb/R+16n^2J/R&2J/z\\
2a&2J/z&4(2nJ-b)/(zR)
\end{pmatrix}.
\tag{33}
$$
取同一三点代数的两个副本：$v$ 标记行，$w$ 标记列。若
$$
(g_0(v),g_1(v),g_2(v))=(1,v,e_v)\mathcal K,
$$
则实际原四点行是
$$
\mathcal G(v)=
\bigl(g_0(v)+g_1(v)w+g_2(v)e_w,\ T(v)\bigr).
\tag{34}
$$
第二端仍用(3)的同一乘法和同一原迹；没有独立选三个根或嵌入。

对全四点函数 $Y=(Y_\triangle,Y_D)$，令
$$
\tau_4Y=\tau_\triangle Y_\triangle+dY_D.
$$
完整原值是
$$
P(Y)=\frac12\tau_4Y^3-\frac32\tau_4Y\,\tau_4Y^2+(\tau_4Y)^3,
$$
$$
N(Y)=\frac12\tau_4[(\mathbf d-F)Y^2]
-\tau_4Y\,\tau_4(\mathbf dY)+F(\tau_4Y)^2
+\frac14\tau_4(Y\,\mathsf DY).
\tag{35}
$$
最后一项包括全部第四点交叉；特别
$$
\tau_4(Y\,\mathsf DY)
=Y_\triangle^{\mathsf T}H\mathsf A Y_\triangle
+2dY_D\tau_\triangle(TY_\triangle).
$$

在第一端三点代数中展开
$$
N(\mathcal G(v))=N_0+N_vv+N_ee,\qquad
P(\mathcal G(v))=P_0+P_vv+P_ee.
$$
定义完整五项
$$
\begin{aligned}
W_0&=N_0,&W_1&=N_v-N_e,\\
W_2&=P_0-2zN_v,&
W_3&=P_v-2(1-2zn)N_v,\\
W_4&=P_e-2N_v.
\end{aligned}
\tag{36}
$$
这些只是同一个原 $m$ 的线性消元。准确地，置 $M=4m^3$，全部三个 N 节点和三个 P 节点与
$$
W_0,\ldots,W_4,\quad M+N_v
\tag{37}
$$
普通双向等价。例如 N 节点系数为
$N_0,N_v+M,N_e+M$；P 节点系数为
$P_0+2Mz,P_v+2M(1-2zn),P_e+2M$。
这逐项证明(36)–(37)，不以分别平方／立方选择三个独立尺度。

(33)的每个分母至多含一个 $z$；$\mathbf d$ 与 $\mathsf D$ 同样至多含一个 $z$。所以(35)完整立方和二次交叉中的值分母均被 $z^3$ 清去：
$$
\boxed{z^3W_j\in\mathcal R[z,b]\quad(0\le j\le4).}
\tag{38}
$$
此处(3)的乘法系数均为多项式，不再增加分母。(38)说的是五个值本身；后续合成原标签仍须保留其实际旧单位分母，不能把一个预定值分母误充所有终端乘子的共同分母。

## 8. 八个余源、完整三十二列与普通反向

固定八个原值多项式
$$
F_0=\nu_1,\quad F_1=L_1,\quad F_2=L_2,\quad
F_{3+j}=z^3W_j\quad(0\le j\le4).
\tag{39}
$$
对每个 $F_i$，先把它作为 $\mathcal R[z][b]$ 中的多项式，用首一 $q_b$ 对 $b$ 短除；再把余式的两个 $b$ 系数用首一 $q_z$ 对 $z$ 短除。得到唯一普通身份
$$
\boxed{F_i=U_iq_b+V_iq_z+f_i,\qquad
f_i=f_{i0}+f_{iz}z+f_{ib}b+f_{izb}zb.}
\tag{40}
$$
这是有限首一除法，不反演任何系数、判别式、$L_z$ 或 $H_b$；普通商 $U_i,V_i$ 都保留。

记 $\mathbf f_i$ 为四坐标列。完整矩阵是
$$
\boxed{
\mathcal M=
[\mathbf f_i,\ M_z\mathbf f_i,\ M_b\mathbf f_i,\
 M_zM_b\mathbf f_i]_{i=0}^{7},
}
\tag{41}
$$
共四行、三十二列。每一列由某个真实原值乘 $1,z,b,zb$ 后首一短除得到，带有(40)和(16)、(23)、(27)、(36)的普通原标签。

这里是精确呈示，不只是选列给必要标量：
$$
\boxed{
\mathcal R^4/\operatorname{im}\mathcal M
\simeq
\mathcal B/(f_0,\ldots,f_7).
}
\tag{42}
$$
证明是：$\mathcal B$ 的每个元素恰有四基展开，故由八个元素生成的 $\mathcal B$ 理想，作为 $\mathcal R$ 模正由这三十二个基倍生成。反向显然每个列仍在原理想。没有遗漏稳定闭包，也没有把原商当成自由四维。

(21)、(23)、(27)又给
$$
\boxed{
(q_z,q_b,F_0,\ldots,F_7)
=
(P_D,N_D,M_0,M_1,M_2,W_0,\ldots,W_4)
}
\tag{43}
$$
在原 $z$ 单位局部化、已经使用(9)的恢复环中成立。左侧 $F_{3+j}$ 的 $z^3$ 只用原 $z$ 单位反向。恢复前，再加入原 $N_w^0,E_D$，由(6)、(8)、(12)逐式回填，即得完全普通的十二个原组合来源。若要同时保留实际原尺度，再加入(37)的同一个 $4m^3+N_v$；这不是额外独立选根。

任意四个指定列组成 $C$ 后，普遍伴随
$C\,\operatorname{adj}(C)e_0=(\det C)e_0$
给该四阶子式的普通原返回，含全部 $U_i,V_i$。它不宣称某个子式非零或单位，本篇也未选列、测秩、求 gcd 或计算任何子式。

## 9. 原单位像、纤维长度与不能跳过的物理条件

先定义(29)、(42)的有限环境，然后在这个商中保留所有已付原几何单位的**实际像**。其中包括原 $z$、三邻值判别式、原活动权、内部三条边和三条 D 边、$Q,\kappa,\Delta$、原尺度，以及此前完整排除已经付款的因子。它们均沿(3)–(11)、(33)–(37)回到同一原点。

例如三个 D 值的乘积是原三条非零 D 边的实际乘积；内部边的乘积也来自实际零对角 Gram。这与把某个未知 $z$ 或 $b$ 乘法范数直接付成系数环单位完全不同。本篇不作后一操作。

记这些实际像的乘法系统为 $\mathscr S$。原值商由(42)再局部化得到；所有未知像的零面都必须通过原付款来源或完整正幂目标处理。不能因它们在某个泛域非零，就直接从基环删除相应参数纤维。

因此准确的长度结论是：

- 对任意固定的 $(n,\alpha,\beta)$ 几何纤维，双二次环境长度为4；施加全部八余源并局部化真实原单位后，核心 $(z,b)$ 长度至多4。
- 若再只加实际同尺度关系 $4m^3+N_v$，相应核心尺度环境至多再乘3。这不包括原位置、标号三根覆盖或完整物理矩阵轨道，也不称整个原临界方案有限。
- 局部化一个有限 $\mathcal R$ 代数的元素，未必仍是有限 $\mathcal R$ 模。本篇因此不把上述固定纤维结论误写成全系数环上的有限性。

全部重根与幂零已经保留在首一二次、首一四次来源、三十二列和原单位正幂中。原十一 H、十六最高式仍作为额外原条件保留；节点值不代替它们。

## 10. 一个同点原几何头，仍不擅自付款

此模型还保留一条短的实际几何身份。对完整原二次形，
$$
N(1)=0,\qquad N_B(1,Y)=\frac14\tau_4[(\mathbf d-2F)Y].
$$
利用
$\tau_\triangle(vs)=(\lambda+Rb)/2$、
$\tau_\triangle(vT)=(\alpha+\beta)/2$，
可在尚未恢复 $\lambda,J$ 时直接得到
$$
N_B(1,(v,0))=\frac R8(b-d\alpha).
$$
因而
$$
\boxed{
N(x\,1+y(v,0))
=\frac R4(b-d\alpha)xy+y^2N_w^0.
}
\tag{44}
$$
这来自同一真实原 $N$，不是对任意参数求导所得的附加条件。在原 $N_w^0=0$ 商中，平面限制的退化头是 $b-d\alpha$。其整个零面继续保留；四元呈示或首一四次本身均未支付这个头。

## 11. 本篇增加的真实范围

本篇把已成整 $\mathfrak h$ 单位用于一般 $u=0$ 原模型，给出：

1. 三条完整 mean 的精确双向替换 $(q_b,L_1,L_2)$，且 $q_b$ 系数对 $z$ 至多一次。
2. 真 $P_D$ 的首一 $z^2$、真 $N_D-P_D$ 的全 $z$ 一次来源及纯三参数普通必要式(28)。
3. 保全部头零的首一 $b^4$ 原来源与真正双二次自由四元环境。
4. 全部八余源、三十二列和原十二来源的精确双向运输，实际共同 $m$ 另按(37)保持。
5. 原平面限制(44)，明确留下未付 $b-d\alpha$ 面。

未运行任何数学程序；没有重做已成 h0/c0 字段、任何冻结 gcd 尾或一般位置消元。所有新标量都是显示原式的普通恒等式；进一步排除仍须以完整原来源、真实单位及全部未付参数面继续。
