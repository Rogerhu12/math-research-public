# R150：原无迹九元位置子式无公共因子及次数四十五的纯三维必要支撑簇

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：完整纯证明；数学程序、导入、AST、pilot 和数学执行次数均为 0。

## 1. 原范围与严格新增结论

本篇仍在 essential-four、rank H4、四个约化活动单位点加一个孤立零点的原图中工作。固定原 K、五个真实尺度、全部支撑差、四个活动权和零点均值 m 沿同图已付。

本篇使用一般四权的原 H/四 mean 位置系统。不要求两对权各和为 1/2，不使用总和二面的特殊 P 恒等式，也不把该特殊图中的额外单位迁入一般图。

准确前置为：

- 完整原 H/四 mean 的十一行十列位置稿，blob **c73a27c2e6dfc98738b585dc83fa8ee00090b3e5**；
- 固定十阶位置子式非恒零稿，blob **3935cfb8798f048520b77711eecc6f75f9e81e7f**；
- 无迹九元、全齐次四 mean 和实际零点整列稿，blob **533c62caaef78b7772111a318271896f5459802c**，尤其 §4–8；
- 原五点梯度字典，blob **87572107bdd84efa7ee8f70be8fd2535d4c61a30**，§1–2。

设前稿的固定位置矩阵为
$$
\mathcal N(\mathbf f)\in
\operatorname{Mat}_{10\times9}\bigl(\mathbb Q[f_0,\ldots,f_5]\bigr).
$$
其全部条目对实际支撑五次的六个系数齐次一次。记删去第 i 行所得九阶行列式为
$$
\Delta_i(\mathbf f),\qquad 1\le i\le10.
$$
它们均为齐次九次多项式，允许个别多项式恒零。

本篇证明：

1. 全部十个 $\Delta_i$ 没有公共正次齐次因子。
2. 因而它们的共同零集在支撑空间 $\mathbb P^5$ 中维数至多三。
3. 每个 $\Delta_i$ 仍有前稿的普通原理想来源，保所有幂零、无穷点及真实定义误差。因此同图实际五支撑的必要几何像维数至多三。
4. 同一最大子式理想定义的必要支撑簇为纯三维、Cohen–Macaulay，次数为 45；其最小自由分解及完整 Hilbert 多项式见 §10。

第三项只计五个支撑位置。它不计权重、真实幅度或同 m 尺度的维数，不声称物理全商有限、自由、约化或为空。必要位置子式也不替代原 C 定义、其完整线性系统及未用的原 P/H/mean 条件。

新的非零性证明完全来自同一个原矩阵在一条完整射影直线上的手算。有限参数、两个例外参数和无穷端均逐一保留；不以有限点抽样代替整线论证。

## 2. 同一固定 K、十元 C 与无迹九元基

使用原升幂基 $1,t,\ldots,t^5$ 与
$$
K=
\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
\tag{1}
$$
对形式列 $y$，原逆可不经任何参数局部化地写成
$$
\begin{aligned}
u_2&=y_4/5+y_5,&
u_3&=(y_0-y_1)/32,\\
u_1&=-(y_3+4u_2+8u_3)/32,&
u_0&=-y_5-u_1,\\
u_4&=(y_2-54u_2+4u_3)/5,&
u_5&=5u_4-y_0 .
\end{aligned}
\tag{2}
$$
于是 $u=K^{-1}y$。所有常数分母只有 2、5 的幂。

十个固定对称矩阵 $C^{ij}$ 沿前稿取
$(T-t)^2b_{ij}(T,t)$ 的系数，次序为
$00,01,02,03,11,12,13,22,23,33$。
写其一般组合的系数为 $a,b,c,d,e,f,g,h,i,j$，则
$$
C=
\begin{pmatrix}
0&0&a&b&c&d\\
0&-2a&-b&e-2c&f-2d&g\\
a&-b&2c-2e&d-f&h-2g&i\\
b&e-2c&d-f&2g-2h&-i&j\\
c&f-2d&h-2g&-i&-2j&0\\
d&g&i&j&0&0
\end{pmatrix}.
\tag{3}
$$
这十个字母仅为辅助矩阵系数，不是活动权。

