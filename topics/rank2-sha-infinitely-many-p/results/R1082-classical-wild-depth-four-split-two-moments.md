# R1082：超奇异研究p的迹零格深四与分裂CM完整两矩

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

本节把[研究p²单位starter](R1082-classical-study-prime-squared-unit-starter.md)的原全局必要条件变成精确局部格条件，并在p分裂K−7时写成同一原微分的两条整除。**两个指定读者的无穷p非零仍待证。** 高度2的形式log、完整p−1驯轨及Frobenius修正都在提取系数前保留。

Keep the original optimal map $\phi:X_0(389)\to E=389\mathrm{a}1$, the oriented class-number-one CM point $x_0$ of $K=\mathbb Q(\sqrt{-7})$, and $\phi(x_0)=O$. Let $p\ge7$ be a good supersingular prime of $E$, away from the fixed bad discriminants. Write $\epsilon=(D_K/p)$, and let $P$ be the sum of the complete tame orbit of order $p-\epsilon$ of a cyclic conductor-$p^2$ point above $x_0$. Its field is the degree-$p$ ring-class subfield. The preceding starter proof gives $NP=0$, and its usual Selmer obstruction forces $P\in(\sigma-1)^2M$ in the global norm-zero Mordell–Weil lattice. We give an exact local test for this consequence.

## 1. The trace-zero lattice at either type of CM reduction

At a place of $K$ above $p$ put $F=K_v$, and let $L/F$ be the degree-$p$ completion. Here $F$ is unramified of degree one or two. Ring-class reciprocity identifies the inertia quotient with the wild part of the units modulo $p^2$ and scalar units (in the split case use the ratio of the two components). It is nontrivial on the first unit group and trivial on the second, so $L/F$ is totally ramified with its unique lower and upper break $1$. Write $X=\sigma-1$ for a generator, $v_L(\mathfrak m_L)=1$ and $k$ for the finite residue field.

The residue group of $E$ has order $p+1$ or $(p+1)^2$. The $p$-completion therefore identifies with the formal group. Its logarithm is a filtered isomorphism from $E_1(L)$ onto $\mathfrak m_L$, also at the first layer where $v_p=1/p$. Indeed put $\omega=\sum_{n\ge1} b_{n-1}z^{n-1}dz$, with $b_0=1$, in an integral parameter. Supersingularity gives $C(\bar\omega)=0$. The local coefficient formula for Cartier gives $p\mid b_{n-1}$ whenever $p\mid n$. Thus the coefficient of $z^n$ in the logarithm has valuation at least $-\max(0,v_p(n)-1)$. For $n\ge2$ one has
$$
n-1>p\max(0,v_p(n)-1).
$$
For $v_p(n)\ge2$ this follows already from $p^e-1>p(e-1)$. The nonlinear part of the logarithm is consequently strictly contracting for differences on $\mathfrak m_L$, by factoring $z^n-w^n$; it preserves each successive congruence with first coefficient one. Iteration in the complete valuation ring gives the claimed bijection on every ideal. This argument allows all heights of coefficients beyond $p^2$. The construction commutes with Galois and with the norm and trace.

Put $A=\ker(\operatorname{Tr}_{L/F}:\mathfrak m_L\to F)$. Then
$$
 A\subset\mathfrak m_L^2,\qquad XA=A\cap\mathfrak m_L^3,\qquad X^2A=A\cap\mathfrak m_L^4.                 \tag{1}
$$
The different exponent is $2(p-1)$ by the ramification groups. Dualizing fractional ideals by the inverse different gives $\operatorname{Tr}\mathfrak m_L^i=\mathfrak m_F^{\lfloor(i+2p-2)/p\rfloor}$. For $i=1,2$ this is $\mathfrak m_F,\mathfrak m_F^2$. The induced surjection between one-dimensional residue spaces is an isomorphism, which proves the inclusion. For $i=2,3,4$ all three trace ideals equal $\mathfrak m_F^2$. Thus $A$ maps onto $\mathfrak m_L^2/\mathfrak m_L^i$ by subtracting a correction in $\mathfrak m_L^i$ with the same trace. On the other hand $\mathcal O_F[\sigma]$ acts on $A$ through the DVR $\mathcal O_F[\zeta_p]$. Its rational span is the nontrivial component of the regular representation, so $A$ is free of rank one over this DVR. Hence $[A:X^j A]=|k|^j$. The break gives $X\mathfrak m_L^i\subset\mathfrak m_L^{i+1}$. The indices now prove (1). Extending the unramified ground ring preserves these statements by flatness and the same integral basis. In particular the original global bad condition forces $v_L(\log P)\ge4$.

