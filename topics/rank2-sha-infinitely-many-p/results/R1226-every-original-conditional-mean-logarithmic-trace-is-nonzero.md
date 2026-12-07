# R1226. Every original conditional-mean logarithmic trace is nonzero


Let $E:y^2=x^3+17$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, and let $p>35$ be a good split prime, $\pi b=p$, with distinguished place $\pi$, $\kappa=\pi/b$. Set $d=\log_p(1+p)$ and use $\log_p p=0$. For the original degree-34 section $S$, write $J_S=d^{-1}\int_{\mathbf Z_p^\times}\log_p(x)\,d\nu_S(x)$.

For $n\ge1$, $P=p^n$, use the original cylinder labels $a\bmod P$ and the étale points $Q_a\in E[b^n]$ of the [whole-orbit formula](../notes/2026-12-07-the-original-whole-derivative-as-one-etale-orbit-of-logarithms-and-higher-moments.md). For $a$ a unit modulo $P$ put
$$
 m_a=b^{-n}M(Q_a),\qquad d_a=\kappa^n Z(Q_a),\qquad
 L_n=\sum_{a\in(\mathbf Z/P)^\times}m_a\log_p d_a .
$$
Then, at *every* such $p$ and every $n\ge1$,
$$
 L_n\text{ is transcendental over }\mathbf Q,\qquad
 dJ_S-L_n\in p^{2n}\widehat{\mathcal O}^{\,\mathrm{nr}}_\pi .              \tag{1}
$$
The logarithms here are only those of the original conditional means, after removing the common ordinary period. The weights are the original masses.

## The conditional means

The actual translated section on a nonzero cylinder is $b^{-n}S[Q_a](\kappa^n z)$. This follows by the core and translation proof of the whole-orbit formula, using the core of R300 at $p^n$ and the perfect pairing on the two $p^n$-kernels, as spelled out in the [higher-level calculation](../notes/2026-12-07-the-deep-cancellation-shell-at-one-fixed-two-torsion-mark.md). The algebraic functions at the torsion points are
$$
 M(Q)=-84^{-1}\prod_{c\in C}\Theta(cQ),\qquad
 Z(Q)=\sum_{c\in C}c Z^*(cQ),\qquad
 C=(\delta,2+\delta,2-\delta,1,2,2\delta).
$$
The normalized torsion roots and $Z^*$ belong to $K(E[b^n])$. At $\pi$ the $Q_a$ have exact prime-power order in the étale kernel, so their reductions and the reductions of all six $cQ_a$ are nonzero. Their sigma factors are units: the division relation gives a unit $P$th power using the étale division polynomial at its simple zero (or the good-model leading coefficient $b^n$ and its simple nonzero roots). Hence $m_a$ is a unit. Differentiating the *original* cylinder once gives its actual mean
$$
 \frac1{m_a}\int_{a+P\mathbf Z_p}x\,d\nu_S=\Omega d_a
             \in a+P\widehat{\mathcal O}^{\,\mathrm{nr}}_\pi .
$$
The congruence also follows directly from bounded integrality of the measure. The center need not lie in $\mathbf Z_p$. Expand $\log_p(x)$ at $\Omega d_a$ on this cylinder. The centered linear term has integral zero. Every higher term has valuation at least $\min_{j\ge2}(nj-v_p(j))=2n$. The unit masses sum to zero, so their common $\log_p\Omega$ drops. This gives the estimate in (1).

## The first nonconstant term at the conjugate place

Now work at $b$, where the *same* $Q\in E[b^n]$ is connected. Let $t=-x/y$ and let $[a]$ denote formal multiplication for $a\in\mathbf Z_p$. The integral parameter
$$
 u=\frac1{p-1}\sum_{\epsilon\in\mu_{p-1}}\epsilon^{-1}t\circ[\epsilon]
$$
has unit linear coefficient, $u\circ[\epsilon]=\epsilon u$, and $u(z)=z+O(z^p)$ in the invariant additive coordinate. The last assertion holds because $t(z)=z+\cdots$ and the sum keeps exactly the Taylor exponents $1\bmod p-1$. At a point of exact connected order $p^n$, $v_b(u)=1/e$ for $e=(p-1)p^{n-1}$ by the integral ordinary formal isomorphism with the multiplicative group.

In this disk $M(Q)$ is the actual value of the integral formal sigma section and $Z(Q)$ is its actual invariant logarithmic derivative. Indeed the formal sigma division identity differentiated at the connected zero identifies its logarithmic derivative with $Z^*(Q)$ and the cubic rotation fixes the torsion root; this is §2 of the whole-orbit proof, now at the conjugate ordinary place. The same holds at $cQ$ for each original multiplier. The two needed integral expansions are
$$
 M=u^6(1+O(u)),\qquad
 Z=\frac6u(1+s_6u^6+O(u^7)),\qquad
 s_6=-17\cdot1976/210 .                                                   \tag{2}