记
$$
\ell_K(C)=\operatorname{tr}(K^{-1}C).
$$
由 (2) 直接得到
$$
\ell_K(C)=
-\frac a{64}+\frac b{16}+\frac{7c}{40}
-\frac e{16}-\frac{33d}{20}-\frac f{20}
-\frac{21g}{20}+\frac{2h}{5}+2i+\frac{108j}{25}.
\tag{4}
$$
特别 $\ell_K(C^{00})=-1/64$。其余九个固定基仍为
$$
D^\nu=C^\nu+64\ell_K(C^\nu)C^{00},\qquad \nu\ne00.
\tag{5}
$$
它们在 $\mathbb Z_{(7)}$ 上已经构成对角多项式及 K-trace 同时为零的自由九元基。这里没有原位置参数的分母。

## 3. 原位置矩阵及所有十个子式的普通来源

设
$$
\mathcal F(X,Y)=\prod_{i=1,2,3,4,w}L_i(X,Y),\qquad
f(t)=\mathcal F(t,1)=\sum_{r=0}^5f_rt^r,\qquad
n_f=K^{-1}\mathbf f.
$$
对任意 C，置 $A_C=K^{-1}C$，并取前稿的字面余式
$$
d_l(t)=\sum_{r>l}f_rt^{r-l-1},
$$
$$
\mathcal R_f(C;t)=
\sum_{l,j=0}^5(A_C)_{lj}d_l(t)t^j
-f(t)\sum_{j>l}(A_C)_{lj}t^{j-l-1}.
\tag{6}
$$
该式次数至多四，不需要 $f_5$ 可逆。对单项式 $f=t^r$，直接收项为
$$
\mathcal R_{t^r}(C;t)=
\sum_{\substack{j\le l\\l<r}}(A_C)_{lj}t^{r+j-l-1}
-\sum_{\substack{j>l\\r\le l}}(A_C)_{lj}t^{r+j-l-1}.
\tag{7}
$$
原四次头恒等式为
$$
[t^4]\mathcal R_f(C;t)
=f_5\ell_K(C)-(Cn_f)_5.
\tag{8}
$$
所以在六条中心行及 trace 零式以后，不另丢一个未付首项。

仍用原 10×9 矩阵
$$
\mathcal N(\mathbf f)=
\left[
\begin{array}{c}
D^\nu n_f\\
[t^0]\mathcal R_f(D^\nu)\\
[t^1]\mathcal R_f(D^\nu)\\
[t^2]\mathcal R_f(D^\nu)\\
[t^3]\mathcal R_f(D^\nu)
\end{array}
\right]_{\nu\ne00}.
\tag{9}
$$

为使本篇的几何结论始终接到原理想，重列前稿的完整普通回返。原实际双五次矩阵为 $C_W$，完整 H 系数记
$h_k=[t^k](2\mathcal H)$。取固定对角截面 $S_k$，并定义
$$
C^\sharp=C_W-\sum_kh_kS_k,\quad
e_{\rm tr}=\ell_K(C^\sharp),\quad
C^\flat=C^\sharp+64e_{\rm tr}C^{00}.
$$
于是字面
$$
C_W=\sum_{\nu\ne00}b_\nu D^\nu+\Xi_C,\qquad
\Xi_C=\sum_kh_kS_k-64e_{\rm tr}C^{00}.
\tag{10}
$$

在独立原坐标中保
$\Delta C=C_W-C_W^\circ$、$\Delta E_i=E_i-E_i^\circ$、
完整 m 定义误差 $\Delta m$ 及全部真实列、尺度、K 定义差。前稿的两个显式费用是
$$
E_T=\ell_K(\Delta C)-\frac12\sum_i a_i\Delta E_i,
$$
$$
E_R(t)=\mathcal R_f(\Delta C;t)
-\frac12\sum_i a_i\Delta E_i\beta_i\mathcal F(t,1)/L_i(t,1).
\tag{11}
$$
这里每个 $\mathcal F/L_i$ 是实际齐次四次的相应仿射值，不取 $L_i$ 的有理函数逆。原全无穷 mean 恢复沿前稿的两个齐次四次，不用 $f_5^{-1}$。

