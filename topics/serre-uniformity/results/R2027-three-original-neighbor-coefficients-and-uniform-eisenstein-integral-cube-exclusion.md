# R2027：三个真实邻点系数与爱森斯坦整立方分支的绝对素数界

**状态：已证明。** Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。本条证明的绝对界只用于原非裂正规化子商 $K=\mathbf Q(\sqrt{-3})$ 且 $j(E)\in\mathbf Z^3$ 的全部非 CM 原曲线；其余商域、非立方与一般分母并未由本条覆盖。


设 $E/\mathbf Q$ 非 CM，实际非裂正规化子二次商 $K=\mathbf Q(\zeta_3)$，$p\equiv11\bmod12$，$J=j(E)=t^3$，$t\in\mathbf Z$。对充分大的 $p$，这些条件矛盾。这里只固定这一个商二次域和这一整立方分支。记 $N=p+1,\ M=N/3$。

## 1. 实际缺失的三个旋转

采用[实际环类角色及同一闭盘](../notes/2026-12-07-the-original-eisenstein-rotation-cube-and-the-entire-third-neighbor-disc.md)的符号。$C$ 是满的原旋转群，$|C|=N$。对每个忠实 $\lambda$，[R2025](R2025-original-eisenstein-cube-and-the-entire-third-neighbor-discs.md) §1 式 (1) 支付了 $\delta\lambda^3=\chi_d|_K\,\chi$，其中 $d\in\{1,-1\}$，$\chi$ 是仅 $p$ 分歧的本原环类字符，阶 $M$。实际目标是 $A_0:s^2=t^3-1728$ 在原六标记的有理扭。

对固定 $r=1,3,9$ 及其相反数，$\delta\lambda^{3r}=\chi_d|_K\,\chi^r$，因 $r$ 奇。$\chi^r$ 仍在 $p$ 有导，阶 $M'=M/\gcd(M,r)$，在 $\sqrt{-3}$ 处仍取 $-1$，故两个中央号按原文 §2 均正。$3\nmid M$ 时三种阶都等于 $M$。一般情形，原文 §3 的平均分别对精确 $M'$ 的每个固定 $K$ 的系数共轭轨施行。由阶 $N$ 的范数一群到这个商的核阶从 $3$ 变成 $b=3\gcd(M,r)\le27$，若 $3\mid M'$ 则模三分两轨时至多 $3b\le81$。每个阶 $o$ 的方向原像最多 $81\varphi(o)$；小阶非标量证书变为 $|\beta|\ge(p/2)^{1/(2\cdot81)}$，小球用 $o\ge(\log p-\log2)/(81\log|\beta|)$。乘法秩的二项式界从 $9H^4$ 变 $81H^4$，全部是固定因子，$R=\mathrm{rad}(M')\mid\mathrm{rad}(M)$。原文的中间壳与大阶估计仍是 $o(1)$，每个轨的标量主项仍为 $\pi/\sqrt3$。同原文的 Shimura 代数性、Kato 与实点分解，所有精确阶 $N/\gcd(N,3r)$ 的原 Mordell–Weil 分量均消失。不能只从 $r=1$ 的一个阶自动推出其它阶。

## 2. 三个盘函数

在任一内部超奇点取充分大未歧 Witt 环 $W$ 及一个六层细标记剩余点。用有序二标记 Legendre 参数减去相应的 Witt 提升作源、靶局参 $X,Y$。细模至有效二层的映射在内部 étale，故堆栈 $j$ 纤维也能取这些参数。两端二标记依真实 $p$ 同源输运，$p$ 奇使对偶复合在二标记上恒等。所有超奇有序二标记可在 $\mathbf F_{p^2}$ 取，Frobenius 交换源靶；改变平滑坐标、乘单位后，Katz–Mazur 局部方程（前引稿 §4）为
$$(X-Y^p)(X^p-Y)+p u(X,Y)=0,\qquad u_0=u(0,0)\in W^\times. \tag{1}$$
非堆栈实际源可写 $X=px$，$x$ 整。$J\equiv0\bmod p$ 已在前引稿 §5 排除。若 $J\equiv1728\bmod p,\ v_p(J-1728)=1$，以真六层 $s^2=J-1728$ 为参数有 $v_p(X)=1/2$。在 (1) 中常项赋值 $1$，$Y$ 项赋值 $1/2$，$Y^{p+1}$ 项为单位，其余点在两段牛顿多边形上方；后段的 $p$ 个根的正赋值 $1/(2p)$ 与实际邻点域均驯矛盾（原 $p$ 线射影域及固定六标记域次数均素于 $p$）。若 $v_p(J-1728)\ge2$，仍有 $X=px$，可用一次驯二次扩张取 $s$。若 $s$ 分歧，则固定它和唯一细标记形式抬起后的惯性像为 $C^2$，否则仍为 $C$。对奇 $r$，所消去精确阶 $l=N/\gcd(N,3r)$ 被四整除，限制到 $C^2$ 给阶 $l/2$，其两个向 $C$ 的延拓皆恰阶 $l$。故可在固定标架的各个 $C^2$ 轨上取对应投影，不需比较跨标架的 Frobenius。

