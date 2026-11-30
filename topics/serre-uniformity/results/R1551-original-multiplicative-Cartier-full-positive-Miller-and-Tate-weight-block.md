# R1551　原一次留数的乘法型 Cartier、完整正 Miller 行及权 $p+1$ 的 Tate 算子

2026-11-30。会话 Astra-serre-24b8836b-20261126；o1_theta_resume 推导，root 逐式核对，补 §五的整数 theta 对照。**已证明原完整 P3 的实际 Cartier/Tate 读法与全正则块；尚未证明指定系统不相容。** 全文纸证。


取 $p=6k-1\equiv11\bmod12,\ p>37,\ N=k-1,\ a=2k,\ n=a-1,\ b=2a-1,\ m=(p-1)/2,\ g_0=k/2$。记 $X=1-B,\ Z=BX$，$P$ 为 R1486 原首一 Jacobi，$P(1)=A_1=-P(0)$；$H=(2B-1)P-3ZP'$，$H'=-P/12$。本篇使用 R1549 已在同一物理常判别式框架证明的**一次**权 $K_\beta=Z_\beta P'(\beta)\in\mathbf F_p^\times$；$\beta$ 本身仍可在 $\mathbf F_{p^2}$ 的非固定轨道。令 $\mathcal L=\{0,1\}\cup\{\beta:P(\beta)=0\}$，含 $k+1$ 个几何点。

## 一、乘法型微分及其有界投影

令
$$
 \alpha=\frac{dB}{ZP},\qquad D=ZP\,\partial_B .
$$
有限极全为单极，留数 $r_0=1/P(0),\ r_1=-1/A_1,\ r_\beta=1/K_\beta$ 全在 $\mathbf F_p^\times$。无穷点是 $N$ 阶零。对 $x\in\mathcal L-\{0\}$ 取留数在 $1,\ldots,p-1$ 中的整数代表 $e_x$，定义
$$
 \mathcal G(t)=\prod_{x\ne0}(1-xt)^{e_x},\qquad t=1/B .
$$
Frobenius 保各指数，故多项式定义在底域。其对数导在 $B=0$ 的留数为 $-\sum_{x\ne0}e_x=r_0\bmod p$；在其余极按乘积逐点给 $r_x$。两者在 $\mathbf P^1$ 相差全纯微分，故
$$
 \alpha=d\log\mathcal G(t)=\frac{t^N\,dt}{(1-t)P_+(t)},\qquad P_+(t)=t^NP(1/t).
                                                                    \tag{1}
$$
$\mathcal G(0)=1$，$\mathcal G-1$ 在 $t=0$ 恰 $k$ 阶（$k<p,\ P_+(0)=1$）。其余有限分歧均在 $\mathcal G=0$，指数为各 $e_x$；无穷点为唯一极，阶 $\sum e_x\not\equiv0\bmod p$。因此这是指定全部留数的 tame 多项式映射；并非借用 R1362 的另一三点函数。

由 (1)，$D\mathcal G=\mathcal G$，且 $\mathcal G$ 不是 $p$ 次幂。故 $1,\mathcal G,\ldots,\mathcal G^{p-1}$ 是 $\mathbf F_p(B)$ 对 $p$ 次幂子域的一组基，$D$ 在该基的特征值为 $0,\ldots,p-1$，特别 $D^p=D$。对底域有理函数定义
$$
 S(F)^p=(1-D^{p-1})F,\qquad \mathcal C(F\alpha)=S(F)\alpha .        \tag{2}
$$
第一式在该基中只保第零分量；$\mathcal C$ 为绝对 Cartier，按 $\alpha=d\log\mathcal G$ 的同一分解即得第二式。若 $\deg F\le a$，$D$ 每次升次至多 $k$，因 $a+(p-1)k=pk+k<p(k+1)$，$S(F)$ 为次数至多 $k$ 的多项式。且 $S(F)(x)^p=F(x)$ 于全部 $x\in\mathcal L$，因为 $ZP$ 在节点为零。$k+1$ 个值唯一决定该有界多项式。在 $\deg F\le k$ 的块上，$S^2=1$，因所有 $x$ 在 $\mathbf F_{p^2}$；$S$ 与 $B\mapsto1-B$ 交换，因为此反射保留 $\alpha$。

另有原高 Hasse 商的短校准。$Y=(H^p-H)/(ZP^2)$ 为多项式，因两端 $H=A_1$、内部 $H(\beta)=-3K_\beta\in\mathbf F_p$ 且 $H'=-P/12$。内部的二阶 Taylor 系数给 $24Y(\beta)=1/K_\beta$，而 $24Y(0)=2/P(0)$。故与 R1512 的原 $T_Z$ 准确满足 $24Y\equiv T_Z-P/P(0)^2\bmod BP$。额外原 $B=0$ 不能删除。

