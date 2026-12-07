# A fixed meromorphic differential factor for the original marked tangent

Fix either original source. Write $M=4\ell$, with $\ell=137$ or $73$, and $G=\theta_{\eta_\delta}$ of primitive tame level $M$. Let $X=X_1(M)$ and write $\omega$ for its Hodge bundle. Use the full original functional
$$
 L(f)=K_d(\mathcal S_u\mathcal B_{d,0}f)(E_0,\omega_0),\qquad K_d=4\kappa_d/\sqrt{2h},
$$
where the integer $h$ in $K_d$ is the parameter $1$ or $3$ of the source. Take the additive translation after all old degeneracies, including $V_9$ in the second row. The pullback of $\omega_0$ to the original Gaussian curve is $dz$. Work over a fixed number field containing the marked curves, differentials, coefficients of the finite correspondences, and the fixed Hecke eigenvalues used below. Use the algebraic Kodaira–Spencer isomorphism $\mathrm{KS}:\omega^2\simeq\Omega_X^1(\log\mathrm{cusps})$.

Consider sufficiently large split primes $p$ with $\chi_\ell(p)=1$. Take the original embedding and $\alpha=\eta_\delta((\pi))=\eta_\delta((\bar\pi))$. Let $D=\partial_T({\bf H}_--{\bf H}_+)|_0$ be the weight-one generalized form of the pure CM result, with $T=(1+p)^s-1$ at arithmetic weight $1+s$. Put $G_\alpha=G-\alpha V_pG$. The actual marked identities with the algebraic differential are
$$
             L(G_\alpha)=0,\qquad L(D)=b^{-1}M'_d(0),\qquad
             b=(2\sqrt2\,i)^{-1}.                                      \tag{1}
$$
Indeed $\omega_{\rm can}=\Omega_p^{-1}\omega_0$ and evaluating a weight-one form at $\omega_{\rm can}$ multiplies its value by $\Omega_p$. Thus the Igusa period in the pure result cancels. Also $L(G)=0$ by the classical single-root identity.

## The fixed section and its principal parts

Choose a polynomial $P$ in finitely many good Hecke operators acting on classical weight-one cusp forms at level $M$ as the projector onto $G$. The primitive eigenline has multiplicity one at its conductor. Finitely many good eigenvalues distinguish it from each of the other systems at this level. Taking a product of the corresponding linear factors, normalized to value $1$ on $G$, gives the prescribed projector on the whole space, including old subspaces. All its correspondences and denominators are fixed.

On meromorphic test forms regular at the indicated CM points, $LP$ is a finite sum of evaluations at marked curves with specified differentials. This follows directly by composition of correspondences, before restriction to cusp forms. For each evaluation $c f(x,\omega_x)$ prescribe the simple principal part of a weight-one section $h$ (now denoting the meromorphic section) satisfying
$$
         \operatorname{Res}_x\mathrm{KS}(h f)=c f(x,\omega_x).
$$
In a local parameter $t$ the dual principal part is $c\,dt/(t\,\omega_x)$ under Kodaira–Spencer, with $\omega_x$ extended to a nonvanishing frame. Add the parts at repeated points. There exists a meromorphic $h$ with exactly this principal-part datum, holomorphic elsewhere, including at the cusps. By Serre duality the obstruction in $H^1(X,\omega)$ pairs with $H^0(X,\omega(-\mathrm{cusps}))$ by these residues. It vanishes since $P$ projects onto $G$ and $L(G)=0$. The exact sequence of principal parts gives $h$. Fix a choice over the fixed field, enlarging it if necessary. Adding a holomorphic section permits taking $h\ne0$. The full identity below is independent of this choice. Discard the fixed primes of bad reduction, nonintegrality or collision of this finite datum. All its CM points have ordinary reduction at the remaining split $p$, since their underlying curves are isogenous to the Gaussian curve.

On the ordinary generalized line,
$$
                   P D=D+c_p^*G_\alpha.                                  \tag{2}
$$
Here $c_p^*$ is merely the coefficient of the fixed polynomial on that line. Differentiation of the eigenfamilies gives $(T_r-a_r(G))D=(a'_{r,-}-a'_{r,+})G_\alpha$ for every good operator used in $P$ away from $p$. This proves (2), with $c_p^*$ integral after the fixed exclusions, and $L(PD)=L(D)$ by (1).

## Algebraic residues to every precision

For $a\ge1$ put $s_a=(p-1)p^{a-1}$, $e_a=p^{a-1}$, $T_a=(1+p)^{s_a}-1$, and
$$
        J_a=\frac{H_{-,s_a}-H_{+,s_a}}{T_a},\qquad
        R_a=\frac{J_a}{E_{p-1}^{\,e_a}}.                                 \tag{3}
