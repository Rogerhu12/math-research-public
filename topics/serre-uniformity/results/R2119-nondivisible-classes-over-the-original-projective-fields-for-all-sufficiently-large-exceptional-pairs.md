# Nondivisible classes over the original projective fields for all sufficiently large exceptional pairs

Use [the original projective module](R2119-a-large-free-corestriction-module-over-the-original-projective-fields-alone.md) for any sufficiently large actual non-CM exceptional pair $(E,p)$. Write
$$
             K_m=\mathbf Q(\mathbf P E[p^m]),\quad
             \Gamma_m=\operatorname{Gal}(K_m/K_1),\quad
             \Delta_m=\operatorname{Gal}(K_m/\mathbf Q),\quad N=\Delta_1,
$$
and use its $s_m=p^{m-1}$, $a_m=|\Gamma_m|$, $n=p+1$, $X_m^f\subset X_m^0\subset X_m$, $Y_m$ and $k\ge |N|/2$. Neither a local noncyclic assumption nor an auxiliary extension of $K_m$ is required.

Choose a conjugacy class on the compositum of $K_2$ and the fixed field of [the local second-layer calculation](R2119-a-fixed-frobenius-test-for-the-local-second-layer-at-every-auxiliary-level.md). Require trivial action on $K_1$, nontrivial action on $K_2$, and cyclotomic data
$$
                 t\bmod p\ne 0,\pm1,\qquad q_p(t)\ne0 .
$$
Use any such attained class and let $\mathcal T$ be its primes of good reduction of $E$ outside $p$. These positive-density sets exist: the Frattini quotient of the principal image has no trivial quotient under $N$ by §1 of the original projective module. Thus $K_2$ has no degree-$p$ cyclic quotient and its intersection with $\mathbf Q(\zeta_{p^2})$ has degree at most two by the residual dihedral action. A nontrivial principal element can be combined with a square residue different from $\pm1$ and with nonzero Fermat quotient, then lifted to the compositum.

For the actual receiving Jacobian $J_t$ write $Q_{t,m}$ for the image of the classes in $X_m^f$ split at every place above $t$ under the constant cuspidal line and the Selmer map to
$$
                     \left(\Sha(K_m,J_t)[p]/
                        p\Sha(K_m,J_t)[p^2]\right)_{\mathfrak m_t} .
$$
Use the fundamental localization $\mathfrak m_t$.

**Theorem.** Fix any $u\in\mathcal T$. For a subset of relative natural density one of $t\in\mathcal T$,
$$
       \dim Q_{t,m}+\dim Q_{u,m}
           \ \ge\ \left(\frac{k}{|N|}-\frac4n\right)[K_m:\mathbf Q]
                              - O_{t,u}(s_m^2) .                           \tag{1}
$$
In particular the coefficient is at least $1/2-4/(p+1)$ and the bound holds along the whole tower for each such pair of fixed primes. For a subset of relative natural density one of single receivers,
$$
           \limsup_{m\to\infty}\frac{\dim Q_{t,m}}{[K_m:\mathbf Q]}
                                      \ \ge\ \frac14-\frac2{p+1}.          \tag{2}
$$
All the receiving varieties here are the original untwisted factors. The result does not assert the lower limit in (2) for every one of those receivers.

## 1. The alternating difference on simultaneous splitting classes

Fix $t,u\in\mathcal T$ distinct. At each level the residue degree of either prime in $K_m$ is exactly $s_m$ by the nonzero first digit and the congruence power rule. Write
$$
          X_m^0(t,u)\subset X_m^0,\qquad X_m^f(t,u)\subset X_m^f
$$
for the simultaneous splitting conditions. They cost at most $2|N|a_m/s_m$ dimensions since each local unramified character leaves a single Frobenius value. At a receiver the zero local class is Kummer and at all other places away from $p$ its fundamental factor has good reduction. Hence the spaces defining $Q_{t,m}$ and $Q_{u,m}$ do map to the indicated full Selmer groups.

