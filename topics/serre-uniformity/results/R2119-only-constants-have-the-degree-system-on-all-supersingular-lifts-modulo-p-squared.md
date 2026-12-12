# Only constants have the degree system on supersingular lifts modulo $p^2$

Let $p>37$, $q=p^2$, $k=\mathbf F_q$ and $W=W(k)$. Use the supersingular short models $E_x/k$ with $q$-Frobenius $[-p]$ and their good lifts over $W/p^2$, taken up to isomorphism. Write $\mathscr D$ for this finite set of lifted classes. For each prime $\ell\ne p$ define the operator on functions $\mathscr D\to\bar k$ by
$$
                      \mathcal B_\ell f(E)=\sum_{|C|=\ell} f(E/C)
$$
where the prime-to-$p$ kernel lifts uniquely and multiplicities are retained.

**Theorem (proved).** If $\mathcal B_\ell f=(\ell+1)f$ for all primes outside a finite set, then $f$ is constant. This also holds for functions valued in any finite-dimensional $\bar k$-space, coordinatewise.

## 1. A coordinate on the lifts

Use $\theta$ of [R1763](R1763-original-supersingular-Cartier-Kronecker-moments-and-four-marked-CM-Hasse-digits.md), §§1–3. In the given frame it satisfies
$$
        \theta^p=-\beta\bar G_{p-1},\qquad
          \beta=[X^{p-2}](X^3+AX+B)^{(p-1)/2}\in\mathbf F_p^\times .
$$
It is a coordinate in $k$ on the lifts with the special identification fixed. To recall why, $\bar G_{p-1}$ is the divided Hasse value from the lifted Eisenstein series, whose reduction on varying the short lift by $p$ times a tangent changes by minus the derivative of the Hasse invariant along that tangent. This follows from $G_{p-1}=-B_{p-1}E_{p-1}/(p-1)!$ and $-pB_{p-1}/(p-1)!\equiv-1\bmod p$. The derivative along the scaling vector is zero at a supersingular point and the derivative along the short vector $\partial=(6B,-4A^2/3)$ is $\beta$. The two vectors form a basis since the discriminant is a unit. Isomorphisms inducing the identity in the chosen frame amount precisely to the infinitesimal scalings. Hence the parameter runs bijectively over $k$. Automorphisms and changes of the special frame are handled by the weight rules below.

Under scaling the short coefficients by $(u^4,u^6)$ for $u\in k^\times$, $\theta$ is multiplied by $u^2$ and $\beta$ by $u^{p+1}$. For a normalized quotient, with differential pulling back to the original differential, R1763 (9) and (3) of [the CM vector theorem](R2119-a-supersingular-symbol-annihilating-every-inert-cm-orbit.md) give
$$
               \theta'=\ell\theta-b_C,\qquad \beta'=\ell\beta,
                     \qquad b_C=\sum_{R\in C\setminus\{O\}}X(R).
                                                                    \tag{1}
$$
Thus each function on $\mathscr D$ has a unique expression on framed models
$$
                        f(E)=\sum_{j=0}^{q-1} c_j(E_x)\theta^j
$$
with $c_j$ of weight $-2j$ in the scaling convention. This is just polynomial interpolation on all $q$ parameters followed by the isomorphism rule. In particular at an elliptic invariant the required invariance under the special automorphisms is included.

## 2. The only possible highest degrees

Suppose $j$ is the highest degree with $c_j\ne0$. By (1) the top coefficient of the eigenvalue relation gives
$$
                   \ell^j\sum_C c_j(E_x/C)=(\ell+1)c_j(E_x).
$$
Use normalized quotient frames everywhere. Put $g_j=\beta^{j+1}c_j$. It has weight congruent to
$$
               k_j=p+1+j_0(p-1)\pmod{q-1},\qquad
                   j_0\in[0,p],\qquad j_0\equiv j\bmod p+1 .
$$
For weight functions with the classical operator $\ell^{-1}\sum_C$, it therefore has the system $\ell+1$ by (1).

We give the relevant weight obstruction. For $k'=p+1+i(p-1)$ with $0\le i\le p$, evaluation on the differential-framed special curves with scalar Frobenius identifies the space of weight-$k'$ functions with
$$
                           M_{k'}/H M_{k'-(p-1)}
$$
for level-one forms modulo $p$ and Hasse invariant $H$. The kernel is given by divisibility by $H$ using its simple zeros and homogeneity as in [the disjoint Hecke support theorem](R2119-disjoint-hecke-support-of-the-shallow-symbol-and-the-supersingular-module.md). For surjectivity, write $k'=12s+4a+6b$ with $a\in\{0,1,2\}$, $b\in\{0,1\}$ and $s\ge0$. Forms have the description $A^a B^b P(A^3,B^2)$ with $P$ homogeneous of degree $s$. At a special point where the prefactor vanishes, the automorphism weight rule forces the desired function to vanish. This uses the usual extra automorphisms at $0,1728$, which are defined over $k$. At the remaining points use interpolation on their distinct projective ratios $(A^3:B^2)$. Indeed $s+1\ge\lfloor k'/12\rfloor$ and for $i\ge1$ this is at least the number of supersingular points by the Legendre count for $p>37$. For $i=0$ surjectivity is exactly the weight-$p+1$ calculation of the disjoint Hecke support theorem. The identification is compatible with $\ell^{-1}\sum_C$ by the Tate-curve normalization.

