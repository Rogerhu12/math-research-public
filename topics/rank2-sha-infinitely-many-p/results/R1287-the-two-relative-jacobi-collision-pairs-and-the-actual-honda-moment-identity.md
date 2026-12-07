# R1287. The two colliding pairs in the complete relative Jacobi quotient, and the actual Honda moment identity

**Proved.** The complete relative Jacobi quotient has two additional zero-pole pairs at the original two-torsion markings. Their full collision contribution has nonzero first normal coefficient. With the complete étale part and moving elliptic-unit product it gives an identity for every original Honda moment with both prescribed tangential endpoints. In the norm-compatible limit the collision contributions cancel, and the original moment equals a difference of two tame unit moments.

Use the [ordinary physical parameters at the fixed CM fiber](R1281-the-original-jacobi-quotient-its-ordered-tame-boundaries-and-the-exact-norm-defect.md) and the [original Honda logarithmic moments](R1277-the-honda-corank-rows-as-complete-systems-of-coleman-logarithmic-moments.md). The elliptic variable is denoted by $Y$, the base deformation coordinate by $u$. We keep one local Hodge trivialization and its invariant derivation $D=d/\omega$ on the elliptic fibers throughout.

## Transport of finite markings and the full relative quotient

Start with the smooth one-parameter deformation of the original physical curve $E_1$, its full old torsion marking, the kernel point $W$, the points $S,S+W$, and the two degree-253 CM directions on $C=E_1/\langle W\rangle$ selected in R1276. All the indicated finite data lift uniquely étale on the marked disk. No CM endomorphism of the generic fiber is required. The relative unary sections are obtained by the same theta-group construction of R1276 from these two labeled 253-points. In particular their common translation by $U$, the image of $S$ on $C$, continues the other physical Jacobi mark. In the complex uniformization this is the deformation of the marked prequotient with periods $1,2f\tau$. The isogeny to the original theta modular parameter has fixed tame degree: the sublattice $\mathbf Z+2f\tau\mathbf Z$ has index $2f$ in $\mathbf Z+\tau\mathbf Z$. At the central point one uses the period homothety of R1276. A fixed tame isogeny lifts with its marked kernel uniquely upon deforming either side, by lifting its étale kernel or the dual kernel and taking the quotient. This prescribes the change of the base parameter. In particular its complex local derivative is nonzero. The theta-group description is also a relative algebraic construction: after trivializing the Hodge and theta lines, the finite translations, their unique symmetric scalars and their signed sums are given by the same regular line-bundle maps over the disk. A choice of their nonzero common scalar leaves the normalized squared quotient unchanged.

Write $s=x_C-x_C(U)$, $A=(x_C(U)-x_C(V))(x_C(U)-x_C(V+U))$ and $B^2=s$ as before. $A$ now means this unit function on the relative disk, not the Honda period. The full theta sections, after suppressing nonzero scalar trivializations, are $\mathcal E=\Sigma^{253}B F(s,u)$ and $\mathcal O=\Sigma^{253}G(s,u)$, where $F,G$ are homogeneous binary forms of degree 126. Indeed the even quotient $\mathcal E/(\Sigma^{253}B)$ can only have a pole of order at most 252 at the origin of $C$: the even section is regular, and the factors in the denominator have local orders 253 and $-1$. The odd quotient $\mathcal O/\Sigma^{253}$ has the same bound because the odd section has at least a simple zero. The possible pole at $U$ in the first ratio is removable by the exact translation to the odd mark. As in R1276, translation by $U$ shows $G(s,u)$ is a scalar multiple of $s^{126}F(A/s,u)$. The specializations of the two binary forms at $u=0$ are proportional to $sQ(s)$, $sP(s)$, with a further simple projective root at infinity in each.

The roots $0,\infty$ of each specialized form are simple and the other 124 roots are all simple and pairwise disjoint between the two forms. Thus over the completed local ring, after one fixed étale coefficient extension if needed, Hensel factorization gives
$$
 F(s,u)=c(u)(s-a(u))(1-b(u)s)Q_u(s),
 \qquad a(0)=b(0)=0,\qquad Q_u|_0=Q .
