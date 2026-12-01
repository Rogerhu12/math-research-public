# R1745　三条指定 CM 差的全超奇留数消去及一个真实实标量

2026-12-01，Astra-serre-24b8836b-20261126。全文纸证。取原相同素指标分支 $p=6k-1\equiv11\bmod12,\ p>37,\ N=k-1,\ h=3k,\ m=3k-1$。在固定 $d=19,43,67,163$ 的三标记曲线上，令 $s=(1+y(Q_0))/2$，其中 $[\sqrt{-3}]Q_0=P_{\!d}$，四种情形 $x(P_{\!d})=8,80,440,53360$。用已给的实际换位 $s^p=1-s$，$\operatorname{j}(s)=-(12x(P_{\!d}))^3$，以及 $p$ 处的好模型与原 $s\notin\{0,1\}$ 超奇标记。本篇计算的是原三条 $B_c$ 首次缺陷中的 Cartier 差；不从有限标量在一个测试上非零推断强 $\tau_Q$ 或原 whole 门槛。

## 1. 实际 Legendre 与 Jacobi 节点的有向三次映射

用 $u$ 为 Legendre 座标，$B=u(1-u),\ L=1-u+u^2,\ T=(u+1)(u-2)(2u-1)$，取 $\gamma^2=-3$ 及
$$
 X=\tfrac12\left(1-\frac{T}{3\gamma B}\right).
$$
由 $4L^3-27B^2=T^2$、$BT'-B'T=-2L^2$ 得
$$
 X(1-X)=L^3/(27B^2),\qquad X'=L^2/(3\gamma B^2),\qquad
 j_{\rm Leg}=256L^3/B^2=6912X(1-X).                                             \tag{1}
$$
令 $P$ 是 R1744 的首一 $N$ 次 Jacobi，$P(1)=-P(0)$，$K_\beta=\beta(1-\beta)P'(\beta)\in\mathbf F_p^\times$，且 $\beta,1-\beta$ 在 $\mathbf F_{p^2}$ 中均为非零立方（R1447、1478、1559）。标准 Legendre Hasse 多项式取常项一的 $H(u)=\sum_{j=0}^m\binom mj^2u^j$。在同一多项式环有
$$
 H=c\,L B^N P(X),\qquad c=(-3\gamma)^N.                                        \tag{2}
$$
证明。右边是次数至多 $3N+2=m$ 的多项式。$L$ 两个根给实际 $j=0$ 超奇纤维；两根分别映到 $X=1,0$。每个其余 Jacobi 标记 $\beta$ 的三张不同源点也都是超奇（同一 $j$ 且 $X'\ne0$）。R1486、1559 的原 Hasse 除子在 $X(1-X)P(X)$，所以这给出 $m$ 个不同根，无须一开始把两族微分的平凡化辨识。$u\to0$ 时 $BX\to-1/(3\gamma)$，故 $H(0)=1$ 与首一 $P$ 给出 (2) 的整剩余尺度。特别在非 $L$ 根的超奇 $\theta$ 处
$$
 \frac{H'(\theta)}{B(\theta)^N}
 =\frac{9c}{\gamma}K_{X(\theta)}\in\mathbf F_p^\times.                         \tag{3}
$$
在 $\ell_\pm=(1\pm\gamma)/2$，$B=1$，由 $L'(\ell_\pm)=\pm\gamma$ 及 $X(\ell_+)=1,\ X(\ell_-)=0$ 给 $H'(\ell_\pm)=-c\gamma P(0)\in\mathbf F_p^\times$。$N$ 为奇数，故两个尺度都在素域。

三张标签亦能保留。$v=(u-\ell_-)/(u-\ell_+)$ 满足 $v^3=-X/(1-X)$：两边在两分歧点的除子相同，在 $u=\infty$ 值均为一。$\gamma^p=-\gamma$ 给
$$
 X_\gamma(u^p)=1-X_\gamma(u)^p,\qquad
 v_\gamma(u^p)=v_\gamma(u)\big((1-X)/X\big)^{2k}.                              \tag{4}
$$
第二式在非分歧点用 $v^p=v^{-1}(v^3)^{2k}$，$\ell_\pm$ 则直接交换。在内部可依 R1744.(1–4) 的真同源高窗以 $\mathcal F_R(X)$ 代 $X^p$；单个 $u^p$ 仍由 (4) 第二式和逆 Möbius 变换锁定。原基微分的有理运输是
$$
 \frac{du}{B H^2}=\frac{3\gamma}{c^2} B^{1-2N}L^{-4}\frac{dX}{P(X)^2}.
$$
未以三张的无标记迹替单张。以下计算在原 $u$ 线上进行，包含 (3) 的两个例外点。

每个超奇 $\theta$ 及 $1-\theta$ 在 $\mathbf F_{p^2}^\times$ 中均为平方。这可直接用 Auer–Top, *Legendre elliptic curves over finite fields*, J. Number Theory 95 (2002), Prop. 3.1 的证明（原文同时给四次幂）；对 $1-\theta$ 用其同一超奇 $j$。又 $B(\theta)$ 是立方：当 $L\ne0$，由 (1) 和 $X,1-X$ 同为立方可知 $B(\theta)^2$ 为立方；当 $L=0$ 其值为一。因此 $B$ 在全部标记都是六次幂。对 $d\mid p+1$ 与 $\alpha\in(\mathbf F_{p^2}^{\times})^d$，$\alpha^{(p+1)/d}\in\mathbf F_p^\times$。特别
$$
           q_{55}=1,\quad q_{25}=u^h,\quad q_{52}=(1-u)^h,\quad q_{44}=B^k      \tag{5}
$$
在每个超奇点均取素域非零值；不要求 $\theta$ 本身有理。

## 2. 同一个有理函数消尽全部内部有限部

为简写以 $i=(A,D)\in\{(4,4),(5,5),(2,5),(5,2)\}$ 记四条原标记行。令
$$
 g_i=u^{A/6-1}(1-u)^{D/6-1},\quad
 P_i=I_i'=u^{p-kA}(1-u)^{p-kD}=q_i B^N,\qquad I_i(0)=0,
$$
$I_i$ 取次数小于 $p$ 的唯一多项式原函数。最大 $\deg P_i=5k-2<p-1$。各六次根在 $s$ 的同一有向标记上取。原 $d\mathscr R_i^s$ 给在 $s$ 以 $du$ 归一的一条微分，其中
$$
 \mathscr R_i^s=\frac{g_i(u)^p(I_i(u)-I_i(s))}{g_i(s)^p P_i(s)} .
$$
的确 $g_i^p P_i=u^{-A/6}(1-u)^{-D/6}$。原三个差用 $\mathscr R_i^s-\mathscr R_{44}^s,\ i=55,25,52$；三个值全零等价于换成同一行 $55$ 后三差均零。若另有共同已知的物理乘子，则须对三差整体乘回；本文统一给相对这个 $du$ 的绝对 Cartier 值。

设 $S(u)=J(u)/H(u)$ 为如下唯一在无穷为零、仅在 $H$ 根可能有单极的有理函数：
$$
                        S'=(H^{-2}-1)/B .                                       \tag{6}
$$
这里 $H(0)^2=H(1)^2=1$（$H(1)=\binom{2m}m=(-1)^m\bmod p$）。标准 Gauss 方程 $B H''+(1-2u)H'-H/4=0$ 直接由系数递推得。故 $du/(BH^2)$ 在所有 $H$ 根处留数为零。右边在无穷是 $O(u^{-2})$；部分分式只含二阶极，各可积分为一阶极，所以 (6) 存在。再有同极界的导数零差为常数，由无穷值锁定。其 $\deg J<m$ 且在每个根有 $J(\theta)=-1/(B(\theta)H'(\theta))$。

