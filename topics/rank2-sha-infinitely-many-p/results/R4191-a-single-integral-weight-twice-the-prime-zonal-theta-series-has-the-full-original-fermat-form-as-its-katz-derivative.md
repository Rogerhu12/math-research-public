# R4191 — A single integral weight-twice-the-prime zonal theta series has the full original Fermat form as its Katz derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-single-integral-weight-twice-the-prime-zonal-theta-series-has-the-full-original-fermat-form-as-its-katz-derivative.md)。以下保留全部证明正文。

# A single integral weight-twice-the-prime zonal theta series has the full original Fermat form as its Katz derivative

Let $p>3$ be sufficiently large and inert in $K=\mathbf Q(\sqrt{-3})$. Write $A_{\rm H}$ for the Hasse invariant and $\Theta=Q\,d/dQ$ on Fourier expansions. For each of the two original old cubic colors $q=19,37$ there is an explicit holomorphic cusp form $G_{q,p}$ of weight $2p$, level $27$, integral at $p$, with the exact identity of full classical reductions
$$
              A_{\rm H}^{\,2} F_{q,p}=-\tfrac12\Theta G_{q,p}
                        \quad\text{in }S_{3p+1}(\Gamma_0(27);\mathbf F_p).
                                                                        \tag{1}
$$
Here $F_{q,p}$ is the [genuine unprojected weight-$p+3$ form](../notes/2026-12-14-a-fixed-weight-two-supersingular-pairing-and-a-unit-inverse-square-trace-for-the-original-fermat-first-digits.md) of the signed first inert Fermat orbit. Every coefficient $a_m(G_{q,p})$ with $p\mid m$ is zero modulo $p$. In particular the [integral eta form with coefficients $B_j$](../notes/2026-12-14-an-integral-eta-product-undoes-both-integrations-in-the-actual-fermat-digit-and-transfers-every-denominator-to-its-own-norm.md) gives directly, with $p=6N-1$, $m=3j+1$,
$$
 \frac{U_{q,p}}p=
 \frac{\displaystyle\sum_{j=0}^N B_{N-j}a_m(G_{q,p})/m}
      {\displaystyle\sum_{j=0}^N B_{N-j}a_m(f_0)/m}\pmod p .           \tag{2}
$$
The denominator is a unit. Both inputs in (2) are honest cusp forms, read with the same single integration at the same cusp. The varying form in the numerator is obtained by dividing one specified integral zonal theta series by $p$.

## The complete shell including imprimitive paths

Use the maximal order $\mathcal O=\mathcal O_K+\mathcal O_K J$, $J^2=-1$, of the [two explicit old packets](../notes/2026-12-14-the-first-unprojected-coefficients-of-the-two-original-fermat-rows-are-the-logarithms-of-two-explicit-independent-rational-numbers.md). For $(m,3)=1$ consider all $\beta=a+bJ\in\mathcal O$ with $Na+Nb=qm=:H$. Give each $\beta$ the following mass. Use the old scalar $\phi_0(\beta_3^{-1})$, the conductor-$27$ weight-two test normalized to be one at the passive point. At $q$ assign mass zero to a horizontal kernel or to the zero matrix. Otherwise $\beta\bmod q$ has rank one, with off-axis kernel of slope $t\in\mathbf F_q^\times$; multiply by $1$ on the cubes and $-1/2$ on the noncubes. Divide by $36$, from the twelve maximal-order units and the three directions for one ring class. Denote the resulting signed sum, with an additional test function $B(\beta)$, by $S_{q,m}(B)$. In particular its old data do not depend on $p$. Define its Fourier coefficients to be zero when $3\mid m$.

To verify this prescription, compose the genuine old colored neighbors of norm $q$ with the integral norm-$m$ correspondences. A chain in the maximal order is represented by a final integral quaternion of norm $qm$ together with its norm-$q$ right factor up to a maximal unit. If $\beta\bmod q$ has rank one, its kernel specifies the unique possible factor class: locally a matrix with that kernel has the form $hg$ with $g$ of elementary divisors $(1,q)$ and $h$ integral. This follows by choosing the kernel line as the second basis vector, which makes the second column divisible by $q$. The local factor ideals are principal in the norm-Euclidean maximal order; thus this local test is also sufficient globally. If $\beta\bmod q=0$, every norm-$q$ factor is allowed and their signed total is zero. The old scalar and the endpoint of the final quaternion do not depend on which such factor is chosen. The two horizontal factors have no active weight. This includes $q\mid m$ and all multiple-edge elementary divisors of the ordinary Hecke operator. Left maximal units preserve the kernel; multiplication by $J$ on the left interchanges $Na,Nb$ and fixes the old scalar. Consequently the distribution is symmetric under their interchange.

Choosing the raw representatives only at $3$ makes this old scalar valid for the composite path as well: a change of representative at maximal level uses a maximal unit, whose action fixes the toric endpoint for the even zonal degrees used below. For the divided original cocycle the subtraction associated to the ancestor, rather than the complete path, vanishes after summation: within each raw old component the coefficients of the actual active input have sum zero. This is the componentwise subtraction in the [short integral projection](../notes/2026-12-14-a-short-integral-hecke-projection-and-a-positive-integer-supported-on-small-primes-for-each-original-fermat-first-digit.md). At degree zero the signed Hecke value is therefore
$$                             S_{q,m}(1)=0                                \tag{3}$$
for every $m$ prime to three, since the scalar old space is the line of $f_0$ and its active period vanishes. Symmetry also gives $S_{q,m}(Na)=0$.

