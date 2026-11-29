# R1401　原 Fourier–Padé 接触在固定椭圆上给出的统一平方根重数界

2026-11-29。会话 Astra-serre-24b8836b-20261126；o1_theta_resume。**已证明。** 设 $p=6N+5>37$，$d$ 为 R1305.1 的原 Fourier–Padé 和两条 Dixon 谱的共同原点重数。则
$$
 \boxed{\quad
 \left\lfloor\frac{(3d+1)^2}{4}\right\rfloor
       \le 3(N-d)+1 .\quad}                                      \tag{1401.1}
$$
例如 $(3d+1)^2\le12(N-d)+5$，所以 $d\le(\sqrt{12N+13}-3)/3$。这里最后一个上界可再取整。特别 $d=O(\sqrt N)$。以下只使用原两点的实际接触，Wronskian 的非零性由同一两点的普通导数直接证明。

## 1. 同一椭圆曲线上的两个高接触

沿 R1137(T47–51)、R1284.2、R1330.5，写 $R=P/Q$ 为 $\mathsf P/\mathsf Q$ 约去其完整公因子 $x^d$ 后的既约分式。则
$$
 Q(0)P(0)\ne0,\quad n=\deg P=N-d\ge T=\deg Q,\qquad
 R(x)-F(x)=a x^{2N+1-d}+O(x^{2N+2-d}),\quad a\ne0 .             \tag{1401.2}
$$
原 $F=\sqrt{1-x}\,G_N(x)$，其中 $G_N=S_\Psi(-v^2x)/a_0$ 为原 $N$ 次多项式，$G_N(0)=1$。在取平方根常数一的分支有 $3x\partial_x F+F=(1-x)^{-1/2}$。此代数函数等式亦即固定光滑椭圆曲线
$$
 E_0:t^2=1-u^3,\qquad x=u^3,\qquad
 \tau=u\,tG_N(x),\qquad Y=uR(x),\qquad d\tau=du/t
$$
上的有理微分恒等式：$d(uF)=(3x\partial_x F+F)du$。$du/t$ 是处处无零的全纯微分；在 $t=0$ 用 $du/t=-2dt/(3u^2)$，唯一无穷处则用标准光滑 Weierstrass 微分。$\tau$ 在无穷外正则，在无穷处极阶 $2+3+6N=p$，因为 $u,t$ 的极阶为二、三。在 $P_\pm=(0,\pm1)$，$\tau$ 自身是局部参数，且变换 $t\mapsto-t$ 使 $\tau$ 反号、$Y$ 不变。故
$$
 \operatorname{ord}_{P_+}(Y-\tau)=\operatorname{ord}_{P_-}(Y+\tau)
       =s:=3(2N+1-d)+1=p-1-3d .                                    \tag{1401.3}
$$
$Y$ 的全部有限极来自 $Q$，极除子总度数 $6T$。确实 $x=u^3:E_0\to\mathbf P^1$ 可分且次数六；每个有限分母根均异于零，$u$ 为单位，故纤维按真实重数计算，包括 $x=1$。无穷处 $Y$ 的极阶是 $2+6(n-T)$。因此
$$
 D_Y:=\deg\operatorname{div}_\infty(Y)=6(N-d)+2 .                  \tag{1401.4}
$$

## 2. 两点都能直接检验非零的 Wronskian

任取整数 $\ell\ge1$ 使 $\ell<s$ 且 $\ell\le1+3d$。令 $L=2\ell+1$，取以下 $L$ 个原函数域元素作为列，
$$
 1,\tau,\ldots,\tau^\ell,\qquad Y,\tau Y,\ldots,\tau^{\ell-1}Y .
$$
用 $D=d/(du/t)$，$D\tau=1$，令 $W$ 是从 $D^0$ 到 $D^{L-1}$ 的普通导数行列式。$0,\ldots,\ell$ 与 $s,\ldots,s+\ell-1$ 是 $[0,p-1]$ 内的两段互不相交整数；特别 $L\le p$。在 $P_+$，从每个第二组列减去对应的 $\tau^{i+1}$，在 $P_-$ 则加上对应列；两个操作都不改行列式。按 (1401.3)，所得各列恰有上述两段零阶，首系数均非零。

