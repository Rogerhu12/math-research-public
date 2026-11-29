# R150：三邻非零矩图中非邻点 D 的三条等边整面为空

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**状态：已证明。** 在四约化单位活动点与一个孤立零点的同一原模型中，设零点恰邻 $A,B,C$，且原 $m\ne0$。在 $G_{AD}$ 可逆的原图上，
$$
G_{AD}=G_{BD}=G_{CD}
\tag{1}
$$
的整个闭面为空，包括所有幂零厚度。特别，在当前六条活动边均为单位的完整 $K_4$ 图上，
$$
(G_{BD}-G_{AD},\ G_{CD}-G_{AD})=(1)
\tag{2}
$$
成立于原方程商中。因此可由其中至少一个差可逆的两个开图覆盖；这里不声称任一个差单独已经是单位，也没有排空整个 $K_4$。

证明是纯代数的原来源返回，没有数学程序执行。除原权、三邻值、已付邻值差及 $G_{AD}$ 外，不反演新的参数，尤其不倒下文的 $k,h,\sigma _2$。内部 $AB,AC,BC$ 三边无需先假定非零。

## 1. 同一原方程、既成单位及来源顺序

沿用[原五点 Gram 与完整梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)的四个活动权 $a,b,c,d$，它们均为单位且
$$
a+b+c+d=1.
$$
原活动 Gram 矩阵 $G$ 对称、对角为零。记
$$
\tau X=aX_A+bX_B+cX_C+dX_D,\qquad
\mathsf D=G\operatorname{diag}(a,b,c,d),
$$
$$
d_i=(\mathsf D1)_i,\qquad
F=\frac12\tau d,\qquad
e_i=\sum_j a_jG_{ij}^{\,2}.
$$
同一个原 mean、最高节点评价及零点 $H$ 值为
$$
E_i=e_i-2(\mathsf Dd)_i-2d_i^2+4Fd_i,
\tag{3}
$$
$$
\mathcal C_D=P(G_{D,\bullet})+U_D^3,\qquad
P(X)=\frac12\tau X^3-\frac32(\tau X)(\tau X^2)+(\tau X)^3,
\tag{4}
$$
$$
N_B(U),\qquad
N_B(X)=\frac12\tau((d-F)X^2)
-(\tau X)\tau(dX)+F(\tau X)^2+\frac14\tau(X\mathsf DX).
\tag{5}
$$
原 mean 还有准确来源
$$
Q_2=\frac18\sum_i a_iE_i
=F^2-\frac12\tau d^2+\frac18\operatorname{tr}(\mathsf D^2).
\tag{6}
$$
完整原三次式仍含零点的第三普通矩 $1$；(4) 中只是因为本分支 $U_D=0$，该节点的 $U_D^3$ 项确为零。本文没有删除第五个物理点，也不将活动 Euler 当作未经修正的五点 Euler。

本分支为
$$
U_A,U_B,U_C,m=\tau U\ \text{可逆},\qquad U_D=0.
$$
由[三邻原矩与插值](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-interpolation-and-sixth-power-collision.md)及[全部归一邻值等于一闭面的原排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-equal-neighbor-face-is-empty.md)第 7 节，定义
$$
v_i=\frac{U_i}{2m}\quad(i=A,B,C),\qquad v_D=0
$$
后，已有普通来源
$$
\tau v=\tau v^2=\tau v^3=\frac12.
\tag{7}
$$
三个 $v_i$、三个 $1-v_i$ 以及三个邻值差均为单位。若
$$
F_3(t)=\prod_{i=A,B,C}(t-v_i)
=t^3-\sigma _1t^2+\sigma _2t-\sigma _3,\qquad
\nu=F_3(1),
$$
则原插值给
$$
R:=1-2d=\frac{\nu}{\sigma _3},
\qquad
\sigma _3=v_Av_Bv_C.
\tag{8}
$$
故 $R$ 和 $\sigma _3$ 均为已付单位。

以下先在 (1) 的完整商中写恒等式，公共边记为 $r=G_{AD}$。它是本图的旧单位。各次代入都只模去已经给出原来源的关系，最后第 7 节明确返回未取商环；不取根式理想。