No cusp form of such weight $k'$ has the degree system outside a finite set. As in §2 of the disjoint Hecke support theorem, a characteristic-$p$ system on the cusp space lifts to a characteristic-zero Hecke system, and Chebotarev removes any finite exceptions away from $p$. Alternatively for the true eigenvector one first extends the system to the remaining Hecke operators on the simultaneous eigenspace, and uses that same lifting and Chebotarev argument. The eigenvalue relations at all $\ell\ne p$ force the coefficients at positive indices prime to $p$ to be $a_1\sigma_1(m)$ since $k'-1\equiv1\bmod p-1$. Write $g_0=\partial_{p-1}H/(2(p-1))$ in the Serre derivative notation of the disjoint Hecke support theorem. Then $g_0$ has weight $p+1$, constant $-1/24$ and positive coefficients $\sigma_1(m)$. For a putative cusp eigenform the difference $v=f_0-a_1 H^i g_0$ has zero theta derivative.

Here zero theta derivative implies $v=0$. Indeed if the weight is not divisible by $p$, evaluation of the theta formula at the simple Hasse zeros gives $H\mid v$ as in §3 there. Divide by $H$, preserving the expansion, until the weight becomes divisible by $p$ or the form is zero. At a weight divisible by $p$ the Serre derivative is zero and the weight field also kills the polynomial in $E_4,E_6$. The two vector fields span the tangent plane on the smooth locus, so both partial derivatives vanish. The polynomial is therefore a $p$th power. Its root would have nonnegative weight below $p+1$ since $k'\le p^2+1<p(p+1)$, and congruent to $2$ modulo $p-1$. Only weight two is possible, where there are no forms. This proves $v=0$ and contradicts cuspidality or nonvanishing.

The same system cannot occur as any composition factor of the cusp space, by simultaneous triangularization or the common eigenspace in its localization. If $i>0$ the line generated by $H^i g_0$ maps onto the quotient by cusp forms but is already in $H M_{k'-(p-1)}$. Thus the system cannot occur on the special-fibre evaluation module for $i>0$. For $i=0$ the degree eigenspace consists precisely of the multiples of $\beta$, by the weight-$p+1$ result there. Consequently
$$
              j=m(p+1),\qquad
                 c_j=\lambda\,\beta^{-j}\quad(\lambda\ne0).          \tag{2}
$$

## 3. Reduction to one norm and the mass obstruction

If $m=0$, the result follows. Otherwise $1\le m\le p-1$ and put $r=(m-1)(p+1)$. Apply the operator
$$
                  \beta^r\partial_\theta^{[r]},\qquad
             \partial_\theta^{[r]}\theta^i=\binom ir\theta^{i-r}
$$
to the interpolating polynomial on each frame. This defines a function on lifted isomorphism classes since the weight change $r(p-1)$ is a multiple of $q-1$. It preserves the degree eigenvalue relations by (1), because translating an affine parameter commutes with the Hasse derivative and the factor $\ell^r$ from scaling is accounted for by $\beta'=\ell\beta$. The original eigenvalue equations are polynomial identities as their degrees are at most $q-1$. By Lucas' theorem $\binom jr=m^2\ne0\bmod p$. The resulting function therefore has degree exactly $p+1$ and top coefficient $\lambda m^2\beta^{-(p+1)}=\lambda m^2/\beta^2$.

After dividing by the nonzero constant, its leading term is $\theta^{p+1}/\beta^2$. The sum over $C$ of $b_C$ is zero. Indeed the sum over all nonzero $\ell$-torsion is zero by the multiplication formula for the Weierstrass coordinate, equivalently the comparison of the linear term in the integrated Vélu identity for $[\ell]$. This holds also for $\ell=2$. The sum of the $p$th powers is then zero as well. Thus the operator $\mathcal B_\ell-(\ell+1)$ on the leading term gives only a constant in $\theta$, namely
$$
                          \sum_C b_C^{p+1}/(\ell^2\beta^2).
$$
If the remaining polynomial had positive degree, its highest such term would give the eigenvalue equation of §2 at a degree between one and $p$, which is impossible. Its remainder is therefore a function $h(x)$ of the special curve alone. We get
$$
       \sum_C h(x_C)-(\ell+1)h(x)
                    =-\sum_C b_C^{p+1}/(\ell^2\beta_x^2).
$$
Sum with weights $1/w_x$ where $w_x=|\operatorname{Aut}(E_x)|$. The left hand side vanishes by duality of the cyclic isogenies, pairing isomorphism classes with reciprocal stabilizer weights. The right hand side is $(\ell-1)q_p(\ell)/24$ by [the exact translation mass theorem](R2119-the-exact-supersingular-mass-of-the-isogeny-translations.md). Choosing a prime $\ell\equiv p-1\bmod p^2$ outside all exceptions makes it nonzero. This proves the assertion.