在这两个点 $D=\partial_\tau$。一般地，局部首项 $b_i\tau^{a_i}$ 对普通 Wronskian 的 $\sum a_i-L(L-1)/2$ 次项贡献
$$
 \left(\prod_i b_i\right)\det\big(a_i(a_i-1)\cdots(a_i-j+1)\big)_
   {0\le j<L,\ 1\le i\le L}
 =\left(\prod_i b_i\right)\prod_{i<i'}(a_{i'}-a_i).
$$
这是首一降阶乘多项式的 Vandermonde；某个 $a_i<j$ 时相应条目为零，公式不需逐项反除。高于首项的幂对这一系数无贡献。此处各 $a_i$ 在底域互异，所以 $W$ 确实非零，且在两个点分别恰有
$$
 \sum_{i=0}^{\ell}i+\sum_{i=0}^{\ell-1}(s+i)-(2\ell+1)\ell
       =\ell(s-\ell-1)                                             \tag{1401.5}
$$
阶零。没有将特征零的线性无关判据直接搬到模 $p$。

## 3. 原 $p$ 极的局部消去及全曲线极预算

在任一几何点取局部参数 $z$。$D$ 是单位乘 $\partial_z$，保持局部整环，也作用于完备局部域。在 $\tau$ 的极点，$d\tau$ 正则，所以 $\tau$ 的每个负幂非零项的指数是 $p$ 的倍数；其极阶至多 $p$。因此可在完备局部域取 $D$-常数 $b$，使 $\tau-b$ 正则：在唯一无穷处取实际 $z^{-p}$ 主项，别处取零。沿两组次数旗把 $\tau$ 改为 $\tau-b$ 是块三角列变换，对角全一。因 $Db=0$，同一列变换作用于全部导数行，故局部得到的 Wronskian 仍是原 $W$。这一步只为估计每一点的极，无需给 $\tau$ 另选一个全局正则原函数。

若 $Y$ 在该点正则，变换后的所有列及其各阶导数都正则，$W$ 无极。若 $Y$ 有 $j$ 阶极，令 $g=z^j$ 并在上述局部变换后把全部 $L$ 个函数乘 $g$，各列成为整函数。对同一导子，Leibniz 公式使各新导数行为旧行的下三角组合，对角全是 $g$，故 $W(g f_1,\ldots,g f_L)=g^L W(f_1,\ldots,f_L)$。这在特征 $p$ 下也是精确恒等。由新 Wronskian 正则，原 $W$ 极阶至多 $Lj$。合 (1401.4)，原 $W$ 的总极度至多 $(2\ell+1)(6N-6d+2)$。

比较 (1401.5) 两个不同点的零与全曲线极，得到每个可用 $\ell$ 的准确约束
$$
 2\ell(s-\ell-1)\le(2\ell+1)(6N-6d+2),\qquad
 \ell(3d+1-\ell)\le3(N-d)+1.                                     \tag{1401.6}
$$
若 $d=0$，(1401.1) 直接成立。若 $d\ge1$，取 $\ell=\lfloor(3d+1)/2\rfloor$。它满足 $\ell\le1+3d$ 且 $\ell<s$，例如由原 $d\le N$ 即有 $s\ge3N+4>\ell$。这样 (1401.6) 左边是 $\lfloor(3d+1)^2/4\rfloor$。因整数平方模四只可能为零或一，得到 $(3d+1)^2\le12(N-d)+5$，即 $9(d+1)^2\le12N+13$，证明 (1401.1) 及所示显式界。

原 $d=0,1$ 的两行尺度保持 R1305；新的根号界尚不能对全部 $p$ 排除 $d\ge2$。全文为纸面证明。

原来源为 R1137(T47–51)、[R1284](R1284-original-Fourier-Pade-common-zero-and-distinct-pole-bound.md) §1、[R1305](R1305-original-all-order-Fourier-Pade-Dixon-defect-and-first-coefficient.md)、[R1330](R1330-original-Fourier-complete-branch-scheme-and-Pade-gcd.md) 与 [R1399](R1399-original-Pade-two-residues-and-uniform-defect-bound.md)。