完整恒等为
$$
e_{\rm tr}=\frac12\tau E+E_T-\sum_kh_k\ell_K(S_k),
\qquad
\mathcal N\mathbf b=\mathbf r_9,
\tag{12}
$$
其中 $\mathbf r_9$ 的前六项是
$\Delta Cn_f-\Xi_Cn_f$，后四项是
$$
[t^j]\left[
\frac12\sum_i a_iE_i\beta_i\mathcal F/L_i
+E_R-\mathcal R_f(\Xi_C)\right],\qquad 0\le j\le3.
\tag{13}
$$
以上每项均有原 H、mean 和定义差的普通标签。

取原孤立点的
$$
p_w^{\rm hom}=\ell_wg_4,\quad
\ell_w(P_w)=1,\quad
g_4=\prod_{\rm active}L_i,\quad
D_w=g_4(P_w),\quad
n_w=K^{-1}\operatorname{coef}p_w^{\rm hom}.
$$
同图旧单位为 $\Omega_w=2m\gamma_w^2D_w^2$。保
$$
E_{\rm prim}=n_w^{\mathsf T}\Delta Cn_w
-2\Delta m\,\gamma_w^2D_w^2.
$$
则
$$
1=\sum_{\nu\ne00}u_\nu b_\nu+e_0,\qquad
u_\nu=\frac{n_w^{\mathsf T}D^\nu n_w}{\Omega_w},\qquad
e_0=\frac{n_w^{\mathsf T}\Xi_Cn_w-E_{\rm prim}}{\Omega_w}.
\tag{14}
$$
特别 $e_0$ 是原误差，而共同单位不是从一个自由位置商推测出来的。

任取九行 J，伴随给字面普通身份
$$
\boxed{
\Delta_J
=\mathbf u^{\mathsf T}\operatorname{adj}(\mathcal N_J)(\mathbf r_9)_J
+\Delta_J e_0.}
\tag{15}
$$
故全部十个最大子式均属于完整原理想，不仅属于其 radical。
本篇以下的形式直线只证明这些同一多项式没有公共因子；不向物理环加入直线方程或 s 的逆。

## 4. 完整射影检验线与模 7 的原矩阵

取支撑系数空间中的形式直线
$$
\mathbf f=K(ue_2+ve_3),\qquad (u:v)\in\mathbb P^1.
\tag{16}
$$
K 可逆，所以这是一条真正的线性嵌入。它不要求这些形式五次在每一点都是原物理解。

模 7，由 (2) 有
$$
K^{-1}=
\begin{pmatrix}
4&3&0&2&3&0\\
3&4&0&5&4&6\\
0&0&0&0&3&1\\
2&5&0&0&0&0\\
3&4&3&0&4&6\\
0&6&1&0&6&2
\end{pmatrix}.
\tag{17}
$$
以下 §4–7 全在 $\mathbb F_7$ 上，所有整数系数均按模 7 理解。

在有限图 $u=1,\ s=v/u$ 上，
$$
n_f=e_2+se_3,\qquad
f_s(T)=3sT+(5+3s)T^2+(3+6s)T^3+5T^4.
\tag{18}
$$
完整六条中心行 $Cn_f=0$ 在任意 $\mathbb F_7[s]$ 底环上的全部解为
$$
\begin{array}{llll}
a=s^2x,&b=-sx,&c=x+s^2z,&d=y,\\
e=x+2s^2z,&f=y-2sz,&g=z+s^2w,&h=2z+s^2w,\\
i=-sw,&j=w.
\end{array}
\tag{19}
$$
这是自由四元的精确解，不是只在某个泛域成立。由 (3) 从最后一行向前，依次求出 $i,h,f,e,b,a$，所需常数只有 2 的逆。反向 $x=c-s^2g+s^4j,\ y=d,\ z=g-s^2j,\ w=j$。因此六中心行始终秩六。

