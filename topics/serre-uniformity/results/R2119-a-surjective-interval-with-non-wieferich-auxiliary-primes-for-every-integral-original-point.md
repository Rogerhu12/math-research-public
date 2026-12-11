# A surjective interval with non-Wieferich auxiliary primes for every integral original point

**Proved.** Let $(E,p)$ be an actual exceptional pair with $E/\mathbf Q$ non-CM, $p$ sufficiently large and $J=j(E)\in\mathbf Z$. Write $H=h(J)$. There is an absolute effective $c_0>0$ such that $H\ge c_0p$ in this range. Put
$$
                              C_3=30^8\,3^{-3/2}.
$$
Every prime $r>37$ satisfying
$$
              r\equiv1\pmod6,\qquad
                  C_3r^{23}(\log r)^2\le c_0p                 \tag{1}
$$
has
$$
                      \bar\rho_{E,r}(G_{\mathbf Q})
                                             =\mathrm{GL}_2(\mathbf F_r).
                                                               \tag{2}
$$

In particular, fix $\varepsilon>0$ and set
$$
                             Y=(\log p)^{2+\varepsilon}.
$$
For all sufficiently large $p$, every prime $Y/2<r\le Y$ with $r\equiv1\pmod6$ satisfies (2). Among these primes, the number for which
$$
                             r^{p-1}\equiv1\pmod {p^2}           \tag{3}
$$
is
$$
                              O_\varepsilon\left(
                                      \frac{\sqrt Y\log p}{\log Y}\right).
                                                               \tag{4}
$$
Thus there are
$$
                                 \gg_\varepsilon Y/\log Y       \tag{5}
$$
primes in this interval that simultaneously have full mod-$r$ image for the same original $E$ and fail (3). The proportion satisfying (3) is
$O_\varepsilon((\log p)^{-\varepsilon/2})$.

This provides an auxiliary prime at which both the original Galois image and the Fermat quotient are controlled uniformly as $E$ varies. The argument does not bound the actual exceptional $p$.

## 1. Height lower bound and the remaining image type

For $p>37$, the known subgroup exclusions leave only the nonsplit Cartan normalizer for a non-CM exceptional pair. The Borel exclusion is Mazur's theorem. The split-normalizer exclusion for the primes needed here follows from Bilu–Parent–Rebolledo, Theorem 1.1 and Corollary 1.2. Serre's local inertia argument excludes the exceptional projective groups in this range.

Le Fourn, *Surjectivity of Galois representations associated with quadratic Q-curves*, Theorem 4.2, applied with $K=\mathbf Q$, no Borel prime and the single Cartan prime $p$, gives
$$
       \frac{p^2}{4}
          \le10^7\bigl(\max\{h_F(E),985\}+4\log2\bigr)^2 .
$$
The stable Faltings height satisfies $h_F(E)\le H/12+O(1)$ with an absolute constant. It follows that $H\ge c_0p$ for a suitable absolute effective $c_0>0$ and all sufficiently large $p$. This is the height input already used in the
[all-height archimedean theorem](R2119-simultaneous-archimedean-bounds-for-the-two-separating-products-at-every-height.md).

The same subgroup exclusions apply to any prime $r>37$. If its representation is not full, the original integral $J$ gives an integral rational point on $X_{\mathrm{ns}}^+(r)$.

## 2. All primes in the indicated progression are full

Bajolet–Sha, *Bounding the j-invariant of integral points on $X_{\mathrm{ns}}^+(r)$*, Theorem 1.1, proves that for any integer $d\ge3$ dividing $(r-1)/2$ and any such integral point,
$$
          \log|J|<
               30^{d+5}d^{-2d+9/2}\,
                        r^{6d+5}(\log r)^2.                     \tag{6}
$$
For $r\equiv1\pmod6$ we may take $d=3$. Since $H\ge c_0p$ makes $|J|>1$, integrality gives $H=\log|J|$. Thus (6) contradicts (1). This proves (2).

