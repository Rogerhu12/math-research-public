# The fixed algebraic sources in the degree-34 invariant space detected on prime rays

Take the true six-dimensional $\mu_6$-invariant subspace
$$
 \mathcal H=\operatorname{span}_{\overline{\mathbf Q}}
     \{\sigma^{34}x^{2+3j}:0\le j\le5\}
$$
on $E:y^2=x^3+17$, with $\ell(F)=F(O)$. At an oriented good split prime $p>35$ let $J_p(F)$ denote the unit logarithmic moment of the physical measure for $F$, divided by $\log_p(1+p)$. Write $S$ for the original normalized source.

* If $\ell(F)\ne0$, then $J_p(F)$ is transcendental over $\mathbf Q_p$ for every sufficiently large split study prime.
* If $\ell(F)=0$ and $F\notin\overline{\mathbf Q}S$, there is a fixed prime ray of positive density on which $J_p(F)$ is transcendental over $\mathbf Q_p$. This gives a positive-density set of rational split primes with at least one such orientation. The ray can be chosen from the five specified below.
* The intersection of the algebraic kernels of $J_p$ over every oriented split study prime is zero. The space of fixed algebraic $F$ whose $J_p(F)$ vanish at both orientations of all but finitely many split primes is contained in $\overline{\mathbf Q}S$.

Here the algebraic spaces are evaluated by embeddings into $\mathbf C_p$ extending the indicated CM place; transcendence over $\mathbf Q_p$ in the first two assertions is stronger than transcendence over $\mathbf Q$.

## Frobenius detects a nonzero mass

Let $\pi b=p$ with $v_p(\pi)=1$ and let $T_p$ be the full normalized theta-core operator of R300, §§2–4. In the notation of that calculation $T_p=(b/p)\mathscr M_\pi$ and $T_p S=S$. The unit mass of every $F\in\mathcal H$ is exactly
$$
 m_p(F)=\ell(F)-b^{-1}\ell(T_pF).
$$
This follows by taking the total mass in $T_p\nu=b[b^2]_*\psi_p\nu$, where $\psi_p$ rescales the nonunit part. Fixed algebraic coefficients may be handled by linearity, after scalar multiplication if needed for bounded integrality.

Arithmetic Frobenius $\phi$ of the completed unramified coefficient field satisfies $\phi\Omega=\Omega/b$, hence $\phi\nu_F=[b^{-1}]_*\nu_{\phi F}$ for the original ordinary period. For a lift of $\phi$ to the absolute local Galois group and a positive power fixing the coefficients of $F$, this gives
$$
 \phi^a J_p(F)=J_p(F)-a\frac{\log_p b}{\log_p(1+p)}m_p(F).
$$
The scalar $\log_p b$ is nonzero since the algebraic unit at this place has global norm $p$ and is not a root of unity. If $J_p(F)$ were algebraic over $\mathbf Q_p$, some positive power of the same lift would also fix it. Thus $m_p(F)\ne0$ gives the asserted transcendence.

## Which normalized operators occur

Use $\gamma=(7+\delta)/2$ of norm $13$. On $\mathcal H$ put $B=\mathscr M_\gamma/(-\gamma)$, so $BS=S$ by [R297, §§3–4](../results/R297-jzero-actual-cm13-mass-kernel-cm7-product-and-angular-source.md). For each $k=0,1,2,3,4$ use the prime ideals with a generator $a$ satisfying
$$
                       a\equiv\gamma^k\pmod {68\delta}.
$$
These sets have positive density among prime ideals by the ray class prime theorem; the ring of integers of $K=\mathbf Q(\sqrt{-3})$ has class number one and $\gamma$ is a unit modulo this modulus. Inert rational primes yield degree-two primes in $K$ and contribute density zero in the prime-ideal count. Mapping to rational norms has fibers of size at most two.

By R300 (3), $\pi=a/\varepsilon(a)$, with $\varepsilon(a)\in\mu_6$. The genuine symmetric Heisenberg covariance R300 (15)–(16) includes the central signs and uses modulus $68$. Thus the action implemented by $\mathscr M_\pi$ on the translations is the product of the action implemented by $\mathscr M_\gamma^k$ and rotation by $\varepsilon(a)^{-2}$. The rotation is implemented, up to scalar and choice of inverse for pullback, by the geometric $\mu_6$ rotation. It acts as the identity on $\mathcal H$. On the full degree-34 space the theta-translation representation is irreducible, so two nonzero intertwiners implementing the same action differ only by scalar. In particular $T_p|_{\mathcal H}$ is proportional to $B^k$ on this ray. Both fix $S$, and therefore they are equal there.

More generally $\pi/\bar\pi\bmod 68$ has only finitely many possible values. The same covariance and irreducibility imply only finitely many projective classes of $T_p$ on the full space. The equality $T_pS=S$ selects at most one representative per class, giving a genuinely finite set of matrices. Consequently $\ell(T_pF)$ has bounded archimedean absolute values for fixed $F$, whereas $|b|=\sqrt p$ at either complex embedding. If $\ell(F)\ne0$, $m_p(F)=0$ is impossible for sufficiently large $p$.

