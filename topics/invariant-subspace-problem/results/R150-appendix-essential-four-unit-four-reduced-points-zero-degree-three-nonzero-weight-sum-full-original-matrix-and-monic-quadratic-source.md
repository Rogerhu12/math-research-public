# R150：一般三邻完整 K4 的真实邻值矩阵、无头删除线性恢复及首一 D 节点二次源

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**范围与结论。** 本篇处理三邻、原 $m\ne0$、完整活动 $K_4$ 的一般原图。此前整个 $n=1-d=0$ 面已普通排除，整个仿射 D 列也已排除，所以只使用已经付款的 $n$ 和 D 列二次系数 $\gamma$。在同一原邻值基中，本篇完整恢复内部零对角算子及第四点；用实际 $N(w)$、$E_D$ 消去两项内部系数，全部分母仅含旧 $z,R$ 和新已付 $n$；真实 $P_D$ 给一个首一的 $z$ 二次式。原 $u,\alpha,\beta,\mu,Q,\kappa$ 的零面全部保留。

最后给全部三个内部 mean、真实 D 节点及同一个 $m$ 的五项节点来源的统一原表达式。它们可直接作为后续同源输入；本篇不排空一般三邻图，不替代全部十一条物理 $H$ 和十六条最高方程。全文为纯证明，无数学程序执行。

## 1. 已付原图与同一三点代数

依赖：

- [完整原五点梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)，第2节；
- [原三邻矩插值及准确恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-interpolation-and-sixth-power-collision.md)，第2–3节，以及其后整碰撞面排除；
- [全仿射 D 列排除与 gamma 普通单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-entire-affine-nonneighbor-column-is-empty-and-quadratic-coefficient-unit.md)；
- [整个零权和面排除及一般 Delta 两单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-entire-zero-weight-sum-exclusion-and-global-delta-units.md)；
- [全 D-star 普通恒等式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-general-nonneighbor-star-delta-original-identities.md)。

原权为 $a_1,a_2,a_3,d$，均为单位且总和 $1$。记
$$
n=1-d,\qquad R=1-2d=2n-1.
$$
$n,d,R$ 已付。三个原邻值
$$
v_i=U_i/(2m),\qquad v_D=0
$$
以及 $v_i-1$、两两邻值差都是原单位。记 $z=v_1v_2v_3$，$u=v_1+v_2+v_3-1$。原三矩恰给
$$
\tau_\triangle1=n,\qquad
\tau_\triangle v=\tau_\triangle v^2=\tau_\triangle v^3=\frac12.
\tag{1}
$$
原三点多项式因此为
$$
\boxed{F_3(X)=X^3-(u+1)X^2+(u+2zn)X-z,\qquad F_3(v)=0.}
\tag{2}
$$
式 (1)–(2) 在原矩理想中使用；此前矩插值文的式(5)–(8)给其全部普通误差及双向来源。没有另造三个辅助点。

令
$$
e=v^2-v,\qquad \xi=-zR/2.
$$
同一三点代数的完整乘法是
$$
v^2=v+e,\qquad ve=z-2zn\,v+u e,
$$
$$
\boxed{e^2=z(u-1)+z(1-2nu)v+[u(u-1)-2zn]e.}
\tag{3}
$$
因此真实形式和乘法矩阵准确为
$$
H=
\begin{pmatrix}
n&1/2&0\\
1/2&1/2&0\\
0&0&-zR/2
\end{pmatrix},
\quad
H^{-1}=
\begin{pmatrix}
2/R&-2/R&0\\
-2/R&4n/R&0\\
0&0&-2/(zR)
\end{pmatrix},
\tag{4}
$$
$$
V=M_v=
\begin{pmatrix}
0&0&z\\
1&1&-2zn\\
0&1&u
\end{pmatrix},\qquad M_e=V^2-V.
\tag{5}
$$
$\det H=-zR^2/8$ 是旧单位，所以该基没有因 $u=0$ 或某个 D 值碰撞而失效。

