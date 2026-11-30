# R1589　原全 Euler 核的 Jacobi Bézout 式、双标记矩及唯一偏置插值

2026-11-30，会话 Astra-serre-24b8836b-20261126，o1_theta_resume / root。全文纸证。

设 $p=6k-1\equiv11\bmod12,\ p>37,\ a=2k,\ N=k-1,\ m=3k-1$。记 $X=1-B,\ Z=BX,\ \theta=B\partial_B$，$P$ 为原首一 Jacobi，$P_0=P(0)=-A_1$。以下 $A(B)=XP(B),\ G(B)=-2(2B-1)P+6ZP'$；$H=X^a P/P_0,\ c_s=(s+1/2)^2[B^s]H$。R1570 已付原仿射列、其节点余式和两个自由槽。本篇给**全系数窗**的固定对称 Bézout 核、其在 $X=0$ 的单位三角基，并将指定输出与真实低偏置同写成一组普通插值多项式。原 P2 仍只是一条加权式。一般 $p$ 的不相容尚待证明。

## 一、从第一槽到末槽的有限核

对 $0\le s\le m-1$ 置 $E_{s+a+1}(z)=\sum_{j=0}^N P_jz^j/(s+a+1+j)$（$P_j=[B^j]P$）。分母最大 $p-1$。定义
$$ K(B,z)=\sum_{s=0}^{m-1} c_s E_{s+a+1}(z) B^s .$$
$s=m$ 处 $c_m=0$；若补入 $s=m,j=N$，该分母也为零，故此处直接以所列有限多项式定义。对每个 $\deg r\le k+1$ 有
$$                    D(r)(z)=6[B^a]r(B)K(B,z)                    \tag{1}$$
由 R1570.(2) 逐列即得。全核满足
$$ \boxed{\ K(B,z)=\frac{X^{a-1}}{6P_0}
             \frac{G(B)A(z)-A(B)G(z)}{B-z}.\ }                    \tag{2}$$
商在多项式环，除去 $X^{a-1}$ 后对两变量对称、各次至多 $N$。对角 $B=z$ 直接取 $K(B,B)=X^{a-1}(G'A-A'G)/(6P_0)$；内部根 $\beta$ 处去除公共因子后为 $-A'(\beta)G(\beta)/(6P_0)$，在 $B=z=1$ 该去因子值为 $aA_1$。

现核真正的最高格。令 $\widehat P=16G+4A=96ZP'+(36-68B)P$。原 $ZP''+(1+a)(1-2B)P'=N^2P$ 给 $G'=P/6$，故
$$ \theta\widehat P-\widehat P/24=-3A/2,\qquad
 (\theta-k)^2\widehat P=P,\qquad (\theta+a+1)\widehat P'=P.$$
首式代 $G'$ 直接得。第二式由 $(\theta-k)\widehat P=-\widehat P/8-3A/2$ 再作用一次，代上列 $\widehat P$ 展开。末式由 $\widehat P'=4X P'-4P/3$ 代同一 Gauss 方程。因 $\deg\widehat P=k$（首项为 $12B^k$），这些式给
$P_j=(j-k)^2\widehat P_j,\ P_{j-1}=j(j+a)\widehat P_j$，包括 $j=0,k$ 的越界零槽、$P_{-1}=P_k=0$。同理 R1570 的 $H$ 方程给 $c_{s-1}=s(s+a)H_s,\ c_s=(s+1/2)^2 H_s$（$H_s=[B^s]H$），包括 $s=0,m$，并取 $c_{-1}=c_m=0$。

在 $(B-z)K$ 的 $B^s z^j$ 槽，$0\le s\le m,\ 0\le j\le k$，除 $(m,k)$ 外，由上述两递推所得为 $H_s\widehat P_j$ 乘
$$ \frac{s(s+a)(j-k)^2-j(j+a)(s+1/2)^2}{s+j+a}
 =-\frac23(s+1/2)(j-k)+\frac1{12}(j-k-s-1/2).$$
