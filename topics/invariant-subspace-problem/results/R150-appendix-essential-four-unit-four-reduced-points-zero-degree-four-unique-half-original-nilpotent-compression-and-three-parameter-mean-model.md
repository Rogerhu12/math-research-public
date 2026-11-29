# R150：四邻唯一单点半权图的真 mean 压缩、两个整面排除与三参数恢复

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**状态：已证明，纯原普通身份与有限秩图；无数学程序执行。** 本文处理四个约化单位活动点、一个孤立零点、零点四邻、$m\ne0$ 的原 rank-H4 图，附加**恰一个单点半权**。原零点在本篇始终邻接半权活动点，$U_D$ 为旧单位；不与三邻 $U_D=0$ 图交换角色。

从全部四 mean 出发，得到一个真实二阶压缩算子 $\mathscr C$，其平方为零。完整原节点进一步排除 $\mathscr C=0$ 和外围量 $\varphi=0$ 两个整面。剩余秩一图上全部 mean 恰等于三个线性系数；其唯一消元头由显示普通身份支付。结果给原活动 Gram 与权的准确三参数加一尺度恢复，保全部未知边和节点，并未排除该唯一半权图。

## 1. 原范围、半权分离与符号

依据[七半权划分分离](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-reducible-center-exclusion-and-seven-half-partition-separation.md)，当前四邻、$m\ne0$ 商的中心三次只有光滑或恰一 ordinary node 的几何不可约纤维。本文取唯一单点半权图

$$
(a_1,a_2,a_3,a_D)=(b_1,b_2,b_3,\tfrac12),
\qquad b_1+b_2+b_3=\tfrac12 .
\tag{1}
$$

所有 $b_i$ 及 $b_i-1/2$ 为原条件单位。前者是活动权旧单位；后者来自任意两个不同半权条件生成单位理想。令

$$
\sigma_i=2b_i,\qquad
\sigma X=\sum_{i=1}^3\sigma_iX_i,\qquad
\tau_BX=\tfrac12\sigma X.
\tag{2}
$$

所以 $\sigma\mathbf1=1$，$\sigma_i$ 与 $1-\sigma_i$ 全为单位。它们的付款不借中心三次的经典判别式厚度。

原活动 Gram 写为

$$
G=\begin{pmatrix}G_B&r\\r^{\mathsf T}&0\end{pmatrix},
\qquad (G_B)_{ii}=0,\qquad r_i=G_{iD}.
\tag{3}
$$

所有三条 $r_i$ 与三条外围边暂可为零。四个原邻值 $U_i=K(u_i,w)$、$U_D$ 及 $m=\tau U$ 始终为单位。

全原 $E_i,N,P,C_i,H_i$ 沿用[五点字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)：

$$
D=G\operatorname{diag}(b_1,b_2,b_3,\tfrac12),\quad
d=D\mathbf1,\quad F=\tfrac12\tau d,
$$

$$
E_i=e_i-2(Dd)_i-2d_i^2+4Fd_i,\qquad
e_i=\sum_j a_jG_{ij}^2,
\tag{4}
$$

$$
N(X)=\tfrac12\tau((d-F)X^2)-(\tau X)\tau(dX)
 +F(\tau X)^2+\tfrac14\tau(XDX),
$$

$$
P(X)=\tfrac12\tau X^3-\tfrac32(\tau X)\tau X^2+(\tau X)^3,
$$

$$
P_i=P(G_i),\quad N_i=N(G_i),\quad
C_i=P_i+U_i^3,\quad H_i=N_i+mU_i^2 .
\tag{5}
$$

因此四个 $P_i,N_i$ 都是真原商单位。后面需要的只是这一已付原像，未以任意辅助 mean 或参数偏导替换 (4)。

## 2. 全四 mean 的精确块展开

定义三点算子和外围量

$$
B=G_B\operatorname{diag}(b_i),\qquad
h=B\mathbf1,\qquad
\varphi=\tfrac12\tau_Bh=\tfrac14\sigma h,\qquad
u=\tau_Br.
\tag{6}
$$

