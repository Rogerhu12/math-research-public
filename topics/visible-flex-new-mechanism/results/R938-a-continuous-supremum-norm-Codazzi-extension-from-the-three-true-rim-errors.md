# 由三项整周最大误差直接得到全高频 Codazzi 修正的最大误差

在度量 $dt^2+p(t)^2du^2$ 的紧环上给定三个实连续边界误差。下文证得[两端高频层](end-layers-match-both-complete-high-frequency-cap-traces-without-losing-angular-derivatives.md)的定量算子界
$$
 \sup_t\|\delta h_i(t,\cdot)\|_\infty
 \ \le\ \sum_{e\in\{0,d\}}\sum_{j=1}^3 C^e_{ij}\|P_{\rm high} f_{e,j}\|_\infty ,
 \qquad h=(\ell,m,n).
$$
$P_{\rm high}$ 表示从原函数中减去有限个低模。检验不要求边界误差的一阶角导数，也不要求原 Fourier 系数绝对可和。常数只用两个实际端层上的 $p,p',p''$、端层宽度和最低频率。输出在闭环上连续，逐分布满足两条 Codazzi 方程；每一个已有的连续角导数同样满足上界。这里延拓的是完整高频端迹，均值和低频的相容、非线性 Gauss 及两个实体的共同边界仍有各自的条件。

## 正负号与端口

为明确周期，先令 $u$ 的周期为 $2\pi$，所选非零频率为 $k\in\mathbb Z$。半周期 $\pi$ 时只保留 $k=2j$，或作角变量 $2u$ 的换元。设 $|k|\ge k_0$，$y=1/|k|,\ \epsilon=\operatorname{sign}k,\ s=t/(\lambda y)$。各模式支撑在 $s\in[0,1]$，$2\lambda/k_0<d$。记 $g=p'/p$，
$$
 F_y(s)=p(\lambda ys)^{-2}+y^2g'(\lambda ys),\qquad F_0=p(0)^{-2}.
$$
假设对 $0\le y\le1/k_0,\ 0\le s\le1$ 有 $F_y\ge f_->0$。若只在整数频率知道此下界，下文余项按相应离散的 $y$ 使用即可。端物理量 $\ell_e,m_e,n_e$ 允许为任意复 Fourier 系数。$B_0=p_0^2m_e,\ w=i\epsilon\lambda p_0n_e,\ D_0=p_0\ell_e+i\epsilon y g_0 B_0$。用
$$
 \phi=(1+4s)(1-s)^4,\quad\psi=s(1-s)^4,\quad\eta=s^2(1-s)^4
$$
作 $b_y=B_0\phi+w\psi+c_y\eta$，唯一选择 $c_y$ 使 $\int_0^1F_y b_y=i\epsilon D_0/\lambda$。令 $I_y(s)=\int_s^1F_y b_y$。三个输出乘子依次是
$$
 \ell=-i\epsilon(\lambda I_y+y g b_y)/p,\qquad m=b_y/p^2,\qquad
 n=-i\epsilon (b_y)'/(\lambda p).
$$
径向导号由 $D'=iH_kB/k,\ B'=ikp n$ 给出。每一列在 $s=0$ 等于其输入基向量，在 $s=1$ 三项都为零。右端取 $d-t$ 为向内坐标并将 $m$ 的输入和输出各反号。因此两端可分别处理。

## 每个真实符号是一个固定卷积和一个平方可和余项

对任一输入列，设置 $y=0$、$p=p_0$ 得 $b_*,I_*$，将上式矩阵的对应项记为 $\Sigma_\epsilon(s)$。它们是显式分段多项式。令
$$
 \sigma(\xi)=\begin{cases}
 \Sigma_{\operatorname{sign}\xi}(|\xi|),&0<|\xi|\le1,\\
 \delta_{ij},&\xi=0,\\
 0,&|\xi|>1 .
 \end{cases}