取 $\pi^N=-pu_0$。所有 $N$ 个真实邻点 $Y_\alpha$ 以 $Y_\alpha/(\pi\alpha)\equiv1\bmod\pi$、$\alpha\in\mu_N$ 标记。上段的二次域在大未歧基变后嵌入 $W[\pi]$。以共同提升平移靶点，令 $\mathcal L'(Y)=\omega(Y)$，其中 $\mathcal L$ 是 $A_0$ 的真形式对数。实际秩零给 $\sum_\alpha\alpha^{-k}\mathcal L(Y_\alpha)=0$，$k=3,9,27$；整角色投影先有挠，再用对数。前引稿 §4 的积分尾估计于固定 $k<p-2$ 一样适用：$A_0$ 超奇使 $i<p^2$ 的系数整，而 $i\ge p^2$ 有 $i/N-v_p(i)>k/N$。除以 $N\pi^k$ 作 Lagrange 反演，低阶的 $1,\ldots,k$ 都是单位，$k/N\equiv k\bmod p$，故
$$
0=\frac1k[Y^{k-1}]\,\bar\omega(Y)
       \left((\bar u(0,Y)-\bar xY)/\bar u_0\right)^k. \tag{2}
$$
等价地，取正则参数 $T=1/(D-\bar x)$，$D=\bar u(0,Y)/Y$，靶积分 $\int\bar\omega(Y)dY$ 在 $T^3,T^9,T^{27}$ 的三个系数都零。$\bar u_0$ 的比例不影响消失。关键是三个槽共用同一个 $\bar x$。

## 3. 用真实 Frobenius 微分去掉变化的模方程

以下坐标在靶的 Legendre 曲线上，$\lambda=\lambda_0+Y$；源的对应坐标是 $\Lambda=\Lambda_0+X$。记 $L=\lambda(1-\lambda)$。在局部环倒 $Y$ 再作 $p$ 进完备；这是有 Hasse 单位的穿孔普通环。沿 (1) 中 $X=Y^p\bmod p$ 的分支，Hensel 给
$$X=Y^p+pQ,\quad
\bar Q=\bar u(Y^p,Y)/(Y-Y^{p^2})=D+O(Y^{p-1}). \tag{3}$$
这是从靶通过正确二标的对偶 $p$ 同源回到源的 canonical Frobenius lift $\Phi$。它在 Legendre 标架的泛曲线上给 $\phi:E_\lambda\to E_\Lambda$，模 $p$ 为相对 Frobenius；必要时局部作素于 $p$ 的 étale 标架选择。Legendre 曲线在给定有序二标下只有二扭歧义，选择平方根令模 $p$ 的两曲线按相对 Frobenius 对齐，改号对下文平方没有影响。

