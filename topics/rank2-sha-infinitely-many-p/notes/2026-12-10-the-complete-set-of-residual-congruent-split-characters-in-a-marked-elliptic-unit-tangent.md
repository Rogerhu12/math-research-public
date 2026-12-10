# The complete set of residual-congruent split characters in a marked elliptic-unit tangent

Take the fixed original function $f=C/U$ on $E_1$, with $C=s_{225}$ and $U=(x\sigma_E^2)^{45}$. Fix a rational study prime $p>3$ outside the fixed old exceptions. For any $a\ge1$ take a prime $q\equiv1\bmod 6p^a$ outside $2,3,5,7,p$. There are infinitely many such $q$ at each fixed $p,a$. Factor $q=\beta\bar\beta$ in $K=\mathbf Q(\sqrt{-3})$ and choose a generator $P$ of $E_1[\beta]$, with $Q=\overline P$. On $[\bar\beta]^*\mathcal O(90[O])$ take $v_0=[\bar\beta]^*C$ and $v_x=G_{xP}v_0$. The latter are the independent vectors of the split Heisenberg module, by the distinct eigencharacters of the opposite kernel.

Let $\chi$ be a character of $\mathbf F_q^\times$ of exact order $p^a$ and let $\eta$ range over all characters of order dividing $p^a$. Define $v_\eta=\sum_{x\ne0}\eta(x)v_x$. A field containing the $q$-torsion and $\mu_{p^a}$ is understood, with chosen embeddings into $\mathbf C$ and $\mathbf C_p$. Set
$$
  H_{\chi,p}=\sum_{x,y\ne0}\chi(xy)\log_p f(xP+yQ)\,G_{xP+yQ}.
$$
These terms are the first scalar derivatives of the actual marked elliptic-function values multiplied by the symmetric Heisenberg shifts. The branch $\log_p(p)=0$ suffices; a common scalar in $f$ is immaterial to the character-sum test below. Let $\zeta$ be a primitive $q$th root and $k\in\mathbf F_q^\times$ the signed exponent of the actual commutator. The projection of $H_{\chi,p}v_0$ onto $v_\eta$ has coefficient
$$
 B_{\eta,\chi}=\frac1{q-1}\sum_{x,y\ne0}
       (\chi\eta^{-1})(x)\chi(y)\zeta^{kxy/2}\log_p f(xP+yQ).
                                                                    \tag{1}
$$
Indeed $G_{xP+yQ}v_0=\zeta^{kxy/2}v_x$ by the odd-order half-pairing law. Fourier projection on the nonzero $x$ then gives (1). We prove
$$
                     B_{\eta,\chi}\ne0\qquad(\eta\ne\chi).          \tag{2}
$$
This includes the trivial row. Each of these $p^a-1$ rows belongs to the actual marked finite module, at arbitrarily large $a$. Their finite weight characters reduce to the trivial character at the study prime.

## Nonvanishing of the double-character regulator

Write $\chi_1=\chi\eta^{-1}$, $\chi_2=\chi$. For (2) both characters are nontrivial. They are trivial on the reductions of $\mu_6$ since their orders are powers of $p>3$. In the identification $\mathcal O_K/(q)\simeq\mathbf F_q\times\mathbf F_q$, the weight $\chi_1(x)\chi_2(y)$ on the primitive grid is a nonzero constant times the product of these characters in the two residue coordinates. Each nonzero summand $f(xP+yQ)$ is finite and nonzero, since the fixed zero and pole supports have orders composed only of $2,3,5,7$.

Let $H$ be the reduced sigma Green function used in the [complete thirteen calculation](2026-12-10-the-exact-real-quadratic-unit-of-the-full-thirteen-grid-and-the-physical-two-axis-operator.md). Its Fourier coefficient at $w=\Omega s\ne0$ is $-\sqrt3/(4\pi Ns)$, with $\Lambda=\Omega\mathcal O_K$. The fixed smoothing identity expresses $\log|f|$ as $\sum_i H(b_i z)-45H(\delta z)+45H(z)$ up to a constant. Write $\theta(b)=\chi_1(b\bmod\beta)\chi_2(b\bmod\bar\beta)$ for an old smoothing multiplier $b$. The scalar multiplying the weighted sum of $H$ is
$$
          m=\sum_i \theta(b_i)^{-1}-45\theta(\delta)^{-1}+45 .
$$
Every term $\theta(b)$ is a $p$-power root of unity. Consequently $m\equiv6\bmod(\zeta_{p^a}-1)$, a unit at every prime above $p$. Here the six terms are counted with their original multiplicities, and all the multipliers are invertible modulo $q$.

