# The two-division sign selects a Gaussian coordinate for every original curve

Let $E/\mathbf Q$ be non-CM with rational $J=j(E)$, let $p>37$ be an actual nonsplit Cartan normalizer exceptional prime, and let $K$ be the quadratic quotient field of this mod-$p$ normalizer. Denote its character by $\varepsilon$ and put $\delta=\operatorname{sgn}(E[2])$, with square class $J-1728$. At every $q\equiv1\bmod4$ ramified in $K$, the character $\varepsilon\delta$ is unramified. Of the two positive Gaussian coordinates in $q=A^2+B^2$, define $B_q$ by
$$
 (-1)^{B_q}=(\varepsilon\delta)(\operatorname{Frob}_q).
$$
This specifies one coordinate because their parities differ. Then
$$
 \prod_{\substack{p>37\ {\rm exceptional}\\K_p=K}}p^{b_p(E)}
 \ \mid\ B_q,
 \tag{1}
$$
where $b_p(E)$ is the original integral nonsplit Cartan normalizer depth. This formula uses all rational $J$ and has no three-division field hypothesis.

**Proof.** Use the actual Gaussian Frobenius $a+b i$ and the order-four inertia automorphism $i$ of [R119, §§2–3](../results/R119-ramified-prime-gaussian-frobenius-square-bound.md). The chosen lift $g$ of $\operatorname{Frob}_q$ lies in $G_K$. The matrix of $i$ is nonidentity on $E[2]$, since $i^2=-1$ on $T_2E$ and any element of $1+2M_2(\mathbf Z_2)$ has square congruent to the identity modulo four. Hence its action on the three nonzero two-torsion points is a transposition. The tame inertia at $q$ is cyclic of order four in the good-model representation, with generator $i$ mapping to the external coset on $E[p]$. Both $\delta$ and $\varepsilon$ are negative on its generator and their product is unramified. Now $g$ acts modulo two by the identity if $b$ is even and by $i$ if $b$ is odd, since $q=a^2+b^2$ is odd. This yields the displayed selection, and already modulo $p$, R119 gives $p\mid b$ from this same good model. At level $p^{b_p(E)}$ the Cartan element $g$ commutes with the external semilinear inertia, so belongs to the scalar subring. The primitive nonscalar reduction of $i$ forces $p^{b_p(E)}\mid b$. This works independently at each $p$; the parity and the unordered Gaussian pair identify the same absolute integer for every one of them.

For $p\equiv1\bmod4$ let $c$ be the positive squarefree part of the reduced denominator of $J$. The actual character formula of [R1927, (2)–(4)](../results/R1927-original-denominator-squareclass-law-and-integral-entanglement.md) and $(-1/q)=1$ give
$$
 (-1)^{B_q}=\left(\frac{c}{q}\right).
 \tag{2}
$$
In particular all rational square denominators select the even coordinate. For any congruence class of $p$, if $k=K$ or the product character is $\chi_{-4}$, then the even coordinate is selected at every such ramified $q$.

These statements enlarge the exclusion in [the fields passing the eight-lift](2026-12-07-the-three-selected-gaussian-coordinate-and-common-cartan-fields-passing-the-eight-lift.md) on the very same unbounded family. For any specified $p_0>37$, $p_0\equiv5\bmod12$, its construction gives arbitrarily large $r\equiv1\bmod12$ and for each $r$ a positive density of primes $s\equiv1\bmod12$. In that construction the three-divisible coordinates $b_r,b_s$ are both **even**, as the prescribed Gaussian generators are $1\bmod12\mathbf Z[i]$. Their gcd has no prime factor bigger than $37$, while the complementary odd coordinates are both divisible by $p_0$. The field $K=\mathbf Q(\sqrt{-3rs})$ has the prescribed ordinary quartic-to-octic lift and the unordered R119 and R15 conditions at $p_0$. By (1)–(2) it admits no original curve in either of the following classes:
    
- $p\equiv1\bmod4$, and $J$ is any rational number with square reduced denominator (in particular any integral $J$).
- $p>37$ in any congruence class, with $\varepsilon\delta$ trivial or equal to $\chi_{-4}$, and with any rational denominator.

Here $J$ need not be a cube and the mod-three quotient need not coincide with $K$. For general nonsquare denominator and varying $\varepsilon\delta$, formula (1) keeps the actual signs at $r,s$; the even coordinates alone do not exclude those cases.

Finally, if $J$ is a rational cube and $q\equiv1\bmod12$ also ramifies in $K_3$, the local complete splitting over $K_3$ proved in [the ramified Frobenius calculation](2026-12-07-frobenius-at-every-large-ramified-prime-and-common-cartan-fields-passing-the-three-class-test.md) identifies the local projective three-division field with $(K_3)_q$, without requiring equality of the two global quotient fields. Thus $3\mid b$ when $K_q=(K_3)_q$, whereas $3\mid a$ when these two ramified local quadratic fields are distinct: in the latter case $g$ acts on the three-lines by the nonidentity projective class of $i$. These signs and the parity selection both use the same Gaussian Frobenius.
