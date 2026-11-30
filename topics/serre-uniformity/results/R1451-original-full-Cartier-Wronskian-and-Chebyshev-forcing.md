# R1451　原第四行的完整相对 Cartier 像、三极有界原函数与显式 Chebyshev 强迫

**状态：已证明的完整 Cartier 恒等式与准确有界原函数条件；共同零仍未排除。**

设 $p=6k-1>37,\ a=2k,\ n=2k-1,\ m=3k-1,\ N=k-1$，在 R1449–1450 的原 $e=0$ 分支。沿用固定三盖、$R=Z/X,\ s=R^6,\ V^2=s-108,\ \omega_1=2R\,dR/V$。令
$$h=R^3 E_H(s),\quad D_1=d/\omega_1,\quad G_1=D_E-\rho R^p,\quad
 \mathcal W=G_1D_1h-h,\quad c_* =s_4(-1/16)^N\ne0 .$$
R1450.2–4 已付 $K_4=-(c_*/8)\operatorname{Res}_{\infty_+} R^{-p}\mathcal W^2\omega_1$ 与 $\mathcal W^2=\operatorname{Tr}(X^p(W^\#)^2)$。$\infty_+$ 指 $V/R^3\to1$；三条原升支上的 $W^\#$ 都从至少二阶起。本文给出整微分的相对 Cartier，并从实际三盖解除 $E_M,E_H$ 在最后一条方程中的隐式插值。

## 1. 有理坐标、所有极与完整 Cartier

取 $x=V/R^3,\ s=108/(1-x^2)$（本篇的 $x$ 是商坐标，与 R1449 的椭圆短参数不同）。定义
$$
 A=R^{-p}G_1=-x\,s^{-N}A_E(s)/108-\rho,\quad
 B_1=R^{-2p}D_1h=x s^{-n}E_M(s),\quad
 B_2=R^{-3p}h=s^{-m}E_H(s),\quad P^\sharp=A B_1-B_2 .
$$
$(4-2p)=-6n$ 给 $B_1$ 的幂；$3-3p=-6m$ 给 $B_2$ 的幂。三者都是 $x$ 的多项式；$A+\rho,B_1$ 奇，$B_2$ 偶。R1450.5 的 $P(s)=-(s-108)A_EE_M/108-E_H$ 给
$$P^\sharp=s^{-m}\{P(s)-\rho s^k x E_M(s)\}=R^{-3p}\mathcal W,\qquad \deg P^\sharp\le2m=p-1.$$
$\deg P\le m,\ k+\deg E_M\le m$，而奇项中 $s^{-m+k}E_M=s^{-n}E_M$ 的 $x$ 次数至多 $2n$。由 $R^{p+1}=s^k$、$V=R^3x$ 得真正有理微分
$$
 R^{-p}\mathcal W^2\omega_1
 =\eta(x)
 =\frac{ds}{3s^k x}\big(P(s)-\rho s^k xE_M(s)\big)^2
 =72\,108^{2m-k}\frac{(P^\sharp)^2\,dx}{(1-x^2)^{5k}}.\tag{1}
$$
前两式是等式在商上的拉回。$x=1$ 在 $\infty_+$ 的分歧指数为 $6$，因 $x=1-54 R^{-6}+O(R^{-12})$。R1450 的大支选择已给 $\operatorname{ord}_{\infty_+}\mathcal W\ge2-p$：$\xi^{2p}\mathcal W^2$ 模 $\xi^{3p}$ 即 $O(\xi^4)$，$\xi=1/R$。故 $(x-1)^{2k}\mid P^\sharp$，因为 $3p+2-p=2p+2=12k$。于是 (1) 在 $1,-1$ 的极阶分别至多 $k,5k$。在 $\infty$，由 $\deg P^\sharp\le2m$，作为微分的极阶至多 $4m-10k+2=2k-2$。此外没有极，三处均严格小于 $p$。

$\infty$ 留数为零：在 (1) 的平方展开中，以 $dx$ 为准，两平方项的系数都是 $x$ 的偶函数，因此在无穷无 $x^{-1}$ 项；交叉项是 $-2\rho P E_M\,ds/3$，$\deg_s(P E_M)\le5k-2<p-1$，有多项式原函数。剩下的两个留数互反。记相对 Cartier 为 $\mathcal C$，取素域定义的 $x$ 与靶坐标 $x'$，再对外部系数作底域线性延拓。对 $K$ 中的外标量不取 $p$ 次根；对源的坐标 $p$ 次幂按相对 Frobenius 挪到靶坐标。于是对小于 $p$ 阶的有限极，只能保留其简单极，留数原样搬至靶。无穷点同一结论；也可逐项分式分解，最高多项式部分次数至多 $2k-4<p-1$。靶射影直线没有全纯微分，所以
$$\mathcal C(\eta)=c\left(\frac{dx'}{x'-1}-\frac{dx'}{x'+1}\right),\qquad
 c=-\frac{4K_4}{3c_*}.\tag{2}$$
确实 $\operatorname{Res}_{\infty_+}=6\operatorname{Res}_{x=1}$，再代 R1450 的 $-c_*/8$。从 $x=V/R^3$ 直接有 $2dx/(x^2-1)=-ds/(s x)=-3R\omega_1$。该恒等式在固定素域模型的 twist 上保持；$\mathcal C$ 与可分拉回交换（在分离参数 $x$ 的 $p$ 基上逐项读取即可）。再提出 $R^{-p}\mapsto R'^{-1}$，得到整个实际商曲线上的式子
$$\boxed{\quad \mathcal C(\mathcal W^2\omega_1)
       =\frac{4K_4}{c_*}\,R'^2\omega_1'.\quad}\tag{3}$$
所以在 $e=0$ 时，$K_4=0$ 等价于 (1) 有全局有理原函数。若它存在，可取在 $1,-1,\infty$ 的极阶依次至多 $k-1,5k-1,2k-3$，无其它极：逐个无留数的主部与无穷的多项式部分积分，所有分母均为单位。反向由有理原函数的微分无留数。此为具体的有界条件，尚需排除此原函数才能解决共同零。

## 2. 原三盖的 Chebyshev 强迫与无插值的完全归一

在固定源取 $y=Y/Z$，则有整函数域关系 $4y^3-3y=x$：$y^2=(X^3+4)/(X^3+16)$，故 $y(4y^2-3)=Y(X^3-32)/Z^3=V/R^3$。这个 $y$ 确在三次扩张生成原函数域，因为 $y=V/[R(3X-2R^2)]$。令
$$ \alpha=(R^2X-24/X)/V=\frac{2R}{3}y+\frac{R^4}{3V}. $$
后一式乘 $3V$ 再用 $R=Z/X$ 即得：两端扣掉 $R^4$ 后的分子形式同为 $2(X^3+4)(X^3-32)/X^4$。R1367 的两份实际探针给
$$ h=\operatorname{Tr}(\alpha^p H_\perp),\qquad D_1h=\operatorname{Tr}(\alpha^p F_{2,\perp}). $$
例如 $R^{2p}\operatorname{Tr}(X^pH_\perp)-24\operatorname{Tr}(X^{-p}H_\perp)=R^3V^pE_H$；$24^p=24$，两条源微分由 R1364 支付。由于 $dF_{2,\perp}=\omega_2=y\omega_1$，再求导便是 $D_1^2 h=\operatorname{Tr}(\alpha^p y)$。三次方程给 $\operatorname{Tr}y=0$。在几何函数域上令 $x=(u^3+u^{-3})/2$，三根依次为 $y_j=(\zeta_3^j u+\zeta_3^{-j}u^{-1})/2$。故在 $\sum_j y_j^{p+1}$ 只有 $u^{\pm(p+1)}$ 项存留，因为 $p+1$ 被三整除而 $p-1$ 不被三整除。以 $\mathsf T_a((t+t^{-1})/2)=(t^a+t^{-a})/2$ 定义第一类 Chebyshev 多项式，即得
$$ D_1^2 h=\tfrac23R^p\operatorname{Tr}(y^{p+1})= R^p\mathsf T_a(x).\tag{4} $$
此式是原可分三盖的真实迹，不需要识别另一个谱参数。

现在 $dA=R^{-p}\omega_1$ 直接换元为 $c_A(1-x^2)^N dx$，$c_A=(2/3)108^{-k}$。所以整多项式链为
$$ A'=c_A(1-x^2)^N,\qquad B_1'=\mathsf T_a A',\qquad
 B_2'=B_1 A',\qquad (P^\sharp)'=A A'\mathsf T_a .\tag{5} $$
最后一式由 $P^\sharp=A B_1-B_2$，撇在此表示 $d/dx$。$A(1)=0,\ B_1(0)=0,\ B_2(1)=P^\sharp(1)=0$；$B_1$ 为奇式，$B_2$ 在 $1$ 为零因 $m>n$。各原函数最高次数分别是 $2k-1,4k-1,p-1,p-1$，由各步右侧的次数、首项与 $p>37$ 得，所有积分分母均小于 $p$。从而 (1) 所需的多项式无需先求 Hermite 插值，可直接取
$$
 A=c_A\int_1^x(1-t^2)^Ndt,\qquad
 P^\sharp=\int_1^x A(t) A'(t)\mathsf T_a(t)\,dt .\tag{6}
$$
两积分表示有界多项式原函数之差。在 $1$ 处，$A$ 恰 $k$ 阶零，$\mathsf T_a(1)=1$，故 $P^\sharp$ 恰 $a=2k$ 阶零。在 $-1$，$A(-1)=-2\rho,\ B_2(-1)=0$，$B_1(-1)=-[s^n]E_M=-p_N/24$，此处 $p_N\ne0$ 为 R1364–1367 固定的 $P(T)$ 首系数（R1367 的 $M_+$ 最高项）。所以 $P^\sharp(-1)=\rho p_N/12\ne0$。这也分别付清 (1) 在两端的精确极阶。

最后用 $p-5k=N$，(1) 等于 $(72\,108^{2m-k}/c_A)(P^\sharp)^2\,dA/(1-x^2)^p$。将 (2) 乘回 $(1-x'^2)$ 得同一个无分母全域读数
$$\boxed{\quad \mathcal C((P^\sharp)^2\,dA)=\frac{2K_4}{81\,c_*}\,dx' .\quad}\tag{7}$$
此处 $108^{2m}=108^{p-1}=1$。其中的 $P^\sharp$ 是 (6) 的原指定多项式，不能用另一个同次数的测试替代。

还有一条线性规范可交叉核查。R1364.2 的两条低行给 $\mathcal C(H_\perp\omega_1)=\mathcal C(F_1H_\perp\omega_1)=0$，第四行给 $\mathcal C(F_1^2 H_\perp\omega_1)=16K_4\omega_2'/(3\delta^2)$。$G_1-F_1$ 是同一函数域内的 $p$ 次幂，因微分相同；低行允许在这些式中以 $G_1$ 替代 $F_1$。乘 $\alpha^p$ 并取原迹，$\operatorname{Tr}(\alpha\omega_2)=R\omega_1$：由 $\omega_2=dX/(RX)$ 得 $\operatorname{Tr}(X\omega_2)=2dR,\ \operatorname{Tr}(X^{-1}\omega_2)=0$。在 twist 上同样成立，故
$$
 \mathcal C(h\omega_1)=\mathcal C(G_1h\omega_1)=0,\qquad
 \mathcal C(G_1^2h\omega_1)=\frac{16K_4}{3\delta^2}R'\omega_1'.
$$
这三式保留同一原 $h$。若 $K_4=0$，新平方微分的全域原函数与三个线性消失均为必要条件。尚未证明该指定三极原函数不存在。全文为纸面证明。