这是设 $S=s+1/2,\ J=j-k$ 后消去 $S+J$ 的整式因子。唯一模 $p$ 分母零格 $(m,k)$ 在实际 $(B-z)K$ 中系数为零，右侧两项亦因 $S=J=0$ 为零。故全系数相等。记 $L=(\theta+1/2)H,\ C=(\theta+1/2)^2H$，$XC=2L/3-H/12$ 由原 Gauss 式。求和恰给
$$          (B-z)K=-XC\,(\theta_z-k)\widehat P(z)-L\widehat P(z)/12.$$
用 $H=X^aP/P_0$ 和上列 $\widehat P$ 展开得
$$ XC=\frac{k^2}{4P_0}X^{a-1}\widehat P,\qquad
 L=-\frac{3k^2}{P_0}X^{a-1}(\theta-k)\widehat P .$$
代入后叉积中的 $\widehat P/24$ 相消，再用 $\widehat P=16G+4A,\ 6k^2=1/6$，得 (2)。

也可独立核 $X^{a-1}$ 的全部重数。写 $K=\int_0^1 t^a C(Bt)P(zt)dt$，按单项式积分，原 integrand 次数至多 $p-2$。对 $0\le d\le a-2$ 取 $\theta_B^d K(1,z)$，将 $(\theta+1/2)$ 先迁移一次，再迁移第二次，再迁移 $\theta^d$。相对于 $t^a dt$，前两次各给测试上的 $-(\theta_t+a+1/2)=-(\theta_t-N)$，后 $d$ 次给 $-(\theta_t+a+1)$。在 $t=1$，$H$ 含 $(1-t)^a$，边界所用导数最多 $d+1<a$；$t=0$ 含 $t^{a+1}$。第一迁移的端积所含 $(\theta+1/2)\theta^d H$ 顶部 $t^m$ 已零，后续端积中测试已含 $(\theta-N)P(zt)$，顶部 $t^N$ 已零。因此端积全次数 $\le p-1$，不把 $d(t^p)=0$ 错用为端差一。最后是 $\int_0^1 t^a(1-t)^aP(t)Q(t)dt/P_0$，$\deg Q<N$，Jacobi 的 Rodrigues 正交使它为零。此处可从 $t^a(1-t)^aP=\partial_t^N[t^{a+N}(1-t)^{a+N}]/N!$ 逐次分部；所有端积次数最多 $2a+2N=p-1$，两端真消。$d!$ 为单位，故得到所称整除。去因子后的首项为 $aP(z)$，见下节；作为双变量恒等式，公共重数恰 $a-1$。

## 二、有限三角格及两个不同的采样区间

写 $K=X^{a-1}\sum_{v=0}^N X^v J_v(z)$，并置 $S_v=[X^v]X^{2-a}C(1-X)$。有限和的 Euler 式
$(\theta_B+\theta_z+a+1)K=C(B)P(z)$ 在所有槽成立，含 $C$ 的 $m$ 槽零。代入得
$$ J_0=aP,\qquad (a-1+v)J_v=(\theta_z+2a+v-1)J_{v-1}-S_vP
 \quad(1\le v\le N).                                               \tag{3}$$
首项用 $H(1-X)=-X^a+O(X^{a+1})$，$S_0=-a(a-1)$。每个 $J_v=q_v(\theta_z)P$，其中 $q_v$ 次数 $v$、首系数 $a/(a)_v$ 为单位；分母末项不超过 $a+N-1<p$。$P_0,\ldots,P_N$ 全单位，$0,\ldots,N$ 模 $p$ 互异，故 Vandermonde 给 $J_0,\ldots,J_N$ 为基。

对任何次数 $\le k+1$ 的 $r=\sum r_i B^i$ 定义
$$
 \mu_r(v)=[B^a]r(B)X^{a-1+v}=L(v)F_r(v),\quad
 L(v)=(v+k+1)_{k-1},\quad
 F_r(v)=\sum_{i=0}^{k+1}\frac{(-1)^{a-i}r_i}{(a-i)!}
                                      (v+k)^{\underline{k+1-i}}.   \tag{4}$$
第一式对所有非负整数 $v$ 成立，也可按二项式作底域上的多项式恒等；下阶乘 $t^{\underline d}=\prod_{j=0}^{d-1}(t-j)$。由 (1) 精确有 $D(r)=6\sum_{v=0}^N \mu_r(v)J_v$。实际 $r_k,r_{k+1}$ 只贡献 $F_r$ 的一次/常数项。另一方面原 $f=[Hr]_{\le a}$ 的 P2 是 $[B^a]X^{a-1}f=0$。由 $H=X^a P(X)/A_1$ 它恰是
$$                     \sum_{j=0}^N P_j\,\mu_r(a+j)=0 .           \tag{5}$$
故 P2 使用同一多项式在另一整段的**一条**加权和。

