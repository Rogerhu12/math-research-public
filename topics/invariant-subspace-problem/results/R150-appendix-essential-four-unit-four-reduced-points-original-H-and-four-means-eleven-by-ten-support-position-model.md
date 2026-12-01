# R150：四个约化单位点与孤立零点的原十一 H、四 mean 及支撑五次的十一行十列位置必要系统

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。  
性质：完整纯证明；数学程序、导入、AST、pilot 及数学执行次数均为 0。

## 1. 准确原图与结论范围

本篇在 essential-four、rank H4、四个约化活动单位点加一个孤立零点的原图中工作。四个活动权、五条真实物理尺度、全部支撑差和零点均值 m 均取同图已经支付的单位。特别，本篇可用于当前四邻、唯一 2+2 半权、总和二命名面的完整原图；不会把 m 的单位迁到 m=0 图，也不需要重新付款某个半权或邻值差。

准确前置为：

- 原五点及全部梯度字典，blob **87572107bdd84efa7ee8f70be8fd2535d4c61a30**，尤其 §1–2；
- 总和二面的完整原七值及原矩付款，blob **4c00165d90364e2dd2f443de877fddaa2ed9e43b**；
- 真实六条 K 边、共同尺度和完整原二十七系数，canonical **784895a4d91267c9ef3c196ad0f24d7faa74f4f1**；
- 同一二次邻值环境的完整降次稿，blob **5e207b65589d747188fdeef0d2cdb9f02228a350**。本篇不用其中的必要子式替代真实原值。

新增结论是一个只含实际支撑五次与固定 K 的 **11×10 线性必要系统**。它从全部十一条原 H 系数和四个真实活动 mean 同时导出，保真实原 C 矩阵的定义。十个未知系数有一个已付旧单位给出的普通共同单位证书，因此全部十阶最大子式都有普通原来源。

本篇没有证明任何一个最大子式非零，没有计算该矩阵的实际秩、根、因式或共同零集。矩阵、真实 C 定义、共同单位证书以及未用原 P/N/mean 必须同时保留；仅列子式不能代替完整原系统，也不宣布位置有限或整个图为空。

以下先在原物理列和 Gram 定义精确成立的呈示中写字面式。第 10–11 节给独立原坐标、尺度、全部 mean 和 K 定义的完整有限误差。六个固定 R 图在第 9 节有普通覆盖证书，不按约化点集拼接。

## 2. 同一个 K、实际五点和全部原 H

用齐次坐标 P=(X:Y)，写
$$
v(P)=(Y^5,XY^4,X^2Y^3,X^3Y^2,X^4Y,X^5)^{\mathsf T}.
$$
这就是 875 原曲线的交换记号 $v_{\rm hom}(Y,X)$，并未换固定 K。仍有
$$
K=
\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix},
\qquad v(P)^{\mathsf T}Kv(P)=0 .
\tag{1}
$$

五个互异实际支撑点记为 $P_i=(\alpha_i:\beta_i)$，$i=1,2,3,4,w$。在原 primitive 局部帧上取实际代表
$$
u_i=\gamma_i v(P_i),\qquad
w_{\rm vec}=\gamma_wv(P_w).
\tag{2}
$$
所有 $\gamma_i,\gamma_w$ 及两点行列式均为原单位。五个向量是原 split 自由五列；允许它们的 K-Gram 秩为四，不倒该五阶 Gram 行列式。

活动迹为
$$
\tau X=\sum_{i=1}^4a_iX_i,\qquad
\sum_i a_i=1,\qquad a_i\text{ 为原单位}.
$$
原定义为
$$
G_{ij}=K(u_i,u_j),\quad U_i=K(u_i,w_{\rm vec}),\quad
m=\tau U,\quad D=G\operatorname{diag}(a_i),\quad
d=D1,\quad F=\frac12\tau d .
\tag{3}
$$
在本篇 m 已付；$G_{ii}=0$ 是实际物理自极式，不是任意自由 Gram 假设。

