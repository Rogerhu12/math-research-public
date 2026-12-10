# Every sufficiently deep ordinary tame cylinder of the original section is a unit

Fix a sufficiently large good ordinary split prime of the marked original degree-ninety sections $C=s_{225}$ and $V=a_{5625}/a_{5625}(0)$ on $E_1:y^2=x^3+1$. Let $p=\pi\bar\pi$ with $\pi$ the connected prime, and work at a fixed coefficient place above $\pi$. Write $\mu_S$ for the physical ordinary measure and $\nu_S$ for its unit restriction, for $S=C,V$. Write $\Delta=\mu_{p-1}\subset\mathbf Z_p^\times$. For each allowed tame character $\chi$ (trivial on $\mu_6$) and every sufficiently large $h$, **every** marked mass
$$
     \sum_{t\in\Delta}\chi(t)\nu_S(tj+p^h\mathbf Z_p),
                      \qquad  j\in(\mathbf Z/p^h)^\times,             \tag{1}
$$
is a unit at the study place. The depth threshold may depend on $p$, the coefficient place and the section, and can be chosen simultaneously for its finitely many tame characters. Haar normalization by $p-1$ gives the same unit criterion. This includes the trivial character of the true target measure whose first logarithmic moment gives the original tangent. The result concerns the actual measures in (1). It does not require a unit-value assertion about their quotient under multiplicative convolution.

