# R2197 — Orbit polytopes and the exponential dimension cost of visibility in geometric powers

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-orbit-polytopes-and-the-exponential-dimension-cost-of-visibility-in-geometric-powers.md)。以下保留全部证明正文。

# Orbit polytopes and the exponential dimension cost of visibility in geometric powers

Let $E:y^2=x^3+225$ over $\mathbf Q$, $K=\mathbf Q(\sqrt{-3})$, $p$ a sufficiently large good prime of either type and $i:E\hookrightarrow A$ a closed embedding over $\mathbf Q$, with $A_{\bar{\mathbf Q}}$ isogenous to $E^g$. Put $f=1$ at a split $p$, $f=2$ at an inert $p$, and $r=p-\chi_K(p)$. We strengthen the [short integral averaging bound](../notes/2026-12-12-a-uniform-exponent-bound-for-visibility-in-all-geometric-powers-by-short-integral-averages.md). No restriction on the Sylow group is required.

**Theorem.** If a class of exact order $p^m$ in $H^1(\mathbf Q,E)$ maps to zero in $H^1(\mathbf Q,A)$, then
$$
        p^m\le (1+f(g-1))\max\left(1,\frac{2p(g-1)}{\varphi(r)}\right).
                                                                        \tag{1}
$$
In particular $g\gg p^{m/2}/\sqrt{\log\log(4p)}$. If the central CM order of $E$ acts integrally on the geometric Tate lattice of $A$ at $p$, then
$$
                           p^m\le 1+f(g-1).                             \tag{2}
$$
Here central refers to the center of $\operatorname{End}^0_{\bar{\mathbf Q}} A=M_g(K)$ in a geometric power presentation. This condition holds for instance on Weil restrictions of the original curve. At split primes the least dimension among the varieties in (2) making an actual usual $\Sha$ class of order $p^m$ vanish is **exactly** $p^m$. There is also a more precise version of (1) in terms of the spectrum of one finite-order element.

## An integral projector bound from a single orbit

Let a finite $p$-group $P$ act on a rational vector space $V$, with $P$-stable full integral lattice $L$. Let $e_P$ be the normalized average and $d=\dim V-\dim V^P$. Then
$$
                   p^{\lfloor\log_p(d+1)\rfloor}e_P L\subset L.         \tag{3}
$$
In fact take $v\in L$ and write $p^b$ for the least positive denominator of $e_Pv$ in $L$. The convex hull $\mathscr Q$ of the orbit $Pv$ lies in the affine space with $e_P w=e_P v$, of dimension $d$. Its vertices are lattice points. The only possible fixed point in $k\mathscr Q$ is $k e_P v$. Thus for $1\le k<p^b$ every orbit on $k\mathscr Q\cap L$ has size divisible by $p$. By Ehrhart's theorem the number of such lattice points is a polynomial of degree $\dim\mathscr Q$ in $k$, with value $1$ at zero. If $\dim\mathscr Q<p^b-1$, the forward difference of order $p^b-1$ at zero vanishes. Modulo $p$ the contribution from zero is $\pm1$ and all other terms vanish, a contradiction. This proves (3). It is sharp for the regular permutation lattice of a group of order $p^b$: one basis vector has this denominator and its orbit polytope is a simplex of dimension $p^b-1$.

We will need (3) for the finite representation of $P$ on a $g$-dimensional $K$-space $W$ containing a fixed line. At an inert prime regard a stable $\mathcal O_{K,p}$-lattice as a $\mathbf Z_p$-lattice in the rational representation of dimension $2g$ obtained by restriction of scalars. At a split prime choose just one embedding $K\to\mathbf Q_p$. In this case the representation in that embedding has a rational model of dimension $g$. We include details of this last assertion.

Every complex irreducible of $P$ is induced from a one-dimensional character of a subgroup, by the elementary monomial argument in the short averaging proof. The nontrivial character values of the inducing character generate $L_0=\mathbf Q(\mu_{p^a})$ for some $a\ge1$ when the irreducible is nontrivial. The field of values of the induced irreducible contains $\mathbf Q(\mu_p)$: pass to its faithful quotient and use a central element of order $p$, acting as a primitive scalar. By restriction of scalars from $L_0$ of the induced representation, the sum of the distinct Galois conjugates of this irreducible therefore occurs as an entire rational representation with an **odd** multiplicity, the degree of $L_0$ over the character field. On the other hand $K$ is disjoint from the $p$-power cyclotomic fields. The complex character of $W$ is rational, and restriction of scalars from $K$ supplies twice each of its orbit multiplicities. One can separate the orbits rationally using the sums of the ordinary central primitive idempotents over each Galois orbit. For a given orbit of multiplicity $n$, the greatest common divisor of $2n$ and the indicated odd multiplicity divides $n$. Bézout in the rational representation ring gives $n$ copies of the orbit as a virtual rational representation. It is actual by semisimplicity, since distinct rational simple modules have disjoint complex constituents and all the complex multiplicities are nonnegative. The trivial character needs no argument. This constructs the rational model and it identifies with the given representation after extension to $\mathbf Q_p$ by equality of characters and semisimplicity.

In either rational model a prescribed $P$-stable $\mathbf Z_p$-lattice is the completion of a $P$-stable rational integral lattice. For example intersect it with $L_0'[1/p]$ for any full $P$-stable integral lattice $L_0'$ in the model. This intersection lies between $p^a L_0'$ and $p^{-a}L_0'$ for some $a$ and has the prescribed completion by approximation. Thus (3) applies to the prescribed lattice with $d\le f(g-1)$. For a general finite group $\Gamma$ with Sylow subgroup $P$, composing this average with the sum of left coset representatives and dividing by $[\Gamma:P]$ proves the same bound for the normalized $\Gamma$-average. In this application the exponent may be taken to be
$$
                        c=\lfloor\log_p(1+f(g-1))\rfloor .             \tag{4}