以 $(x,y,z,w)$ 为列，令 $\mathbf T$ 为 trace 行，
$\mathbf R_j$ 为 $[T^j]\mathcal R_{f_s}$ 行。直接用 (3)、(7)、(17) 得完整表：
$$
\begin{array}{c|cccc}
&x&y&z&w\\ \hline
\mathbf T&
6s^2+3s+3&6&6s^2+5s+5&6s^2+5s+6\\
\mathbf R_0&
1&3s+5&4s^3+s^2&0\\
\mathbf R_1&
2s^3+2s^2+s+3&5s+1&
6s^3+3s^2+3s+5&3s^3+2s^2+4s\\
\mathbf R_2&
s^3+4s^2+2s+4&4s+6&
5s^3+s^2+3&5s^3+4s^2+s+2\\
\mathbf R_3&
2s^2+s+1&4s+4&
2s^2&3s^3+2s^2+4s+2
\end{array}
\tag{20}
$$
例如 trace 由 (4) 模 7 后的
$6a+4b+3e+5d+f+6h+2i+6j$ 代入 (19) 直接给出。
在 $s=0$ 时，五行准确回到前稿固定 $Ke_2$ 的表。
原四次余式头已由 (8) 消去，本表没有漏去第五条独立条件。

## 5. 有限图的普通行运算

下面所有行运算先写为多项式等式，再分别处理所出现的例外点。
定义
$$
\mathbf E=\mathbf T-3\mathbf R_3
=[0,\ 2s+1,\ 5s+5,\ 5s^3].
\tag{21}
$$
置 $F_2=s^2+2s+6$，则
$$
\mathbf R_1-\mathbf R_2+s\mathbf T-F_2\mathbf R_0
=(s-1)\mathbf A,
$$
$$
\mathbf A=
[0,\ 4s^2,\ 3s^4+s^3+3s^2+4s+5,\ 4s^2+2].
\tag{22}
$$
故在 $s\ne1$ 图上，原行的核也被 $\mathbf A$ 消去。
$s=1$ 整点在 §7 单独保留。

继续写
$$
\mathbf B=\mathbf R_3-(2s^2+s+1)\mathbf R_0-(2s+2)\mathbf A
=[0,\ 3s+6,\ s^3+s^2+3s+4,\ 2s^3+s^2+5],
\tag{23}
$$
$$
\begin{aligned}
\mathbf C={}&\mathbf R_2-(s^3+4s^2+2s+4)\mathbf R_0\\
&-(s^2+s+4)\mathbf A-4\mathbf B\\
={}&[0,\ 5s+4,\ 2s+2,\ 3s^4+3s^2+6s+2].
\end{aligned}
\tag{24}
$$
两行之差为
$$
\mathbf C-6\mathbf E=
[0,\ 5,\ 0,\ 3s^4+5s^3+3s^2+6s+2].
\tag{25}
$$
因 5 为常数单位，任一公共核向量满足
$$
y=D(s)w,\qquad
D(s)=5s^4+6s^3+5s^2+3s+1.
\tag{26}
$$
代回 $\mathbf E$ 后的字面式是
$$
\mathbf E(x,Dw,z,w)^{\mathsf T}
=(s+1)\{5z+(3s^4+4s+1)w\}.
\tag{27}
$$
所以在 $s\ne-1$ 图上，
$$
z=V(s)w,\qquad V(s)=5s^4+2s+4.
\tag{28}
$$
$s=-1$ 整点亦在 §7 保留。最后 $\mathbf R_0$ 给
$$
x=-(3s+5)y-s^2(4s+1)z.
\tag{29}
$$

把 (26)、(28)、(29) 代入 $\mathbf B$、$\mathbf A$，逐项乘开为
$$
\mathbf B(x,y,z,w)^{\mathsf T}=p(s)w,\qquad
\mathbf A(x,y,z,w)^{\mathsf T}=q(s)w,
\tag{30}
$$
其中
$$
p=5s^7+5s^6+2s^5+3s^3+s^2+6s+6,
$$
$$
q=s^8+5s^7+s^5+3s^4+s^3+5s+1.
\tag{31}
$$
这些代入均未选择 s 的一个根，也没有只验有限多个有理点。

## 6. 全部余除链与有限开图的满秩