## 二、完整正 Miller 值条件等价于同一裸 Cartier 列

沿 R1500 令 $W=w(1-B),\ W'=X^aP^2/3,\ W(1)=0,\ \deg W=b$；$M$ 是原 $B$ 侧多项式，次数至多 $a$、$M(1)=1$。原 P3 为 $M(x)=\chi X_x^aW(x)^p$ 于 $BP=0$，须同一 $\chi\in\mathbf F_p^\times$。$X_\beta^a\in\mathbf F_p^\times$ 来自 R1258/R1478 的三次升点。由 (2) 有双向整式判据
$$
 S(M)=\chi\,\operatorname{rem}_{ZP}(X^a W)+BP/A_1 .                 \tag{3}
$$
余式取次数至多 $k$ 的代表；$BP/A_1$ 在 $1$ 为一，在全部其余节点为零。独立的 $M=E+ZE'/a,\deg E\le n$、原低前缀和截断整除条件仍完整保留。

更直接，对 $T\in\mathbf F_p[B]$，考虑只有无穷点待读的式子
$$
 \operatorname{Res}_\infty (TM-\chi\,T^p X^aW)\alpha=T(1)/A_1 .     \tag{4}
$$
P3 蕴含 (4)：内部留数含 $K_\beta^{-1}$，对总和重标 $\beta\mapsto\beta^p$ 撤去 $W^p$ 后，测试必须变成 $T^p$；在 $0$ 原 $M(0)=\chi W(0)$，在 $1$ 留数 $-T(1)/A_1$。反过来，(4) 对 $T=1,B,\ldots,B^N$ 成立即给 P3。实因各行差是全部 $BP$ 节点的 $T(x)$ 乘同一错误值及非零留数之和，重新标记使用 $T(x^{p^2})=T(x)$；含 $0$ 的节点 Vandermonde 方阵可逆。对任何在内部节点取素域值的 $T$，(4) 右输入也可把 $T^p$ 换为 $T$，但未把一般 $T$ 的幂删除。

给出不显式分裂节点的单一有限多项式。置 $z=1-t,\ \widetilde M=t^aM(1/t),\ D_0=-t^bW(1/t),\ r=p-k$，令
$$
 J_i=[t^{r+pi}]\,z^n D_0 P_+^{p-1},\quad J(t)=\sum_{i=0}^N J_i t^i .
$$
输入次数至多 $n+b+(p-1)N=(p-1)k=r+pN$，真正末槽 $J_N=W(0)$（$n$ 奇、$[t^b]D_0=-W(0)$、$[t^N]P_+=P(0)\ne0$）。由 (1)，(4) 的全基逐行恰为
$$
 [t^{k+i}]\frac{\widetilde M}{zP_+}+
 \chi[t^i]\frac{J}{P_+}=1/A_1\qquad(0\le i\le N).                 \tag{5}
$$
左第一项是 $B^i M\alpha$ 的留数；第二项原指数为 $p-N-1+pi=r+pi$，被读取的是 $z^nD_0/P_+$。以 $P_+^p=P_+(t^p)$ 清母即得 $J/P_+$ 的全部系数，包括真实 $B=0$ 末项。因 $\widetilde M(1)=1,P_+(1)=A_1$，从 $\widetilde M/(zP_+)$ 减 $1/(A_1z)$ 后分母只余 $P_+$、分子次数至多 $a-1$。再减首 $k$ 项、除 $t^k$ 后，分子次数至多 $N$。故 (5) 头 $k$ 项等价于整个有理序列，亦即
$$
 \widetilde M=P_+/A_1+zP_+ I-\chi zt^k J,\qquad \deg I<k .         \tag{6}
$$
所有符号为原相对标记的同一 $\chi$，没有先假 $W(0)$、$J_N$ 或任一弱行非零。

## 三、Tate 微分及完整权 $p+1$ 块

在 R1484 的实际节点族上，用 $q$ 表示 Tate 参数，$Q^2=q$；这与 R1486 的 Jacobi 多项式符号无关。选 $c_\infty^2=-6912=-3\cdot48^2$、$t=c_\infty Q+O(Q^2)$，则
$$
 j=\frac{-6912z}{t^2}=6912BX,\qquad
 B(Q)=\tfrac12+\frac{E_6(q)}{c_\infty\Delta(q)^{1/2}},
 \qquad \Delta(q)^{1/2}=Q\prod_{n\ge1}(1-q^n)^{12}.               \tag{7}
