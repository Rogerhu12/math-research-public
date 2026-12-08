# A fixed quaternionic theta coefficient for the complete 219 four-colour index

Take the [actual R3](../../Astra-ShaPair-c9c9d1e4-20261205/results/R3-the-four-colours-and-original-219-brandt-product.md) normalized Hurwitz generators and its 48 unoriented matrices $J=A i+B j+C k$, with $A>0$, $J^2=-d$, $d=219$. Fix one of those matrices $J_0$. For $h$ in the four dyadic arguments $V_0$ let $w_J(h)=4\mathbf1_{c(J)=h}-1$. Always $\sum_Jw_J(h)=0$. Let $q=\beta_0\bar\beta_0$ be one of the split four-colour auxiliary primes, so $q$ splits in $K$ and is inert in $k=\mathbf Q(\sqrt{-219})$; keep $m=p^a\mid q-1$ and the actual discrete logarithm $j_q:\mathbf F_q^\times\to\mathbf Z/m$. Let $\mathcal N(t)$ be the integer quaternions $\gamma=a+bi+cj+ek$ of norm $t$ with $a=1\bmod4$ and $b,c,e$ even. In particular $\mathcal N(t)$ is empty unless $t=1\bmod4$. Use the R3 label $h(\gamma)=(b/2,c/2,e/2)$ modulo the diagonal and 2. Multiplication in this norm-one-mod-four congruence set adds these four labels, and conjugation leaves the label unchanged.

For integral $\gamma$ define the signed scalar
$$
 b_J(\gamma)=-\tfrac12\operatorname{Tr}(\bar\gamma J\gamma J_0)\in\mathbf Z.
$$
At $q$, use the matrix model in which the R3 row quadratic is $F_J(x)=\det\binom{x}{xJ}$. For any reduction of $\gamma$ of rank one, with left kernel $x$, the number $b_J(\gamma)$ is a fixed nonzero scalar (depending on $\gamma,J_0$ and the choice of row representative) times $F_J(x)$. Indeed writing $\gamma=uv$ as a column times a row, its adjugate is $wx$ for an appropriate column $w$, and the scalar expression factors as $-\frac12(xJu)(vJ_0 w)$. The first factor is a scalar times $F_J(x)$ because $xu=0$. The second cannot vanish because $J_0$ has no rational eigenline at $q$. Thus every rank-one argument is allowed, with no exceptional rows. For $t\ge1$ put
$$
 a(t)=\sum_{\substack{\gamma\in\mathcal N(qt)\\\gamma\not\equiv0\bmod q}}
              \sum_J w_J(h(\gamma))\,j_q(b_J(\gamma))\in\mathbf Z/m.
$$
The whole weight-two series satisfies
$$
               \sum_{t\ge1}a(t)e^{2\pi i t z}
                  =j_q(\mathcal B_q)\eta(4z)^2\eta(8z)^2
                      \quad \pmod m .                               \tag{1}
$$
In particular its coefficient at $t=1$ is the original signed index including all colours and all rows. The left side has a second realization by products of binary theta series for the same fixed quadratic field $k$.

