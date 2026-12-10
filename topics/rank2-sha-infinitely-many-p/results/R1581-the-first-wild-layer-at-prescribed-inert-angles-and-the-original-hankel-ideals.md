# R1581 — The first wild layer at prescribed inert angles and the original Hankel ideals

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-first-wild-layer-at-a-prescribed-inert-tame-angle-and-the-original-hankel-ideal.md)。以下保留全部证明正文。

# The first wild layer at a prescribed inert tame angle and the original Hankel ideal

Let $K=\mathbf Q(\sqrt{-3})$ and let $\psi$ be the CM character of either $E_{225}$ or its actual scalar-five reference $E_{5625}$. Write $q$ for a sufficiently large good inert prime, $r=q+1$, and $\gamma$ for a generator of the principal norm-one units in $\mathcal O_{K,q}$. Let $\theta_i$ be the tame anticyclotomic character given by exponent $i$ on the norm-one residue group, with the common reciprocity orientation, where $6\mid i$. Put $b=(r,i)$ and let $\xi$ be any character of exact order $q$ on the principal anticyclotomic group. Then there is an absolute $\epsilon>0$ such that
$$
 b\le q^\epsilon\quad\Longrightarrow\quad L(1,\psi\theta_i\xi)\ne0.       \tag{1}
$$
Both original curves satisfy (1) at the **same specified** $i,\xi$. The conductor at $q$ is $q^2$. In the Hankel application the angular index can therefore be chosen in advance using a low characteristic-zero coefficient of the physical reference. This is different from moving to a central value at a freely chosen angle.

Use the true positive sections $U,V$ of the two curves in their common rigidified line. A common nonzero dilation by two and the fixed scalar of the old numerator leave the ratio unchanged up to a fixed unit outside the old set. Write $R_j=h_j(U)/h_j(V)$ with $h_j$ the additive derivatives, and $J_m(L)$ for the numerator ideal of all nonzero tail minors with entries $R_{L(x+y)}/(x+y)^2$, $x+y\ge2m$, $90\mid L$. Keep the [fixed positive-weight witnesses](../notes/2026-12-10-a-fixed-prime-support-and-an-all-size-quadratic-bound-for-the-numerator-ideals-of-the-original-hankel-matrices.md) with $c_0=90\cdot89^{t_0}$. All positive weights divisible by $c_0$ have nonzero reference. If $0<i<q$, $(c_0L,r)\mid i$ and $b\le q^\epsilon$, then at every marked coefficient place over $q$ we have
$$
 \begin{aligned}
 h_i(U)\in\mathcal O^\times &\ \Longrightarrow\quad v_{\mathfrak q}J_m(L)=0\quad(m\ge1),\\
 h_i(V)\in\mathcal O^\times &\ \Longrightarrow\quad
 \limsup_{m\to\infty}v_{\mathfrak q}J_m(L)/m^2\le 1+v_q L .
 \end{aligned}                                                       \tag{2}
$$
The second implication needs only the analyticity condition in (7) below. The bound is for the same full-grid ideal and every matrix size. It does not require that the physical ratio at this angle have a nonzero value at its center. For example, take $i=c_0(L,r)$ when it meets the smallness condition. After all such usable indices are considered, the good places in this range still requiring a larger bound must divide **both** derivative numerators at every such index.

## A primitive tame orbit with its first wild conductor

Let $D=r/b$. Class number one describes the ring class group at $q^2$ by the norm-one quotient on generators, subject to the global units. Our characters kill these units, since their tame exponents are divisible by six. At $2,5$ the twist is unramified and trivial on local norm-one units under Hilbert 90. At $3$ the extra uniformizer $\delta$ contributes the tame class $\delta/\bar\delta=-1$ at $q$, killed by $\theta_i$. At good split primes away from $q$ keep the actual twisted Euler factors. At the study place the positive scalar Weil model has the distinguished norm orbit with nontrivial stabilizer character on $T_1/T_2$ and its full tame projector; the tame character does not alter that stabilizer. In particular the sign is positive. Equivalently the relative local sign for an unramified quadratic CM place is the conductor parity times the anticyclotomic character on the trace-zero direction, and that tame sign is one here. Both bottom signs are positive. These are the local parameters of [the exact wild vector, (4)–(7)](../notes/2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md). The norm of that vector is unchanged by inserting the tame phase. The two half integrals in the weight-two Fricke formula therefore give the common exponential $\exp(-c_\psi N\mathfrak a/q^2)$, with $c_\psi=2\pi/\sqrt{|D_K|N\mathfrak f_\psi}$, and overall factor two.