$$
实因 $E_4^3-E_6^2=1728\Delta$，二次式及 $Q^{-1}$ 项锁定选择。由此 $B(-Q)=X(Q)$；又 $p\equiv2\bmod3$ 给 $c_\infty^p=-c_\infty$，所以只对系数施 Frobenius 也把 $B$ 送成 $X$。

记 $F_\omega(0)=1$ 为 R1484.10 的同一节点周期。由 $\omega=d\xi/(2Y)$ 的首留数 $1/(2\sqrt3)$，换 Tate 规范时有
$$ E_4=z F_\omega^4,\qquad E_6=\tfrac12 z(1+z)F_\omega^6 .
$$
第一式是原短框 $c_4=144z$ 配上微分尺度 $F_\omega/(2\sqrt3)$ 的四次幂；第二式也由 $j$、判别式和常数一得。用 $\theta_q\log j=-E_6/E_4$（Ramanujan 两式或 $j=E_4^3/\Delta$）得到 $Q\,t'(Q)/t=zF_\omega^2$。模 $p$，R1484.11 的全周期给 $\bar F_\omega=f\bar F_\omega(t^p)$，$f=z^kP_+$。注意在 $t$ 的系数属于 $\mathbf F_p$，所以 $\bar F_\omega(t^p)=\bar F_\omega(t)^p$，代入 (7) 后仍是同一函数。由 (1)，
$$
 \boxed{\ \alpha=c_\infty^k\Delta(q)^{g_0}\,dQ/Q\bmod p.\ }        \tag{8}
$$
具体地其系数为 $(tzF_\omega^6)^k$，$(tzF_\omega^6)^2=-6912\Delta$ 且首槽 $c_\infty Q$。$k$ 偶使 $c_\infty^k\in\mathbf F_p^\times$、$\Delta^{g_0}$ 为真实整数次幂。

令 $U_p^{(Q)}(\sum a_iQ^i)=\sum a_{pi}Q^i$，保系数本身。对任何底域多项式都有
$$
 U_p^{(Q)}\{\Delta^{g_0}F(B(Q))\}
       =\Delta^{g_0}S(F)(1-B(Q)).                                   \tag{9}
$$
由 (8) 和绝对 Cartier 的绝对 $p$ 次根规则，左边系数先取 $1/p$ 次幂才等于 $\Delta^{g_0}S(F)(B(Q))$；再对系数施 Frobenius，用 (7)，恰得所列反射。$\deg F\le a$ 时右端为尖处正则块
$\Delta^{g_0}\mathbf F_p[B]_{\le k}$（计入 (7) 的非分裂系数框），并且 (9) 在此全块的平方为一。确切地按 $\mathcal L$ 取值时其多项式动作是 $x\mapsto1-x^p$；不动点数为 $c_1=\#\{x\in\mathcal L:x+x^p=1\}$，所以几何特征 $\pm1$ 的重数依次为 $(k+1+c_1)/2,\ (k+1-c_1)/2$。这里底域线性延拓不对外部向量的坐标再取 $p$ 次幂。$F=1$ 给整列 $U_p\Delta^{g_0}=\Delta^{g_0}\bmod p$；令 $A(q)=\eta(12\tau)^2$，由 $\Delta(q^{12})^{g_0}\equiv A(q)A(q^p)$ 也得 $U_p A(q)=A(q^p)\bmod p$。

为明确定义这个块，$B$ 是二级满层模曲线对交错三阶群的商坐标：二阶置换作用为 $S_3$，其唯一非平凡二次子域即 $j$ 线在 $1728,\infty$ 分歧的 $B(1-B)=j/6912$。也可用 (7) 的 $\Delta^{1/2}$ 符号：标准模群生成元 $\tau\mapsto\tau+1$ 与 $\tau\mapsto-1/\tau$ 在其权六因子外均给负号，正是模二置换的符号。该域只有一个宽二的尖，$B$ 为其单极坐标。权 $12g_0=p+1$ 可除以 $\Delta^{g_0}$ 化成函数，这个模形式在有限光滑处无零，在该尖恰 $2g_0=k$ 阶零；全正则块因此正是所列次数至 $k$ 的多项式。这里只断言本指数二模曲线的权 $p+1$ 算子。原 Igusa 权 $p-1$ 的 Hecke/饱和族未由此认同。

## 四、指定行的真实常数项和保留的尾

