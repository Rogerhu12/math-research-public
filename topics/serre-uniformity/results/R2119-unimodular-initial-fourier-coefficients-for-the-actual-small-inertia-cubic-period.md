# Unimodular initial Fourier coefficients for the actual small-inertia cubic period

**Theorem (proved).** In the small-inertia case of [R66](R66-cubic-conductor-nonvanishing-and-tate-primes.md), let $K$ be the actual Cartan field, $\eta$ the actual primitive cubic rotation character over $K$, $f$ its ring conductor, $M=|D_K|f^2$ its induced Artin conductor, and $L$ the corresponding $S_3$-extension of $\mathbf Q$. Assume $M<p$. Put
$$
                         R=\left\lfloor\sqrt{(p-1)/M}\right\rfloor .
$$
There are cusp forms $h_k\in S_2(\Gamma_0(p))$ for $1\le k\le R$ with
$$
                         a_n(h_k)=\mathbf 1_{n=k}\quad(1\le n\le R)
                                                                    \tag{1}
$$
such that:

* Both $h_k$ and $h_k|W_p$ have integral Fourier coefficients at every prime away from $p$.
* Every simple newform quotient $A_g$ supporting $h_k$ satisfies
$$
               A_g(L)\otimes\mathbf Q=A_g(K)\otimes\mathbf Q.
$$

In particular the conclusion concerns the actual rotation field and requires no auxiliary choice of the cubic character. We use the published toric formula and rank theorem as checked in R76 and R69 below. The additional point is simultaneous integral interpolation for a growing number of slots.

## 1. CM separation across different conductors

Fix a common embedding into an algebraic closure at $p$. For $a$ prime to $p$ let $\mathcal O_a=\mathbf Z+a\mathcal O_K$ and reduce the curves with CM by $\mathcal O_a$ from their usual complex lattices. The reductions are supersingular because $p$ is inert. Their oriented actions are optimal: away from $p$, specialization on prime-to-$p$ torsion preserves exactly which endomorphisms are divisible by powers of the auxiliary prime (divisibility by $m$ is equivalent to killing all $m$-torsion). At $p$ the order is already maximal. Hence the intersection of the embedded field with the endomorphism order after reduction is the original order.

If $|D_K|ab<p$ the reduction of a class of conductor $a$ can equal one of conductor $b$ only for $a=b$ and the identical class. To verify this, work in the common supersingular maximal order. Write $x,y$ for the images of $a\sqrt{D_K},b\sqrt{D_K}$, using the signed fundamental discriminant, and $m=|D_K|ab$. In the definite quaternion algebra $t=\operatorname{trd}(xy)$ satisfies $|t|\le2m$, strictly if the two fields are distinct. At $p$ the residue of the maximal order in the division algebra is a commutative field. Thus the commutator has norm divisible by $p$, i.e. $p\mid4m^2-t^2$ by the traceless identities. Moreover $t\equiv2m\bmod4$, by writing $x=2u-\operatorname{trd}(u)$ and $y=2v-\operatorname{trd}(v)$ for order generators, whose trace parities equal the respective discriminant parities. For distinct fields the two positive integers $(2m\pm t)/4$ are less than $m<p$, a contradiction.

For the same field image optimality gives $a=b$. The two actions agree, since the conjugate actions induce distinct embeddings on the tangent line at the inert prime and the CM types were fixed coherently. Equivalently this is the oriented injection of [R76 §2](R76-three-point-fibres-and-cubic-nonvanishing.md). Explicitly one class is obtained from the other by an invertible ideal prime to $ap$. Compose its isogeny after reduction with the identification. The resulting endomorphism centralizes $K$ and belongs to $\mathcal O_a$ by optimality. Its kernel recovers the ideal, since on the prime-to-$ap$ torsion the CM lattice is locally free of rank one. The ideal is principal. This proves the separation including equal conductors.

## 2. A triangular array over the integers of the character field