$$
Here $Q_u$ is monic of degree 124 and its value at zero is a unit. Each assertion also holds integrally at every sufficiently large good prime: the distinctness, nonzero projective derivatives and regularity of the relative finite theta construction require exclusion of only finitely many primes. With $P_u=s^{124}Q_u(A/s)/Q_u(0)$ the full quotient is, up to a scalar on the base,
$$
 B\,\frac{Q_u(s)}{P_u(s)}
 \frac{(s-a(u))(1-b(u)s)}
      {(s-A b(u))(1-a(u)s/A)} .
$$
The final two low-degree factors are required by the actual family. They specialize to one after cancellation. The remaining 248 additional zero and 248 pole points on $C$ are étale over the disk and remain away from the complete old torsion translates there.

## The added contribution at the two-torsion points

Write $\Phi=\Phi_\pm$ for the corresponding complete signed unit on the original physical family. Its divisor consists only of the labeled old torsion sections, has zero signed group sum, and is normalized by $\Phi(0)=1$ throughout. Put $G_\Phi(Y,u)=D\log\Phi(Y,u)$ and $m(u)=G_\Phi(0,u)$ in the fixed physical Hodge frame. $G_\Phi$ is even in $Y$, is unchanged by $W$ and changes sign under $S$. Let $r_u$ be the normalized square of the full relative quotient, and $\mathcal J(Y,u)=\prod_T\Phi(Y+T,u)^{\mathrm{ord}_T r_u}$, taking the divisor with all its multiplicities at generic $u$. Scalar normalization of $r_u$ does not enter this product or its reciprocal evaluation because the old signed divisor has degree zero. The corresponding elliptic derivative at $Y=0$ is denoted by $m_{\mathcal J}$.

Let $\pm A_0(u),\pm B_0(u)$ on the physical curve be the two extra Jacobi zeros in the even and odd sections, respectively, near the origin. They are defined as unordered pairs; the lifts near $W,S,S+W$ are specified by the same translations as above. Products, traces and evaluations of even functions on these pairs are defined on the undoubled base disk. In particular the following is the identity of bounded analytic Hodge coefficients in the normalization of $m$:
$$
 m_{\mathcal J}(u)=-8m(u)+N(u)+16\bigl(G_\Phi(A_0(u),u)-G_\Phi(B_0(u),u)\bigr),
$$
where $N(u)=\sum_{\rm etale} m_T G_\Phi(T(u),u)$ over the full étale nontorsion part, $m_T=+2$ or $-2$. The coefficients follow from the fixed orders $-2,-2,+2,+2$ at $0,W,S,S+W$ and the previous divisor calculation. At the origin each collision pair contributes $4(G_\Phi(A_0)-G_\Phi(B_0))$. Its three translates have the same contribution: $S$ changes both signs and $W$ changes neither. All these evaluations are regular in the integral formal base because the relevant moving sections stay disjoint from the old divisor in the special fiber. Equivalently take the trace of the regular function over each finite-flat degree-two collision pair. Moving Weil reciprocity gives the other complete computation $m_{\mathcal J}(u)=-\sum_{v}\chi_\pm(v)(D\log r_u)(vT_{\rm old}(u),u)$, with the whole original array and its actual marking.

The first normal coefficient of the collision term is nonzero in characteristic zero for either signed physical source. In compatible complex local additive coordinates, differentiation of the original unary theta kernel in $\tau$ is a nonzero constant times its second derivative in $Y$ by termwise differentiation of the Gaussian exponential. Multiplication by the reduced Gaussian, a Hodge scalar, a change of $Y$ proportional to $Y$ and the tame change of base parameter add to this heat equation only scalar, $Y\partial_Y$ or $Y^2$ terms. At the central point the even section has exact order two and the odd one exact order three. Thus in their constant or first $Y$-Taylor term, respectively, all such corrections vanish. With one common nonzero $\kappa$ in the displayed base and elliptic coordinates,
$$
 Y(A_0)^2=-2\kappa\,u+O(u^2),
 \qquad Y(B_0)^2=-6\kappa\,u+O(u^2).
