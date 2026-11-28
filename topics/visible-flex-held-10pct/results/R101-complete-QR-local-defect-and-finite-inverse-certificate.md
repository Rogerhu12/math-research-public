# R101：完整区间 QR 的局部 defect 递推、有限逆界和求解容差支付

**可信度：已证明的条件命题。** 本文给出可由完整保存的有限矩阵及 QR 记录逐块支付的后验界；没有计算当前主链的这些常数，没有读取或保活正在运行的因子，没有把已有小 backward error 当成逆界、非线性存在性或空间 Cauchy 证书。

实际代数来源是 `scripts/resume_20261128/block_qr_v2.py`，SHA `b008698a0959f472bea597c6fcd31246f3d61c1c41109212cc9256a322c1ebf8`。其 `BlockQR.__init__`、`_apply`、`_solve`、`solve` 的完整区间/端点布局和回代顺序是下述定义的依据。映射存储分支若逐字保留这些数组及代数，可使用同一定理；仅有成功状态、数组尺寸或 hash 字符串不等于已经保存并支付了这些输入。

## 1. 完整有限空间与必须保留的行

设 $m\ge2$ 个径向节点，每点有 $n\ge1$ 个状态，全部参数为 $p\in\mathbb R^k$，$k\ge0$。未知空间和方程空间均为 $\mathbb R^N$，$N=nm+k$，采用原计算坐标和原参数尺度，范数始终是完整 Euclidean 范数：

$$
x=(y_0,\ldots,y_{m-1},p),\qquad
\|x\|_2^2=\sum_{j=0}^{m-1}\|y_j\|_2^2+\|p\|_2^2.
\tag{1}
$$

给定实际保存的完整实矩阵 $J$，其区间行和端点行分别为

$$
(Jx)_j=A_jy_j+B_jy_{j+1}+C_jp\quad(0\le j<m-1),
\qquad
(Jx)_{\rm end}=E_0y_0+E_1y_{m-1}+E_pp.
\tag{2}
$$

每个区间行块有 $n$ 行，完整端点行块有 $n+k$ 行。这里要求的稀疏结构就是原构造器实际检查的结构：区间行不能有其他状态列，端点行不能有内部状态列。不是把更一般的非局部边界方程删掉来套用定理。若 $k=0$，所有参数块及其范数项直接省略。

将有限 binary64 数组中的每个数解释为其准确实数值。本文的 $J$ 因而是一个明确有限实算子；其是否等于某个实函数的准确导数，必须在使用处另外支付。若改用加权范数，须先明确两侧完整对角坐标变换并对变换后的矩阵重算下述界，不能将无权的实际 RMS 门改成另一个门。

## 2. 由保存数组定义一个固定实算子

原消元树把相邻两条区间边 $(l,h)$、$(h,r)$ 合并。每条实际记录保存

$$
(l,h,r;\ H^{\rm raw}_i,\tau_i,\pi_i,T_i),\qquad
T_i=[T_{i,L}\ T_{i,R}\ T_{i,p}]\in\mathbb R^{n\times(2n+k)}.
$$

其中 $H^{\rm raw}_i$ 是 $2n\times n$ 的 raw Householder 数组，$\tau_i$ 长 $n$，$\pi_i$ 是 $0,\ldots,n-1$ 的排列。定义

$$
R_i=\operatorname{triu}(H^{\rm raw}_i[0:n,:]),\qquad
\Pi_i e_j=e_{\pi_i(j)}.
\tag{3}
$$

因此原 `states[middle, pivot] = value` 对应 $\Pi_i^{\mathsf T}y_h=\text{value}$。不能把 raw 数组的严格下三角当作 $R_i$ 的元素。

对 $j=0,\ldots,n-1$，从 raw 第 $j$ 列取向量

$$
v_{i,j}=(\underbrace{0,\ldots,0}_{j},1,
 H^{\rm raw}_i[j+1:2n,j])^{\mathsf T},\qquad
Q_{i,j}=I-\tau_{i,j}v_{i,j}v_{i,j}^{\mathsf T},
$$

并定义准确实乘积

$$
\mathcal H_i=Q_{i,n-1}\cdots Q_{i,0}.
\tag{4}
$$

这是该组保存数组指定的转置 Householder 变换。这里不假定浮点产生的 $\tau,v$ 恰好使 $Q_{i,j}$ 正交，也不把一次 `dormqr` 的舍入输出认作准确乘积。