## 2. The complete split CM orbit

Suppose $p$ splits in $K$. The domain elliptic curve at $x_0$ is ordinary and its canonical lift has the original CM order. Over $W=W(\overline{\mathbb F}_p)$ use Serre–Tate parameters $x=1+s$ at this lift and compatible parameters at its first and second canonical quotients. Transport the prime-to-$p$ subgroup of order $389$. The two horizontal quotients of $x_0$ correspond to the two prime ideals over $p$; each is principal and its identification with the original curve carries the ideal-defined $389$ subgroup to itself. Thus both horizontal quotients equal the same oriented modular point $x_0$. This statement identifies centers, while the parameters on the three disks retain their transported frames.

In these frames the canonical map sends $x$ to $x^p$. The other $p$ quotients from the middle curve at $x^p$ are the first-chart curves at $\xi x$, for $\xi^p=1$. These statements follow from the functoriality equation for the Serre–Tate pairing, transporting the étale generator along connected quotient and using the dual map on the second generator. An endomorphism $a\in\mathcal O_K$ lifts if and only if $x^{a_v-a_{\bar v}}=1$. Thus the exact order-$p^2$ roots are precisely the drawn conductor-$p^2$ CM points in this disk. There are $p(p-1)$ of them, the full orbit by ring reciprocity. Choose a primitive root $\zeta$ corresponding to the chosen starting point. Its true tame translates are $\zeta^d$ for all Teichmüller classes $d\in\Delta=\mu_{p-1}\subset\mathbb Z_p^\times$. This description over the completed unramified ring allows arbitrary original unramified frame. It does not force an auxiliary normalization of either horizontal differential. These parameter and endomorphism assertions use Katz, *Serre–Tate Local Moduli*, Theorem 2.1(i–iv), especially the equation of part (iv). https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf

Write $G_i(s)=\log_E\phi_i(1+s)$ for the three charts, $D=(1+s)\partial_s$ and $g_i=DG_i\in W[[s]]$. All $G_i(0)=0$. Consider the corrected series
$$
 B(s)=G_0(s)+p^{-1}G_2((1+s)^{p^2}-1).
$$
It belongs to $W[[s]]$. In fact, in the integral formal group the sum $[p]\phi_0+\phi_2\circ\Phi^2$ reduces identically to $O$: the canonical quotient on the special fiber is relative Frobenius, the map $\phi$ is defined over $\mathbb F_p$ after reduction, and Frobenius squared on the target $E$ is $[-p]$. The parameter of this formal group sum lies in $pW[[s]]$. Its logarithm divided by $p$ is integral, since each coefficient of the formal logarithm has valuation at least $-v_p(n)$ at degree $n$. This also accounts for the nonlinearity of the two summands in $B$. The true $T_p$ relation and $a_p(E)=0$ give
$$
 \sum_{\xi^p=1} B(\xi(1+s)-1)=0 .
$$
Indeed the sum of the $G_0$ terms is $-G_2((1+s)^{p^2}-1)$ by the complete neighbor relation on the middle chart. The relation holds as a map to $E$ since the possible cusp constant is zero (the cusp at infinity maps to $O$ and all its $p$-quotients do also). At every level-$p^2$ root the correction itself vanishes.