To prove (1), for every $\gamma$ in the sum use its rank-one left kernel to choose the unique $\beta\in\mathcal N(q)$ with the same left kernel. Then $\alpha=\bar\beta\gamma/q$ is integral locally at $q$ (the columns of $\gamma$ lie in the image of $\beta$) and everywhere else. As $q=1\bmod4$ it has the same defining coordinate congruences, and $N\alpha=t$. Conversely all $\beta,\alpha$ of these norms occur except the pairs $\beta\alpha\in qO$. In the allowed pairs the row is $x_\beta$. Thus the inner sum is $\sum_Jw_J(h(\beta)+h(\alpha))j_q(F_J(x_\beta))$ since the $J$-independent scalar cancels. We can now include the excluded pairs in this last expression. If $q\mid t$ and $\beta\alpha\in qO$, we have $\alpha=\bar\beta\alpha'$ uniquely for $\alpha'\in\mathcal N(t/q)$, including cases when $\alpha$ itself vanishes modulo $q$. For each such $\alpha'$ the combined weight is $w_J(h(\alpha'))$. Using the standard representatives $(u,1),(1,0)$, the product of $F_J$ over all projective rows is $4d$ for every $J$, by its nonsplit discriminant $-4d$. Hence the excluded contributions sum to zero by $\sum_Jw_J(h(\alpha'))=0$. Other representatives only change a scalar independent of $J$ inside the product. This also proves the formula when $t$ has arbitrarily large $q$-adic valuation.

For every $J$ the function $w_J$ belongs to the span of the three nontrivial characters of $V_0$ over $\mathbf Z[1/2]$. For a nontrivial character the generating function of $\sum_{\alpha\in\mathcal N(t)}\xi(h(\alpha))$ is independent of $\xi$ by permuting the imaginary coordinates. Directly it is
$$
 \tfrac12\vartheta_2(8z)\vartheta_3(8z)\vartheta_4(8z)^2
 =\eta(4z)^2\eta(8z)^2 .
$$
Here $\vartheta_j$ use the classical argument $e^{\pi i\tau}$: the real coordinate $1\bmod4$ gives half the contribution of odd integers, two even coordinates carry the alternating sign on half their value, and one even coordinate has no sign. The equality follows from Jacobi's triple product. This yields $\sum_\alpha w_J(h(\beta)+h(\alpha))=a_t(E_1)w_J(h(\beta))$. Summing the original R3 formula over $\beta,J$ proves (1).

The earlier [Gaussian divisor expression](../../Astra-ShaPair-c9c9d1e4-20261205/results/R11-gaussian-divisor-sums-for-the-original-219-product.md) reads the coordinate paired with $j^2=-1$, giving two exceptional rows and a single varying-coordinate divisor sum. Here the two planes have quadratic field $k$ because the two marked quaternions have the same square, and there is no split-axis prefactor.

For the binary decomposition let $c=2d$, $x_\pm=d\gamma\mp J\gamma J_0$. They lie in the two rational planes $Jx=\pm xJ_0$, each a one-dimensional right $k$-space. The reduced norm on either is a positive rational multiple of the field norm, as is seen after choosing any nonzero rational generator. They are orthogonal, $x_++x_-=c\gamma$, and
$$
 N x_\pm=c(dN\gamma\pm b_J(\gamma)).
$$
The lattice of all such pairs with a given old congruence $h(\gamma)$ is a finite disjoint union of products of cosets of fixed two-dimensional lattices in these planes. For example take the integral plane lattices $L_\pm=\mathbf Z^4\cap\{Jx=\pm xJ_0\}$. Given their vectors $x_\pm$, the sole conditions are that their sum represents $c\mathcal N$'s coordinate congruences and the selected $h$; these are congruences modulo $4c$ on each coordinate. Then $\gamma=(x_++x_-)/c$ has the stipulated congruences, and applying the two projections proves recovery. These finite choices are independent of $q,p,a$. Write each product coset $C_+\times C_-$ with coefficient $w_J(h)$. Form the binary theta series
$$
 \Theta_C^{[1/2]}(t)=
    \sum_{\substack{x\in C\\ q\nmid Nx}}[Nx]^{1/2}t^{Nx}
       \in O[C_m][[t]].
$$
The square root means raising a group element to $2^{-1}\bmod m$. At every complex character this is the indicated finite Dirichlet twist of a fixed positive binary lattice-coset theta series. At index $c^2qt$ the norm constraint gives $N\gamma=qt$; since $q$ is inert in $k$ and good for these fixed lattices, $Nx_+$ and $Nx_-$ both are units exactly when $\gamma\bmod q$ has rank one. For instance if $\gamma$ has that rank the previous scalar formula and $Nx_\pm\equiv\pm c b_J$ suffice; rank-zero matrices give both norms zero. Thus at this index
$$
 [c]^{-1}[Nx_+]^{1/2}[Nx_-]^{1/2}=[b_J(\gamma)]
$$
because $[-1]=1$. Taking the first augmentation coefficient of the sum of products $\sum_{J,C}w_J(h)[c]^{-1}\Theta_{C_+}^{[1/2]}\Theta_{C_-}^{[1/2]}$ at that index gives exactly $a(t)$. Here $[c]$ is the group label of the rational residue $c\in\mathbf F_q^\times$ for its discrete logarithm, with $[u]$ defined for rational $u$ by the same convention. The angle in this paragraph is on the single cyclic group of $\mathbf F_q^\times$ in the split row. This statement applies to the first augmentation coefficient; the special row-rescaling in (1) uses the addition law of $j_q$ and the zero sum of the old vector.

The good $q$-level in (1) is also visible locally. At fixed $h$ let $\psi_h$ on $M_2(\mathbf F_q)$ be supported on rank-one matrices and equal to $L_h(x)=\sum_J w_J(h)j_q(F_J(x))$ there, where $x$ is the left kernel. Its value is independent of the scaling of $x$, and $\sum_xL_h(x)=0$. For the polarization of $\det/q$, the finite Fourier pairing is $\operatorname{Tr}(\operatorname{adj}(X)Y)$. On all the nonzero matrices with fixed image line $U$ the exponential sum is $q^2\mathbf1_{\operatorname{im}Y\subseteq U}-1$, by summing the two coordinates of a row. Hence the normalized $q^{-2}$ Fourier transform gives $\psi_h$ on rank one, zero at zero and on the nonsingular matrices. This is a computation over a cyclotomic extension of the coefficient ring with $q$ inverted, descending to the displayed values. The integral unipotent in the Weil representation acts trivially on the support, and the split norm form has Weil index 1. Thus this actual first-jet test is spherical on the modular-form side at $q$. Formula (1) still requires a nonzero scalar: old modular coefficients and the self-dual local test alone do not determine it.

## Original source pins

The normalized generators, all four dyadic colours and the original product are from the registered R3 in session `Astra-ShaPair-c9c9d1e4-20261205`, blob `b2a8401aa948a99272f2eebbaead7b1e9072ee65`. Its earlier Gaussian-divisor R11 is blob `087628f90ac3fad1df9cfec818601768c329e37b`. The full depth comparison at the exceptional ray is [R57.80](R57-eightieth-supplement-both-sides-of-the-original-split-four-colour-comparison-on-one-robert-function.md), commit `672ee0495adb1ce47aecc755bbe88898a5a1d6fa`; no nonzero numerator is inferred from the reference unit.