用全部记录构造 $\mathscr T:\mathbb R^N\to\mathbb R^N$：按原层次从底向上，把相邻两个活动区间右端堆为 $2n$ 向量，乘准确 $\mathcal H_i$，保留前 $n$ 行为此记录的 top 块，后 $n$ 行进入父边。奇数余边原样传递；原端点 $n+k$ 行全程原样保留。最后输出全部 top 块及一个由最后 $n$ 个区间行和原 $n+k$ 端点行组成的 root 块。top 块排列固定为原记录顺序。

令 $K\in\mathbb R^{(2n+k)\times(2n+k)}$ 为实际保存的 `reduced`，不以保存 LU 因子相乘替换它。定义另一个完整实算子 $\mathscr P$：记录 $i$ 的行块为

$$
(\mathscr Px)_i=R_i\Pi_i^{\mathsf T}y_h+
 T_{i,L}y_l+T_{i,R}y_r+T_{i,p}p,
\tag{5}
$$

root 行块为 $K(y_0,y_{m-1},p)^{\mathsf T}$。

实际树的每个内部节点恰消去一次，top 总数 $m-2$，故

$$
n(m-2)+(2n+k)=N.
$$

每个状态、全部参数和全部端点行都在这些完整空间内。需要核的只是实际树的连接、叶子覆盖、排列与每个内部节点唯一性，不允许省略一条小行或一个“近核”方向。

若每个 $R_i$ 与 $K$ 可逆，先解 root 再按原逆序回代得到 $\mathscr P^{-1}$。定义

$$
\boxed{\mathcal B=\mathscr P^{-1}\mathscr T.}
\tag{6}
$$

这是由保存数据定义的一个固定实线性算子。它不是“把浮点 `solve(rhs)` 当作固定线性映射”：原 `solve` 有依赖 rhs 的残差停止与迭代修正，原 `_solve` 的 Householder、三角解和 LU 解也有舍入。实际程序可以产生候选向量；本文用完整残差把候选与 (6) 定义的实问题比较。

## 3. Householder 实范数与全行变换

因为 $Q=I-\tau vv^{\mathsf T}$ 在 $v^\perp$ 上为恒等，在 $\mathbb Rv$ 上的特征值为 $1-\tau\|v\|_2^2$，所以

$$
\|Q\|_2=\max\{1,|1-\tau\|v\|_2^2|\}.
$$

取严格上界

$$
h_i\ge\prod_{j=0}^{n-1}
 \max\{1,|1-\tau_{i,j}\|v_{i,j}\|_2^2|\}
\ge\|\mathcal H_i\|_2.
\tag{7}
$$

同一层的不同记录作用于互不重叠的活动行块；旧 top、奇数余边和全部端点行是恒等块。排列不改变二范数。因此

$$
\|\mathscr T\|_2\le H_*:=
\prod_{\text{levels }\ell}\max\bigl(1,\max_{i\in\ell}h_i\bigr).
\tag{8}
$$

这里是“每层取最大再乘层数”，不是把同一层所有记录范数连乘。空层或没有记录时取 1。所有数值上界必须向外取整；“通常很接近 1”不是本式的实际支付。

## 4. 局部完整 defect：只需小块，不需 N 次单位列求解

从 $J$ 的准确区间块出发，在树上建立辅助边。每个叶子的辅助边就是 (2) 的 $A_j,B_j,C_j$，初始误差为 $\epsilon_j=0$。内部节点已经有两个辅助子边 $\widetilde E_L=(A_L,B_L,C_L)$、$\widetilde E_R=(A_R,B_R,C_R)$。按同一个局部未知顺序 $(y_l,y_h,y_r,p)$ 组成

$$
M_i=
\begin{pmatrix}
A_L&B_L&0&C_L\\
0&A_R&B_R&C_R
\end{pmatrix}\in\mathbb R^{2n\times(3n+k)}.
\tag{9}
$$

参数列只有一个共同 $p$ 块，不是两个独立的参数副本。选任意有限辅助父边 $(\widetilde A_i,\widetilde B_i,\widetilde C_i)$，并设

$$
Z_{i,t}=[T_{i,L}\ R_i\Pi_i^{\mathsf T}\ T_{i,R}\ T_{i,p}],\qquad
Z_{i,b}=[\widetilde A_i\ 0\ \widetilde B_i\ \widetilde C_i].
$$

支付以下两个局部上界：

$$
\delta_{i,t}\ge\|[\mathcal H_iM_i]_{0:n,:}-Z_{i,t}\|_2,
\qquad
\delta_{i,b}\ge\|[\mathcal H_iM_i]_{n:2n,:}-Z_{i,b}\|_2.
\tag{10}
$$

