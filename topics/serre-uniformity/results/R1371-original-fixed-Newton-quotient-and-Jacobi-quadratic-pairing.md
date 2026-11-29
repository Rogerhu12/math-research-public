# R1371　原指定两尾来自同一个 Newton 商，第四端是其 Jacobi 核上的确切二次型

2026-11-29。会话 **Astra-serre-24b8836b-20261126**；o1 推导，root 与 o2 全文独核。**已证明下述恒等式与等价门；尚未证明原第四端非零。** 设 $p=6N+5>37$ 是素数；全篇在 $\mathbf F_p$ 中。沿用 R1294、R1296、R1358 和 R1370 的原 Fourier 两端。取
$$
 s_*=1/4,\quad t=s_*^2=1/16,\quad x=s^2,\quad
 a=5/6=-N,\quad c=1/3,\quad b=1/6,\quad
 P_i^u(s)=(u+s)_i(u-s)_i .
$$
原偶多项式为 $G=\sum_{i=0}^N g_iM_i$、$H=\sum_{i=0}^NH_iM_i$，其中 $M_i=P_i^a/[(7/6)_i i!(2i+1)]$，$g_i=(5/6)_i/(4/3)_i$，$H_i$ 取 R1370 首式的原在零端规范。写
$$
 \partial P=\frac{P(s+1/2)-P(s-1/2)}{2s},\qquad
 A_{u,v}P=\frac{(s+u)(s+v)P(s+1/2)-(s-u)(s-v)P(s-1/2)}{2s}.
$$
分子为奇多项式，在 $s=0$ 按多项式除法取值。置 $C=A_{c,b}$、$D=A_{c,1/2}$ 和 $\lambda=-5/12$。R1358 的实际关系为
$$
 R-\lambda=DC,\quad (R-\lambda)G=0,\quad (R-\lambda)H=F=-\partial G/(12A_G),
 \qquad A_G=G(c)=\frac{(5/6)_N^2}{(4/3)_N(1/3)_N}\ne0 .
$$
原尺度是 $\xi=vu_*a_0 4^N(2N+1)/(\alpha g_N)$、$\eta=-6vu_*a_0\kappa 4^N g_N(2N+1)/(\alpha\delta^2)$，均为单位。恒有 $e=\xi G(s_*)$；在 $e=0$ 时 $K_4=\eta H(s_*)$。

## 1. 原 Darboux 逆像的全变量 Newton 截取

对 $i\ge1$，由 $a=c+1/2$ 得 $P_i^c(s\pm1/2)$ 都含有 $P_{i-1}^a(s)$。故
$$
 A_{u,v}P_i^c=(i+u+v)P_i^a
                   -i(i-1/6+u)(i-1/6+v)P_{i-1}^a .               \tag{1371.1}
$$
首项系数来自 $A_{u,v}$ 在 $x^i$ 上的对角 $i+u+v$。再于 $s=a+i-1=i-1/6$ 代入，$P_i^c(s-1/2)=0$，且 $P_i^c(s+1/2)/P_{i-1}^a(s)=-2is$。这给显示的下降项。可先在特征零核定再约化；$i=0$ 时的下降项取零。同一 $C$ 在相反的基向上按 R1358.1 满足 $CP_i^a=(i+1/2)P_i^c$、$DP_i^a=(i-N)P_i^c$，故 $C$ 在 $\deg_x\le N$ 上可逆。定义
$$
 U_i=\frac{(1/2)_i}{(7/6)_i(i!)^2},\qquad
 K_j=\frac{(j!)^2(7/6)_j}{(1/2)_{j+1}},\qquad
 p_j(s)=(C^{-1}P_j^a)(s).
$$
在 (1371.1) 取 $u=c,v=b$，即得 $CP_i^c=(i+1/2)P_i^a-i^2(i+1/6)P_{i-1}^a$。由于 $(i+1)^2(i+7/6)U_{i+1}=(i+1/2)U_i$ 且 $K_j(j+1/2)U_j=1$，逐项消去得到
$$
 \boxed{\quad p_j(s)=K_j\sum_{i=0}^j U_iP_i^c(s),\qquad
 G(s)=A_G\sum_{i=0}^N U_iP_i^c(s)\quad(0\le j\le N).\quad}       \tag{1371.2}
$$
第二式用 $CG=\gamma P_N^a$，其中 $\gamma=(N+1/2)g_N/[(7/6)_N N!(2N+1)]$（R1358.2）。故 $G=\gamma p_N$；取 $s=c$ 只留下第零项，给 $\gamma K_N=A_G$。所有分母自 $i=0$ 到 $N$ 均为单位；这里 $(1/2)_{j+1}$ 保留了最高 $j+1/2$。在 $s_*$，(1371.2) 的每个截取正是 R1370 的原终端 $p_j$，无截段之外的余项。

## 2. 一次真实除法同时给终端系数和原强迫

现在假定 $e=0$。于是
$$
 T(s)=G(s)/(x-t)=\sum_{i=0}^{N-1} t_i P_i^c(s)