$$
Use the two primitive classical harmonic theta series and the level-one Eisenstein series $E_{p-1}$ with constant term one. We have $v_p(T_a)=a$. The difference of the two ordinary families divided by $T$ has integral coefficients because their constant terms agree. Its specialization at $T_a$ is congruent to $D$ modulo $p^a$. Passing from either stabilization to its primitive classical harmonic theta adds coefficients divisible by $\pi^{s_a}$ of valuation at least $s_a$. Since $s_a-a\ge a$, the numerator after division by $T_a$ in (3) is an integral weight-$1+s_a$ cusp form and its $q$-expansion agrees with that of $D$ modulo $p^a$. Integrality also follows geometrically from the integral $q$-expansion principle on the fixed curve. The denominator has expansion $1\bmod p^a$ since $E_{p-1}(q)\equiv1\bmod p$. The Igusa $q$-expansion principle thus gives $R_a\equiv D\bmod p^a$ on the ordinary locus as weight-one sections. This comparison holds after applying the fixed correspondences and at their marked ordinary points. At $a=1$, $R_1\bmod p=J_1/A$ with $A$ the Hasse invariant.

Let $Z_p$ be the geometric zero set of $E_{p-1}$ on $X$. There is one simple unramified lift above each geometric supersingular point, since $A$ has simple zeros on this fine curve and its cusp expansion is $1$. Take geometric sums, or equivalently sums of residue-field traces. The algebraic residue theorem gives
$$
 b^{-1}M'_d(0)\equiv-\sum_{y\in Z_p}\operatorname{Res}_y
                   \mathrm{KS}(h R_a)\pmod{p^a}.                         \tag{4}
$$
Indeed the sum at the ordinary poles is $L(P R_a)\equiv L(PD)$. Since $J_a$ is cuspidal, $\mathrm{KS}(h R_a)$ has no cusp residues. At $a=1$ each supersingular term is the simple residue $h(y)J_1(y)/dA(y)$ with the indicated differential identification. This uses one fixed $h$ for all $p$ and all precisions.

Each summand of (4) is integral and compatible in $a$. In an integral frame the equation for $E_{p-1}$ gives a regular parameter at its lifted zero. Integrality follows by taking the coefficient of degree $e_a-1$ after factoring out the pole. Moreover
$$
        J_{a+1}-J_a E_{p-1}^{e_{a+1}-e_a}\equiv0\bmod p^a
$$
as sections of the same classical weight, by (3) and the integral $q$-expansion principle. Clearing the denominator proves compatibility at every lifted point. Adding a holomorphic section to $h$ has zero effect on the full sum by the residue theorem.

## A nonzero response at supersingular neighbours

At $5$, for $p\ne5$, one has
$$
 T_5 D=d_{5,p}G_\alpha,\qquad
 d_{5,p}=(\eta_\delta(2+i)-\eta_\delta(2-i))
          \frac{\log_p((2-i)/(2+i))}{\log_p(1+p)}\ne0.                  \tag{5}
$$
This follows by differentiation and $a_5(G)=0$. The two signs are opposite because $(5|\ell)=-1$. The Gaussian quotient is a $p$-adic unit and is not a root of unity, by its opposite valuations above $5$. Put $v=v_p(d_{5,p})$. On the ordinary locus in characteristic $p$,
$$
                         G_\alpha=G-\alpha G^p/A.                        \tag{6}
$$
Indeed $V_p G$ has expansion $G(q^p)=G(q)^p$ in characteristic $p$ since $G$ has integer coefficients. Thus at every supersingular point where $hG$ is nonzero, the disk residue of $\mathrm{KS}(hG_\alpha)$ modulo $p$ is nonzero. Only a number bounded independently of $p$ of supersingular points are excluded, by the fixed divisors.

At $a=v+1$, apply the $5$-isogeny correspondence to $R_a$ on punctured supersingular disks. Pair the six pullbacks with $h$ and take their residues on each source disk, retaining the original weight-one isogeny pullback and the Hecke normalization. At every preceding supersingular point the sum is nonzero modulo $p^{v+1}$: by (3) and (5) it equals the disk residue of $\mathrm{KS}(h\,d_{5,p}G_\alpha)$, whose first nonzero digit was computed in (6).

For precision, a disk residue means the sum over the poles in the disk, or its Laurent coefficient on the punctured special disk at finite precision. The two maps from the fine curve of order-five subgroups are étale in characteristic $p$. In a local integral frame their pullbacks of $E_{p-1}$ reduce to a unit times the Hasse parameter and hence can be inverted on the punctured disk modulo $p^{v+1}$. The six restrictions over a geometric source disk exist after unramified base change. To read the congruence of germs explicitly one may represent $G_\alpha$ at this precision by the expansion of the normalized ordinary family at weight $1+s_a$, replacing it by the primitive classical $H_{+,s_a}$ and dividing by $E_{p-1}^{e_a}$. The errors have valuation at least $a$. All congruences now compare rational weight-one forms regular on the ordinary part. Clearing the finitely many pole denominators and using the integral $q$-expansion principle proves their local congruence on the punctured disks. Formulas (5) and (6) give the asserted valuation. The change of Kodaira–Spencer frame under an order-five isogeny is a unit for these $p$.

Consequently at least $\#X_{\rm ss}(\overline{\mathbf F}_p)-O(1)$ oriented edge terms, counted over all source vertices, give a nonzero residue modulo $p^{v+1}$. At least $(\#X_{\rm ss}-O(1))/6$ target vertices occur because the dual correspondence has degree six. These local tests use the transported germ of $h$. Formula (4) takes the untransported $h$ and its signed sum on all vertices. The local count does not determine that sum.