允许用 Frobenius 范数上界。必须包括全部 $3n+k$ 列：特别是经过变换后应该消掉的中间状态下半块，以及全部参数列，都不能忽略。用一次浮点乘法输出作中心、再给其舍入包络，或用向外区间运算，均可支付 (10)；普通浮点 `norm` 不能自行成为严格上界。

辅助父边可以取重新评价的准确变换下半块的某个有限中心。它不必逐字再现历史构造过程中已经释放的中间边。与实际保存 top、R、K 的差都由 (10) 和下述 root defect 支付，因此无需假定历史 `dormqr` 在另一批形状下逐位重现。

记 $\epsilon_L,\epsilon_R$ 为两个辅助子边和对应准确变换活动行之间的完整算子误差上界，递推

$$
e_i=h_i\sqrt{\epsilon_L^2+\epsilon_R^2},\qquad
z_i=e_i+\delta_{i,t},\qquad
\epsilon_i=e_i+\delta_{i,b}.
\tag{11}
$$

此处误差都定义为从**同一个完整 $x$ 空间**到相应行块的算子范数。即使两个子边共享中间节点和参数，也有

$$
\left\|\begin{pmatrix}D_L\\D_R\end{pmatrix}\right\|_2
\le\sqrt{\|D_L\|_2^2+\|D_R\|_2^2}.
$$

所以 (11) 不要求误差独立，也没有把共享参数当正交的两份。反之，未经证明不能将平方和改成两个误差的最大值。

在最后一条辅助边上组成

$$
K_{\rm aux}=\begin{pmatrix}
\widetilde A_*&\widetilde B_*&\widetilde C_*\\
E_0&E_1&E_p
\end{pmatrix},\qquad
\delta_K\ge\|K_{\rm aux}-K\|_2,
\qquad z_*:=\epsilon_*+\delta_K.
\tag{12}
$$

原端点行在第二行块完整出现。不得只核最后区间的 $n$ 行而忽略另外 $n+k$ 行。

**局部误差引理。** 对 $\mathscr D=\mathscr TJ-\mathscr P$，每个记录 top 块满足 $\|\mathscr D_i\|_2\le z_i$，完整 root 块满足 $\|\mathscr D_*\|_2\le z_*$。

**证明。** 叶边的误差为零。把两个子边的误差堆叠后乘 $\mathcal H_i$，由 (7) 得范数上界 $e_i$。准确 top 与保存 top 方程之间再加 (10) 的第一项，给 $z_i$；准确活动 bottom 与辅助父边之间再加第二项，给 $\epsilon_i$。共同局部未知 $(y_l,y_h,y_r,p)$ 是完整 $x$ 的不同坐标块，其抽取投影二范数为 1，不产生额外列重复因子。最后加 (12) 得 root 结论。奇数边原样传递不加误差。归纳完毕。

## 5. 完整回代把局部 defect 变成逆残差

支付以下小矩阵的严格范数界：

$$
\begin{aligned}
a_i&\ge\|R_i^{-1}\|_2,&
b_i&\ge\|R_i^{-1}T_{i,L}\|_2,\\
c_i&\ge\|R_i^{-1}T_{i,R}\|_2,&
d_i&\ge\|R_i^{-1}T_{i,p}\|_2.
\end{aligned}
\tag{13}
$$

设 $P_0,P_1,P_p$ 为从 $\mathbb R^{2n+k}$ 抽取两个端点与完整参数的投影，支付

$$
\beta_0\ge\|P_0K^{-1}\|_2,\quad
\beta_1\ge\|P_1K^{-1}\|_2,\quad
\beta_p\ge\|P_pK^{-1}\|_2.
\tag{14}
$$

先置 $v_0=\beta_0z_*$、$v_{m-1}=\beta_1z_*$、$v_p=\beta_pz_*$。按原回代逆序对每条 $i=(l,h,r)$ 置

$$
v_h=a_iz_i+b_iv_l+c_iv_r+d_iv_p.
\tag{15}
$$

定义

$$
\boxed{q_*:=\sqrt{\sum_{j=0}^{m-1}v_j^2+v_p^2}.}
\tag{16}
$$

则有完整有限逆残差界

$$
\boxed{\|\mathcal BJ-I_N\|_2\le q_*.}
\tag{17}
$$