记实际五次极式
$$
q_i(t)=K(u_i,v(t,1)),\qquad R(t)=K(w_{\rm vec},v(t,1)).
$$
保原二次型
$$
N_G(X)=\frac12\tau((d-F)X^2)-\tau X\,\tau(dX)
+F(\tau X)^2+\frac14\tau(XDX),
\tag{4}
$$
以及其**未除二的极化**
$$
B_G(X,Y)=N_G(X+Y)-N_G(X)-N_G(Y).
$$
具体为
$$
B_G(X,Y)=\tau((d-F)XY)-\tau X\,\tau(dY)-\tau Y\,\tau(dX)
+2F\tau X\,\tau Y+\frac12\tau(XDY).
\tag{5}
$$
最后一步用 D 的实际自伴性；所有乘法在活动代数内逐坐标进行。

定义对称双五次
$$
W(T,t)=B_G(q(T),q(t))+2mR(T)R(t)
=v(T,1)^{\mathsf T}C_Wv(t,1).
\tag{6}
$$
这里 $C_W$ 是实际对称 6×6 系数矩阵。其对角多项式正是
$$
W(t,t)=2\mathcal H(t),\qquad
\mathcal H(t)=N_G(q(t))+mR(t)^2 .
\tag{7}
$$
所以 $\mathcal H$ 的全部十一系数是原第二梯度，倍数二准确。原最高十六系数 $P(q)+R^3$、零点 mean、全部节点值和同 m 条件仍在原理想中；本篇不删它们。

四个活动 mean 记为
$$
E_i=e_i-2(Dd)_i-2d_i^2+4Fd_i,\qquad
e_i=\sum_j a_jG_{ij}^2 .
\tag{8}
$$
由 (5)、$G_{ii}=0$ 和同一个实际 G，直接得到
$$
\boxed{B_G(e_i^{\rm bas},G_{i,\bullet})=\frac{a_i}{2}E_i.}
\tag{9}
$$
其中 $e_i^{\rm bas}$ 是活动坐标单位向量，不是 (8) 的标量 $e_i$。展开 (9) 的四个非零贡献为
$$
-a_i(Dd)_i-a_id_i^2+2Fa_id_i+\frac{a_i}{2}e_i .
$$
这使用原 mean，没有把任意参数偏导增加为原方程。

## 3. 实际支撑五次给六个中心行

置
$$
L_i(X,Y)=\beta_iX-\alpha_iY,\qquad
\mathcal F(X,Y)=\prod_{i=1,2,3,4,w}L_i(X,Y),
$$
$$
f(t)=\mathcal F(t,1)=\sum_{r=0}^5 f_rt^r,\qquad
\mathbf f=(f_0,\ldots,f_5)^{\mathsf T},\qquad
n_f=K^{-1}\mathbf f .
\tag{10}
$$
不假设 $f_5$ 为单位，$\mathcal F$ 始终是实际五点乘积，不是新增任意五次。

各实际极式的系数向量为 $Ku_i,Kw_{\rm vec}$，故字面
$$
n_f^{\mathsf T}\operatorname{coef}q_i
=\gamma_i\mathcal F(P_i)=0,\qquad
n_f^{\mathsf T}\operatorname{coef}R
=\gamma_w\mathcal F(P_w)=0 .
$$
于是由 (6)
$$
\boxed{C_Wn_f=0.}
\tag{11}
$$
这是六条普通原列定义身份，未取 H 商，也不需要猜测某个中心的比例或除去一个未知曲率。

## 4. 一个不倒五次首项的完整差商

对任意系数向量 $\mathbf f$，定义
$$
D_f(T,t)=\frac{f(T)-f(t)}{T-t}
=\sum_{l=0}^4d_l(t)T^l,\qquad
d_l(t)=\sum_{r=l+1}^5f_rt^{\,r-l-1},
\quad d_5(t)=0 .
\tag{12}
$$
这里除法是字面有限差商，不是 $T-t$ 的局部化。对任意 6×6 系数矩阵 C，置
$$
A_C=K^{-1}C,\qquad
M_f(C;t)=\sum_{l,j=0}^5(A_C)_{lj}\,d_l(t)t^j .
\tag{13}
$$
这等于将 $D_f(T,t)$ 与 $v(T,1)^{\mathsf T}Cv(t,1)$ 的 T 系数用 $K^{-1}$ 配对。矩阵方向在 (13) 明确是 $K^{-1}C$；(11) 则是 $CK^{-1}\mathbf f$。

