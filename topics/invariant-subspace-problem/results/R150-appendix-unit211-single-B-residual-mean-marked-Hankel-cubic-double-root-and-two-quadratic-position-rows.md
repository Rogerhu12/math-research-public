# unit211：一般单 B 余根 mean 的真实 marked 三次双根、两条齐次二次式与全部降头

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明，数学程序执行次数为 0。** 本篇继续同一精确 e2、$H(B)=0$ 原图。前篇已经把原 B mean 普通双向地换成固定 K 的一个位置配对；这里把该配对进一步写成一个真实二元三次在实际 B 的导数。整个三次恒零面、全部最高系数降阶及非约化双根均保留。

固定实际 $A,C,Z,R$，只引入形式支持参数 $T$，定义
$$
n(T)=K^{-1}\operatorname{coef}(a_A^2a_Ta_Ca_Z),\qquad
\Phi_R(T)=C_{n(T)}(R).
\tag{1}
$$
这是旧固定 Hankel 三次 $C_n$ 的直接同源代入，未改变 K。$\Phi_R$ 对 T 是一个整个二元三次，不除首项。保留原几何与完整 $P/N$ 后，原 B mean 恰可换为
$$
\boxed{\Phi_R(B)=0,\qquad \partial_{\rm loc}\Phi_R(B)=0,}
\tag{2}
$$
其中第一式已由旧位置来源给出。等价地，在任一实际 R 帧中可用 $\Phi_R$ 的两个齐次偏导在 B 的值，两者都是 B 的二次式。

## 1. 原来源及形式求导的准确含义

使用：

- [同根三次与完整 P/N 模型](R150-appendix-unit211-one-four-double-contact-same-root-cubic-and-complete-PN-quintic-model.md)，blob 3da43c8664ddb71b8362c3e689d868a55fec0ae6，§2 的固定 $T(n)$ 与 $C_n$、§3–4 的原 cofactor 单位及 $C_n=\upsilon a_RH$。
- [第二原中心与实际 quartic pencil](R150-appendix-unit211-one-four-double-contact-second-original-center-phase-descent-and-third-contact-position-model.md)，blob c43abc1d8415df4ab1ca01ef0589f3000767de85，实际 $n=K^{-1}(a_A^2a_Ba_Ca_Z)$ 与完整三条 H 核来源。
- [一般单 B 两原一 jet 与 mean 的固定 K 配对](R150-appendix-unit211-single-B-residual-original-two-first-jets-and-mean-fixed-K-position-pair.md)，原完整 blob a0acaaaa3fda4492a64e5d282d83830ed9047f46，特别是 (39)–(43) 的完整原理想两向。

第三篇的实际范围是整个 $H(B)=0$，没有加 $x_B=0$。本篇不借零均值面的 Gram 或梯度头单位。权重、原尺度、完整 $P/N$、其它 mean 及所有位置开放条件继续保留。

(1) 的 T 是一个形式位置变量。求导时实际 $A,C,Z,R$、同一 K 和全部系数固定。它不是把原 mean 当作任意参数方向的梯度；后面用显示系数身份把这个形式导数返回真实原 B mean。

令 $\mathcal J$ 表示前篇比较理想：包含 $H(B)$、真实几何恢复误差、全部原 $P/N$ 系数和其余原条件，在本次比较时不先加入 $E_B$。前篇证明
$$
(\mathcal J,E_B)=(\mathcal J,\mathcal K_B),
$$
$$
\mathcal K_B=
\operatorname{coef}(a_Ra_A^2a_Ca_Z)^{\mathsf T}
K^{-1}\operatorname{coef}(a_Ra_B^2a_S^2).
\tag{3}
$$
该两向身份的全部系数均已按原单位付款。

## 2. 固定 Hankel 数据与真实三条 recurrence