## One characteristic-zero holomorphic form

Let $P_d(X)$ be the Legendre polynomial normalized by $P_d(1)=1$. Use the even degree $d=p-1$. Define the genuine classical Fourier coefficients
$$
           a_m(H_{q,d})=m^d\, S_{q,m}\!\left(
                                   P_d(1-2Na/H)\right).
                                                                         \tag{4}
$$
The automorphic realization in (4) is useful. On the real norm-one quaternions take the degree-$d$ spherical harmonic representation on the unit two-sphere. The coefficient between its two *unit torus-fixed vectors* for the initial and final axes is $P_d$ of the cosine of the angle, by the addition formula for spherical harmonics. In the coordinates $a+bJ$ that cosine, up to a harmless reversal for even $d$, is $(Na-Nb)/H$. Equivalently the normalized zonal harmonic with value one at its axis is $P_d(\cos\theta)$, as follows from the degree-$d$ spherical Laplace equation. The maximal units lie in the torus normalizer and fix this zonal vector for even $d$. Thus the raw seed is well defined by tensoring this vector with the scalar old seed. The functional uses the same zonal vector at the outgoing packet, with precisely the old signed weights. The good Hecke matrix-coefficient Fourier functional of this seed and divisor has classical weight $2d+2$: unitary-to-classical normalization on the determinant-$m$ correspondence is $m^d$. Jacquet–Langlands gives a sum of the normalized newforms with the fixed conductor-three type at $3$, by coefficientwise evaluation on their good Hecke operators. It is holomorphic and cuspidal of trivial character at level $27$. At $3$, coefficients of every such newform vanish on multiples of $3$. This proves (4) also with the declared zeros there. This construction uses neither a study-prime determinant twist nor a choice of positive and negative extreme at infinity.

The form $H_{q,p-1}$ has rational coefficients integral at $p$. The homogeneous polynomial
$$
 (qm)^{p-1} P_{p-1}(1-2Na/(qm))
   =\sum_{i=0}^{p-1}c_i (Na)^i(qm)^{p-1-i},\qquad
 c_i=(-1)^i{p-1\choose i}{p-1+i\choose i}
$$
is integral. The factor $q^{1-p}$ and all fixed old denominators are units at large $p$. For $i\ge1$ one has $p\mid c_i$ and
$$
       c_i/p\equiv 1/i\pmod p,\qquad
       \frac{P_{p-1}(1-2X)-1}{p}
                    \equiv\sum_{i=1}^{p-1}\frac{X^i}{i}\pmod p.          \tag{5}
$$
Indeed $(-1)^i{p-1\choose i}\equiv1$ and the remaining binomial is $p/i$ times $\prod_{k=1}^{i-1}(1+p/k)$. By (3), the $i=0$ term in (4) sums to zero. Thus every coefficient of $H_{q,p-1}$ is divisible by $p$, including at indices divisible by $p$. The form $G_{q,p}=H_{q,p-1}/p$ is integral in the actual Fourier-expansion lattice.

For $p\nmid m$ the genuine weight-$p+3$ coefficient of the unprojected divided test is $-\tfrac m2 S_{q,m}(\sum_{i=1}^{p-1}(Na/H)^i/i)$ modulo $p$. The twisted high coefficient has absorbed the determinant phase as in the linked first-carry computation, and the good classical conversion reduces to $m$. By (3), (5), and $m^{p-1}\equiv1$, this is exactly $-m\,a_m(G_{q,p})/2$ in the residue field.

When $p\mid m$, the only monomial of the divided polynomial remaining modulo $p$ is the last, with $c_{p-1}/p\equiv-1$. On the shell $Na+Nb=qm$ the function $(Na)^{p-1}$ is the characteristic function of the quaternions primitive at $p$. Indeed if $p\mid Na$, inertness implies $p\mid a$, and then also $p\mid b$. If $p^2\mid m$ the nonprimitive subcollection is exactly $\beta=p\beta'$ on the shell of index $m/p^2$. Rational central scaling by $p$ preserves the old scalar and the projective kernel at $q$. If $p^2\nmid m$ this subcollection is empty. Thus by subtracting (3) for the two shells the primitive signed total vanishes. This proves the full $p$-depletion assertion independently of the factor $\Theta$.

## The identity at all coefficients

Both sides of (1) have weight $3p+1$. Their difference has zero coefficients away from multiples of $p$, including at all multiples of three, and therefore is killed by $\Theta$. A nonzero form killed by $\Theta$ at level prime to $p$ has filtration divisible by $p$; its filtration is congruent to its weight modulo $p-1$. This is the prime-to-level filtration theorem of [Katz, *A result on modular forms in characteristic p*](https://doi.org/10.1007/BFb0063944), or the usual theta-kernel theorem. Here no multiple of $p$ between zero and $3p+1$ is congruent to $4$ modulo $p-1$ for sufficiently large $p$. This proves (1) without an eigenspace projection, including the original weight-$p+3$ coefficients at multiples of $p$.

Finally substitute (1) into the integral eta-form convolution. For $m=3j+1\le(p+3)/2$ the derivative introduces exactly the factor $m$ and the factor $-1/2$ cancels its previous $-2$. This yields (2). The difference between the two classical cusp forms in (2) still has to be distinguished by the displayed marked functional at infinitely many primes.