$$
At these finite orders the additive coordinate may be used in characteristic zero and all changes to any fixed strict odd parameter start in degree three. It follows that the first coefficient of the full collision trace is $32\kappa\,D_Y^2G_\Phi(0,0)$. To verify the latter elliptic derivative, write $G_\Phi$ as the complete signed sum of $E_1^*(Y-vT_{\rm old})$ in the original invariant differential, as in R1275. Two elliptic derivatives give the absolutely convergent sum of a nonzero constant times $(Y-vT_{\rm old}+\lambda)^{-3}$ over the CM lattice and all the old labels. At zero this is a nonzero fixed period factor times $L(\psi_\pm^3,3)$ or its conjugate: grouping nonzero principal generators modulo the conductor counts each ideal twice with the same sign, and the angular character is $\chi_\pm^3=\chi_\pm$. The Euler product is absolutely convergent and nonzero since the local absolute values sum as $(N\mathfrak a)^{-3/2}$. This is the pure elliptic derivative on the same physical curve. Over any algebraic base coordinate and invariant differential all the nonzero first coefficients just used are algebraic, hence units outside a fixed finite set.

## The original moments with the endpoint constants kept

For either sign, let $\mathfrak M_{\pm,k}(f)$ denote the linear functional of a bounded Hodge coefficient $f(u)$ on the physical disk obtained by the same tame projection, same Honda periods $A_{\rm H},B_{\rm H}$ and same integral as in R1277. For a general input use tangential constant terms in $t=u^{p+1}/\alpha$ at zero and in $1-t$ at one, with unit tangent. This extension is needed before distributing the integral across the summands. In the positive case a general input has a logarithmic $dt/t$ term at zero. In the negative case the apparent $dt/(1-t)$ pole at one need not cancel in an individual summand. The entire original linear combination has exactly the endpoint cancellations of R1277.

For precision, after the tame projection an integral bounded series in $u$ becomes an overconvergent series in $t$ since $v(\alpha)=1$. The other analytic period factors, and their logarithms to each fixed degree, have the convergence bounds given in R1273 and R1277. At either singular endpoint one subtracts the endpoint value of the analytic factor, leaving the previously convergent coefficient sums and explicit integrals of finite logarithmic monomials against $dt/t$ or $dt/(1-t)$. These latter are the standard Coleman iterated integrals of the punctured projective line, with the same two fixed tangents. This defines a linear functional coefficient by coefficient for every fixed log degree. For the native $m$ it is the actual $J_{\pm,k}$ without a new endpoint constant.

Consequently the exact formula for the specified moment is
$$
 8 J_{\pm,k}=
 \mathfrak M_{\pm,k}(N)
 +16\,\mathfrak M_{\pm,k}\bigl(G_\Phi(A_0,u)-G_\Phi(B_0,u)\bigr)
 -\mathfrak M_{\pm,k}(m_{\mathcal J}).
$$
This compares the complete physical elliptic-unit row to the moving third-kind quotient and its full étale and collision contributions, with the same two Honda endpoints as in the original question. The individually nonzero first normal coefficient of the collision term has base exponent one. For large $p$ the principal and conjugate tame projections retain base exponents $0,-1\bmod(p+1)$, respectively. Thus that particular coefficient is removed in both specified moments. A nonzero one of the displayed full higher logarithmic moments remains to be proved.

## The orbitwise tame limit on the whole first-shell disk

Fix a good large inert $p$. Each point of the closed supersingular fiber has order prime to $p$, hence a unique prime-to-$p$ torsion lift $T^\circ(u)$ over the completed physical family. Here one fixes the residue point of an étale branch $T(u)$; for each ramified collision pair the lift is its common two-torsion center. The finite set of these étale sections is stable under $[-p]$ with the permutations induced by arithmetic Frobenius squared on their reductions. These permutations agree as sections by uniqueness of prime-to-$p$ lifting. Select $h$ divisible by their orders, and write $\eta_T=T-T^\circ$ for the points of the formal elliptic group relative to their centers. For the collision pairs one can first work over the finite ramified cover separating a pair and then take the two conjugates.

