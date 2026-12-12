# The mass of every primitive Tate direction orbit at a first failure of transitivity

Let $E/\mathbf Q$ be non-CM with nonintegral $J=j(E)$ and $H=h(J)$. Suppose $n>1$ is a degree at which the action on points of exact order $n$ is not transitive, but transitivity holds at every proper divisor. This includes the least such $n$. Write $V=E[n]$, $V^*$ for its primitive vectors, and
$$
    V^\vee=\operatorname{Hom}(V,\mathbf Z/n),\qquad
    (V^\vee)^*=\{w:V\twoheadrightarrow\mathbf Z/n\}.
$$
Take $G$ to be the actual Galois image on $V$ enlarged by $-I$, acting contragrediently on $V^\vee$. There are at least two $G$-orbits on $(V^\vee)^*$, as shown below.

At each rational pole $q$ put $L_q=-v_q(J)\log q$. In a Tate uniformization over $\overline{\mathbf Q}_q$ take the primitive covector $w_q$ sending the class of $q_E^{x/n}\zeta_n^y$ to $x\bmod n$, with $q_E$ the Tate parameter. Its orbit is independent of all choices. Changing the root or the root of unity does not change the quotient coordinate, changing the uniformizing isomorphism costs at most a sign, and changing the place conjugates the marking. At infinity take the standard fundamental domain parameter $\tau$ and $w_\infty((x\tau+y)/n)=x$. Put
$$
                Y=2\pi\operatorname{Im}\tau,\qquad
                L_\infty=\log^+|J|,\qquad
                L_\infty+\sum_q L_q=H .
$$
At the boundary of the fundamental domain use any one such marking. The estimates hold for each choice.

**Theorem (proved).** For each orbit $A$ of primitive covectors, set $\rho_A=|A|/|(V^\vee)^*|$. Uniformly in the orbit and level,
$$
 \left|L_\infty\mathbf1_{w_\infty\in A}
        +\sum_q L_q\mathbf1_{w_q\in A}-\rho_A H\right|
                     \ll 1+\frac{1}{e^{Y/n}-1}\ll 1+\frac nY .       \tag{1}
$$
The constants are absolute. The orbit densities are bounded below by a positive absolute constant. Along any sequence with $H\to\infty$ the right side is $O(H/\log(2H))$. The same conclusion holds for a union of these orbits. For a union invariant by all unit scalars, the first bound in (1) can be sharpened to
$$
       O\left(\frac1{e^{Y/n}-1}+\frac{\log\Phi_n(1)}n\right),         \tag{2}
$$
where $\Phi_n$ is the cyclotomic polynomial. Thus the second term in (2) is zero unless $n$ is a prime power.

Consequently every orbit other than the one at infinity must be visited by true poles of combined mass $\gg H$ for sufficiently large $H$. If there are $k$ orbits there must be at least $k-1$ distinct denominator primes, and at least $k$ if $L_\infty=o(H)$. If a sequence has $\sum_q L_q=o(H)$, the Galois action is transitive on the primitive vectors at **all** levels once $H$ is sufficiently large along the sequence. This last assertion uses the full transitivity theorem on integral sources if such sources are also admitted.

## 1. Uniformity at a minimal level

We use the group-theoretic arguments in §§3–5 of [the cyclic-degree theorem](R2119-simultaneous-transitivity-on-all-cyclic-isogeny-degrees-at-large-integral-height.md) and §§3–4 of [the primitive transitivity theorem](R2119-simultaneous-transitivity-on-all-primitive-points-at-large-integral-height.md). None of those steps uses integrality. Specifically:

* A large full-image prime is excluded by the independent special-linear action, and a remaining prime $\ell>37$ has exponent one by the independent transitivity of good-model inertia on the higher lifts. These local steps use potential good reduction at the exceptional coefficient prime, also valid for a nonintegral source.
* With $P$ the product of the distinct primes $>37$ in $n$, the small-prime part is absolutely bounded by the independent elementary matrices argument there. Thus $n\ll P$. At each $\ell\mid P$ the independent rotations include $(\mathbf F_{\ell^2}^\times)^{12}$ in the linear image. If a fixed-prime open image input is used outside finitely many $j$-invariants, the omitted non-CM invariants can be included using the open image theorem on a fixed model of each and the persistence of squares of unipotents under all quadratic twists.
* At every level some primitive vector is negated by complex conjugation on the integral period lattice. Thus transitivity after adjoining $-I$ would imply transitivity before doing so.

If $P>1$, take any $\ell\mid P$. Projecting a $G$-orbit of primitive vectors to level $n/\ell$ gives every primitive vector there. Each fibre contains at least $(\ell^2-1)/12$ elements by independent rotations. This proves an absolute lower bound on every orbit density. For $P=1$ the level is bounded, with the same conclusion.

For the dual action, transitivity at each proper divisor follows also for primitive covectors. Indeed the number of fixed vectors of any square matrix action $g$ on $(\mathbf Z/f)^2$ equals that for $g^{-t}$ by Smith normal form applied to $g-I$. Subtracting the counts at lower divisors gives equality of the fixed primitive counts as well. Burnside's lemma gives the same number of primitive orbits on the two sides, at every level. The dual of each independent rotation group is again free on nonzero vectors, so the lower bound on densities applies equally to covectors.