## 2. 真 D 列与两个加权不变量

已付 $\gamma$ 允许把原 Gram 与原 $m$ 同时作齐次缩放，使一般 D 列成为
$$
\boxed{T=\alpha+\beta v+e.}
\tag{6}
$$
只规范了原二次系数，未规范 $\alpha$、$\beta$ 或 $\mu$。

由 (1)、(3)，
$$
\boxed{\mu=\tau_\triangle T=n\alpha+\beta/2,}
$$
$$
\tau_\triangle T^2=n\alpha^2+\alpha\beta+\beta^2/2+\xi,
$$
$$
\boxed{Q=\mu^2-\frac12\tau_\triangle T^2
=\frac R4\,[z+2\alpha(n\alpha+\beta)].}
\tag{7}
$$
三个实际 D 值的普通迹给
$$
\boxed{\kappa=(3-2n)\alpha+\beta u+u^2-u-4zn.}
\tag{8}
$$
这里 $Q$ 是实际 D-star 中心二次值；不能与全图 $Q_2$ 混同。式 (7)–(8) 没有将其中任何因子付成一般单位。

需要时，完整普通二阶对称量可直接取
$$
\begin{aligned}
t_2={}&3\alpha^2
+2\alpha[\beta(u+1)+u^2-u-4zn]\\
&+(u+2zn)[\beta(u+\beta-1)+2zn]
-z(2u+3\beta-1),
\end{aligned}
\tag{9}
$$
并定义原 $\Delta=t_2-2\mu\kappa-2Q$。式 (9) 来自
$T=\alpha+v^2+(\beta-1)v$ 的三个实际评价值，没有对 $T_i-T_j$ 取逆。

## 3. 原零对角算子由第一列的完整恢复

令内部真实算子为
$$
\mathsf A=G_\triangle\operatorname{diag}(a_1,a_2,a_3),\qquad
s=\mathsf A1=p+qv+he.
$$
定义两个真实加权坐标
$$
\lambda=\tau_\triangle s=2f,\qquad
\eta=2\tau_\triangle(vs)-\lambda.
\tag{10}
$$
由 (4)，准确有
$$
\boxed{p=\frac{\lambda-\eta}{R},\qquad
q=\frac{2(n\eta-d\lambda)}R.}
\tag{11}
$$

设 $X=H\mathsf A$。它由原对称 Gram 得到，确为对称矩阵。其全部六项为
$$
\boxed{
X=
\begin{pmatrix}
\lambda&(\lambda+\eta)/2&-zRh/2\\
(\lambda+\eta)/2&K&((u-1)K-z\lambda)/2\\
-zRh/2&((u-1)K-z\lambda)/2&2znK-z\eta
\end{pmatrix},}
$$
$$
\boxed{K=u\eta-2zn\lambda+zRh,\qquad \mathsf A=H^{-1}X.}
\tag{12}
$$
式 (12) 保全三条内部原边，不把第一列的恢复当成另一个任意对称矩阵。

给出逐边来源。令 $x_{ij}=a_i a_jG_{ij}$，$\{i,j,k\}=\{1,2,3\}$。原零对角与第一列给
$$
x_{ij}=f-a_k s_k.
\tag{13}
$$
反向把 (13) 代回 $\sum_{j\ne i}x_{ij}/a_i$ 正得到 $s_i$，所以恢复唯一。这里只除原权单位。

于是
$$
X_{11}=2\sum_{i<j}x_{ij}v_iv_j
=-\lambda(u+2zn)+u(\lambda+\eta)+zRh=K.
$$
又
$$
v_i e_j+e_i v_j=v_iv_j(u-1-v_k),\qquad
v_iv_jv_k=z,
$$
给 $X_{12}=((u-1)K-z\lambda)/2$。

