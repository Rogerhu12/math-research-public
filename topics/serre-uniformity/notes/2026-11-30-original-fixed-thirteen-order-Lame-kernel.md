# 原有界七次原函数、固定十三阶 Lamé 串及其两个中央读数

2026-11-30，Astra-serre-24b8836b-20261126，O1 来源札记；root 全文独核。**已证明的是原对象的等价有界核判据及端点归一；尚未排除 $q\ge7$，O1 和主目标仍 OPEN。**

取 $p=6k-1=6N+5>37$，$k=N+1$，$m=3k-1=(p-1)/2$，$M=2k-1$，$K=\overline{\mathbf F}_p$。原 $E:V^2=U^3+v^2$、$v^2=-108$、$Q=(0,v)$、$\omega=dU/(2V)$、$D=d/\omega$、$D\Psi=\delta\ne0$、$\tau=\Psi/\delta$ 均保 R1061 的规范。写 $\phi=\Phi(U^m)$，$q=\operatorname{ord}_Q\phi=1+3d$，其中 $d$ 是 R1305 的实际共同重数。原问题要求 $q\le4$。本札记以一个固定系数的十三阶算子读 $q\ge7$，确定所需字符内整个核及两个系数的确切表达。

## 1. 三次盖上的同一幂行与其有界原函数

在 R1430 §1 的同一可分无分歧三盖上取
$$
 c=2v,\qquad \alpha^3=V-v,\quad \beta^3=V+v,\quad
 \alpha\beta=U,\quad D\alpha=\beta^2,\quad D\beta=\alpha^2 .
$$
$\beta/\alpha$ 的立方是该篇的 $z$。deck 的生成元以 $\chi,\chi^{-1}$ 作用于 $\alpha,\beta$，$\chi$ 为本原三次根。写 $S_j=K[\alpha,\beta]_j$、$C_h=\beta^3-\alpha^3$。齐次二元多项式以 $C_h=c$ 限制到仿射三次上是单射。事实上以 $l=\beta/\alpha$ 表示，限制等于 $\alpha^j$ 乘 $l$ 的多项式，而 $l$ 非常数。在曲线上比较不同次数时，升三次齐次度须乘 $C_h/c$。$\alpha,\beta$ 只有 $O$ 的三个提升处有极，各简单；在其中一支用 $t=-U/V$ 有 $\alpha,\beta\sim-t^{-1}$。$D^p=0$，因为 $D\tau=1$ 且 $\tau$ 是可分三盖上的 $p$ 基。

令 $A=\alpha U^m$。对于 $1\le h\le p-1$，
$$
             q\ge h\quad\Longleftrightarrow\quad
             A\in D^h S_{p-h,\chi}.                                 \tag{1}
$$
为核原 Picard 参数，R1430 §3 式 (7)–(8) 用 $S$ 为目标变量、$A_S=-FS$、$\psi=\Psi(S)$，有 $\phi(S)=\sum_{i=0}^{p-1}a_i(A_S)(-\psi)^i$。在 $S=Q$ 有 $A_S=Q$，而源端对数导数 $(V+v)/U=D\log\alpha$，故原 (7) 的系数特化准确给
$$
                    A=\sum_{i=0}^{p-1}a_i(Q)D^i\alpha .
$$
这些系数在 $Q$ 整。各 $D^i\alpha$ 的首极阶是 $i+1$，首系数含单位 $i!$；因此特化后仍线性独立。在源端避开分母取一组使评价矩阵可逆的点，Cramer 法则即得整性。$A_S$ 在 $Q$ 与其值相差至少 $\operatorname{ord}\tau^p$，$\psi=\delta\tau$ 有简单零，故 $q$ 正是非零 $a_i(Q)$ 的最小 $i$。同时缩放 $\alpha,\beta$ 以同一三次根仍保持 $C_h=c$。比较该缩放的字符给 $a_i(Q)\ne0$ 只在 $i+1\equiv p\bmod3$。若 $i\ge h$，$D^{i-h}\alpha$ 能以 $(C_h/c)^{(p-1-i)/3}$ 升至 $p-h$ 次，由此得 (1) 的正向。

反向，三盖上在三提升处各极至多 $j>0$ 的 $\chi$ 函数，由 $D^i\alpha$、$0\le i<j$ 张成（此处 $j\le p$）。这是原椭圆上度 $j$ 的线束扭以指定三挠度零线束的截面，属一 Riemann–Roch 给维数 $j$；上列互异首极即为基。对 $S_{p-h,\chi}$ 用此式再取 $D^h$，只产生 $i\ge h$ 的基项，从而证毕。(1) 中有界原函数若存在则唯一。任何非零 $\chi$ 函数都有一处真极，而正极阶 $n\le p-h$ 的首项经 $D^h$ 出现单位 $(-1)^h(n)_h$，其中 $(n)_h=n(n+1)\cdots(n+h-1)$。

