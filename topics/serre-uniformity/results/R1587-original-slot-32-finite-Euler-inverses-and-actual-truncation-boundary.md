# R1587　原第 32 槽的十个有限 Euler 逆及真实截尾的 Gauss 边界

2026-11-30，会话 Astra-serre-24b8836b-20261126，o1_theta_resume / root。全文纸证。

沿用 R1570、R1575、R1583。同一 $p=6k-1\equiv11\bmod12,\ p>61,\ p\nmid7019$，置 $a=2k,\ m=3k-1,\ N=k-1,\ X=1-B,\ \theta=B\partial_B$。$P$ 为首一物理 Jacobi 多项式，$A_1=P(1)$，$H=-X^aP/A_1$，$r_\infty$ 为 R1583 的固定 Tate 首项。$H_0=1$，$\deg H=m$。本篇将**两尖已决定自由列之后**的 $f_{32}-448 f_2$ 化为一个有界一阶 Gauss 表达式和真前缀的十槽边界。以下所取系数仍可能为零。

## 一、原仿射偏置的高半切割

记 $R(t)=R_{32}(t)$ 为 R1583.(5–6) 中按 R1575 的两个尖行消元后的**指定**有理函数，既有 $R(-1/3)=R(2/3)=0$。其可能极仅 $1,\ldots,10$，各至多一阶，$10$ 是真极，且无穷远有界。因此有唯一分解
$$ tR(t)=e_1 t+e_0+\sum_{j=1}^{10}\frac{d_j}{t-j} . \tag{1}$$
所有未除的标量从 R1583.(5–6) 定出；特别 $d_{10}\ne0$。原有理函数在 $t=0$ 正则。记
$$ \mathcal T=(\theta+1/2)R(\theta+1/2)H,\qquad
 h=[H]_{\le k},\quad h_s=[B^s]H,\quad c_s=(s+1/2)^2 h_s.$$
用系数定义 (1) 的矩阵函数。对 $0\le s\le m$，$s+1/2-j$ 不为零，因为它的最小非负零点是 $m+j$，且 $m+10<p$。这样 $\mathcal T$ 在整个 $\deg\le m$ 的空间上有定义，包括 $s=m$ 的零乘项。令 $\mathscr S=(f_{32}(D(r))-448f_2(D(r)))/(6r_\infty^{3N+2})$，$r=[H^{-3}]_{<k}+u_1B^k+u_2B^{k+1}$ 取 R1575.(6) 的唯一候选。R1583.(7) 给
$$ \mathscr S=[B^a]H^{-3}\{\mathcal T-[\mathcal T]_{\le k}\}.       \tag{2}$$
确 $s=a-i$ 时 $T_i=5k-i=s+3k=s+1/2$ 于底域，故 $c_s R(T_i)/T_i=[B^s]\mathcal T$ 于 $0\le i\le N$。这些 $s$ 正好从 $k+1$ 到 $a$。$s=k,k-1$ 是已消去的两个自由列，$s+1/2=2/3,-1/3$，所以 $[\mathcal T]_{\le k}$ 实际次数至多 $k-2$。这两个零并未消去更低的前缀。

## 二、全部十个 Euler 逆均落同一有界 Gauss 格

置 $\lambda=1/2-j$，$I_\lambda=\sum_{s=0}^m h_s B^s/(s+\lambda)$，以及
$$ F_\lambda=X\theta H+(1/3-\lambda X)H .$$
原 Gauss 方程 $BXH''+(4/3-2B)H'-H/4=0$ 给 $\theta(X\theta H)=-\theta H/3+BH/4$，从而
$$ (\theta+\lambda)F_\lambda=
 \{\lambda(1/3-\lambda)+(\lambda+1/2)^2B\}H .$$
因此对 $j=1,\ldots,10$，
$$ \lambda(\lambda-1/3)I_\lambda
        =(\lambda+1/2)^2B I_{\lambda+1}-F_\lambda.                 \tag{3}$$
$j=1$ 时将右侧第一项直接取零，无需定义 $I_{1/2}$。其余 $\lambda(\lambda-1/3)$ 均为单位；可能的非零整数分子因子为 $2j-1,6j-1\le59$。为证明无共振补项，先核 (3) 右侧的次数。$F_\lambda$ 在 $B^{m+1}$ 的系数是 $(-m+\lambda)h_m$。$j=1$ 时恰为零；$j>1$ 时上项在该槽给 $(\lambda+1/2)^2h_m/(m+\lambda+1)=(-m+\lambda)h_m$，因 $m=-1/2$ 于底域。故右侧整式次数不超过 $m$。作用可逆的 $\theta+\lambda$ 便由上式得 (3)。例如 $I_{-1/2}=(-2+6B/5)H-(12/5)X\theta H$。