最后，在同一原三点代数中，
$$
e_i e_j
=2zn\,e_k+z(1-2nu)v_k+zRu+4z^2n^2.
\tag{14}
$$
将它乘 (13) 并对三个无序边求和，使用
$\sum_i e_i=u^2-u-4zn$，便得到
$X_{22}=2znK-z\eta$。第一行则直接是 $Hs$。这证明了整个 (12)，不需要任何 D 值互异条件。

## 4. 第四点、原 N(w) 和原 E_D 的完整误差

令 $t=(\alpha,\beta,1)^{\mathsf T}$。完整四点真实算子与形式是
$$
\boxed{
\mathsf D=
\begin{pmatrix}
\mathsf A&d\,t\\
t^{\mathsf T}H&0
\end{pmatrix},
\qquad H_{\rm full}=H\oplus d.}
\tag{15}
$$
特别左下行准确为
$$
t^{\mathsf T}H=(\mu,(\alpha+\beta)/2,-zR/2).
$$
真实全度数和 scalar 为
$$
d_\triangle=s+dT,\qquad d_D=\mu,\qquad
F=\lambda/2+d\mu.
\tag{16}
$$

原二次形式仍是
$$
N(Y)=\frac12\tau((d_{\rm vec}-F1)Y^2)
-\tau(Y)\tau(d_{\rm vec}Y)+F\tau(Y)^2
+\frac14\tau(Y\mathsf DY),
\tag{17}
$$
其中 $\tau$ 作用于全部四点。记
$$
N_w^{\,0}=N((v,0)).
$$
因为实际 $U=2m(v,0)$，$N_B(U)=4m^2N_w^{\,0}$，所以这是原零点来源的单位缩放。

将 (16) 代入 (17)，利用 $\tau v=\tau v^2=1/2$，完整的 $F$ 两项精确抵消，得到
$$
4N_w^{\,0}
=2\tau_\triangle(d_\triangle e)+X_{11}
=K-zR(h+d).
$$
故
$$
\boxed{4N_w^{\,0}=u\eta-2zn\lambda-zdR.}
\tag{18}
$$
式 (18) 含完整第四点贡献 $-zdR$；不能将它删除后使用内部三点形式。

原 D mean 同样准确为
$$
\boxed{E_D=zRh-2RQ-2d\alpha\lambda-\beta\eta.}
\tag{19}
$$
这也可直接从既刊
$-E_D/2=RQ+\tau_\triangle(Ts)-\lambda\mu$
核回，因为
$$
\tau_\triangle(Ts)
=(\alpha+\beta/2)\lambda+\beta\eta/2-zRh/2.
$$

现在才使用已经付款的 $n$。定义
$$
\lambda_0=\frac{u\eta-zdR}{2zn},\qquad
h_0=\frac{2RQ+2d\alpha\lambda_0+\beta\eta}{zR}.
\tag{20}
$$
全部误差明确是
$$
\boxed{\lambda-\lambda_0=-\frac{2N_w^{\,0}}{zn},}
$$
$$
\boxed{h-h_0=\frac{E_D}{zR}
-\frac{4d\alpha N_w^{\,0}}{z^2nR}.}
\tag{21}
$$
因此 (20) 是原 $N(w),E_D$ 的完整普通恢复，而不是在 $u\ne0$ 开图上的解。$u=0$、$\alpha=0$、$\beta=0$、$\mu=0$ 和 $Q=0$ 都没有被剥除。

## 5. 原 P_D 的首一 z 二次式

