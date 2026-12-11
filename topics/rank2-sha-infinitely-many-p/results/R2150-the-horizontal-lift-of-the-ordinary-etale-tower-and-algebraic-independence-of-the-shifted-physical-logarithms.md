# R2150 — The horizontal lift of the ordinary étale tower and algebraic independence of the shifted physical logarithms

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-horizontal-lift-of-the-ordinary-etale-tower-and-algebraic-independence-of-the-shifted-physical-logarithms.md)。以下保留全部证明正文。

# The horizontal lift of the ordinary étale tower and algebraic independence of the shifted physical logarithms

Let $E:y^2=x^3+1$, let $D=d/dz$ be the invariant derivative for the Néron differential $\omega$, and let $C=s_{225}=\sigma^d R_C$, $d=90$, be the fixed section. Use a sufficiently large prime of the strong ordinary split ray. Write $p=\pi u$, $u=\bar\pi$, $F=[\pi]$, $V=[u]$, $q=\pi/u$. The unit $e$ normalizes the opposite-ray trace. Use the actual unit restriction $\nu$ of the measure of $C$, of mass zero, and its Igusa period $\Omega$, with arithmetic Frobenius $\phi\Omega=\alpha^{-1}\Omega$ for the unit root $\alpha$. Write $\log=\log_p$ with $\log p=0$. The given frames and CM maps are defined over $\mathbf Q_p$ on this ray. The actual positive moments and the distinguished value are
$$
 \int x^n d\nu=(1-eq^n)\Omega^n u_n(C),\qquad
 H(j)=\int_{\mathbf Z_p^\times}\log(x-j)d\nu(x),\qquad
 H(0)=\log(1+p)A_p/(p-1).
$$
Initially $j\in p\mathbf Z_p$. We will also use the same integral at all algebraic arguments outside the compact support. Nonvanishing at zero is the [usual-primary finiteness criterion](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md).

On the universal vector extension $E^\sharp$ use its fiber coordinate $v$ and invariant differential $\eta=dv+x\omega$. Set $h=d\cdot v+D\log R_C$ and $g=-d x+D^2\log R_C$. Along $\eta=0$ one has $dh=g\omega$. We use the functions $\mathcal J$, $\mathcal L=\partial_h\mathcal J$, the integral centered polynomials $B_n$, and the trace relation of [the equation on the universal extension](../notes/2026-12-11-the-original-ordinary-logarithm-from-one-algebraic-differential-equation-on-the-universal-vector-extension.md). Its [characteristic-$p$ spectral cover](../notes/2026-12-11-the-characteristic-p-curvature-and-the-exact-etale-spectral-cover-of-the-ordinary-theta-differential-equation.md) is the isogeny $V$.

## A horizontal lift on the entire inverse tower

Write $\mathcal O=\mathcal O_{\mathbf C_p}$. Given $\underline X=(X_s)_{s\ge0}$ with $VX_{s+1}=X_s$, choose any integral lift $\widehat X_s$ of each $X_s$ in the smooth integral vector extension. Such lifts exist because the pullback is an additive torsor on an affine spectrum. For the induced algebraic homomorphisms marked by $\sharp$, define
$$
 \mathfrak s(\underline X)=\lim_s(V^\sharp)^s\widehat X_s
                              \quad\text{in }E^\sharp(\mathcal O).       \tag{1}
$$
The terms lie in one vector torsor above $X_0$. The CM lift $[a]^\sharp$ acts by $\bar a$ on the vector fiber and pulls $\eta$ back to $\bar a\eta$. Indeed in the presentation $v=\zeta(z)+c$ it sends $(z,c)$ to $(az,\bar a c)$; equivalently the fiber character comes from $H^1(E,\mathcal O_E)$ and the order-three rotation separates the two cotangent lines. The homomorphisms extend over the good integral model. Successive terms differ by $\pi^s\mathcal O$, and a change of integral lift at stage $s$ gives the same bound. Completeness gives the limit and independence from the lifts. Adding the lifts before taking the limit proves that $\mathfrak s$ is a homomorphism.