**证明。** 对任意 $\|x\|_2=1$，引理给出 $\mathscr Dx$ 的每个 top 块范数至多 $z_i$，root 块范数至多 $z_*$。对 $u=\mathscr P^{-1}\mathscr Dx$，root 解的两个端点与参数分别由 (14) 支配。原回代的局部准确方程是

$$
u_h=\Pi_iR_i^{-1}\bigl((\mathscr Dx)_i-
T_{i,L}u_l-T_{i,R}u_r-T_{i,p}u_p\bigr).
$$

排列 $\Pi_i$ 的二范数为 1，故 (15) 归纳支配全部状态。最终 (1) 给 (16)。又 $u=(\mathcal BJ-I)x$，得到 (17)。全部参数只在最终平方和里计一次；同一个 $v_p$ 在不同状态的回代中多次出现，是各个输出状态对同一参数的真实依赖，不是漏项或独立性假设。

只要 $q_*<1$，$\mathcal BJ$ 可逆，因两个空间都是同维 $N$，$J$ 与 $\mathcal B$ 均可逆。这一步没有用有限矩阵维数相等来猜可逆；真正的条件是已经支付的 (17) 严格小于 1。

## 6. 不展开全逆的 $\|\mathcal B\|_2$ 上界

把一个完整变换后右端分成 $m-2$ 个 top 块和一个 root 块；其块范数向量 $s\in\mathbb R^{m-1}$ 满足 $\|s\|_2=\|z\|_2$。令非负矩阵 $A$ 由下列标量回代定义：

$$
w_0=\beta_0s_*,\quad w_{m-1}=\beta_1s_*,\quad w_p=\beta_ps_*,
\qquad
w_h=a_is_i+b_iw_l+c_iw_r+d_iw_p.
\tag{18}
$$

输出向量是全部 $m$ 个状态范数及一个参数范数；$k=0$ 时没有最后一项。由完整回代，$\|\mathscr P^{-1}\|_2\le\|A\|_2$。

$A$ 不必显式保存。将全部 $s_i,s_*$ 置为 1，执行 (18)，所得最大输出为 $R_A=\|A\|_\infty$。为求 $C_A=\|A\|_1$，给每个输出状态权重 $\omega_j=1$，参数权重 $\omega_p=1$；按**原正向消元顺序**遍历记录：

$$
\begin{aligned}
\gamma_i&=a_i\omega_h,\\
\omega_l&\leftarrow\omega_l+b_i\omega_h,\qquad
\omega_r\leftarrow\omega_r+c_i\omega_h,\qquad
\omega_p\leftarrow\omega_p+d_i\omega_h.
\end{aligned}
\tag{19}
$$

最后的 root 输入列和为

$$
\gamma_*=\beta_0\omega_0+\beta_1\omega_{m-1}+\beta_p\omega_p,
\qquad C_A=\max(\gamma_*,\max_i\gamma_i).
\tag{20}
$$

这些是把 $\sum_jw_j+w_p$ 对各输入块标量反向展开的准确系数；内部节点已消去后不再作为最终独立输出参与重复求和。由标准有限矩阵范数不等式 $\|A\|_2^2\le\|A\|_1\|A\|_\infty$ 与 (8)，得到

$$
\boxed{\|\mathcal B\|_2\le\alpha_B:=H_*\sqrt{R_AC_A},\qquad
\|J^{-1}\|_2\le\frac{\alpha_B}{1-q_*}.}
\tag{21}
$$

第二式由 $J^{-1}=(\mathcal BJ)^{-1}\mathcal B$ 及 Neumann 级数成立。所有标量递推只需线性个数的记录；它不要求求解 $N$ 个单位右端，也不储存一个稠密的 $N\times N$ 逆矩阵。

## 7. 小块常数怎样真正支付

以下是 (7)、(10)、(12)–(14) 的有限可执行责任，并非声称它们已经为当前因子运行。

1. 从实际完整 CSR 抽取 (2)，严格核稀疏布局、完整边界行、实际一次零项压缩语义和全部数据哈希。沿原树深度优先重建辅助边，只需同时保留一条树路径上的小块；原完整 CSR 和保存记录仍是输入，不生成新的物理 Jacobian。
2. 用保存 raw/tau 形成 (4) 的准确实表达式。区间计算可使用逐反射乘法或带严格舍入包络的中心计算。需要在全部 $2n\times(3n+k)$ 局部块支付 (10)，不能只检查几个随机向量、几个最大元素或最后线性 residual。
3. $R_i$ 的可逆性可从准确非零对角及三角性直接得到。一种不需要构造小逆矩阵的可行上界是：$D=\operatorname{diag}(|R_{jj}|)$，$U=|\operatorname{triu}(R,1)|$，

