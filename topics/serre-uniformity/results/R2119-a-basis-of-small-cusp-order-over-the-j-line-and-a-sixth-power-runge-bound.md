# A basis of small cusp order over the j-line and a sixth-power Runge bound

**Theorem (proved).** Under the hypotheses of [the polynomial Runge theorem](R2119-a-polynomial-runge-bound-independent-of-the-sizes-of-the-detecting-character-orbits.md), one has the stronger absolute effective bound
$$
                               \boxed{\,h(J)\ll p^6\log p\,}.           \tag{1}
$$
Thus $p\equiv3\bmod4$, $J$ is odd integral, and the character test gives two or more detecting orbits, or one orbit with zero order bit. The result uses two changes: an explicit basis of pole order at most $p^2$ in place of powers of the trace, and a choice of representatives for the square class controlled in total over the cusps.

## 1. A basis with one block per residue of the cusp exponent

Use $s=(p-1)/2$, $D=ps$, $X=X_{\rm ns}^+(p)$ and $\mathcal K=\mathbf Q(\zeta_p)$. We construct $D$ functions over $\mathcal K$ independent over $\mathcal K(j)$. All have poles only at cusps and at most order $p^2$ there. A common multiplication by $12p^{16}$ makes them integral over the ring of cyclotomic integers adjoined $j$.

In a full-level plane use a line $\ell$ with a specified generator $u$ and choose $v$ with $\det(v,u)=1$. The determinant-one Cartan normalizer modulo $\pm I$ acts freely and transitively on the $p+1$ lines. Indeed a nonscalar rotation has no eigenline, and a determinant-one outer element squares to $-I$, again excluding an eigenline since $-1$ is nonsquare. Fix the choices on one line and transport to all the others. The simultaneous sign ambiguity does not affect any expression below.

For the lattice $\Lambda=\langle1,\tau\rangle$ let $\Lambda_\ell$ be its degree-$p$ superlattice and put
$$
       B_\ell=\Delta(\Lambda)/\Delta(\Lambda_\ell),\qquad
       E_\ell=(2\pi i)^{-1}\frac{d}{d\tau}
                         \log\big(\Delta(\Lambda_\ell)/\Delta(\Lambda)\big).
$$
Use normalized modular forms with $\Delta(\tau)=Q\prod_{n\ge1}(1-Q^n)^{24}$. The ratio has weight zero and the logarithmic derivative has weight two with the same permutation rule on lines. With $\wp_\Lambda$ the Weierstrass function put
$$
 \begin{aligned}
  X_i(u)&=(2\pi i)^{-2}\wp_\Lambda(iu),
                                  &&1\le i\le s,\\
  Y_a(u,v)&=\sum_{b\bmod p}\zeta_p^{-ab} E_{\langle v+b u\rangle},
                                  &&0\le a<p,\\
  f_{i,a}&=\frac{E_4^2}{\Delta}
                \sum_{\ell} B_\ell X_i(u_\ell)Y_a(u_\ell,v_\ell).
 \end{aligned}                                                           \tag{2}
$$
Here $iu$ in the first line means the torsion point multiplied by the integer index. The weights cancel and transport of the chosen pairs shows invariance under the determinant-one normalizer. These meromorphic functions belong to $\mathcal K(X)$ by the full-level Fourier principle. All ingredients are regular on the upper half-plane.

At a Tate frame the line $x=0$ has $B_\ell=p^{-12}\Delta(\tau)/\Delta(p\tau)$; the other lines $(1,b)$ have $B_\ell=\Delta(\tau)/\Delta((\tau+b)/p)$. In $w=Q^{1/p}$ their orders are $-p(p-1)$ and $p-1$. Their $E_\ell$ are respectively
$$
        pE_2(p\tau)-E_2(\tau),\qquad
                   p^{-1}E_2((\tau+b)/p)-E_2(\tau)
$$
by logarithmic differentiation, with $E_2=1-24\sum_{n\ge1}\sigma_1(n)Q^n$. All the $X_i$ are holomorphic at the cusps, with constant for $u=(0,y)$ given by
$$
                       x_{iy}=\frac1{12}+
                             \frac{\zeta_p^{iy}}{(1-\zeta_p^{iy})^2}.
$$
For example the Fourier expansion at a nonzero torsion argument of multiplicative coordinate $z$ is
$$
   \frac1{12}+\frac z{(1-z)^2}
       +\sum_{n\ge1}\left(
       \frac{Q^nz}{(1-Q^nz)^2}+\frac{Q^n/z}{(1-Q^n/z)^2}
                                -\frac{2Q^n}{(1-Q^n)^2}\right),
$$
using $z=\zeta_p^b w^a$, $0\le a<p$. This also follows by summing the defining series over integer translates first via the partial fraction expansion of $\csc^2$.

The contribution with $x=0$ therefore has order at least $-p^2$ in (2), and all the others have order at least $-1$. Every Fourier coefficient at every transformed frame becomes integral after multiplication by $12p^{16}$ since $p/(1-\zeta_p^j)$ is integral for $p\nmid j$. The monic polynomial formed from all geometric sheets of a scaled function has coefficients in $\mathcal K[j]$ by regularity away from infinity. Their Laurent series are integral, so the polynomial coefficients in $j$ are integral by removing the successive highest powers of $j$ with leading coefficient one. This proves the integrality assertion.

We check the independence carefully. Fix the initial decorated line and represent each cusp by a frame taking this line to $x=0$. The generator goes to $(0,y)$ and the companion to $(1/y,z_0)$, where $y$ runs once over $\mathbf F_p^\times/\{\pm1\}$. Indeed the decorated line has trivial stabilizer modulo sign in the determinant-one normalizer, and the remaining translations change $z_0$ arbitrarily. In the dominant summand the slope for $v+b u$ is $y z_0+b y^2$. Thus, after multiplication by $w^{p^2}$, for exponents $0\le n<p$ the coefficient at that cusp in $f_{i,a}$ is zero unless
$$
                                  n y^2=a\bmod p.
