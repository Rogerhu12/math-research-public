# R1450　原第四读数是三次商上双探针插值商的指定 Wronskian 平方留数

**状态：已证明的全局恒等式；指定留数非零仍待证明。**

设 $p=6k-1>37,\ N=k-1,\ m=3k-1,\ n=2k-1$，以下在原 $e=0$ 分支。R1449.9 的全部尺度固定为
$$
 K_4=s_4\operatorname{Res}_{x=0} x^{-p}W^2\,dx/y_1,\qquad
 y_1^2=1-x^6/4,\quad y_2^2=1-x^6,\quad y_1(0)=y_2(0)=1.
$$
其中 $T_1=xF_0(-x^6/4)$ 的微分为 $dx/y_1$ 到所需阶，$W=x^2R_1(x^6)$ 的微分是 $2T_1dx/y_2$ 到所需阶，均取零常数。$s_4=\frac{3\delta t\Gamma a_0}{a_D^3v^2B}(\frac{a_0b_k}{2})^2(4/27)^N$；$a_0,b_k,B$ 是 R1449 的非零二项式、边列常数。本文把这个同一标记的平方读取送到 R1367 的两个实际插值商。

## 1. 整体迹零原函数与所选无穷支

使用 R1364–1367 的固定曲线 $Y^2=X^3+4,\ Z^2=X^3+16$ 及其三次商
$$ R=Z/X,\qquad V=Y(X^3-32)/X^3,\qquad s=R^6,\quad V^2=s-108 .$$
原微分为 $\omega_1=dX/Y=2R\,dR/V,\ \omega_2=dX/Z$。记 $F=F_{2,\perp},H=H_\perp$，则 $\operatorname{Tr}F=\operatorname{Tr}H=0,\ dF=\omega_2,\ dH=F\omega_1$。前篇的 $F=XZP(X^3)/16-p_N R^p/48$ 在 $R=\infty$ 上每支极至多 $p$，$H$ 在这些支极至多 $p-1$。商上的原函数及规范为
$$ A_E(s)=\sum_{j=0}^N108^{-j}\frac{(5/6)_j}{(4/3)_j}s^j,\quad
 D_E=-R^2V A_E(s)/108,\quad dD_E=\omega_1,\quad
 \rho=-[s^N]A_E/108,\quad G_1=D_E-\rho R^p.$$
指定 $\infty_+$ 是 $\xi=1/R=0,\ V/R^3\to1$ 的一支。$D_E$ 只有最高可能的 $p$ 阶极，首项为 $\rho R^p$。由于 $\omega_1=-2\,d\xi/\sqrt{1-108\xi^6}$ 正则，其余负阶均不能出现（$1,\ldots,p-1$ 均可逆）。各 $\xi$ 次数为 $1\bmod6$，所以 $G_1$ 在该支从 $-2\xi$ 起，且 $dG_1=\omega_1$。

令
$$ W^\#=G_1 F-H,\qquad dW^\#=G_1\omega_2,\qquad\operatorname{Tr}W^\#=0 .\tag{1} $$
在 $\infty_+$ 上有三条不同的不分歧支：$X^3-R^2X^2+16=0$ 的一条大根为 $R^2(1+O(\xi^6))$，可在 $X/R^2=1$ 用简单根；另两条令 $X=\xi b$，得 $\xi^3b^3-b^2+16=0$ 的简单根 $b(0)=\pm4$。在每条上 $Z=RX,\ Y=VX^3/(X^3-32)$ 给同一原曲线。$\omega_2$ 于这些点都正则，(1) 与 $G_1=O(\xi)$ 表明 $W^\#$ 的可能极至多 $p-1$，而微分正则，故没有极。在三个标记，$X\mapsto\zeta_3 X$、$Y,Z$ 固定，保持各个支，大根的 $X/R^2$ 和小根的 $XR$ 的极限均保持。在此变换 $G_1$ 为 $\zeta_3$ 角色，$F$ 同角色、$H$ 是 $\zeta_3^2$ 角色（R1364 中 $H=X^2YZ S(X^3)$）；所以 $W^\#$ 在三点的常数均为零。由 $dW^\#=O(\xi)d\xi$，其局部阶均至少二。以上仅在 $\infty_+$ 规范，不抹去另一无穷处的 $p$ 阶差。

在大支选 $\iota^2=-1,\ \gamma^3=-16,\ b=\gamma/(4\iota)$，置
$$ X=\gamma/x^2,\quad Y=4\iota y_1/x^3,\quad Z=4\iota y_2/x^3,\quad
 \xi=bx/y_2,\quad A=-2b. $$
两条原方程逐项相符，$V/R^3\to1,\ X/R^2\to1$，$\xi=bx+O(x^7)$，故局部换元分歧指数为一。$\omega_i=A\,dx/y_i$。在相同 $x$ 参数、零常项下，微分比较给 $G_1=A T_1+O(x^p),\ W^\#=A^2W/2+O(x^p)$，因为次数 $<p$ 的无常数原函数唯一；R1449 中第一、二短级数的下一可能次数分别为 $p+2,p+3$。这些误差不能贡献 $x^{-p}$ 乘平方的简单极。又 $x^{-p}=b^p\xi^{-p} y_2^{-p}$，$y_2^{-p}=1+O(x^{6p})$。