令
$$
P=3p=s^7+s^6+6s^5+2s^3+3s^2+4s+4,\qquad Q=q,
$$
并逐一定义
$$
\begin{aligned}
r_6&=s^6+3s^5+2s^4+s^3+3s^2+5s+5,\\
r_5&=s^5+s^4+5s^3+6s^2+3s,\\
r_4&=s^4+3s^3+s^2+3s+6,\\
r_3&=s^3+4s^2+s+4,\\
r_2&=s^2+6,\qquad l=2s+1.
\end{aligned}
\tag{32}
$$
全部短除按固定次序为
$$
\begin{aligned}
Q&=(s+4)P+4r_6,\\
P&=(s+5)r_6+3r_5,\\
r_6&=(s+2)r_5+2r_4,\\
r_5&=(s+5)r_4+3r_3,\\
r_4&=(s+6)r_3+4r_2,\\
r_3&=(s+4)r_2+l,\\
r_2&=(4s+5)l+1 .
\end{aligned}
\tag{33}
$$
每一行均是显示多项式的直接乘回身份。因而 $p,q$ 在整个
$\mathbb F_7[s]$ 上生成单位理想，而不仅没有某几个可见根。

在 $s\ne1,-1$ 图上，(30)、(33) 强制 $w=0$，再由 (26)、(28)、(29) 得 $x=y=z=0$。故 (20) 五行在该整开图上无非零核，原 $\mathcal N(f_s)$ 秩九。

这里的逆仅用于证明形式直线上多项式矩阵的秩。它们不作为原物理环中的新增单位。特别没有把 s±1 的零面从原图删去。

## 7. 两个有限例外点与无穷端

### 7.1 $s=1$

$\mathbf R_0$ 给 $x=-y-5z$。
在剩余 $(y,z,w)$ 上，
$\mathbf E,\mathbf R_2-4\mathbf R_0,\mathbf R_3-4\mathbf R_0$ 为
$$
\begin{pmatrix}
3&3&5\\
6&3&5\\
4&3&4
\end{pmatrix},
\qquad \det=2.
\tag{34}
$$
故本点也满秩；没有使用 (22) 的 $s-1$ 逆。

### 7.2 $s=-1$

此处 $s-1=5$ 为单位，可以使用 $\mathbf A$。
$\mathbf R_0$ 给 $x=-2y-4z$。
在 $(y,z,w)$ 上，
$\mathbf E,\mathbf A,\mathbf B$ 为
$$
\begin{pmatrix}
6&0&2\\
4&6&6\\
3&1&4
\end{pmatrix},
\qquad \det=3.
\tag{35}
$$
所以本点满秩，未倒 $s+1$。

### 7.3 射影无穷端 $(u:v)=(0:1)$

此时
$$
n_f=e_3,\qquad f_\infty(T)=3T+3T^2+6T^3.
$$
六中心行的全解是
$$
b=i=j=0,\qquad e=2c,\quad f=d,\quad h=g,
$$
自由坐标为 $(a,c,d,g)$。
由同一 (7)、(17) 得
$$
\begin{aligned}
\ell_K(C)&=6(a+c+d+g),\\
[T^0]\mathcal R_{f_\infty}&=4c+3d,\\
[T^1]\mathcal R_{f_\infty}&=2a+6c+5d+3g,\\
[T^2]\mathcal R_{f_\infty}&=a+5c+4d+5g,\\
[T^3]\mathcal R_{f_\infty}&=4d+3g,\qquad
[T^4]\mathcal R_{f_\infty}=0.
\end{aligned}
\tag{36}
$$
取余式的 0、2、3 三行和 trace 行，得到
$$
\begin{pmatrix}
0&4&3&0\\
1&5&4&5\\
0&0&4&3\\
6&6&6&6
\end{pmatrix},
\qquad \det=6.
\tag{37}
$$
因此无穷端同样满秩。

综上，原 $\mathcal N$ 的十个齐次九阶子式限制到 (16) 后，在整个
$\mathbb P^1(\overline{\mathbb F}_7)$ 上没有共同零点。

## 8. 从整条模 7 射影线到 QQ 的无公共因子

这一步使用原十个最大子式的齐次限制，而不是只用有限 s 的 gcd。

由 (1)–(9)，所有固定矩阵、trace 基变换和线嵌入均定义于
$\mathbb Z_{(7)}$。它们的常数分母只有 2、5 的幂，64 也在该环中可逆。各
$\Delta_i$ 为同次数九的齐次式；其模 7 仍按同一齐次表达式限制到
$(u:v)$，允许某些个别式整体约为零。