$$
C=(D-U)^{-1}=\sum_{r=0}^{n-1}(D^{-1}U)^rD^{-1}\ge0,
\qquad |R^{-1}|\le C.
\tag{22}
$$

准确非负三角回代给 $C\mathbf1$、$C^{\mathsf T}\mathbf1$，所以

$$
\|R^{-1}\|_2\le
\sqrt{\|C\mathbf1\|_\infty\|C^{\mathsf T}\mathbf1\|_\infty}.
$$

对任意完整块 $T$，不展开 $C$ 也可计算

$$
\|R^{-1}T\|_2\le
\sqrt{\|C(|T|\mathbf1)\|_\infty
\,\|\mathbf1^{\mathsf T}C|T|\|_\infty}.
\tag{23}
$$

右侧只用两个三角非负回代及完整 $|T|$ 的行/列求和。若此绝对值界太宽，可用一个实际有限小矩阵 $X$ 与严格缺陷界，付

$$
\|R^{-1}T\|_2\le\|X\|_2+a_i\|T-RX\|_2.
$$

这里 $X$ 的每个浮点元素是固定实数，范数及 residual 仍需向外支付，不把其生成求解器当作准确逆。

4. 对 root，取实际小矩阵 $Z$ 并验证 $\kappa\ge\|I-KZ\|_2<1$，则

$$
K^{-1}=Z(I-(I-KZ))^{-1},\qquad
\|P_jK^{-1}\|_2\le\frac{\|P_jZ\|_2}{1-\kappa}.
\tag{24}
$$

本式选择的是**右残差 $I-KZ$**。不能拿左残差 $I-ZK$ 直接套相同的各输出块公式。完整 $K$ 大小为 $2n+k$，包含全部参数与端点，不是删去困难边界行后的小矩阵。原 row/column scales 与 LU 可用来生成 $Z$，但验证针对完整实际 $K$。

5. 式 (11)、(15)、(19)–(21) 全部非负，使用准确有理数或向外区间端点即可递推。不同方案产生宽界时应如实报告“不分离 1”，不能由 backward error 小、R 对角非零或条件数经验值补出 $q_*<1$。

这些运算规模是逐记录的小矩阵运算加 $O(m)$ 标量传播。它可能仍有实际计算成本，尤其当 $n$ 很大；这里不承诺它比当前所有物理求值便宜，也不为尚未存在的 factor 副本伪造可用资源。

## 8. 实际单次浮点方向的误差界

给定完整实右端 $b$，令 $\widehat u$ 是任何来源的有限候选向量，包括原带自适应残差修正的浮点 `solve(b)`。只需严格评价完整 residual

$$
r=b-J\widehat u.
$$

若 $q_*<1$ 且 $\rho\ge\|\mathcal Br\|_2$，则

$$
\boxed{\|\widehat u-J^{-1}b\|_2\le\frac{\rho}{1-q_*}
\le\frac{\alpha_B\|r\|_2}{1-q_*}.}
\tag{25}
$$

证明是 $J(\widehat u-J^{-1}b)=-r$，左乘 $\mathcal B$ 后使用 $(\mathcal BJ)^{-1}$ 的 Neumann 界。符号不影响范数。可以直接支付 $\rho$ 得到较窄界，也可以用 (21)；两者均保留完整边界行与参数。

如实际存下的是 binary64 的 $\widehat b$，而所需实右端为 $b$，还需支付 $\|\mathcal B(b-\widehat b)\|_2$，并加入 (25) 的分子。程序记录的 normwise backward error 除以了与矩阵和答案规模有关的分母，componentwise error 又是另一种量；二者都不能直接作为 (25) 的绝对完整 residual 或绝对方向误差。

## 9. 当前点、旧弦、实导数与非线性球

假设后续真正要验证的有限实方程为 $F:\Omega\subset\mathbb R^N\to\mathbb R^N$，在球 $\overline B(x_0,r)\subset\Omega$ 上 $C^1$。实际保存 $J$ 可能是浮点形成的导数近似，也可能对应旧状态。必须另付

$$
\Delta_J\ge\|DF(x_0)-J\|_2,
\qquad
q_0:=q_*+\alpha_B\Delta_J.
\tag{26}
$$

此外给严格 $\eta\ge\|\mathcal BF(x_0)\|_2$，并在整个球内支付

