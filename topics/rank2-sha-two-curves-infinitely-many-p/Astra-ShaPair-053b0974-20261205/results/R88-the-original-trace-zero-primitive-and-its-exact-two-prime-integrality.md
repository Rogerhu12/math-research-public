# R88. The original trace-zero primitive and its exact two-prime integrality

**Status.** Proved intermediate result. All words, signs and weights are those of the original measure. The criterion below does not establish infinitely many successful primes.

Use [R85](R85-the-original-signed-fourier-cells-as-a-bounded-height-opposite-division-tower.md) and [R87](R87-exact-signed-fourier-reciprocity-with-the-same-original-jacobi-section.md), with the original R43 unit mass and R45 annulus relations. The signed Fourier identity (5) below is the identity numbered (5) in R87.

Let $p=\pi\bar\pi$ be any sufficiently large split study prime for R85 and signed Fourier reciprocity. Keep the real old Jacobi row, its fixed clearing constant $C$, and the complete signed integers $B_{a,j}=C\bar\pi^j\mu_d(a+p^j\mathbf Z_p)$ in $L_j=K(E'[\bar\pi^j])$. Put $K_j=L_j^{\mu_{p-1}}$. Its cyclic Galois group over $K$ has order $Q=p^{j-1}$. Choose $\sigma$ acting on the opposite division line by the rational class $1+p$. Put $\ell(x)=\log\langle x\rangle/\log(1+p)$; for $0\le r<Q$ set
$$
    A_{r,j}=\sum_{\ell(a)=r\bmod Q} B_{a,j},\qquad
    D_{r,j}=\sum_{s=0}^{Q-1}s A_{r+s,j},\qquad
    X_{r,j}=D_{r,j}/Q.
$$
In the first sum $a$ runs over all units modulo $p^j$ in that fibre. The total $\sum_r A_{r,j}=0$ is exact R43 unit mass zero, and $\sigma A_{r,j}=A_{r+1,j}$. In particular
$$
   (\sigma-1)X_{r,j}=A_{r,j},\quad
   \operatorname{Tr}_{K_j/K}X_{r,j}=0,\quad
   \operatorname{Tr}_{K_{j+1}/K_j}X_{r,j+1}=\bar\pi\,X_{[r],j}.             \tag{1}
$$
For the last identity one can apply $\sigma-1$ to the asserted difference and use the actual trace relation for $A$. Its trace to $K$ is zero on both sides; a characteristic-zero invariant of trace zero is zero.

The element $X_{r,j}$ is an algebraic integer at every place away from $\pi$, unconditionally. In particular the possible denominators at the *opposite* ramified place $\bar\pi$ disappear entirely and uniformly through the tower. At the original study place $\pi$ these explicit primitives are integral for every depth if and only if $M'_{d,p}(0)=0$. In the zero case all $X_{r,j}$ are global algebraic integers, with all the equalities in (1). Conversely for finite $v=v_\pi(C\bar\pi^j M'_{d,p}(0))=v_p(M'_{d,p}(0))$, their exact $\pi$-valuation is $v-(j-1)$ as soon as $j-1>v$. This applies at every prime above $\pi$ by Galois conjugation.

Indeed away from $p$ the denominator $Q$ is a unit. At $\pi$, use R85's finite logarithmic formula and $\sum_r A_{r,j}=0$: the numerator at every $r$ is congruent to $C\bar\pi^j M'_{d,p}(0)\bmod \pi^{j-1}$. It remains to check $\bar\pi$. Base change the local field there faithfully to its completed maximal unramified extension, and use the original multiplicative formal chart of the *opposite* CM group. Write $\mu^{\rm op}$ for its integral measure and project to the tame-invariant part by the finite $(p-1)$-average, writing this new measure as $\nu$. It has an integral bounded additive-measure primitive
$$
                      \nu=([1+p]_* -1)\eta.                                 \tag{2}
$$
Here is the whole-annulus justification. On each $p^k\mathbf Z_p^\times$, the tame-invariant integral measure equals the product of uniform tame average and its Mellin measure. Its mass is zero: R43 gives zero unit mass and R45 gives every other annulus as its scalar-and-scaling copy. On the unit annulus, the principal Mellin series is consequently divisible by $T$ over the unramified integral Iwasawa algebra, where translation by $1+p$ corresponds to $1+T$. This supplies the bounded integral primitive on units. Transfer it to all annuli by R45's exact dilation and unit scalar, which commute with $1+p$; all these primitives have a common bound. To glue them across zero, sum their integrals of $f(x)-f(0)$ for a continuous test function $f$. The terms tend to zero, so the sum converges and is bounded. Any remaining mass at 0 can be set arbitrarily for the primitive, since translation fixes it. Equality (2) on the whole space follows from the annuli and total mass zero of $\nu$. The primitive can be taken tame invariant. This uses only unconditional mass zero, without assuming a second-order zero.

By the signed Fourier identity (5), $A_{r,j}$, in this local embedding, is $C c_{d,p,j}(p-1)$ times the bounded Amice transform of $\nu$ at the opposite connected division point $[(1+p)^r]S_j$. The coefficient $C c_{d,p,j}$ is integral at this sufficiently large prime: $c_{d,p,j}\in K^\times$ belongs to one fixed finite norm-one set. If $Z$ is the transform of the primitive $\eta$ at the same point, times that same scalar, then $A_{r,j}=(\sigma-1)Z$ with $Z$ integral. The local Galois generator now sends $S_j\mapsto[1+p]S_j$, fixes the unramified coefficients, and the tame projection ensures $Z$ lies in the tame-fixed part of the cyclotomic $p^j$-extension of the unramified base. Hence, writing $N=\sum_{s=0}^{Q-1}\sigma^s$,
$$
                       D_{r,j}=(Q-N)Z .
$$
The trace of every integer of that tame-fixed extension lies in $Q$ times the unramified integers. To check this directly, the full extension is obtained by $\zeta_{p^j}$ in the integral multiplicative frame. Its integers are generated integrally by powers of $\zeta_{p^j}$ (the shifted cyclotomic polynomial is Eisenstein over the unramified base). Their traces are $0,-p^{j-1}$, or $(p-1)p^{j-1}$, according to the order. On the tame-fixed subset this full trace is $(p-1)$ times $N$, and $p-1$ is a unit. Therefore $(Q-N)Z\in Q\mathcal O$. Integrality descends from the unramified extension. This completes the claim, including the second prime over the rational study prime in the same global algebraic integer. The primitives concern the complete original principal derivative. A global obstruction to their integrality for infinitely many study primes is still needed.

**The normalization is part of the conclusion.** A primitive of the difference operator may be changed by an arbitrary element of the base field. Its integrality without the trace-zero condition is a different statement. Here the prescribed finite sum fixes the trace-zero primitive exactly, so its denominators read the original principal derivative.

**Verification.** The root and dedicated overall reviewer independently checked the complete signed word, the all-annulus gluing at zero, the faithful unramified base change, the three possible cyclotomic traces, the intermediate trace identity, and the exact original-prime denominator slope.