$$

## A spectral estimate for the second CM slot

Use the notation $F,\mathcal O,T,\psi,\psi',W_1,W_2,\Gamma$ of the short averaging proof, with $W$ the geometric homomorphism space over $K$ and $\Gamma$ its finite image over $G_K$. Normalize the action by $\psi^{-1}$ to obtain $W_1\oplus \alpha W_2$, $\alpha=\psi'/\psi$. Choose $x\in G_K$ such that
$$
           \alpha(x)=t u,\qquad \operatorname{ord}(t)=r,\quad
                                     v_p(u-1)=1 .
$$
Indeed the two CM components come from the full local unit image at sufficiently large $p$. In the split case the ratio takes all unit values, in the inert case the tame quotient $v\mapsto\bar v/v$ takes all norm-one values and the logarithm of the principal quotient maps onto the trace-zero principal logarithms. The choice can already be made modulo $p^2$.

Write $X$ for the normalized operator on the two slots, and $y$ for the prime-to-$p$ part of the finite image of $x$ in $\Gamma$. The prime-to-$p$ part of $X$ is the operator acting by $y$ on $W_1$ and $t y$ on $W_2$. It preserves $T$: take the limit of positive powers with exponents tending to zero $p$-adically and congruent to one modulo the common prime-to-$p$ order. The projection onto the fixed space of this operator is integral by finite averaging. Write
$$
            d_2=\dim_F W_2[y=t^{-1}].
$$
This eigenvalue consumes at least $\varphi(r)/2$ distinct conjugate eigenvalues of the same multiplicity in the $K$-model, since $[K:\mathbf Q]=2$. The fixed line has eigenvalue one. Therefore
$$
                    d_2\,\varphi(r)/2\le g-1 .                        \tag{5}
$$
On that selected subspace in the second slot, the eigenvalues of $X$ are $u\zeta$ for $p$-power roots of unity $\zeta$. Let $J$ be the set of nonnegative $j$ for which such a root has exact order $p^j$, and put $b=|J|$. Since the space is defined over the unramified $F$, if $b>0$ then
$$
           d_2\ge\sum_{j\in J}\varphi(p^j)\ge p^{b-1}.                 \tag{6}
$$
This uses the smallest $b$ possible degrees, including $\varphi(1)=1$. The integral operator
$$
                          \prod_{j\in J}\Phi_{p^j}(X/u)
$$
kills this whole second subspace. On first-slot invariants it acts by a scalar of valuation exactly $b$, since $u^{-1}-1$ has valuation one and every successive cyclotomic quotient has valuation one as well.

First apply the integral prime-to-$p$ projection, then the displayed polynomial. The image is now in $T\cap W_1$ in normalized notation. This latter lattice is $\Gamma$-stable because the normalized Galois action there is the finite action. Apply its finite average scaled by $p^c$ from (4). Although the first two operations need not commute with $\Gamma$, the final rational map is exactly a scalar times the canonical projection onto the first-slot invariants: composing the average on the left with any polynomial in the finite image of $x$ has the effect of evaluating the polynomial at one. The same holds for the prime-to-$p$ projection. Thus $p^{c+b}$ times the desired projection preserves the lattice. By complex conjugation the other slot has the same bound, taking the conjugate choice of Galois element. In the case of integral central CM the two slots split integrally after extension to $\mathcal O$ by étaleness, so one may omit the first two operators entirely, taking cost $c$.

The primitive lattice argument from the short averaging proof now gives a true $\mathbf Q$-homomorphism $A\to E$ whose composite with $i$ is a nonzero integer multiplication of valuation at most $c+b$, or $c$ in the integral case. Indeed the given rank-one line in each invariant slot is primitive because the embedded elliptic curve has an abelian quotient, and left inverses there are equivariant because the action is scalar. Descent, complex conjugation and saturation of the rational homomorphism lattice are as in that proof. Hence $m\le c+b$ in general. Equations (4)–(6) prove (1) and (2). For the growth assertion use the classical lower bound $\varphi(n)\gg n/\log\log(4n)$.

## Exact minimum in the integral split case

Let $p$ split and let a usual locally trivial class have exact order $p^m$. Its smooth genus-one curve admits a closed point of degree $p^m$. To recall why, the degree-$p^m$ Picard torsor has a rational point by the definition of period, and the obstruction to representing the corresponding class by a rational line bundle lies in $\operatorname{Br}(\mathbf Q)$. It vanishes locally by local solubility and hence globally by the Brauer local-global theorem. Riemann–Roch gives an effective rational divisor of that degree. Each closed point degree is divisible by the period by restriction and corestriction, so there is a single point with multiplicity one. Over its degree-$p^m$ field $L$ the class dies. Under the diagonal embedding in $\operatorname{Res}_{L/\mathbf Q} E_L$ the map on cohomology is restriction by Shapiro. The geometric product has the integral central CM action and dimension $p^m$. This attains (2) for each individual class, extending the restriction-of-scalars construction in the [prime-degree comparison](../notes/2026-12-12-visibility-of-the-original-cm-curve-in-variable-abelian-varieties-and-its-sharp-prime-degree-threshold.md).

In particular a positive divisible corank forces sharp exponential dimension cost at every depth in that class of varieties. The upper construction uses the full period as dimension. It gives no saving to contradict the lower bound and does not yet establish the required infinitude of finite primary groups.
