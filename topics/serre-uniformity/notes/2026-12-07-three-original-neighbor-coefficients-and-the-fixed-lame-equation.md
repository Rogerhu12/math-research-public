# 爱森斯坦整立方原点的三个邻点系数与固定拉梅微分方程

设 $E/\mathbf Q$ 非 CM，实际非裂正规化子二次商 $K=\mathbf Q(\zeta_3)$，$p\equiv11\bmod12$，$J=j(E)=t^3$，$t\in\mathbf Z$。对充分大的 $p$，这些条件矛盾。这里只固定这一个商二次域和这一整立方分支。记 $N=p+1,\ M=N/3$。

一、实际缺失的三个旋转

采用[实际环类角色及同一闭盘](2026-12-07-the-original-eisenstein-rotation-cube-and-the-entire-third-neighbor-disc.md)的符号。$C$ 是满的原旋转群，$|C|=N$。对每个忠实 $\lambda$，原文 (1) 支付了 $\delta\lambda^3=\chi_d|_K\,\chi$，其中 $d\in\{1,-1\}$，$\chi$ 是仅 $p$ 分歧的本原环类字符，阶 $M$。实际目标是 $A_0:s^2=t^3-1728$ 在原六标记的有理扭。

对固定 $r=1,3,9$ 及其相反数，$\delta\lambda^{3r}=\chi_d|_K\,\chi^r$，因 $r$ 奇。$\chi^r$ 仍在 $p$ 有导，阶 $M'=M/\gcd(M,r)$，在 $\sqrt{-3}$ 处仍取 $-1$，故两个中央号按原文 §2 均正。$3\nmid M$ 时三种阶都等于 $M$。一般情形，原文 §3 的平均分别对精确 $M'$ 的每个固定 $K$ 的系数共轭轨施行。由阶 $N$ 的范数一群到这个商的核阶从 $3$ 变成 $b=3\gcd(M,r)\le27$，若 $3\mid M'$ 则模三分两轨时至多 $3b\le81$。每个阶 $o$ 的方向原像最多 $81\varphi(o)$；小阶非标量证书变为 $|\beta|\ge(p/2)^{1/(2\cdot81)}$，小球用 $o\ge(\log p-\log2)/(81\log|\beta|)$。乘法秩的二项式界从 $9H^4$ 变 $81H^4$，全部是固定因子，$R=\mathrm{rad}(M')\mid\mathrm{rad}(M)$。原文的中间壳与大阶估计仍是 $o(1)$，每个轨的标量主项仍为 $\pi/\sqrt3$。同原文的 Shimura 代数性、Kato 与实点分解，所有精确阶 $N/\gcd(N,3r)$ 的原 Mordell–Weil 分量均消失。不能只从 $r=1$ 的一个阶自动推出其它阶。

二、三个盘函数

在任一内部超奇点取充分大未歧 Witt 环 $W$ 及一个六层细标记剩余点。用有序二标记 Legendre 参数减去相应的 Witt 提升作源、靶局参 $X,Y$。细模至有效二层的映射在内部 étale，故堆栈 $j$ 纤维也能取这些参数。两端二标记依真实 $p$ 同源输运，$p$ 奇使对偶复合在二标记上恒等。所有超奇有序二标记可在 $\mathbf F_{p^2}$ 取，Frobenius 交换源靶；改变平滑坐标、乘单位后，Katz–Mazur 局部方程（前引稿 §4）为
$$(X-Y^p)(X^p-Y)+p u(X,Y)=0,\qquad u_0=u(0,0)\in W^\times. \tag{1}$$
非堆栈实际源可写 $X=px$，$x$ 整。$J\equiv0\bmod p$ 已在前引稿 §5 排除。若 $J\equiv1728\bmod p,\ v_p(J-1728)=1$，以真六层 $s^2=J-1728$ 为参数有 $v_p(X)=1/2$。在 (1) 中常项赋值 $1$，$Y$ 项赋值 $1/2$，$Y^{p+1}$ 项为单位，其余点在两段牛顿多边形上方；后段的 $p$ 个根的正赋值 $1/(2p)$ 与实际邻点域均驯矛盾（原 $p$ 线射影域及固定六标记域次数均素于 $p$）。若 $v_p(J-1728)\ge2$，仍有 $X=px$，可用一次驯二次扩张取 $s$。若 $s$ 分歧，则固定它和唯一细标记形式抬起后的惯性像为 $C^2$，否则仍为 $C$。对奇 $r$，所消去精确阶 $l=N/\gcd(N,3r)$ 被四整除，限制到 $C^2$ 给阶 $l/2$，其两个向 $C$ 的延拓皆恰阶 $l$。故可在固定标架的各个 $C^2$ 轨上取对应投影，不需比较跨标架的 Frobenius。

取 $\pi^N=-pu_0$。所有 $N$ 个真实邻点 $Y_\alpha$ 以 $Y_\alpha/(\pi\alpha)\equiv1\bmod\pi$、$\alpha\in\mu_N$ 标记。上段的二次域在大未歧基变后嵌入 $W[\pi]$。以共同提升平移靶点，令 $\mathcal L'(Y)=\omega(Y)$，其中 $\mathcal L$ 是 $A_0$ 的真形式对数。实际秩零给 $\sum_\alpha\alpha^{-k}\mathcal L(Y_\alpha)=0$，$k=3,9,27$；整角色投影先有挠，再用对数。前引稿 §4 的积分尾估计于固定 $k<p-2$ 一样适用：$A_0$ 超奇使 $i<p^2$ 的系数整，而 $i\ge p^2$ 有 $i/N-v_p(i)>k/N$。除以 $N\pi^k$ 作 Lagrange 反演，低阶的 $1,\ldots,k$ 都是单位，$k/N\equiv k\bmod p$，故
$$
0=\frac1k[Y^{k-1}]\,\bar\omega(Y)
       \left((\bar u(0,Y)-\bar xY)/\bar u_0\right)^k. \tag{2}
$$
等价地，取正则参数 $T=1/(D-\bar x)$，$D=\bar u(0,Y)/Y$，靶积分 $\int\bar\omega(Y)dY$ 在 $T^3,T^9,T^{27}$ 的三个系数都零。$\bar u_0$ 的比例不影响消失。关键是三个槽共用同一个 $\bar x$。
