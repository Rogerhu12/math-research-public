# Uniform saving for all outside inertia by summing the split isogeny kernels

**Proved.** Let $p$ be a sufficiently large exceptional prime of a non-CM elliptic curve $E/\mathbf Q$, $J=j(E)$, $H=h(J)$ and $K$ its actual Cartan quadratic field. There is an absolute $c>0$ such that
$$
 \boxed{\displaystyle
 W_{\rm out}=\sum_{\substack{q\ge5,\ q\ne p\\q\mid\operatorname{disc}K}}
               v_q(J-1728)\log q
       \ \ll\ H\exp\left(-c\,\frac{\sqrt{\log p}}{\log\log p}\right).}    \tag{1}
$$
In particular $\log|\operatorname{disc}K|=o(H)$ **at all heights**. This complements the [single-fibre estimate](R2119-outside-inertia-at-every-ramified-prime-via-two-distinct-tori.md), which can be stronger for much larger heights. The proof sums over geometric cyclic subgroups. It does not require a large Galois image at any auxiliary prime.

## 1. Choice of the auxiliary degrees

Use a squarefree integer $N\le p^{1/3}$ formed of $s\gg\log p/\log\log p$ distinct primes $\ell\equiv1\bmod4$ in
$$
                   c_1\log p\le\ell\le2c_1\log p .
$$
Take $c_1$ a sufficiently small positive absolute constant. Two such integers relatively prime to each other are available, by dividing the primes in the interval into two sets of comparable size, using the prime number theorem in the fixed progression (for example H. Davenport, *Multiplicative Number Theory*, third edition, 2000, chapters 19–20). We initially omit $q\mid N$ in (1). Put $D=2^s$. For every $a\mid N$ the number $\psi(a)$ of cyclic subgroups of order $a$ is $\prod_{\ell\mid a}(\ell+1)\asymp a$ uniformly, by the bounds on the primes.

At least half the divisors have $\omega(m)\ge s/2$. Choose a dyadic interval $[X,2X)$ containing a set $\mathcal S$ of $S\gg D/\log p$ such divisors. We have $X\le N$, $D=p^{o(1)}$ and $XS\le p$ for large $p$. Every $m\in\mathcal S$ satisfies
$$
  B_m=\prod_{\ell\mid m}\left(1+\frac{2}{\sqrt\ell}-\frac1\ell\right)
           \ge B_*=\exp\left(c_2\frac{\sqrt{\log p}}{\log\log p}\right) \tag{2}
$$
for some absolute $c_2>0$, by summing the lower bounds for the individual logarithms.

## 2. The marked tests and the targets

Use the notation of §§1–2 of the single-fibre estimate. In a chosen basis $B$ with Weil pairing $\zeta$ let $G$ be the actual image, $C$ the nonsplit Cartan, $G_0=G\cap C\cap\mathrm{SL}_2(\mathbf F_p)$. Partition the primes under consideration by the $G$-conjugacy class of a chosen outside inertia generator. There are $O(1)$ classes. Fix a representative $g$, and write $W$ for this portion of the sum, excluding $q\mid N$. We have $g^2=-I$. The product set
$$
                 \mathcal B=G_0 U_g,\qquad
           U_g=Z_{\mathrm{SL}_2(\mathbf F_p)}(g)
$$
has size $\asymp p^2$. Fix one expression $a h$ with $a\in G_0$, $h\in U_g$ for each of its elements. For each $m\in\mathcal S$ choose $D_m$ commuting with $g$ in $\mathrm{GL}_2(\mathbf F_p)$ with determinant $m^{-1}$, possible by surjectivity of the determinant on that centralizer.

For every cyclic subgroup $A$ of order $m$ use the quotient $E_A=E/A$ and transport the bases $B a h D_m$ by the quotient isogeny. Their new pairing is $\zeta$. Transport also one fixed point of order four on $E$. These are the tests for [the weighted jet inequality](R2119-a-weighted-many-target-jet-inequality-on-the-four-point-line.md). They are distinct: if the targets of two cyclic quotients of the non-CM curve are isomorphic, both isogenies into the common curve lie in a rank-one Hom group. Each is primitive, since a nontrivial multiple kills full torsion of a prime order. Hence they differ by sign and have the same kernel. For each quotient the chosen point of order four eliminates the automorphism $-1$. Thus
$$
                           |\mathcal T|\asymp p^2 XS .
$$

Fix an elliptic curve $E_i$ over $\mathbf Q$ of invariant $1728$. For each $f\mid N$, $f\le 2X$, take the following set $Z_f$. On $E_i$ use **all** $p$-bases with pairing $\zeta^{1/f}$ on which one of the two order-four automorphisms has matrix $g$. Push forward by all cyclic quotients of degree $f$ and allow any order-four point on the resulting curve. Here $1/f$ is taken modulo $p$. This gives a set stable over $\mathbf Q(\zeta)$ of size $\ll p f$, by the centralizer count and the bound for $\psi(f)$. The tests are non-CM and the targets CM. Give these sets the weights
$$
              a_f=\frac{A_0}{\sqrt f},\qquad
              A_0=\frac{c_3 p^2}{D\sqrt X}.
$$
For sufficiently small absolute $c_3>0$,
$$
 \sum_f |Z_f|a_f\ll p A_0 D\sqrt X\le n/3,\qquad
 \sum_f |Z_f|(a_f+a_f^2)\ll p A_0^2 D\ll\frac{p^5}{DX},             \tag{3}
