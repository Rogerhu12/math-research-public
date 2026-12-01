# 六图共转笛卡尔时空修正和完整周期法方程

2026-12-01。材料坐标仍为 $(h,x,u)$，原完整 $g(x,u)$ 含四个静态记号。对任意三个方向独立的实系数 $c_{\ell i k}\in\mathbb R^3$，在原真实父面上加
$$
Z(h,x,u)=Q_a\sum_{\ell,i,k} L_\ell(h) B_i(x) F_k(u-a)c_{\ell i k},
\qquad a=3h/2,\quad Q_a=R_z(a).
$$
$L_\ell$ 是原 Legendre 时间基，$B_i$ 是同一条闭子午线的五次周期样条，$F_k$ 遍历常数及每个频率的实正余弦。父面和目标始终在原 $u,h$ 取值。四个记号的材料邻域均允许位置改变，几何和积分仍在那里用实际原材料导数。六图的公共缝和周期径结沿用同一真弧长登记。静态共转形状已可取 $\ell=0$；新增径向、角向和时间控制均仍有真实物理作用。既有 world Cartesian 的时间多项式系数不直接当作新基的同一系数。在新的物理归档身份中写入时间相位和共转源的 SHA。

## 六个空间导和伴随

固定 $h$ 时 $Q_a$ 和角移均与 $x,u$ 无关。在 $Z$ 的各项上分别求零至两阶子午及角导，与原场的六个世界坐标导数一一相加。给定世界坐标协向量 $w$，该局部变分在每个系数上的反传为
$$L_\ell(h)B_i^{(d)}(x) F_k^{(b)}(u-a)\,Q_a^\top w.$$
同一公式作用于 Gram 两条切向量、曲率的切向和二阶项、法向接触的两个可动点及其法向变化。标记弦和允许反射的全部刚体 RMS 配准用各自两端的真实 $Q_a^\top w$ 和角相位；给每端先算其协向量，再回到同一系数空间。零相方向与原世界基一致，正时间的一般非零位置则不同。

## 原完整法方程的逐相等价

