# A rational sequence with exponential real decay reads the exact original denominator at every sufficiently large ordinary prime without an opposite-unit assumption

Take the original $E:y^2=x^3+225$, $f=90$, and use the fixed Taylor pair $G,B_{\rm hol}$ of the [adjacent ratio](2026-12-13-a-single-low-weight-old-companion-gives-both-hypergeometric-coefficient-truncations-of-the-rational-adjacent-critical-ratio-at-the-moving-prime.md). Choose one old scalar $k\in K^\times$ such that $G_0=kG$ and $B_0=kB_{\rm hol}$ have rational germs in the rational invariant differential. Fix a sufficiently small nonzero rational $c$ and put
$$
       F=1+c\,x/y,\qquad H=\partial F/F,\qquad
       U_n=f\,\frac{\partial^{n-1}H(O)}{\partial^{n-1}G_0(O)}
                    \quad(n\ge7,\ n\equiv1\bmod6).
$$
These are true rational numbers. With some fixed $0<\rho<1$, $|U_n|\ll\rho^n$. For every sufficiently large ordinary split $p$ and every positive $n-1$ divisible by $p-1$,
$$
       v_p(\partial^{n-1}H(O))=0,\qquad
       v_p(U_n)=-v_{\mathfrak p}\big(\partial^{n-1}G(O)\big).          \tag{1}
$$
Either place $\mathfrak p$ above $p$ gives the same answer. In particular the exponent of $p$ in the reduced denominator of $U_p$ is exactly $v_{\mathfrak p}(J_{p-1})$, always at least two. Exponent two or three suffices for finiteness of the entire usual primary. This reads the original integer without the complementary condition on $b_{p-2}$.

The same sequence preserves the original higher-depth reading. Let $r_h=(p-2)p^{h-1}$. In $\mathbf Q_p$,
$$
      U_{r_h+2}\longrightarrow
            f\,\frac{\sum_{a\ne0}\theta(a)\partial H([a]S)}
                        {\sum_{a\ne0}\theta(a)\partial G_0([a]S)}
                     \ne0,\qquad
       v_p\left(\lim_h U_{r_h+2}\right)=-m.                           \tag{2}
$$
Here $S$ is a generator of the first connected line, $\theta$ its tautological Teichmüller character, and $m$ the valuation of the original positive-weight unit moment. This is an algebraic limit in $\mathbf Q(\mu_{p-1})$ under the indicated embedding. Simultaneous limits over any finite set with no member dividing another member minus one follow from the same CRT as for the [Hermitian Fourier quotient](2026-12-13-one-sequence-of-positive-rational-approximations-to-the-inverse-circular-period-converges-at-split-primes-to-actual-fourier-quotients-with-rational-hermitian-norm.md).

## A single reference for every split prime

At $O$, $x/y=-z+O(z^2)$, so $H(O)=-c$ is a nonzero rational number. For large $p$ the original invariant derivation on the special fiber satisfies $\partial^p=a_p\partial$. In characteristic $p$, conjugating $\partial$ by $F$ gives $\partial+H$. Its $p$th power equals $\partial^p+\partial^{p-1}H+H^p$, and also equals the conjugate of $\partial^p$. Therefore
$$
                    \partial^{p-1}H=a_pH-H^p.                         \tag{3}
$$
At $O$ this is $-c(a_p-1)$ modulo $p$. The point $(0,15)$ has order three, as its tangent $y=15$ has triple intersection there. At split $p\equiv1\bmod3$, $a_p\equiv p+1\equiv2\bmod3$. It cannot equal one, and for sufficiently large $p$ the Hasse bound excludes all other integers congruent to one modulo $p$. Since $p$ is ordinary, $a_p$ itself is also a unit. The restricted-power identity yields $\partial^{b(p-1)}H=a_p^{b-1}\partial^{p-1}H$ for all $b\ge1$. This proves the first equality in (1). The invariant derivation preserves the integral local ring and the fixed factors $k,f$ are units at all the primes in question. The second equality follows. For $n=p$ use the [ordinary CM rank and parity bound](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md).

The common rational normalization used here exists because conjugation sends $G$ to a fixed unit times $G$ in the rational invariant differential. Hilbert 90 gives $k\in K^\times$ clearing that scalar. The [pure principal part of $B$](2026-12-13-the-opposite-fourier-companion-has-one-pure-principal-part-and-every-lower-critical-weight-cancels-from-the-genuine-four-digit-formula.md) is $-fg_P\bar z/(A_\Lambda z)$, with the same residues as $G\,dz$. Complex conjugation with $z\mapsto\bar z$ therefore transforms $B$ by the same scalar up to a smooth polyanalytic constant. Oddness removes that constant. Its holomorphic germ after multiplication by $k$ has rational coefficients: the coefficients are over $K$ by the old rational remainder and the formal zeta, and are fixed by conjugation.

## Exponential decay and the original circular-period approximation

The zeros and poles of $F$ lie outside a fixed closed disc $|z|\le R$ with $R>|\Omega|/90$. Indeed $x/y$ is regular there for a suitable $R$ between the original shell and the nonzero two-torsion, and $|c x/y|<1$ on that disc when $c$ is sufficiently small. Cauchy's estimate gives $|\partial^jH(O)|/j!\ll R^{-j}$. On the other hand the [old lattice formula](2026-12-13-the-adjacent-critical-ratio-is-a-positive-rational-approximation-to-the-inverse-circular-period-and-reads-the-primitive-numerator-when-its-opposite-test-is-a-unit.md) gives $|\partial^j G_0(O)|/j!\asymp(f/|\Omega|)^j$ for $6\mid j$, since the unitary Euler product at $(j+1)/2$ tends to one. This proves the decay.

There are in fact two genuine positive rational sequences approaching the same circular-period constant. In the original $Q_n=\partial^{n-1}G_0(O)/((n-1)f\partial^{n-2}B_0(O))$ replace $B_0$ by $B_0+\partial H$ and call the result $Q_n'$. It is defined for all sufficiently large $n$ and
$$
                  (Q_n')^{-1}-Q_n^{-1}=(n-1)U_n .
$$
Thus $Q_n'$ also approaches $\sqrt3/(2\pi_{\rm real})$ exponentially and is eventually positive, while the normalized inverse difference is exactly the denominator test (1).

## The local limit

For any integral ordinary source $A$ with bounded measure $\nu_A$, $\partial^jA(O)=\eta^j\int x^j d\nu_A(x)$. The two differential periods cancel in $U_n$. For $j=r_h+1$, the power on units tends uniformly to $\langle x\rangle$ and the nonunit contribution goes to zero. The unit moment of $H$ is a unit itself: modulo $p$ it equals $\eta^{1-p}\partial^{p-1}H(O)$, by comparing on units and on nonunits. The corresponding moment of $G_0$ is nonzero and has valuation $m$. On the connected kernel the same finite Gauss factor converts each of these positive moments into its true weighted first derivative; it cancels in their ratio. This proves (2). Its field of definition follows since any change of primitive generator multiplies both derivative resolvents by the same root of unity. These local identities do not by themselves bound the reduced denominator exponents at infinitely many of the moving indices $n=p$.