于是

$$
d_i=h_i+r_i/2,\qquad d_D=u,\qquad F=\varphi+u/2.
\tag{7}
$$

定义辅助三点多项式

$$
\mathcal E_i=e_i^B-2(Bh)_i-2h_i^2+4\varphi h_i,
\qquad e_i^B=\sum_{j=1}^3b_j(G_B)_{ij}^2.
\tag{8}
$$

$\mathcal E_i$ 不是新添的原条件，也不单独设为零。把 (7) 完整代入 (4)，$r_i^2$ 项准确抵消，得到

$$
E_D=-\sigma\bigl(r(h-2\varphi\mathbf1)\bigr),
$$

$$
E_i=\mathcal E_i-(Br)_i
       -2(h_i-\varphi)r_i+(\sigma r)h_i .
\tag{9}
$$

例如第一式来自
$\tau_Br^2-2\tau_B(rh+r^2/2)-2u^2+4(\varphi+u/2)u$。
所有 $(Dd)_i$、$d_i^2$ 项都保留。

加权 (9)，利用 $B$ 对 $\sigma$ 的自伴性，得未取商身份

$$
\mathcal Q:=\tau_B\mathcal E
=\tau_BE-\tfrac32E_D
=\operatorname{tr}(B^2)-4\tau_B(h^2)+8\varphi^2 .
\tag{10}
$$

因此 $\mathcal Q$ 有全部原 mean 的显示普通来源。

## 3. 真二维压缩与完整平方零误差

令

$$
\Pi=\mathbf1\otimes\sigma,\qquad P_0=I-\Pi,\qquad
k=h-4\varphi\mathbf1,\qquad
\mathscr C=P_0BP_0+2\varphi P_0 .
\tag{11}
$$

$\sigma k=0$；$\Pi$ 为真实秩一投影，$P_0$ 的像是自由秩二中心空间。因 $\sigma_i$ 均为单位，可用
$e_1-(\sigma_1/\sigma_3)e_3,\ e_2-(\sigma_2/\sigma_3)e_3$
作为中心的明确基，没有未知矩阵头。

普通恒等式为

$$
\mathscr C\mathbf1=0,\quad \sigma\mathscr C=0,\quad
\operatorname{tr}\mathscr C=0,
$$

$$
\boxed{\ \mathscr C^2=\frac{\mathcal Q}{2}P_0\ }.
\tag{12}
$$

确实，$\operatorname{tr}B=0$、$\sigma h=4\varphi$，故中心算子
$A=P_0BP_0$ 有 $\operatorname{tr}A=-4\varphi$。按
$\langle\mathbf1\rangle\oplus\ker\sigma$ 分块，

$$
\operatorname{tr}(B^2)=16\varphi^2+2\sigma(k^2)+\operatorname{tr}(A^2),
\qquad
4\tau_B(h^2)=32\varphi^2+2\sigma(k^2).
$$

故 $\mathcal Q=\operatorname{tr}(A^2)-8\varphi^2
=\operatorname{tr}(\mathscr C^2)$。中心维数二、迹零的 Cayley–Hamilton 正是 (12)，其在常量方向两边同为零。

另外，

$$
B=\mathscr C-2\varphi I+6\varphi\Pi
  +\mathbf1\otimes\sigma(k\,\cdot)+k\otimes\sigma,
$$

$$
\mathscr C_{ii}=2\varphi-2\sigma_i(h_i-\varphi).
\tag{13}
$$

利用 (12) 展开 $B^2$ 的对角，(8) 的完整误差为

$$
\boxed{\ 
\mathcal E_i
=2(\mathscr Ck)_i-\frac{4\varphi}{\sigma_i}\mathscr C_{ii}
  +\mathcal Q\left(\frac1{\sigma_i}-1\right).
\ }
\tag{14}
$$