We prove (1) on each Galois orbit over the fixed coefficient field of $\psi$. Vanishing of the primitive Hecke value is Galois invariant there by algebraicity of the critical value divided by its CM period, as in [Jia, §§2–3](https://arxiv.org/pdf/2412.05867). The field of values of these type-one primitive principal ideal characters is contained in $K$: on a generator the finite multiplier is a sixth root of unity. One can equally enlarge to a fixed number field. Its intersection with the varying abelian cyclotomic fields is contained in $\mathbf Q(\mu_B)$ with $B$ fixed, by Kronecker–Weber on its maximal abelian subextension. For $q\nmid B$, the wild order-$q$ character ranges independently over its full primitive orbit. On the tame side it suffices to fix one admissible residue $j_0$ modulo $c=(B,D)$ and average all $\theta_i^j$ with $(j,D)=1$ and $j\equiv j_0\bmod c$. Indeed automorphisms congruent to $1$ modulo $B$ lift independently at the two orders and fix the intersection. This set includes the specified character when $j_0=1$. Averaging in smaller classes than the actual field stabilizer is allowed.

Use the truncated ideal Möbius mollifier of [the split tame calculation](../notes/2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md), at $P=\log q$, $a=1/16$, $X=q^a$, $y=P^3$. It uses precisely the squarefree product of prime ideals of norm at most $y$ away from the actual bad set and $q$, with $N\mathfrak d\le X$. Regroup by $\mathfrak b=\mathfrak d\mathfrak a=(k)\alpha$, $\alpha$ primitive. The scalar character on $(k)$ is $\chi_K(k)k$ for all original twists. In the finite orthogonality take Möbius divisors $d\mid D$ to enforce $(j,D)=1$; those with $(d,c)>1$ give zero. For each of the others the condition on $j$ is one progression modulo $cd$, and its normalized contribution has coefficient
$$
       {\varphi(c)\over c}\,{D\over\varphi(D)}\,{\mu(d)\over d}.
                                                                    \tag{3}
$$
The associated test on projective directions is supported on at most $cbd$ directions, with a character phase of absolute value one. On rational directions that phase is one. The wild test multiplies it by $q/(q-1)$ times the identity-principal test at modulus $Q'=q^2$, minus $1/(q-1)$ times the unrestricted principal test at $Q'=q$. Both geometric sums still have the same Fricke weight of conductor $q^2$. For any particular primitive-direction coset the dyadic count in $T\le N\alpha<2T$ is
$$
           O\big(\min(T,\ cbd(1+T/Q'))\big).                         \tag{4}
$$
This follows from the full lattice count and the nonzero determinant between distinct primitive directions on the same modular line. A phase in (3) changes neither bound, also on a translated coset when a smooth ideal is split off.

Take $\epsilon=10^{-6}$ and first consider $d\le q^{4\epsilon}$ in the $Q'=q^2$ term. Uniformly its regrouped half-sum equals the same rational main term
$$
 C_{y,q}=L(1,\chi_K)\prod_{\ell\in S_{y,q}}(1-\chi_K(\ell)/\ell)
         \gg 1/\log y                                                \tag{5}
$$
up to $O(P^{-c_1}(\log P)^{C_1})$ for an absolute $c_1>0$ and fixed $C_1$. Here $S_{y,q}$ is the old rational support, $q$, and the rational primes below the mollifier, counted once. We detail the uniformity. In norm at most $X$ replacing the exponential by one costs $O(X^{3/2+o(1)}/q^2)$. Möbius leaves just the $y$-rough ideals; for each primitive part the residual rational harmonic sum is $O((\log y)^C)$, and its scalar-only tail is $O(X^{-1/(2\log y)}(\log y)^C)$ by the divisor inclusion-exclusion and Abel bound of the split calculation. In any one translated coset, use the rough-product estimate (4) of that proof with directional bound $q^{6\epsilon}$ and size ceiling $q^{18\epsilon}$. Products there of size at most $q^{1/2}$ are unique on each prescribed line, also for $Q'=q^2$. Thus for $z=y$ or $z=b_0P^2$ the weighted nonidentity rough part through this ceiling is at most $\exp(D_z)-1$ with $D_z\ll P z^{-1/2+96\epsilon}/\log z$. In particular $D_y=O(P^{-c_1})$. Beyond this ceiling through $X$, (4) contributes $O(q^{-3\epsilon+o(1)})$ after weighting by the ordinary divisor bound and $1/\sqrt{N\alpha}$. The phase in (3) is evaluated on the original ideal and can be dropped in the bounds for nonunit primitive parts.

Above $X$ use the cutoff $M_0=q^2X(\log q)^2$ from the exponential, at a superpolynomially small error. For primitive norm above $q^{a/2}$ the dyadic upper bound is $q^{o(1)}q^{6\epsilon}(q^{-a/4}+\sqrt{M_0}/q^2)$. For smaller norm retain the integer bound $k>\sqrt{X/N\alpha}\ge q^{a/4}$. Each divisor prime in $\mathfrak d$ already dividing $\alpha$ is assigned to $\mathfrak d_1$; the others impose divisibility of $k$ by the squarefree product $k_0$ of their underlying rational primes. Their number for fixed $k_0$ is at most $3^{\omega(k_0)}$. The ratio phase is independent of $k$. Abel summation against the actual monotone exponential bounds the scalar tail by $O(\min(1/k_0,1/\sqrt{X/N\alpha}))$. Summing $3^{\omega(k_0)}k_0^{-1+1/\log y}$ costs $(\log y)^C$. After extracting $q^{-a/(4\log y)}$, split the remaining primitive part at $z=b_0P^2$. The smooth Euler product has log $O_K(\sqrt z/\log z)$, the residual rough product has log $O(D_z)=o(P/\log P)$. With $b_0>0$ fixed sufficiently small the tail is $O(\exp(-cP/\log P))$. These bounds prove the asserted power-log error. The absolute sum of (3) is $O((\log\log(3D))^2)$, so all small-divisor errors remain $o(C_{y,q})$.

For the remaining terms one simpler estimate suffices. Up to $M_0$ all regrouped coefficients in absolute value are bounded by $(N\mathfrak b)^{-1/2}q^{o(1)}$, using the divisor function; summing rational $k$ costs $q^{o(1)}$. Splitting (4) at $T=cbd$ gives an absolute half-sum
$$
      \ll q^{o(1)}\big(1+\sqrt{cbd}+cbd\sqrt{M_0}/Q'\big).
                                                                    \tag{6}
$$
This holds for the entire range, including the scalar ideal. For $Q'=q^2$, multiply by (3): when $d>q^{4\epsilon}$ the middle term costs at most $q^{-3\epsilon/2+o(1)}$ even after summing the $D^{o(1)}$ divisors. The last term is $O(q^{-1+a/2+\epsilon+o(1)})$ after summation. For $Q'=q$ multiply (6) by (3) and $1/(q-1)$; now all $d$ together cost $O(q^{-1+a/2+\epsilon+o(1)})$. The signed sum of (3) over all $d$ is one by its definition. The absolute tail of these coefficients beyond $q^{4\epsilon}$ is $q^{-4\epsilon+o(1)}$. Thus the actual average over the specified primitive orbits, with the full dual, equals $2C_{y,q}(1+o(1))$. It proves (1) for every member by the fixed-field algebraicity just used. The constants can accommodate both curves and either common inverse character orientation.
## The full nontrivial angular module on the original formal line

Use the integral norm-one action $\rho$ on the rigidified degree-360 line and the Teich-linear parameter $w$, with $s=w^r$, of [the integral angular quotients, (1)–(3)](../notes/2026-12-08-the-integral-angular-quotients-of-the-original-theta-sections-on-the-supersingular-formal-group.md). Let $e_*$ be the tame-invariant unit frame with value one. Set $e_i=w^i e_*$, $0\le i<r$, and form the actual projector $\Pi_i=r^{-1}\sum_{u\in\mu_r}u^{-i}\rho(u)$. Then $\Pi_i$ has image $w^i\mathcal O[[s]]e_*$. For $T=\rho(\gamma)-1$ the map
$$
          \mathcal O[[Y]]\longrightarrow w^i\mathcal O[[s]]e_*,
       \qquad D\longmapsto D(T)e_i
$$
is an integral topological isomorphism. In the invariant component the established triangular formula is $T(s^j e_*)=\kappa s^{j+1}e_*+O(s^{j+2})\bmod q$ with the **same nonzero** $\kappa$ for every $j$. See [the signed finite-flat spectrum, §1](../notes/2026-12-09-the-complete-signed-finite-flat-spectrum-and-all-principal-character-values-of-the-original-inert-theta-graph.md). Passing to $e_i$ multiplies the substitution factor for $\rho(\gamma)$ by $([\gamma]w/w)^i$. Since $\gamma-1$ is $q$ times a local unit in the height-two CM formal group, the reduction of $[\gamma-1]w$ starts in degree $q^2$. The formal addition law then gives $[\gamma]w=w+O(w^{q^2})\bmod q$, in this same integral parameter. The additional factor is $1+O(s^{q-1})$ modulo $q$. Hence the triangular calculation survives for all $i$. Over $\mathcal O$ the constant substitution coefficient on $e_i$ is $\gamma^i\equiv1\bmod q$; in particular $T$ raises $(q,s)$-adic order. Modulo $q$, the images of the powers of $Y$ give an invertible triangular change of $s$-adic basis. Successive $q$-adic lifting, or inversion of that triangular map and iteration of the $q$-divisible error, now proves the isomorphism. The argument does not require $T e_i$ to have zero constant coefficient integrally.

Write $D_{i,W}$ for the series of $\Pi_i W$, $W=U,V$. For $j\equiv i\bmod r$, taking the $j$th additive Taylor derivative is an eigenfunctional for $\rho(\gamma)$ of eigenvalue $\gamma^j$. Applying this to the above convergent expansion gives
$$
       h_j(W)=h_j(e_i) D_{i,W}(\gamma^j-1).
$$
The notation $h_j(e_i)$ uses the same analytic theta trivialization in the additive parameter as $h_j(W)$; it is defined coefficientwise. The coefficient functional is continuous into the local fraction field for each fixed $j$. In particular at $j=i$ it is exactly $i!$, since $w$ and the additive parameter have identical derivative one and the frame has value one. Therefore for $i<q$ a unit $h_i(W)$ implies $D_{i,W}$ is a unit of $\mathcal O[[Y]]$.

At exact order $q$ use the norm orbit at $E[q]$ with primitive stabilizer phase $\zeta$ as in (4) of the exact wild vector source. Conjugation in its displacement marks $u$ or $\bar u$ according to the common convention. Its physical theta value is a common nonzero factor times the evaluation of $\Pi_iW$ at that marked point in the integral frame. Indeed the rational lifts and Gaussian multipliers in (6)–(7) there are computed for **each** $u$, before their summation. Weighting that very sum by $u^{-i}$ effects precisely this additional tame character (inverting the label simultaneously if needed). The old rows and the local stabilizer stay fixed. At the first division points $\rho(\gamma)$ acts on the fiber by the scalar $\zeta$, since $\gamma\equiv1\bmod q$ fixes the point. Thus this evaluation is $D_{i,W}(\zeta-1)e_i(P)$, and $e_i(P)\ne0$ by the unit frame and $w(P)\ne0$. Yang's primitive central value formula and (1) yield
$$
             D_{i,U}(\zeta-1)D_{i,V}(\zeta-1)\ne0
             \qquad(\operatorname{ord}\zeta=q).
$$
Here only nonvanishing is used, so none of the two individual Gauss periods has been divided out as an integral unit.

## Transfer of the occupied first layer

Let $F_i=D_{i,U}/D_{i,V}$, a meromorphic function on the open unit disk. In particular $F_i$ is finite and nonzero at every first primitive point just obtained. We show the stronger form of the second implication in (2):
$$
 F_i\text{ is analytic on the closed disk }|Y|\le q^{-1/(q-1)}
       \quad\Longrightarrow\quad
       \limsup_m v_{\mathfrak q}J_m(L)/m^2\le 1+v_q L .               \tag{7}
$$
Apparent zeros of the denominator may be cancelled here. In particular a unit $D_{i,V}$ suffices. The bounded original denominator and its Weierstrass preparation imply that in (7) there is actually a pole-free disk of strictly larger radius $R<1$.

For the physical grid, first multiply row and column indices by $c_0$, a $q$-unit. Put $e=r/(r,c_0L)$, which is also a $q$-unit. On the residue $c_0L h\equiv i\bmod r$, all positive true weights now have a nonzero $h_{c_0Lh}(V)$ by the fixed witness. Thus the reference and the frame cancel exactly to give $R_{c_0Lh}=F_i(\gamma^{c_0Lh}-1)$. For any two lists of nonnegative integers $x_j,y_k$ we may take grid sums $h=e(x_j+y_k)+v$ with $c_0Lv\equiv i\bmod r$, $v\to0$ $q$-adically and $v\to+\infty$ at the real place. Such a shift can be put wholly in the column indices, using CRT modulo $e$ and increasing powers of $q$. The actual squared denominators $(c_0h)^2$ differ from the limiting denominator $(x_j+y_k)^2$ by the common unit $(c_0e)^2$ in this limit. At a zero sum use the meromorphic germ with its prescribed limit whenever it is regular. The resulting analytic grid is
$$
                    f(s)=F_i(\exp(\lambda s)-1)/s^2,\qquad
                    \lambda=c_0Le\log_q\gamma,\quad
                    v_q(\lambda)=\tau=1+v_q L.
$$
If the order of $F_i$ at zero is less than two, its pole after division by $s^2$ gives, by the same shifts and spaced noncentral offsets avoiding all poles, a negative valuation minor in every size. This proves the first implication in (2), including when the true reference has a zero there. Otherwise $f$ is regular on the small grid under (7), and its entries can be made integral by one fixed scalar at this prime. Such a scalar changes each valuation bound by $O(m)$. The tail condition $x_j+y_k\ge2m$ in the original ideal is paid by the real size of $v$. This compares the same ideal to the analytic grid from above, even at a nonnative angle.

It remains to justify (7) without assuming a bounded measure for this quotient. Write $F_i(Y)=\sum A_jY^j$ with $|A_j|\le C R^{-j}$. Define on tests with sufficiently decaying Mahler coefficients the linear functional
$$
                    \mu(H)=\sum_{j\ge0}A_j\Delta^j H(0).
$$
It gives $F_i(Y)$ on $(1+Y)^t$ throughout the first torsion disk, including its first derivative there. For every Tate-algebra test $H(t)$ in the closed unit ball, $\Delta^j H(0)\in j!\mathcal O$, uniformly in $H$: on $t^k$ this is $j!$ times the Stirling number of the second kind and one passes to the convergent limit. Consequently $\mu$ has uniformly bounded values on that ball because $|j!|R^{-j}\to0$. Teichmüller functions supported on the nonzero residue classes, and their products with $t$, also belong to its domain. Their finite Fourier formula uses $q^{-1}(1+(\zeta-1))^t$ at the $q$th roots, with coefficients of norm at most $q$, and multiplying by $t$ costs at most one power of $|\zeta-1|^{-1}$ for their positive Mahler tail. Thus their tails after pairing with $A_j$ decay uniformly geometrically.

More precisely set $y(t)=(\exp(\lambda t)-1)/\lambda$. For positive integers $N$ with $v_q(N)\to\infty$, $y(t)^N$ converges uniformly on $\mathbf Z_q$, after fixing $N\bmod(q-1)$, to the Teichmüller power of the nonzero residue, extended by zero off the units. The products with $t$ also converge uniformly. The function $y$ belongs to the unit ball of the restricted Tate algebra, so all the approximating powers and their products with $t$ have the uniform Mahler tail just proved. Their limits under $\mu$ are exactly the indicated finite Fourier sums, by truncating at a fixed Mahler index before letting $N$ vary. This gives convergence along all the subsequences needed below; it only uses $R>q^{-1/(q-1)}$.

Let $a_b=\mu(t\,1_{b+q\mathbf Z_q})$, $b_b=\mu(1_{b+q\mathbf Z_q})$. Since $F_i$ has a double zero at zero in the case remaining, their sums over the residues vanish. There is a nonzero residue with $b_b\ne0$ by our primitive Fourier value. The proof of [the full first-layer Padé bound, (4)–(8)](../notes/2026-12-10-the-residues-of-the-hankel-pade-matrices-and-the-full-quadratic-limit-at-an-active-first-layer.md) now applies to these actual functionals. We specify the needed estimates. Its coefficients of divided endpoint moments are
$$
 c_N=\sum_{\ell\ge0}
    {\mu\big((A_\ell^*t+B_\ell^*)y(t)^{N+\ell+1}\big)\over N+\ell+1},
 \qquad
 \sum_{\ell\ge0}(A_\ell^*t+B_\ell^*)Z^\ell
 ={t-\log(1+\lambda Z)/\lambda\over 1+\lambda Z}.
$$
This follows by the same two primitive integrations on polynomial and exponential tests, or by first truncating the Mahler functional and passing to the limit. For the latter passage the analytic primitives of each fixed $y^N$ converge in the restricted algebra, because expansions in powers of $y$ perform integrations with only the indicated integer denominators and exponentially decaying $\ell$-coefficients. The finite differences of $f$ on the integer grid are consequently $\lambda^{i+j+2}c_{i+j}$. The uniform bound on $\mu$ on the restricted unit ball adds just a constant to the truncation estimates for $\ell$, independent of $N$. If the denominator index $J=N+\ell+1$ satisfies $v_q(J)\to\infty$, the uniform Teichmüller replacement just proved gives exactly the same first-layer endpoint moments. In the range of bounded $v_q(J)$ there is just the fixed Gauss bound for $\mu$ and the extracting factor $q^h$ tends to zero. More explicitly, the earlier cut at $v_q(J)\le h-\kappa-1$ can be moved down by that fixed Gauss-bound loss; all newly retained terms have $v_q(J)\to\infty$ and the endpoint congruence applies. Here $\kappa=\min_{b\ne0}(v(a_b),v(b_b))$ and the common scaling makes these integral as necessary.

It follows that the same rectangular matrices at every fixed block size $A$ converge, up to bounded-rank border and the stated positive-valuation error, to the divided rational endpoint symbols with weights $(a_b-b_b\log(1+\lambda Z)/\lambda)/(q^\kappa(1+\lambda Z))$. A unit marked residue produces the integral left inverse of that proof. Its transfer and the simultaneous range $Aq^h\le m<qAq^h$ give (7) on every sufficiently large size by letting $A$ grow. This argument reads a genuine first-layer pole of $F_i(Y)/\log(1+Y)^2$. It does not replace the center by the value at that pole. When $F_i$ itself has uncancelled poles in the first closed disk, this extension of the endpoint argument does not supply (7). The possible common large primes dividing all the indicated low derivative values and the independent global upper bound required for infinitely many study primes remain open.