对于 $\deg F=d$，以 $F^{\rm ev}(s)$ 表示满足 $F^{\rm ev}(BX)=(F(B)+F(X))/2$ 的多项式，次数至多 $\lfloor d/2\rfloor$。由 (8) 取半和，
$$
 \operatorname{Res}_\infty F\alpha
   = c_\infty^k\,\operatorname{CT}_q
      \left\{\Delta^{g_0}\,F^{\rm ev}(j/6912)\right\}.              \tag{10}
$$
奇半无 $Q^0$ 槽；偶半的 $Q^0$ 正是 $q^0$，此处是同一个 $dQ/Q$ 的留数，不漏除二。特别可在 (3) 中直接用 (9) 读原 $M$ 的整个 $U_p^{(Q)}$ 像；亦可在 (4) 的固定权 $T=1,B^a,X^a,H$ 用 (10) 比较 $F=TM$ 和 $F=TX^aW$ 的两个真的常数项。两端都保留全部 $F^{\rm ev}$。在这些行的 $d<2p$，$\Delta^{g_0}\equiv q^{g_0}\prod(1-q^n)^2\prod(1-q^{pn})^2$ 的最后乘积所有正次都严格越过常数项：$F^{\rm ev}(j/6912)$ 的极阶 $<p$。其余 $\eta^2$ 系数与各 $j$ 幂仍完整卷积。

给出 $T=H$ 的两个具体槽。$H/(ZP)=-\partial_B\log(ZP^3)$；因此这行在内点是原无权总迹，单独一行不构成多个独立条件。置 $g=[\xi^{p-2}]c_t^m=z^kP_-$ 如 R1547。由 $H=m t^{-k}P_-$，其全等式为
$$
 m[t^a]\frac{\widetilde M g}{zf}
       +\chi m[t^p]\,z^nD_0 g/f=1.                                 \tag{11}
$$
$H(1)=A_1$ 给右侧一。$g/f=F_\eta/F_\omega$ 为全正规周期之比，原 $F_\eta=(6z\theta+1-2t)F_\omega$；同一 $F_\omega(t^p)$ 在比值里消去。还可核 $H\alpha=mE_2(q)\,dQ/Q$：由 $\Delta=-t^2 z^2 F_\omega^{12}/6912$、$\theta_q\log\Delta=E_2$ 得 $F_\omega F_\eta=E_2$，再用 $H/P=mB g/f$。因此 (11) 全体也就是 $m\,\mathrm{CT}_q E_2(M-\chi X^aW)^{\rm ev}=1$（偶部按 (10) 的同一 $j/6912$ 取值）。未把原第 $p$ 槽换成某个独立的低权 CM 系数。R1500 指定低前缀、P2 积分及截断整除仍须与 (3) 联立；原 $\chi\ne0$ 系统矛盾以及原 $e,K_4$ 的一般非同零均未付。

文内模形式标准归一与旧源相同，可核 Baker, *A supersingular congruence for modular forms*, pp.92–94；[模群和 Dedekind $\eta$ 的标准变换](https://dlmf.nist.gov/23.18)；[满二层的六个 $\lambda$ 变换](https://dlmf.nist.gov/23.18#E1)。本篇使用 R1478、R1484、R1486、R1500、R1512、R1545、R1547 与 R1549 的真实标度。全文纸证。

## 五、同一母形式的整数 theta 对照

为核实母形式整列的来源，令 $r_Q(n)=\#\{(x,y)\in\mathbf Z^2:Q(x,y)=n\}$。Huber–Liu–McLaughlin–Ye–Yuan–Zhang, *On the vanishing of the coefficients of CM eta quotients*, Lemma 2.2, (2.15)，在[作者原稿](https://www.wcupa.edu/sciences-mathematics/mathematics/jMcLaughlin/documents/Huber_Liu_McLaughlin_Ye_Yuan_Zhang_CM_eta_quotients_r2.pdf)给
$$
 A(q)=\eta(12\tau)^2=\frac12\sum_{n\ge1}\bigl(r_{x^2+36y^2}(n)-r_{4x^2+9y^2}(n)\bigr)q^n.
$$
对本范围 $p\equiv3\bmod4$，若上述任一二次型表示 $pn$，两平方模 $p$ 的惰性迫 $p\mid x,y$。若 $p\nmid n$ 则无表示；若 $p\mid n$，除两坐标以 $p$ 给该型表示 $n/p$ 的双射。因此在整数上就有 $A(pn)=A(n/p)$，非整数指标按零，故 $U_pA(q)=A(q^p)$ 是整恒等。特别 $A(ph)=0$ 对 $1\le h<p$ 精确成立。它核对 (9) 的母形式行；不使乘有原 $M,W,d_j$ 的卷积自动满足同一标量式。