所以模真四 mean，$\mathscr C^2=0$，且 $\mathscr C$ 的全部二阶子式为零；这是通过明确中心二基得到的普通结论。没有把几何上“秩至多一”直接替代方案恒等式。

## 4. 整个 $\mathscr C=0$ 面被原节点排除

现在只在附加 $\mathscr C=0$ 的精确面工作。由 (13)

$$
h_i=\varphi(1+\sigma_i^{-1}),\qquad
(G_B)_{ij}=2\varphi(\sigma_i^{-1}+\sigma_j^{-1})
=\varphi(b_i^{-1}+b_j^{-1})\quad(i\ne j).
\tag{15}
$$

这里保 $\varphi=0$；没有先反演它。式 (14) 给 $\mathcal E_i=0$，(9) 成为

$$
E_i-E_D=2\varphi(1-\sigma_i^{-1})r_i .
\tag{16}
$$

先从真正 $P_i$ 支付 $\varphi$。对任意四向量 $X$，设

$$
\bar X=\sigma(X_B),\qquad Z=X_B-\bar X\mathbf1,\qquad
j=(\bar X-X_D)/2 .
$$

由原 (5) 的三次矩直接得到

$$
P(X)=\frac14\left[3j\,\sigma(Z^2)+\sigma(Z^3)\right].
\tag{17}
$$

在第 $i\in B$ 个 Gram 行中，$X_B=\varphi W_i$，$X_D=r_i$，
其中 $W_i$ 是 (15) 除去 $\varphi$ 后的普通三行向量（对角为零）。
写 $\mu_i=\sigma W_i$、$Z_i^*=W_i-\mu_i\mathbf1$，则

$$
P_i=\varphi^2\left[
\frac38(\varphi\mu_i-r_i)\sigma((Z_i^*)^2)
+\frac{\varphi}{4}\sigma((Z_i^*)^3)\right].
\tag{18}
$$

$P_i$ 是原节点单位，所以 $\varphi$ 在该精确面中为单位。又
$1-\sigma_i^{-1}$ 由 §1 为单位，(16) 迫 $r_i=0$。
此时第 $D$ 行为零，$P_D=0$，与 $C_D=U_D^3$ 的旧单位冲突。

因此

$$
(I_{\rm phys},\ \mathscr C_{ij}\text{ 全部})=(1).
\tag{19}
$$

(15)–(18) 给整面普通来源，未只排约化零矩阵。

## 5. 对角秩图覆盖及全部非零、差值付款

在原 mean 商中，$\mathscr C$ 自伴且全部二阶子式为零，故

$$
\mathscr C_{ij}^{\,2}
=\frac{\sigma_j}{\sigma_i}\mathscr C_{ii}\mathscr C_{jj}.
\tag{20}
$$

由 (19)，全部 $\mathscr C_{ij}$ 生成单位理想。模三个对角元后，三个独立非对角元的平方为零；其理想四次即为零。因此将 (19) 的单位组合取四次即可给

$$
(\mathscr C_{11},\mathscr C_{22},\mathscr C_{33})=(1)
\tag{21}
$$

的普通来源。三个真实对角开图覆盖整个剩余商，厚度未被丢弃。

固定一图 $\mathscr C_{\ell\ell}$ 为单位，定义

$$
v_\ell=1,\qquad v_i=\frac{\mathscr C_{i\ell}}{\mathscr C_{\ell\ell}},
\qquad \beta=\frac{\mathscr C_{\ell\ell}}{\sigma_\ell}.
$$

由真实二阶子式和自伴性，

$$
\mathscr C=\beta\,v\otimes\sigma(v\,\cdot),\qquad
\sigma v=0,\qquad \sigma(v^2)=0,\qquad \beta\in A^\times.
\tag{22}
$$

这里没有取平方根。所有三个 $v_i$ 均为单位。具体若
$\{i,j,\ell\}=\{1,2,3\}$，由 (22) 消去 $v_j$ 得