在每个真实时间点，从原 $g(x,u)$ 对当前位置切向量白化所得的两列记 $v,w$。对法方程装配器只需提供一个该相的视图，保持原原样条、全部材料角、白化系数和实际非均匀权重，角基替为 $F_k(u-a),F'_k(u-a)$，物理切向量替为 $Q_a^\top v,Q_a^\top w$。时间基保留原来的完整一行 $L(h)$。由欧氏点积不变，该视图产生的每一残差行都等于上式的真实雅可比。原装配的四块
$$
B'_i B'_j H_{vv}+B'_i B_j H_{vu}
+B_i B'_j H_{vu}^{\mathsf T}+B_i B_j H_{uu}
$$
在每相都乘 $L_\ell(h)L_{\ell'}(h)$ 并对所有真实积分点累加。时间、角、三个笛卡尔分量、跨径支集的耦合全部保留。原正则项和正定缩放只加一次。只有原周期五次样条的径支集限制带宽；前五个径块移为边界块后，原带 Cholesky 和完整 Schur 补、多右端、真实 KKT 继续适用。每个时间视图按需旋转切向量，因而不必同时复制全部相的父场。归一角控制范数的原上界仍有效，因为对每个时刻 $|Q_a z|=|z|$ 且 $u\mapsto u-a$ 遍历整周。

独有源码 `3f95_r262_corotating_spacetime.py` 的创建提交是 `79ae9cc5325b3171b88bdf6ca9389c786318681c`，独立实际对照 `3f95_r262_corotating_spacetime_fixture.py` 在 `e5d87f308226862a510f774fc1a355742b30c900`。求解入口 `3f95_r262_corotating_registered.py` 沿用原完整求解器的命令行。独立对照将每个真时的共转矢量系数用正余弦加法公式转换到原世界 Fourier 基，然后与共转实现的全部六个导数逐一比较，也独立检验实际物理 $J,J^\top$、完整法矩阵、逆和活动的材料 KKT。没有改变原 $g$ 的坐标或重新平均它。

首个真实六图运行 `46584579622/job142427230704` 重生中心带 `8c936cf30b336e234be076e76f3f8868ab0050fa6e48e125c53725c0d2f94dbb`、91 控制 `cfb067e51f012989b750f6aef87a5c5b786278b9c7b6068c85f895ab2954f1f0` 和含原静标的参考归档 `cb46d9c6c62ff7d5668030e4f18fccd23192624f8ff689dfaafa26f5ace8d7c9`。在非零物理修正张量 `0585aa8e399edcc8187a3129a253f7be41d7d4de219ca338f08727ba259e11cf` 的 39,072 个点、6 个真时上，24 个实际曲率方向的最大差分误差 $1.24\times10^{-10}$，18 个双端可动点法向泛函的差分误差 $6.74\times10^{-9}$，材料弦方向误差 $1.23\times10^{-11}$。首 run 的原参数解析已消耗夹具标志，因而该次只登记这些实际输出。后续 `4f7734796c105b48377f64a4ed7e1bb710f0feec` 先保存该请求，并要求完整独立矩阵的实际 KKT 回执出现才可继续生产。所有这些数值检查以离散实体和指定物理点为范围。

## 完整矩阵、四个物理记号和两个空间嵌入的实测

公开运行 `46585247213`、作业 `142429430966`、科学提交 `d7ffce9d3862ddd1fa0e11a2a51f5eea855d8131` 在同一 $8c/cfb$ 父和上述非零 $0585$ 张量上完成独立核算。网格有 6 个真实时间、148 个含图编号的径材料点、44 个角，合计 39,072 个点，矩阵有 756 个真实自由度。先按各个频率单独转余弦、正弦系数，再乘三维世界旋转，得到独立的世界角 Fourier 场。它在各相整个网中全部六个空间导与共转实现最大差 $1.83\times10^{-19}$；再加未改的真实母面，与独立单点入口的最大差 $3.88\times10^{-16}$。所有带符号单点协向量对真实位移的求值差至多 $3.26\times10^{-19}$。完整 $J,J^\top$ 的一次独立内积差为零，非线性度量差分与真导数差 $1.24\times10^{-11}$。全 $O(3)$ 配准和实际材料弦的导数误差分别小于 $7.10\times10^{-12}$、$5.73\times10^{-12}$。

两个独立方向上，直接装配矩阵与完整 $J^\top WJ$ 加正则后的相对差 $1.96\times10^{-15}$、$1.52\times10^{-15}$。边界块维数 315，带块维数 441，Schur 补相对不对称量 $4.11\times10^{-15}$，独立右端的全解相对残差 $2.34\times10^{-12}$。强制激活实际材料余切量以后，全 KKT 相对残差 $2.32\times10^{-12}$，原始可行与对偶可行缺额均为零，互补乘积小于 $2.07\times10^{-21}$。

按原准确有理五次二尺度关系先把 $(n_r,k,d_t)=(12,3,2)$ 嵌入 $(24,5,3)$，再嵌入 $(48,7,4)$。每一次都在全部六图、每图四个物理时重新计算母面与修正的六个空间导。两次最大差为零和 $4.24\times10^{-22}$；全部材料参数上的系数舍入位置上界分别为 $2.047\times10^{-21}$、$2.109\times10^{-21}$。额外独取同时使用新时间阶、新角谐和细分奇径基的一列，实响应分别为 $.2209456$、$.0836835$。在上平面三个和下平面一个原静标的严格非零高度邻域，于三个时刻直接比较实际改后与改前实体，每处实际非零，12 个位移大小介于 $6.5191\times10^{-7}$ 和 $6.1311\times10^{-6}$ 之间。这里的母面与基底数值均按该次原有 $\mathrm{Arc.length}$ 数值入口；对数学真弧长的连续舍入另需定向估计。完整 KKT 的数值验证不要求把随机测试右端作为一次被选中的物理步。

## Accumulating the actual phases before storing each radial block

Run [46587493744](https://github.com/Rogerhu12/math-research-public/actions/runs/46587493744), job 142436837313, compared both assemblers on the same 756-variable field and all 39,072 observations above. The workflow is `f4c2875b60dd4d7b97fd1a47d3c1e384f7bb0d8f`, science `7d782155112acfef8d8e8f922ff8077db68c569b`. Invoke `3f95_r262_corotating_complete_run.py --grouped-normal --source S --out D`. Its fixture compares the two finite matrices and solves the same active material constraint with both inverses. The separate three-level production 46584822968 uses the per-phase assembly.

At each phase $h$ and radial observation $x$, form the angular/Cartesian matrices $J_{v,h},J_{u,h}$ with the shifted angular basis, the actual Cartesian rotation, the actual marked metric and square-root point weights. For each of $vv,vu,uu$ compute $J_{i,h}^{T}J_{j,h}$. Multiply the stack of these matrices by all $T_l(h)T_m(h)$ and sum over $h$. After reordering the time, mode and Cartesian indices, combine the results with the original $R'_pR'_q,R'_pR_q,R_pR'_q,R_pR_q$. The third term uses the transpose of the entire time/angular/Cartesian mixed block. This accounts for both mixed terms, every temporal pair and every Cartesian pair. For a strict interior block $p>q$ with local block size $m$, the element $(i,j)$ goes to stored row $(p-q)m+i-j$ and column $(q-p_0)m+j$, where $p_0$ is the border size in radial blocks. Fortran strides $(1,\mathrm{ld}-1)$ give these exact entries in place.

The fixture observed 18,576 radial block writes with the original assembly and 3,096 with the grouped assembly. Timings for this single comparison were 0.514 and 0.073 seconds. The largest relative componentwise differences for the band, border and cross block were respectively $1.409\,10^{-15}$, $2.007\,10^{-15}$ and $1.371\,10^{-15}$. Independent products against the actual $J^TWJ$ gave relative errors below $7.730\,10^{-16}$ and $5.335\,10^{-16}$. For three simultaneous right-hand sides the relative solution difference was below $7.172\,10^{-12}$. On the independently differentiated opposite-chord material row, both solutions activated the same constraint, their relative direction difference was below $1.481\,10^{-11}$ and their multipliers differed by less than $2.175\,10^{-14}$. The grouped solution had full KKT residual below $2.147\,10^{-12}$ and primal violation below $5.685\,10^{-14}$. These identify matching finite operators and actual constrained solves at the stated resolution.

## A compact border for the same complete constrained problem

The new [physical comparison](https://github.com/Rogerhu12/math-research-public/actions/runs/46588652752), job 142440691512, uses workflow `639c1b083b029c3a12dea2771d6355de69ca3e10` and science `8e599da35bb7e7108706cf047a0dab5521035348`. Its actual prefix and 91 outer controls retain the `8c93` and `cfb0` hashes. Its own full physical identity is `a41fcfeda4eb0d5a3fa726bbaac01d4e04350061afe747aeebe4c5abd9edce74` and original metric archive is `1a0293a603262c2fdcca32ea27e8b4df425f59f2e5a541760c9839709241707f`. Both solvers in this comparison use precisely those inputs.

For every original observation the code collects the active radial basis functions using their actual value and first derivative. If the active set meets the periodic border, record its interior rows. Let $E$ inject these rows into all interior rows. Every interior-to-border product has the form $E C$, where $C$ retains all angular, Cartesian and temporal columns. With interior band $A$ and border $B$, form $S=B-C^TE^TA^{-1}EC$ in panels holding at most 32 right-hand sides. Only the selected rows of each temporary solution enter the product. For a right-hand side $(b,i)$ in border/interior order, solve $x_b=S^{-1}(b-C^TE^TA^{-1}i)$ followed by $x_i=A^{-1}(i-ECx_b)$. This replaces permanent storage of the full $A^{-1}EC$ with one extra band solve per application. The flag `--compact-edge` selects this algorithm.

With 12 radial blocks the 441 interior coordinates all touch the border. The second comparison therefore used 24 radial blocks, retaining the same nonzero correction by exact cardinal refinement with a certified position rounding allowance $2.047\,10^{-21}$. Its new 1,512 coefficients have SHA-256 `83b6740f106c4200e3a4c0f704ee9759e304ceddf5006520471e33291f980843`. Across 39,072 actual observations, 630 of 1,197 interior coordinates meet the border. Every omitted entry of the dense comparison matrix was exactly zero. The stored cross array occupied 1,587,600 bytes in place of 3,016,440 bytes, and the solver allocated no full interior-by-border Green matrix. The largest relative matrix differences in the band, border and selected cross rows were respectively $1.781\,10^{-15}$, $1.064\,10^{-15}$ and $6.662\,10^{-16}$. Independent $J^TWJ$ products had relative errors below $4.349\,10^{-16}$. Three simultaneous solutions differed by less than $1.881\,10^{-11}$ in relative norm. The same material constraint was active in both physical solves. Their directions differed by less than $2.531\,10^{-11}$, their multipliers by less than $8.623\,10^{-14}$, and the complete compact KKT residual was below $2.393\,10^{-12}$. This comparison measures the linear solver at the specified actual field.
