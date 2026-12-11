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

## 1. An unrestricted alternating difference without the auxiliary type

Fix $t,u\in\mathcal T$ distinct. At each level the residue degree of either prime in $K_m$ is exactly $s_m$ by the nonzero first digit and the congruence power rule. Write
$$
          X_m^0(t,u)\subset X_m^0,\qquad X_m^f(t,u)\subset X_m^f
$$
for the simultaneous splitting conditions. They cost at most $2|N|a_m/s_m$ dimensions since each local unramified condition leaves a single Frobenius value. At a receiver the zero local class is Kummer and at all other places away from $p$ its fundamental factor has good reduction. Hence the spaces defining $Q_{t,m}$ and $Q_{u,m}$ do map to the indicated full Selmer groups.

We describe the modification of [the trace theorem](R2119-realizing-full-traces-of-alternating-differences-in-the-wild-projective-tower.md) needed when the auxiliary type is absent. The spectral vanishing there need not hold. Take $a,b\in X_m^0$ as ordinary scalar characters on the absolute group of $K_m$ and choose an unrestricted scalar cochain $h$ with $dh=a\cup b$. This exists as in §1 of the trace theorem: the local second cohomology vanishes at $p$ by absence of $\mu_p$ and elsewhere the inputs are unramified, so restriction to $K_m(\mu_p)$ and Brauer reciprocity give the global vanishing. Use the same lower-left difference
$$
              \theta=\Lambda_p\big([t]/q_p(t)-[u]/q_p(u)\big)
$$
and nonzero normalization $\epsilon$ there. Set
$$
       D_{tu,m}(a,b)=\epsilon\sum_{v\nmid p,\infty}
               \operatorname{inv}_v\big(\theta_v\cup(h_v+a_v b_v/2)\big),
                                                                            \tag{3}
$$
where $a_v b_v$ is the **pointwise** product. Indeed on each such local group the characters are unramified and therefore proportional. The cochain $-a_v b_v/2$ has differential $a_v\cup b_v$. Only finitely many terms occur. Changes of global primitive contribute zero by reciprocity since $\theta$ is locally zero over $p$. The transpose sum of the two primitives can be taken as the negative pointwise product globally by direct differentiation. Thus (3) is alternating, bilinear, invariant under $\Delta_m$ and additive in prime differences.

Two properties of (3) suffice:
$$
 \begin{split}
      D_{tu,m}|X_m^f(t,u)&= B_{t,m}-B_{u,m}\quad\text{on this space},\\
      D_{tu,m}(\operatorname{res} a,b)&=
                       D_{tu,i}(a,\operatorname{cor} b)
                    \qquad (a\in X_i^0(t,u),\ b\in X_m^0,\ i\le m).
 \end{split}                                                              \tag{4}
$$
Here $B_{t,m}$ is the actual second-lift obstruction restricted to the additive classes in the indicated common subspace. For the first identity use §2 of the trace theorem directly over $K_m$ on the constant line, with the pointwise primitive just specified. Above $t,u$ both characters are zero as cocycles, so the local lifts there can simply be zero and the pointwise primitive vanishes. The comparison at the conjugate places over $p$ uses the strict isomorphism and local coboundary correction there. The local unramified comparison elsewhere is unchanged. In particular the rank on this subspace of each $B_{t,m}$ is at most $\dim Q_{t,m}$ by the second-lift test. The Poitou–Tate argument for this bound uses the whole first Selmer space of the respective receiver in the kernel test. A class lifting at height two lies in the left kernel even after restricting both arguments to the common subspace.

For the second identity use the extension $E_a$ of §1 of the trace theorem, here the two-dimensional space with action
$$
                           g(x,y)=(x+a(g)y,y).
$$
At a place over $t,u$, the actual character $a$ is zero, so this extension there has the specified split coordinates and the chosen local lift of $b$ is $(0,b)$. This choice commutes with corestriction even when $b$ is arbitrary unramified at these places. At the other places outside $p$ use unramified local lifts, as in §2 there, since scalar unramified ambiguities are annihilated by $\theta_v$. Thus the projection formula gives the stated identity. Only the **first** input needs the splitting here. Also restricting an unramified character or corestricting one preserves unramifiedness.