$$
v_i\left[\sigma_i(1-\sigma_\ell)v_i
       +2\sigma_\ell\sigma_i\right]
=-\sigma_\ell(1-\sigma_i).
\tag{23}
$$

右侧是 §1 的旧单位；$v_\ell=1$ 另已固定。

三个差也全为单位。令 $\delta_{ij}=v_i-v_j$、$k$ 为第三指标，
同样由 (22) 得

$$
\delta_{ij}
\left[2\sigma_jv_i-\sigma_j(1-\sigma_i)\delta_{ij}\right]
=(1-\sigma_k)v_i^2 .
\tag{24}
$$

右侧已为单位。这给真实同三根 Vandermonde 的普通付款。

记普通对称式

$$
\epsilon_1=v_1+v_2+v_3,\quad
\epsilon_2=v_1v_2+v_1v_3+v_2v_3,\quad
\epsilon_3=v_1v_2v_3.
\tag{25}
$$

则 $\epsilon_3$ 为单位，且对同一首一
$p(T)=T^3-\epsilon_1T^2+\epsilon_2T-\epsilon_3$ 取 $\sigma$ 给

$$
\sigma(v^3)=\epsilon_3,\qquad
\sigma(v^4)=\epsilon_1\epsilon_3.
\tag{26}
$$

原权也由同三根普通恢复：

$$
\sigma_i(v_i-v_j)(v_i-v_k)=v_jv_k.
\tag{27}
$$

它来自 $\sigma[(v-v_j)(v-v_k)]$，仅用 (22)。反向 (27) 的 Lagrange 权自动满足 $\sigma\mathbf1=1,\sigma v=\sigma v^2=0$。
此外

$$
1-\sigma_i
=\frac{v_i(2v_i-\epsilon_1)}
       {(v_i-v_j)(v_i-v_k)}.
\tag{28}
$$

所以 $2v_i-\epsilon_1$ 是已付半权分离的准确像。未反演
$\epsilon_1$、$\epsilon_2$ 或后面的其它线性头。

## 6. 全 $\varphi=0$ 面的真 mean 单位矛盾

仍保 (22) 的整个秩图。由 (13)

$$
k_i=\varphi(\sigma_i^{-1}-3)-\frac\beta2v_i^2.
\tag{29}
$$

设 $s_j=\sigma(v^j r)$，特别 $s_0=\sigma r$。由
(14)、(26)、(29) 与完整 (9)，模原 $\mathcal Q$ 后得到

$$
\begin{aligned}
E_i-E_D={}&
2\beta v_i\left[\varphi\epsilon_1
              -\frac{\beta\epsilon_3}{2}-2\varphi v_i\right]\\
&+\left[2\varphi(1-\sigma_i^{-1})+\beta v_i^2\right]r_i
 -\beta v_i s_1 .
\end{aligned}
\tag{30}
$$

所有被略写的 $\mathcal Q$ 项都有 (10)(14) 的显示原倍；没有删未知 mean。

在附加 $\varphi=0$ 面上，(30) 简化为

$$
E_i-E_D
=\beta v_i\left[v_i r_i-s_1-\beta\epsilon_3\right].
\tag{31}
$$

各 $\beta,v_i$ 已由 §5 付为单位。按 $\sigma$ 加权除以 $\beta v_i$，

$$
\sum_i\frac{\sigma_i(E_i-E_D)}{\beta v_i}
=-\beta\epsilon_3.
\tag{32}
$$

右侧是真单位。故每个对角图的 $(I_{\rm phys},\varphi)$ 都为单位理想。
由 (21) 的普通覆盖合成，

$$
(I_{\rm phys},\varphi)=(1).
\tag{33}
$$

因此外围量 $\varphi$ 在整个唯一半权原图为单位。本文的两个新增整面排除是 (19)(33)，它们由原四 mean 和真节点共同给出，不依赖某个一般参数点的秩或数值实验。

## 7. 全四 mean 精确降到三个线性系数