Let $\mu$ be the bounded $W$-valued measure with Amice transform $B(s)=\int (1+s)^x\,d\mu(x)$. This is integral power-series/measure duality, equivalently the decomposition into the $p^n$ summands $(1+s)^a W[[(1+s)^{p^n}-1]]$ at each finite level. The preceding $p$-root sum kills the entire restriction to $p\mathbb Z_p$; the total mass is $B(0)=0$. At $\zeta$ the measure therefore has support in the units. Let $\sigma(\zeta)=\zeta^{1+p}$, $\eta=\sum_{d\in\Delta}\zeta^d$, and $j(x)\in\{0,\ldots,p-1\}$ be determined by $x/[x]\equiv(1+p)^{j(x)}\pmod {p^2}$. These conventions label the inertia action after unramified base change. Reversing reciprocity changes the labels but preserves the resulting filtration. The physical full sum is exactly
$$
 \log P=\int \sigma^{j(x)}\eta\,d\mu(x).
$$
The element $\eta-(p-1)$ is a uniformizer of the tame-fixed degree-$p$ extension: in $t=\zeta-1$, the binomial sum at positive degrees below $p-1$ vanishes modulo $p$, and at degree $p-1$ its residue is $-1/(p-1)!$. This follows by summing the polynomial $\binom{d}{a}$ over $\mathbb F_p^\times$. Constant and lower terms divisible by $p$ have $t$-valuation at least $p(p-1)$. Write $z=\eta-(p-1)$. The unique break gives $\sigma z=z+cz^2+O(z^3)$ with $c$ a residue unit lifted to $W$. Its action on $Xz$ then gives $X^2z=2c^2z^3+O(z^4)$. Thus $X\eta$ and $X^2\eta$ have exact valuations $2,3$, respectively, and $X^3\eta$ has valuation at least four. Expanding the finite integer power $(1+X)^{j(x)}$, with the constant killed by the zero total mass, gives
$$
 \log P\equiv X\eta\int j\,d\mu+
 X^2\eta\int\binom{j}{2}\,d\mu\pmod{\mathfrak m_L^4}.
$$
Consequently its two moments must both vanish modulo $p$ exactly when the local point is in $X^2\ker N$. This assertion follows from their distinct filtration degrees and the unramified coefficient ring; the size of the full tame orbit has not been divided away.

Finally the integral function $(x^{p-1}-1)/(p(p-1))$ reduces to $j(x)$ on the support. Its square reduces to $j(x)^2$ there. Therefore the two conditions are equivalently
$$
 D^{p-2}g_0(0)\equiv0\pmod {p^2},\qquad
 (D^{2p-3}g_0-2D^{p-2}g_0)(0)\equiv0\pmod {p^3}.                 \tag{2}
$$
Indeed the unreduced moment expressions are $((D^{p-1}-1)B)(0)/(p(p-1))$ and $((D^{p-1}-1)^2B)(0)/(p^2(p-1)^2)$. Passing from the square moment to $\binom{j}{2}$ keeps the first moment and uses the unit $2$. The derivative of order $n\ge p-1$ of the second term in $B$ at the center is $p^{2n-1}D^{n-1}g_2(0)$, so it vanishes at both displayed precisions. This last simplification is made only after the integral measure and its support were established using the whole correction. Failure of (2) at the specified prime rules out the original full-Sha obstruction. Proving such failure for infinitely many primes still requires a nonvanishing argument for these actual moments.

## Root checks on integrality and the two moments

The inverse-different identity used in (1) follows directly from
\(\operatorname{Tr}(\mathfrak m_L^i)\subseteq\mathfrak m_F^j\) if and only if
\(\mathfrak m_L^i\mathfrak m_F^{-j}\subseteq\mathfrak D_{L/F}^{-1}\).
Thus the largest such \(j\) is \(\lfloor(i+2p-2)/p\rfloor\). This proves the exact trace ideals and the two successive index comparisons without estimating an untraced point.

The root read Katz's original Theorem 2.1, including the necessary and sufficient pairing identity for lifting a homomorphism. The three Serre–Tate frames here are transported along the actual canonical quotients; their centers coincide as marked modular points, but their differential frames are not silently identified.

The integral measure gives two unconditional divisibilities before applying a bad-\(\Sha\) assumption:
\(p\mid D^{p-2}g_0(0)\) and
\(p^2\mid(D^{2p-3}g_0-2D^{p-2}g_0)(0)\).
The local \(X^2\) condition raises the two requirements by exactly one power of \(p\), as in (2). Neither the unit value of \(g_0(0)\) nor an isolated finite derivative substitutes for either of these complete moments.