Modify [the trace theorem](R2119-realizing-full-traces-of-alternating-differences-in-the-wild-projective-tower.md) as follows. Take $a,b\in X_m^0(t,u)$ as scalar characters and choose an absolute global scalar cochain $h$ over $K_m$ with $dh=a\cup b$. It exists as in §1 there by local vanishing at $p$ from absence of $\mu_p$, unramifiedness elsewhere and restriction to $K_m(\mu_p)$ followed by the Brauer local-global injection. With $\theta=\Lambda_p([t]/q_p(t)-[u]/q_p(u))$ and nonzero normalization $\epsilon$ there, set
$$
       D_{tu,m}(a,b)=\epsilon\sum_{v\nmid p,\infty}
               \operatorname{inv}_v\big(\theta_v\cup(h_v+a_v b_v/2)\big).
                                                                            \tag{3}
$$
Here $a_v b_v$ is the pointwise product. The two local characters are unramified, hence proportional, so $d(-a_v b_v/2)=a_v\cup b_v$. Only finitely many terms occur. Changes of primitive contribute zero by reciprocity since $\theta$ is trivial locally at $p$. The transpose sum of the two global primitives can be taken to be $-a b$ by direct differentiation. Changes of local embeddings alter a primitive by a linear combination of the transported $a,b$, as follows by expanding $h(d g d^{-1})$ using its differential. Such terms are unramified and vanish at $t,u$ by simultaneous splitting. Thus (3) is alternating, bilinear, $\Delta_m$-invariant and additive in prime differences on the common domains.

We need
$$
 \begin{split}
 D_{tu,m}|X_m^f(t,u)&=B_{t,m}-B_{u,m},\\
 D_{tu,m}(\operatorname{res}a,b)&=D_{tu,i}(a,\operatorname{cor}b)
                  \quad (a\in X_i^0(t,u),\ b\in X_m^0(t,u),\ i\le m).
 \end{split}                                                              \tag{4}
$$
For the first identity apply the actual second-lift comparison of §2 of the trace theorem to the constant line. At $t,u$ the characters and local lifts are zero. The strict isomorphism and local coboundary correction at each conjugate $p$-place apply unchanged, as does the unramified calculation elsewhere. The rank of each restricted pairing $B_{t,m}$ is at most $\dim Q_{t,m}$ since every class mapping into $p\Sha[p^2]$ admits a second Selmer lift.

For the second identity use the extension $E_a$ with action $g(x,y)=(x+a(g)y,y)$. At $t,u$ take the zero local lift of the split character $b$. It stays zero under transport and corestriction. Both inputs are required to split there so there is no scalar ambiguity from conjugating the local lifts. Elsewhere outside $p$ use unramified lifts, whose scalar ambiguities pair trivially with $\theta$. The transfer argument of §2 of the trace theorem gives the formula.

## 2. The trace variation

Fix a test height $i\ge2$. Write $Z_i$ for the kernel on $X_i^0$ of restriction to the compositum with the fixed local comparison field. It is $\Delta_i$-stable of bounded dimension. Use a finite Galois quotient with the data of a basis of $X_i^0$, their cup primitives and the extra cyclotomic congruences at the ramified primes as in §3 of the trace theorem. For a fixed $u$ and varying $t$, compare $t,t'$ in the same extra congruences. Only terms above $t,t'$ remain in their difference.

More precisely, use the orbits of commutator translations in §1 of [the density calculation](R2119-uniform-positive-density-of-receivers-with-large-nondivisible-sha-over-the-wild-tower.md). On the subgroup fixing $K_i$ and the comparison field the simultaneous character values realize the whole dual of $X_i^0/Z_i$ by linear duality. Products of commutators there preserve the required data and give zero under all the characters, also on conjugates. If $\sigma$ is the rational Frobenius, each local choice over $K_i$ is a conjugate of $\sigma^{s_i}$. Thus replacing $\sigma$ by $\kappa\sigma$ for such a product leaves all the local character values unchanged at corresponding places. In particular the subspace $X_i^0(t,u)$ stays fixed throughout the orbit.

