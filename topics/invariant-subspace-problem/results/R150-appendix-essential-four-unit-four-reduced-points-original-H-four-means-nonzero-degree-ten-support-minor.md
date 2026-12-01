# R150：原 H/四 mean 的固定十阶位置子式非恒零及完整普通回返

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：完整纯证明；数学程序、导入、AST、pilot 及数学执行次数均为 0。

## 1. 本篇严格新增什么

本篇接完整十一行十列稿
**c73a27c2e6dfc98738b585dc83fa8ee00090b3e5**，以下称位置稿。
原范围完全相同：essential-four、rank H4、四个约化活动单位点加一个孤立零点，同一固定 K，五个真实尺度及支撑差为单位，且原零点均值 m 已付。

前稿给全部十一 H 与四个真实 mean 的 11×10 必要系统和十个实际系数的共同单位，但没有证明某个最大子式非恒零。本篇固定其中一个十阶子式，完整纸算证明它是一个**非零齐次十次位置多项式**。

该子式在完整原理想中有前稿的明确普通乘子，保全部 nil、无穷点和定义误差。因此实际五点支撑落在一个真正的 proper hypersurface 中。这里只指支撑位置的必要约束；不声称它在所有既有原方程之间代数独立，不声称该超曲面不可约，也不宣布位置有限、物理商自由或原图为空。

本篇仅给出纯证明，没有生成或运行新的数学源。模 7 的有限表在下文完整显示，由同一固定原 K 的逆逐项手推。

## 2. 固定原矩阵与要取的十行

沿位置稿，记实际支撑五次
$$
\mathcal F(X,Y)=\prod_{i=1,2,3,4,w}(\beta_iX-\alpha_iY),
\qquad
f(t)=\mathcal F(t,1)=\sum_{r=0}^{5}f_rt^r,
\qquad n_f=K^{-1}(f_0,\ldots,f_5)^{\mathsf T}.
$$
K 就是原物理核的 6×6 系数矩阵，升幂基次序为 $1,t,\ldots,t^5$。不改变 K 或真实五点。

十个固定对称矩阵 $C^{ij}$ 是
$$
(T-t)^2b_{ij}(T,t),\qquad
b_{ii}=T^it^i,\quad
b_{ij}=T^it^j+T^jt^i\ (i<j),\quad 0\le i\le j\le3
$$
的系数矩阵。列次序固定为
$$
00,\ 01,\ 02,\ 03,\ 11,\ 12,\ 13,\ 22,\ 23,\ 33.
\tag{1}
$$
对任意 C，仍记
$$
A_C=K^{-1}C,\quad
d_l(t)=\sum_{r>l}f_rt^{r-l-1},
$$
$$
\mathcal R_f(C;t)
=\sum_{l,j=0}^{5}(A_C)_{lj}d_l(t)t^j
-f(t)\sum_{j>l}(A_C)_{lj}t^{j-l-1}.
\tag{2}
$$
位置稿已证明此式字面次数至多四，不需要 $f_5$ 的逆。

固定 10×10 矩阵
$$
\mathcal M_0(\mathbf f)=
\left[
\begin{array}{c}
C^{ij}n_f\\
[t^0]\mathcal R_f(C^{ij})\\
[t^1]\mathcal R_f(C^{ij})\\
[t^2]\mathcal R_f(C^{ij})\\
[t^3]\mathcal R_f(C^{ij})
\end{array}
\right]_{ij}.
$$
即保前六个中心行和后五个余式行中的前四个，只删 $[t^4]$ 行。定义
$$
\boxed{\mathscr D_{10}(\mathbf f)=\det\mathcal M_0(\mathbf f).}
\tag{3}
$$
每个条目对 $\mathbf f$ 齐次一次，所以只要非零，(3) 就是齐次十次多项式。下面不展开其可再生的大系数表。

## 3. 固定 K 的有理逆与一个明确形式五次