## 2. 原 D 三次和 D mean 先支付 d=1 与内部零行和

令 $n=a+b+c=1-d$。在 (1) 上，$G_{D,\bullet}=(r,r,r,0)$，所以同一个 (4) 精确为
$$
\mathcal C_D=n(n-\tfrac12)(n-1)r^3
=-\frac12dRr^3 n.
\tag{9}
$$
只除旧单位，便支付
$$
n=-\frac{2\mathcal C_D}{dRr^3},\qquad n=0,\quad d=1
\tag{10}
$$
的原普通来源。因此后文可在该来源的商中使用 $a+b+c=0$，不是从集合上的 $d=1$ 另选一支。

令 $G_\triangle$ 为 $A,B,C$ 的原内部 Gram 块，置
$$
p=(a,b,c)^{\mathsf T},\qquad
\mathsf A=G_\triangle\operatorname{diag}(a,b,c),\qquad
s=\mathsf A1,\qquad f=\frac12p^{\mathsf T}s.
\tag{11}
$$
本节以后用 $\tau_\triangle$ 表示只在 $A,B,C$ 上取权；于是 $\tau_\triangle1=0$。完整原行和是
$$
d_i=s_i+r\quad(i=A,B,C),\qquad d_D=0,\qquad F=f.
$$
代入原第四条 mean，准确得到
$$
E_D=-4rf.
\tag{12}
$$
所以 $f=-E_D/(4r)$ 已由旧单位支付。取这条原关系后，
$$
\tau_\triangle s=0,\qquad F=0.
\tag{13}
$$

记 $\varepsilon_i=\sum_{j=A,B,C}p_j(G_\triangle)_{ij}^{\,2}$。其余三个完整 mean 此时是
$$
\boxed{E_i=\varepsilon_i-2(\mathsf A^21)_i-2s_i^2-6rs_i-r^2.}
\tag{14}
$$
这里 $-6rs_i-r^2$ 是原 D 列的全部贡献，未作内部块替换。原二阶式 (6) 同时成为
$$
Q_2=-\frac12\tau_\triangle s^2+\frac18\operatorname{tr}(\mathsf A^2).
\tag{15}
$$

## 3. 三邻矩所给的真三维坐标及唯一性分母

在 $\tau_\triangle1=0$ 上，对 $F_3(v)=0$ 取 $\tau_\triangle$，用 (7) 得
$$
\sigma _1=\sigma _2+1.
\tag{16}
$$
这一步只用原三矩的普通组合。简记
$$
u=\sigma _2,\qquad z=\sigma _3,\qquad e=v^2-v,
$$
其中 $z$ 为旧单位，$u$ 不取逆。逐点的同一个首一三次关系给
$$
ve=ue+z1,\qquad
e^2=u(u-1)e+zv+z(u-1)1.
\tag{17}
$$
原三矩随之准确给
$$
\tau_\triangle1=0,\quad
\tau_\triangle v=\tau_\triangle v^2=\frac12,\quad
\tau_\triangle e=\tau_\triangle(ve)=0,\quad
\tau_\triangle e^2=\frac z2.
\tag{18}
$$

三个向量 $1,v,e$ 的评价矩阵的行列式为三邻值 Vandermonde，已经是单位，故它们是实际三维来源模块的一组基。对应的同一双线性 Gram 矩阵及其逆为
$$
H=\begin{pmatrix}0&1/2&0\\1/2&1/2&0\\0&0&z/2\end{pmatrix},
\qquad
H^{-1}=\begin{pmatrix}-2&2&0\\2&0&0\\0&0&2/z\end{pmatrix}.
\tag{19}
$$
这些都是原加权双线性形式，不是复 Hilbert 正度量。

由 $\tau_\triangle s=0$，该基中 $s$ 的 $v$ 系数为零。因此存在唯一
$$
s=k1+he,\qquad
k=2\tau_\triangle((v-1)s),\qquad
h=\frac2z\tau_\triangle(es).
\tag{20}
$$
唯一性只用了已经支付的邻值差；显示恢复式的唯一参数分母是旧单位 $z$。不假设 $k$ 或 $h$ 非零。

