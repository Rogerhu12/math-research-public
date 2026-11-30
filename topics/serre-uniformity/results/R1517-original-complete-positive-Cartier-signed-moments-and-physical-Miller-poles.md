# R1517　整个正号 Cartier 条件的两条短读数、普通有符号矩与真实 Miller 消极

设 $p=6k-1\equiv11\bmod12,\ p>37,\ N=k-1,\ a=2k,\ n=a-1,\ X=1-B$，$P(B)$ 为 R1229 的首一 Jacobi，$P(1-B)=-P(B),\ A_1=P(1)$。令 $T(B)=T_A(B)/P(B),\ Z(B)=T_Z(B)/P(B)$，$P_b=BX P'+(a+NB)P$。这里 $P_b$ 是 R1512 的指定多项式。$X=0$ 是 $B=1$，附加 SS 标记是 $B=0$。沿 R1500–02 令 $A=r/A_1,\ \deg A\le k+1$，视为 $X$ 的多项式，固定低段 $A\equiv A_1^2/(BP^3)\bmod X^k$。置
$$
 M=[B^aP A]_{X\le a},\qquad J_M=M/X^a,\qquad
 \chi=\Lambda/A_1^2\ne0,\qquad w(0)=0,\quad w'(X)=-X^aP(1-X)^2/3.
$$
全 P3 是 $M\equiv\chi X^a w(X)^p\bmod BP$，单独的 P2 是 $[X^a]B^n M=0$。本文始终保留同一个 $A,\chi$。

## 一、原两条 Gaussian 行右端的短函数

由 R1513.4、.10–13，有 $A_1^2G_0=-3[B^{-1}]_\infty T(B)S_+(B)/B$，$A_1^2G_1=-3[B^{-1}]_\infty T(B)S_-(B)/B$。这里读的是函数 $B^{-1}$ 系数，非无穷远微分的留数。代入该篇的
$$
 S_+=\frac{1-P H_c}{B^n X},\quad H_c=[1/P]_{\le n}
   +(P(1)^{-1}-[1/P]_{\le n}(1))B^a,\qquad
 S_-=\frac{X^n-P H_-}{B^{2a-1}},\quad H_-=[X^n/P]_{\le2a-1},
$$
截断均在 $B=0$。分子中未带 $P$ 的项分别在无穷衰减至少两阶，所以第一行只留 $3T_A H_c/(B^a X)$。其两处有限留数是 $3[B^n]T/X$ 与 $-3T(1)$。第二行只留 $3T_A H_-/B^{2a}$，由截长足够，得到
$$
 \boxed{ A_1^2G_0=3\{[B^{a-1}]T(B)/(1-B)-T(1)\},\qquad
 A_1^2G_1=3[B^{2a-1}](1-B)^{a-1}T(B). }                       \tag{1}
$$
特别写 $T=[T]_{<a}+ B^a R_*/P,\ \deg R_*<N$，则两式分别是 $-3R_*(1)/A_1$ 和 $3[B^{a-1}]X^{a-1}R_*/P$。这个除法在 $B=0$ 进行；分子次数上界由 $\deg(P[T]_{<a})\le N+a-1$ 得。近端 $3\theta-1$ 的首共振恰为 $a$：由原 $\Phi_{T_A}$，
$$
              (3B\partial_B-1)T=w(X)/(X^{a+1}P^2).               \tag{2}
$$
(1) 包含共振后的整个有理尾及 $B=1$ 端。

## 二、原完整条件的连续系数带

