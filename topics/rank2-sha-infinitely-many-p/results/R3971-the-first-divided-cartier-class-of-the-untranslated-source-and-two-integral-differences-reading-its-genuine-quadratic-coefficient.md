# R3971 — The first divided Cartier class of the untranslated source and two integral differences reading its genuine quadratic coefficient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-first-divided-cartier-class-of-the-untranslated-source-and-two-integral-differences-reading-its-genuine-quadratic-coefficient.md)。以下保留全部证明正文。

# The first divided Cartier class of the untranslated source and two integral differences reading its genuine quadratic coefficient

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $D=d/dz$ for $dz=\omega=dx/(2y)$, and use the original rational elliptic function $G$ with $G(O)=0$. Its fixed simple-pole divisor $\Sigma$ lies on primitive $90$-torsion, with residues $r_U\in K$ given by the [physical old character](../notes/2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md). Let $p$ be a sufficiently large ordinary prime, $e=p-1$, and use the geometrically marked generator $\pi$ whose isogeny $\Phi=[\pi]$ reduces to Frobenius. Put $h=\bar\pi=p/\pi$. The reductions of $r_U$ belong to $\mathbf F_p$ at the chosen place. At the good ordinary fibre $D^p=\bar hD$, where $\bar h$ denotes reduction of $h$.

All assertions of integral boundedness below are on the $p$-adic formal completion of the good open $E\setminus\Sigma$. Pullbacks by $\Phi$ may have characteristic-zero poles at additional preimages of $\Sigma$; those entire tubes are removed here.

## A fixed divided Cartier class

In the special function field one has
$$
                   D^e\bar G-\bar h\bar G=-\bar G^p .                   \tag{1}
$$
The derivative of the left side vanishes, hence it is a $p$th power over a perfect residue field. At each old pole its order is $p$, and in a good parameter tangent to $\omega$ its leading coefficient is $(p-1)!\bar r_U=-\bar r_U$. Thus its $p$th root differs from $-\bar G$ by a regular function on the complete curve. This constant vanishes at $O$: the [original positive-weight and square comparison](../notes/2026-12-14-the-exact-cauchy-block-rank-of-one-original-elliptic-moment-matrix-at-all-macroscopic-ordinary-primes-and-a-divisibility-constant-of-twenty-four-log-two.md) gives $D^eG(O)\in p^2\mathcal O$, and $G(O)=0$. This proves (1).

The rational function $(D^pG-hDG)/p$ is integral on the old open. For the Cartier operator $C$ on differentials, (1) gives the exact identity
$$
                 C\left(\overline{\frac{D^pG-hDG}{p}\,\omega}\right)
                                  =-d\bar G .                         \tag{2}
$$
Indeed if $F\equiv H^p\pmod p$, write $F=\widetilde H^p+pL$ on the formal open. Then $C(\overline{dF/p})=C(H^{p-1}dH+d\bar L)=dH$. Here $F=D^eG-hG$ and $H=-\bar G$. In particular (2) is nonzero, by the original simple poles, independently of the quadratic coefficient at $O$.

## Integral global differences

Arithmetic Frobenius on the old torsion sends $U$ to $[\pi]U$ and fixes $r_U$. Hence the old character of this geometric $\pi$ is one; alternatively this follows from its Hecke normalization. The genuine distribution law gives
$$
                \frac1p\sum_{S\in E[\pi]}G(P+S)=h^{-1}G(\Phi P).
$$
Write $G^\times=G-h^{-1}\Phi^*G$ and
$$
            T_r=p^{-r}(D^e-h)^rG^\times \qquad(r\ge0).                \tag{3}
$$
Every $T_r$ is integral on the same formal open, and $C(\bar T_r\omega)=0$ globally in the special function field.

For a proof, complete after unramified extension so the ordinary formal group has its multiplicative Igusa parameter $X$. Uniformly in $P$ on the good formal open, translate by the formal point. The result $G(P+Z)$ is an integral series in $X$ over the completed coordinate ring, hence the Amice transform of a bounded measure there. Translation is defined formally because its reduction at $X=0$ stays on the open. Averaging over the connected kernel projects to the inputs $x\in p\mathbf Z_p$ by finite Fourier orthogonality. The displayed distribution therefore gives precisely the unit-input measure for $G^\times(P+Z)$. In the chosen marking $D$ acts on its moments as $bx$, for an unramified unit $b$ satisfying $b^e\equiv h\pmod p$ by $D^p=\bar hD$. Thus each application of $(D^e-h)/p$ multiplies that measure by the integral continuous function $(b^e x^e-h)/p$. This proves (3) by evaluating at $Z=O$; integrality descends to the original completed ring.

The output still has unit input, so $(D^e-h)T_r=pT_{r+1}$. For any rational function $V$ on the ordinary fibre one has
$$
             \big(C(V\omega)/\omega\big)^p=\bar hV-D^eV .
$$
To see this, use $C(\omega)/\omega=\bar h^{1/p}$, the differential Hasse invariant dual to $D^p=\bar hD$. Subtract a $p$th power from $V$ so that the resulting differential has Cartier zero and is therefore exact. On exact terms $D^e$ acts by $\bar h$, whereas it kills $p$th powers. The displayed identity now gives $C(\bar T_r\omega)=0$.

One can also integrate each $T_r$ any fixed number of times inside the integral completed ring. On its unit-support module $D^{-1}$ is the convergent operator
$$
       h^{-1}D^{e-1}\sum_{j\ge0}(-p/h)^j
                             \left((D^e-h)/p\right)^j .
$$
The convergence and integrality follow termwise from (3), and multiplication by $D$ telescopes. This is a consequence of unit support for every ordinary prime.

## The quadratic coefficient at the original point

For $1\le r<e$ consider the rational functions
$$
 H_r=p^{-r}(D^e-h)^{r-1}\big(D^eG-hG+\Phi^*G\big).
$$
They satisfy $H_r\equiv T_r\pmod {p^{e-r}}$ on the same open. Subtract the two definitions and commute $D$ through $\Phi^*$ using $D\Phi^*=\pi\Phi^*D$. The difference is
$$
        H_r-T_r=\frac{\pi^e}{h p^r}(D^e-h)^{r-1}\Phi^*(D^eG),
$$
whose last factor is integral there. In particular $C(\bar H_r\omega)=0$.

At $O$ the second correction reads
$$
                H_2(O)\equiv
             \frac{D^{2e}G(O)-2hD^eG(O)}{p^2}
             \equiv 2h\frac{D^eG(O)}{p^2}\pmod p .                   \tag{4}
$$
In the first congruence use $G(O)=0$ and the extra $\pi^e$ from differentiating a pullback. For the second, the true unit-input measure at $O$ has both mass and first logarithmic moment zero. The deleted Euler term at the two positive weights has valuation at least $e$. If $x$ is a unit then $x^{2e}-4x^e+3$ has, after integration, valuation at least three: write $x^e=\exp(e\log\langle x\rangle)$ and use the vanishing first logarithmic moment. (The constant and quadratic terms of this particular combination vanish pointwise.) Restoring the multiplier $b^e\equiv h$ and $D^eG(O)\in p^2$ gives the claimed congruence.

By the physical square comparison, a unit in (4) detects the original quadratic unit. A nonunit original coefficient gives $D^eG(O)\in p^4$; the physical value has even valuation below its Euler-error threshold. In particular a simultaneous excess of central order at all large ordinary primes would force the values in (4) to vanish at all their original points. The full Cartier image of $H_2\omega$ is already zero at every such prime, including the unit case. Thus this fixed divided Cartier class and the global integral primitives do not by themselves determine the indicated value at $O$.