## 4. 原零对角与原自伴关系恢复整个内部矩阵

$\mathsf A$ 对 $\tau_\triangle(XY)$ 自伴，因为 $G_\triangle$ 对称。其原点坐标对角为零，故 $\operatorname{tr}\mathsf A=0$。以 $(1,v,e)$ 为基、按列记作用，(19)–(20) 先给
$$
[\mathsf A]=
\begin{pmatrix}
k & b_\ast & z(\omega-h)\\
0 & k & hz\\
h & \omega & -2k
\end{pmatrix}.
\tag{21}
$$
这里 $b_\ast,\omega$ 是暂时的矩阵系数，与原权及零点记号不同。

还需原零对角全部三条，不能只用 trace。若 $t$ 取三个真实邻值，其点核的对角是
$$
(1,t,e(t))[\mathsf A]H^{-1}(1,t,e(t))^{\mathsf T}.
$$
用 (17) 展开，此式准确为
$$
2b_\ast+2k-4uk+4hz
+4\left[\omega+(u-1)h-\frac{u(u-1)}z k\right]e(t).
\tag{22}
$$
原三个对角都为零，而 $1,e$ 是上述基的两个向量，所以
$$
b_\ast=(2u-1)k-2hz,\qquad
\omega=(1-u)h+\frac{u(u-1)}z k.
\tag{23}
$$
这给真正的原内部矩阵，没有任意相似后忘掉原点对角，也没有新增未知头的逆。

## 5. H(w) 与原 Q2 产生同一幂零 k

对任意满足 (7) 的 $v$，原 (5) 有精确六边式
$$
N_B(v)=\frac12\sum_{i<j}a_i a_jG_{ij}
(v_i^2+v_iv_j+v_j^2-v_i-v_j).
\tag{24}
$$
在本面三条 D 边都为 $r$，它们的贡献为
$r\tau_\triangle e/2=0$。设
$$
X=abG_{AB},\qquad Y=acG_{AC},\qquad Z=bcG_{BC}.
$$
$f=X+Y+Z=0$。由原行和有
$$
X=-cs_C,\quad Y=-bs_B,\quad Z=-as_A.
$$
当 $\{i,j,\ell\}=\{A,B,C\}$ 时，用 (16) 将 (24) 内的括号写成
$$
v_i^2+v_iv_j+v_j^2-v_i-v_j=u(u-v_\ell).
$$
于是
$$
N_B(v)=-\frac u2(Xv_C+Yv_B+Zv_A)
=\frac u2\tau_\triangle(vs)=\frac{uk}{4}.
\tag{25}
$$
原 $H(w)$ 是 $N_B(U)=4m^2N_B(v)$，故
$$
\mathcal H:=uk=4N_B(v)=\frac{N_B(U)}{m^2}
\tag{26}
$$
有实际普通来源。

另一方面，(18)、(21) 给
$$
\tau_\triangle s^2=\frac{h^2z}{2},\qquad
\operatorname{tr}(\mathsf A^2)=6k^2+4hz\omega-2h^2z.
$$
代入 (15)、(23)，原二阶来源完整化为
$$
\boxed{\mathcal Q:=4Q_2
=3k^2-2uzh^2+2u(u-1)hk.}
\tag{27}
$$
没有除 $u$。直接乘法给显示标签
$$
\boxed{
3k^3=k\mathcal Q+
\left[2zh^2-2(u-1)hk\right]\mathcal H.}
\tag{28}
$$
所以 $k^3=0$ 是原普通理想成员关系，不能直接换成 $k=0$。

## 6. 完整 mean 的一个原线性组合及六次返回

取原三个 mean 的以下普通组合：
$$
\mathcal M=2\tau_\triangle((v-1)E)
=2\sum_{i=A,B,C}p_i(v_i-1)E_i.
\tag{29}
$$
在基 $(1,v,e)$ 上，$2\tau_\triangle((v-1)\,\cdot)$ 正好抽取常数系数。为清楚支付 (29) 中的 $\varepsilon_i$ 项，令 $V$ 为逐点乘 $v$ 的实际矩阵，则
$$
[V]=\begin{pmatrix}0&0&z\\1&1&0\\0&1&u\end{pmatrix},
\qquad
\tau_\triangle((v-1)\varepsilon)
=\operatorname{tr}((V-I)\mathsf A^2).
\tag{30}
$$
后式来自原点坐标
$(\mathsf A^2)_{ii}=p_i\varepsilon_i$；这一步保留原权，绝不把相似变换当作正交变换。

