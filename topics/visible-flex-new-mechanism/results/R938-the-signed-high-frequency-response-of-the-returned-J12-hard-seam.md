# 冻结 J12 硬缝的三个真实输入误差如何传过全部高频层

取[全高频 Codazzi 层](end-layers-match-both-complete-high-frequency-cap-traces-without-losing-angular-derivatives.md)的左端，右盘、径向度量和优化得到的零迹修正均固定。实返 `47096094525/144217335150` 采用 $d=5/4$、$\lambda=5/2$、低频指标 $j\le25$、高频 $k=2j\ge52$，故左层宽恰为 $\lambda/k$。要传送的是[同一原材料角上真实出口与有限入口的三分量之差](R938-a-whole-material-Fourier-bound-for-the-true-J12-second-form-at-the-bridge.md)。

令 $y=1/k$、$s=t/(\lambda y)\in[0,1]$、$g=p'/p$、$F(s,y)=p(\lambda ys)^{-2}+y^2g'(\lambda ys)$；$p(0)=p_0$，$g(0)=g_0$。$F$ 正下界已由该轮固定桥 $|pp''-p'^2|<37$ 保证。记 $A_f(y)=\int_0^1F(s,y)f(s)\,ds$。用 $\phi=(1+4s)(1-s)^4$、$\psi=s(1-s)^4$、$\eta=s^2(1-s)^4$。三个复相位依次 $\omega_1=i,\omega_2=1,\omega_3=i$。对于左端 $\ell,m,n$ 三个单位输入，分别定义实列向量
$$
 b=\phi v+\psi w+\eta c,\quad
 v=(0,p_0^2,0),\qquad
 w=(0,0,\lambda p_0),\qquad
 c=\frac{(p_0/\lambda,-g_0yp_0^2/\lambda,0)-A_\phi v-A_\psi w}{A_\eta}.
$$
表示 $B_j=\omega_j b_j$。原关系 $D(0)=p_0\ell-g_0B(0)/(ik)$、$D'=i H_k B/k$、$D(\lambda/k)=0$ 正好给出 $\int F b=(p_0/\lambda,-g_0yp_0^2/\lambda,0)$。端点的方程 $B'=ikpn$ 给 $w$ 及其 $i$ 相位。由层内侧零值向外恢复 $D$，得到从三原标分量到三物理二形的有符号矩阵的第 $j$ 列
$$
 \begin{pmatrix}
 -i\omega_j[\lambda\int_s^1F b_j\,dz+y g b_j]/p\\
 \omega_j b_j/p^2\\
 -i\omega_j\partial_s b_j/(\lambda p)
 \end{pmatrix}.
$$
第一行也等于 $-i\omega_j[\lambda(T_j-\int_0^sF b_j\,dz)+y g b_j]/p$，其中 $T=(p_0/\lambda,-g_0yp_0^2/\lambda,0)$。两条有向计算可交取。$y=0$ 时所有系数和实部公式仍有连续极限，代表 $k\to\infty$，不把它当一个零频模式。层外三个分量都严格为零。

具体全域算法把 $[0,1/52]\times[0,1]$ 分成 $y,s$ 盒。先在每个 $y$ 带上用 $s$ 分片的 $F$ 区间乘非负基函数的**精确分片积分**，累加 $A_\phi,A_\psi,A_\eta$。对任意 $s$ 的尾积分在该片内用各基从 $s$ 到片尾的精确积分上下界，并保留各列 $v,w,c$ 的符号。整段的正向积分同理。如此得到每格每个实矩阵元素的有向包围，绝对值上端形成 $M_{ij}$。再对对应频段 $J$ 的真实左端误差 $E_{j,J}=\sum_{k/2\in\pm J}|(f_j-P_j)_{k/2}|$ 求 $\sum_J\sum_j M_{ij,J}E_{j,J}$，即可控制任意桥内位置的第 $i$ 个高频分量。也可对全区取同一个矩阵并一次乘全部高频尾，取两界较小者。结论对平移相位 $u$ 一致。计算按两个指数和中间变量的真实连续范围认证全部谐波，未假设边界误差有固定符号。训练中的有限点余量和 40 点 Gauss 求积误差另计。低模的全域补脉冲、均值条件、非线性 Gauss 及真全帽位置均未从这项高频误差传递中推出。