Finally at any true pole $q$ the Tate criterion for each $\ell\mid P$ gives $\ell\mid v_q(J)$ and $q\equiv\pm1\bmod\ell$. Indeed $q\ne\ell$ by potential good reduction at $\ell$, the projective inertia cannot have order $\ell$, and Frobenius has eigenvalue ratio $q$ or its inverse. A split semisimple element in the nonsplit normalizer is scalar or lies in the outer coset of projective order two. Thus $P\mid(q^2-1)$ and $P\mid v_q(J)$. For $P>1$,
$$
                    H\ge L_q\ge\tfrac12 P\log P .
$$
Together with $n\ll P$ this gives $n\ll H/\log(2H)$ as $H\to\infty$, also for bounded $P$.

## 2. Inverting the Bernoulli transform without assuming line transitivity

Let $\mathcal V$ be the space of $G$-invariant complex functions supported on $V^*$ with sum zero, and $\mathcal V^\vee$ the corresponding space on primitive covectors. Use counting norms on both. Define
$$
     \mathcal B f(w)=\sum_{v\in V^*} f(v)B_2(\{w(v)/n\}),\qquad
     B_2(x)=x^2-x+1/6 .
$$
We claim $\mathcal B:\mathcal V\to\mathcal V^\vee$ is invertible with all singular values $\asymp n$.

Indeed every proper reduction of $f$ by fibre summation is zero. Each fibre sum is constant on the lower primitive vectors by transitivity there, so the sum of these equal numbers being zero makes each zero. The unnormalized additive transform $\widehat f(w)=\sum_v f(v)e^{2\pi i w(v)/n}$ therefore vanishes off primitive frequencies, since each nonprimitive frequency factors through a proper reduction. This transform is $G$-invariant on the dual and has sum zero since $f(0)=0$. By Parseval its norm is $n\|f\|_2$, and the spaces have equal dimension by §1.

Unit scalars act unitarily on the two spaces. Decompose $f$ by $f(tv)=\chi(t)f(v)$; only even characters occur. The absolutely convergent Fourier series for $B_2$ now gives
$$
                 \mathcal B f=\frac{L(2,\bar\chi)}{\pi^2}\widehat f .
$$
The terms with nonunit Fourier index vanish by the support just proved, so the character is used modulo $n$ even when induced. This also applies to the trivial scalar character. All these multipliers have absolute value between $\zeta(4)/(\pi^2\zeta(2))$ and $\zeta(2)/\pi^2$. Orthogonality proves the claim.

In particular choose $f$ with
$$
                   \mathcal B f=n(\mathbf1_A-\rho_A)
                           \quad\text{on }(V^\vee)^*.               \tag{3}
$$
Its counting norm is $O(n)$. Since every orbit of primitive vectors has size $\gg n^2$ by §1 and $|V^*|=n^2\prod_{\ell\mid n}(1-\ell^{-2})$, we have $\|f\|_\infty\ll1$. The same holds for any union, and if it is scalar-stable the solution $f$ is scalar-invariant.

## 3. The product formula with finite Tate directions

For each $G$-orbit $O$ on vectors form $U_O=\prod_{v\in O}g_v^{12n}$ at the actual point. These are nonzero rational numbers by the full-level transformation law of Siegel functions; labels denote actual torsion sections. Use the product formula on each $U_O$, divide by $12n$, multiply by the common value of $f$ on $O$ and sum. Thus no algebraic meaning for complex exponents is required.

At a true pole $q$ use the Tate expansion in the chosen local marking. Its positive-exponent factors have absolute value one. The leading term of the weighted logarithm is exactly
$$
                        -\tfrac12 L_q\mathcal Bf(w_q).
$$
The only other nonzero valuation can come from $1-\zeta_n^y$ for a vertical label with $(y,n)=1$. The sum of the absolute values of those logarithms is $v_q(\Phi_n(1))\log q$. This argument also permits $q\mid n$ since the expansion is evaluated over an algebraic closure with rational-prime-normalized valuation. The usual Tate product for Siegel functions here is the same convergent product as at the complex cusp, up to roots of unity under a change of marking, and $|q_E|_q=|J|_q^{-1}$.

At any other finite prime every $U_O$ is integral there by integrality over $\mathbf Z[j]$. The full product of the $U_O$ has absolute value $\Phi_n(1)^{12n}$ by §2 of the cyclic-degree calculation. Consequently, after division by $12n$, the total absolute contribution at all finite places beyond the displayed leading terms is $O(\log\Phi_n(1))$.

At the infinite place the leading term is $-Y\mathcal B f(w_\infty)/2$. The vertical constants have total absolute contribution $O(n)$ by the elementary sine product bound. For scalar-invariant $f$ their entire signed contribution is $O(\log\Phi_n(1))$, since $f$ is constant on the primitive vertical vectors. The positive factors cost at most a constant times
$$
          n\sum_{k\ge1}-\log(1-e^{-kY/n})
            =n\sum_{j\ge1}\frac1{j(e^{jY/n}-1)}
            \le\frac{n\zeta(2)}{e^{Y/n}-1}.
$$
Finally $|Y-L_\infty|\ll e^{-Y}$ uniformly in the fundamental domain by the cusp expansion and boundedness on the compact remainder. Substitute (3) and divide by $n/2$ to obtain (1) and (2).

The consequences follow from the uniform lower bound for the densities and $n\ll H/\log(2H)$. For the last assertion, if transitivity fails at any degree choose a least one. There is then a dual orbit not containing the infinite direction, contradicting the assumed small total finite mass.