把 (14)、(21)–(23) 代入 (29)，先得到完整式
$$
\begin{aligned}
\mathcal M={}&(16u-18)k^2+2z\omega^2\\
&+zh[(4u-10)\omega+(8-4u)h-12k]-6rk-r^2.
\end{aligned}
\tag{31}
$$
例如常数抽取时
$(\mathsf A^21)_0=k^2+hz(\omega-h)$，
$(s^2)_0=k^2+h^2z(u-1)$；
配 (30) 即给 (31)，没有丢掉原 D 列的两项。

进一步以
$$
J=13k+\frac{2u(u-1)^2}{z}k-2u(u-1)h,\qquad
B=6r+12zh+9k
$$
缩写，完整差身份为
$$
\boxed{\mathcal M=-r^2-kB-(3-u)\mathcal Q+\mathcal HJ.}
\tag{32}
$$
核 (32) 可先从 (23) 写
$\omega=(1-u)h+(u-1)\mathcal H/z$，再展开 (31)；
剩余平方项用 (27)，得到的正是显示乘子 $J$。
因此
$$
T:=-\mathcal M-(3-u)\mathcal Q+\mathcal HJ=r^2+kB
\tag{33}
$$
属于同一原理想。结合 (28)，最后的普通返回为
$$
\boxed{
r^6
=T(T^2-3TkB+3k^2B^2)
-\frac{B^3}{3}
\left\{k\mathcal Q+
[2zh^2-2(u-1)hk]\mathcal H\right\}.}
\tag{34}
$$
这是 $(T-kB)^3=r^6$ 的完整乘子式。右边全部有实际原来源，而左边的 $r$ 是旧单位；除以 $r^6$ 即返 $1$。

此处既没有将 $k^3=0$ 当作约化点上的 $k=0$，也没有从 $r^2\in(k)$ 跳过有限幂次。全六次式 (34) 保所有厚度。

## 7. 普通来源返还与新的精确覆盖范围

本文的先后取商顺序为：

1. 加入 (1) 的两条原等边差；
2. 用 (9) 的旧单位倍数支付 $n$；
3. 用 (12) 的旧单位倍数支付 $f$；
4. 使用已有三邻矩标签，得到 (16)–(20)；
5. 使用原零对角的恒等式与原 $H(w)$、原 mean 的组合 (26)–(34)。

步骤 2、3 都是线性支付，不删除任何幂零厚度。步骤 4 只用了既刊原矩的普通组合及既成单位。步骤 5 的矩阵坐标恢复是原真实三维模块中的可逆基变换；(26)、(27)、(29) 分别明确指回原 $H(w)$、$Q_2=\tau E/8$ 和三条原 mean。

在上述商中写出的每一个多项式恒等式，返还前面的环时，其差属于此前已经列明的 $(n,f)$ 及原矩理想；所有这些理想成员均已有原标签。因此把 (9)、(12) 和三矩标签逐次代回 (34)，给出未取商环的普通单位来源。仅需原单位的有限幂作清分母，不使用 radical、点集 Nullstellensatz、未知首项或未付饱和。

于是
$$
1\in I_{\mathrm{orig}}+
(G_{BD}-G_{AD},\,G_{CD}-G_{AD})
\tag{35}
$$
在本篇明确的旧单位图上成立。这正是 (2)；任意进一步保留原物理方程、完整最高和 $H$ 系数，只会加强该排除。

结论只排除 D 三条非零活动边全相等的完整面，并给余图的两个差值开覆盖。没有声称 D 的三条边两两不同，也不把 AB 零边图才有的某个 $\gamma(c)$ 单位搬进完整 $K_4$。内部三边是否为零不影响本证明；当前完整 $K_4$ 的其它原 mean、所有节点、五点物理位置和整体 ISP 仍须继续。