假设这些 $\Delta_i$ 在
$\mathbb Q[f_0,\ldots,f_5]$ 中有公共正次齐次因子 H。
把 H 乘一个有理常数，令其在 $\mathbb Z_{(7)}[\mathbf f]$ 中 primitive。
DVR 上的 Gauss 内容乘法说明：由
$\Delta_i=H Q_i$，每个 $Q_i$ 也在
$\mathbb Z_{(7)}[\mathbf f]$ 中。这里不需要任何一个 $\Delta_i$ 的全部系数都是 7 单位。

于是 $\bar H$ 非零、齐次且仍有同一正次数。
将它限制到 (16) 的模 7 射影线。

- 若该限制恒零，则所有 $\bar\Delta_i$ 在线上恒零，与 §4–7 的满秩矛盾。
- 若该限制非零，则它是正次齐次二元多项式，故在
  $\mathbb P^1(\overline{\mathbb F}_7)$ 上有零点；在该点所有
  $\bar\Delta_i=\bar H\bar Q_i$ 均为零，再与整线满秩矛盾。

所以 H 不存在。此证明特别保留齐次无穷端，不能被替换为“有限 s 的模 7 短除为 1”这一较弱说法。它也不需要单个子式的仿射最高次数在模 7 下保持。

## 9. 必要支撑几何像的余维与普通范围

令
$$
J_{\rm pos}=(\Delta_1,\ldots,\Delta_{10})
\subset\mathbb Q[f_0,\ldots,f_5].
$$
§4–7 也表明该理想非零。多项式环是 UFD；若其有高度一的极小素理想，则由齐次性及 UFD 性质，该素理想由一个齐次不可约多项式生成，后者必须整除全部 $\Delta_i$，与 §8 矛盾。
因此
$$
\operatorname{ht}J_{\rm pos}\ge2,\qquad
\dim\operatorname{Proj}\bigl(\mathbb Q[\mathbf f]/J_{\rm pos}\bigr)\le3.
\tag{38}
$$
有限型 Q 代数在代数闭包扩张下维数不变，故该界也是几何维数界。

实际无序五支撑属于
$\operatorname{Sym}^5\mathbb P^1\simeq\mathbb P^5$。
有序五支撑到它的乘积映射有限；在互异支撑开集上仍有限。
由 (15)，实际原图的五支撑像落在上述必要子式零集中。因此其有序或无序支撑几何像及其闭包维数均至多三。

(15) 保持原理想成员和全部 nil；(38) 是由这些普通来源得到的几何维数结论，并不把原理想改成 radical。原 primitive 帧、六个固定 R 图覆盖、真实尺度、完整 m 误差与全无穷四 mean 恢复均沿 §3 引用的原证明保留。换帧只按原同次变换运输矩阵与误差，不把本篇形式线上的图单位添加到物理环。

特别，本篇不分类 $J_{\rm pos}$ 的全部不可约分量，也不宣称它约化。下一节只由其固定行列式呈示推出纯维数和次数。这里仍没有证明九元位置系统的任一解都来自原 K/权/尺度，也没有关闭四邻一般图或其中的唯一 2+2 总和二图。

## 10. 同一必要支撑簇的最小分解、纯维数及次数

这一节只讨论固定行列式理想 $J_{\rm pos}$，不讨论物理全商。
令 $S=\mathbb Q[f_0,\ldots,f_5]$。S 是六维正则多项式环，$\mathcal N$ 是 10×9 的线性矩阵，$J_{\rm pos}$ 是其九阶最大子式理想。该理想非零；因全部生成元为正次数齐次式，它是 proper 理想。§8–9 已证其高度、因而在 S 中的 grade 至少二。