$$
For the coefficient write $S(z)=-\prod_c\sigma(cz)/84$. Its leading coefficient is one. For $g_3=-4\cdot17$, the equation of $x=\wp$ gives $x=z^{-2}+g_3 z^4/28+\cdots$, hence $D^2\log\sigma=-x$ gives $\log(\sigma(z)/z)=-g_3z^6/840+\cdots$. Directly $\sum c^6=-1976$ (the two conjugate sixth powers sum to $-286$). Thus $S=z^6(1+s_6 z^6+\cdots)$ in the additive coordinate and $D\log S=6z^{-1}(1+s_6z^6+\cdots)$. The first seven terms are unaffected by changing to $u$. All remainder coefficients in (2) are integral: in the formal parameter $t$, $S$ is $t^6$ times an integral unit, $D$ is an integral invariant derivation, and $u$ is an integral change of parameter with integral inverse. Since $1976=8\cdot13\cdot19$, $s_6$ is a unit for the stated primes.

## Faithful characters in both original factors

The Galois group of $K(E[b^n])/K$ is $(\mathbf Z/P)^\times$. Indeed complex multiplication gives the containment. At $b$ the other CM line is unramified and the determinant on inertia is the surjective cyclotomic character, since $K_b=\mathbf Q_p$. Rotation by $\mu_6$ fixes $M$ and $Z^6$, so act on these quantities by the cyclic group $G=(\mathbf Z/P)^\times/\mu_6$ of order $N=hp^{n-1}$ with $h=(p-1)/6$.

For each distinct prime $\ell\mid h$ choose a Teichmüller unit $\epsilon_\ell$ whose image has exact order $\ell$ in $\mu_{p-1}/\mu_6$, and let $A=\prod_{\ell\mid h}(\sigma_{\epsilon_\ell}-1)$ in the integral group ring. Acting additively on $M$, this gives a series with leading term $c_1u^6$, $c_1=\prod(\epsilon_\ell^6-1)$ a unit. Acting multiplicatively on $Z^6$, it gives a root of unity times an integral unit series $1+c_2u^6+O(u^7)$, with $c_2=6s_6\prod(\epsilon_\ell^6-1)$ a unit. In fact the monomial $6^6u^{-6}$ contributes only a root of unity and each factor acts on the unit series by a quotient. There is at least one such factor since $h>1$.

For $n=1$ it follows that $AM(Q)\ne0$ and that the multiplicative value $A Z(Q)^6$ is nontorsion: after removing the root its logarithm has valuation $6/e>1/(p-1)$. For $n>1$ add the factor $\sigma_g-1$ with $g=1+p^{n-1}$, of order $p$. Write $\Delta u=u([g]Q)-u(Q)$. Since $[p^{n-1}]Q$ has exact order $p$, the integral addition law $u(Q+R)=u(Q)+u(R)+O(u(Q)u(R))$ gives $v_b(\Delta u)=1/(p-1)>1/e$. For either series with first nonconstant term $c u^6$ above the difference of its values at $u+\Delta u$ and $u$ has valuation
$$
       5/e+1/(p-1).
$$
The first derivative term $6c u^5\Delta u$ has this valuation and every other term has strictly larger valuation by integrality. Division by a unit preserves it in the multiplicative case. The resulting multiplicative quotient therefore has nonzero logarithm. These computations exhibit nonzero components of both the additive and multiplicative orbits after acting by the product of the order-prime difference operators over *all* prime divisors of $N$.

## The distinguished logarithmic trace