$$
是次数恰 $N-1$ 的原多项式。令 $t_{-1}=t_N=0$，并置 $a_i=(c+i)^2-t$。对任意项有 $(x-t)P_i^c=a_iP_i^c-P_{i+1}^c$，故 $[P_i^c]G=a_i t_i-t_{i-1}$，包括 $i=N$ 的 $-t_{N-1}$。又 $P_{i+1}^c(s_*)=a_iP_i^c(s_*)$，将 $i=0,\ldots,j$ 的各项在指定点相加即得
$$
 p_j(s_*)=\frac{K_j P_{j+1}^c(s_*)}{A_G}t_j \qquad(0\le j<N).\tag{1371.3}
$$
这次除法同时决定 $F$：因为 $(s\pm1/2)^2-t=(s\pm1/4)(s\pm3/4)$，
$$
 F=-\frac{1}{12A_G}\mathfrak A T,\qquad
 \mathfrak A=A_{1/4,3/4}.                                         \tag{1371.4}
$$
在 $s_*$，$(\mathfrak A T)(s_*)=T(3/4)=2G(3/4)\ne0$，最后的非零由 R1296.7；这一点值本身是强迫。对于各 $i<N$，$a_i=(i+1/12)(i+7/12)$ 为单位：整数 $12i+1,12i+7$ 都小于 $2p$，且都是 $1\bmod3$，不能等于 $p$。故 $P_{j+1}^c(s_*)$ 没有内零。

对 $u=\sum_{j<N}u_jP_j^c$、$v=\sum_{j<N}v_jP_j^c$ 定义
$$
 \Lambda_j=\frac{K_jP_{j+1}^c(s_*)}{j-N},\qquad
 \langle u,v\rangle_\Lambda=\sum_{j=0}^{N-1}\Lambda_j u_jv_j .
$$
每个权非零。原 $F=\sum_{j<N}f_jP_j^c$。R1358.4 的真实端行 $K_4=\eta\sum_{j<N} f_jp_j(s_*)/(j-N)$ 连同 (1371.3)、(1371.4) 给
$$
 \boxed{\qquad
 e=0\quad\Longrightarrow\quad
 K_4=-\frac{\eta}{12A_G^2}\langle T,\mathfrak A T\rangle_\Lambda .
 \qquad}                                                         \tag{1371.5}
$$
这里 $j=N$ 从不进入此配对。R1370.7 的两段尾和因此来自同一个有固定尺度的 $T$。式 (1371.1) 还给 $\mathfrak A P_i^c=(i+1)P_i^a-i a_iP_{i-1}^a$，故 $\mathfrak A$ 保次数旗且在次数 $<N$ 可逆。

## 3. 同一配对的 Jacobi 矩阵及两个实际边界

在 $\deg_x<N$ 上取 $\mathfrak L_t u=(R-\lambda)((x-t)u)$。乘法先升至次数至多 $N$；再用 $DC$ 和 $DP_N^a=0$，其像回到次数 $<N$。设 $u_{-1}=u_N=0$。由上面的乘法式、(1371.1) 的 $C$ 行和 $DP_j^a$，其全部系数为
$$
 [P_j^c]\mathfrak L_tu=(j-N)\{(j+1/2)(a_j u_j-u_{j-1})
     -(j+1)^2(j+7/6)(a_{j+1}u_{j+1}-u_j)\}
 \quad(0\le j<N).                                                \tag{1371.6}
$$
$j=N-1$ 的第二项仍消费乘法后 $P_N^c$ 的系数 $-u_{N-1}$；最底 $j=0$ 无负次输入。两个真实边界都包含在此式。内部上下侧对角全是单位。确实 $j+1$、$j+7/6$、$j-N$、$j+3/2$ 在 $0\le j<N-1$ 均非零，$a_{j+1}$ 的非零已证。又
$$
 \frac{\Lambda_{j+1}}{\Lambda_j}
 =\frac{(j+1)^2(j+7/6)a_{j+1}(j-N)}
        {(j+3/2)(j+1-N)}.
$$
由与 (1371.6) 两条相邻行相乘可得 $\mathfrak L_t$ 对 $\langle\ ,\ \rangle_\Lambda$ 自伴。其核准确为 $\mathbf F_p T$：若 $\mathfrak L_tu=0$，则 $C((x-t)u)$ 落在 $D$ 的一维核 $\mathbf F_pP_N^a$；$C$ 可逆，故 $(x-t)u$ 是 $G$ 的倍数，而 $\mathfrak L_tT=0$ 已从 $(R-\lambda)G=0$ 得到。特别 (1371.5) 的消失等价于 $\mathfrak A T\in\operatorname{im}\mathfrak L_t$，因为自伴、核一维与配对非退化给 $\operatorname{im}\mathfrak L_t=(\mathbf F_p T)^\perp$。本篇没有证明这个指定像包含不可能；原第四端的非零性仍待证。全文为纸面证明。

原尺度和实际差分取自 [R1294](R1294-original-two-Fourier-jets-on-one-Catalan-row.md)、[R1296](R1296-original-Racah-half-step-derivative-and-forcing-at-the-marked-zero.md)、[R1358](R1358-original-Darboux-factors-and-terminal-Green-row.md) 及 [R1370](R1370-original-fixed-terminal-normalization-and-Darboux-double-tail.md)。
