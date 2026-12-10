# R57.391. An explicit integer for each original factor and square extraction before the ordinary test

For $s=4j\ge0$ use the primitive $L_d(j)$ of R390. For every one of the eight positive rows of R389 (labelled by its positive squarefree twisting integer), and for the extra donor $d=3$, put
$$
 I_d(s)=\frac{d^{s+2}s!}{2^{s/2}}\,
             \frac{4\sqrt d\,\pi^s L_d(j)}{\Omega^{2s+1}} .
 \tag{1}
$$
We prove $I_d(s)\in\mathbf Z$. In particular there is **no unspecified old integer** in (1). At every $s$ the reference $I_1$ is odd and $v_2(I_3)=2$. For both pairs
$(d,b)=(137,1),(219,3)$ the ratio $I_d/I_b$ is a rational square, possibly zero. This takes account of the half-period conventions; the common factorial has not been squared.

## 1. Rationality

Use $G_d(x)$ in exactly the $1/(4d)$ lattice normalization of R389 §§4–5, R390 §1. At $x=0$ the marking is that of the square complex lattice for $E_1$; the power series for nearby marks on
$\mathcal E_x:Y^2=(v^2-1)(v-2x)$ are their unique characteristic-zero torsion lifts. All coefficients belong to a single number field by the torsion addition formula and étale lifting over a power series ring in characteristic zero. For $\sigma$ fixing $K=\mathbf Q(i)$, the Galois action on the initial full $4d$-mark is given by a scalar $a\in(\mathbf Z[i]/4d)^\times$: it commutes with $i$ on a free rank-one Gaussian module. The same permutation of labels holds for the lifted sections by uniqueness. This does not assert that the deformed curve has CM.

The dyadic weight therefore contributes the same multiplier as on $G_1$, necessarily 1 since $G_1=(\sqrt{1-2x}+\sqrt{1+2x})/2$ has rational coefficients and is not zero. The odd weight contributes $(N(a)/d)$, Jacobi symbol. Indeed the norm twist restricted to odd Gaussian units is this character by quadratic reciprocity, using the odd signed discriminant $(-1)^{(d-1)/2}d$ and the Gaussian self-twist. The determinant of the original action modulo $d$ is $N(a)$, which is the cyclotomic action by the Weil pairing. Consequently this sign equals $\sigma(\sqrt d)/\sqrt d$, by the quadratic Gauss sum (the factor $i$ for $d=3\bmod4$ is fixed). Thus $\sqrt d\,G_d(x)\in K[[x]]$. Its relevant coefficients
$$
 [U^s]\,A(X(U))\,\sqrt d\,G_d(X(U))
          =4\sqrt d\,\pi^s L_d(j)/\Omega^{2s+1}                           \tag{2}
$$
are real by conjugating ideals, so are rational.

## 2. Integrality at every odd prime

Let $\mathcal O$ be the integers of a sufficiently large finite extension of $\mathbf Q_\ell$ for any odd prime $\ell$. A Hurwitz series over this ring means a series $\sum h_n Z^n/n!$ with all $h_n\in\mathcal O$. Products, inversion at a unit, substitution of a zero-constant such series, and compositional inversion at unit linear term preserve this class. These facts follow from the product and iterated chain rules, solving triangularly for the inverse. We claim
$$
                         d^2G_d(dZ)\ \text{is Hurwitz integral}.          \tag{3}
$$
The assertion includes primes dividing $d$, where direct étale lifting of the entire marking is not available.

Here are details of the lift. The curve over $\mathcal O[[x]]$ is smooth with unit discriminant. Each initial torsion point is a section over $\mathcal O$ after adjoining the initial coordinates, by properness. An initial point $P$ of any of our labels has $dP$ a primitive quarter point, so it reduces away from the identity and its negative is distinct in the residue curve. Lift it arbitrarily as a section $P_0(x)$ specializing to $P$, by smoothness; concretely its ordinate is a unit and one can hold its abscissa fixed. Then $[4d]P_0(x)$ has formal parameter $t(x)\in x\mathcal O[[x]]$ at the identity.