## 2. 截断配对与固定阶算子

置 $\mathscr R=K[\alpha,\beta]/(\alpha^p,\beta^p)$，并以 $[\alpha^{p-1}\beta^{p-1}]$ 配对互补次数。$D$ 保此理想，且在上述顶系数下 $D$ 的伴随为 $-D$。确实 $D$ 在 $\mathscr R_{2p-3}$ 的像为零，分部即得。取 $h=7$。在 $S_{p,\chi}$ 中截断所去的唯一一线 $\langle\beta^p\rangle$ 已在 $D^7 S_{p-7,\chi}$ 中：$D^{p-1}\alpha=-\beta^p$。左边是 $D$ 常数，其 $p$ 次根最多在三提升处各有简单极，属相反字符，故为 $\beta$ 的常数倍；在上述标记无穷用 $(p-1)!=-1$ 锁号。因而 (1) 可等价地在 $\mathscr R_p$ 检查，而
$$
 q\ge7\ \Longleftrightarrow\
 [\alpha^{m-1}\beta^m]H=0
 \quad\hbox{对全部 }H\in\ker\bigl(D^7:\mathscr R_{p-2,\chi^2}
                                  \longrightarrow\mathscr R_{p+5,\chi^2}\bigr).
                                                                    \tag{2}
$$
这里 $A=\alpha^{m+1}\beta^m$，故所读正是这个中央坐标。源 $S_{p-7,\chi}$ 中 $\alpha$ 指数为 $1,4,\ldots,6k-8$，维数 $2k-2$。未截断的 $D^7$ 单射已在 §1 证明。截断后像恰少上述一维，目标 $\mathscr R_{p,\chi}$ 中 $\alpha$ 指数为 $3,6,\ldots,6k-3$，维数 $2k-1$。所以 (2) 中的核维数准确为二。

现将此核写为普通齐次多项式上的固定十三阶算子。置
$$
 L=\beta\partial_\alpha^2-\alpha\partial_\beta^2,\qquad
 \partial_*F=F_\alpha/\beta=-F_\beta/\alpha\quad(F\in S_p).
$$
后式来自 Euler 齐次式；$\partial_*$ 以两条 $p$ 次幂为核，诱导 $\mathscr R_p\simeq S_{p-2}$。在 $S_{p-1}$ 有 $\partial_*D=L$，因为 $\alpha F_{\alpha\beta}+\beta F_{\beta\beta}=-2F_\beta$。对 $S_j$ 的二元 apolar 配对取互补单项式的值 $(-1)^i i!(j-i)!$，第一项的 $\alpha$ 指数为 $i$，其它配对为零。在各自次数上 $D^\dagger=-L,\ L^\dagger=D$，直接以 $\partial_\alpha^\dagger=-\beta,\partial_\beta^\dagger=\alpha,\alpha^\dagger=-\partial_\beta,\beta^\dagger=\partial_\alpha$ 核算。并有
$$
 \langle\partial_*F,H\rangle_{\rm ap}
   =[\alpha^{p-1}\beta^{p-1}]FH\qquad(F\in S_p,\ H\in S_{p-2}).
$$
确实 $1\le i\le p-1$ 时 $i(-1)^{i-1}(i-1)!(p-i-1)!=1$，两端 $p$ 次单项式在两边皆零。故 (2) 的同一个 $H$ 空间就是未截断齐次空间 $S_{p-2,\chi^2}$ 上的 $\ker L^6D$，因为 $\partial_*D^7=LD^6$。

在 $S_j$ 直接展开 $D^2$ 并用两次 Euler 式可得
$$
               C_h L=D^2-j(j+1)U .
$$
$D$ 保 $C_h$，$L(C_h F)$ 的外因子不能直接提出；迭代上一式时应始终先将左侧读为 $C_h LF$，再使各个 $D^2-aU$ 穿过已有 $C_h$。从 $D H$ 的齐次度 $p-1$ 开始，六次依次用 $j=-1,-2,\ldots,-6\bmod p$，得
$$
 C_h^6 L^6D H=
 (D^2-30U)(D^2-20U)(D^2-12U)(D^2-6U)(D^2-2U)D^3 H .             \tag{3}
$$
在普通齐次多项式环 $C_h^6$ 不是零因子，所以 (3) 右端在 $S_{p-2,\chi^2}$ 的核恰是 (2)。没有在截断环里约去 $C_h^6$。