For $Y=(\log p)^{2+\varepsilon}$,
$$
                           C_3Y^{23}(\log Y)^2=o(p).
$$
Consequently the entire asserted interval satisfies (1) for sufficiently large $p$. More generally, for every fixed $0<\delta<1/23$, all primes
$$
                37<r\le p^{1/23-\delta},\qquad r\equiv1\pmod6
$$
have full image once $p$ is sufficiently large. No independence between different division fields is needed for this assertion.

## 3. Counting bases with zero Fermat quotient

The counting argument is independent of $E$. Let $\mathcal W$ be any set of primes at most $Y$ that satisfy (3), and write $M=\#\mathcal W$. For large $p$ we have $Y<p$. Set
$$
                        k=\left\lfloor
                               \frac{\log(p^2-1)}{\log Y}
                           \right\rfloor .
$$
The subgroup
$$
      \mathcal T=\{x\in(\mathbf Z/p^2\mathbf Z)^\times:x^{p-1}=1\}
$$
has order $p-1$. Indeed each nonzero residue modulo $p$ has exactly one lift satisfying this equation, since its derivative is nonzero modulo $p$.

If $M\ge k$, products of $k$ distinct primes of $\mathcal W$ are distinct positive integers at most $Y^k\le p^2-1$. Unique factorization proves distinctness, and this size bound makes their residues modulo $p^2$ distinct. All their residues belong to $\mathcal T$. Hence
$$
                        (M/k)^k\le\binom Mk\le p-1,
$$
and therefore
$$
                                  M\le k(p-1)^{1/k}.             \tag{7}
$$
The same upper bound holds when $M<k$.

For the stated $Y$,
$$
 \begin{split}
 k&=\frac{2\log p}{\log Y}+O(1),\\
 (p-1)^{1/k}
       &=\sqrt Y\,
            \exp\left(O\left(\frac{(\log Y)^2}{\log p}\right)\right)
        \ll_\varepsilon\sqrt Y .
 \end{split}
$$
Equation (7) proves (4), even if no interval or congruence restriction is put on the primes in $\mathcal W$.

The prime number theorem in the fixed progression modulo six gives
$$
                 \#\{Y/2<r\le Y:r\text{ prime},\ r\equiv1\pmod6\}
                             \sim\frac{Y}{4\log Y}.
$$
Dividing (4) by this count yields $O_\varepsilon(\log p/\sqrt Y)$, which tends to zero and has the asserted size. Removing those primes proves (5).

## 4. Scope of the new choice

The full-image assertion uses the integrality of the original $J$ and its exceptional-prime height lower bound. The elementary estimate (7) is valid independently of those hypotheses.

Thus a condition requiring a small full-image auxiliary prime together with a nonzero Fermat quotient can now be met on every sufficiently large integral original pair. Further arguments at that auxiliary level must still control the actual points, the relevant class groups and local logarithms. A larger auxiliary division field can have a larger unit contribution to a rank bound. The availability of the primes in (5) does not by itself overcome that contribution or exclude a single arbitrarily large exceptional prime.

## Sources

* A. Bajolet and M. Sha, *Bounding the j-invariant of integral points on $X_{\mathrm{ns}}^+(p)$*, Proceedings of the American Mathematical Society **142** (2014), 3395–3410, Theorem 1.1. [Author preprint](https://arxiv.org/pdf/1203.1187).
* S. Le Fourn, *Surjectivity of Galois representations associated with quadratic Q-curves*, Theorem 4.2 and the elliptic height comparison. [Author preprint](https://arxiv.org/pdf/1212.4713).
* Y. Bilu, P. Parent and M. Rebolledo, *Rational points on $X_0^+(p^r)$*, Annales de l'Institut Fourier **63** (2013), 957–984, Theorem 1.1 and Corollary 1.2. [Author preprint](https://arxiv.org/pdf/1104.4641).
* The Borel and exceptional subgroup exclusions are the same established inputs used in this topic's initial reduction.