## 三、全标记逆与真实偏置的重建

记 $\Sigma=\{\beta:A(\beta)=0\}$，含额外端 $\beta=1$。$G$ 在这些点均为单位，内部根有 $G_\beta=6\beta X_\beta P'(\beta)$，端点 $G(1)=-2A_1$。由 (2) 在 $z=\beta$ 取值，再对任何 $\deg d\le N$ 用节点拉格朗日插值，有
$$ [B^a]r X^{a-1}d(B)=
          -P_0\sum_{\beta\in\Sigma}\frac{D(r)(\beta)d(\beta)}
                                        {G(\beta)A'(\beta)} .       \tag{6}$$
实因 $K(B,\beta)=-X^{a-1}A(B)G(\beta)/(6P_0(B-\beta))$，这些正是每个 Lagrange 分子的读取。取 $d=X^v,\ 0\le v\le N$ 即给原 $\mu_r(v)$，$v=0$ 须计入 $\beta=1$。这也将 R1502 的全标记权直接接回 (4)。

给任意 $\deg D\le N$，令 $F_D^{\rm int}$ 为次数 $<k$ 的唯一插值多项式，其于 $v=0,\ldots,N$ 的值为 (6) 右侧（取 $D,d=X^v$）除以 $L(v)$。这里 $L(v)$ 的因子都在 $k+1,\ldots,3k-2$。原前缀给定 $r_0=1,\ r_1=-9/16$ 后，达到该 $D$ 的多项式 $r$ 唯一，且完整式为
$$ \boxed{\quad F_r(v)= F_D^{\rm int}(v)+
                     \frac{(v+31/144)v^{\underline k}}{a!}.\quad} \tag{7}$$
为证，从 (4) 的三角基知 $r\mapsto F_r$ 为次数 $\le k+1$ 空间上的同构。消去 $F_D^{\rm int}$ 后在 $0,\ldots,k-1$ 全零，故只剩 $v^{\underline k}$ 乘一次式。$v^{k+1}$ 系数 $1/a!$。乘以 $a!$ 后 $v^k$ 系数是 $k(k+1)/2-a r_1$，故一次式内常项 $k^2-a r_1=31/144$。取如此构造的 $r$ 确实产生 $D$，由 (3) 的基或 (6) 的非退化插值。$\ker D$ 的两个方向在上述固定信号中均已计入。

取 $D_*= \operatorname{rem}_A(G w^p/B)$，$w'=-B^aP^2/3,\ w(0)=0$。对它 (6) 的分子读取简为 $-P_0\sum_\Sigma w(\beta)^p X_\beta^v/(\beta A'(\beta))$。原全 P3 要求 $D(r)=\chi D_*,\ \chi\ne0$，故 (7) 的首项换成 $\chi F_{D_*}^{\rm int}$。要满足全部固定低段 $r_i=[B^i]H^{-3}$（$i<k$），必须且只须 (7) 的二阶前差与将这些 $r_i$ 代 (4) 所得的二阶前差相等：两个仍自由的 $r_i$ 正好是一次/常数两项，$\deg F_r<p$ 排除其它差分核。P2 另用 (5)，原各标记归一仍保。零输出时 (7) 对应 R1502 的两个低槽匹配后的齐次 Padé 输入；其 $r_2$ 与真前缀的差仍为该篇已付的 $-185/8064$。一般非零 $\chi$ 的全式没有据此排除。

**来源。** R1495 的物理 Jacobi 有限 Rodrigues 规范，R1502 的 Padé 前缀，R1565 的原余式，R1570 的逐列公式，R1575 及 R1583 的原 P2 与两尖归一；R1587 的十个 Euler 逆仅取第 32 槽。本篇为全核的有限纸证，无本地数学程序。


**root 复核。** 独核 $G'=P/6$、$\widehat P$ 的全部递推和唯一 $(m,k)$ 缺格，逐项还原 (2) 的 $1/(6P_0)$、对角极限及 $\beta=1$ 的 $aA_1$。整除重数为 $a-1$；两次 Stokes 的最高槽消失保证端积次数小于 $p$，Rodrigues 的归一亦核准。原 $L(v)$、全双采样段、谱逆及固定 $31/144$ 均来自同一个 $r$；P2 仍只是一条高段加权和，$\chi\ne0$ 的全部前缀不相容没有被维数或旧 $r_2$ 差代替。

