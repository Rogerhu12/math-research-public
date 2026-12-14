# R4156 — A nonzero unit mass and its exact logarithm of three on the even Cayley projection of the Fermat nineteen source

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-nonzero-unit-mass-and-its-exact-logarithm-of-three-on-the-even-cayley-projection-of-the-fermat-nineteen-source.md)。以下保留全部证明正文。

# A nonzero unit mass and its exact logarithm of three on the even Cayley projection of the Fermat nineteen source

Let $\phi=\phi_{19}$, $r=1+j$, $h=r\omega r^{-1}$ and $v=P_{\langle h\rangle}(\phi+\bar\phi)/2$ in [the three-term equation](../notes/2026-12-14-a-three-term-cayley-equation-on-the-actual-quaternionic-edge-measures-and-the-complete-nonhorizontal-cartankernel.md). Conjugation on $\phi$ here acts only on its finite cubic weights. The right action of $j$ fixes $v$, since it interchanges $\phi,\bar\phi$ and normalizes $\langle h\rangle$. Write $C_p=\mu_v(\mathbf Z_p^\times)$ and $\ell_p=\log_p/\log_p(1+p)$. For every sufficiently large retained prime with $\nu_{19}(\mathfrak p)\ne1$,
$$
        C_p\in\tfrac13\mathbf Z,\qquad 0<|3C_p|\le32,\qquad
        \int_{\mathbf Z_p^\times}\ell_p(z/3)\,d\mu_v(z)
                                =-\ell_p(3)C_p\ne0.                     \tag{1}
$$
The Cayley sum in the linked equation therefore has its other two terms summing to $+\ell_p(3)C_p$. This is a nonzero right side for a specified projection and normalization.

## The nineteen-line calculation

Use the embedding $\omega=7\bmod19$ and the generator $2$ of $\mathbf F_{19}^\times$. Write exponents of its cosets modulo $\mu_3$ in $\mathbf Z/6$. For an old generator $d+ej$ with $d$ a unit modulo the ramified prime $1-\omega$ and $e$ divisible by it, the two nondistinguished classes are marked by $e/d=\pm(1-\omega)\bmod3$. Left global units may exchange coordinates, so the computation in this orientation accounts for all their rows.

For the plus class the three $\mu_3$-orbits of slopes have representatives
$$
     \frac4{1-\omega}=12,\qquad
       -\frac{3+\omega}{2(1-\omega)}=4,\qquad
       -\frac{3+\bar\omega}{2(1-\omega)}=17 \pmod {19}.
$$
Indeed the norm decompositions away from the two axes are $16+3$ and $7+12$, with the two conjugate primes over $7$. The indicated signs are forced by the plus congruence modulo $3$. Each representative gives three slopes, accounting for all nine rows in that class. Thus the exponents of the plus set are $2,3,4$; the minus set $S$ has exponents $5,0,1$. Right multiplication by $j$ sends either set to the other through $z\mapsto-1/z$.

The element $h$ is $(-1+(\bar\omega-\omega)j)/2$, so it has the plus class at $3$. At $19$ its row action is
$$
                        f(z)=\frac{4-z}{4z-1}.
$$
The main subset used by $\phi(ah)$ is therefore $S$ for any Eisenstein integer $a$ prime to $3\cdot19$. In fact the old condition is $r_J\in U h^{-1}a^{-1}$, and right multiplication by an Eisenstein unit modulo $3$ fixes all three old classes. This last assertion follows directly by keeping track of $e/d\bmod3$; the ratio $\bar a/a$ is one modulo $1-\omega$. Put $A=a_+/a_-$ modulo $19$, and
$$
 B(A)=\sum_{z\in S}w_{19}(f(Az)).
$$
The term $\phi(a)$ vanishes since its main subset consists of the axes. Using $jh j^{-1}=h^{-1}$ and the conjugation of weights under right multiplication by $j$, one gets
$$
                    v(a)=\frac{\Re B(A)+\Re B(A^{-1})}{3}.             \tag{2}
$$

At $A=1$ the zero and pole of $f$ have coset exponents $2,4$, outside $S$. The preimage of the six cubes under $f$ is $\{1,18,3,17,13,9\}$; this follows by applying $f^{-1}(z)=(z+4)/(4z+1)$ to the six units. Precisely $1,3,13$ belong to $S$. Thus $\Re B(1)=3-6/2=0$, so $v(1)=0$.

Now suppose $A$ is a noncube. Its exponent modulo six is $\pm1$ or $\pm2$. The two sets $S A$ and $S A^{-1}$, counted with multiplicity, meet the zero and pole of $f$ in exactly two places in total. This follows immediately by adding those exponents to $\{5,0,1\}$ and testing membership of $2,4$. In $2\Re(B(A)+B(A^{-1}))$ the remaining sixteen terms are each $2$ or $-1$. Their sum is congruent to $-16\bmod3$, hence is nonzero with absolute value at most $32$.

## The mass and its normalization

For a general edge source the mass of the unit annulus equals the sum over the first sphere minus its two axis directions. With the notation of the previous note this gives
$$
 C_p=(\alpha+\alpha^{-1})v(1)-v(\pi)-v(\bar\pi)
$$
for $p=\pi\bar\pi$. The condition $\nu_{19}(\mathfrak p)\ne1$ means that $\pi_+/\pi_-$ modulo $19$ is a noncube, since the original cubic character is anticyclotomic with these reciprocal local components. Formula (2) therefore proves the size and nonvanishing assertions for $C_p$; in particular it is a study unit for $p>32$.

The old $j$-even source has $j$-invariant edge measure under $z\mapsto-1/z$. Its integral of $\ell_p(z)$ on the unit annulus is zero. Shifting the actual coordinate to $z/3$ gives exactly (1). The logarithm of $3$ is nonzero for $p>3$ since the rational integer $3$ is not a root of unity. Applying the three-term equation to this shifted test proves the asserted sum of the two other terms.

Equivalently replacing the coordinate $z/3$ by the self-inverse coordinate $z$ multiplies the Mellin series by $(1+T)^{\ell_p(3)}$ and cancels the derivative in (1) at its nonzero centre. The native Fermat target has centre zero and its first moment is carried by its $j$-odd part. Consequently (1) alone yields no nonvanishing for the unprojected target or its usual primary. Transferring the displayed logarithmic term to that odd part would require a relation beyond this even normalization.