Finally R297 (14) and its nonzero minor (15) give
$$
          \bigcap_{k=0}^4\ker(\ell B^k)=\overline{\mathbf Q}S.
$$
The fifth-power row in the observability display of R297 is unnecessary by that minor. For $F$ in the zero-evaluation hyperplane outside this line choose $k$ with $\ell B^kF\ne0$. The corresponding ray has $m_p(F)=-b^{-1}\ell B^kF\ne0$. On the remaining algebraic line, the [actual unit computation at $p=13873$](2026-12-07-one-fixed-division-differential-on-infinitely-many-split-primes-for-the-actual-trace.md) gives $J_p(S)\equiv603\bmod p$, so the joint kernel over *all* primes is zero. For the original $S$ the masses vanish on every ray. Infinitely many nonzero logarithmic moments on this one remaining line are still needed for the stated Selmer criterion.

## The complete finite group and the densities

In fact the normalized operators on $\mathcal H$ constitute exactly the cyclic group generated by $B$, of order nine. Relative to the oriented split primes its nine elements have equal density.

To verify the group, use the ratios $a/\bar a$ of units modulo $68=4\cdot17$. At $4$ the group of units has order $12$ and the subgroup fixed by conjugation is $(\mathbf Z/4)^\times$ of order $2$ (write in the basis $1,\omega$). The ratio image is the norm-one group of order $6$, namely the reduction of $\mu_6$: the norm is onto, as the norm of $1+2\omega$ is $3\bmod4$. At the inert prime $17$ the ratio image of $\mathbf F_{17^2}^\times$ is cyclic of order $18$. Thus all translation actions come from $\mu_6\times C_{18}$. Quotienting by diagonal $\mu_6$ has no projective effect on $\mathcal H$ and gives $C_{18}$, by dividing the second coordinate by the first.

There is one more central sign to check before removing a factor two. The ratio equal to $-1\bmod4$ and $1\bmod17$ acts trivially on the full symmetric Heisenberg generators. On a two-torsion lift $v$ it gives $-v$ modulo $2\Lambda$, and $\mathsf T_{-v}=\mathsf T_v$ since $\mathsf T_v^2=\mathsf T_{2v}=1$ for the even degree $34$. On a seventeen-torsion lift $v$ it changes it by a lattice vector $\lambda$. The central sign for this change is $1$ since $34v\in2\Lambda$, by R300 (15). These two primary sets of generators suffice. Thus the normalized group on $\mathcal H$ factors through $C_9$. The characteristic polynomial in R300 (18) is
$$
     (X^3+\gamma^3)(X^3+\omega^2\gamma^3)
$$
before division by $-\gamma$. It supplies a primitive ninth root as eigenvalue of $B$, so $B$ generates the full quotient. The ratio classes are attained uniformly by ray classes: reduction modulo $68\delta$ maps onto the units modulo $68$, the ratio map is onto its indicated image, and changing a generator by a global unit changes its ratio only diagonally. Fixing $S$ selects a unique representative in each projective class. Products of two normalized representatives fix $S$ and implement the product action, hence give the normalized group law. Chebotarev in the finite ray class field now gives density $1/9$ per class among degree-one prime ideals. Conjugating the prime ideal replaces the class $B^k$ by $B^{-k}$.

For $\ell(F)=0$ put $P_F(k)=\ell B^k F$. Away from finitely many primes, the relative density of oriented split primes where $J_p(F)$ is transcendental over $\mathbf Q_p$ equals
$$
                 \#\{k\in\mathbf Z/9:P_F(k)\ne0\}/9 .
$$
Indeed when the mass is zero, choose $a$ so that $\phi^a$ fixes the coefficients of $F$. Outside the ramified primes of its coefficient field its bounded measure takes values in the completed maximal unramified extension. Its logarithmic integral is fixed by $\phi^a$, hence lies in the unramified degree-$a$ extension of $\mathbf Q_p$ by Witt-vector descent. The nonzero-mass case was proved above.

Choose $\zeta_9^3=\omega$. The only frequencies allowed in $P_F$ are $3,6,2,5,8$; eigenvalue $1$ has only $S$ and $\ell S=0$. All five other eigenlines have nonzero evaluation by R297 (14). Consequently
$$
 P_F(k)=A_{k\bmod3}+\zeta_9^{2k}D_{k\bmod3},
     \qquad A_0+A_1+A_2=0.
$$
If some $A_r\ne0$, at least two of them are nonzero and each such residue group contains at least two nonzero values. If every $A_r=0$, every nonzero $D_r$ gives an entire group of three. Thus $F\notin\overline{\mathbf Q}S$ gives at least $1/3$ of all oriented split primes when $\ell(F)=0$. A support of size three is precisely one full group, and cannot be $0\bmod3$ since $P_F(0)=0$. Its union with its negatives then has size six. Every other support has size at least four. After allowing either orientation of a rational split prime, the relative density is therefore at least $4/9$. The original line has $P_S(k)=0$ at all nine classes.