取同一个 R 适配帧 $R=[1:0]$，同步运输实际 K。写
$$
n=(n_0,n_1,n_2,n_3,n_4,n_5)^{\mathsf T}
=K^{-1}\operatorname{coef}(a_A^2a_Ba_Ca_Z)
$$
并仍按 $(Y^5,XY^4,\ldots,X^5)$ 排列。旧矩阵是
$$
T(n)=
\begin{pmatrix}
n_0&n_1&n_2&n_3\\
n_1&n_2&n_3&n_4\\
n_2&n_3&n_4&n_5
\end{pmatrix},\qquad
c_j=(-1)^j\det T(n)_{\widehat j}.
\tag{4}
$$
旧原定义
$$
C_n(X,Y)=c_0Y^3+c_1XY^2+c_2X^2Y+c_3X^3
$$
准确给
$$
C_n(1,0)=c_3
=-\det\begin{pmatrix}
n_0&n_1&n_2\\n_1&n_2&n_3\\n_2&n_3&n_4
\end{pmatrix}.
\tag{5}
$$
这个负号固定保留，不把两个规范混用。

令同一真实二次首一化为
$$
H(X,Y)=X^2+h_1XY+h_0Y^2.
$$
原三条完整核行记为
$$
R_0=n_2+h_1n_1+h_0n_0,\quad
R_1=n_3+h_1n_2+h_0n_1,\quad
R_2=n_4+h_1n_3+h_0n_2.
\tag{6}
$$
它们正是 $n(Y^3H),n(XY^2H),n(X^2YH)$。每条都来自同一实际四列空间，而非另加自由 Hankel 条件。

旧 $C_n=\upsilon\,YH$ 的单位倍关系支付 $c_2$。若旧线性式取 $a_R=-Y$，只把该单位倍改号；$c_2$ 仍为原单位。本篇不在四个 cofactor 中另选一个未知非零头：此处 $c_2$ 的支付正来自实际 $H(R)$ 及精确 e2 的同一个旧身份。

## 3. 一个只用旧 cofactor 的真实二阶 minor 逆

为避免与 B 权重混名，临时记
$$
a=n_0,\quad b_0=n_1,\quad c=n_2,\quad d_0=n_3,\quad e=n_4,
$$
$$
u=h_0,\quad v=h_1,\quad
\Delta=ac-b_0^2,\quad
P=b_0R_1-cR_0,\quad Q=b_0R_0-aR_1.
\tag{7}
$$
此处 $a,c,d_0$ 都只是本节矩阵条目，不是原活动权重。

固定的 $c_2$ 是
$$
c_2=\det
\begin{pmatrix}
a&b_0&d_0\\
b_0&c&e\\
c&d_0&n_5
\end{pmatrix}.
$$
直接逐列展开给
$$
c_2=\Delta n_5+e(b_0c-ad_0)+d_0(b_0d_0-c^2).
$$
置
$$
\nu=n_5+ve+ud_0.
$$
由于
$$
P=b_0d_0-c^2-u\Delta,\qquad
Q=b_0c-ad_0-v\Delta,
$$
得到完整普通身份
$$
\boxed{c_2-\Delta\nu=eQ+d_0P.}
\tag{8}
$$
所以旧 $c_2$ 单位给
$$
\boxed{
1=\Delta\,\frac{\nu}{c_2}+\frac{eQ+d_0P}{c_2}.
}
\tag{9}
$$
这已经在原 recurrence 商中支付 $\Delta$。没有假设 $\nu$ 的某个参数表达非零，也没有通过逐点秩选 minor；$(9)$ 包含完整 nilpotent 误差。

## 4. 全部 adjugate 误差，不先取 reduced 商

令
$$
\mathsf H=
\begin{pmatrix}a&b_0&c\\b_0&c&d_0\\c&d_0&e\end{pmatrix},
\qquad
\mathbf h=(u,v,1)^{\mathsf T}.
$$
每个余子式的直接乘法给
$$
\boxed{\operatorname{adj}(\mathsf H)
=\Delta\,\mathbf h\mathbf h^{\mathsf T}+\mathsf E,}
\tag{10}
$$
其中完整误差矩阵为
$$
\mathsf E=
\begin{pmatrix}
uP+cR_2-d_0R_1&vP+cR_1-b_0R_2&P\\
vP+cR_1-b_0R_2&vQ+aR_2-cR_0&Q\\
P&Q&0
\end{pmatrix}.
\tag{11}
$$
例如右上两项来自 (7) 的两条精确短式；左上、正中、交叉项分别由
$cR_2-d_0R_1$、$aR_2-cR_0$、$cR_1-b_0R_2$ 补齐。这说明 (10) 是完整普通系数身份，而非只声明 rank 二后成比例。

