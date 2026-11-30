# R1530　原两条全核经三同源的独立像、有限积分伴随及原双配对的全 SS 公式

取 $p=6k-1\equiv11\bmod12,\ p>37,\ a=2k,\ N=k-1,\ n=2k-1=2N+1$。在 $\mathbf F_p$ 上取 $V_j=\mathbf F_p[x]_{<j}$。R1481/83 的 $J_j={}_2F_1(-j,j+a+1;1;x)$，$R=(2\theta+a+1)^2-4x^{-1}\theta^2,\ \theta=x\partial_x$。第一、第二指定全核记作
$$
 HT_1=J_n,\quad HT_2=Z,\quad RZ=S=c_Sx^N\sum_{i=0}^N (a)_i x^i/i!,\quad
 Z(0)=0,\quad c_S=aN!(a-1)!/(a+N)! .
$$
这里 $H=4(\theta+k)\{x(\theta+2/3)-(\theta+a)\}$，$T_1,T_2\in V_n$ 是 R1483.2 的唯一原像，$Z\in V_{n+1}$。原 $q_N$ 在谱值零的重数 $d\ge2$ 恰等价于 $\langle J_N,T_i\rangle=0\ (i=1,2)$，其中 $\langle f,g\rangle=\int_0^1(1-x)^a fg\,dx$。本文将这两条指定配对整个搬到同一 $B$-线；两端与每个 SS 点上四个升点的乘积全部保留。

## 一、原两全核的微分方程在同一物理迹下的像

令
$$
 B=b(s)=(s-1)(s+3)^3/(16s^3),\quad X=1-B,\quad
 \lambda_s=(s^2-9)s^{3N},\quad J_0^*=-9(-27/16)^N .
$$
这是 R1525/27 的可分四次函数域；$s$ 是原三同源对应的标架。$P(B)$ 是首一、$P(1-B)=-P(B)$ 的物理 Hasse 因子。写
$$
 L_B=BX\partial_B^2+(1+a)(1-2B)\partial_B-N^2,\qquad
 \mathcal A f=\frac{J_0^*}{4}{\rm Tr}\frac{f(s^2)}{\lambda_s},\quad
 \mathcal A_\# g=-\frac{J_0^*}{4}{\rm Tr}\frac{s^2g(s^2)}{(s^2-9)\lambda_s}.
$$
则
$$
 L_B\mathcal A f=\mathcal A_\# Rf,\qquad \mathcal A J_n=P.       \tag{1}
$$
确实 $-n=n+a+1$ 于底域，故 $J_n=\sum\binom nj^2x^j$，而 R1527.1 给 $\lambda_sP(b)=J_0^*J_n(s^2)$。为核 (1) 的非齐次尺度，用
$$
 b'=(s^2-9)^2/(16s^4),\quad BX=-(s^2-1)(s^2-9)^3/(256s^6).