On each choice of compatible residue disks this is locally analytic and horizontal. The étale maps $V$ have integral local inverse maps on the chosen disks. Local lifts may be pulled back from a finite affine-open cover of the elliptic model equipped with integral sections of the vector torsor. These give uniform convergence of (1) on compact subdisks, with successive differences bounded by $|\pi|^s$. The pullbacks of $\eta$ before applying $(V^\sharp)^s$ are bounded uniformly on smaller disks: formal inverse maps have integral Taylor coefficients, and each chosen section and its differential are regular on the corresponding model open. After applying $(V^\sharp)^s$ the resulting forms are multiplied by $\pi^s$. Differentiating on a smaller subdisk proves $\mathfrak s^*\eta=0$. Formula (1) applies also over the zero divisor of $C$.

Over $O$ use the [opposite-ray Fourier labels](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) $T_{s,j}$, $j\bmod p^s$, with $VT_{s+1,j}=T_{s,j}$ and $F^sT_{s,j}=Q_{s,j}$. The period homomorphism is
$$
                  \mathfrak s((T_{s,j})_s)=-j/(d\Omega),
                        \qquad j\in\mathbf Z_p,                         \tag{2}
$$
in the vector fiber over zero. In fact, let $\widetilde T_s,\widetilde Q$ be the unique torsion lifts of $T_{s,j},Q_{s,j}$. For $j\bmod p^s\ne0$ the cylinder has unit mass in the normalization of the exact translated germ of the universal-extension equation. The mean of $x/\Omega$ on its probability-normalized integral cylinder is $q^s h(\widetilde Q)$, hence differs from $j/\Omega$ by $p^s\mathcal O$. This holds also for nonprimitive nonzero labels. The reduction of $Q_{s,j}$ is outside the old zero divisor. Consequently $h((F^\sharp)^s\widehat T_s)$ is integral. Writing $b_s=\widehat T_s-\widetilde T_s$ in the vector fiber gives
$$
 d\pi^s b_s=q^s\{h((F^\sharp)^s\widehat T_s)-h(\widetilde Q)\}
                                   \longrightarrow-j/\Omega.
$$
Since $(V^\sharp)^s\widetilde T_s=0$, this proves (2). The zero label follows from the homomorphism law. Above any point the images of all its towers form exactly a coset of $(d\Omega)^{-1}\mathbf Z_p$. A point of old prime-to-$p$ order has a unique tower of that order. Its image is the torsion lift, since these lifts are integral (divide their additive defect by the prime-to-$p$ order).

## The spectral fiber and its actual measure

Suppose $\bar Y$ is outside $D_C=\operatorname{div}_0 C$ on the special fiber. For $V^sX_s=Y$ put
$$
 a_s(X_s)=C(\pi^s z_{X_s})/C(u^s z_{X_s}),\qquad
 \delta_s=u^{-s}D_{X_s},\qquad \rho_s=-\delta_s\log a_s .
$$
These are rational equal-degree theta quotients in the rigidified comparison. Each $a_s$ is a model unit here. Indeed $D_C$ is supported on six old CM kernels of orders supported at $2,3,5,7$. Both $F,V$ permute their geometric points, and $F$ is radicial on the special fiber. If $\overline{F^sX_s}$ were in $D_C$, then $\bar Y$ would be there. Thus both sections are model units at the indicated points. The rigidified isomorphism between the equal-degree pullbacks of the old line extends integrally: on the smooth proper model a generic isomorphism can have only a multiple of the irreducible special fiber as vertical discrepancy, and the common rigidification at the identity fixes its scalar to be an integral unit. The holomorphic frames in the ratio have the same rigidification there. In particular $\rho_s$ is integral.

Writing $a=a_1$, factor $a_{s+1}(X_{s+1})=a_s(X_s)a(F^sX_{s+1})$. The chain rule yields
$$
 \rho_{s+1}-\rho_s=-q^s(u^{-1}D\log a)(F^sX_{s+1}),\qquad
 \delta_s\rho_s=g(Y)-q^{2s}g(F^sX_s).                                  \tag{3}
$$
The limit is $\rho_\infty=h(\mathfrak s(\underline X))$. Indeed
$$
 q^s h((F^\sharp)^s\widehat X_s)-h((V^\sharp)^s\widehat X_s)
                                      =\delta_s\log a_s .
$$
This follows from $h=D\log C+d\cdot c$ in the $(z,c)$ presentation. The first term tends to zero by integrality. Thus the spectral image is one full coset of $\Omega^{-1}\mathbf Z_p$, with a unique branch at each label.