考察 $(I_i-I_i(s))du/(BH^2)$。在 $H$ 根的简单留数为
$$
 r_i(\theta)=\frac{P_i(\theta)}{B(\theta)H'(\theta)^2}
       =q_i(\theta)\frac{B(\theta)^{-k}}{(H'(\theta)/B(\theta)^N)^2}
       \in\mathbf F_p^\times .                                                   \tag{7}
$$
这一式包括 $L=0$；亦包括 $\theta=s$，此处原双极首项已零。$\mathcal C_{\rm abs}$ 对简单极的系数取 $p$ 次根，对二阶纯主部为零，因此 (7) 在原点标记上保持其值。$0,1$ 两处来自 $I_i(s)$ 的外系数则须取根。令
$$
 E_i(x)=-\frac{I_i(1-s)}{x}+\frac{I_i(1-s)-I_i(1)}{x-1},\qquad
 K_i=-\operatorname{rem}_H(JP_i).
$$
$I_i(s)^{1/p}=I_i(1-s)$ 正来自原 $s^p=1-s$。由 (6)，$K_i/H$ 的各留数正是 (7)；两有理部分的次数在无穷均严格为负，不产生额外多项式或 $p$ 槽。于是
$$
 \mathcal C_{\rm abs}\left(\mathscr R_i^s\,\frac{du}{BH^2}\right)
 =\frac{g_i(u)}{g_i(s)\,P_i(s)^{1/p}}
          \left(\frac{K_i(u)}{H(u)}+E_i(u)\right)du .                           \tag{8}
$$
Cartier 沿可分六次根盖的拉回自然，故 (8) 在原有向分支也成立。

写 $N_i=\operatorname{Pol}_\infty(P_i \log(1-1/u))$；只用形式有限级数
$\log(1-1/u)=-\sum_{j=1}^{5k-2}u^{-j}/j+O(u^{-5k+1})$，分母全可逆。由 (6) 和 $H^{-2}/B=O(u^{-2m-2})$，$S-\log(1-1/u)$ 的导数到普通幂 $u^{-2m-1}$ 的各槽全零，故其直到 $u^{-(p-2)}$ 的系数均零。第一不可逆的积分分母 $p$ 不接触 $\deg P_i$。所以 $\operatorname{Pol}_\infty(SP_i)=N_i$。从 $K_i=-JP_i+H N_i$ 立即得
$$
 \frac{K_i}{H}=q_i\frac{K_{55}}{H}+N_i-q_iN_{55}.                             \tag{9}
$$
为比较两条实际行，注意 $t_i=g_{55}/g_i$ 满足 $q_i=t_i^{p+1}$ 且 $q_i(s)^{1/p}=q_i(s)$。在 (8) 的公共 $K_{55}/H$ 项中，$i$ 行的系数与 $55$ 行相比正好乘
$(t_i(u)/t_i(s))^p$，这是在 $s$ 到 $p-1$ 阶都为一的局部单位。$K_{55}/H$ 在 $s$ 仅有简单极，因此其整个差在 $s$ 的值为零。这一步将 $g_i'/g_i$ 乘公共留数的真实项与 $q_i'/q_i$ 同时计算，不能先单删一个被求导的单位。余下各项在 $s$ 正则，(8–9) 给
$$
 \boxed{\ 
 P_{55}(s)^{1/p}\,
 \frac{\mathcal C_{\rm abs}((\mathscr R_i^s-\mathscr R_{55}^s)\,du/(BH^2))}{du}(s)
   =\frac{E_i(s)+N_i(s)}{q_i(s)}-E_{55}(s)-N_{55}(s).\ }                     \tag{10}
$$
所以三个非自由的角行在此点同时零当且仅当 (10) 的三个右端为零。全超奇可见系数 (7) 的消去用到 (1–6) 的物理标记与对称性；两有理端、$s$ 本身的简单极和无穷有限部全都已计入。$s$ 的任一有向六根之改变只把原微分和其 $g_i(s)$ 同时运输，不改变各归一读数。

## 3. 两个共轭方向的实际实测试

定义系数在素域的多项式或有理函数
$$
 F_i(x)=\frac{xI_i(1)-I_i(1-x)}{x(1-x)}+N_i(x).
$$
则 (10) 的第一分子是 $F_i(s)$。设 $i^\vee=(D,A)$，有
$I_{i^\vee}(x)=I_i(1)-I_i(1-x)$，以及 $N_{i^\vee}(1-x)=-N_i(x)$。后式亦由下列不含任何对称相位的多项式积分验证：
$$
 N_i(x)=-\int_0^1\frac{P_i(x)-P_i(t)}{x-t}\,dt .
$$
对次数 $<p-1$ 的多项式用各单项式的唯一低次原函数取端点差即为此处的积分；从 $x^{-1}$ 的有限展开即可逐项核对。故 $F_{i^\vee}(1-s)=-F_i(s)$。$q_{25}(s)=q_{52}(s)$ 来自 (5) 和 $s^p=1-s$。三差全零特别要求
$$
                             F_{25}(s)-F_{52}(s)=0,                              \tag{11}
$$
这个量实际在 $\mathbf F_p$。它不涉及 $55,44$ 的有限部。置 $w=s/(1-s)$，则 $w^h=1$。设
$$
 \Delta(t)=B(t)^N\{t^h-(1-t)^h\},\qquad I_\Delta=I_{25}-I_{52}.
$$
$\Delta(s)=0,\ I_\Delta(1)=0,\ I_\Delta(1-s)=I_\Delta(s)$。利用
$$
 \frac{t^h-(1-t)^h}{t-s}
   =\frac1{1-s}\sum_{r=0}^{h-1}t^{h-1-r}w^r(1-t)^r
$$
及 $\int_0^1 t^j(1-t)^l\,dt=j!l!/(j+l+1)!$（本窗 $j+l+1=2N+h<p$），得到 (11) 的准确左端为
$$
        -\frac{I_\Delta(s)}{B(s)}
        -\frac{1}{(1-s)(2N+h)!}
                   \sum_{r=0}^{h-1}(N+h-1-r)!(N+r)!\,w^r .                    \tag{12}
$$
$I_\Delta$ 仍是上面给定零初值的完整多项式。若要只在 $B(s)$ 上写第一项，$t^h-(1-t)^h=(2t-1)\sum_{j=0}^{(h-2)/2}(-1)^j\binom{h-1-j}{j}B(t)^j$，故
$$
 -I_\Delta(s)/B(s)=
 \sum_{j=0}^{(h-2)/2}(-1)^j\binom{h-1-j}{j}
           \frac{B(s)^{N+j}}{N+j+1}.
$$
此处 $h=3k$ 为偶数。指定值满足 $4(1-B(s))^3+27x(P_{\!d})^3 B(s)^2=0$；(12) 是该点和其实际 $w$ 的读数。尚未证明它对于各允许 $p,d$ 必非零；即使 (11) 成立，(10) 中与 $55$ 比较的另外两项仍受约束，同时仍须源 $Q_0$ 的原强条件。没有由一整个超奇点集的未加权和推出固定 CM 点的结论。

来源：Auer–Top, Prop. 3.1，https://pure.rug.nl/ws/portalfiles/portal/14410242/2002JNumberThAuer.pdf （印页307）；原 R1486、R1559、R1741、R1744 的有向 Jacobi 框及全部节点。原曲线三标记强 $\tau_Q$ 条件的独立性仍保留。