现在 $\varphi,\beta,\epsilon_3$ 均为单位，令

$$
\vartheta=\frac{\beta\epsilon_3}{2\varphi}\in A^\times.
\tag{34}
$$

由 (24) 对同三根进行普通插值，唯一写

$$
r_i=\rho_0+\rho_1v_i+\rho_2v_i^2.
\tag{35}
$$

分母仅为已经付款的 Vandermonde。根据 (22)(26)，

$$
s_0=\rho_0,\qquad
s_1=\epsilon_3\rho_2,\qquad
s_2=\epsilon_3(\rho_1+\epsilon_1\rho_2).
\tag{36}
$$

另一方面，(27) 给

$$
1-\sigma_i^{-1}
=\frac{v_i^2(\epsilon_1-2v_i)}{\epsilon_3}.
$$

将其代 (30)，得到准确归一化

$$
E_i-E_D=\frac{2\varphi v_i}{\epsilon_3}\,\mathcal F(v_i),
$$

$$
\mathcal F(T)=
T(\epsilon_1+\vartheta-2T)(\rho_0+\rho_1T+\rho_2T^2)
-\vartheta[\epsilon_3\rho_2-2\varphi(\epsilon_1-\vartheta)+4\varphi T].
\tag{37}
$$

按同一个 $p(T)$ 普通短除。余式的 $T^2,T,1$ 系数依次为

$$
\begin{aligned}
L_2={}&-2\rho_0+(\vartheta-\epsilon_1)\rho_1
 +[\epsilon_1(\vartheta-\epsilon_1)+2\epsilon_2]\rho_2,\\
L_1={}&(\epsilon_1+\vartheta)\rho_0+2\epsilon_2\rho_1
 +[\epsilon_2(\epsilon_1-\vartheta)-2\epsilon_3]\rho_2
 -4\varphi\vartheta,\\
L_0={}&-\epsilon_3(2\rho_1+\epsilon_1\rho_2)
       +2\varphi\vartheta(\epsilon_1-\vartheta).
\end{aligned}
\tag{38}
$$

真 $D$ 节点 mean 则满足

$$
E_D=\varphi L_2.
\tag{39}
$$

所以在保 (22)(27)(29) 的准确 Gram 恢复图上，

$$
(E_1,E_2,E_3,E_D)=(L_2,L_1,L_0).
\tag{40}
$$

正向用 (37) 的单位因子和真实 Vandermonde；反向用普通除法
$\mathcal F=pQ+L_2T^2+L_1T+L_0$ 及 (39)。这里只对原三条边值作同一点插值，未从任意自由参数的偏导添加条件。

## 8. 唯一消元头的普通单位证书

定义

$$
\mathcal K=\vartheta^2-\epsilon_1^2+4\epsilon_2,\qquad
\mathcal D=\epsilon_1\mathcal K-8\epsilon_3.
\tag{41}
$$

不预设 $\mathcal K$ 或 $\mathcal D$ 非零。由 (38) 依次用旧
$2,\epsilon_3$ 消去 $\rho_1,\rho_0$，得到

$$
\mathcal D(\epsilon_3\rho_2+2\varphi\vartheta)
=2\varphi\vartheta^2\mathcal K
\quad\bmod(L_0,L_1,L_2).
\tag{42}
$$

这可由完整普通组合写出。记 $s=\epsilon_1,t=\vartheta,c=\epsilon_3$，则

$$
\begin{aligned}
&\mathcal D(c\rho_2+2\varphi t)-2\varphi t^2\mathcal K\\
&\qquad=4cL_1+2c(s+t)L_2
 +\mathcal K L_0 .
\end{aligned}
\tag{43}
$$

每个系数可直接由 (38) 乘回。乘 (42) 以 $\epsilon_1$，再用
$\epsilon_1\mathcal K=\mathcal D+8\epsilon_3$，得到