$$
where $n=p(p^2-1)$ and every weight exceeds one for large $p$.

The heights in the jet inequality can be taken to be $H_0\ll\log p$ and $H_1\ll H+\log p$. Indeed a degree-$m$ isogeny changes stable Faltings height by at most $\frac12\log m$ (G. Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*, 1983, the isogeny formula). This inequality follows by pullback of integral differentials over semistable models after extension, with archimedean norm factor $\sqrt m$, and application to the dual. For completeness the elliptic discriminant formula gives $h_F\le h(j)/12+O(1)$ and $h(j)\ll1+\max(h_F,0)$: at each complex embedding the difference from $\log^+|j|/12$ is $-\frac12\log\operatorname{Im}\tau+O(1)$ on the reduced domain, bounded below by $-\log^+|j|/24-O(1)$, and the finite contributions agree at semistable places. Now use the height comparison for $b$ in the jet inequality.

## 3. The extra contributions from split kernels

Fix a local embedding at a prime $q$ of this class and write $w=v_q(J-1728)$. The original curve has a good model isomorphic to $E_i$ modulo depth $w/2$, over a finite extension: in a good short equation the constant term has valuation $w/2$ and the linear coefficient is a unit, so scale the latter to the desired unit by a fourth root. The chosen inertia generator $g_q$ is the action of one of the two order-four automorphisms in this identification on the special $p$-torsion, by §2 of the single-fibre estimate. Prime-to-$q$ torsion is étale, so the same marked identification works over the entire truncated base.

Take a common finite Galois field containing the data and all torsion and identifications needed in characteristic zero. Average over embeddings into the given local algebraic closure by conjugating the tests and targets by $\sigma$. For each $a h$ as above a fraction at least $1/(p+1)$ satisfies
$$
                   (\rho(\sigma)a)^{-1}g_q(\rho(\sigma)a)=g,          \tag{4}
$$
by the conjugacy count in the single-fibre estimate. The right factors $h,D_m$ both commute with $g$. **For a fixed such embedding and basis label**, run over all the subgroups $A$ of order $m$ together. Their conjugates run over exactly the same full set. Via the truncated identification their images on $E_i$ correspond bijectively to characteristic-zero subgroups there by étaleness. Quotients by these subgroups commute with base change, in particular with the identification over the truncated ring.

At each $\ell\mid m$ exactly two of the $\ell+1$ lines on $E_i$ are stable under $i$ since $\ell\equiv1\bmod4$. Let $d$ be the product of the primes for which the chosen line is stable and put $f=m/d$. There are exactly
$$
                         2^{\omega(d)}\prod_{\ell\mid f}(\ell-1)
$$
choices of this kind. The degree-$d$ part is the kernel of a Gaussian endomorphism of degree $d$: use the appropriate one of the two conjugate factors of each prime in $\mathbf Z[i]$, then multiply. This identifies that quotient with $E_i$ again and commutes with $i$. After this first part the transported $p$-basis still has matrix $g$ for the automorphism by (4), and its pairing is $\sigma(\zeta)^{d/m}=\sigma(\zeta)^{1/f}$. The remaining quotient has degree $f$. Thus the marked curve lies to depth $w/2$ at a conjugated target of $Z_f$, **with exactly the required pairing and basis**, allowing the indicated point of order four. The subgroup, basis and point of order four on the CM side all lift uniquely from the residue field after extension. No descent of an individual cyclic subgroup to $\mathbf Q$ is used.

For each test and place use just the largest available weight among these matches. This is well defined under changing local representatives of the embedding since all marked targets and their conjugates were included in the field. Equivalently one can take the maximum over the depths-$w/2$ matches of the marked test with the designated target sets at the given place. The total unweighted depth for each test is at most $W/2\le(H+O(1))/2$ by the rational numerator of $J-1728$. Hence the stated $H_1$ is sufficient. At an embedding satisfying (4) the sum of available weights over the subgroups for $m$ is at least
$$
       A_0\sum_{df=m}2^{\omega(d)}\prod_{\ell\mid f}
                              \frac{\ell-1}{\sqrt\ell}
                          = A_0\sqrt m\, B_m.                       \tag{5}
$$
Averaging gives the place weights of the jet inequality. Summing over the $\asymp p^2$ basis labels and the $S$ degrees, (2), (4) and (5) bound its left side below by
$$
                     \gg p W A_0 S\sqrt X\,B_*
                          \gg p^3 W(S/D)B_* .
$$

## 4. Comparison

By (3) and $XS\le p$ the right side of the same inequality is
$$
      \ll p^3(H+\log p)
           +\frac{p^2 XS}{p^3}(\log p)\frac{p^5}{DX}
       \ll p^3(H+\log p)+p^4(S/D)\log p .
$$
Consequently
$$
             W\ll B_*^{-1}\{(D/S)(H+\log p)+p\log p\}.
$$
Use $D/S\ll\log p$ and $p\ll H$ for large exceptional $p$ by the isogeny bound recalled in [the archimedean estimate](R2119-simultaneous-archimedean-bounds-for-the-two-separating-products-at-every-height.md). Absorb the logarithm by decreasing $c_2$ in (2). Sum over the bounded number of classes, and repeat with the second relatively prime choice of $N$. Each rational prime of interest occurs in at least one of the two estimates, proving (1). The discriminant assertion follows from the single-fibre estimate's local description, including unramifiedness at $p$.