$$
\|\mathcal B(DF(x)-DF(x_0))\|_2
\le L\|x-x_0\|_2.
\tag{27}
$$

若

$$
q_0+Lr<1,\qquad
\eta+q_0r+\tfrac12Lr^2\le r,
\tag{28}
$$

则 $G(x)=x-\mathcal BF(x)$ 将该闭球映入自身且是严格压缩：径向积分给映入界，导数积分给 Lipschitz 常数 $q_0+Lr$。由有限维 Banach 不动点定理，球内有唯一不动点。由 $q_*<1$ 知 $\mathcal B$ 可逆，所以不动点满足 $F(x)=0$；任意球内零点均是不动点，故零点也唯一。

这是一条完整条件命题。本文没有支付当前真实方程的 $\Delta_J,\eta,L,r$，尤其没有把有限差分参数列、有限 Gauss 求值或 native DN 响应的误差当作零。若用了旧点 chord，坐标、mesh、参数尺度、chart、mean、原 profile、全部物理参数和端口必须同源；旧点到当前点的导数差属于 (26)–(27)，不能靠“同模数”或保存了 $J$ 消掉。

R85 的完整低秩端口更新可给后续 $J$ 的结构；真正使用时仍须支付它的完整小块逆与同点导数责任。R92 的完整细网格弦运输也可给一个新有限近似逆，但它的无穷范数“单 rhs 不增”不能直接认作本文的二范数估计；须显式传递其 $S,T,U,Q$ 在相同完整二范数下的界。

## 10. 与完整同 g 精化和 C² 差的连接

此后验证器首先解决“有限求解器容差还能造成多大实际误差”。它不能单独证明谱截断尾、连续径向残差或无穷维逆界。

给一个同一完整 $g$、同一物理材料坐标与同一时间域的精化序列。设第 $j$ 个有限方程的真实零点为 $x_j^*$，实际近似为 $\widehat x_j$。若用第 9 节或其他完整验证得到 $\|x_j^*-\widehat x_j\|_2\le r_j$，并对对应的真实连续表示 $\Phi_j$ 支付球内界

$$
\|\Phi_j(x)-\Phi_j(\widehat x_j)\|_{C^2}\le K_j\|x-\widehat x_j\|_2,
$$

且 R97 与完整尾比较等实际给出

$$
\|\Phi_{j+1}(\widehat x_{j+1})-\Phi_j(\widehat x_j)\|_{C^2}\le d_j,
$$

则准确有限零点所定义的完整场满足

$$
\|\Phi_{j+1}(x_{j+1}^*)-\Phi_j(x_j^*)\|_{C^2}
\le a_j:=d_j+K_jr_j+K_{j+1}r_{j+1}.
\tag{29}
$$

因此若**所有后续级别**有可证明的可求和上界 $\sum_{j\ge j_0}a_j<\infty$，这些场是 $C^2$ Cauchy，且第 $J$ 级到极限的误差不超过 $\sum_{j\ge J}a_j$。在 $\sup_{t\in[0,1]}C^2$ 范数下同样成立；若各级在该拓扑下连续，则均匀极限也连续。

这不是从几个连续级别的小差或一个经验比例外推无穷尾。仍须完整场的连续度量误差趋零，才能借 $C^1$ 收敛得到同一 $g$ 的等距极限；有限 collocation 零点本身不足以支付全空间的度量误差。完整尾、真核心位置、mean、角图与 cut 必须都在 $\Phi_j$ 及 $K_j,d_j$ 中，不能把同计算角的系数差当作同物理角的全场差。本文不把这些更强的严格存在责任加作新的人工审批流程，README 所需真实数值精化仍按其原门继续执行。

## 11. 实际消费与来源的最小合同

未来实际运行本证书至少需要一个明确捕获的完整 CSR 及该次因子记录，和同次完整 x/y/p/pscale、h、M、节点、profile/window、chart、mean、port/native/full-H、原代码及资源代码身份。原 `_solve` 的全部记录、tau/pivot/top、reduced 和完整端点行均须可读；内存映射因子在真 owner 结束后的自动清理可能使它们不再存在，不能由日志反推已经保存。

当前主链的因子没有因本文而延长寿命，也没有被复制。将来若确有需要，可在真正同源的构造/求解安全边界显式捕获或立即消费；完整树的局部证书可只输出各项严格上界和来源 hash，科学大数组不入 Git/Release。没有这些实际输入时，本文只是一条证明完备、可执行责任明确的条件定理，不是当前主链的数值逆证书。