设 $\omega_E=dx/y$ 于 $E_\lambda:y^2=x(x-1)(x-\lambda)$，在源也取同表达式。写 $\phi^*\omega'_E=c_\phi\omega_E$。由 $\phi^\vee\phi=[p]$ 和对偶模 $p$ 为 Verschiebung 得 $c_\phi/p\equiv A(\lambda)^{-1}$（至标架的共同符号）。这里 $A$ 是这个微分的 Hasse 多项式。极化 de Rham 配对在 $\phi^*$ 下乘 $p$，并与 Gauss–Manin 联络拉回相容，故 Kodaira–Spencer 式为
$$c_\phi^2\,\mathrm{KS}(\omega_E^2)=p\,\Phi^*\mathrm{KS}((\omega'_E)^2).$$
Legendre 的 $\mathrm{KS}(\omega_E^2)=c_0\,d\lambda/L$，$c_0$ 在 $p>3$ 是常数单位。可由微分 $d(y/(x-\lambda))=\frac12(x-\lambda+L/(x-\lambda))\,dx/y$ 直接约化出 $\nabla_{\partial_\lambda}\omega_E=(\lambda\omega_E-x\omega_E)/(2L)$；$\omega_E,x\omega_E$ 的配对常数由无穷点留数得 $\pm4$。因此在上述穿孔环
$$\frac{d\Lambda}{p}\bmod p=\frac{L^p}{L\,A(\lambda)^2}\,d\lambda. \tag{4}$$
(3) 中 $d(Y^p)/p=Y^{p-1}dY$。超奇点处 $A$ 的零单纯，$L^p-L(\bar\lambda_0)^p=O(Y^p)$。于是
$$dD=\frac{c\,d\lambda}{L A^2}+O(Y^{p-2})\,dY,\qquad c=L(\bar\lambda_0)^p\ne0. \tag{5}$$
这里绝不把普通处的 $\Phi$ 假设整延拓过超奇点；只在穿孔环计算其 Laurent 系数。

具体 $A=(-1)^n\sum_{j=0}^n{n\choose j}^2\lambda^j$，$n=(p-1)/2$，由三次方程右端的 Hasse 系数得。二项式递推在模 $p$ 给
$$ A''+\frac{1-2\lambda}{L}A'-\frac1{4L}A=0.\tag{6}$$
若其内部零点不单纯，由正规二阶方程和 $\deg A<p$ 逐系数推导 $A=0$，矛盾。局部解比 $V$ 的导数取 $d\lambda/(LA^2)$。此 Laurent 微分的 $Y^{-1}$ 留数为零：用 (6) 在 $A=0$ 处给 $A''/A'=-L'/L$ 即得。所需低阶的原函数都存在；到 $Y^{p-2}$ 之前，除常数外无正特征的积分歧义。用 $V''/V'=-L'/L-2A'/A$ 及 (6) 直接得到 Schwarzian
$$\{V,\lambda\}=2(-1/(4L))-(L'/L)'-\tfrac12(L'/L)^2
              =(1-L)/(2L^2). \tag{7}$$
(5) 给 $D=c V+c'+O(Y^{p-1})$。在 (3) 的正则参数 $1/(D-\bar x)$ 中以这个解比替换，参数误差为 $O(Y^{p+1})$（两分母均有简单极）。因此至固定的第 $27$ 阶可以用 (7) 的常系数 Möbius 变换代入 (2)。严格说，所有特征 $p$ 的微分及积分都只需取到第 $30$ 阶；可删去有限小素数，或以截断环计算，不主张存在超出该窗的无对数第二解。

## 4. 固定拉梅方程与同一参数的三个系数

在所取细层局部选 $h^3=L$。由 Legendre 的
$$ j=256(1-L)^3/L^2,\quad j-1728=64(1-2\lambda)^2(L+2)^2/L^2$$
可写 $t=256^{1/3}(1-L)/h^2$，$s=\pm8(1-2\lambda)(L+2)/L$，其中两常数随标记选择。直接微分得 $dt/s$ 是 $dZ=d\lambda/h^2$ 的非零常数倍，这个等式在 $s=0$ 仍以光滑曲线的微分延续。因而 (2) 真正取的是 $Z(T)$ 的系数（令基点 $Z=0$）。定义 $D_Z=h^2\partial_\lambda$ 及
$$ X_0=(1-L)/(9h^2),\qquad Y_0=\tfrac12 D_Z X_0,\qquad
Y_0^2=X_0^3-1/108,\quad D_ZY_0=3X_0^2. \tag{8}$$
这里 $X_0,Y_0$ 为靶模曲线上的函数，与 (1) 的 $X,Y$ 不同。最后等式可由 $(D_Z((1-L)/h^2))^2=\frac49((1-L)/h^2)^3-3$ 验证。用 (7) 与 Schwarzian 链式法则，因 $Z'=L^{-2/3}$，即得
$$\{T,Z\}=\{V,Z\}=\frac{1-L}{18h^2}=\frac{X_0}{2}. \tag{9}$$
例如 $\{Z,\lambda\}=4/(3L)+(4/9)(L'/L)^2$，代入可核归一化。

用常数倍缩放 $T$ 使 $dZ/dT=1$ 于基点，保持 (2) 的三个零。令 $f=(dT/dZ)^{-1/2}$，$f(0)=1$。由 (9) 有
$$ f''=-X_0 f/4,\qquad d/dT=f^2 D_Z .$$
置 $g=f'$。第 $k$ 个真正必要条件就是
$$ P_k=(f^2D_Z)^{k-1}(f^2)\big|_{Z=0}=0,\qquad k=3,9,27.\tag{10}$$
由 $P_3=6f^4g^2-X_0 f^6/2$ 得 $X_0(0)=12g(0)^2$。若 $j\ne0\bmod p$，则 $1-L\ne0$，故 $g(0)\ne0$。写 $v=Y_0(0)/g(0)^3$。把 $(X_0,Y_0,f,g)$ 的权取为 $(2,3,0,1)$，$D_Z$ 加一权。故 $P_k/g(0)^{k-1}$ 在 (10) 由一个固定有理多项式 $G_k(v)$ 给出，计算只用
$$ D_Z X_0=2Y_0,\quad D_Z Y_0=3X_0^2,\quad D_Zf=g,\quad D_Zg=-X_0 f/4 .$$
$G_9,G_{27}$ 消去各自有理内容后，以下精确证书给特征零互素。故除了固定的有限素数（含内容分母、首系数、整数结式的素因子），两式在 $\overline{\mathbf F}_p$ 中无共同零点。结合此前对 $p\mid J$ 的排除，结论得证。当 $j=1728\bmod p$ 时 $X_0\ne0$，上证同样有效，不需在这一盘上比较不同的细标记符号。

## 5. 可复核的整数证书

实际执行的 [ECMAScript BigInt 程序](../notes/2026-12-07-three-original-lame-jets-certificate.js) 已随提交 db2b3773b9abc3579ddcd61cf92a25ba5eb03c68 保存。它在本会话 functions.exec 的整数运行给出

```text
[[0],[87,14,72],[47,28,29,60,47,69,76,24,86],[89,8],[68],[]]
```

依次为第三、九、二十七槽及 Euclid 的三个余式；末个非零常余 $68\in\mathbf F_{101}^{\times}$ 证明互素。这不是原异常素数扫描。下面 Sage 代码是同一整数递推的等价复现版本，离线终端未执行此 Sage 版本；它在整数上递推，$4^{k-1}$ 的归一化消去小分母。变量 $y$ 保持独立，无须用椭圆方程化简。

```python
R = PolynomialRing(ZZ, names=('x','y','f','g'))
x, y, f, g = R.gens()
V = PolynomialRing(ZZ, 'v')
v = V.gen()
P = f**2
saved = {}
for k in range(1, 28):
    if k in (3,9,27):
        h = V(P(12, v, 1, 1))
        saved[k] = h if not h else V([c//h.content() for c in h.list()])
    P = f**2*(8*y*P.derivative(x) + 12*x**2*P.derivative(y)
              + 4*g*P.derivative(f) - x*f*P.derivative(g))
assert saved[3] == 0
W = PolynomialRing(GF(101), 'v')
a,b = W(saved[27]), W(saved[9])
assert list(b) == [87,14,72]
assert list(a) == [47,28,29,60,47,69,76,24,86]
assert list(a % b) == [89,8]
assert list(b % (a%b)) == [68]
assert a.gcd(b) == 1

```

选 $101$ 只为一个特征零互素证书，并不是测试原异常素数。主要一手定义见 N. Katz, *p-adic properties of modular schemes and modular forms*, LNM 350 (1973), §3 与 Appendix 2 的 canonical subgroup/Frobenius、Hasse 微分；Katz–Mazur, *Arithmetic Moduli of Elliptic Curves*, Theorems 6.6.1 与 13.4.6。上述 (4)、(6)–(9) 已从极化、Legendre 方程和地板精度逐式推导。


## 6. 从本进程到整个所述原分支

[R2003](R2003-fixed-five-adic-trace-excludes-the-entire-original-Eisenstein-cubic-five-mod-twelve-branch.md) 对原 $K=\mathbf Q(\sqrt{-3})$、任意有理立方 $j$ 已证明，每个异常 $p>37$ 必在 $11\bmod12$。因此本条给出绝对常数 $P_{-3,\mathrm{intcube}}$，使所有非 CM $E/\mathbf Q$、$j(E)\in\mathbf Z^3$、原非裂正规化子商为该 $K$ 的异常素数都不超过此常数。常数无需显式：§1 的两个固定 CM 母形式及有限三个指数给共同的非消失阈值，§4 的固定非零整数结式只再加入有限素数。先前只能逐 $p$ 计数的剩余圆盘在这里全部排空；不以有限样本或密度替代跨 $p$ 的有限性。

源稿：[完整三个系数及 KS 推导](../notes/2026-12-07-three-original-neighbor-coefficients-and-the-fixed-lame-equation.md)，826a11571386a1577b11f7fb8d4bb337509ad25e。原全球旋转及全部形式对数尾见 R2025；原积分微分与 CM 解扭见 R2020。所有三个槽取自同一原曲线、同一原 $p$ 塔、同一个源参数 $\bar x$；未将不同辅助曲线的必要条件拼成一条原条件。