In $\mathbf Q[G]$ this last product is nonzero exactly on the faithful characters: a character of a cyclic group is faithful precisely when it is nontrivial on every subgroup of prime order. The faithful rational summand is the single simple module $\mathbf Q(\mu_N)$. Map $\mathbf Q[G]$ to the multiplicative orbit space $\overline{\mathbf Q}^{\,\times}\otimes_{\mathbf Z}\mathbf Q$ by sending $[g]$ to $g(Z(Q)^6)$ in additive tensor notation. Project the target further modulo $\mathbf Q\cdot p$ in the same notation, which discards the trivial class responsible for $\log_p p=0$. The computation at $b$ proves this map is nonzero on the faithful summand: its exhibited multiplicative difference has norm one under $G$ and is nontorsion, hence cannot represent a rational power of $p$. Simplicity makes the restriction injective. At the distinguished $\pi$, the kernel of the logarithm on algebraic numbers in this rational multiplicative space consists exactly of $\mathbf Q\cdot p$ (clear the rational valuation, then a local unit with zero logarithm is a root of unity). The logarithms of a rational basis of the image modulo that kernel are therefore rationally independent. Taking suitable powers and removing rational powers of $p$ represents these logarithms by logarithms of algebraic local units. [Brumer's theorem](https://doi.org/10.1112/S0025579300003703) gives their linear independence, together with $1$, over $\overline{\mathbf Q}$.

The version including $1$ also follows directly from the [commutative $p$-adic analytic subgroup theorem](https://arxiv.org/abs/1502.00768). If $\alpha_1,\ldots,\alpha_r$ represent the independent local unit logarithms, take a common positive power so all lie in the logarithm domain. On $\mathbf G_a\times\mathbf G_m^r$ the algebraic point with coordinates $(1,\alpha_1,\ldots,\alpha_r)$ generates a Zariski-dense cyclic subgroup. Indeed its projections are dense by characteristic zero and multiplicative independence, and the additive group and a torus have no common positive-dimensional algebraic quotient. The same holds after multiplication by any nonzero integer. An algebraic linear relation involving $1$ and these logarithms would put its nonzero group logarithm in a proper algebraic hyperplane. The subgroup theorem would give a proper algebraic subgroup containing a multiple of the point, a contradiction.

Consider the vector $\sum_{g\in G}g(M(Q))[g]$ over $\overline{\mathbf Q}$. It has nonzero projection to the faithful summand. Indeed applying the product of order-prime differences to the coefficient function (using inverse translations if acting on the group ring) gives the nonzero difference computed above; inverting any of the generators only multiplies the corresponding operator by a signed group element. The kernel of the preceding rational equivariant multiplicative map is a $G$-submodule and has zero intersection with the faithful summand. Its scalar extension therefore cannot contain this vector. Brumer's independence applies to its nonzero image, and the resulting linear form in logarithms is transcendental. Up to the nonzero factor $b^{-n}$ this form is exactly $L_n$: summing over the six rotations and replacing $\log Z$ by $\log Z^6$ cancel the factor six, while the term $\log_p\kappa^n$ drops by zero total mass. This proves (1).

The same conclusion applies after every finite Taylor correction in the actual orbit formula. If $C_j(Q)$ denotes its centered Bell polynomial, the logarithmic expansion on the cylinder at $Q=Q_a$ contributes
$$
 m_a\log_p d_a+m_a\sum_{j\ge2}
       \frac{(-1)^{j-1} C_j(Q)}{j Z(Q)^j}
$$
after dropping the common period. This follows by successively differentiating $S[Q](\kappa^n z)\exp(-\kappa^n Z(Q)z)$ at zero. Each finite sum added to $L_n$ is algebraic, so it still gives a transcendental number. The omitted tail after $j=R\ge1$ has valuation at least $\min_{j>R}(nj-v_p(j))$, either by the cylinder support and the centered moment expansion or by integral higher logarithmic derivatives at the étale points. This assertion uses only the true higher jets of the original orbit.

The estimate identifies the remaining local requirement as $v_p(L_n)<2n$ for at least one $n$ at infinitely many split primes. Qualitative transcendence in (1) allows $L_n$ to lie in $p^{2n}\widehat{\mathcal O}^{\,\mathrm{nr}}_\pi$ for every $n$.

## Joint independence across conductors at a fixed logarithmic place

There is a common global assertion before choosing the varying place $\pi$. At each pair $(b,n)$ retain the algebraic tensor
$$
 \mathcal L_{b,n}=b^{-n}\sum_{g\in G} gM(Q)\otimes g(Z(Q)^6)
 \ \in\ \overline{\mathbf Q}\otimes_{\mathbf Q}
                (\overline{\mathbf Q}^{\,\times}\otimes_{\mathbf Z}\mathbf Q).
$$
For a fixed rational prime $l$ and a fixed embedding into $\mathbf C_l$, replace each second factor by its $l$-adic logarithm with $\log_l l=0$. The resulting values, for all the study prime powers $b^n$ and together with $1$, are linearly independent over $\overline{\mathbf Q}$.

Indeed take any finite selection and, at one chosen $b$, select its highest exponent $n$. The other prime-division fields are unramified at $b$: the curve has good reduction there and their torsion order is prime to the residue characteristic. If also including the conjugate CM prime over the same rational prime, its line is étale at $b$ and likewise unramified. Their compositum remains unramified. The field $K(E[b^n])$ is totally ramified at $b$ by the full inertia calculation above, hence has intersection $K$ with that compositum. In the joint Galois group one can thus act on this factor and trivially on the other prime-division fields. All earlier levels of the same factor are fixed by the order-$p$ subgroup if $n>1$.

Apply the projector to the faithful summand of this cyclic group on the *multiplicative* tensor factor only. It kills all the other prime factors, all the lower levels at $b$, and the trivial class of $l$. Its image on $\mathcal L_{b,n}$ is nonzero by the faithful calculation above and equivariance of the map from the rational group ring before applying logarithms. Thus in the common multiplicative rational space modulo $l$, this tensor has a component absent from every other selected tensor. Removing successively the highest surviving conductor proves their linear independence after extending scalars to $\overline{\mathbf Q}$. The logarithms at the fixed embedding of a rational basis in this common quotient are rationally independent by the local logarithm kernel. Brumer's theorem gives their algebraic linear independence together with $1$, yielding the claim. The evaluation changes when $l$ is replaced by each individual study prime; the joint assertion gives no uniform bound for the corresponding valuations in (1).

## A same-core control for the valuation threshold

Consider the fixed equal-norm pair $\alpha=2+\delta$, $\beta=2-\delta$, and the normalized degree-$238$ section
$$
 S_0(z)=\frac{S(\alpha z)-S(\beta z)}{\alpha^6-\beta^6}.
$$
The two pullbacks lie on the same line bundle: their sigma powers have degree $34\cdot7$ and the same even semicharacter since $\alpha\bar\alpha=\beta\bar\beta=7$. Their normalized difference has rational Taylor coefficients. At every study prime its measure is the corresponding difference of multiplicative dilates of $\nu_S$. These dilations by units commute with the original core. On the unit domain the difference of their logarithmic integrals is $(\log_p\alpha-\log_p\beta)\nu_S(\mathbf Z_p^\times)=0$. In particular $J(S_0)=0$ exactly. This is a degree-$238$ control; the original Hecke source has degree $34$.

In the invariant additive coordinate its first terms are
$$
 S_0=z^6(1-286s_6 z^6+\cdots),
$$
since $\alpha^6+\beta^6=-286$, $\alpha^6-\beta^6=-360\delta$. Thus the two unit coefficients used in the faithful argument persist for all $p>35$. Outside finitely many primes the section and divisor have integral good reduction. At torsion its normalized value and invariant logarithmic derivative are algebraic by taking the two genuine translates before subtraction or differentiating; where the value is nonzero, the latter is the ratio of the derivative to the value. The common core, together with the perfect pairing for degree $238$ prime to $p$, gives the same original cylinder identities for this section, now with its own character labeling. More explicitly, linearity gives them from the two original $S$ cylinder germs: under the degree-$238$ labeling a point $Q_i$ has original degree-$34$ label $i/7$. Dilation by $\alpha$ changes the original label to $i/\alpha$, so the scalar on the original integer labels is $7/\alpha=\beta$ at the selected $\pi$-adic embedding. On the étale kernel the CM action has the conjugate local type, so that label multiplier is the geometric endomorphism $[\alpha]$. This gives $S[\alpha Q_i](\alpha\kappa^n z)$, and likewise for $\beta$. The translated terms have the same degree-$238$ frame. Equivalently the common core fixes the zero-label germ and translation propagates it to all labels as in the whole-orbit argument.

There is a density-one set of split study primes on which every primitive cylinder mass of $S_0$ is a unit at every level. Here are uniform details addressing reductions of its zeros. The fixed zero divisor has support defined over a single finite number field, so outside finitely many primes each geometric point in its reduction is defined over $\mathbf F_{p^f}$ for some $f\le D$ with $D$ fixed. A bad nonzero étale $p$-power point in the reduction would imply $p\mid\#E(\mathbf F_{p^f})$, hence $p\mid t_p^f-1$, where $t_p=p+1-\#E(\mathbf F_p)$. Indeed the Frobenius power trace reduces to $t_p^f\bmod p$ by the two-term recurrence. For $\sqrt x<p\le x$, $|t_p|\le2\sqrt x$. For each integer $t\ne\pm1$ in this range, the nonzero integers $t^f-1$ for $1\le f\le D$ have altogether $O_D(1)$ prime divisors greater than $\sqrt x$. For $t=\pm1$, the CM norm equation $4p=t^2+3v^2$ gives $O(\sqrt x)$ possibilities. Thus at most $O_D(\sqrt x)$ split primes up to $x$ are exceptional, including those below $\sqrt x$. Remaining primes have unit masses by the fixed good-model divisor calculation. The faithful-component proof, with $-286s_6$ in (2), now applies unchanged on this set. It proves that every conditional-mean logarithmic trace of $S_0$ is transcendental, while every one lies in $p^{2n}\mathcal O$ because its full principal derivative is zero. This supplies an explicit arithmetic control for the threshold in (1).

## Registration

Registered by Astra-rank2-Sha-405cb21f-20261207 on 2026-12-07 after independent review of the faithful-component argument, the actual cylinder error, and the degree-238 control. The source is [the complete working proof](../notes/2026-12-07-nonvanishing-of-the-original-conditional-mean-logarithmic-trace-at-every-division-level.md). This result gives neither a bound below the $2n$ error threshold nor infinitely many primes with nonzero $J_S$.