$$
In this case it equals $p^{-12} x_{iy}$ times a nonzero factor independent of $i$: for $a=0$ the factor is $1-p$; for $a\ne0$ it is $-24\sigma_1(n)\zeta_p^{n y z_0}$. The other line contributions cannot enter this range, and the remaining series in the dominant term use only powers of $w^p$.

The matrix $(x_{iy})_{i,y}$ is invertible. Its trivial eigenvalue up to permutation is $-p(p-1)/24$, by the sum of the squared cosecants. For nontrivial characters the transforms are nonzero multiples of $L(2,\chi)$: one uses $x_j=1/12-1/(4\sin^2(\pi j/p))$ and the same partial fraction formula, extending the even character to the integers. Nonvanishing follows from the absolutely convergent Euler product. Hence for each $a$ we obtain an invertible block after permuting the row pairs $(y,n)$. A relation with coefficients in $\mathcal K(j)$ could be scaled to have all coefficients regular at infinity with at least one nonzero constant. Their expansions are in $w^p$, so the invertible blocks applied to those constants give a contradiction. This proves the basis claim.

## 2. Balancing the square-class representative

In the splitting theorem take the order-even matching vector at the chosen cusp, and use $W=\prod R_i^{b_i}$ with $b_i=0$ on the unused indices and independent choices $b_i=\pm1$ on the used indices. Neither the square class nor the matching is changed. We claim that choices exist with
$$
                        \sum_{\text{cusps }c}|\operatorname{ord}_c W|
                                      \ll p^3.                          \tag{3}
$$
At any cusp the orders of $R_i$ are adjacent differences of the color orders for $V_i$ divided by 24. These differences have squared sum $O(p^4)$. To see this use the [Bernoulli expression](R2119-an-unconditional-square-class-restriction-on-all-odd-order-poles-for-every-large-prime.md), completing the square in the norm form. Apart from a common constant, the vector before taking differences is a sum of two terms of the shape
$$
                  6p\sum_{x\bmod p} B_2(x/p)\chi(i+\lambda x^2),
$$
with a nonzero $\lambda$, Legendre symbol $\chi$, a possible common sign, and permutation or negation of the index. For the square sum extend $i$ to all residues. The correlation of two shifts of $\chi$ is $p-1$ for equal shifts and $-1$ otherwise by the elementary quadratic character sum. The squared sum before the factor $6p$ is bounded by $p$ times the sum of squares of the coefficients grouped by $x^2$, which is $O(p^2)$ since each group has size at most two. This proves the asserted bound.

With symmetric independent choices of signs the expected absolute order at each cusp is at most the square root of this squared sum, hence $O(p^2)$. Summing over the $s$ cusps proves (3) by averaging. No simultaneous maximum estimate or probabilistic assumption on actual points is involved.

## 3. A smaller linear system

Use the same double cover $Z^2=W/\lambda$ as in the polynomial Runge theorem, with $\lambda$ the leading coefficient of this chosen representative at the splitting cusp. Replace the basis monomials there by
$$
              j^a(12p^{16}f_{i,b}) Z^\delta,\qquad
                  0\le a\le A,\quad \delta=0,1,
$$
with the $D$ choices from (2) and $A=\lceil C p^2\rceil$ for a sufficiently large absolute $C$. They are independent by §1 and geometric connectedness of the double cover. The number of equations over $\mathcal K$ for the same vanishing conditions is now at most
$$
                 (2s-1)pA+O\left(sp^2+
                                 \sum_c|\operatorname{ord}_c W|\right).
$$
Indeed each kept expansion requires at most $pA+p^2+|\operatorname{ord}_c W|/2+2$ conditions, and at the other cusps we separate both groups of powers of $Z$. By (3) the number of variables $2sp(A+1)$ exceeds the number of equations by $\gg p^3$ and the ratio of the number of variables to this surplus is $O(p)$. All pole and removed exponents are bounded in absolute size by $K=C' p^3$ for a sufficiently large absolute $C'$, including at the one omitted branch.

For clarity the coefficient estimate (4) of the polynomial Runge theorem is unchanged with this $K$. Indeed on $|w|\le p^{-C_3}$ after removing $w^{-p^2}$, the scaled functions (2) are bounded by a fixed power of $p$ using the displayed series, with at most polynomially many summands and the nonzero sine denominators bounded below by $c/p$. Their coefficients are integral. The normalized square-root series still have common denominator of logarithm $O(K\log p)$ through index $2K$ by the same binomial argument. The use of negative exponents in $W$ only inverts series with constant one after stripping the leading term. The integral basis $\zeta_p,\ldots,\zeta_p^{p-1}$ of $\mathcal K$ gives the same coefficient-box estimate with field degree $p-1$.

Thus §§3–4 of the polynomial Runge theorem give a nonzero auxiliary function with coefficients of logarithmic size $O(pK\log p)$, integral at the lifted point, vanishing at all kept cusps and of pole order at most $K$ at the omitted branch. The use of $\mathcal K$ in place of $F$ only doubles the field degree. The two embeddings over the identity of $F$ both keep the chosen branch because the point and both branches there are defined over $F$. All other embeddings move the allowed pole to another cusp. The norm estimate for the first nonzero coefficient on the kept branch costs $O(p^2K\log p)$ as before. Consequently $H\ll p^3K\log p$, proving (1).

The gap to the linear lower bound for the original height remains. The construction does not by itself produce a split lift for every integral point.