There is a bounded integral measure $\mathfrak m_Y$ of mass one on the tower fiber, specified by the cylinder weights $e^s a_s(X_s)$. They are compatible by $e\operatorname{Tr}_V a=1$, since $F^s$ permutes the appropriate $V$-fibers. Each cylinder has unit weight; the measure can be signed. For $|h|_p>1$ the original solutions satisfy
$$
 \mathcal L(Y,h)=\int (h-\rho_\infty)^{-1}d\mathfrak m_Y,\qquad
 \mathcal J(Y,h)=\int\log(h-\rho_\infty)d\mathfrak m_Y .                \tag{4}
$$
Iterating the trace relation gives terminal fiber coordinate $(h-\rho_s)/q^s$. The accumulated $s\log q$ cancels by mass one. The remaining terms in the terminal expansion for $\mathcal J$ have coefficients $B_n(F^s X_s)/n$ for $n\ge2$, with $B_n$ integral by their recursion on the good open, and tend uniformly to zero as the terminal coordinate goes to infinity. The bounded measure preserves this estimate. This proves the second identity, and differentiation gives the first. Away from the compact spectral coset these integrals give the continued rigid Cauchy transform and the continued logarithm with its constants. On affinoids separated from the coset, a fine cylinder partition decomposes the latter as finite Coleman logarithms plus a uniformly convergent rigid remainder, as in [the Cauchy continuation](../notes/2026-12-11-the-original-ordinary-logarithm-as-a-connection-constant-of-one-fixed-series-and-its-transcendental-boundary.md).