Use the [opposite-ray Fourier identity](2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). For $\rho=\pi^h$ it gives
$$
       \nu_S(j+p^h\mathbf Z_p)
          =\frac{\eta_S^h}{\bar\rho}S_{\bar\pi}([j]Q'_h),            \tag{2}
$$
where $Q'_h$ generates $E_1[\bar\rho]$ and the factor is a unit. All the values on the right are algebraic with integral reduction at the study place. Reduction identifies the opposite $p$-primary group with the geometric étale $p$-primary points of the ordinary special fibre. Write $E$ for that fibre over $k=\overline{\mathbf F}_p$, $\mathcal T=E(k)[p^\infty]\simeq\mathbf Q_p/\mathbf Z_p$, and $s(P)$ for the reduction of the actual opposite-ray value at $P\in\mathcal T$. The model norm in the Fourier identity shows that $s(P)=0$ precisely when $P$ lies on the reduced zero divisor $D_S$ of the section. This is a fixed divisor of degree $d=90$ on $E$. The values at the origin are included. Frobenius acts on these values just as on their arguments after passing to a fixed finite field of definition of the old data. This follows from the global division-function expression for $S_{\bar\pi}(P)$ in that identity, valid on the whole ray at each level.

## Translation ratios on the perfect function field

For any fixed $T\in\mathcal T$ of order dividing $n=p^l$, the ratio $s(P+T)/s(P)$ on its domain in $\mathcal T$ is the restriction of a function in $k(E)^{\rm perf}$. We include the construction since no algebraic endomorphism of $E$ is being assigned to an arbitrary $p$-adic multiplier.

Lift $T$ to the opposite ray in characteristic zero. The $n$th power of the quotient $S_{\bar\pi}(T+z)/S_{\bar\pi}(z)$, in the formal neighbourhood at the opposite completion, is an elliptic function. Indeed the precise translated germ of the Fourier identity, for a complex lift $v$ of $T$, is a constant times
$$
                 e^{-d\bar v z/A}S(z+v)/S(z).
$$
Under $z\mapsto z+\lambda$ its multiplier is $\exp(d(\bar\lambda v-\lambda\bar v)/A)$, whose $n$th power is one. The elliptic function thus obtained is defined over the algebraic old torsion field: its divisor is $n(\tau_T^*D_S-D_S)$ in characteristic zero and its leading Laurent coefficient in a Néron parameter is algebraic by the division-function value and its algebraic derivatives at $T$. Its identity on the opposite formal disk gives the quotient at every other opposite-ray torsion point where the denominator is nonzero. At the study place its vertical valuation is zero. To see this take an étale $p$-primary test point where neither the reduced section nor its translate vanishes. Both values there are units by the integral model norm; the chosen point also avoids the support of the horizontal divisor in reduction. After reducing the function, take its unique $n$th root in the perfect function field. The resulting function $g_T$ has divisor $\tau_T^*D_S-D_S$, viewed in rational divisors with $p$ inverted, and agrees with the specified ratios wherever the two values are units. Roots in a perfect field of characteristic $p$ introduce no phases.

## Distinct old line bundles and a finite set of translations

Take representatives $t_1,\ldots,t_s$ for $\Delta/\mu_6$, viewed in $\mathbf Z_p^\times$ acting on $\mathcal T$ at the complementary embedding. Let $\beta_1,\ldots,\beta_r$ be an $\mathcal O_K$-basis of their $\mathcal O_K$-span inside $\mathbf Q_p$ for this embedding. Such a basis exists because $\mathcal O_K$ is a principal ideal ring and the finite module is torsion-free; its elements act integrally on $\mathcal T$. Define the subgroup
$$
 \Gamma=\big\{(\beta_1P,\ldots,\beta_rP):P\in\mathcal T\big\}
                          \subset X=E^r
$$
and let $\varphi_i:X\to E$ be the homomorphism given by the integral coordinates of $t_i$ in the chosen basis. The subgroup $\Gamma$ is Zariski dense. A proper abelian subvariety of the power $E^r$ is annihilated by some nonzero homomorphism $E^r\to E$, by complete reducibility. The closure of our divisible subgroup has trivial image in its finite component group, so a proper closure would yield a linear relation on the $\beta_j$ over $\operatorname{End}^0(E)=K$. The latter endomorphism algebra is $K$ because the curve is ordinary and retains its full CM by $\mathcal O_K$. The scalar action on $\mathcal T$ detects such a relation exactly.

The classes of $D_i=\varphi_i^*D_S$ in $\mathrm{NS}(X)\otimes\mathbf Q$ are pairwise distinct. Namely the pullback polarization divided by $d$ is the nonzero rank-one Hermitian form given by the conjugate outer product of the coefficient row of $\varphi_i$ with that row. Equality of two such matrices implies their rows are proportional by a scalar of $K$ of norm one. In particular $t_i/t_j\in K$; this quotient is a root of unity, hence belongs to $\mu_6$ and the representatives coincide.

For $T\in\Gamma$ and $i\le s$, let $g_{T,i}=\varphi_i^*g_{\varphi_i(T)}$ in the perfect function field $L=k(X)^{\rm perf}$. On the open part of the dense subgroup where all relevant values are units these are the translation ratios of $s(\varphi_i(P))$. Thus, writing $\tau_T f(P)=f(P+T)$, they obey $g_{T+U,i}=g_{T,i}\tau_Tg_{U,i}$, and have divisor $\tau_T^*D_i-D_i$. The ratios for distinct $i,j$ are inequivalent multiplicative cocycles. Otherwise there would be some $f\in L^\times$ with $g_{T,i}/g_{T,j}=(\tau_T f)/f$ for every $T$. Then $\operatorname{div}f-(D_i-D_j)$ would be a divisor invariant under $\Gamma$. A nonzero divisor supported on a proper closed subset of an abelian variety cannot be invariant under a Zariski-dense translation subgroup. It follows $D_i-D_j$ would be principal after multiplying by a power of $p$, contrary to the distinct rational Néron–Severi classes.

Consequently there are finitely many translations $T_1,\dots,T_s\in\Gamma$ such that
$$
                        \det(g_{T_j,i})_{j,i}\ne0\quad\text{in }L.    \tag{3}
$$
For completeness, if the columns indexed by $i$ in all translation rows were dependent over $L$, take a relation with minimal nonempty support and normalize its first nonzero coefficient to one. For any $U\in\Gamma$ the translated relation, evaluated in the rows $T+U$ and then pulled back by $\tau_{-U}$, gives another relation on the same support. They must be proportional because subtracting after normalization would otherwise shorten the support. For coefficients $c_i$ this forces the ratio cocycle of any two supported columns to be the coboundary of $c_i/c_j$ or its inverse (depending on the translation convention), contradicting the preceding paragraph. A single nonzero column cannot give a relation. Ordinary linear algebra now supplies a finite nonzero minor. All evaluations of (3) can be taken after a common $p$-power to work with rational functions on $X$.

## Why failures cannot recur at unbounded order

The following stronger statement proves (1). Fix any nonzero coefficients $w_1,\ldots,w_s$ in a finite subfield of $k$, allowing a subset of columns by omission. Then
$$
                            \sum_i w_i s(t_iP)                       \tag{4}
$$
is nonzero for every $P$ of sufficiently large $p$-power order. Indeed suppose there is a sequence of zeros $P_j$ of orders $p^{h_j}$ with $h_j\to\infty$. Choose a common finite field over which all the coefficients and old data are fixed. Its arithmetic Frobenius acts on $\mathcal T$ by a scalar $u\in\mathbf Z_p^\times$. This is the complementary local component of a CM Frobenius power of complex absolute value greater than one. In particular $u$ is not a root of unity, so the closure of its powers contains $1+p^e\mathbf Z_p$ for some $e=e(p)$. Frobenius equivariance of the actual opposite-ray values shows the whole finite Frobenius orbit of $P_j$ is again a zero set for (4). It contains the coset $P_j+\mathcal T[p^{h_j-e}]$. 

Use these cosets, or their full Frobenius orbits, in $X$ via the map defining $\Gamma$. For each threshold take the Zariski closure of the union of the remaining orbits. The descending chain stabilizes. Any fixed $T\in\Gamma$ translates each sufficiently late orbit to itself: on its source of order $p^{h_j}$ the additive increment is a multiple of $p^e$ times a generator. Thus the stable nonempty closure is invariant under the dense subgroup $\Gamma$ and is all of $X$. The same holds after deleting any finite prefix. Choose a point in the late orbits where every $s(\varphi_iP)$ and its required translates are units and the determinant (3) is nonzero. The existence follows by density since these are finitely many proper excluded loci. The orbit can be taken late enough to be invariant under all the $T_j$. Translating its assumed zero (4) by these $T_j$ gives a homogeneous system with the invertible matrix (3) and column vector $(w_i s(\varphi_iP))_i$ of nonzero entries. This contradiction proves the claim. For an allowed $\chi$ the six rotations contribute equally because both original sections are invariant under $\mu_6$. Their factor $6$ is a unit. Applying (4) to the reduced character coefficients in (2) proves the assertion for the entire tame projection.

The threshold is asserted for each fixed $p$. The argument keeps the geometrically different tame inputs and uses the opposite Frobenius orbit before summing them. It does not assert a bound on the depth independent of $p$, or a unit for the particular first logarithmic moment $\int\log\langle x\rangle/\log(1+p)\,d\nu_C(x)$. Nor does it divide the two tame projections in convolution to draw the same cylinder conclusion about that quotient.