On this common subspace the change is $D_{tt',i}$. The change in a primitive at $[\alpha,\beta]$ is $-a(\alpha)b(\beta)+a(\beta)b(\alpha)$, giving all elementary wedges on the quotient. The $s_i$ conjugated increments in $(\kappa\sigma)^{s_i}$ combined with the places give the entire trace over $\Delta_i$, without division by $s_i$. As in the density calculation the resulting distribution is uniform on translates of the restrictions of
$$
                         \operatorname{Tr}_{\Delta_i}
                                  \operatorname{Alt}(X_i^0/Z_i).           \tag{5}
$$
This computation only uses (3) on the simultaneous splitting domain. It also shows that the domain and form are determined by the finite data of $t$. For two identical Frobenius representatives the adjusted evaluations agree at corresponding places and cancel. Counting by finite group elements is justified by Chebotarev.

## 3. Uniform control of the splitting conditions

Write $U=\varprojlim\Gamma_m$, $B=\mathbf F_p[[\varprojlim\Delta_m]]$, $B_i=\mathbf F_p[\Delta_i]$, $R=\mathbf F_p[[U]]$, $R_i=\mathbf F_p[\Gamma_i]$, with $D_R$ the Ore division ring of $R$. Use (2) of the original projective module. Set $Y_i(t,u)=Y_i\cap X_i^0(t,u)$. We will prove that
$$
                     \operatorname{rank}(D_{tu,i}|Y_i(t,u))>(k-1/4)a_i      \tag{6}
$$
has relative natural density tending to one as $i$ grows.

First modify the right arrow $j_i^\vee$ there by right multiplication on the target, in regular permutation coordinates, by $\tau^{p^e}-1$ where $\tau\in U$ has nonzero first digit. For $e$ sufficiently large all conjugates of $\tau^{p^e}$ act trivially on $Z_i$ by the bounded dimensions and the pro-$p$ action. Vectors fixed on the left by these conjugates are fixed on the right by $\tau^{p^e}$. Thus the modified arrow kills $Z_i$. The multiplier is invertible over $D_R$ in the $N$-coordinates since each conjugate of $\tau^{p^e}-1$ is nonzero.

We also modify the **source** of $\pi_i^\vee$ so that its image lies in $Y_i(t,u)$. We need a uniform degree bound outside arbitrarily small proportions of primes. Use normalized Haar measure on the preimage in the absolute Galois group of the initial conjugacy class defining $\mathcal T$. For any element $\sigma$ there, let $g_i$ be its image in $\Delta_i$. For each character $a\in X_i^0$ use the evaluation vector
$$
                 \big(a(d\sigma^{s_i}d^{-1})\big)_
                                      {d\in\Delta_i/\langle g_i\rangle}.
$$
Representatives and lifts do not affect the values since $a$ is a character over $K_i$. The vector is equivariant for transport of $a$ under $\Delta_i$. For any corestriction-compatible system of characters these vectors are compatible under summation over the fibers. Indeed transfer evaluated at $d\sigma^{s_i}d^{-1}$ is a sum over its orbits on the higher cosets, each contributing the value on the corresponding conjugate of $\sigma^{s_m}$, since every orbit has length $s_m/s_i$. There is no additional residue-degree factor.

Apply this to the images by $\pi_i^\vee$ of the $k$ regular identity generators. These systems are compatible by the transfer formula used to construct (2) of the original projective module. On restriction to $U$, the inverse limits of these permutation spaces are sums of cyclic modules $R/R(g-1)$ for conjugates $g$ of the infinite-order image of $\sigma$ in $U$, one for each $N$-coset. This follows by taking the finite permutation quotients and using compactness of the closed principal ideals. By the common left multiple argument of §5 below, there is $0\ne c\in R$ killing all the evaluation vectors of these systems and those for the fixed Frobenius at $u$.

The set of $\sigma$ admitting such a $c$ of initial degree $\le M$ is closed. The bound on $c$ is compact open, all the finite requirements are closed, and we project a compact set. These sets increase to the entire initial condition, so their measures tend to one. Fix $M$ with measure at least $1-\eta$, where $\eta>0$ is arbitrary. At any sufficiently high test level $i$, asking for such an annihilator at this level alone is a finite condition with probability at least $1-\eta$. It is conjugacy invariant by relabeling the cosets and constant on each translation orbit of §2. On each passing orbit choose one such $c_i\in R$ and precompose $\pi_i^\vee$ by right multiplication by $c_i$ on each regular coordinate. This sends the identity generators to vectors with zero evaluations by left equivariance, hence puts the entire image in $Y_i(t,u)$.

Pull the varying form back by this modified left arrow. Since every invariant alternating form on a regular module is a trace as in §2 of the density calculation, (5) allows a uniform skew perturbation of the form
$$
                               A_i+C_i Z C_i^*
$$
on the free source, where $C_i$ is the composite of the modified arrows, $*$ is transpose and inversion and $Z$ varies uniformly over skew matrices over $B_i$. The shift is skew because (3) is invariant on the image. The pulled-back rank is a lower bound for the rank in (6).

Along any sequence of passing orbits take a subsequence on which lifts of the shifts converge and $c_i$ converges to a nonzero $c$ by the degree bound. The lifted composites converge to a matrix $C$ of rank $k$ over $D_R$ in the $N$-coordinates, by (2) of the original projective module and invertibility of both limiting multipliers. Retain $k$ independent rows $T$ of $C$ and the corresponding square submatrix of the forms. In the limit the perturbation on it is $T Z T^*$ with a single Haar skew matrix over $B$ reduced at all levels.

The radical argument of §3 of the density calculation applies to this rectangular $T$. Indeed for any nonzero radical row $x$ use $xT\ne0$ in its minimum-degree test. At every sufficiently large odd degree $d$, a perturbation of a single diagonal entry of $Z$ by $f-f^*$ for $f$ of degree $d$ gives a nonzero linear functional at degree $d+2\nu_{\min}(xT)$ of the scalar increment. This uses homogeneous interpolation at the distinct projective transforms of the generic triple by $N$, valid by the faithful degree-one action without nonidentity scalars. The Schur complement error has degree at least $2d-O(1)$ for fixed $T$ and basis. Thus the same disjoint-coset measure argument proves almost-sure invertibility of the retained limiting submatrix. The finite-level argument of §4 there applies to the converging composites as well. After clearing denominators of the limiting inverse the monomial bound per retained coordinate is $(s_i-d)(s'_i-d)^2=a_i-O(s_i^2)$ at fixed initial degree $d$. This proves (6) in probability uniformly on the passing orbits by subsequence contradiction. Letting $\eta$ decrease to zero proves the asserted density.

## 4. Propagating a high rank

Write $r_m=\operatorname{rank}(D_{tu,m}|Y_m(t,u))$. For $m$ sufficiently large the group $P=\operatorname{Gal}(K_{m+1}/K_m)$ has order $p^3$. The image of $Y_{m+1}(t,u)$ by corestriction has codimension at most $2|N|a_{m+1}/s_{m+1}$ in $Y_m(t,u)$ by (1) of the original projective module and the splitting count at level $m+1$. Restrict the pairing to that image and take preimages of a nondegenerate basis in $Y_{m+1}(t,u)$. Their norm vectors pair with the preimages by the same invertible matrix by (4). Thus these norm vectors are independent modulo the radical on $Y_{m+1}(t,u)$. The translates give free blocks there by the fixed-vector test for the finite $p$-group $P$, as in §4 of [the fixed-pair calculation](R2119-a-positive-proportion-of-nondivisible-tate-shafarevich-classes-for-pairs-of-fixed-receiving-primes.md). Consequently
$$
            \frac{r_{m+1}}{a_{m+1}}\ge
                         \frac{r_m}{a_m}-\frac{4|N|p^3}{s_{m+1}} .
$$
For $i$ sufficiently large the entire geometric tail of the losses is below $1/4$. Thus (6) at any such $i$ implies
$$
                  \operatorname{rank}(D_{tu,m}|X_m^0(t,u))>(k-1/2)a_m
                                               \quad(m\ge i).              \tag{7}
$$

## 5. An integral rank limit for each fixed pair

We now show for every fixed pair $t,u$ as above that
$$
               \operatorname{rank}(D_{tu,m}|X_m^0(t,u))
                                  =d_{tu} a_m+O_{t,u}(s_m^2),
                         \qquad d_{tu}\in\{0,\ldots,k\}.                   \tag{8}
$$
The use of an integer limit avoids any countable intersection of density-one sets.

The maps from the free module on duals in §3 of the original projective module give compatible maps
$$
                             R_m^k\longrightarrow Y_m
$$
of kernel and cokernel of dimension $O(s_m^2)$. We have identified each dual regular module with the regular one by the permutation pairing. The transition on these sources is the natural quotient $R_m\to R_i$ since it is dual to the norm inclusion (5) of the fixed-pair calculation. Thus the images of the $k$ generators give compatible systems $y_{l,m}$ for corestriction.

We can arrange that all these systems split over $t,u$, with only $O_{t,u}(s_m^2)$ further loss in the kernel and cokernel bounds. For each of the two rational primes, consider the Frobenius evaluations of these systems at all places above a fixed place of $K_1$. By local reciprocity the corestriction of an unramified character has value on arithmetic Frobenius equal to the sum of those values upstairs, since all these extensions at the chosen primes are unramified. Thus the evaluations are in the inverse limit of the permutation modules on these places with the sum transitions. This is $R/R(g-1)$ as a left module for an element $g$ of infinite order in $U=\varprojlim\Gamma_m$. Indeed the decomposition group in $U$ is procyclic generated by that Frobenius, of order $s_m$ at level $m$. The finite permutation modules are the indicated quotients of $R_m$, and the ideal $R(g-1)$ is closed by compactness.

Every vector of this quotient is killed by some nonzero element of $R$: use a common nonzero left multiple of its nonzero representative and $g-1$. There are only finitely many $K_1$ places and systems to consider. A further common left multiple gives a single $0\ne c_1\in R$ killing all their evaluations. Replace each system by $z_{l,m}=c_1 y_{l,m}$. The maps on free modules now precompose with right multiplication by $c_1$, whose kernel and cokernel cost $O_{t,u}(s_m^2)$ by the monomial estimate. Thus the translates of the new vectors span a subspace of codimension $O_{t,u}(s_m^2)$ in $X_m^0$.

Form the matrices over $R_m$ with entries
$$
                         P_{jl,m}=\sum_{\gamma\in\Gamma_m}
                          D_{tu,m}(z_{j,m},\gamma z_{l,m})\,\gamma .
$$
They are compatible under the group-ring projections. Indeed summing over the lifts of $\gamma$ to a higher level inserts the norm in the second argument, which is restriction of the corresponding lower vector. Using alternation and (4) gives precisely the lower entry, since that vector splits at $t,u$. This defines a matrix over $R$ of some rank $d_{tu}$ over $D_R$. At level $m$ the pulled-back scalar form on $R_m^k$ is the identity coefficient of the row-matrix product $xP_m y^*$ by invariance. Its rank is the ordinary $\mathbf F_p$ rank of right multiplication by $P_m$.

For any fixed matrix over $R$ this latter rank is its rank over $D_R$ times $a_m$, up to $O(s_m^2)$. Indeed reduce it over the division ring to a partial identity by invertible row and column matrices. Clear common left denominators on the first matrix and common right denominators on the second. The resulting matrices over $R$ still have full rank over $D_R$, so their finite reductions lose only $O(s_m^2)$ by clearing denominators of their inverses and using the monomial bound. The transformed partial identity has a fixed nonzero scalar on its surviving diagonal, giving the asserted rank estimate by that same bound. Restricting to the span of the translates had lost at most twice its codimension, proving (8).

## 6. The nondivisible classes

For each $t$ passing (6) at even one sufficiently large $i$, (7) and (8) give $d_{tu}=k$. The union of these finite-height tests has relative natural density one by §3. Restricting the pairing in (8) to $X_m^f(t,u)$ now costs at most $4[K_m:\mathbf Q]/n+O(s_m^2)$ by (1) of the original projective module and the splitting estimate in §1. Applying the first formula of (4) and the two second-lift rank bounds proves (1).

If every prime of $\mathcal T$ satisfies (2) there is nothing further to prove. Otherwise fix one with strictly smaller upper limit as $u$ in (1). Since $k\ge |N|/2$, a relative density-one set of the other primes then has lower limit strictly greater than the right hand side of (2). This proves (2).