At nonanomalous $p$, $V$ is bijective on $E(\mathbf Q_p)$ since it acts invertibly on the formal group and $FV=[p]$ acts invertibly on the prime-to-$p$ reduction. There is consequently a single locally analytic homomorphic lift $\mathfrak s_p:E(\mathbf Q_p)\to E^\sharp(\mathbf Q_p)$. Its logarithm lies in $\ker\eta$ by horizontality on the identity disk and the homomorphism law. For every globally algebraic nontorsion $Y$ in this rational local group, the point $\mathfrak s_p(Y)$ is not globally algebraic. Otherwise its nonzero group logarithm lies in the horizontal algebraic line. The [analytic subgroup theorem](https://arxiv.org/abs/1502.00768) gives an algebraic subgroup in that direction containing a nonzero multiple of this point. Its identity component would project onto $E$ and split the universal extension after an isogeny. Pullback on $H^1(E,\mathcal O_E)$ under an isogeny is injective in characteristic zero, contradicting nonsplitting. Compare [the fixed algebraic differential criterion](../notes/2026-12-11-horizontal-rigidity-of-algebraic-differential-readings-and-the-independent-logarithms-in-the-actual-ordinary-shell.md).

For every globally algebraic lift $\widehat Y\in E^\sharp(\mathbf Q_p)$ of such a $Y$, write $b=d\cdot(\widehat Y-\mathfrak s_p(Y))\in\mathbf Q_p^\times$. Nonanomaly gives $\bar\alpha\ne1$, so $\bar\Omega\notin\mathbf F_p$. It follows that
$$
             |b+j/\Omega|_p=\max(|b|_p,|j|_p)
                                 \qquad(j\in\mathbf Z_p).               \tag{5}
$$
Cancellation at equal norms after scaling by a rational uniformizer would give $\bar\Omega\in\mathbf F_p$. Thus every such lift at a good base point avoids the full support in (4), simultaneously at all the rational base points.

## All locally algebraic shifts of the original readout

For any finite list of nonzero $j_i\in\overline{\mathbf Q}_p\setminus\mathbf Z_p^\times$ with pairwise distinct sixth powers, the actual values $H(j_i)$ are algebraically independent over $\overline{\mathbf Q}_p\subset\mathbf C_p$. For $\epsilon\in\mu_6$ one has $H(\epsilon j)=H(j)$, and these identifications give all polynomial relations. In particular $0$ is the unique algebraic argument outside the support at which the value is algebraic over $\mathbf Q_p$. The integral exists at all these arguments because their distance to the compact support is positive. Sixth-root invariance of $C$ gives $[\epsilon]_*\nu=\nu$ by its Amice transform, proving the stated identifications.

Put $Y_i(t)=H(j_i t)$. These are analytic germs at $t=1$, since the difference from each $\log(x-j_i)$ expands uniformly on a small disk. For $j_i\in p\mathbf Z_p$ they are also analytic on a disk about zero of radius greater than one. Put $\lambda_i=[1/j_i]_*\nu$ and
$$
 U=\mathbf P^{1,\mathrm{an}}_{\mathbf C_p}\setminus
               \bigcup_i j_i^{-1}\mathbf Z_p^\times,\qquad
                       dY_i=\int\frac{dt}{t-y}\,d\lambda_i(y).          \tag{6}
$$
The differentials are rigid analytic on $U$ by uniform geometric expansion on separated affinoids, including at infinity by mass zero. Removing only compact sets of classical endpoints from the Berkovich tree preserves connectedness. The field $K_U$ of global meromorphic functions on $U$ therefore embeds in the meromorphic germs at $1$. Both have constants $\mathbf C_p$, so the germs of the $Y_i$ generate a no-new-constants extension of $K_U$ by primitives.

Suppose $f\in K_U$ satisfies $df=\sum_i c_i dY_i$, $c_i\in\mathbf C_p$. Then $f$ is holomorphic on $U$ since a pole gives a pole of its derivative. Fix a finite local extension $L$ containing all $j_i$. For every $L$-ball of radius $r\in |L^\times|_p$ centered at $y_0\in L$ take the annulus up to the next larger radius in $|L^\times|_p$. It lies in $U$ because all supports lie in $L$. On it the residue of $df$ is zero. The residue on the other side is $\sum_i c_i\lambda_i(\{|y-y_0|_p\le r\})$: expand the enclosed Cauchy kernels on the outer annulus, the others with their inner geometric expansion, and integrate coefficientwise on a closed subannulus. Thus the combined measure vanishes on every such ball, and these determine it on its compact support. Its moments at $n=6m$, $1\le m\le r_0$ for $r_0$ markers, yield
$$
           \Omega^{6m}(1-eq^{6m})u_{6m}(C)
                                \sum_i c_i(j_i^{-6})^m=0 .
$$
Every $u_{6m}(C)$ is nonzero by [the exact result at the fixed ordinary prime 19](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md). The remaining scalar factors are nonzero, and the Vandermonde matrix is invertible. Thus all $c_i$ vanish. By the [Kolchin–Ostrowski primitive criterion](https://arxiv.org/abs/0811.3004) the functions $Y_i$ are algebraically independent over $K_U$. Equivalently their unipotent Picard–Vessiot group is the full additive group $\mathbf G_a^{r_0}$, since any proper algebraic subgroup lies in a constant linear hyperplane in characteristic zero, forcing a linear combination of the primitives into the base field.

The actual measure satisfies $\phi\nu=[\alpha^{-1}]_*\nu$ by the positive moment formula and polynomial density. For an extension of $\phi$ to $\mathbf C_p$ the log is equivariant and mass zero therefore gives
$$
                            \phi H(j)=H(\alpha\phi j).                   \tag{7}
$$
If a polynomial over $\overline{\mathbf Q}_p$ vanished on the actual values, choose $\phi^N$ fixing its finitely many coefficients and all $j_i$ by taking a finite normal coefficient field. The same polynomial then vanishes on $Y_i(t)$ at all $t=\alpha^{Nk}$. These points remain off the supports; a subsequence with $k=(p-1)p^l$ converges to $1$, and the points are distinct since $\alpha$ has complex absolute value $\sqrt p$. The analytic identity theorem forces a polynomial relation of germs at $1$, which was excluded. At zero (7) gives $H(0)\in\mathbf Q_p$ since it belongs to the completed maximal unramified field. One representative from each sixth-root orbit of $p\mathbf Z_p\setminus\{0\}$ gives algebraic independence of continuum cardinality. For any such $j$ the complete forward Frobenius orbit of $H(j)$ is itself algebraically independent, since $(\alpha^k j)^6$ are distinct.

## Exact infinite recovery at one small shift

Set $\beta=\alpha^6$ and $P_N(X)=\prod_{k=1}^N(X-\beta^k)/(1-\beta^k)$. At $0\ne j\in p\mathbf Z_p$, write $M_{-n}=\int x^{-n}d\nu(x)$. Sixth-root invariance and (7) give
$$
 H(j)=H(0)-\sum_{m\ge1}j^{6m}M_{-6m}/(6m),\qquad
                       \phi M_{-6m}=\beta^m M_{-6m}.
$$
The $N$ nonconstant initial terms are killed and the constant multiplier is one. At $m>N$ the multiplier equals
$$
 P_N(\beta^m)=(-1)^N\beta^{N(N+1)/2}{m-1\brack N}_{\!\beta},
 \qquad {m-1\brack N}_{\!T}=\prod_{k=1}^{N}
                              \frac{1-T^{m-k}}{1-T^k}\in\mathbf Z[T]
$$
by the Gaussian binomial recurrence. Consequently
$$
 \left|P_N(\phi)H(j)-H(0)\right|_p
                   \le\sup_{m>N}|j|_p^{6m}/|6m|_p \longrightarrow0.    \tag{8}
$$
If $D_0=\operatorname{ord}(\bar\beta)$, $L_0=\lfloor N/D_0\rfloor$, the valuation of the denominator product is $L_0v_p(1-\beta^{D_0})+v_p(L_0!)$ by lifting the exponent. This is the exact denominator exponent of the leading coefficient of $P_N$; the operator itself is integral through $N<D_0$. Every finite approximant in (8) is transcendental over $\overline{\mathbf Q}_p$ by independence of its Frobenius terms.

No bounded measure of mass one on $G=\overline{\langle\alpha\rangle}\subset\mathbf Z_p^\times$ can supply the same projector on the family. If $\int_G H(tj)d\lambda(t)=H(0)$ for all $j\in p\mathbf Z_p$, comparison of Taylor coefficients forces $M_{-n}\int_G t^n d\lambda(t)=0$ for all $n>0$. For $n=(p-1)p^s$, the first factor is nonzero for all large $s$: the analytic function $a\mapsto\int (x^{p-1})^{-a}d\nu$ on $\mathbf Z_p$ is nonzero at $a=-1$ by the positive sixfold moment, hence cannot have zeros $p^s$ accumulating at zero. The other factor tends to one by uniform convergence on $G$, a contradiction.

## Several actual readings on rational horizontal fibers

For each of finitely many triples take $Y_i\in E(\mathbf Q_p)$ reducing outside $D_C$ at a nonanomalous prime, $h_{0,i}=h(\mathfrak s_p(Y_i))$, $b_i\in\mathbf Q_p^\times$ and $0\ne j_i\in\mathbf Z_p$ with $|j_i|_p<|b_i|_p$. Suppose the $b_i/j_i$ are pairwise distinct. At $h_i=h_{0,i}+b_i+j_i/\Omega$ all $2r_0$ actual values
$$
                         \mathcal J(Y_i,h_i),\qquad
                         \mathcal L(Y_i,h_i)
$$
are jointly algebraically independent over $\overline{\mathbf Q}_p$. This includes the nonzero gaps of globally algebraic lifts in (5). For any finite list of such gaps one can choose $j_i$ so the valuations of $b_i/j_i$ are pairwise distinct.

Insert $t$ into each shift $j_i t/\Omega$ and write $J_i(t),L_i(t)$ for the integrals (4). By (5) their Taylor radii at zero exceed one. The differential $dJ_i=(j_i/\Omega)L_i(t)dt$ is the Cauchy transform of a measure whose compact support in the $t$-plane is
$$
                            S_i=-\Omega b_i/j_i+j_i^{-1}\mathbf Z_p .
$$
The tower cylinders go bijectively to the small residue balls there by (2); all have unit mass. If two supports met, $\Omega(b_i/j_i-b_k/j_k)$ would be rational over $\mathbf Q_p$ in the sense of belonging to $\mathbf Q_p$ itself. This is impossible since $\Omega\notin\mathbf Q_p$. Around small balls of one support, separated from all others by positive distance, the Cauchy residues are therefore nonzero and occur only for that index. On the common complement this proves the independence of all the $J_i$ over its meromorphic function field by the same primitive criterion. That field already contains the $L_i$; a possible pole at infinity is allowed.

For the remaining independence, let $K_i$ be the meromorphic field on the complement of the other $S_k$ alone. It contains all $L_k$ for $k\ne i$. If $L_i$ were algebraic over $K_i$, its finite differential field extension would yield a nonzero homogeneous linear differential equation over $K_i$. Its germ identity extends to the connected common complement. Choose a point of $S_i$ where the normalized coefficients of this equation are regular: their poles are locally finite, and $S_i$ is infinite and compact inside the domain of $K_i$. A sufficiently small disk about this point admits an invertible analytic fundamental matrix for the companion system by ordinary Taylor recursion, which bounds the coefficients by $C^n/|n!|_p$ for a fixed $C$ after shrinking. On the connected disk minus its classical removed points, the inverse matrix times the jet of $L_i$ has derivative zero, so is constant by the analytic identity theorem. This would extend $L_i$ across the disk, contradicting the nonzero residues of $L_i(t)dt$ on arbitrarily small annuli. It follows that $L_i$ is transcendental over $K_i$. A minimal polynomial dependence over $\mathbf C_p$ among the $L_i$ would contradict this for an index occurring in that dependence. Together with independence of the primitives, this proves joint functional independence.

The homomorphism (1), the rational splitting and the pushed-forward measures (4) are Galois equivariant by their constructions. Hence Frobenius on either value at $t=1$ replaces $j_i$ with $\alpha j_i$ simultaneously. The orbit argument of (7) proves independence of the actual values. The rationally centered readings at $j_i=0$ are Frobenius invariant. They also admit reconstruction from each nonzero-shift orbit in its own fiber: use $P_N$ with $\beta=\alpha$ to kill the Taylor degrees $1,\ldots,N$. The higher multipliers are integral Gaussian binomials and convergence follows from the Taylor radius exceeding one.

## Fixed markers as the prime varies

Fix a real quadratic field $\mathbf Q(\sqrt m)$ disjoint from the finite normal splitting field specifying the strong ray and its frames, for positive squarefree $m>1$. The primes splitting completely in that field of frames and inert in the quadratic field have positive density by Chebotarev. For every one of these good primes the same infinite family
$$
                               j_n=n+\sqrt m,\qquad n=1,2,\ldots
$$
consists of off-support units: each reduces outside $\mathbf F_p$. Their sixth powers are pairwise distinct by the positive real embedding. Thus all their genuine logarithms are algebraically independent over the respective $\overline{\mathbf Q}_p$ on this one set of primes.

There is also a group-theoretic choice of varying local arguments attached to fixed rational points. At a nonanomalous prime use $j_p(P)=\ell(P)/\Omega$ where $\ell=\log_E$ in the Néron frame and $P\in E(\mathbf Q_p)$ is a nontorsion algebraic point. One can transport points from a fixed twist using a fixed splitting field included on the ray and assume the local target is $E(\mathbf Q_p)$. Its reduction order is prime to $p$, so $0\ne\ell(P)\in p\mathbf Z_p$. Frobenius sends $j_p(P)$ to $\alpha j_p(P)$; equation (7) gives $H(\alpha^2j_p(P))$, also the reading at the CM multiple $[\alpha^2]P$. For fixed $P_i$ with all $P_i-[\epsilon]P_k$ nontorsion for $i\ne k$, $\epsilon\in\mu_6$, the numbers $j_p(P_i)^6$ are distinct, since the local logarithm has torsion kernel. The proof of (6)–(7) works here as well: all supports lie on the one scaled copy $\Omega\mathbf Q_p$, with discrete distances and the same ball residue proof, and Frobenius on all germs scales $t$ by $\alpha^2$. Thus the readings are again algebraically independent. All $P_i=n_iP$ for distinct positive integers are permitted. One has $H(j_p(P))\equiv H(0)\bmod p^6$; (8) applies with $\beta=\alpha^{12}$ because the Taylor input itself has Frobenius weight $\alpha$. If $H(0)=0$, the valuations on $[p^k]P$ grow eventually with slope the smallest positive $n$ for which $M_{-n}\ne0$, by the first nonzero Taylor term. This slope is at most $p-7$ for all sufficiently large primes, since $M_{-(p-7)}\equiv\int x^6 d\nu\bmod p$ is a unit there. If $H(0)\ne0$, the valuations instead eventually equal $v_p(H(0))$.

Finally let $a=2+3\omega_K$ for a primitive cube root of unity $\omega_K$. The measure $\nu^*=[a]_*\nu-[\bar a]_*\nu$ is a difference of genuine rescaled measures. It has the same Frobenius covariance, zero total mass and nonzero positive sixfold moments, because $a/\bar a$ has nontrivial fractional ideal at norm seven. Thus its shifted values at all the distinct nonzero off-support algebraic markers satisfy the same independence proof. Its readout is exactly $H(j/a)-H(j/\bar a)$; its constant is zero. This exhibits the cancellation that the independence results allow. Nonvanishing of the undifferenced native readout for infinitely many primes remains open.