为使非零证明可以逐项复核，对任意 $\mathbf y=(y_0,\ldots,y_5)^{\mathsf T}$，
解 $K\mathbf u=\mathbf y$ 给
$$
\begin{aligned}
u_2&=y_4/5+y_5,&
u_3&=(y_0-y_1)/32,\\
u_1&=-(y_3+4u_2+8u_3)/32,&
u_0&=-y_5-u_1,\\
u_4&=(y_2-54u_2+4u_3)/5,&
u_5&=5u_4-y_0.
\end{aligned}
\tag{4}
$$
先由原 K 的第 5、6 行求 $u_2$，由第 1 行减第 2 行求 $u_3$，再按第 4、6、3、1 行依次求其余四量；代回全部六行即是字面逆。特别，全部固定分母只含 2、5，故可合法在 7 处约化。

取固定形式系数向量
$$
\mathbf f_*:=K e_2=(0,0,54,-4,5,0)^{\mathsf T},
\qquad
f_*(t)=54t^2-4t^3+5t^4.
\tag{5}
$$
于是 $n_{f_*}=e_2$ 字面成立。

(5) 只是用于证明多项式 (3) 非零的形式输入。它在零点有重因子，且五次最高系数为零；本篇不把它当作一个满足原支撑、mean、尺度或单位条件的物理解。证明一个普遍多项式非零不要求这个形式输入属于物理开图。

## 4. 十个系数、中心六行与余下四元

本节字母 a,b,c,d,e,f,g,h,i,j 仅为十个形式线性系数，与原 trace 权或实际均值无关。写
$$
B_3(T,t)=(1,T,T^2,T^3)
\begin{pmatrix}
a&b&c&d\\
b&e&f&g\\
c&f&h&i\\
d&g&i&j
\end{pmatrix}
(1,t,t^2,t^3)^{\mathsf T}.
$$
相应 C 是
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
\tag{6}
$$
每项来自
$C_{pq}=B_{p-2,q}-2B_{p-1,q-1}+B_{p,q-2}$，越界 B 项为零。

在 (5) 处，六个中心行是
$$
C e_2=(a,-b,2c-2e,d-f,h-2g,i)^{\mathsf T}.
\tag{7}
$$
只用非零有理常数作线性消去，中心行的零核精确写成
$$
a=b=i=0,\qquad e=c,\quad f=d,\quad h=2g,
$$
故剩四个自由线性符号 $(c,d,g,j)$。这是验证固定矩阵秩的常数线性代数，不是对原物理参数作无来源恢复。

此时
$$
C_{\rm rem}=
\begin{pmatrix}
0&0&0&0&c&d\\
0&0&0&-c&-d&g\\
0&0&0&0&0&0\\
0&-c&0&-2g&0&j\\
c&-d&0&0&-2j&0\\
d&g&0&j&0&0
\end{pmatrix}.
\tag{8}
$$

## 5. 不经运行的完整 mod 7 余式表

由 (2)，对单项 $f=t^r$ 有字面有限式
$$
\mathcal R_{t^r}(C;t)=
\sum_{\substack{j\le l\\l<r}}(A_C)_{lj}t^{r+j-l-1}
-\sum_{\substack{j>l\\r\le l}}(A_C)_{lj}t^{r+j-l-1}.
\tag{9}
$$
各指数均非负。(9) 仅将同一项在 (2) 的两处相消，不使用多项式求根或额外分母。