递用 (3) 得 $I_{1/2-j}=A_j H+X B_j\theta H$，$\deg A_j\le j,\ \deg B_j\le j-1$。系数逐步由 (3) 除以其左侧单位给出。因此 (1) 真正给出由固定有理数约化的 $A,V\in\mathbf F_p[B]$，
$$ \mathcal T=AH+V\theta H,\quad \deg A,\deg V\le10,\quad
 A=e_1/2+e_0+\sum d_jA_j,\quad V=e_1+X\sum d_jB_j.               \tag{4}$$

## 三、真实尾的边带与分部

置 $J=1-h/H$，并定义 $E=[Ah+V\theta h]_{>k}$。在 $B=0$，$J$ 的阶至少 $k+1$。$E$ 完全由 $k+1,\ldots,k+10$ 十个槽组成。具体地，
$$ [B^{k+j}]E=\sum_{d=j}^{10}(A_d+(k+j-d)V_d)\,h_{k+j-d}
 \qquad(1\le j\le10),$$
下标为负的 $h_s$ 取零。因为 (4) 是单边多项式系数，$[Ah+V\theta h]_{\le k}=[\mathcal T]_{\le k}$。分部式由此为
$$ \boxed{\ 
 \mathscr S=[B^a]\left[
 \left(A+\tfrac12(\theta-a)V\right)J H^{-2}
 +\tfrac32 V H^{-2}\theta J+E H^{-3}\right].\ }                 \tag{5}$$
确在 (2) 差中代入 $H-h=JH$，再用 $\theta H/H^3=-\theta(H^{-2})/2$ 及 $[B^a]\theta F=a[B^a]F$。这里 $\theta-a$ 只作用其后的多项式 $V$。若暂取**整个** $\mathcal T$，同样的分部给 $[B^a](A+(\theta-a)V/2)H^{-2}$。原读数是 (5)。

令 $E_{3/2}^{P}=\sum_{\ell=0}^{N}P_\ell B^\ell/(\ell+3/2)$。R1570 的同一原 Wronskian 给
$$ \theta J=-\frac{c_k}{A_1}\frac{X^{a-1}B^{k+1}}{H^2}E_{3/2}^{P}.\tag{6}$$
确 $BX(Hh'-hH')=(c_k/A_1)X^a B^{k+1}E_{3/2}^{P}$，故 $\theta J=-B(Hh'-hH')/H^2$ 给上述负号。$c_k\ne0$，$E_{3/2}^{P}$ 的分母全部为单位。在任一内部超奇根 $\beta$ 设 $K_\beta=\beta X_\beta P'(\beta)$，则同一恒等式还给出
$$ h(\beta)=\frac{c_k\beta^{k+1}}{K_\beta}E_{3/2}^{P}(\beta)
 =c_k\beta^k\left\{\frac94+\frac{3E_{1/2}^{P}(\beta)}{16K_\beta}\right\}.$$
末式用 R1570.(3) 在 $P(\beta)=0$ 的取值。这是 $J$ 的实际内点输入。欲由第 32 槽排两尖候选，仍须证明 (5) 在这些完整数据上的系数非零。

**来源。** [R1570](R1570-original-Miller-three-columns-and-single-Euler-primitive.md)，[R1575](R1575-original-two-cusp-elimination-unique-affine-candidate-and-three-terminating-moments.md)，[R1583](R1583-original-two-cusp-equivalence-complete-dyadic-law-and-slot-32.md)。全文纸证。


**root 复核。** 从 R1570 全文重核 $D(B^i)$ 的指定余式、原 Gauss 方程与相邻式。逐式核 (2) 的真实高半切割、两个自由槽的消失、(3) 最高 $B^{m+1}$ 槽的精确相消和完整可逆范围；(5) 的 $3/2$ 系数来自对 $J$ 的两次导数贡献，$E$ 保全实际十槽边带。由同一个 $W_k$ 在内部根直接回读 (6) 及末式，未将只在节点成立的式子当全局恒等。此改写没有证明原系数非零。