任意 $\deg D\le N$ 的低扩充真 Cartier 输出记作 $V=\widetilde B(D)$。R1262、R1513 的直取形式为
$$
 V\,dB'/(B'P(B'))={\cal C}_{\rm rel}
          \{D X^{2a-2}dB/(BP^3)\},\qquad
 d(V)=-G(T_A,V)/(6m^2)=[B^N]D,\quad m=3k-1 .
$$
对任意 $\deg V\le N$，令 $Y=A_1^{-2}\operatorname{rem}_{BP}(X^a w^p)$，则 R1502.7 的简单极展开给 $A_1^2[X^a]VY/(BP)=d(V)$，含 $B=0$ 项。故全 P3 等价于
$$
                  [X^a] B^n A V=\chi\, d(V)\quad(\deg V\le N).
                                                                    \tag{3}
$$
详言之，所有 $V$ 测试等价于 $B^nA-\Lambda Y/(BP)$ 的 $X^{k+1},\ldots,X^a$ 各槽为零，因 $a-N=k+1$。因此可减某个次数至多 $k$ 的 $h_0$ 令原式为 $O(X^{a+1})$。乘 $BP$，其与 $\Lambda Y+BP h_0$ 的截断恰给原 $M$，因后者次数至多 $a$。反向同理。

将 $V$ 取完整的 $D=X^i,\ 0\le i\le N$ 的各像；由 R1262 这是一个基。在 $X=0$ 把乘因子 $B^a PA/X^{a+1}$ 通过相对 Cartier 提回为其 $p$ 次幂，取留数；$dB=-dX$ 两端相消。因 $p(a+1)-2a+1=(p+1)a$，有
$$
 \boxed{\quad [X^{(p+1)a-i}]\frac{M^p}{BP^3}
       =\chi(-1)^N{\bf1}_{i=N}\quad(0\le i\le N).\quad}           \tag{4}
$$
这里所取槽小于 $p(a+1)$，故原 $B^a PA$ 在取 $p$ 次幂之前可截到 $a$，高项不贡献。若原 P3 成立，则更有
$$
 BP^3\mid M^p-\chi X^{ap}w(X).
$$
在内部根处由其定义域 $\mathbf F_{p^2}$ 将 P3 再取一次 $p$ 次幂；$w'$ 在每个根有二重零，而其它因子是 $p$ 次，故原零至少三阶。在 $B=0$ 原附加标记给所需的一阶零。商的次数恰 $ap+k+1$，其最高项来自 $X^{ap} w$ 而非 $M^p$。因 $w$ 自 $X^{a+1}$ 始，这与 (4) 的零带相容；不能另把该零带当作矛盾。

## 三、全部内部条件的有符号普通矩

以下写 $\mathcal P(X)=P(1-X)$，$\mathcal P'=\partial_X\mathcal P$，原 $T,Z,P_b$ 均在 $B=1-X$ 处评价。取
$$
 H(X)=M^p Z+3\chi X^{a(p+1)}T .
$$
它在有限处最多有各 $\mathcal P$ 根上的单极。在内部根 $B=\beta$ 有
$w(X_\beta)=-3X_\beta^a K_\beta T_A(\beta),\ T_Z(\beta)=1/K_\beta,\ X_\beta^a\in\mathbf F_p^\times$；在附加点 $w(1)=-P_0T_A(0),\ T_Z(0)=3/P_0$。故 P3 等价于 $H$ 为多项式且 $H(1)=0$。其无穷多项式部分恰有次数 $a(p+1)$，首项 $-3\chi$，因 $T(\infty)=-1$，另一项次数至多 $ap$。

令 $\mathscr A=\mathbf F_p[X]/\mathcal P$，对任一 $\sigma=\pm1$ 的 Frobenius 特征元 $D$（即 $D^p=\sigma D$ 于商中），取次数 $<N$ 的代表。则全部内部条件精确等价于下列两族同时成立：
$$
 \boxed{\quad
 \sigma[X^a]B^a A\,\operatorname{rem}_{\mathcal P}(D\mathcal P')
   =-3\chi[X^{2a-2}]\,T D P_b\mathcal P' .
 \quad}                                                          \tag{5}
$$
证明时置 $L=D P_b\mathcal P'$。在有限根处 $P_b T_Z=1$ 使 $ZL\,dX$ 的留数恰为该处 $D$ 的值。相对 Cartier 把该根送到它的共轭根，留数不作外部系数扭转。原式的多项式部分次数 $<p-1$，因 $\deg L\le 3N-2<p-1,\ Z(\infty)$ 有限。故
$$
 {\cal C}_{\rm rel}(ZL\,dX)=\sigma\,\operatorname{rem}_{\mathcal P}(D\mathcal P')\,dX'/\mathcal P(X').
$$
若 $H$ 是多项式，$\deg HL<p(a+1)-1$（即使允许 $\deg D\le a$，仍有 $\deg L\le2a-3$）。在 $X^{p(a+1)-1}$ 抽系数，$M^p ZL$ 贡献 $[X^a]M$ 乘上述 Cartier 系数级数的卷积；可用 $B^a\mathcal P A$ 替 $M$ 因精度足。另一项贡献 $3\chi[X^{2a-2}]TL$，即 (5)。反向即使 $H$ 有单极，$HL$ 的多项式部分仍在同一次数界内。设 $H$ 在根 $\alpha$ 的留数系数为 $h_\alpha$。被抽槽是
$-\sum_\alpha h_\alpha L(\alpha)\alpha^{-p(a+1)}$，因无根为零。全部 $D$ 的两特征空间张成 $\mathscr A$，且 $P_b,\mathcal P'$ 于各根均为单位。有限 étale 代数的 trace 配对非退化（几何扩域后逐坐标相乘），故该槽对全部 $D$ 为零强迫各 $h_\alpha=0$。原 $H(1)=0$ 仍是另加的真实端。

给出构造全部测试的普通小次数输入。取 $u=\operatorname{rem}_{\mathcal P}X^a,\ v_1=\operatorname{rem}_{\mathcal P}B^a$。各节点处二者皆属于 $\mathbf F_p$，且 $u^3=N(X),\ v_1^3=N(1-X)$（此处 $N(\cdot)$ 指二次域范数，对有理点也取平方）。$1+u^3-v_1^3$ 恰为 $X+X^p$。所以二者的值区分整个 Frobenius 轨道集：范数与迹确定根及其共轭的无序对。由不同点的二变量插值，固定子代数正是 $\mathbf F_p[u,v_1]$。反号子空间是
$$
                (2X-1-u^3+v_1^3)\,\mathbf F_p[u,v_1].
$$
该因子在单点轨为零、在二点轨为反号单位。以上可通过普通多项式长除构造整族，无需先取得各根。特别三个指定测试 $D=1,X^a,B^a$ 都取正号，可以直接用原次数 $a$ 的代表：上面的 $HL$ 界仍适用；或因 $L$ 变动为 $\mathcal P$ 的倍数，$TL$ 的多项式部分次数不够所取槽，因而先取余一致。两个普通系数指数 $a,2a-2$ 均小于 $p$。这个全族并不假定某三个测试在任一 $p$ 已独立。

## 四、固定物理曲线上的完整消极与首 $p$ Miller 输入

R1513 的原 $E_0:V^2=U^3+v^2,\ B=(V+v)/(2v),\ U^3=\gamma^3BX,\ \kappa=\gamma/(2v),\ \kappa^2\gamma=-1,\ \mathfrak h=U P/\gamma$。用 $D_E=d/\omega_0,\ \omega_0=dU/(2V)$，且
$Z_{\rm can}=-\kappa X^aT_A/\mathfrak h,\ D_E Z_{\rm can}=w/\mathfrak h^2$。定义
$$
 \mathcal L=J_M^p\,\frac{T_Z}{U P}+3\kappa\chi Z_{\rm can},\qquad
 \frac{T_Z}{UP}=\frac{I_0}{U}+
       \frac{U^p}{\gamma^{p+1}}\{E_a-6\epsilon\mu\}.
                                                                    \tag{6}
$$
第二式用同一 R1498 的实际 ordinary 商 Miller 首 $p$ 量与其规范 $\epsilon,E_a$，即 $6\epsilon\mu=R_c/(P(BX)^a)+E_a$。这里完整 $E_a$ 与原剩余相位均保留。直接乘得
$$
 U\,X^{ap}\mathcal L=H(X).
$$
因此 P3 等价于 $\mathcal L$ 在所有内部 SS 升点及 $-Q=(0,-v)$ 正则。确实内部 $U,X$ 为单位；$-Q$ 处 $X$ 单位、$U$ 是参数、$B$ 阶三，故无极恰是 $H(1)=0$。在 $O$，$J_M$ 有界，$T_Z/(UP)$ 有界并趋零；$Z_{\rm can}$ 的 $p-1$ 阶极给 $\mathcal L$ 恰此阶。微分式由 R1497 精确给
$$
 D_E\mathcal L=3\kappa(\chi w-J_M^p)/\mathfrak h^2
                      -4v I_0 B J_M^p/U^2 .                      \tag{7}
$$
具体地 $T_Z/(UP)=I_0/U-3\kappa[Z_0/(A_1^2 f_1)+V/(\delta U)]$，而括号的导数为 $\mathfrak h^{-2}-2v^2/(\delta U^2)$。用 $I_0=-3\kappa v/\delta$、$V+v=2vB$ 得 (7)。

在 $Q=(0,v)$，$M(X)=1+O(X)$，且原低段给 $M\equiv A_1^2 B^n/P^2\bmod X^k$。因此 $UX^{ap}\mathcal L\equiv(A_1^2 B^n/P^2)^p Z\bmod X^{pk}$，留下完整这一段的物理主部。其真正极阶只有两种。由 R1512 的 $R_c$ 方程，
$BX\,\partial_B Z-a(1-2B)Z=-P^{-2}+2aI_0B$，所以 $Z(1)=2I_0-3/A_1^2$。非零时 $\mathcal L$ 的极阶是 $3ap+1$。若 $Z(1)=0$，在 $X$ 坐标比较一次项：$\mathcal P=A_1(1+25X/48+\cdots)$ 给
$(a-1)[X]Z=(2\cdot25/48-1)/A_1^2$，即 $[X]Z=-1/(16A_1^2)\ne0$。此时极阶恰 $3ap-2$。$X$ 在 $Q$ 有三重零，$Z_{\rm can}$ 在该点的低于 $p$ 槽全零，两种情形都不能删去 $J_M^p$ 的主部。

这些等价式将 P3 的所有内部节点及额外标记分别读回实际正块和同一物理 Miller 量。原四个必要标量行是否普遍不相容、以及 O1 两 jet 是否能共同为零，仍需新的排除；P2 与原固定前缀继续独立使用。

**来源。** R1259、R1262、R1447、R1478、R1489、R1495、R1497、R1498、R1500、R1502、R1512、R1513。


**root 核验。** 两 Gaussian 短行分别逐有限留数读取，$B=1$ 的 $-T(1)$ 和共振后的整个 $R_*/P$ 均保。全 $V$ 测试与原 $M$ 取余的双向性由 $a-N=k+1$ 的连续系数段直接给出；相对 Cartier 留数转置准确落到 $(p+1)a-i$，再用 $w'$ 的二重零核 $BP^3$ 整除与唯一顶项的相容。内部 $P_bT_Z=1$ 把平方权改为真正 dlog 留数；多项式部分次数小于 $p-1$ 才可消 Cartier，$HL$ 的上界比所取槽至少低一阶。正、反 Frobenius 子空间合成全有限 étale 代数，trace 配对非退化只证明其与原 P3 等价，不推已矛盾。直接核 $UX^{ap}\mathcal L=H$、$I_0=-3\kappa v/\delta$ 对导数的所有号；$P_X'(0)/A_1=N^2/(1+a)=25/48$ 给退化 $Z(1)=0$ 时的真系数 $-1/(16A_1^2)$。原 $P2$、固定低段与 $\chi\ne0$ 始终联立，未删 $Q$ 的任一高极支。全文纸证，未执行数学程序。