## 2. The trace variation over $K_i$

Use a fixed test height $i\ge2$. In $X_i^0$ write $Z_i$ for the kernel of restriction to the compositum of $K_i$ and the fixed local comparison field. Its dimension is bounded independently of $i$ by the degree of that fixed field. It is $\Delta_i$-stable. For fixed $u$ the differences $D_{tu,i}$ vary by a mixture of uniform translates of
$$
           \operatorname{Tr}_{\Delta_i}\operatorname{Alt}(X_i^0/Z_i)
                                                                            \tag{5}
$$
pulled back to $X_i^0$, in the finite Frobenius count of §1 of [the density calculation](R2119-uniform-positive-density-of-receivers-with-large-nondivisible-sha-over-the-wild-tower.md).

For clarity, use the finite quotient containing a basis of the scalar characters, their primitives $h$ and the extra cyclotomic data at all the ramified primes as in §3 of the trace theorem. Compare $t,t'$ within fixed extra data, using $D_{tu,i}-D_{t'u,i}=D_{tt',i}$. Only the terms above $t,t'$ in (3) remain. If $\sigma$ represents the rational Frobenius, the corresponding choices over $K_i$ are conjugates of $\sigma^{s_i}$. The scalar evaluation at a Frobenius is now simply $h+a b/2$ on that element. On the subgroup fixing $K_i$ and the comparison field, simultaneous values realize every functional on $X_i^0/Z_i$ by the definition of the kernel and ordinary linear duality. Products of commutators in that subgroup fix the extra cyclotomic data and have zero values under all the characters, also on all conjugates. Thus the pointwise part of each evaluation stays fixed. The increments in $h$ at a commutator $[\alpha,\beta]$ are
$$
                      -a(\alpha)b(\beta)+a(\beta)b(\alpha),
$$
giving all elementary wedges on the quotient. For the change $\sigma\mapsto\kappa\sigma$, the product of the $s_i$ conjugate increments in $(\kappa\sigma)^{s_i}$ combined with the places over the prime gives the whole trace over $\Delta_i$, exactly as in §1 of the density calculation. There is no division by $s_i$. Counting by the translation subgroup and Chebotarev proves (5). The explicit local correction in (3) permits this count before imposing any splitting of characters at the varying primes.

## 3. Almost full rank in the finite Frobenius counts

Use the maps (2) of the original projective module and write $B=\mathbf F_p[[\varprojlim\Delta_m]]$, $B_i=\mathbf F_p[\Delta_i]$, $R=\mathbf F_p[[\varprojlim\Gamma_m]]$, $R_i=\mathbf F_p[\Gamma_i]$, with $D_R$ the Ore division ring of $R$. In the regular permutation coordinates modify the right arrow $j_i^\vee$ by right multiplication on the target by a fixed $\tau^{p^e}-1$, where $\tau$ has nonzero first digit in the principal image and $e$ is sufficiently large independently of $i$. This makes the map vanish on $Z_i$. Indeed all conjugates of $\tau^{p^e}$ act trivially there because the dimensions are bounded and the principal group is pro-$p$. A vector in the regular module fixed on the left under all these conjugates is fixed on the right by $\tau^{p^e}$ as well. Over $D_R$ the multiplier is invertible on the $N$-coordinates since every conjugate of $\tau^{p^e}-1$ is nonzero. The composite in (2) there therefore still comes from a fixed matrix $C$ of rank $k$ over $D_R$.

Pull the forms $D_{tu,i}$ back to $(B_i^\vee)^k$ along the left arrow $\pi_i^\vee$. As in §2 of the density calculation all invariant alternating forms on the regular target of the modified right arrow are traces. The modification ensures these are available in (5). In row convention the pulled-back distribution therefore includes uniform perturbations
$$
                               A_i+C_i Z C_i^* ,
$$
where $Z$ ranges uniformly over skew matrices over $B_i$, $*$ means transpose and inversion, $C_i$ is the reduction of $C$, and the fixed shifts $A_i$ can vary between translates. Their ranks are bounded above by those of $D_{tu,i}$ on $Y_i$.

We record the changes to §§3–4 of the density calculation because $C$ can now have deficient rank on the regular space of size $k|N|$. In the $R$-coordinates choose $k$ rows $T$ of $C$ independent over $D_R$ and retain the corresponding square submatrix of the varying form. The perturbation is now $T Z T^*$ in these coordinates. For any fixed limiting shift $A$ the matrix $A+T Z T^*$ is almost surely invertible over $D_R$ under additive Haar measure of the skew matrices over $B$. The same radical argument applies without inverting $C$. In detail, at a deficient sample choose a nonzero radical row $x$ of the retained form. Use $xT\ne0$ in place of the vector in §3 there. At every sufficiently large odd degree $d$, a perturbation of a single diagonal entry of $Z$ by $f-f^*$ with $f$ of degree $d$ gives a nonzero functional at degree $d+2\nu_{\min}(xT)$ of the scalar increment, where $\nu_{\min}$ is the minimum entry degree. Indeed it evaluates the degree-$d$ symbol on the distinct projective transforms of the generic triple by $N$, with nonzero coefficients at its minimum entries. The action on degree one is faithful with no nonidentity scalar by §1 of the original projective module, so homogeneous interpolation there applies. The Schur complement correction has degree at least $2d-O(1)$ since $T$ and the basis are fixed. This increases the rank with conditional probability at least $1-1/p$ in arbitrarily small neighborhoods of each point of a deficient rank stratum. The disjoint-coset measure argument there proves the almost-sure assertion.

The same compactness passage then gives normalized lower rank $k-o(1)$ in probability, uniformly in the shifts. Indeed after taking a convergent subsequence of shifts in the $R$-coordinates and clearing denominators of the limiting inverse, the monomial lower bound per retained coordinate at initial degree $d$ becomes $(s_i-d)(s'_i-d)^2=a_i-O(s_i^2)$ in the notation of the original projective module. Consequently the condition
$$
                      \operatorname{rank}(D_{tu,i}|Y_i)>(k-1/4)a_i        \tag{6}
$$
has relative natural density tending to one as $i$ grows.


## 4. From a single high rank to all higher levels

Choose $i$ sufficiently large so that the loss of twice the splitting codimension at height $i$ is at most $a_i/4$, independently of $t,u$. Fix a prime $t$ passing (6) there. Then the pairing on $Y_i\cap X_i^0(t,u)$ has rank greater than $(k-1/2)a_i$. Choose a basis of a nondegenerate subspace realizing that rank and take corestriction preimages of these vectors in $Y_m$ by (1) of the original projective module. No splitting is required of the preimages.

Let $P=\operatorname{Gal}(K_m/K_i)$. The norm vectors of the preimages are restrictions of the chosen basis, and pair with the preimages by the same invertible matrix by the second formula of (4). Indeed the first arguments downstairs are split. Thus the norm vectors are independent modulo the radical of $D_{tu,m}$ on the **whole** $X_m^0$. As in §4 of [the fixed-pair calculation](R2119-a-positive-proportion-of-nondivisible-tate-shafarevich-classes-for-pairs-of-fixed-receiving-primes.md), the $P$-translates of the preimages give independent regular blocks modulo that radical by testing the fixed subspace of a free module for the finite $p$-group $P$. This proves
$$
               \operatorname{rank}(D_{tu,m}|X_m^0)>(k-1/2)a_m
                                                  \quad(m\ge i).           \tag{7}
$$

## 5. An integral rank limit for each fixed pair

We now show for every fixed pair $t,u$ as above that
$$
               \operatorname{rank}(D_{tu,m}|X_m^0)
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