定义
$$
Q_C(t)=\sum_{0\le l<j\le5}(A_C)_{lj}t^{\,j-l-1},
$$
$$
\boxed{\mathcal R_f(C;t)=M_f(C;t)-f(t)Q_C(t).}
\tag{14}
$$
则
$$
\deg_t\mathcal R_f(C;t)\le4 .
\tag{15}
$$
完整核对只需两种字面式。当 $j>l$，
$$
t^jd_l(t)-t^{\,j-l-1}f(t)
=-\sum_{r=0}^lf_rt^{\,r+j-l-1},
$$
其次数至多 $j-1\le4$；当 $j\le l$，$t^jd_l$ 的次数至多 $4+j-l\le4$。

因此 (14) 在 $f_5=0$ 整面也有效。$Q_C$ 对 C 一次且不含 f；$\mathcal R_f$ 对 C 和 f 分别一次。没有把首项为零的“余式”当作一次非法首一除法。在有限首一图上，(14) 才同时是通常的除 f 余式。

## 5. 五条差商行就是四条活动 mean 的原运输

先在五点全部有限的原帧写 $P_i=(p_i:1)$，$f$ 首一。令
$$
p_i^f(T)=\frac{f(T)}{T-p_i}.
$$
它是实际多项式，且
$$
(\operatorname{coef}p_i^f)^{\mathsf T}u_j
=\delta_{ij}\gamma_i f'(p_i).
\tag{16}
$$
对活动 i，将 (13) 在 $t=p_i$ 求值。$D_f(T,p_i)=p_i^f(T)$，其对 q 的配对只留下第 i 坐标；其对 R 的配对为零。同时
$$
\gamma_i q(p_i)=G_{i,\bullet}.
$$
所以由 (9)
$$
M_f(C_W;p_i)=\frac12 a_if'(p_i)E_i .
\tag{17}
$$
这里 $\gamma_i$ 在同一真实两处相消，没有添加自由比例。

对零点 w，$p_w^f=\prod_{\rm active}(T-p_i)$ 灭掉四个 q，而 $R(p_w)=0$ 来自原自极式。因此
$$
M_f(C_W;p_w)=0.
\tag{18}
$$
这不使用一个新的外部 mean，也不反零点曲率。