$$
对 $F(s)=f(s^2)$，$(s^2-1)\{F''+[1/s+8s/(3(s^2-1))]F'+16F/(9(s^2-1))\}=(Rf)(s^2)$，这是逐项链式法则。R1527.1 的标架计算或直接代入 $\lambda_s'/\lambda_s=2s/(s^2-9)+3N/s$，给
$ L_B(F/\lambda_s)=-s^2(Rf)(s^2)/[(s^2-9)\lambda_s]$；可分迹与底域微分交换。这证明两式。

$f\in V_{n+1}$ 时 $\mathcal Af$ 为反射奇的次数 $\le N$ 多项式。因为 $s=\pm3$ 的极阶最多一，分歧指数三，迹在底域的整数极阶至多 $\lfloor1/3\rfloor$；在 $\infty$ 上有 $s=\infty,0$，相应的阶界为 $N,\lfloor3N/3\rfloor$。反射用 $b(-s)=1-b(s)$。同理 $g\in V_n$ 时 $\mathcal A_\#g$ 反射奇且次数 $\le N-2$：在 $\pm3$ 极阶至多二，在 $s=\infty$ 界为 $N-2$，在 $0$ 界为 $\lfloor(3N-2)/3\rfloor=N-1$，末一偶数次数由反射排除。这里的分歧极界可在完备化的共同正规闭包里逐共轭取赋值，再用底域赋值为整数，亦适用于后面所有迹。

这两空间都有显式右逆。对反射奇的 $C(B),D(B)$，其中 $\deg C\le N,\deg D\le N-2$，定义
$$
 (\iota C)(s^2)=\lambda_s C(b(s))/J_0^*,\qquad
 (\iota_\#D)(s^2)=-(s^2-9)\lambda_sD(b(s))/(s^2J_0^*).
$$
右侧为偶多项式：在 $s=0$ 最低阶分别为 $0,4$，在 $\infty$ 的最高次数分别为 $2n,2(n-1)$。故 $\iota C\in V_{n+1},\iota_\#D\in V_n$。取迹即 $\mathcal A\iota=1,\ \mathcal A_\#\iota_\#=1$；(1) 之前的函数域恒等式还直接给 $R\iota C=\iota_\# L_B C$。这里 $L_B C$ 的次数确不超过 $N-2$，因其在 $B^j$ 的同次系数是 $-(j-N)^2$，且保反射。

对真 $Z$ 具体得到
$$
 L_B\mathcal A Z=-\frac{J_0^*c_S}{4}
      {\rm Tr}\frac{s^{2-N}}{(s^2-9)^2}\sum_{i=0}^N\frac{(a)_i}{i!}s^{2i}.
                                                                    \tag{2}
$$
其次数恰 $N-2$，首系数为 $-J_0^* c_S16^{N-2}(a)_N/(4N!)$，是单位。确实 $\infty$ 上的单支 $s\sim16B$ 提供这个首项，另一个分歧支 $s=0$ 只有 $\lfloor(N-2)/3\rfloor$ 阶。所有 Pochhammer 分母至 $N!$ 和其余阶乘均安全。于是 $\mathcal A(HT_1)=P$ 与 $\mathcal A(HT_2)=\mathcal A Z$ 独立；后者减去唯一倍数的首一 $P$ 后恰为 $N-2$ 次，其首系数为 (2) 首系数除以 $-4$。该次数亦由 $L_B$ 同次对角与反射推出。

## 二、两个单边伴随，包含两个端点和完整的 $p$ 次误差控制

记 $\beta(C,D)=\int_0^1 (BX)^a CD\,dB,\ t=s^3/(s^2-9),\ c=-32\cdot256^a/(J_0^*)^2$。逐因子相乘得到
$$
 (1-s^2)^a(\iota C)(s^2)(\iota_\#D)(s^2)2s\,ds
 =c\, t^p(BX)^a C(b)D(b)\,db.                                    \tag{3}
$$
事实上 $s$ 幂商是 $s^{6N+6a+3}=s^{3p}$，$s^2-9$ 的幂商为 $(s^2-9)^{1-3a}=(s^2-9)^{-p}$。对上述空间有两个通用有限积分等式
$$
 \langle f,\iota_\#D\rangle=(c/4)\beta(\mathcal Af,D),\qquad
 \langle\iota C,g\rangle=(c/4)\beta(C,\mathcal A_\#g).             \tag{4}
$$
证明还给出任意 $f\in V_{n+1},g\in V_n$ 的整乘积。令 $F(s)=\int_0^{s^2}(1-x)^a f(x)g(x)\,dx$。被积次数至多 $a+2n-1=p-2$，所以 $F$ 偶，次数至多 $2p-2$，且 $F(0)=0$、在零至少二阶。定义
$$
 K(B)=(4c)^{-1}{\rm Tr}(t^{-p}F(s)),\quad
 \tilde f=J_0^* f(s^2)/\lambda_s,\quad
 \tilde g=-J_0^*s^2g(s^2)/[(s^2-9)\lambda_s].
$$
由 (3) 的同一函数域比值（不要求 $\tilde f,\tilde g$ 下降），
$K'=(BX)^a{\rm Tr}(\tilde f\tilde g)/4$。
它的已给原函数 $K$ 在全仿射 $B$ 线上正则。在 $B=\infty$ 的两支，$s=0$ 给 $3p-2$ 除以三，$s=\infty$ 给 $p-2$，因此 $\deg K\le p-1$。这使有限积分可以直接用 $K(1)-K(0)$，没有漏掉 $B^p$ 的系数。在 $B=1$ 的三重支 $s=3$ 有 $t^{-p}=0$，单支 $s=-1$ 有 $t^{-p}=8$；在 $B=0$ 的三重支 $s=-3$ 同样为零，单支 $s=1$ 有 $t^{-p}=-8$。因 $F$ 偶，故
$$
 \langle f,g\rangle=\frac c4\int_0^1(BX)^a{\rm Tr}(\tilde f\tilde g)/4\,dB.   \tag{5}
$$
当 $g=\iota_\#D$ 或 $f=\iota C$ 时恰给 (4)。一般乘积的迹没有替换成两迹之积。

## 三、原 $J_N,T_1,T_2$ 在物理四升点的完整读数

定义反射偶的多项式
$$
 U_{fg}(B)=\tfrac14{\rm Tr}_{s/B}\{(s^2-1)s^{1-p} f(s^2)g(s^2)\},
 \qquad K_\beta=\beta(1-\beta)P'(\beta).
$$
商 $BX\cdot \tilde f\tilde g=(J_0^*)^2(s^2-1)s^{1-p}fg/256$ 直接由 $BX$ 的因式分解；此处 $6N+4=p-1$。$U_{fg}$ 在有限点无极。在 $s=\infty$ 阶至多 $2N$，在 $0$ 上限为 $\lfloor(p-1)/3\rfloor=2N+1$，最后的奇数次数由反射排除。两端同为 $U_{fg}(0)=U_{fg}(1)=6 f(9)g(9)$：单支 $s=\pm1$ 权零，三重支 $s=\mp3$ 每支权 $8$，$s^{1-p}=1$。因此
$$
 \boxed{\quad \langle f,g\rangle=-\frac{256^a}{32}
 \left\{\frac{36 f(9)g(9)}{P(0)^2}+
       \sum_{P(\beta)=0}\frac{U_{fg}(\beta)}{K_\beta^2}\right\}. \quad}        \tag{6}
$$
确实先由 (5) 将括号写成 $\int_0^1(BX)^{a-1}U_{fg}\,dB$，外因子 $(c/4)(J_0^*)^2/256=-256^a/32$。R1495.3–4 对每个次数 $\le n$ 的多项式给完整求积。乘回 $\beta_0=(n!)^2/(2a-1)!$ 后，内根的三个椭圆升点合权 $1/K_\beta^2$，两端各权 $3/P(0)^2$，因为 $\beta_0\delta\kappa^2=3$，原 Hasse 在 $Q,\,-Q$ 的导数平方为 $P(0)^2/\kappa^2$。在 (6) 的内部，每个 $U_{fg}(\beta)$ 仍是原三同源的**四个** $s$ 点的和除以四，其权为 $(s^2-1)s/s^p$。R1525 的节点属于 $\mathbf F_{p^2}$；没有把逐点的 $s^p$ 普遍换成 $s$。

于是 $d\ge2$ 当且仅当 (6) 的两个具体括号在 $f=J_N,\ g=T_1,T_2$ 时均为零。这两行还各有一个不同的支持界：两者在 $s=\infty$ 均消失（$\deg_x(fg)\le3N$）；第二行因 $T_2$ 在 $x=0$ 恰有 $k$ 阶零，故 $\deg U_{J_NT_2}\le\lfloor(p-1-2k)/3\rfloor$，并仍为偶反射次数。此处下标 $U_{J_NT_2}$ 指 $U_{J_N,T_2}$。若只在 $e=0$ 下读原第四行，亦可将 (6) 中两输入均取 R1481.10 的同一有界 $T,\ HT=J_N$；乘回 R1481.11 的
$\delta^2\Gamma\mathfrak b_{N-1}^2q_{N-1}(0)/(v_0^2(3N)(3N+1))$
即为原 $K_4$。式 (2) 的独立像和 (4) 的伴随并未证明 (6) 的两个指定括号至少一个非零。

**来源。** R1481 的 Jacobi 截块与原第四行。R1483 的两真全核及短块长二条件。R1495 的全 SS 与两 CM 端求积。R1525、R1527 的原三同源四升点及物理 Hasse 的短二项式平方。全文纸证。