$$
正负两侧在零的一阶导数可以不同；两个函数值都等于同一 $\delta_{ij}$。在外端的函数值也匹配，故 $\sigma\in H^1(\mathbb R)$，分布一阶导数没有原子。设 $\check\sigma(x)=(2\pi)^{-1}\int e^{ix\xi}\sigma(\xi)\,d\xi$。对任意 $a>0$，用权 $1+a^2x^2$ 的 Cauchy–Schwarz 和 Plancherel 得
$$
 \|\check\sigma\|_1^2\le\frac{\|\sigma\|_2^2+a^2\|\sigma'\|_2^2}{2a}
 \quad\Longrightarrow\quad
 \|\check\sigma\|_1\le\sqrt{\|\sigma\|_2\|\sigma'\|_2}.
$$
零列常数取零。对固定 $t>0$ 将尺度 $t/\lambda$ 的逆 Fourier 核周期化；由 $L^1$ 可积性逐项合并全实轴积分，其第 $k$ 个卷积乘子正是 $\sigma(kt/\lambda)$，在每个 $t$ 都有相同的 $L^\infty$ 算子界。半周期只改变周期化的长度。$t=0$ 是 $\delta_{ij}$ 倍恒等算子，亦被上界覆盖（也可直接取两界的较大值）。

下面给出能按每一真实 $p$ 核验的显式余项。以下各范数对 $0\le s\le1$ 取最大值；对每一列单独计算。记 $\underline p=\min p,\ G=\max |g|,\ H=\max|g'|,\ Y=1/k_0$，均只在该端的 $\lambda Y$ 上取，并记
$$
 D_F=2\lambda G/\underline p^2+YH,\qquad F_+=\underline p^{-2}+Y^2H,\qquad h_\eta=\int_0^1\eta=1/105 .
$$
由 $(p^{-j})'=-jg p^{-j}$ 得 $|p(\lambda ys)^{-j}-p_0^{-j}|\le j\lambda G y\,\underline p^{-j}$，从而 $|F_y-F_0|\le D_F y$。不需对 $g'$ 求导。利用两个完整矩约束相减，
$$
 |c_y-c_*|\le y C_c,\qquad C_c=
 \frac{|g_0B_0|/\lambda+D_F\int_0^1|b_*(s)|\,ds}{f_-h_\eta}.
$$
可取 $B_*=\|b_*\|_\infty,\ B_{*1}=\|b_*'\|_\infty,\ I_*^{\max}=\|I_*\|_\infty$，
$$
 D_b=C_c\|\eta\|_\infty,\quad D_d=C_c\|\eta'\|_\infty,\quad
 D_I=F_+C_ch_\eta+D_F\int_0^1|b_*|.
$$
这些量使 $|b_y-b_*|,\ |b_y'-b_*'|,\ |I_y-I_*|$ 分别至多为 $yD_b,yD_d,yD_I$。于是原三行减去极限符号的绝对值至多为 $y D_i$，其中一种可直接计算的选择为
$$
 \begin{aligned}
 D_\ell&=(\lambda D_I+\lambda^2G I_*^{\max}+G(B_*+Y D_b))/\underline p,\\
 D_m&=(D_b+2\lambda G B_*)/\underline p^2,\\
 D_n&=(D_d+\lambda G B_{*1})/(\lambda\underline p).
 \end{aligned}
$$
对 $s>1$ 两者均延拓为零。这些估计不把 $1/|k|$ 余项作绝对级数相加。其周期卷积核的**归一** $L^1$ 范数至多等于其归一 $L^2$ 范数，后者由 Fourier 等距至多为
$$
 D_i\left(\sum_{|k|\ge k_0,\ k\ {\rm permitted}} k^{-2}\right)^{1/2}.
$$
这里 $L^1$、$L^2$ 两范数均针对总质量一的角周期，传递算子按同一归一取卷积。固定 $t>0$ 实际只有有限支撑模；这个和的界同时覆盖趋近 $t=0$ 的所有径向位置。两类核相加即给 $C^e_{ij}$。若低模还未从源函数扣除，可用 $\|P_{\rm high}f\|_\infty\le(1+\|D_{\rm low}\|_{L^1})\|f\|_\infty$ 或直接利用已知低模。阈值固定；不能把随 $t$ 增长的 Dirichlet 截断范数代进来。

## 连续性与实际用途

先对有限三角和按前面的 $B,D$ 恒等式验证。一致有界的线性算子与连续输入的 Fejér 一致逼近给整个闭环上的一致收敛，故径向从内部趋边界时有正确的 $C^0$ 迹。作分布试验，均匀极限满足两条线性 Codazzi 方程；逐角微分与乘子交换。若两端数据光滑，则其高角导绝对可和，原 $O(|k|)$ 单径导亦支持经典 Codazzi。对有限三角和的缩放核也可直接分段对多项式求二范数；在实际材料段用 $F_y$ 的有向余项则只需要首次评价该材料。上界本身不要求把一个形分量的全周误差乘上未知的真实角导数。

这允许从新原材料领的逐角 $C^0$ 误差接到一个新的固定 $p$ 的可求和空间核，且不消耗角微分。在尚未取得足够小的入口误差或全桥 Gauss、末端实位姿以前，此推论只给 Codazzi 端层的响应。它没有把先前不合格的桥换作闭体。