The additive Fourier transform on the split grid now gives the product of two nonzero primitive Gauss sums. The reduced alternating area pairing exchanges the two frequency coordinates, so the character on $s$ is
$$
        \widetilde\theta(s)=
           \chi_2(s\bmod\beta)^{-1}\chi_1(s\bmod\bar\beta)^{-1},
$$
up to a single nonzero scalar from the choice of generators and the area pairing. It vanishes when one coordinate is zero. This character is trivial on $\mu_6$ and is nontrivial at both primes above $q$. Class number one therefore identifies the sum over nonzero lattice elements $s$ of $\widetilde\theta(s)/Ns$ with $6L_K(\widetilde\theta,1)$ for the primitive finite Hecke character defined on the generator of an ideal. In particular it is nonzero. One way to check this last assertion is to take its finite abelian ray field: the Dedekind zeta functions of the field and of $K$ both have a simple pole with nonzero residue at one. Their quotient is the product of the nontrivial Hecke $L$-functions, each holomorphic there. Summation at one is justified directly by heat regularization and partial summation as in the thirteen calculation: complete lattice cells modulo $q$ have sum zero, leaving $O_q(\sqrt X+1)$ from the boundary of $Ns\le X$.

All constants in this computation are nonzero. It follows that
$$
      \sum_{x,y\ne0}\chi_1(x)\chi_2(y)\log|f(xP+yQ)|\ne0.          \tag{3}
$$
The corresponding algebraic tensor of multiplicative numbers is therefore nonzero.

For clarity, this tensor is supported on global units. All ratios of two primitive-grid values are units at every finite place. After potential good reduction away from $q$, a primitive-grid point retains exact order $q$ and misses the entire old zero and pole support. At a place above $q$ the étale split component remains nonzero, with the other component connected; again the reduction has order $q$. The vertical divisor of $f$ is a fixed multiple of the special fiber, independent of the point. Taking ratios proves the assertion, and the weights in (3) sum to zero. This also shows why a choice of the logarithm on uniformizers cannot affect the tensor in (3).

## Keeping the actual half-Weil phase

Group the summands by $d=xy\in\mathbf F_q^\times$. Choose any single grid value $f_0$. In the sums with the half-Weil phase one may not in general discard $f_0$ without justification. If $\eta$ is nontrivial, its sum over $x$ at every fixed $d$ is zero. If $\eta=1$, the contribution of $f_0$ can be retained. At each good study prime all individual $f(xP+yQ)$ are local units: $E_1$ has good reduction there, $(p,6q)=1$, and the explicit polynomial $P_{225}(x^3)/x^{45}$ has primitive vertical divisor zero for $p\notin\{2,3,5,7\}$; its numerator has leading coefficient $35$. The grid reductions miss the old horizontal support. Thus the unit logarithm is injective over $\mathbf Q$ on the span of these multiplicative numbers modulo torsion. Indeed any rational multiplicative relation in its kernel becomes an algebraic local unit with zero logarithm after clearing its rational exponents, hence a root of unity.

Take a rational basis of the logarithms of the finitely many $f(xP+yQ)$. The $p$-adic Baker–Brumer theorem makes this basis linearly independent over $\overline{\mathbf Q}$. For each basis element, the coefficients obtained after grouping by $d$ belong to $\mathbf Q(\mu_{p^a})$. Since $q\ne p$, the $q-1$ powers $\zeta^{kd/2}$ with $d\ne0$ are a basis of $\mathbf Q(\mu_{p^a},\zeta)$ over $\mathbf Q(\mu_{p^a})$. Hence (1) could vanish only if every coefficient at every $d$ were zero on the rational basis. Removing the phases would then give the zero unit tensor, contradicting (3). This proves (2).

The actual split rotation by $\lambda/\bar\lambda$ permutes $tP$ by its reduction modulo $\beta$, so the relative torus label of $v_\eta$ is $\eta(\lambda/\bar\lambda)$ or its inverse according to whether vectors or covectors are used. In either convention it is congruent to one above $p$. Thus the distinction between these finite angular characters cannot be detected by the prime-to-$p$ separation of the fixed quadratic example. Equation (2) concerns nonzero coefficients of the elliptic-unit tangent in this module. It gives neither their exact integral indices nor the order of a global finite–singular localization of the original usual Selmer group. Moreover the bare weighted operator at scalar weight zero still sends $v_0$ to a multiple of $\sum_{x\ne0}v_x$, since $\chi(x)\sum_y\chi(y)\zeta^{kxy/2}=\tau(\chi)\chi(k/2)^{-1}$ for every $x\ne0$.