In the formal group over $\mathcal O[[x]]$ write $\log_x$ for the strict logarithm and $\exp_x$ for its inverse. Their series in the group parameter are Hurwitz integral over that ring: the invariant differential has integral ordinary coefficients, and one integrates and reverts. With $x=dZ$, the formal correction
$$
             \exp_{dZ}\!\left(-\frac{\log_{dZ}(t(dZ))}{4d}\right)
$$
is Hurwitz integral in $Z$. Indeed before division, the logarithm evaluated at $t(x)$ is an integral Hurwitz series with zero constant, so each positive degree $n$ picks up $d^n$; 4 is a unit. For the final composition with variable coefficients, an ordinary integral series in $dZ$ is Hurwitz integral, and the divided powers of a zero-constant Hurwitz series are integral by the multinomial formula grouped into unordered blocks. Adding this correction to $P_0(dZ)$ in the curve gives precisely its unique marked torsion lift. Its affine coordinates are Hurwitz integral: the addition map is regular at the section and identity, so the coordinates have integral expansions in the correction parameter.

To control the weight-one value without dividing by chords at coincident reductions, use the odd division polynomial $\psi_{[d]}$ of the curve (not the Hecke character). Its logarithmic derivative in the invariant differential satisfies
$$
 \partial_\omega\log\psi_{[d]}(P)=d\, e(dP)-d^2 e(P).
$$
This follows by differentiating the sigma quotient $\sigma(dz)/\sigma(z)^{d^2}$, a constant times the division polynomial by the divisor identity; the real-linear completion of zeta cancels. The same identity holds in our translated Weierstrass model by translating the abscissa to remove the quadratic term in characteristic zero. The ordinary division polynomial is integral at odd primes by its standard recurrences, and its value at $P$ is a unit there. For a direct check of nonvanishing, the division-polynomial recurrence
$\psi_{n+1}\psi_{n-1}=x\psi_n^2-\phi_n$
and the usual doubling and addition laws yield the multiplication map; alternatively specialize the divisor of $\psi_{[d]}$ over the good DVR. Its horizontal divisor is $[d]^*(O)-d^2(O)$ by flatness of the kernel. There is no vertical term: the coefficients are integral and the polynomial is not zero on the special fiber. To see the latter without a leading-coefficient assertion at $\ell\mid d$, evaluate at the 2-torsion root $v=1$. The standard recurrences give $\psi_1=1$, $\psi_3(1)=-(2(1-2x))^2$, all even polynomials vanish there, and
$\psi_{2k+1}=\psi_{k+2}\psi_k^3-\psi_{k-1}\psi_{k+1}^3$
shows inductively that every odd value is a unit (exactly one term survives for $k\ge2$). This proves the special-fiber assertion at $x=0$ needed for the inverse series.

The quarter-point value $e(dP)$ is Hurwitz integral by the tangent formula of R389 §5, since its ordinate is a unit. The logarithmic derivative is also integral on the lifted point by the unit just proved and the integral vector field $v'=2Y,\ Y'=3v^2-4xv-1$. Thus $d^2e(P)$ is Hurwitz integral. More precisely **$d e(P)$** is Hurwitz integral: it suffices to divide the differentiated division polynomial by $d$ before evaluating. For completeness, in residue characteristic $\ell\mid d$ the polynomial $\partial_\omega\psi_{[d]}$ vanishes identically on the smooth generic curve of the reduction in $x$. The divisor of the reduced function is $[d]^*(O)-d^2(O)$ by the same specialization argument at the generic point of the odd fiber. Write it as $\ell D$; the class of $D$ must be checked, since a divisor divisible by $\ell$ alone need not give an $\ell$-th power. Here $D$ is principal: its support has inverse pairs with equal multiplicities, and the only self-inverse point is $O$ since $d$ is odd. Each pair minus twice the origin is the divisor of an abscissa difference, over the algebraic closure. Thus the function is a constant times an $\ell$-th power there. Its invariant derivative is zero. As $d$ is squarefree and the odd polynomial has integral universal coefficients in our model, this proves the claimed divisibility by $d$ in $\mathbf Z[1/2,x,v,Y]/(Y^2-(v^2-1)(v-2x))$. One can also see the multiplicities directly: multiplication by $\ell$ factors through relative Frobenius, so each pullback multiplicity is divisible by $\ell$. The argument for $\ell\nmid d$ needs no division refinement. Now include the lattice factor $1/(4d)$ to get (3).

