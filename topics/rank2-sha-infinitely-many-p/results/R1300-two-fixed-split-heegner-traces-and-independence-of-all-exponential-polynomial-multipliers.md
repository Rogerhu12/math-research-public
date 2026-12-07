# R1300. Two fixed split Heegner traces and independence from exponential-polynomial multipliers

Use the curve names, maps, old idempotents, physical CM component and saturation theorem of [the full integral Heegner comparison](../results/R1290-odd-layer-heegner-derivatives-on-one-fixed-rank-one-curve.md). The two indefinite sources are the modular representations of $B=E_{-8}$ and $E=E_{-648}$, with old anticyclotomic characters $\xi_B=\eta$ and $\xi_E=\eta^{-1}$, respectively. Their images after the specified cubic isomorphisms are genuine points of $A=E_{-72}$. In the coordinate $\gamma=1+t$ of the anticyclotomic group $\Gamma_p$, their odd-layer ratios come from $F_p(t)\in\mathcal O[[t]]$ with $F_p(0)=0$. A nonzero $F'_p(0)$ at infinitely many good inert primes proves the original assertion for fixed $E$. We calculate an auxiliary split-prime trace at which its order drops by one. We also give fixed modular parametrizations with an identically double-zero ratio at *all* such primes. These parametrizations have a different local test from the required one.

## Complete trace at a fixed split prime

Let $\ell\nmid 6p$ be split in $K$ and write $\mathfrak l\bar{\mathfrak l}=(\ell)$. Let $y^{\mathrm{off}}_{i,n,\ell}$ denote the sum of the $\ell-1$ outgoing isogeny terms off the split torus apartment, with the **same** entire old and $p$-level projections as $y_{i,n}$. This definition is the unnormalized sum, including multiplicities before discarding automorphisms. At positive $p$-conductor the local split units act transitively on these neighbors, with stabilizer the units of $\mathbf Z_\ell+\ell\mathcal O_{K_\ell}$ modulo scalars. Thus it is exactly the original trivial-angle trace at the new prime. The two directions in the apartment are the $\mathfrak l$ and $\bar{\mathfrak l}$ ideal actions. Put $g=\operatorname{Art}_{K_\infty/K}(\mathfrak l)$ and absorb the complete reciprocity convention in the simultaneous choice of $g$ and $\xi_i(\mathfrak l)$. Define
$$
 V_i=\xi_i(\mathfrak l)g+\xi_i(\mathfrak l)^{-1}g^{-1}.
$$
Replacing both orientations by their inverses leaves $V_i$ unchanged. Separating the two apartment neighbors from the full $T_\ell$ correspondence gives
$$
 y^{\mathrm{off}}_{i,n,\ell}=(a_\ell(i)-V_i)y_{i,n}.
 \tag{1}
$$
Indeed the entire old ray sum can be translated term by term by either ideal. Its old character gives the indicated cubic scalar, and its remaining class is precisely the $\Gamma_p$ action on the point. The two cubic isomorphisms to $A$ are $\mathcal O_K$-linear and commute with the remaining $p$-direction. Before this transport the modular maps are eigenmaps for the *respective* Hecke operators. The sum of all $\ell+1$ terms therefore acts by $a_\ell(i)$, retaining the difference between the two eigenvalues. This proves (1) at every odd layer, hence in the inverse limit of the point lattices. If the split-prime old convention is replaced by its conjugate in just the notation for the toric character, use the matching inverse throughout.

For an element $g=(1+t)^{b_{\ell,p}}$, its exponent $b_{\ell,p}\in\mathbf Z_p$ is nonzero. In fact $K$ has class number one. Writing $\mathfrak l=(\alpha)$, reciprocity identifies its anticyclotomic pro-$p$ image with the principal-unit part of $\alpha/\bar\alpha$, up to inverse and a fixed unit normalization. The quotient has unequal valuations at the two primes over $\ell$, so is not a root of unity. The logarithm on this unramified local field vanishes on units precisely at roots of unity. This proves the claim without a non-Wieferich hypothesis.

Let $c_i=a_\ell(i)-V_i$. Since the original reference generates its signed lattice, the quotient of the two off-apartment traces in the total fraction field of $\mathcal O[[t]]$ is exactly
$$
 F^{\mathrm{off}}_{p,\ell}(t)=\frac{c_B(t)}{c_E(t)}F_p(t).
 \tag{2}
$$
One uses the compatible original point coordinates for this equality; even characters absent from a single odd layer do not determine a different quotient. Passing to the inverse limit as in R1290 eliminates the ambiguity.