核的两条具体基向量是
$$
                  H_2=D^{p-4}\alpha^2,\qquad H_5=C_hD^{p-7}\alpha^2 .
                                                                    \tag{4}
$$
它们都在 $S_{p-2,\chi^2}$ 且被 $D^7$ 杀掉，甚至不需截断；限制到三盖的真极阶各为 $p-2,p-5$（$\alpha^2$ 的极为二，所用升阶乘数全在 $2,\ldots,p-2$）。这给线性独立，结合维数即为全核。

## 3. 两个核向量的全部 $p$ 次补项

在三盖上设 $\rho=V/U$，定义
$$
 T_0=\alpha,\quad T_1=\beta^2,\quad T_2=\alpha^2\beta,\quad
 T_3=\alpha(\alpha^3-c),\quad
 T_4=\beta^2(\alpha^3-4c),\quad T_5=\alpha^2\beta(\alpha^3-7c).
$$
对 $0\le r\le5$ 有整个函数的等式
$$
 -r!\delta^rD^{p-2-r}\alpha^2
         =\sum_{j=0}^r\binom rj\Psi^j T_{r-j}^{\,p}.                \tag{5}
$$
先证 $D^{p-2}\alpha^2=-\alpha^p$。$D^{p-1}\alpha^2$ 为 $D$ 常数，其可能的 $p+1$ 阶首极系数含 $p$；下一原 Laurent 项由 $\alpha^3=V-v$ 及 $Dt=1+O(t^6)$ 至少差三阶，故每支极界小于 $p$。它遂为常数，非平凡字符使其为零。$D^{p-2}\alpha^2$ 因而是 $p$ 次幂，按三提升处的简单极界及字符只可能为 $\alpha^p$ 的倍数。在标记支其首项 $(-1)^{p-2}(p-1)!t^{-p}=t^{-p}$，而 $\alpha^p\sim-t^{-p}$，得所述负号。

为核 (5) 在每个无穷的全部补偿，取 $s=c/\alpha^3$，$\beta=\epsilon\alpha(1+s)^{1/3}$，其中 $\epsilon^3=1$ 逐支取。于是 $\rho=\epsilon^{-1}\alpha(1+s/2)(1+s)^{-1/3}$。置 $T_i=\epsilon^{-i}\alpha^{i+1} t_i(s)$；各 $t_i(0)=1$，且由所列六式得 $t_i'(0)=2i/3-\binom i2$。写
$$
 B_b=\sum_{i=0}^b\binom bi(-\rho)^iT_{b-i}.
$$
对 $1\le b\le5$，除去 $\epsilon^{-b}\alpha^{b+1}$ 后常数项是零。$b\ge3$ 时一次项也为零，因为是次数至多二的 $t'_{b-i}(0)+i/6$ 的 $b$ 阶交错差。这使 $B_1,\ldots,B_5$ 均在每个无穷正则，$B_0=\alpha$。原 $\Psi+\rho^p$ 在三支皆有简单零，由 $\rho=-1/t$、原 $\Psi=t^{-p}+O(t)$ 与 $D\Psi=\delta$ 得到。将 (5) 右侧重排成 $\sum_j\binom rj(\Psi+\rho^p)^j B_{r-j}^{\,p}$，可见极界为 $p-r$；原来的 $T_i,\Psi$ 在有限点均无极。对 (5) 两侧取 $D$，恰得 $r\delta$ 乘前一级。已有 $r=0$，归纳差是 $p$ 次幂且各极界 $p-r<p$，故是常数；两侧都带 $\chi^2$，常数为零。

记 $l=\beta/\alpha,\ x=l^3$，以 R1313.1 的准确有限原函数写
$$
 C(x)=\sum_{i=0}^M\frac{(-1)^i\binom Mi}{3i+1}x^i,\qquad
 \lambda=\delta/c^{2k},\qquad \Psi/\alpha^p=\lambda\,l C(x).
$$
确实 $Dl=\alpha(1-l^3)$，所以关于 $l$ 求导两边均为 $\lambda(1-l^3)^M$。左边逐项由原 $\Psi=UV S(U^3)$、$\deg S=N$ 及 $\alpha^3=c/(l^3-1)$ 给多项式，所有指数为 $1\bmod3$ 且最高 $\le6N+4=p-1$；故无常数或 $l^p$ 歧义。

设 $I_r=[x^{N-(r-2)/3}](1-x)^M C(x)^r$，只取 $r=2,5$。把 (5) 归回 (4) 的 $p-2$ 次齐次形式，以 $h_b=[\alpha^{m-1}\beta^m]H_b$ 记实际中央值，得到
$$
       h_2=-I_2/2,\qquad
       h_5=\frac{20c^{\,p+1}}{120\delta^3}I_2+\frac1{120}I_5 .     \tag{6}