用 (3) 可直接得到
$$
\tau_\triangle(v^2e)=\xi,\qquad
\tau_\triangle(ve^2)=u\xi,\qquad
\tau_\triangle(e^3)=[u(u-1)-2zn]\xi.
$$
于是完整第三矩为
$$
\begin{aligned}
\tau_\triangle T^3={}&
n\alpha^3+\frac32\alpha^2\beta+\frac32\alpha\beta^2+\frac12\beta^3\\
&+\xi[3\alpha+3\beta^2+3u\beta+u(u-1)-2zn].
\end{aligned}
\tag{22}
$$
原 D 行为 $(T,0)$，所以
$$
2P_D=\tau_\triangle T^3-3\mu\tau_\triangle T^2+2\mu^3.
$$
代入 (7)、(22)，完整普通返回为
$$
\boxed{
-\frac{4P_D}{R}
=d\alpha^2(2n\alpha+3\beta)
+zB_0-2nz^2,}
$$
$$
B_0=3d\alpha+3\beta^2+3(u-\tfrac12)\beta+u(u-1).
\tag{23}
$$
因此真正的新首一来源是
$$
\boxed{
\Phi_z=
z^2-\frac{B_0}{2n}z
-\frac{d\alpha^2(2n\alpha+3\beta)}{2n}
=\frac{2P_D}{nR}.}
\tag{24}
$$
其最高项系数是 $1$，只除已付 $n,R$。它可用于整个二次商，不选某个复根，不要求判别式可逆，也不把 $B_0$ 或常数项付成单位。原 $z$ 单位仍由三邻值乘积独立支付。

## 6. 其余 D 节点的线性源，保 u0 头

本节的 $\Delta$ 始终由 (8)–(9) 的实际 D 值定义。既刊原全误差为
$$
\lambda\Delta+2RQ\kappa
=-\kappa E_D-4N_D+4dP_D.
\tag{25}
$$
在 (20) 的恢复商内，$E_D=N_w^{\,0}=0$，故
$$
\boxed{
u\Delta\eta-zdR\Delta+4znRQ\kappa
=8zn(dP_D-N_D).}
\tag{26}
$$
左侧对 $\eta$ 是一次式。即使 $\Delta$ 已普通付款，$u$ 仍未付款，所以本篇不将 (26) 除以 $u$；整个 $u=0$ 面保留。

式 (24)、(26) 因此把两个完整 D 节点分别变成首一二次源和有完整原标签的一次源。它们可以共同使用，但其中任何一个都不自行排空一般图。

## 7. 全部三个内部 mean 的同源矩阵表达式

以下均把 (20) 代入 (12)、(15)，仍记所得算子为 $\mathsf A,\mathsf D$。设
$$
\mathbf t_{\!A}=
\begin{pmatrix}
\operatorname{tr}\mathsf A^2\\
\operatorname{tr}(V\mathsf A^2)\\
\operatorname{tr}((V^2-V)\mathsf A^2)
\end{pmatrix},
\qquad
\varepsilon_\triangle=H^{-1}\mathbf t_{\!A},
\tag{27}
$$
右侧视为基 $(1,v,e)$ 中的坐标。它准确等于内部真实行平方
$\sum_{j\le3}a_jG_{ij}^2$：对 $b=1,v,e$，
$$
\tau_\triangle(b\,\varepsilon_\triangle)
=\operatorname{tr}(M_b\mathsf A^2).
$$
原点基下右边就是
$\sum_i a_i b_i\sum_j a_jG_{ij}^2$。所以 (27) 没有把普通矩阵 trace 与加权行值混用。

完整三点 mean 的真实向量是
$$
\boxed{
\mathscr E_\triangle=
\varepsilon_\triangle+dT^2
-2\mathsf A(s+dT)-2d\mu T
-2(s+dT)^2+4F(s+dT).}
\tag{28}
$$
乘法与平方全部用 (3)，第四点的 $dT^2$、$-2d\mu T$ 原封保留。其三个系数恰给全部实际 $E_A,E_B,E_C$；原评价矩阵可逆，故系数返回和原三节点返回之间有已付的双向普通来源。$E_D$ 已由 (20) 支付，原全 mean 的 trace 方程仍随全部四个 $E_i$ 保留。

式 (27)–(28) 是有限矩阵和三维乘法表达式，并非极限、另一次数值计算或只取某个节点的条件。

## 8. 完整真实行、原 N/P 与同一个 m 的五项恢复