On any affinoid $|u|\le R<1$ containing the selected first shell, all $\eta_T$ have parameter of absolute value strictly below one (the radius in $Y$ may be decreased to any fixed value below one as well). The strict inequality follows for an étale branch from its common reduction and integral power series, and for a collision pair from the integral degree-two equation. The relative formal addition law has integral coefficients. Its $[-p]$ map contracts a parameter of norm $\rho<1$ to norm at most $\max(|p|\rho,\rho^2)$, so the contraction to zero under iteration is uniform. The formal elliptic logarithm, with integral invariant differential, converges uniformly here: division of the coefficient of degree $n-1$ by $n$ loses at most $v_p(n)$. It linearizes $[-p]$. Once in a fixed sufficiently small disk its inverse is also analytic with derivative one.

It follows that the actual function norm iterations have the local uniform limit
$$
 N^{jh}\mathcal J(Y,u)\longrightarrow \mathcal J^\circ(Y,u)
   =\Phi(Y,u)^{-8}\mathcal N^\circ(Y,u),\qquad
 \mathcal N^\circ=\prod_{T\ {\rm etale}} \Phi(Y+T^\circ(u),u)^{m_T}.
$$
The complete collision set contributes one in the multiplicative limit: at a given two-torsion center the two zeros and two poles have equal multiplicity. Both $\mathcal J^\circ$ and $\mathcal N^\circ$ are fixed by $N$, by the genuine distribution of $\Phi$ and the stated permutation of tame sections. In particular the physical coefficient of $D\log$ at zero now gives
$$
 8J_{\pm,k}=\mathfrak M_{\pm,k}(m_{\mathcal N^\circ})
             -\mathfrak M_{\pm,k}(m_{\mathcal J^\circ}).
$$
This follows already from the exact rational identity of the two tame products, without commuting a Coleman integral with the norm limit. The same endpoint convention is used in each summand. These tame orders vary with $p$; the proof asserts local norm compatibility without a global Selmer bound for the new marked units.

There is a more precise full system of normal variations of the norm iteration. Put $\lambda_T(u)=\log_{E_u}(\eta_T)$; let $\lambda_A,\lambda_B$ be the corresponding logarithms of a chosen member of each pair near zero. Expand at $a=0$, along $a=(-p)^{jh}$ for the actual integers, the logarithm of $N^{jh}\mathcal J/\mathcal J^\circ$. On the indicated affinoid one can use $T^\circ+\exp_{E_u}(a\lambda_T)$ for all sufficiently small $|a|$, and ratio values of $\Phi$ are then close to one. Taylor expansion in the additive group parameter gives for every $k\ge1$ the coefficient
$$
 \frac1{k!}\sum_{T\ {\rm etale}}m_T\lambda_T(u)^k
                   (D^{k-1}G_\Phi)(Y+T^\circ(u),u)
 +\begin{cases}
 0,&k\ {\rm odd},\\[2mm]
 16(\lambda_A(u)^k-\lambda_B(u)^k)(D^{k-1}G_\Phi)(Y,u)/k!,
       &k\ {\rm even}.
 \end{cases}
$$
The two signs at every collision center have opposite elliptic logarithms, so the odd powers cancel identically, even before any tame projection or Coleman integration. At even powers the multiplicities at $O,W,S,S+W$ and the $S$ sign of $G_\Phi$ again give the factor 16. Scalar translation-invariant $D$ commutes with these four translations. All the displayed coefficients descend to the original base. In particular the full first norm variation through the entire first-shell disk has only the étale nontorsion logarithms; the second variation retains the collision term with the previously computed nonzero first base derivative. This expansion uses a distinct scalar $a$ multiplying the formal displacements. Its coefficients are not the weight derivatives of R1273.