以下所有数在 $\mathbb F_7$ 中，且 C 取 (8)。由 (4) 逐行得所需的 $A_C$ 行：
$$
\begin{aligned}
(A_C)_{0,\bullet}
&=(3c,\ 5c+4d,\ 0,\ 4c+3g,\ 4c+4d+j,\ 4d+3g+2j),\\
(A_C)_{1,\bullet}
&=(4c+6d,\ 2c+3d+6g,\ 0,\ 3c+4g+6j,\ 3c+3d+6j,\ 3d+4g+5j),\\
(A_C)_{2,\bullet}
&=(3c+d,\ 4d+g,\ 0,\ j,\ j,\ 0),\\
(A_C)_{3,\bullet}
&=(0,\ 0,\ 0,\ 2c,\ 2c+2d,\ 2d+5g),\\
(A_C)_{45}&=3d+4g.
\end{aligned}
\tag{10}
$$
(9) 在 r=2,3,4 时只用到 (10) 显示的条目。逐项结果为
$$
\begin{array}{c|ccccc}
&[t^0]&[t^1]&[t^2]&[t^3]&[t^4]\\ \hline
\mathcal R_{t^2}
&4c+6d&5c+3d+6g&5c+2d+3g+6j&5d+2g+6j&0\\
\mathcal R_{t^3}
&3c+d&4c+3d+g&5c+3d+6g&5c+2d+3g&5d+2g\\
\mathcal R_{t^4}
&0&3c+d&4c+3d+g&3d+6g&4d+3g
\end{array}.
\tag{11}
$$
这里末行的常数零与上一行的四次项没有省略。

(5) 的约化是
$$
\overline f_*=5t^2+3t^3+5t^4.
$$
因此 (11) 的固定组合 $5\mathcal R_{t^2}+3\mathcal R_{t^3}+5\mathcal R_{t^4}$ 给
$$
\begin{pmatrix}
[t^0]\mathcal R_{f_*}\\
[t^1]\mathcal R_{f_*}\\
[t^2]\mathcal R_{f_*}\\
[t^3]\mathcal R_{f_*}
\end{pmatrix}
=
\boxed{
\begin{pmatrix}
1&5&0&0\\
3&1&5&0\\
4&6&3&2\\
1&4&0&2
\end{pmatrix}
\begin{pmatrix}c\\d\\g\\j\end{pmatrix}.}
\tag{12}
$$
四次项字面为零。这不影响第 2 节固定的四行选择。

## 6. 固定十阶行列式的非零值

对 (12) 依次作
$R_2-3R_1,R_3-4R_1,R_4-R_1$，第一列展开后余 3×3 是
$$
\begin{pmatrix}
0&5&0\\
0&3&2\\
6&0&2
\end{pmatrix}.
$$
其行列式为 $60=4\bmod7$，故 (12) 的行列式为 4。

把原十列 (1) 排成
$$
a,b,e,f,h,i,\ c,d,g,j.
$$
对应下标排列 $(0,1,4,5,7,8,2,3,6,9)$ 有十个逆序，符号为正。中心六个主元为
$$
1,\ -1,\ -2,\ -1,\ 1,\ 1,
$$
乘积为 $-2$。对下四行消去这些六列后，恰得到 (12)。因此
$$
\boxed{
\mathscr D_{10}(\mathbf f_*)=(-2)\cdot4=6\bmod7.}
\tag{13}
$$
式 (13) 是 $\mathbb Z[1/10]$ 中字面行列式的合法约化。故
$$
\boxed{\mathscr D_{10}\ne0\quad\hbox{于 }\mathbb Q[f_0,\ldots,f_5].}
\tag{14}
$$
它确为齐次十次。这里没有借“一个有限域点满足原条件”提升到特征零；用的仅是一个固定有理多项式具有非零约化值，因此不可能字面恒零。

## 7. 同一个子式的完整原 ordinary 来源

令 $\mathbf b$ 是位置稿从实际原矩阵
$$
W(T,t)=B_G(q(T),q(t))+2mR(T)R(t)
$$
提取的十个系数，而不是任意新的 Gram 矩阵。前稿给
$$
\mathcal M\mathbf b=\mathbf r,\qquad
1=\mathbf u^{\mathsf T}\mathbf b+\sum_{k=0}^{10}h_kv_k-\frac{E_{\rm prim}}{\Omega_w}.
\tag{15}
$$
其中 $h_k=[t^k](2\mathcal H)$，
$\Omega_w=2m\gamma_w^2g_4(P_w)^2$ 为同图旧单位；$\mathbf r$、$E_{\rm prim}$ 的全部定义误差均有前稿 (40)–(50) 的有限普通标签。