The coefficients of $A(x),B(x)$ in the R389 hypergeometric notation are Hurwitz integral: the nonzero derivatives of orders $2n,2n+1$, respectively, are $\prod_{r<n}(4r+1)^2,\prod_{r<n}(4r+3)^2$. Hence $U=B/A$, $X=U^{-1}$ have this property, and $X(dZ)/d$ does too. Substitute the latter in (3), multiply by the integral factors $A(X(dZ))\sqrt d$, and use (2). This proves integrality at every odd prime of (1).

## 3. The prime 2 and reduced ordinary witnesses

In R390 notation $I_d=d^{s+2} s! c_j B_d(j)/2^{s/2}$. The rational factor $s! c_j/2^{s/2}$ is an odd integer by the product of R389 §5. R390 (1), (3) show $B_d(j)$ is integral at 2 for all the stated $d$, including the other old marks; for the two donors use R390 §2. This finishes the integrality assertions. The ratio is $(d/b)^{s+2}Z_d(j)$, a rational square by R390 (4).

For large $s$, write $\sqrt{I_d(s)/I_b(s)}=M_d(s)/H_d(s)$ in lowest positive terms; the numerator is nonzero by R378 and the donors never vanish. Then
$$
 M_d(s)^2\mid I_d(s),\qquad H_d(s)^2\mid I_b(s),\qquad
 \log\max(M_d(s),H_d(s))\le\tfrac12 s\log s+O(s).
$$
The divisibilities follow by coprimality. For the size bound use the real analytic germs in (2) on a fixed complex disk, Cauchy's estimate and the factorial. At any sufficiently large split $p$ with $p-1\mid s$,
$$
 v_p H_d(s)=0,\qquad v_p M_d(s)\ge(1+v_p(s))\,a_d(p).                    \tag{3a}
$$
Indeed apply the individual Katz comparisons in R372, “Old factors and the cross multiplication”, to twist $d$ and donor $b$. The additional donor $3$ is a quadratic norm twist of the same infinity type and fixed odd conductor, with nonzero central value by R199. Its removed fixed Euler factors at zero are nonzero; as in R372 all fixed old changes are analytic units for sufficiently large study primes on this component. Both donor germs are units since their normalized ground values are nonzero and their ground study factors are units: $a_p(E_b)\equiv1\bmod p$ is excluded by Hasse and full rational two-torsion. The two study multipliers at $s>0$ are units by the explicit $p^s/\alpha$ in R372 (4). In each same-weight quotient all common archimedean, CM period and factorial factors cancel, and the remaining powers of $d,b$ are units. The numerator Katz ideal equals that of the corresponding original $\Theta_d^2$ up to inversion of the parameter, by R372 with R195. Evaluating the parameter on this angular ray has valuation $1+v_p(s)$ as there, yielding at least $2a_d(p)(1+v_p(s))$ for the ratio. This proves (3a) without taking an analytic square root at the study prime.

In particular, failure of G1 would force **both** nonzero reduced integer numerators at $s=p-1$ to be divisible by $p^2$ for every sufficiently large split $p$, by R243–244. The displayed size bound does not exclude this.