At $\ell=7$ both cubic angles are nontrivial, and a direct count gives $a_7(E)=-5,a_7(B)=4$. Thus $c_E(0)=-4,\ c_B(0)=5$ and
$$
 (F^{\mathrm{off}}_{p,7})'(0)=-5F'_p(0)/4.
$$
At $\ell=331$ both cubic angles are again nontrivial, $a_{331}(E)=-1,\ a_{331}(B)=32$. Now $c_E(0)=0,\ c_B(0)=33$ and
$$
 c'_E(0)=-(\xi_E(\mathfrak l)-\xi_E(\mathfrak l)^{-1})b_{331,p}\ne0.
$$
Hence (2) is regular in the local ring at $t=0$ over $K_p$ and
$$
 F^{\mathrm{off}}_{p,331}(0)=\frac{33}{c'_E(0)}F'_p(0).
 \tag{3}
$$
The denominator may have positive $p$-adic valuation. Formula (3) does not assert that the meromorphic quotient is integral in the full Iwasawa algebra. The two individual traces at the augmentation both vanish. Nonvanishing of a new nontrivial ring-class component cannot by itself determine (3). For $p\nmid330$ the trivial and nontrivial components of this tame trace split integrally. The MW coordinate of the **residue of the true quotient** in (3) still needs a nonvanishing input.

For a reproducible finite arithmetic check, use for each $d$ the sum $a_\ell(E_d)=-\sum_{x\bmod\ell}(\frac{x^3+d}{\ell})$ and Euler's criterion. The following self-contained code computes all the constants.

~~~python
for ell in (7, 331):
    def trace(d):
        result = 0
        for x in range(ell):
            value = pow((x**3 + d) % ell, (ell - 1) // 2, ell)
            result += 1 if value == ell - 1 else -value
        return result
    assert pow(3, (ell - 1) // 3, ell) != 1
    expected = (-5,4,1) if ell == 7 else (-1,32,-31)
    assert tuple(trace(d) for d in (-648,-8,-72)) == expected
~~~

## What is required from the common differential-equation lattice

Suppose fixed forms at the CM disc have a common weight factor $A(z)^w$ and coordinate $u$, with $f_i(z)=A(z)^w r_i(u(z))$, $A(0)u'(0)\ne0$. For any finite number $M$ of actual such sources, consecutive Taylor rows satisfy exactly
$$
 \det_{0\le j<M,1\le i\le M}[z^j]f_i
 =A(0)^{wM}u'(0)^{M(M-1)/2}
   \det_{0\le j<M,1\le i\le M}[(u-u(0))^j]r_i(u).
 \tag{4}
$$
The changes of variable and common multiplicative factor both act by lower triangular matrices with the displayed diagonal. For $M=2$ this includes the usual Wronskian identity. The row $[z^{m-1}](f_1 f'_2-f_2 f'_1)$, by contrast, involves all pairs of Taylor indices summing to $m$. Restricting to indices divisible by $p+1$ before taking the determinant is a separate projection on the two factors. Equation (4) for two arbitrary sources does not identify those restricted rows.

There are genuine Hecke sources whose entire restricted analytic interpolation has a double zero. Fix $\alpha\in\mathcal O_K$ prime to the old level, equal to $1$ modulo that level, with $v=\alpha/\bar\alpha$ not a root of unity. Its fixed CM isogeny branch is the standard $GL_2^+(\mathbf Q)$ correspondence fixing the chosen CM point upstairs in the complex uniformization. On its disk, $z=(\tau-\tau_0)/(\tau-\bar\tau_0)$, the branch acts by $z\mapsto vz$ or its inverse. This follows by conjugating the real Möbius action to the disk centered at $\tau_0$. Pull back all finitely many maps to the common intersection of their congruence subgroups. After the constant differential normalization the pullbacks act on the weight-zero centered logarithmic germs by this substitution. On weight-$w$ differential germs one first uses the common disk frame, whose automorphy factor at this center is constant. Thus the finite linear combination
$$
 H_*(z)=H(v^2z)-2H(vz)+H(z)
$$
uses genuine algebraic Hecke graphs, fixed independently of $p$. For every sufficiently large inert $p$, let $b=\gamma/\bar\gamma$ be a generator of the norm-one principal-unit line. Write $v=\omega_p(v)b^{e_p}$ with $e_p\in\mathbf Z_p$ and $\omega_p(v)^{p+1}=1$. At every integer index $m\in(p+1)\mathbf Z_{\ge0}$,
$$
 [z^m]H_*=\big((1+T)^{e_p}-1\big)^2\big|_{T=b^m-1}\,[z^m]H.
$$
The displayed bounded analytic multiplier has zero first derivative at the origin for every such prime. If $H$ has at least two nonzero coefficients with different multipliers, $H_*$ is not proportional to $H$ and their ordinary Wronskian is nonzero. More generally applying the same second difference to an already interpolated numerator retains its original eigenvalues at every prime away from these fixed correspondences, while changing its local test at their supporting primes. Consequently the original unmodified spherical vector and the full traces in (1) are substantive data in any use of a determinant or height estimate. This example is not the curve or the pair of native vectors in the main problem.


## Independence from finite exponential-polynomial multipliers

Write $H_i(z)=\sum_{n>0}h_{i,n}z^n$ for the centered characteristic-zero logarithmic Heegner germs of the two genuine maps, in their common horizontal coordinate. Their differentials are pullbacks of the original modular differentials on the indefinite curve, including the old projectors. Multiplying the disk coordinate by its common fixed period rescales both coefficients by the same power and has no effect on any equality below. In the algebraic normalization the $h_{i,n}$ belong to a fixed number field. The integral analytic comparison at an inert $p$ is
$$
 h_{B,n}=F_p(b^n-1)h_{E,n}\qquad (p+1\mid n,\ n>0),
$$
in its specified generator. The result here applies just as well to the multiples of any fixed positive $d$.

An exponential-polynomial sequence means $\sum_{\lambda}P_\lambda(n)\lambda^n$ with finitely many nonzero bases and fixed polynomials. Suppose two such sequences over $\mathbf C_p$ satisfy
$$
 U_n h_{B,n}=V_n h_{E,n}\qquad(d\mid n,\ n>0).
 \tag{5}
$$
Then **both sides of (5) are zero for every indicated index**. In particular the nonzero actual comparison on its nonzero reference support has no quotient-of-exponential-polynomials presentation with a denominator nonzero there. Powers of a fixed finite-dimensional matrix, including its Jordan factors, are covered after omitting the finitely many initial indices supported by a nilpotent block. Omitting finitely many initial indices in (5) is justified at the end of the proof.

Embed the field generated by the finitely many coefficients and bases over the fixed algebraic coefficient field into $\mathbf C$, extending its prescribed complex embedding. Such an embedding exists for any finitely generated extension in characteristic zero by choosing a transcendence basis and then extending through the finite algebraic extension. For the chosen bases the transformations $g_\lambda:z\mapsto\lambda z$ are complex Möbius maps in the upper-half-plane coordinate $\tau$. They map a sufficiently small neighborhood of $\tau_0$ into the upper half plane, including when their coefficients are nonreal. A rotation is projectively rational precisely when $\lambda\in K^1=\{\alpha/\bar\alpha:\alpha\in K^\times\}$, by the rational stabilizer of the oriented CM point. In this direction membership in the stabilizer means preserving its second, conjugate eigendirection as well. Every projectively rational map in this stabilizer is represented by a positive-determinant matrix.

Average (5) over all $d$th roots of unity, then differentiate. On functions the operator for the factor $n^r$ is $(z\partial_z)^r$. After differentiating it is the iterated Lie derivative $\mathcal L_V^r$ on differentials, where $V=z\partial_z$; these operations commute with all $g_\lambda$. Sort all the occurring rotations $\zeta\lambda$ by cosets of $K^1$ in $\mathbf C^\times$ and choose one representative $\rho$ per coset. The remaining rotations are projectively rational, so a common finite modular cover realizes their pullbacks as algebraic cuspidal differentials. The resulting identity of analytic germs is
$$
             \sum_\rho g_\rho^*\sum_r\mathcal L_V^r M_{\rho,r}=0.
 \tag{6}
$$
Here $M_{\rho,r}$ is the difference of a combination from the $B$ source and one from the $E$ source. Each combination consists only of actual projectively rational translates on the finite cover.

Set $\tau_\rho=g_\rho\tau$. The $j(\tau_\rho)$ for different cosets satisfy no modular-polynomial relation. In fact such an identity on a disk places the two arguments in a fixed rational Hecke correspondence. Lifting its finitely many branches on a smaller disk away from ramification gives an equality of Möbius maps by analytic continuation (taking a modular deck transformation if necessary). This would make the ratio of the two representatives an element of $K^1$. All $\tau_\rho$ are nonconstant rational functions of $\tau$. Thus the derivative version of Ax–Schanuel gives algebraic independence of the $3s$ functions $j_\rho,j_\rho',j_\rho''$ over $\mathbf C(\tau)$, where $s$ is the number of cosets and primes denote derivatives with respect to $\tau_\rho$. Indeed the source has derivative rank one and the field generated by its arguments has transcendence degree one. [Pila and Tsimerman, Theorem 1.3 and the differential equation in §2.4](https://arxiv.org/pdf/1412.8255).

Here is the algebra needed to separate (6) even in the presence of polynomial factors. In a single coset the coefficient of a modular differential in the $\tau_\rho$ coordinate is $C(j_\rho)j_\rho'$, with $C$ algebraic over $\mathbf C(j_\rho)$ because the modular cover is finite. Work over the compositum of the finite coefficient fields, algebraic over $\mathbf C(\tau,j_1,\ldots,j_s)$. The pairs $j_\rho',j_\rho''$ are still jointly algebraically independent there. Give the two variables of each pair weights $1,2$. The Schwarzian equation expresses $j_\rho'''$ as a sum of a rational multiple of $(j_\rho'')^2/j_\rho'$ and a rational function of $j_\rho$ times $(j_\rho')^3$, both of weight three. Differentiating an algebraic coefficient with respect to $\tau_\rho$ introduces one factor $j_\rho'$. Consequently differentiation of an expression without explicit $\tau_\rho$ raises its jet weight by one. Differentiating the rational coefficients coming from the vector field $V$ or from $g_\rho$ introduces no jet of any coset. In particular every coset's part of (6) is a finite sum of terms of *strictly positive* weight in its own pair and weight zero in every other pair. Independently scale $(j_\rho',j_\rho'')$ by $(a,a^2)$ over the coefficient field. Algebraic independence guarantees that this preserves every polynomial identity after clearing denominators. Since only the terms of the chosen coset have a positive power of $a$, each of its positive weight components vanishes separately.

For a given coset take the largest $r$ for which $M_{\rho,r}$ occurs, with coefficient $m_{\rho,r}(\tau_\rho)$ in the upper-half-plane coordinate. In the corresponding expression the weight-$r+1$ part is a nonzero rational function of $\tau$ times $(\partial/\partial\tau_\rho)^r m_{\rho,r}$. To see this, in the variable $\tau_\rho$ write $V=v(\tau_\rho)\partial_{\tau_\rho}$ with nonzero rational $v$. On form coefficients its Lie derivative is $v\partial_{\tau_\rho}+v'$. The unique order-$r$ derivative has coefficient $v^r$; every term in which one differentiates a rational coefficient or uses $v'$ has smaller jet weight. Pulling back the form to $\tau$ introduces a nonzero rational factor. Therefore $m_{\rho,r}^{(r)}=0$. This cusp form is either zero outright when $r=0$, or a polynomial in $\tau_\rho$ when $r>0$. On the common congruence cover its expansion at infinity tends to zero as the imaginary part tends to infinity. The polynomial is therefore zero. Descending on $r$ proves $M_{\rho,r}=0$ for all $\rho,r$.

Choose a good split rational prime $\ell$ outside the supports of all the finitely many rational translates and the tame level, with $\eta(\mathfrak l)\ne1$. Such primes exist by the cubic ray character or Chebotarev in $D/\mathbf Q$. Both transported differentials still have their respective good Hecke eigenvalues. These eigenvalues differ: if $\varphi_E(\mathfrak l)=\pi$, equality of the two traces would give $\pi/\bar\pi=-(1-\bar\xi)/(1-\xi)$ for a nontrivial cubic root $\xi$. The right side is a root of unity, whereas the ideal of $\pi/\bar\pi$ has opposite valuations at $\mathfrak l,\bar{\mathfrak l}$. On the common cover all the finitely many rational translates retain the given eigenvalue because their components at $\ell$ preserve the spherical lattice. Applying $T_\ell$ to the vanishing of each $M_{\rho,r}$ shows that its $B$ and $E$ combinations vanish separately. Undoing the positive-weight filtering proves the asserted termwise zero on each side of (5).

If (5) holds after finitely many exceptions, the right side of (6) before the vanishing argument is the differential of a polynomial in $z$, and hence has weight zero in every jet pair. The same independent scalings still kill all the positive weight components. Thus the two input combinations vanish separately and the possible finite exceptions vanish as well if the original exponential formulas are used there. In applying this to an arbitrary matrix with a nilpotent block, this last conclusion concerns the nonzero eigenvalue part; the nilpotent summand can only contribute to the finite initial indices.

For $d=p+1$ the genuine integral comparison is nonzero, and infinitely many supported indices have nonzero reference and nonzero comparison value. Therefore no finite constant-coefficient linear recurrence, nor a quotient of two such recurrences defined on that support, can give these native ratios. This includes the special case of a rational function of $b^n$ for a chosen algebraic CM generator, and the proof allows that generator to vary. It excludes that proposed finite-dimensional model of the *whole sequence*. The nonvanishing of its single augmentation derivative at infinitely many study primes remains open.