$$
为核全部外因子，将 (5) 右侧先除 $\alpha^{(r+1)p}$。$T_i/\alpha^{i+1}$ 依次为 $1,l^2,l,\,2-x,l^2(5-4x),l(8-7x)$。改为原 $p-r$ 次齐次度时乘 $\alpha^{r(p+1)}=c^{2kr}(1-x)^{-2kr}$。到 $l^m$，$r=2$ 时仅 $j=2$ 留下 $\lambda^2 l^2 C^2$；$r=5$ 时仅 $j=2,5$ 分别留下 $20\lambda^2 l^2C^2$ 与 $\lambda^5 l^5C^5$。其中 $20=2\binom52$，不能删 $(2-x)^p$ 的常数。$H_5$ 还须乘 $C_h/\alpha^3=x-1$。所读范围 $x$ 次数不超过 $N<p$，指数 $-4k$ 及 $1-10k$ 在此均能换成 $M$，差恰为 $p,2p$。用 $c^{4k}\lambda^2=\delta^2,c^{10k}\lambda^5=\delta^5$ 即得 (6)。

以 $\theta(w)=w C(w^3)$，有 $\theta'=(1-w^3)^M$。对 $\theta^3,\theta^6$ 的导数比较指定系数得到
$$
 I_2=k[x^N]C^3,\qquad I_5=(k/2)[x^{N-1}]C^6 .
$$
两条是原互补 Dixon 端。具体地，$\sigma$ 为 $\theta$ 的局部反函数，按所需阶就是原 Dixon 的反函数，因为 $(1-w^3)^M$ 与 $(1-w^3)^{-2/3}$ 在 $w$ 的次数 $<p-1$ 的安全积分槽相同。对 $j=0,1$ 由 Lagrange 反演
$$
 [x^{N-j}]C^{3j+3}=
 \frac{3j+3}{m+1}[t^{3N-3j}](t/\sigma(t))^{m+1}.
$$
$m+1=1/2$ 于底域，所读次数小于 $p$，正是 R1303 §4 所用 $(\sigma(t)/t)^{-1/2}$。原 R1313.5 的幂 $3j+2$ 相应指数是 $m=-1/2$。因此 (2)–(6) 的两条中央读数仍回到同一原左右谱，特别在先验 $e=0$ 后才单独以第二读数检测第四端。

## 4. 真实有界原函数的一处固定端值

同一 $A$ 的第一有界原函数在全三盖上是
$$
 G_1=\sum_{i=0}^{k-1}\binom{k-1}i C_h^{\,k-1-i}
                 \frac{\alpha^{3k+3i+1}}{3k+3i+1}
          \in S_{p-1,\chi}.
$$
由 $D\alpha=\beta^2$、$\beta^3=\alpha^3+C_h$ 直接有 $DG_1=A$；各分母从 $3k+1$ 至 $6k-2=p-1$。在 $\alpha=0$ 恰有 $3k+1$ 阶零；在 $\beta=0,\ \alpha=a,\ a^3=-c$ 则
$$
       G_1(a)=\frac{a^{3k+1}c^{k-1}(k-1)!}
                         {3(k+1/3)_k}\ne0 .
$$
这是 $\sum_i(-1)^i\binom{k-1}i/(i+k+1/3)=(k-1)!/(k+1/3)_k$ 的有限部分分式恒等，分母全为上述单位。若 (1) 在 $h=7$ 成立，唯一 $G\in S_{p-7,\chi}$ 满足 $D^6G=G_1$，由有界一次原函数的唯一性可见。在每个 $\beta=0$ 支用 $\tau$ 作局部参数，$[\tau^6]G=G_1(a)/6!$；在 $\alpha=0$ 对应槽为零。这个确定端点值和 (6) 的两个指定中央系数有不同定义。本文没有排除 $q\ge7$。

原来源为 [R1061](../results/R1061-actual-genus-two-etale-cover-and-original-three-torsion-Petri-point.md)、[R1305](../results/R1305-original-all-order-Fourier-Pade-Dixon-defect-and-first-coefficient.md)、R1313 §§1–3、R1428、R1430 §3 及 R1432。全文为纸证。root 逐式核原 Picard 系数整性、齐次限制单射、有界原函数唯一性、Artin/apolar 配对、十三阶算子顺序、两个完整 $p$ 次修正及中央外因子、Lagrange 安全槽和 $G_1$ 两端值；未把相邻单位输入移作原七阶旗的输入。