可用的标准结论是 Hilbert–Burch 定理的逆向：若 $(r+1)\times r$ 矩阵的最大子式理想 grade 至少二，则该矩阵与带符号最大子式给出该理想的长度一自由分解；不额外乘一个非单位时其 grade 恰二。准确来源为 David Eisenbud, *The Geometry of Syzygies* (2005), Theorem 3.2，印刷页 33–36（含证明），[原文 PDF](https://www-users.cse.umn.edu/~reiner/REU/REU2019notes/2005_Book_TheGeometryOfSyzygies.pdf)。

在本篇中 $r=9$，取带符号行
$\boldsymbol\delta=((-1)^i\Delta_i)_{i=1}^{10}$。
重复列的 Laplace 展开给 $\boldsymbol\delta\mathcal N=0$。
为就地核清定理的 exactness 应用，也可直接作如下特殊证明：

- 某个最大子式非零，故 $\mathcal N:S^9\to S^{10}$ 单射。
- 若 $z\in\ker\boldsymbol\delta$，在 S 的分式域中有唯一 $v$ 使 $\mathcal Nv=z$，因为两者的秩分别是 9 和 1。
- 对任意高度一素理想 $\mathfrak p$，§8 保证至少一个最大子式不在 $\mathfrak p$ 中。在 $S_{\mathfrak p}$ 用该九行矩阵的伴随求 v，得到 $v\in S_{\mathfrak p}^9$。
- 多项式 UFD 满足 $S=\bigcap_{\operatorname{ht}\mathfrak p=1}S_{\mathfrak p}$：一个有理函数若有不可约分母，就不在对应的高度一局部环中。因此 $v\in S^9$，这证明全部核恰为 $\operatorname{im}\mathcal N$。

于是同一原矩阵给出完整齐次自由分解
$$
\boxed{
0\longrightarrow S(-10)^9
\xrightarrow{\mathcal N}S(-9)^{10}
\xrightarrow{\boldsymbol\delta}S
\longrightarrow S/J_{\rm pos}\longrightarrow0.}
\tag{39}
$$
所有矩阵条目在齐次极大理想中，所以这是最小分解。
两次 depth lemma 给 $\operatorname{depth}S/J_{\rm pos}\ge4$，而 §9 已给维数至多四，因此维数恰四且商环为 Cohen–Macaulay。局部化 (39) 后，任意 associated 素理想的高度至多二；又全部含 $J_{\rm pos}$ 的素理想高度至少二，故所有 associated 素理想的高度恰二。必要射影支撑簇是纯三维，且没有嵌入的较小维 associated 分支。

由 (39) 直接得到
$$
\begin{aligned}
\operatorname{Hilb}_{S/J_{\rm pos}}(t)
&=\frac{1-10t^9+9t^{10}}{(1-t)^6}\\
&=\frac{1+2t+3t^2+4t^3+5t^4+6t^5+7t^6+8t^7+9t^8}
{(1-t)^4}.
\end{aligned}
\tag{40}
$$
因此该必要射影簇的 scheme-theoretic 次数为
$$
1+2+\cdots+9=45.
\tag{41}
$$
其 Hilbert 多项式可保持为完整有限和，或展开为
$$
\boxed{
\sum_{j=0}^{8}(j+1)\binom{n-j+3}{3}
=\frac{15n^3-150n^2+705n-1146}{2}.}
\tag{42}
$$
这里可逐项用
$\sum(j+1)=45,\ \sum j(j+1)=240,\ \sum j^2(j+1)=1500,\ \sum j^3(j+1)=10068$
核对所有系数，没有对子式作新的展开或计算。

纯三维、CM、次数 45 及 (39)–(42) 全部仅属于 $J_{\rm pos}$ 定义的必要位置簇。
实际物理图仍有原 C 定义、真实零点列、权/尺度、全部 P 和未用节点条件；其像可以更小或为空，不能继承本节的自由分解、平坦性或次数等号。

## 11. 证明与执行边界

本篇完整显示固定原 K 的逆、六中心行的全解、五条原余式/trace 行、全部有限余除、两个例外点和无穷端的行列式，以及从原 H/mean/定义差到所有最大子式的普通伴随身份。

这些均为纯手推导。没有生成数学执行源，没有程序导入、AST、试算、因式分解、枚举根、重播 FIRST 或续跑任何已冻结尾。此前资源未返回的算法范围不因本篇结论而被补报完成。

新增且已证明的是：同一原十行九列位置矩阵的全部最大子式没有公共正次因子，其必要支撑簇为次数 45 的纯三维 Cohen–Macaulay 簇；在原 m 单位范围内，实际五支撑的必要几何像维数至多三。其余物理相容保持开放。