$$
\boxed{\ 
\mathcal D
 [\epsilon_1(\epsilon_3\rho_2+2\varphi\vartheta)-2\varphi\vartheta^2]
=16\varphi\vartheta^2\epsilon_3
\quad\bmod(L_0,L_1,L_2).
\ }
\tag{44}
$$

(43) 乘 $\epsilon_1$ 就是 (44) 的完整普通误差。右侧已为单位，所以 $\mathcal D$ 在整个条件商中为单位。尤其 $\epsilon_1=0$ 或 $\mathcal K=0$ 并未被删掉。

真唯一恢复为

$$
\rho_2=\frac{2\varphi\vartheta}{\epsilon_3}
       \left(\frac{\vartheta\mathcal K}{\mathcal D}-1\right),
$$

$$
\rho_1=\frac{\varphi\vartheta(\epsilon_1-\vartheta)}{\epsilon_3}
       -\frac{\epsilon_1\rho_2}{2},
$$

$$
\rho_0=-\frac{\varphi\vartheta(\vartheta-\epsilon_1)^2}{2\epsilon_3}
 +\left[\frac{\epsilon_1(\vartheta-\epsilon_1)}4+\epsilon_2\right]\rho_2 .
\tag{45}
$$

三式代回 (38) 准确为零；所有逆均已列来源。这个新头不是预先放进参数环的任意首项。

## 9. 原权与整个活动 Gram 的双向模型

在任一真实对角秩图中保 $v_\ell=1$。可取另外两个 $v_i$、$\vartheta$ 为三个比值参数，另有真正活动 Gram 尺度 $\varphi$。依次恢复：

1. 由 (27) 恢复三个 $\sigma_i$ 和 $b_i=\sigma_i/2$；
2. 由 (34) 恢复 $\beta=2\varphi\vartheta/\epsilon_3$；
3. 由 (29)(13) 恢复外围三条边，明确式为
   $$
   (G_B)_{ij}
   =2\varphi(\sigma_i^{-1}+\sigma_j^{-1})
     -\beta(v_i-v_j)^2\qquad(i\ne j);
   \tag{46}
   $$
4. 由 (45)(35) 恢复三条 $r_i=G_{iD}$。

反向从原四 mean、旧节点单位与对角秩图按 (6)(11)(22)(34)(35) 回到同一参数，没有选根或遗失额外零面。正向原 $B,h,\varphi,\mathscr C$ 的定义逐项匹配；(38)(45) 使全部真 mean 为零。

需保的原单位像为
$v_i,\ v_i-v_j,\ 2v_i-\epsilon_1,\ \varphi,\vartheta,\mathcal D$，
以及初始活动权、原四邻 $U_i$、$m$、真实列 rank 的全部原单位。
其中前七类的来源分别是 (23)(24)(28)(33)(34)(44)，不是额外的无证开图。

**没有**将 (46) 的任一外围边、(35) 的任一 $r_i$、$\epsilon_1$、
$\epsilon_2$ 或 $\mathcal K$ 宣布为单位。它们的所有零纤维仍在模型内。
同时仍须施加全部四个 $C_i,H_i$、原 $E_w,N(w),P_w$、
完整十一 $H$ 系数、十六最高系数和五个真实物理列条件。
这不是完整临界商的自由或有限声明。

## 10. 新增结论与后继范围

本文实际闭合的是唯一单点半权图的整 $\mathscr C=0$ 面和整
$\varphi=0$ 面；其余真 mean 获得 (35)(38)(45)(46) 的准确双向恢复。
所有证明均给原 mean 或节点的普通来源，并通过有限对角覆盖保留厚度。
没有调用任何数学程序、尝试大消元或延续已冻结目标。

两可约权族的完整排除仅把四邻 $m\ne0$ 的中心三次缩到几何不可约；
当前唯一单点半权对应恰一个 ordinary node，仍是一个真实未闭原分支。
另有唯一 $2+2$ 半权和完全光滑中心三次两类，均不因本篇而关闭。