令 $b(v)=(1,v,e)$，原内部核为
$$
\mathcal K=\mathsf A H^{-1},\qquad
g(v)=b(v)\mathcal K.
\tag{29}
$$
$g(v)$ 是同一原行在另一端三点基中的三个系数；全四点原行准确为
$$
\boxed{\mathcal G(v)=(g(v),T(v)).}
\tag{30}
$$
这是由
$G_\triangle=E\mathsf A H^{-1}E^{\mathsf T}$
得到的实际原行，不把转置当成任意物理伴随。

对于一个全四点函数 $Y=(Y_\triangle,Y_D)$，使用
$$
\tau Y=\tau_\triangle Y_\triangle+dY_D,\qquad
\tau_\triangle(c_0+c_1v+c_2e)=nc_0+c_1/2,
$$
以及 (3)、(15) 定义完整原
$$
P(Y)=\frac12\tau Y^3-\frac32\tau Y\,\tau Y^2+(\tau Y)^3
$$
和 (17) 的 $N(Y)$。特别其完整二次交叉为
$$
\tau(Y\mathsf DY)
=Y_\triangle^{\mathsf T}H\mathsf A Y_\triangle
+2dY_D\,\tau_\triangle(TY_\triangle).
\tag{31}
$$
原 D 节点就是 $Y=(T,0)$，不是 $Y=(T,1)$。

在同一三点代数中写
$$
\mathcal N(v):=N(\mathcal G(v))=N_0+N_vv+N_ee,
\qquad
\mathcal P(v):=P(\mathcal G(v))=P_0+P_vv+P_ee.
\tag{32}
$$
全部系数由前面有限原式确定，没有独立选择邻点或平方根。

置 $M=4m^3$，仍保持这是同一个原 $m$。原三节点为
$$
\mathcal N(v)+Mv^2=0,\qquad
\mathcal P(v)+2Mv^3=0.
\tag{33}
$$
由 (2)–(3)，它们与以下五项和一个原 $m$ 关系严格普通等价：
$$
\boxed{
N_0,\quad N_v-N_e,\quad
P_0-2zN_v,\quad
P_v-2(1-2zn)N_v,\quad
P_e-2(u+1)N_v,}
\tag{34}
$$
$$
\boxed{M+N_v=0.}
\tag{35}
$$
例如 $P_0-2zN_v$ 是原常数节点系数
$P_0+2Mz$ 减去 $2z$ 倍原 $N_v+M$；其它项相同。反向也只需这些线性组合。因此没有从分别的平方/立方关系给三点各选一个 $m$，也没有先反演原 $N$ 的乘法矩阵。

实际原 $m$ 是单位，所以 (35) 在需要时才支付 $N_v$；五项 (34) 单独并不提供这一单位。全部物理 $H/P$ 系数和原位置/Gram 限制还必须同时满足，不能由 (34) 反推它们已完成。

## 9. 普通误差回填与后继范围

所有式子先在原三矩商中使用，矩商本身有第1节所引原双向标签。随后 (21) 明确给出实际 $\lambda,h$ 与恢复值的差。任一剩余有限原式 $Z(\lambda,h)$ 的回填可以逐项写成
$$
Z(\lambda,h)-Z(\lambda_0,h_0)
=(\lambda-\lambda_0)Z_\lambda+(h-h_0)Z_h,
$$
其中 $Z_\lambda,Z_h$ 是通常有限差商。代入 (21) 即完整回到 $N(w),E_D$；只含 $n,z,R$ 的已付分母，不引入未知参数逆。

因此 (24)、(26)、(28)、(34) 连同 (35)，给一般 n 非零三邻原图的一份完整同源必要模型：首一 z 二次、D 的一次原式、三个完整 mean、五个同 m 节点及原 m 关系。$u$ 头零、任意 $\alpha/\beta/\mu/Q/\kappa$ 零面和二次判别式零面全部保留。

本篇没有执行或准备一个隐藏试算，也没有把这些必要来源称作原图已排空。后续仍须用它们的实际普通组合或完整物理限制继续闭合。