同时 $\mathsf H\mathbf h=(R_0,R_1,R_2)^{\mathsf T}$。左乘伴随矩阵并取最后坐标，得到
$$
\boxed{
\det\mathsf H
=\Delta(uR_0+vR_1+R_2)+PR_0+QR_1.
}
\tag{12}
$$
因此旧 marked 值 $\Phi_R(B)$ 已由这三条原行普通返回，完全不需要另算一个 determinant。

## 5. 原 B mean 恰是同一三次的 marked 导数

在当前帧，用形式变量 t 替换简单支持 B：
$$
n(t)=K^{-1}\operatorname{coef}
\bigl((X-AY)^2(X-tY)(X-CY)(X-ZY)\bigr).
\tag{13}
$$
它对 t 仿射线性。令
$$
V=K^{-1}\operatorname{coef}\bigl(Y(X-AY)^2(X-CY)(X-ZY)\bigr),
$$
则字面有
$$
n'(t)=-V.
\tag{14}
$$
定义
$$
\Phi_R(t)=-\det\mathsf H(n(t)).
\tag{15}
$$
由 (5)，这恰是 (1) 的 $C_{n(t)}(R)$，不是另造的数值 cubic。

行列式的一阶多线性展开、(10) 及 (14) 给
$$
\boxed{\Phi_R'(B)=\Delta\,\widetilde{\mathcal K}_B+\mathcal T_E,}
\tag{16}
$$
其中
$$
\widetilde{\mathcal K}_B
=\operatorname{coef}(Ya_A^2a_Ca_Z)^{\mathsf T}
K^{-1}\operatorname{coef}(YH^2),
$$
$$
\mathcal T_E
=\mathsf E_{00}V_0+2\mathsf E_{01}V_1
+(2P+\mathsf E_{11})V_2+2QV_3.
\tag{17}
$$
这一步所有项的符号都来自固定的两次负号：$\Phi=-\det$ 与 $n'=-V$。$K^{-1}$ 的对称性使 (17) 的系数卷积正是所显示的真实配对。

在未取商环中令 $S=-h_1-B$、$H_B=H(B)$，并记
$$
H_B^{\rm fac}=(X-BY)(X-SY).
$$
按首一二次 H 及 $S=-h_1-B$ 的定义，
$$
H=H_B^{\rm fac}+H_BY^2,\qquad
H^2-(H_B^{\rm fac})^2
=H_BY^2(2H_B^{\rm fac}+H_BY^2).
\tag{18}
$$
故 $\widetilde{\mathcal K}_B-\mathcal K_B$ 是 $H_B$ 的显示普通倍数，保留了从真正 H 到实际两根因子的全部平方误差。下文记这个显示倍数为 $\mathcal T_H$，即
$$
\widetilde{\mathcal K}_B=\mathcal K_B+H_B\mathcal T_H.
$$
于是 (16) 精确成为
$$
\boxed{\Phi_R'(B)=\Delta\mathcal K_B+
\Delta H_B\mathcal T_H+\mathcal T_E.}
\tag{19}
$$
其右边最后两项完全来自原 $H_B,R_0,R_1,R_2$。

用 (9)，不反新的参数头即可写回另一方向：
$$
\boxed{
\mathcal K_B=
\frac{\nu}{c_2}\Phi_R'(B)
-\frac{\nu}{c_2}(\Delta H_B\mathcal T_H+\mathcal T_E)
+\frac{eQ+d_0P}{c_2}\mathcal K_B.
}
\tag{20}
$$
最后一项仍是原 recurrence 的普通倍数。结合前篇 (3) 的完整两向返回，得到
$$
\boxed{(\mathcal J,E_B)=(\mathcal J,\Phi_R'(B)).}
\tag{21}
$$
而 $\Phi_R(B)\in\mathcal J$ 已有 (5)、(12) 的原来源。这准确证明 (2)，不以原参数梯度替代实际活动 mean。

## 6. 不除首项的两个齐次二次式

原定义 (1) 对形式支持 $T=[T_0:T_1]$ 齐次三次。写整个多项式为
$$
\Phi_R(T_0,T_1)=
A_3T_0^3+A_2T_0^2T_1+A_1T_0T_1^2+A_0T_1^3.
\tag{22}
$$
每个 $A_i$ 都由 (1)、(4) 的实际 K 系数完整定义。它们不是新的自由参数；任何 $A_i=0$ 或四个同时为零的面都未删除。

在当前真实 R 帧中 B 有限，所以实际 $B=[B:1]$。Euler 给
$$
\partial_{T_1}\Phi_R(B,1)
=3\Phi_R(B,1)-B\,\partial_{T_0}\Phi_R(B,1).
\tag{23}
$$
因此完整理想有
$$
\boxed{
(\Phi_R(B,1),\Phi_R'(B))=
(\partial_{T_0}\Phi_R(B,1),\partial_{T_1}\Phi_R(B,1)).
}
\tag{24}
$$
反向只除有理常数3。两条实际 B 的二次式明确为
$$
3A_3B^2+2A_2B+A_1,\qquad
A_2B^2+2A_1B+3A_0.
\tag{25}
$$
这给一个保全部降头和 nilpotent 根的更小 marked 位置呈示。它不是一般基环上的首一有限代数声明：在四个 $A_i$ 全零面，两条式子也全零，本篇如实保留该面。

## 7. 可提取的纯基位置判别式及普通来源

若只需一个不含 B 的必要式，可以取
$$
\mathcal D=
A_2^2A_1^2-4A_3A_1^3-4A_2^3A_0
-27A_3^2A_0^2+18A_3A_2A_1A_0.
\tag{26}
$$
但完整输入应继续保 (25)，不能只留这个判别式。

为使 (26) 也有普通来源，固定矩阵
$$
\mathsf S=
\begin{pmatrix}
3A_3&0&A_2&0\\
2A_2&3A_3&2A_1&A_2\\
A_1&2A_2&3A_0&2A_1\\
0&A_1&0&3A_0
\end{pmatrix}.
\tag{27}
$$
其四列分别是
$T_0\Phi_{T_0},T_1\Phi_{T_0},T_0\Phi_{T_1},T_1\Phi_{T_1}$
在 $(T_0^3,T_0^2T_1,T_0T_1^2,T_1^3)$ 中的真实系数。固定四阶多线性展开给
$$
\det\mathsf S=-3\mathcal D.
\tag{28}
$$
取 $\mathbf u=\operatorname{adj}(\mathsf S)e_3$，其中 $e_3=(0,0,0,1)^{\mathsf T}$，得到普通恒等
$$
-3\mathcal D\,T_1^3
=(u_0T_0+u_1T_1)\Phi_{T_0}
+(u_2T_0+u_3T_1)\Phi_{T_1}.
\tag{29}
$$
在实际 B 评价、用 (24) 后，(29) 把 $\mathcal D$ 完整回到原 mean、原 $P/N$ 及实际几何误差。这里没有反演 Sylvester determinant，也没有要求任何最高系数非零。

## 8. 固定 K、全部无穷远与尚开范围

全局表达 (1) 使用原固定 K 和真实齐次支持线性式，因此已经同时保 R 与 B 的所有无穷远图。局部核算只为显示普通乘子而采用 R 适配帧；按前篇的两组行列式1矩阵同时运输 K、列、原系数与 germ 即可回原。

在适配 R 帧内，B 与 R 的旧分离单位使 B 有限。改变该帧时，二元三次 (22) 和其 marked 一 jet 按可逆三次/一 jet 变换运输；在 $\Phi_R(B)=0$ 后，导数只再乘实际参数和支持代表的旧单位。该值来源的误差由 (12) 保留，故不是只在 reduced 点上比较导数。

全局 $\Phi_R$ 在 $(A,C,Z,R;T)$ 的位置次数为 $(6,3,3,3;3)$；必要判别式 (26) 在 $(A,C,Z,R)$ 的次数为 $(24,12,12,12)$。这些是固定定义的齐次程度，不是根数、临界长度或已证有限性界。

本篇没有施加无原来源的 R/S mean，没有移入 $x_B=0$ 图的任何 Gram 单位，没有重算旧 K16、旧四乘五对象或冻结 Hcal 尾。所有程序执行为0；新的低次位置关系仍须与同一实际 $g=a_A^2a_Ba_C$、完整原 $P/N$、其余 mean、无基点条件及物理尺度共同使用。