In the supersingular divisor module take
$$
            \Theta=\sum_{u\in\operatorname{Pic}(\mathcal O_f)}
                        \eta(u)^{-1}[\operatorname{red}(E_u)].
$$
This has degree zero. Use the usual Brandt operator $T_m$ for $p\nmid m$, counting all subgroups of order $m$, including the noncyclic ones. Let $\lambda_n$ extract the coefficient of the reduction of $\mathbf C/\mathcal O_{fn}$. We claim
$$
               \lambda_n(T_m\Theta)=0\ (m<n),\qquad
               \lambda_n(T_n\Theta)=1,\qquad 1\le n\le R.           \tag{2}
$$
Every subgroup in question lifts uniquely on the corresponding CM source by prime-to-$p$ specialization. The target of an order-$m$ subgroup has conductor dividing $fm$: for an inclusion of lattices $\Lambda\subset\Lambda'$ of index $m$, $m\mathcal O_f$ preserves $\Lambda'$. Each such target therefore has conductor at most $fm$. Since $|D_K|f^2 mn<p$, §1 proves the zero assertion and reduces the diagonal to the complex target $\mathbf C/\mathcal O_{fn}$ itself.

A degree-$n$ isogeny to this target from a conductor-$f$ curve has image lattice an $\mathcal O_f$-stable sublattice of $\mathcal O_{fn}$ of index $n$. The largest such lattice is
$$
                    (\mathcal O_{fn}:\mathcal O_f)=n\mathcal O_f .
$$
Indeed in the basis $1,\omega$ of $\mathcal O_K$, multiplication of $a+fn b\omega$ by $f\omega$ forces $n\mid a$, and this suffices. The indicated lattice already has index $n$. Only the principal source contributes and there is exactly one kernel: the source and target units are $\{\pm1\}$. The exceptional maximal orders with more units have trivial class group and cannot be the source of a nontrivial cubic character when $f=1$. This proves (2) even at repeated prime powers and primes dividing $6f$.

## 3. Spectral and integral assertions

On the degree-zero module, the prime-level Brandt correspondence identifies the simultaneous eigenvalues away from $p$ with the normalized weight-two newforms at $p$, with no oldspace from level one. Denote the component of $\Theta$ in an eigenline by $\Theta_g$. As in [R76 §6](R76-three-point-fibres-and-cubic-nonvanishing.md), the explicit toric period formula of Cai–Shu–Tian (2014), Theorem 1.2, applies with $p$ inert, $\eta$ primitive and $p\nmid fD_K$. Nonzero $\Theta_g$ gives a nonzero central value for $g$ over $K$ twisted by $\eta$ or its inverse, equivalently for either by conjugation over $K/\mathbf Q$. The ordinary coordinate pairing with the toric divisor is evaluation of the corresponding eigenfunction on the CM classes, as in that proof. By [R69 §§5–6](R69-forgetful-maps-and-unconditional-rank-zero-quotient.md), including the coefficient conjugates and Bertolini–Darmon (1997), Theorem B, this implies the asserted equality of rationalized Mordell–Weil groups for $A_g$.

Take
$$
                        b_n=\sum_g\lambda_n(\Theta_g)\,g .
$$
For $p\nmid m$, $a_m(b_n)=\lambda_n(T_m\Theta)$ is integral over $\mathbf Z$. All coefficients are algebraic by the spectral decomposition of the rational Hecke module. In fact the coefficients at multiples of $p$ are integral as well: at any finite place, if a negative minimum valuation occurred, scale to make the minimum zero. The resulting form would be nonzero after reduction with the first $\lfloor(p+1)/6\rfloor$ coefficients zero, contrary to Sturm's theorem at level $p$. The minimum exists since this is a finite linear combination of normalized eigenforms with algebraic integer coefficients. Now invert (2), a triangular matrix with diagonal one over $\mathbf Z[\zeta_3]$, to obtain (1). Finally $W_p=-U_p$ on this weight-two newspace for the involutive Fricke normalization, proving the corresponding integrality. The argument needs no assertion of semisimplicity after reduction at a coefficient prime.