大支上 $\xi^{2p} X^p=1+O(\xi^{6p})$，两小支上为 $O(\xi^{3p})$。因刚才在全部三支均证明了 $W^\#$ 正则，故 $\xi^{2p}\operatorname{Tr}(X^p(W^\#)^2)$ 与大支实际 $(W^\#)^2$ 模 $\xi^{3p}$ 相等。最后 $b^6=-1/16$，$p-5=6N$，所以
$$\boxed{
 K_4=-\frac{s_4(-1/16)^N}{8}\,
 \operatorname{Res}_{\infty_+} R^{-p}\operatorname{Tr}(X^p(W^\#)^2)\,\omega_1 .}\tag{2}$$
系数来自 $4b^p/A^5$；没有取平均或多除 $3$，也没有在另一无穷支换符号。

## 2. 加权平方、两份完整插值与单个 Wronskian

对三次函数域中任意迹零函数 $w$ 记 $A_w=\operatorname{Tr}(X^p w),\ C_w=\operatorname{Tr}(X^{-p}w),\ u=R^{2p}$。置 $t=X^p$，则 $t^3-u t^2+16=0$。在迹零空间的基 $t-u/3,t^{-1}$ 上，普通迹 Gram 与插入 $t$ 的 Gram 分别为
$$
 \begin{pmatrix}2u^2/3&3\\3&u/8\end{pmatrix},\qquad
 \begin{pmatrix}4V^{2p}/9&0\\0&0\end{pmatrix}.
$$
由 $\operatorname{Tr}t=u,\operatorname{Tr}t^2=u^2,\operatorname{Tr}t^3=u^3-48,\operatorname{Tr}t^{-1}=0,\operatorname{Tr}t^{-2}=u/8$ 直接得；普通 Gram 的行列式为 $(u^3-108)/12=V^{2p}/12$，函数域中非零，故两向量确为基。$w$ 在首向量的系数为 $3(u A_w-24C_w)/(2V^{2p})$。因此有函数域恒等式
$$ \operatorname{Tr}(X^p w^2)=\frac{(u A_w-24 C_w)^2}{V^{2p}} .\tag{3} $$

保持 R1367 的原探针 $\operatorname{Tr}(X^pF)=R^3M_+(s),\ \operatorname{Tr}(X^pH)=R^5V L(s),\ \operatorname{Tr}(X^{-p}F)=R M_-(s),\ \operatorname{Tr}(X^{-p}H)=R^3V L_-(s)$。用该篇确已付的 $m+1,m$ 重插值定义整多项式
$$ E_M=\frac{s^{2k}M_+-24M_-}{(s-108)^{m+1}},\qquad
 E_H=\frac{s^{2k}L-24L_-}{(s-108)^m}. $$
$(R^{2p+2}=s^{2k})$ 与 $2m+1=p$ 给
$$ u A_{W^\#}-24 C_{W^\#}
 =R G_1 V^{p+1} E_M-R^3 V^p E_H .$$
因而 (3) 的分母整除，包含 $V=0$ 的全部消极，不是逐点指定 $V^{-1}$。又 R1367.3,5 给 $\mathcal D_-(s^{2k}L-24L_-)=2(s^{2k}M_+-24M_-)$，其中 $\mathcal D_-=6s(s-108)\partial_s+6s-324$。代入并消 $(s-108)^{m+1}$ 得 $E_M=\frac32(2sE_H'+E_H)$。令
$$ P_0(R)=R^3 E_H(R^6),\qquad D_1=d/\omega_1 .$$
则 $D_1P_0=RV E_M$，真实加权迹平方降为
$$\boxed{\ \operatorname{Tr}(X^p(W^\#)^2)=(RG_1 V E_M-R^3E_H)^2=(G_1 D_1P_0-P_0)^2 .\ }\tag{4} $$
$E_M,E_H$ 的次数均至多 $2k-1$，由 $M_+,L$ 的次数 $m,m-1$ 直接读出。这里两探针以不同阶的整除后才成为 (4) 同一个函数。

最后可在原系数域去掉选支平方根。置 $P(s)=-(s-108)A_E(s)E_M(s)/108-E_H(s)$；(4) 中被平方的函数为 $R^3P-\rho R^{p+1}V E_M$。在 (2) 的微分中，交叉项为 $-4\rho R^5P(R^6)E_M(R^6)dR$，是全多项式，故在该无穷点没有简单极。另两项按 $\xi=1/R$ 是
$$ -2\xi^{p-6}P(\xi^{-6})^2\frac{d\xi}{\sqrt{1-108\xi^6}}
 -2\rho^2\xi^{-p-8}E_M(\xi^{-6})^2\sqrt{1-108\xi^6}\,d\xi.$$
第一项对 $[s^j]P^2$ 读二项式下标 $j-N$，第二项对 $[s^j]E_M^2$ 读 $k+1+j$。因 $\deg P\le m,\deg E_M\le 2k-1$，所有非负下标至多 $5k-1<p$，故两根幂准确换为 $m,m+1$。因此 (2) 的留数全等于
$$ -2\left\{[s^{4k-2}](s-108)^m P(s)^2+
 \rho^2[s^{2k-1}](s-108)^{m+1}E_M(s)^2\right\} .\tag{5} $$
(2)–(5) 是同一指定第四读数；没有从迹平方的秩一或单个分支的非零低阶值推出这个留数为单位。全文为纸面证明。
