# All rational heights in the nearly cubic binary conductor window

**Theorem (proved).** Keep the two applicable rows, sign conventions and stripped conductor $D$ of [the angular second moment](R2119-an-angular-second-moment-and-the-nine-fourths-conductor-window-for-every-actual-denominator.md). For each $\epsilon>0$, all sufficiently large $p$ and $D\le p^{3-\epsilon}$, one has
$$
                              h(j(E))\ll p^2\log p .                  \tag{1}
$$
This applies to every rational $j(E)$ in the stated range with no hypothesis on the factorization of $p-1$, including nonintegral points. In particular **the nonintegral double-zero branch is empty in this window**, by [the three-fibre lower bound](R2119-a-multiscale-taylor-argument-for-all-three-fibers-on-the-double-zero-branch.md) $h(j(E))\gg_\gamma p^{7/3-\gamma}\log p$ with, for instance, $\gamma=1/6$. The conclusion here uses the double-zero hypotheses only in this last implication.

## 1. One packet for the actual point

Take $m=p-1$ on the odd-principal-character row, $m=(p-1)/2$ on the even row. Every primitive character of order $m$ has the correct parity. There are $\varphi(m)=p^{1-o(1)}$ of them. By (2) of the angular second moment there must be at least one with nonzero first moment, taking $\kappa<\min(\epsilon,1)/2$ there. Thus some normalized newform in this exact type has nonzero twisted central value. The Shimura and Kato argument of [R1923](R1923-original-even-and-p-ramified-conductors-and-two-fixed-sign-exclusions.md) shows that the actual anti-invariant point difference has torsion projection to its whole rational Hecke packet. Every indexing character of order $m$ is represented up to inversion in this packet by coefficient conjugation, since the type field is the real cyclotomic field of order $m$.

At the complex cusp the proof of [R1947 §§1,3](R1947-short-integral-hecke-operators-and-near-linear-original-height.md) now applies with $t'\ge1$, $s\ll p$ in its notation. To make the dependence clear, the fixed-cusp primitive-character second moment of §1 is independent of the conductor. Section 3 uses the integral Hecke operator supported on the good packets with log norm $O((s/t')\log p)$ and then the period lower bound and the one surviving first coefficient. It requires the point difference to have degree at most two before projection and torsion projection on the good packets. It makes no finite-place estimate on the given point. We use neither the analytic individual lower bound on $t'$ of §2 nor the earlier deduction of integrality. This gives $\log^+|j(E)|\ll p^2\log p$.

## 2. The depth at a single denominator prime

Write $j(E)=a/b$ in lowest terms with $b>0$. For $q\mid b$ set $d_q=v_q(b)/(2p)$, with $v_q(q)=1$. We have $d_q\ge1/2$ and $q\ge2p-1$ by the actual pole conditions in R1923. At the common cusp on the double cover the uniformizer $x$ has $v_q(x(P))=d_q$ by the width $2p$. Work in the integral first-coefficient lattices of R1923 §5, with the same choice of the marked cusp and coefficient embedding throughout this prime. The anti-invariant difference has zero projection in the packet: it specializes to zero and the torsion is killed by injectivity on reduction over the field of the point and cusp of absolute ramification at most two. Extending coefficients to test the differentials afterwards causes no change in this equality.

Here is the quantitative version of the first-coefficient implication. With the notation of R1923 §5, the integral differentials after the anti-invariant projection have zero path integral for the difference. Equivalently their primitive from the common cusp to $P$ vanishes, since the involution on the differential is $-1$ and $2$ is a unit. For an integral expansion $\sum_{j\ge1}a_j x^{j-1}dx$, after division by $x(P)$ the higher terms have valuations at least
$$
                      (j-1)d_q-v_q(j)\ \ge\ d_q,\qquad j\ge2 .
$$
For $j=2$ use odd $q$, and for $j\ge3$ use $v_q(j)\le(j-1)/(q-1)$. Thus the first functional on the projected lattice vanishes modulo the ideal of elements of valuation at least $d_q$. In the notation of R1923 this is $\lambda e^\pm=0$ modulo that ideal. Since $\lambda u_\psi=\lambda$ and $\lambda$ takes a unit value, it identifies the integral rank-one summand $u_\psi\Lambda$ with the coefficient ring. Hence $u_\psi e^\pm$ vanishes to at least that same depth. This reasoning uses no lifting of a first-order vanishing assertion by induction.

The same holds in the standard principal-series lattice: $q$ is prime to the finite group order, and the two stable lattices in this absolutely irreducible type are homothetic after passing to a splitting field. Indeed scale so one is contained in the other with nonzero reduction and use irreducibility of the reduction. In the projective-line model the normalizer line has coefficient one at infinity and affine coefficients $\chi(z^2-d)$ with a fixed nonsquare $d$, as $\chi$ runs over the order-$m$ characters including inverses. Thus for the cusp's nonzero additive frequency $b_q$,
$$
               v_q\!\left(\sum_z \chi(z^2-d)\zeta_p^{b_qz}\right)
                            \ge d_q .                               \tag{2}
$$
The frequency may depend on the pole. An affine translation changes the sum by a root of unity, and any change of nonsquare is absorbed by a common scaling of $z$ and a unit scalar. These choices can be made for the geometric cusp before varying the coefficient character. The same depth argument applies to all packet embeddings.

## 3. A single norm pays for all poles

Fix one order-$m$ character $\chi$ over characteristic zero and take the algebraic integer
$$
                 S=\sum_z\chi(z^2-d)\zeta_p^z
                       \in\mathbf Q(\zeta_p,\zeta_m)=L .
$$
It is nonzero: the two cyclotomic fields are disjoint and a polynomial of degree at most $p-1$ vanishing at $\zeta_p$ over $\mathbf Q(\zeta_m)$ must have all coefficients equal. Here the polynomial has nonzero coefficients, and $z^2-d$ takes $(p+1)/2$ distinct nonzero values whereas each fibre of $\chi$ has size at most two. Every conjugate has absolute value at most $p$.

In the norm product, at a given $q$ retain the $\varphi(m)$ conjugates using the actual frequency of (2) and all primitive coefficient characters. One can choose this part of the norm product separately at each prime because all other factors are integral. In fact it suffices to use one frequency per coefficient character. The two cyclotomic indices are independent since $(p,m)=1$. We obtain
$$
    \frac{\varphi(m)}{2p}\log b\ \le\
        \log|N_{L/\mathbf Q}S|\ \le\ (p-1)\varphi(m)\log p .
$$
Together with §1 this proves (1). All pole depths are counted, without first bounding the number of denominator primes.