为使回原范围就地明确，前六个 r 是
$$
\Delta C\,n_f-\sum_kh_kS_kn_f,
$$
后五个是下列多项式的系数：
$$
\begin{aligned}
&\frac12\sum_i a_i E_i\beta_i\,\mathcal F(t,1)/L_i(t,1)
-\sum_kh_k\mathcal R_f(S_k;t)\\
&\qquad+\mathcal R_f(\Delta C;t)
-\frac12\sum_i a_i\Delta E_i\beta_i\,\mathcal F(t,1)/L_i(t,1).
\end{aligned}
\tag{16}
$$
各除 $L_i$ 仅表示从真实乘积中删去该因子。$\Delta C$ 保完整
$B_{G^\circ}(\Delta q,q^\circ)$、其转置、二次交项、
$B_{\Delta G}(q,q)$ 以及 $2\Delta m RR$ 和 R 定义差。
$\Delta E_i$ 保 Gram/degree/mean 全部乘积差，$E_{\rm prim}$ 保
$n_w^{\mathsf T}\Delta Cn_w-2\Delta m\gamma_w^2g_4(P_w)^2$。
这些都是原实际列、尺度、K、m 定义和全部六 mean 的普通来源，不借自由参数偏导。

取 (15) 中与 $\mathcal M_0$ 同样的十项 $\mathbf r_0$。普通伴随给
$$
\mathscr D_{10}\mathbf b=\operatorname{adj}(\mathcal M_0)\mathbf r_0.
$$
再乘 (15) 的共同单位身份，得到整个原环中的确切返回
$$
\boxed{
\mathscr D_{10}(\mathbf f)
=
\mathbf u^{\mathsf T}\operatorname{adj}(\mathcal M_0)\mathbf r_0
+\mathscr D_{10}(\mathbf f)
\left(\sum_kh_kv_k-\frac{E_{\rm prim}}{\Omega_w}\right).
}
\tag{17}
$$
因此 $\mathscr D_{10}(\mathbf f)\in I$，而且是整个普通理想成员，不只是其 radical。式 (17) 未增加任何未付头逆，也未用 (13) 的形式点来支付实际位置参数。

## 8. 位置含义、无穷点与仍保留的条件

在五次系数的射影空间 $\mathbb P^5_{\mathbb Q}$，(14) 定义真正的十次超曲面。
它对五点乘积的回拉也不是恒零：在五点全有限的开图，f 首一，其其余五系数是五个独立位置变量的初等对称多项式。初等对称多项式代入是单射；例如按位置变量的字典序，各单项式 $\prod e_i^{a_i}$ 的最高单项式指数
$(\sum_{i\ge1}a_i,\ldots,\sum_{i\ge5}a_i)$ 两两不同。
又因 (3) 齐次，非零式在 $f_5=1$ 上仍非零。局部化支撑差不杀掉此非零多项式。

所以实际五点支撑的几何像确实包含在一个 proper hypersurface 中；其位置维数至多四，而不是任意五维位置。这个维数陈述只关心支撑位置，不含权、尺度、其 nil 厚度或全部原解的维数。

无穷点没有被排除。原 (2)、(3)、(16)、(17) 不反 $f_5$，因此给同一齐次系数空间的全局普通条件。若要反向恢复四 mean，仍用位置稿的六固定 R 图：
$\sum_j\zeta_j\mathcal F(R_j)=1$，并同步运输 K、Sym5、原尺度和全部定义误差。不同图上不能把未经运输的同名固定行选择强行认作同一个新矩阵；本篇所用的 (3) 始终由原固定 K 和原支撑系数定义，或将这整个普通式同步运输。

所有十个实际 b、完整原 C 定义、其余余式行、全部十一 H、原最高十六系数、零点 mean、节点同 m 条件和真实 K 边仍然保留。一个非零最大子式并不等价于完整矩阵条件，也不解决其零面或其它十个最大子式。未分裂任何根，未删原 nil；没有重开已冻结的 FIRST 尾。