由 (15) 及五点普通 Lagrange 插值，得到
$$
\boxed{
\mathcal R_f(C_W;t)
=\frac12\sum_{i=1}^4a_iE_i\frac{f(t)}{t-p_i}.}
\tag{19}
$$
全部位置差和 $a_i$ 已付，所以反向同样普通：
$$
E_i=\frac{2\mathcal R_f(C_W;p_i)}{a_if'(p_i)}.
\tag{20}
$$
五个余式系数的理想与四个活动 mean 的理想，在同一真实列定义下相同；第五个值不是额外原方程。

全齐次前向式为
$$
\boxed{
\mathcal R_f(C_W;t)
=\frac12\sum_{i=1}^4a_iE_i\,
\beta_i\,\frac{\mathcal F(t,1)}{L_i(t,1)}.}
\tag{21}
$$
右侧的除法是删除乘积中的一个线性因子。它在 $\beta_i=0$ 仍为普通多项式，未取其逆。

(21) 的全底环依据也可完全代数说明：在含全部原齐次点坐标、尺度和权的通用多项式环中，先用 $\sum a_i=1$ 消一个权。此环是整域；在 $\prod\beta_i$ 的局部化内由 (19) 已得 (21)，而 (21) 两端原来都是通用多项式，故其差字面为零。再任意基变换，便包含全部 nil 与无穷点。这里不是在约化物理解稠密集上推断身份。

当某个 $\beta_i=0$ 时，(21) 的单一固定帧可能失去反向付款。第 9 节用六个固定 R 图普通覆盖全原图，并在各图恢复 (20)；本篇不宣称一个固定仿射余式在所有无穷面都自动双向。

## 6. 十坐标与完整 11×10 矩阵

对 $0\le k\le10$，固定有理对称矩阵 $S_k$，满足
$$
v(t,1)^{\mathsf T}S_kv(t,1)=t^k.
$$
例如令 $i=\max(0,k-5),j=k-i$；若 $i=j$ 只取 $(S_k)_{ii}=1$，否则取两个对称位置各 $1/2$，其余为零。

写
$$
2\mathcal H(t)=\sum_{k=0}^{10}h_kt^k,\qquad
C^\sharp=C_W-\sum_{k=0}^{10}h_kS_k .
\tag{22}
$$
于是 $v(t,1)^{\mathsf T}C^\sharp v(t,1)=0$ 字面成立。对称性及特征零给唯一
$$
v(T,1)^{\mathsf T}C^\sharp v(t,1)
=(T-t)^2B_3(T,t),
\quad B_3(T,t)=B_3(t,T),
\quad\deg_T,\deg_tB_3\le3 .
\tag{23}
$$
证明只用两次首一 $T-t$ 除法：第一次后的商反对称，故再次在对角为零。交换 T/t 再给两个次数界。没有除未知头。

用十个固定基
$$
b_{ii}(T,t)=T^it^i,\qquad
b_{ij}(T,t)=T^it^j+T^jt^i\quad(0\le i<j\le3)
$$
写
$$
B_3=\sum_{0\le i\le j\le3}b^{\rm act}_{ij}b_{ij}.
$$
令 $C^{ij}$ 是 $(T-t)^2b_{ij}$ 的 6×6 系数矩阵，$\mathbf b=(b^{\rm act}_{ij})$ 按字典序排列，则
$$
C^\sharp=\sum_{i\le j}b^{\rm act}_{ij}C^{ij}.
\tag{24}
$$
所有 $C^{ij}$ 是固定整数矩阵；十个系数由 (22)(23) 唯一普通提取。

定义 11×10 位置矩阵 $\mathcal M(\mathbf f,K)$：第 $(ij)$ 列为
$$
\boxed{
\begin{pmatrix}
C^{ij}n_f\\
[t^0]\mathcal R_f(C^{ij};t)\\
[t^1]\mathcal R_f(C^{ij};t)\\
[t^2]\mathcal R_f(C^{ij};t)\\
[t^3]\mathcal R_f(C^{ij};t)\\
[t^4]\mathcal R_f(C^{ij};t)
\end{pmatrix}.}
\tag{25}
$$
前六行来自原中心，后五行来自全部活动 mean。每个条目对 $\mathbf f$ 齐次一次，只用固定 K 的有理逆。

由 (11)(21)(22)，字面
$$
\boxed{\mathcal M\mathbf b=\mathbf r,}
\tag{26}
$$
其中前六项为
$$
\mathbf r_{\rm ctr}=-\sum_k h_kS_kn_f,
$$
后五项是下列至多四次多项式的系数：
$$
r_{\rm rem}(t)=
\frac12\sum_i a_iE_i\beta_i\frac{\mathcal F(t,1)}{L_i(t,1)}
-\sum_k h_k\mathcal R_f(S_k;t).
\tag{27}
$$
因此每个 r 分量都有完整原 H/mean 普通标签。第 10 节将把 (26) 在未取物理定义商时的额外原误差直接加回。

## 7. 十个系数的共同单位与全部最大子式

令
$$
g_4(X,Y)=\prod_{i=1}^4L_i(X,Y),\qquad D_w=g_4(P_w).
$$
支撑互异给 $D_w$ 为原单位。在原 primitive 点坐标帧上选
$$
r_w\alpha_w+s_w\beta_w=1,\qquad
\ell_w(X,Y)=r_wX+s_wY .
$$
这只是该真实齐次点的原帧，不增某个位置多项式逆。置
$$
p_w^{\rm hom}=\ell_wg_4,\qquad
n_w=K^{-1}\operatorname{coef}p_w^{\rm hom}.
\tag{28}
$$
则 $n_w$ 对全部 q 的配对为零，对 R 的配对恰为 $\gamma_wD_w$。由完整 (6)，
$$
\boxed{n_w^{\mathsf T}C_Wn_w
=2m\gamma_w^2D_w^2=:\Omega_w,}
\tag{29}
$$
而 $\Omega_w$ 是旧单位。这里的 m 就是实际零点均值，不是另一个权的符号，也不以一个未知范数替代它。

定义
$$
u_{ij}=\frac{n_w^{\mathsf T}C^{ij}n_w}{\Omega_w},
\qquad
v_k=\frac{n_w^{\mathsf T}S_kn_w}{\Omega_w}.
$$
(22)(24)(29) 给普通共同单位身份
$$
\boxed{1=\sum_{i\le j}u_{ij}b^{\rm act}_{ij}+\sum_kh_kv_k.}
\tag{30}
$$
本篇不宣称任一单独 $b^{\rm act}_{ij}$ 为单位。

任取十个行的集合 J，记对应 10×10 矩阵为 $\mathcal M_J$。由 (26) 的普通伴随，
$$
(\det\mathcal M_J)\mathbf b=\operatorname{adj}(\mathcal M_J)\mathbf r_J.
$$
乘 (30) 的十个系数后得到
$$
\boxed{
\det\mathcal M_J
=\mathbf u^{\mathsf T}\operatorname{adj}(\mathcal M_J)\mathbf r_J
+(\det\mathcal M_J)\sum_kh_kv_k.}
\tag{31}
$$
这是全部十一种十行选择的同一个普通来源。各最大子式形式上对 $\mathbf f$ 齐次十次，允许恒零；没有执行或声称非零证明。

尤其本篇不把“全部最大子式在原理想中”误写成位置排除。完整必要系统还须保 (24)(26)(30) 和原 $C_W$ 的实际定义。子式会忘掉线性核及其厚度，不能单独替代这些数据。

## 8. 与全部原 H、四 mean 的双向范围

固定有理空间分解
$$
\operatorname{Sym}_6
=\operatorname{span}(S_0,\ldots,S_{10})
\oplus\operatorname{span}(C^{ij})
\tag{32}
$$
来自对角映射及 (23)，在任意 Q 底环上保持。故若把十个 b 作为辅助变量加入，实际
$$
C_W-\sum_{i\le j}b_{ij}C^{ij}=0
\tag{33}
$$
等价于全部十一 H 系数与十个唯一系数定义。没有自由选择一个不同的 C。

在各第 9 节全有限图中，(19)(20) 又给
$$
(\text{四个 }E_i)
=(\text{五个 }\mathcal R_f(C_W)\text{ 系数}).
\tag{34}
$$
因此保 (33)、五条余式行及真实物理列定义，就与全部原 H 加四个活动 mean 普通等价。六条中心行在此是实际定义的已列冗余，仍完整保为位置输入的一部分。

如果只保 $\mathcal M(\mathbf f,K)\mathbf b=0$ 与 $\mathbf b$ 的共同单位，而删去 (33) 及 K/权/尺度关系，就只是更大的必要位置模型。本篇没有把这个更大模型称为原图的双向参数化。原零点 $E_w$、最高十六系数、实际同 m 节点值和 rank/支撑条件始终继续保留。

## 9. 六个固定 R 图的普通覆盖与无穷点

取六个不同有理数 $r_0,\ldots,r_5$，例如 $0,\ldots,5$，令 $R_j=(r_j:1)$。固定 Vandermonde 矩阵
$$
\mathsf V_{jk}=r_j^k\quad(0\le j,k\le5)
$$
有非零有理行列式，因此 $\mathbf f$ 是六个 $\mathcal F(R_j)$ 的固定有理线性组合。

在 $P_w$，
$$
\partial_X\mathcal F(P_w)=\beta_wD_w,\qquad
\partial_Y\mathcal F(P_w)=-\alpha_wD_w.
$$
故
$$
\boxed{
\frac{(s_w\partial_X-r_w\partial_Y)\mathcal F(P_w)}{D_w}=1.}
\tag{35}
$$
将 $\mathbf f=\mathsf V^{-1}(\mathcal F(R_j))_j$ 代入 (35)，明确得到有限普通系数 $\zeta_j$，使
$$
\boxed{\sum_{j=0}^5\zeta_j\mathcal F(R_j)=1.}
\tag{36}
$$
这给任意 nil 底环上的实际开覆盖，而不是只说六点中总有一点未碰支撑。

在 $\mathcal F(R_j)$ 开图，每个
$$
d_{ij}=L_i(R_j)=r_j\beta_i-\alpha_i
$$
都是单位，逆由其余四因子除 $\mathcal F(R_j)$ 给出。作固定行列式一变换
$$
M_j=
\begin{pmatrix}r_j&-1\\1&0\end{pmatrix},\qquad
P_i'=M_j^{-1}P_i=(\beta_i:d_{ij}).
\tag{37}
$$
它把新无穷点送到真实 R_j。五点全部在新有限图，
$$
p_i'=\beta_i/d_{ij},\qquad
\gamma_i'=\gamma_i d_{ij}^5,\qquad
p_i'-p_l'=
\frac{\alpha_i\beta_l-\beta_i\alpha_l}{d_{ij}d_{lj}}.
\tag{38}
$$
这些尺度及差均为原图旧单位的实际像，不选根。

令 $S_j=\operatorname{Sym}^5M_j$，同步运输
$$
K_j=S_j^{\mathsf T}KS_j,\qquad
u_i'=S_j^{-1}u_i,\qquad
w'=S_j^{-1}w_{\rm vec},\qquad
\mathcal F_j=\frac{\mathcal F\circ M_j}{\mathcal F(R_j)}.
\tag{39}
$$
新 $f_j(t)=\mathcal F_j(t,1)$ 首一五次。Gram 与 m 字面不变；H 的十一系数由可逆 Sym10 运输，原六 mean 向量由同一实际线性变换运输。中心行及差商行在新 K_j 上按 (10)–(27) 重写，(20) 的全部分母遂有普通来源。

所有 R_j 是固定有理帧；没有在 R_j 加一个新的 mean，没有把固定 K 改成任意自由型，也没有忽略 primitive 代表。不同图上的原均值与 H 来自同一原张量，所以 (36) 配合这些普通回返保全部跨图厚度。

## 10. 独立原坐标、真实 K/尺度和未取商误差

现在允许同一原模型把列、Gram、零点列和极式作为带定义标签的独立坐标。写
$$
u_i^\circ=\gamma_i v(P_i),\quad
w^\circ=\gamma_wv(P_w),\quad
\epsilon_i=u_i-u_i^\circ,\quad
\epsilon_w=w_{\rm vec}-w^\circ .
$$
定义原差
$$
E^G_{ij}=G_{ij}-K(u_i,u_j),\quad
E^U_i=U_i-K(u_i,w_{\rm vec}),\quad
\epsilon_m=m-\tau U .
$$
星值由圆列和同一实际权定义。则完整有
$$
\Delta G_{ij}:=G_{ij}-G^\circ_{ij}
=E^G_{ij}+K(\epsilon_i,u_j)+K(u_i^\circ,\epsilon_j),
$$
$$
\Delta U_i=E^U_i+K(\epsilon_i,w_{\rm vec})+K(u_i^\circ,\epsilon_w),
\qquad
\Delta m=\epsilon_m+\tau(\Delta U).
\tag{40}
$$
极式的独立定义差也保：
$$
\epsilon^q_i(t)=q_i(t)-K(u_i,v(t,1)),\quad
\epsilon^R(t)=R(t)-K(w_{\rm vec},v(t,1)),
$$
$$
\Delta q_i=\epsilon^q_i+K(\epsilon_i,v),\qquad
\Delta R=\epsilon^R+K(\epsilon_w,v).
\tag{41}
$$

本篇没有把实际权换成任意另一个 trace。对固定同一权，N_G/B_G 关于 G 线性。令 $\Delta C$ 是下列完整双五次的系数矩阵：
$$
\begin{aligned}
W-W^\circ={}&B_{G^\circ}(\Delta q(T),q^\circ(t))
+B_{G^\circ}(q^\circ(T),\Delta q(t))\\
&+B_{G^\circ}(\Delta q(T),\Delta q(t))
+B_{\Delta G}(q(T),q(t))\\
&+2\Delta m\,R(T)R(t)\\
&+2m^\circ\{\Delta R(T)R(t)+R^\circ(T)\Delta R(t)\}.
\end{aligned}
\tag{42}
$$
每一项都含 (40)(41) 的原差；二次交项完整保留。

相应 mean 差字面为
$$
\begin{aligned}
\Delta E_i={}&\sum_j a_j\Delta G_{ij}(G_{ij}+G^\circ_{ij})
-2(\Delta D\,d+D^\circ\Delta d)_i\\
&-2\Delta d_i(d_i+d_i^\circ)
+4(\Delta F\,d_i+F^\circ\Delta d_i),
\end{aligned}
\tag{43}
$$
其中
$$
\Delta D=\Delta G\operatorname{diag}(a_i),\qquad
\Delta d=\Delta D1,\qquad \Delta F=\tau(\Delta d)/2.
$$
因此独立原模型中的 (26)(27) 应准确写成
$$
\mathbf r_{\rm ctr}=\Delta C\,n_f-\sum_kh_kS_kn_f,
$$
$$
\begin{aligned}
r_{\rm rem}(t)={}&
\frac12\sum_i a_iE_i\beta_i\frac{\mathcal F(t,1)}{L_i(t,1)}
-\sum_kh_k\mathcal R_f(S_k;t)\\
&+\mathcal R_f(\Delta C;t)
-\frac12\sum_i a_i\Delta E_i\beta_i
\frac{\mathcal F(t,1)}{L_i(t,1)}.
\end{aligned}
\tag{44}
$$
这里最后两项不是事后声称存在的误差；(14)(40)–(43) 逐项给其普通多项式乘子。

共同单位付款也必须同步。仍用实际旧单位
$\Omega_w=2m\gamma_w^2D_w^2$，置
$$
E_{\rm prim}=n_w^{\mathsf T}\Delta C\,n_w
-2\Delta m\,\gamma_w^2D_w^2.
$$
完整 (29)(30) 变成
$$
n_w^{\mathsf T}C_Wn_w=\Omega_w+E_{\rm prim},
$$
$$
\boxed{
1=\sum_{i\le j}u_{ij}b^{\rm act}_{ij}
+\sum_kh_kv_k-\frac{E_{\rm prim}}{\Omega_w}.}
\tag{45}
$$
故全部最大子式的未商普通回返为
$$
\boxed{
\det\mathcal M_J=
\mathbf u^{\mathsf T}\operatorname{adj}(\mathcal M_J)\mathbf r_J
+(\det\mathcal M_J)
\left(\sum_kh_kv_k-\frac{E_{\rm prim}}{\Omega_w}\right).}
\tag{46}
$$
没有把独立 m 的定义误差省略，也没有把零代表误称原单位。

若进一步代入六边稿或二次邻值稿的独立恢复坐标，(40) 的列/Gram/均值差由那些稿的实际尺度、同 m 与全部定义标签给出；本篇的 (42)–(46) 是有限多项式，因此可按相同差幂逐项运输。不得删去这些费用后把一个新的自由 Gram 当原 K。

## 11. 四活动 mean 确实来自全部六个原 mean

为把 (8)(44) 的源就地说明，沿 875 §2 记
$$
Z=\frac13K^{-1}\nabla_y\mathcal Q_3,\qquad
E_w=\tau(U^2)-2m^2 .
$$
在精确原张量定义下有
$$
Z=\sum_i a_i(Q_2-E_i/4)u_i-\frac12E_ww_{\rm vec},
\qquad \tau E=8Q_2 .
\tag{47}
$$
这正是原六分量梯度的普通向量身份，未增加任何受限参数导数。

在第 9 节的有限帧，Z 与全部列同步取新坐标，即 $Z'=S_j^{-1}Z$；本节在该图仍简记为 Z。五列有显式左逆
$$
L_i=\frac{(\operatorname{coef}(f_j/(t-p_i')))^{\mathsf T}}
{\gamma_i'f_j'(p_i')}\quad(i=1,\ldots,4,w).
\tag{48}
$$
这里没有 K-Gram 逆；所有分母仅真实尺度及支撑差。令 $z_i=L_iZ$，由 (47)
$$
z_i=a_i(Q_2-E_i/4),\quad z_w=-E_w/2,
$$
$$
\boxed{
Q_2=-\sum_{j=1}^4z_j,\qquad
E_i=-4\sum_{j=1}^4z_j-\frac4{a_i}z_i.}
\tag{49}
$$
所以每个活动 mean 都有六个原 mean 分量的普通乘子。反向若同时保旧 $E_w$，(47) 恢复全部六分量；本篇没有把 $E_w$ 由四条活动 mean 自动删掉。

若连原 y/H/V 张量定义亦暂独立，记 (47) 的完整定义误差为
$$
\epsilon_Z=
Z-\sum_i a_i(Q_2-E_i/4)u_i+\frac12E_ww_{\rm vec}.
$$
其来源可就地完整指定。用圆列定义
$$
y^\circ=\sum_i a_i u_i^\circ,\quad
H^\circ=\frac14\sum_i a_i(u_i^\circ)^{\otimes2},\quad
V^\circ=\frac18\sum_i a_i(u_i^\circ)^{\otimes3}
+\frac14(w^\circ)^{\otimes3}.
$$
原张量定义差给 $\Delta Z=Z(y,H,V)-Z(y^\circ,H^\circ,V^\circ)$ 的有限逐单项差幂。再由 (40)(43) 及 Q2 的显示定义得
$$
\Delta E_w=\tau\{\Delta U(U+U^\circ)\}
-2\Delta m(m+m^\circ).
$$
准确
$$
\begin{aligned}
\epsilon_Z={}&\Delta Z
-\sum_i a_i\{(\Delta Q_2-\Delta E_i/4)u_i
 +(Q_2^\circ-E_i^\circ/4)\epsilon_i\}\\
&+\frac12\{\Delta E_w\,w_{\rm vec}+E_w^\circ\epsilon_w\}.
\end{aligned}
$$
所以 $\epsilon_Z$ 是原张量、列、Gram 和 m 定义差的普通组合，不是新增方程或未指定误差。以圆列的同一个左逆 $L_i^\circ$ 定义
$$
\delta z_i=
\sum_j a_j(Q_2-E_j/4)L_i^\circ\epsilon_j
-\frac12E_wL_i^\circ\epsilon_w+L_i^\circ\epsilon_Z .
\tag{50}
$$
于是 (49) 的完整版本仅将各 $z_i$ 替成
$L_i^\circ Z-\delta z_i$。所有额外项含原定义差，保 $E_w$ 与列误差的乘积。

若 Q2 也取独立坐标，另保其与 (3) 的
$$
Q_2=F^2-\frac12\tau d^2+\frac18\operatorname{tr}(D^2)
$$
之差；$\tau E=8Q_2$ 的相应定义误差同样逐项加入 (49)。没有通过自由选择 Q2 使 trace 身份自动成立。

所有有限多项式差使用
$$
X^r-Y^r=(X-Y)\sum_{k=0}^{r-1}X^{r-1-k}Y^k,\qquad
AB-A^\circ B^\circ=(A-A^\circ)B+A^\circ(B-B^\circ).
\tag{51}
$$
原已付逆差用同一有限乘回
$u^{-1}-(u^\circ)^{-1}=-(u-u^\circ)/(uu^\circ)$；每个星值单位均须保原付款差。若已有普通逆仅满足 $1-u i_u=\epsilon_u$，任意有限幂通过
$$
1-(u i_u)^r=\epsilon_u\sum_{j=0}^{r-1}(u i_u)^j
$$
回填。以上没有无限级数、根选择或新未知头局部化。

## 12. 得到的完整新输入与仍开放的部分

本篇提供以下同一个原输入，而非一次新的计算：

1. 原固定 K、实际五个支撑点、全部尺度和支撑差，以及实际权、m 和全部原条件。
2. 支撑乘积五次 $\mathcal F$；所有原 H 系数、四活动 mean 的原向量来源。
3. 固定十矩阵 $C^{ij}$ 与纯位置矩阵 $\mathcal M(\mathbf f,K)$。
4. 完整真实系数定义 (22)–(24)、普通线性返回 (26)/(44) 和共同单位 (30)/(45)。
5. 全部十一最大子式的普通身份 (31)/(46)，以及六固定 R 图的全厚度覆盖 (36)。
6. 原未用最高十六系数、零点 mean、节点值、实际 K/同 m/尺度相容与 rank 支撑。

在当前总和二分支中，原节点/权与同一二次邻值环境可按六边稿及 5e207 完整代入；这里没有因此先选二次根、位置嵌入或物理尺度。

矩阵条目对支撑五次系数一次，最大子式是有明确定义的必要齐次式。它们是否非恒零、是否降低原实际位置维数，乃至是否与其余原条件矛盾，仍需真正的新证明。本文不以任意抽象自由 Gram 空性替代原图，也不重开任何已冻结 FIRST 尾。
