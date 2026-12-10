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


## 补证：The third wild layer and all deeper positive layers uniformly in the tame character

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-third-wild-layer-and-all-deeper-positive-layers-uniformly-in-the-tame-character.md)。以下保留全部证明正文。

# The third wild layer and all deeper positive layers, uniformly in the tame character

Let $K=\mathbf Q(\sqrt{-3})$ and let $\psi$ be the CM character of $E_{225}:y^2=x^3+225$ or of the physical reference $E_{5625}$. Let $p$ be a sufficiently large good rational prime and $\Gamma_p$ the principal anticyclotomic $\mathbf Z_p$ group. Let $\theta$ be any tame ring class character at $p$ (the trivial character is allowed) and $\xi$ any character of $\Gamma_p$ of exact order $p^n$. We prove the following assertion **with one threshold on $p$ independent of $n,\theta,\xi$**:
$$
 n\ge3,\quad W(\psi\theta\xi)=+1
             \quad\Longrightarrow\quad L(1,\psi\theta\xi)\ne0 .       \tag{1}
$$
We use characters of the actual ring class quotient, hence trivial on rational scalars and global units. In particular at both reduction types the third wild layer of the original trivial-tame branch is nonzero. For the original Hankel problem the absolute bound on the first active depth in the [fixed-layer theorem](../notes/2026-12-10-a-fixed-positive-sign-anticyclotomic-layer-as-the-study-prime-varies.md) can therefore be replaced by **three**. No nontrivial-character assertion here is a nonvanishing assertion at augmentation.

## The average and why the tame character may be held fixed

Write $P=\log p$, $Q=p^{n+1}\ge p^4$,
$$
               a=1/16,\qquad X=p^a,\qquad y=P^{10}.
$$
Use the conductor, arithmetic Hecke normalization, old local conditions and folded Fricke integral of the fixed-layer theorem, (2)–(3). Inserting the unramified-away-from-$p$ ring class character $\theta$ does not alter the conductor at an old prime. At $p$ the wild conductor is $(p^{n+1})$ and the tame conductor is at most $(p)$. The sign is constant as the primitive wild character varies with the tame character fixed: at a split pair the inverse unit factors pair by their value on $-1$ and the unramified factors cancel. At an unramified inert place the relative sign uses the conductor parity and the value on a trace-zero generator, which has square rational; the odd-order wild character is trivial there. At any old ramified place above $3$ the same square argument applies, and at inert old places a rational uniformizer has trivial value. We only use a positive orbit. See also the [prescribed-angle first-layer calculation](../notes/2026-12-10-the-first-wild-layer-at-a-prescribed-inert-tame-angle-and-the-original-hankel-ideal.md) for the tame local convention.

The order of $\theta$ divides $p-\chi_K(p)$ and is prime to $p$. The Galois group over the field of the fixed CM character values and of $\theta$ is transitive on the primitive $\xi$: the former values lie in $K$ and the cyclotomic compositum of conductor prime to $p$ is disjoint from $\mathbf Q(\mu_{p^n})$. Thus vanishing of one of these critical values implies vanishing of them all, by the critical-value algebraicity and Galois equivariance used in the fixed-layer theorem (Haijun Jia, *On L-functions of Hecke characters and anticyclotomic towers*, 2026, [§§2–3](https://arxiv.org/pdf/2412.05867)). We need no nonvanishing theorem for varying primes as an input.

Let $S_0$ be the rational primes of the actual fixed bad support and $p$; omit the prime ideals over them. Write $\mathfrak D_y$ for the squarefree product of the remaining prime ideals of norm at most $y$. Multiply the folded formula by the Möbius polynomial with coefficients $\mu_K(\mathfrak d)\psi(\mathfrak d)\theta(\mathfrak d)\xi(\mathfrak d)/N\mathfrak d$ on $\mathfrak d\mid\mathfrak D_y$, $N\mathfrak d\le X$. By primitive wild orthogonality the resulting average is
$$
  2\left(\frac p{p-1}T(H_n)-\frac1{p-1}T(H_{n-1})\right),
\quad
 T(H)=\sum_{\mathfrak b\in H}
   \frac{\psi(\mathfrak b)\theta(\mathfrak b)}{N\mathfrak b}
   \sum_{\substack{\mathfrak d\mid(\mathfrak b,\mathfrak D_y)\\N\mathfrak d\le X}}
   \mu_K(\mathfrak d)\exp\!\left(-\frac{c_\psi N\mathfrak b}{QN\mathfrak d}\right).
                                                                    \tag{2}
$$
Here $H_j$ is the kernel of the map to $\Gamma_p/p^j$, the omitted primes are understood, and $c_\psi=2\pi/\sqrt{|D_K|N\mathfrak f_\psi}$. In particular the second term keeps $Q$, not $Q/p$, in its exponential. Every ideal in the sum is uniquely $(k)\alpha$ with $k\ge1$ rational integral and $\alpha$ primitive. The factor on $(k)$ in the outer coefficient is $\chi_K(k)/k$; the tame phase depends only on $\alpha$ and equals one on the scalar term. The proof will be uniform even in these phases.

## A product count with the full projective multiplicity

A coset of $H_n$ or $H_{n-1}$ occupies at most $p+1$ projective directions modulo $Q'=Q$ or $Q'=Q/p$, respectively. For primitive ideals, choose generators in a fixed unit sector. Two distinct such generators on the same modular direction have nonzero determinant divisible by $Q'$ in the integral lattice basis. Thus the number of primitive ideals of norm at most $T$ in one coset is
$$
                \ll \min(T,\ p(1+T/Q')).                             \tag{3}
$$
Indeed directions of distinct representatives in the real sector are separated by $\gg Q'/T$; the first bound is the full lattice count. This bound holds also for products lying in a single power coset, **without requiring uniqueness in each direction**.

For the rest of this section take $Q'=Q$. For $z=y$ or $z=bP^2$ with $0<b<1$ fixed, call an ideal $z$-rough when every prime factor has norm greater than $z$. With $\tau_K$ the ideal divisor function, uniformly in a translate of $H_n$,
$$
 \sum_{\substack{1<N\beta\le X\\\beta\ {\rm primitive},\ z\text{-rough}\\
                       \beta\ \text{in the translate}}}
 \frac{\tau_K(\beta)}{\sqrt{N\beta}}
       \ll \exp(D_z)-1,\qquad
 D_z=C\frac{P}{\log z}\,z^{-1/5}.                                    \tag{4}
$$
Partition into the short bins $z^{i/8}\le N\beta<z^{(i+1)/8}$, $i\ge8$. Set $j=\lfloor i/8\rfloor$, $V=(i+1)\log z/8$ and $k=\lfloor 4P/V\rfloor$. The number of prime factors counted with multiplicity is at most $j$, since $(i+1)/8\le j+1$ and the upper end is open. In a nonempty bin $V\le aP+(\log z)/8$. If the bin has $B$ ideals, selecting one side of every split prime pair retains at least $2^{-j}B$ of them for some selection, by expectation. Primitive ideals here have no inert factors or factors at $3$. All ordered products of $k$ retained ideals are primitive and have norm at most $p^4$. By (3) there are $O(p)$ products. Each has at most $kj$ prime factors, hence at most $k^{kj}$ ordered factorizations, by assigning labelled occurrences to the factors. This gives $B\le(2k)^j(C'p)^{1/k}$.

For large $p$ we have $k\le4P/(j\log z)$ and
$$
 \frac{P}{k}\le\frac V{4-V/P}
           \le\frac3{10}\frac i8\log z,
$$
because $(i+1)/i\le9/8$ and $V/P\le1/16+o(1)$. Multiplying the bound for $B$ by $2^j z^{-i/16}$ gives at most $(D_z/j)^j$ after increasing $C$. There are at most eight bins for each $j$, and $j!\le j^j$. This proves (4). In particular $D_y\ll P^{-1}/\log P$ while $D_{bP^2}=O_b(P^{3/5}/\log P)=o(P/\log P)$.

We next need a bound with **no roughness assumption**. For a dyadic shell $T\le N\alpha<2T$ with $p^{1/32}\le T\le p^{9/4}$, set $t=\log T/P$ and $k=\lceil 5/(2t)\rceil$. Then $k\le80$ and
$$
                   5/2\le kt\le 5/2+t\le19/4.
$$
The same choice of split sides retains a proportion $p^{-o(1)}$: the number of distinct prime factors of an ideal of norm at most $2p^{9/4}$ is $o(P)$, for instance by the factorial bound on their product, with at most two primes above each rational prime. Unlike the previous argument this count uses distinct primes, sufficient for the orientation choice. With $k$ bounded, the number of ordered factorizations of a product is at most $\tau_K(\text{product})^k=p^{o(1)}$, by the fixed divisor bound. Its norm is at most $(2T)^k$. If the shell has $B$ primitive ideals in the given coset, (3) gives
$$
 B^k\le p^{1+\max(0,kt-4)+o(1)}.
$$
This is the step where allowing several products on a single modular direction is useful. On the entire indicated interval
$$
   kt/2-1-\max(0,kt-4)\ge1/4 .
$$
It follows, including the divisor weights, that
$$
 \sum_{\substack{T\le N\alpha<2T\\\alpha\ {\rm primitive\ in\ the\ coset}}}
             \frac{\tau_K(\alpha)}{\sqrt{N\alpha}}
                 \le p^{-1/320+o(1)} .                               \tag{5}
$$
All constants so far are independent of $n$.

## Uniform treatment of the high weights and the shallow subtraction

Truncate (2) at $N\mathfrak b\le M=QX(\log Q)^2$. The omitted contribution is smaller than every fixed inverse power of $Q$ uniformly: before regrouping $N\mathfrak a>Q(\log Q)^2$, where $\mathfrak a=\mathfrak b/\mathfrak d$, and the exponential absorbs the polynomial bounds for the two ideal sums. For each primitive $\alpha$ separate $\mathfrak d=\mathfrak d_1\mathfrak d_2$, $\mathfrak d_1=(\mathfrak d,\alpha)$. There are at most $\tau_K(\alpha)$ choices for the first factor. The second imposes precisely $k_0\mid k$ where $k_0$ is the squarefree product of its underlying rational primes. There are at most $3^{\omega(k_0)}$ second factors for each such integer, allowing either or both sides of a split prime. The bound $N\mathfrak d\le X$ can be retained in the choice of $\mathfrak d$ and then discarded in absolute upper bounds.

For **every interval** of $k>K_0\ge1$ the scalar sum with the exponential in (2), at fixed $\alpha,\mathfrak d$, is
$$
 \ll \min(K_0^{-1},k_0^{-1})
      \le K_0^{-u} k_0^{-1+u},\qquad u=1/\log y.                     \tag{6}
$$
For an unrestricted lower endpoint use just $O(1/k_0)$. Indeed $\chi_K(k)1_{(k,S_0)=1}$ has bounded interval sums uniformly in $p$, by a fixed periodic character sum followed by subtraction of the multiples of $p$. Factor out $k_0$ and apply Abel summation to the decreasing harmonic-exponential weight. The sum of $3^{\omega(k_0)}k_0^{-1+u}$ over possible squarefree $k_0$ is $O((\log y)^C)$ by the Euler product and $\ell^u\le e$ for $\ell\le y$. This avoids a factor $\log Q$ even when $n$ is unbounded.

Consequently any specified range of primitive norms in either term of (2) costs at most $(\log y)^C$ times the sum of $\tau_K(\alpha)/\sqrt{N\alpha}$ in that range, for any interval cutoffs on the scalar sum. For the shallow term, including its factor $1/(p-1)$, use (3) with $Q'=Q/p$ and $\tau_K(\alpha)\ll_\delta(N\alpha)^\delta$, $\delta=1/100$. Below $p$ use the full lattice count, above $p$ sum the two geometric series from (3). This gives
$$
 \frac{|T(H_{n-1})|}{p-1}
 \ll (\log y)^C\left(p^{-1/2+\delta}+
                       \frac{pM^{1/2+\delta}}{Q}\right)+O(Q^{-2})
        \ll p^{-c}
$$
for some absolute $c>0$, since $Q\ge p^4$. In the main kernel restrict the following high-weight estimates to $N\mathfrak b>X$. The part with $N\alpha>p^{9/4}$ costs
$$
  \ll(\log y)^C p\left(p^{(9/4)(-1/2+\delta)}
                         +\frac{M^{1/2+\delta}}{Q}\right)
        \ll p^{-c'}
$$
for an absolute $c'>0$. In these bounds $(\log Q)^{1+2\delta}$ in the growing endpoint term is absorbed by the strictly negative power of $Q$, uniformly for $Q\ge p^4$. The intervening range $p^{1/32}<N\alpha\le p^{9/4}$ is $O(p^{-1/400})$ by (5), summing $O(P)$ shells starting at $p^{1/32}$ and allowing a partial final shell.

There remains the part $N\alpha\le\sqrt X$ and $N\mathfrak b>X$ in the main kernel. Here $k>(X/N\alpha)^{1/2}\ge X^{1/4}$. By (6) its cost is at most
$$
 X^{-1/(4\log y)}(\log y)^C
 \sum_{\substack{N\alpha\le\sqrt X\\\alpha\ {\rm primitive},\ \alpha\in H_n}}
                     \frac{\tau_K(\alpha)}{\sqrt{N\alpha}} .
$$
Take $z=bP^2$ and separate the $z$-smooth part of $\alpha$. Its unrestricted divisor-weighted Euler product has logarithm $\ll_K\sqrt z/\log z$ by the prime upper bound and partial summation. For each fixed smooth part the remaining rough part is in one translate, so (4) bounds its sum including the identity by $O(\exp(D_z))$. The total logarithmic bound, including the saving from (6), is therefore
$$
  -\frac{aP}{40\log P}+C_K\sqrt b\,\frac{P}{\log P}
                        +o_b(P/\log P).
$$
Fix $b$ sufficiently small. This part is $O(\exp(-c''P/\log P))$.

## The nonzero main term and the original depth

For $N\mathfrak b\le X$ in $T(H_n)$ replace the exponential by one. The error is $O(X^{3/2+o(1)}/Q)$. Möbius inversion leaves just the ideals prime to $\mathfrak D_y$. Let $S$ be $S_0$ together with the rational primes under $\mathfrak D_y$. The contribution of $\alpha=1$ is
$$
 \sum_{k\le\sqrt X,\ (k,S)=1}\frac{\chi_K(k)}k
 =C_{y,p}+O(X^{-1/(2\log y)}(\log y)^C),\qquad
 C_{y,p}=L(1,\chi_K)\prod_{\ell\in S}(1-\chi_K(\ell)/\ell)
              \gg 1/\log y .
$$
Indeed inclusion-exclusion on the extra rational primes and (6) without the exponential give this truncation bound. Positivity and the lower bound follow from $L(1,\chi_K)>0$ and Mertens' product estimate. For each remaining primitive $\alpha$ the scalar partial sum costs at most $(\log y)^C$ by the same inclusion-exclusion, now without a tail saving. Such $\alpha$ are $y$-rough. Their total cost is $O((\log y)^C(\exp(D_y)-1))=o(C_{y,p})$ by (4). Thus (2) equals $2C_{y,p}(1+o(1))$, with all estimates uniform in $n\ge3$ and in the allowed tame phases. Some primitive wild member is nonzero. Transitivity proves (1).

For $\theta=1$ the bottom signs are positive, the split sign stays positive, and the inert sign is positive for odd $n$. Apply (1) at $n=3$ in the original physical transfer of the fixed-layer theorem: in the inert case the true signed ratio has unit reference and the stated nonzero value at primitive $p^3$ characters; in the ordinary case the same is true after the unit change of generator in the integral moment comparison. For either measure, vanishing of all masses modulo $p^3$ would kill every such Fourier value. Therefore the first mass-or-first-moment layer $h$ is at most three. In particular the full-size native upper bound of the [simultaneous parent theorem](../notes/2026-12-10-simultaneous-active-disks-in-the-full-determinantal-ideal-of-the-ordinary-and-signed-hankel-ratios.md), in the infinite usual-primary case, is at most
$$
                   p^2(1+v_p L)+p+1 .
$$
Here we merely used at least one active parent and $v_p((p^2)!)=p+1$. Non-native ideals may be tested on the native subgrid with multiplier $(p-\chi_K(p))/\gcd(L,p-\chi_K(p))$, a $p$-unit. This quantitative improvement does not bound the number of primes contributing to the ideal sharply enough, and neither $h=1$ nor a nonzero central first derivative follows.


## 补证：Global theta sections for all the torsion translated weights of the original ratio

完整补证原稿见 [来源笔记](../notes/2026-12-10-global-theta-sections-for-every-torsion-translated-weight-of-the-physical-ratio.md)。以下保留全部证明正文。

# Global theta sections for every torsion-translated weight of the physical ratio

Let $C=s_{225}$ and $V=a_{5625}/a_{5625}(0)$ be the two original sections of $\mathcal L=\mathcal O(90[O])$ on the marked CM elliptic curve $E_1$. Use its Néron differential, the rigidified symmetric line and the reduced additive theta frame. Fix a sufficiently large inert study prime $p$, put $r=p+1$, and take $g=(1+p\delta)/(1-p\delta)$ for $\delta^2=-3$. The integral norm-one action $\rho(v)$ on formal sections takes the reduced series $S_{\rm hol}(z)$ to $S_{\rm hol}(vz)$. Put $S_{\rm tame}=\sum_{\epsilon\in\mu_r}\rho(\epsilon)S$. On the invariant formal sections the group algebra is free of rank one in the indicated sense: the invariant section $V_{\rm tame}$ is a cyclic generator, and
$$
               C_{\rm tame}=F_p(\rho(g)-1)V_{\rm tame}.
$$
Here $F_p=D_C/D_V$ is the actual bounded physical ratio. The finite flat quotient at $p^h$ contains each primitive eigencharacter of order $p^{2h-1}$ once. On the true line fiber at an exact-order point $R$, the $p^{h-1}$st power of $\rho(g)$ acts by the primitive $p^h$th root prescribed by the norm of its marked Tate coordinate and the half-Weil pairing. We use both the fiber and the base point of this action. [Integral norm-one action and equation (4)](../notes/2026-12-09-an-integral-difference-equation-and-the-finite-norm-one-orbit-sums-for-the-supersingular-unary-theta-section.md). [Finite spectrum and cyclicity, (1), (4), (5)](../notes/2026-12-09-the-complete-signed-finite-flat-spectrum-and-all-principal-character-values-of-the-original-inert-theta-graph.md).

## One fixed algebraic orbit and all horizontal derivatives

Fix $k\ge1$, $h\ge k+1$, $N=p^h$, and a primitive root $\zeta$ of order $p^{2h-1}$. For each $\xi^{p^k}=1$ let $\chi=\chi_\xi$ on
$$
     G=\ker\big((\mathcal O_K/N^2)^\times
                           \longrightarrow(\mathbf Z/N^2)^\times\big)
$$
be trivial on its tame subgroup and satisfy $\chi(g)=\xi\zeta$. The quotient of $G$ on points of order $N$ has kernel $H$ generated by $g^{p^{h-1}}$, of order $p^h$. Thus these characters coincide on $H$. Choose one point $R$ of order $N$ at which the action on the line by $g^{p^{h-1}}$ is $\zeta^{p^{h-1}}$. Such an $R$ exists by the norm-orbit calculation in the cited finite spectrum. Choose $Q\in E_1[N^2]$ with $[N]Q=R$. Neither choice varies with $\xi$ or with the weight below.

On the line $\mathcal L_M=[N]^*\mathcal L\simeq\mathcal O(M[O])$ with $M=90N^2$, use the symmetric rigidified Heisenberg shifts $G_P$ with pullback argument $Z+P$. We only need $P\in E_1[N^2]$. On odd-order points each shift is uniquely normalized by having odd order and by inversion taking it to its inverse. Indeed symmetry fixes an initial scalar up to sign, and exactly one sign gives odd order. This is also the normalization obtained from the odd-primary Weil half-pairing. The subgroup $E_1[N]$ acts trivially on $[N]^*S$ under these shifts: the canonical descent through $[N]$ has this same symmetry and odd order. In particular two lifts $Q,Q+T$ for $T\in E_1[N]$ give the same translates up to the central Weil scalar. For the translates by $uQ,u(Q+T)$ that scalar is independent of $u\in G$, since $u$ preserves the pairing. A fixed choice will suffice.

For each of the specified characters and each $S=C,V$ define an actual global section of $\mathcal L_M$ by
$$
        S_\chi=\sum_{u\in G}\chi(u)^{-1}\,G_{uQ} [N]^*S.
                                                                  \tag{1}
$$
No averaging denominator occurs. This defines all the needed sections over one number field for this $p,h$, by adjoining the indicated torsion, characters and original line data. The symmetric shifts over torsion points are algebraic by their uniqueness and the algebraic theta group. Write $H_n(S_\chi)=[z^n](S_\chi)_{\rm hol}(z)$ for the additive Taylor coefficient. Its normalization is the same for the two sections. These coefficients are algebraic in a fixed finite extension for every $n$. For example write a section of the rigidified line as its algebraic elliptic function times the $M$th power of the reduced sigma function. The Laurent expansions of $x,y$ in the Néron additive coordinate are algebraic coefficientwise; the reduced sigma series of linear coefficient one is obtained by integrating $(\log\sigma)''=-x$, with vanishing quadratic correction in the hexagonal marking. This argument also applies using the usual Taylor derivatives, since the factorials cancel between the two sections.

For all nonnegative multiples $n$ of $r$ there is the exact equality in the marked $p$-adic embedding
$$
     H_n(V_\chi)\ne0,\qquad
       \frac{H_n(C_\chi)}{H_n(V_\chi)}
                      =F_p(\chi(g)g^n-1).                           \tag{2}
$$
To prove it, first use norm-one $v=a/\bar a$ with $a$ an algebraic integer prime to $p$, and work on the formal disk containing every point of the indicated $p$-power order. The operator $\rho(v)$ is pullback along the étale branch of $[\bar a]^{-1}[a]$, with the rigidified identification of the two degree-$\mathrm N a$ pullbacks. It commutes with $[N]^*$ when the action on its target is taken in degree $M$. In the pullback convention the shift identity is
$$
        G_P\rho_M(v)=\rho_M(v)G_{vP}.
$$
The underlying translations agree, and the identified lifts are the same by symmetry and odd order; the integral formal identification is the one in the norm-one-action proof above. Reindexing (1), followed by taking its $n$th coefficient, gives the eigenmultiplier $\chi(v)v^n$ on the input. These computations extend to all local norm-one $v$ by approximation. More explicitly, the same formula defines the functional $J_{\chi,n}(S)$ on integral formal sections: translate at finitely many points strictly inside the disk and take a fixed finite jet. Bounded formal series have continuous evaluations and jets there, by uniform convergence of the tails after differentiation of any fixed order. The values of $\rho(v)$ on bounded formal inputs are continuous in $v$ and remain bounded in the integral frame. The rational ratios are dense; the finite factors $\chi(v)$ and the points $vQ$ stabilize in the approximating sequences.

This eigenfunctional on the invariant module is nonzero. For $u\in H$ the point $uR=R$ is fixed. The translates $G_{uQ}[N]^*S$ are the same sections as $G_Q[N]^*S$ up to scalar, for any formal input: their shifts differ by a point of the descent subgroup $E_1[N]$. The scalar is obtained by evaluating at zero on an input nonvanishing at $R$. The shift identity at zero identifies it with the actual line action of $u$ at $R$, hence with $\chi(u)$ by the choice of $R$. This accounts for every lift above $R$ before taking derivatives. Other cosets of $H$ give distinct points on the orbit. Prescribe zero jets through degree $n$ at the other points, and at $R$ a jet with its lower terms zero and its term of degree $n$ nonzero. A polynomial in a local parameter at zero can interpolate these jets over the finite splitting field, since the parameter values at distinct formal points are distinct; clearing one scalar denominator gives an integral formal section. The coefficient at $R$ survives translation and $[N]^*$, whose derivative is nonzero in characteristic zero, and occurs $|H|$ times with its one common phase in (1). This proves the asserted nonvanishing on the full module. On a tame average the functional multiplies by $r$ for $r\mid n$, since $\chi$ is tame-trivial. It is therefore also nonzero on the invariant module. Evaluation of a group-algebra input in this eigenfunctional is evaluation at $\chi(g)g^n-1$, which is strictly inside the $p$-adic disk. Cyclicity of $V_{\rm tame}$ now forces $J_{\chi,n}(V)\ne0$, and applying the displayed group-algebra identity proves (2).

## The away-prime oriented eigenvalues on the raised line

Let $\ell=\lambda\bar\lambda$ be any split prime prime to $180p$. For the marked generator put $b=\lambda/\bar\lambda$. On sections of degree $D=90$ or $D=M$ use the *same normalized* operator
$$
      W_D(\lambda)=\bar\lambda^{-1}
                  \operatorname{Tr}_{[\bar\lambda]}[\lambda]^*.
$$
The two pullback lines have the rigidified degree-$D\ell$ identification here. With our convention,
$$
 \begin{aligned}
      W_M(\lambda)[N]^*&=[N]^*W_{90}(\lambda),\\
      W_M(\lambda)G_P&=G_{b^{-1}P} W_M(\lambda)
                                      \quad(P\in E_1[N^2]).
 \end{aligned}                                                       \tag{3}
$$
Indeed multiplication by $N$ gives a bijection between the two $\bar\lambda$-kernel fibers in the first base change. Pullbacks commute and the two rigidified line identifications commute as well, with the same scalar $\bar\lambda^{-1}$. For the second identity the shifts correspond branch by branch, by choosing the unique $N^2$-primary lift through the isogenies of degree $\ell$. On their common pullback line their symmetric odd-order lifts coincide. Equivalently the normalized unitary transfer sums $v(b(z+u))$ in its rigid frames, so an input shift by $P$ becomes an output shift by $P/b$. These arguments also prove (3) when the old and new torsion coordinates are considered together. [Oriented unary transfer, (1) and (6)](../notes/2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md).

Write $\nu_S(\lambda)$ for the old eigenvalue of $W_{90}(\lambda)$ on the physical $S$. Reindexing (1) by (3) gives
$$
          W_M(\lambda)S_\chi
                   =\nu_S(\lambda)\,\chi(b)^{-1}\,S_\chi .           \tag{4}
$$
Thus both raised sections are actual eigenvectors with the same new angular factor. Their old factors are those of $225$ and $5625$ separately. In the holomorphic ideal convention $\psi_B((\lambda))=\lambda\eta_B(\lambda)$ the fixed orientation gives $\nu_C/\nu_V=\eta_{5625}/\eta_{225}$, a nontrivial cubic associated to $\sqrt[3]{5}$. In particular this ratio can be made nontrivial simultaneously with prescribing the new norm-one residue $b\bmod N^2$: the old and new ray moduli are coprime, the norm-one residue is a coboundary in the unramified quadratic ring, and prime generators of the combined ray can be chosen of degree one. [Physical coefficient-nine calibration, (2)–(5)](../notes/2026-12-10-the-single-coefficient-nine-cm-form-in-the-physical-first-moment-and-its-cubic-galois-projector.md).

Finally let $\mu_F$ be the bounded physical measure with Amice transform $F_p$. For a class $a\bmod p^k$, its restriction to that disk is zero if and only if
$$
 \sum_{\xi^{p^k}=1}\xi^{-a}\,
        H_n(C_{\chi_\xi})
          \prod_{\substack{\eta^{p^k}=1\\\eta\ne\xi}}
                         H_n(V_{\chi_\eta})=0
             \qquad\text{for every nonnegative }n\equiv0\bmod r .
                                                                    \tag{5}
$$
Indeed its restricted Amice transform times $p^k$ is $\sum_\xi \xi^{-a}F_p(\xi X-1)$. By (2) its evaluation at $X=\zeta g^n$ vanishes precisely when the left side of (5) vanishes. This is a bounded analytic function on $|X-1|_p<1$, and the displayed $X$ have an accumulation point $\zeta$ inside the disk. The identity principle and uniqueness of a measure from its Amice transform give the converse. All denominators used to cross-multiply are nonzero. Equations (1)–(5) use one common torsion orbit, the original section pair and a fixed characteristic-zero coefficient field for the entire weight sequence. They leave the nonvanishing of the crossed sequence to an additional argument.

## 补证：Algebraic independence of all the physical torsion translates and nonzero restriction to every disk

完整补证原稿见 [来源笔记](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md)。以下保留全部证明正文。

# Ordinary Euler separation, algebraic independence and full support of the physical inert ratio

**Theorem (proved).** Fix a sufficiently large inert study prime $p$ for the original pair $C=s_{225}$, $V=a_{5625}/a_{5625}(0)$ on $E_1:y^2=x^3+1$. Write $F_p=D_C/D_V$ for their actual bounded angular ratio, and $X=1+T$. On $|T|_p<1$ the family
$$
                 \big\{ F_p(\xi X-1):\xi\in\mu_{p^\infty}\big\}
                                                               \tag{1}
$$
is algebraically independent over $\mathbf C_p(X,\log X)$. In particular the restriction of the measure of $F_p$ to **every** nonempty disk in $\mathbf Z_p$ is nonzero. At any one finite level the transforms of these restrictions are themselves algebraically independent over the same field.

This concerns a single original ratio at one study prime. The auxiliary primes below vary independently of that prime. The argument uses only algebraic horizontal jets at the study prime; no comparison of logarithmic derivatives between two completions is needed.

## Removing one connected Euler term

Use $K=\mathbf Q(\sqrt{-3})$ and the rigidified line $\mathcal L_M=\mathcal O(M[O])$ for even $M$ as in [the raised-section construction, (1)–(4)](../notes/2026-12-10-global-theta-sections-for-every-torsion-translated-weight-of-the-physical-ratio.md). Let $S$ be an algebraic global section, and $h_n(S)=n![z^n]S_{\rm hol}(z)$ in the reduced additive frame. Choose a split prime $\ell=a\bar a$ prime to $6M$, and use an embedding at $\pi=\bar a$, so $[\pi]$ is connected on the special fiber and $a$ is a unit. Suppose
$$
 W_M(a)S=\pi^{-1}\operatorname{Tr}_{[\pi]}[a]^*S=\eta S .
$$
For each class $c\bmod(\ell-1)$ there is a continuous function $Z_{S,c}$ on $\mathbf Z_\ell$ satisfying
$$
 Z_{S,c}(n)=\Omega^n h_n(S)
      \left(1-\frac{\eta}{a}\left(\frac{\pi}{a}\right)^n\right)
 \quad(n\ge0,\ n\equiv c\bmod\ell-1),                               \tag{2}
$$
where the unit $\Omega$ is common to all sections.

Here are details including the descent scalar. Over the completed maximal unramified ring identify the ordinary formal group with $\widehat{\mathbf G}_m$ by $\iota$, with $\log_E\iota(T)=\Omega\log(1+T)$. Indeed the dual of its connected height-one divisible group is étale and becomes constant over this strictly henselian ring; dualizing compatible generators gives the identification. The action of $\mathcal O_K$ is through the chosen embedding by the differential. In the parameter $t=-x/y$, the normalized reduced sigma series has $\sigma(t)/t$ integral with unit constant term. This follows from B. Mazur, W. Stein and J. Tate, [*Computation of p-adic Heights and Log Convergence* (2006), Theorem 1.3](https://bpb-us-e1.wpmucdn.com/sites.harvard.edu/dist/a/189/files/2023/01/Computation-of-p-Adic-Heights-and-Log-Convergence.pdf#page=4): the order-three automorphism, defined over $\mathbf Z_\ell$, takes the unique correction constant to its product by a nontrivial cube root, hence the constant is zero. Write $S_{\rm hol}=\sigma^M f_S$ with $f_S$ an algebraic elliptic function of pole order at most $M$ at zero and no other poles. Its expression in the basis of $x^i,x^iy$ of pole order at most $M$ shows that the formal expansion
$$
                  \Phi_S(T)=S_{\rm hol}(\Omega\log(1+T))
$$
has bounded coefficients. This uses the composition as a formal identity at zero; the bounded series, not a substitution in an additive germ of limited radius, gives the function on the entire open disk. It is the Amice transform of a bounded measure $\mu_S$ on $\mathbf Z_\ell$, since its coefficients prescribe the integrals of the binomial basis. Its $n$th moment is $\Omega^n h_n(S)$.

Denote evaluation in this ordinary frame at a formal point $x$ by $\Phi_S(x)$. The rigidified equal-degree identification of the two pullbacks is identity in their pulled-back frames on the formal disk. In fact in the reduced additive frames the two automorphy factors agree: their Hermitian forms scale by the same norm, and the even power removes the sign. The identity of frames takes value one at zero, so it is the rigidified identification. Equivalently the quotient of the corresponding powers of $\sigma(az)$ and $\sigma(\pi z)$ is elliptic and gives the identification in meromorphic coordinates with the leading factors accounted for. The identity of frame multipliers at the level of formal series over the algebraic coefficient field therefore holds in the ordinary disk frames, which are analytic and nowhere vanishing there by the sigma calculation. All points $D\in E[\pi]$ are in this disk. Evaluating the trace over $[\pi]x$ uses the same output frame on each branch:
$$
 \Phi_{W_M(a)S}([\pi]x)
     =\pi^{-1}\sum_{D\in E[\pi]}\Phi_S([a](x+D)).
$$
As $[a]$ is a formal automorphism permuting the kernel, this yields
$$
 \frac1\ell\sum_{D\in E[\pi]}\Phi_S(y+D)
                   =\frac{\eta}{a}\Phi_S([\pi/a]y).                \tag{3}
$$
On the multiplicative disk the average is translation by all $\ell$th roots of unity. It restricts $\mu_S$ to $\ell\mathbf Z_\ell$ by finite Fourier inversion, while the right side scales the argument of the measure by $\pi/a$ with the displayed scalar. Integrating $t^n$ over the complement gives (2), with
$$
 Z_{S,c}(s)=\int_{\mathbf Z_\ell^\times}
                       \omega_\ell(t)^c\langle t\rangle^s\,d\mu_S(t).
$$
In particular the connected trace removes one oriented factor; there is no square in (2).

## A common set of algebraic samples

Choose any distinct $\xi_1,\ldots,\xi_d\in\mu_{p^k}$, $k\ge1$. Put $r=p+1$, $g=(1+p\sqrt{-3})/(1-p\sqrt{-3})$. It has infinite order since $v_p(g-1)=1$. Choose $h\ge k+1$, $N=p^h$, $M=90N^2$, and $\zeta$ of order $p^{2h-1}$. Write $\chi_j$ for the tame-trivial norm-one character modulo $N^2$ taking $g$ to $\zeta\xi_j$. Use the same marked point for all the raised sections $C_j=C_{\chi_j}, V_j=V_{\chi_j}$ in the cited construction. For $n\ge0$ divisible by $r$,
$$
    h_n(V_j)\ne0,\qquad R_{j,n}:=\frac{h_n(C_j)}{h_n(V_j)}
                               =F_p(\xi_j\zeta g^n-1).             \tag{4}
$$
All entries on the left are algebraic in a common number field. After omitting finitely many $n$ we have all $R_{j,n}\ne0$. Indeed $F_p$ is not the zero function, for instance by the [positive primitive layers](../notes/2026-12-10-the-third-wild-layer-and-all-deeper-positive-layers-uniformly-in-the-tame-character.md) and the original interpolation, and each sequence of arguments is injective and lies in a compact subset of the disk. Alternatively the original nonzero positive horizontal weights already give nonidentity. Let $\mathcal A$ be the set of all sufficiently large multiples of $r$.

Fix an old ray class of generators modulo $180$ on which the two old eigenvalues $\nu_C,\nu_V$ differ by a nontrivial cube root. Simultaneously prescribe $a\bmod N^2$ so that $a/\bar a=g\bmod N^2$ (take $1+p\sqrt{-3}$ there). There are infinitely many split prime generators in this combined class by the prime ideal theorem in ray classes; exclude primes dividing $6Mr$ or the numerator or denominator ideals of $g$. For each such $a$ the eigenvalues in (2) are
$$
        A_j=\nu_C\chi_j(g)^{-1},\qquad B_j=\nu_V\chi_j(g)^{-1}.
$$
The $2d$ constants are fixed as $a$ varies, and pairwise distinct: the $\chi_j(g)$ are distinct and a nontrivial cube root has order prime to $p$. They are roots of unity. Put
$$
 m_j(v)=\frac{1-B_jv}{1-A_jv},\qquad
                  v_{a,n}=\frac{\bar a^n}{a^{n+1}} .
$$
Then on each residue class $c$ as in (2), for $n\in\mathcal A$ in that class,
$$
 R_{j,n}=\frac{Z_{C_j,c}(n)}{Z_{V_j,c}(n)}m_j(v_{a,n}).            \tag{5}
$$
All denominators and numerators here are nonzero, since $v_{a,n}$ has strictly positive valuation at $\pi$.

## Infinitely many tangent directions at the same point

Consider any polynomial $P(Y,L,U_1,\ldots,U_d)$ over $\overline{\mathbf Q}$ satisfying
$$
            P(g^n,n,R_{1,n},\ldots,R_{d,n})=0
                          \qquad(n\in\mathcal A).                  \tag{6}
$$
For each auxiliary $a$ and each $n\in\mathcal A$ it follows that
$$
 P\left(g^n,n,\left(R_{j,n}\frac{m_j(v)}{m_j(v_{a,n})}\right)_{j=1}^d\right)
                          =0\quad\text{in }\overline{\mathbf Q}(v). \tag{7}
$$
Indeed embed (6) at $\pi$, fix $c$ and substitute (5), replacing $v_{a,n}$ by a free variable $v$. The other factors extend continuously in $s\in\mathbf Z_\ell$ after clearing denominators: $n$ becomes $s$, and $g^n$ becomes $\omega_\ell(g)^c\langle g\rangle^s$ since $g\in\mathbf Q_\ell^\times$ is a unit. Multiply by sufficiently high powers of all $Z_{V_j,c}(s)(1-A_jv)$ to obtain a polynomial $\sum_i f_i(s)v^i$ with continuous coefficients. For any $s$ one can approach it by $n\to+\infty$ in $\mathcal A$ congruent to $c$ modulo $\ell-1$, provided the class occurs. This is the Chinese remainder theorem since $\ell\nmid r(\ell-1)$. Along these indices $v_{a,n}\to0$ at $\pi$. Thus $f_0(s)=0$ everywhere. Divide out $v$, which was nonzero at every sample, and repeat to obtain $f_i=0$ for all $i$. Specializing at the given $n$ and undoing the nonzero factors proves (7) by injectivity of the embedding on algebraic numbers. Treating each occurring $c$ separately is essential: **the set of indices in (7) does not shrink when the auxiliary prime varies**.

Fix now $n\in\mathcal A$. Differentiate (7) in $v$ at $v=v_{a,n}$. Its derivative is the value at $v_{a,n}$ of the single rational function
$$
 \sum_{j=1}^d R_{j,n}\,
             P_{U_j}(g^n,n,R_{1,n},\ldots,R_{d,n})
       \left(\frac{A_j}{1-A_jv}-\frac{B_j}{1-B_jv}\right).         \tag{8}
$$
As $a$ runs over generators of distinct prime norms, the $v_{a,n}$ are pairwise distinct by their divisors in $K$, with no poles of (8) among them. Hence (8) vanishes identically. Reading its poles at $1/A_j$ and using $R_{j,n}\ne0$ proves (6) with $P$ replaced by each $P_{U_j}$.

If a nonzero relation (6) existed, one of least total $U$-degree would thus have degree zero in all $U_j$, in characteristic zero. But the sequences $n^b(g^i)^n$ for distinct pairs $i,b\ge0$ are linearly independent on this tail of an arithmetic progression. Indeed the shift by $r$ has distinct eigenvalues $g^{ir}$ on the separate polynomial blocks, and subtracting the corresponding scalar lowers the degree on exactly that block, acting invertibly on the others. The individual powers of $n$ are independent on the progression. This proves that (6) has only the zero solution.

For any finite list of monomials used in (6) the evaluation matrix has algebraic entries and full column rank, witnessed by a finite minor. The same holds over $\mathbf C_p$ in the marked embedding. In a putative polynomial relation between (1), $X$ and $\log X$, evaluate at $X=\zeta g^n$. This replaces the two additional variables by $\zeta g^n$ and $n\log g$ respectively, where $\log g\ne0$. These invertible rescalings and (4) contradict the finite-minor assertion. Clearing denominators proves the theorem over the stated field.

## The individual cylinders

For $b\bmod p^k$ the restricted transform is
$$
          F_{k,b}(X)=\int_{b+p^k\mathbf Z_p} X^t\,d\mu_F(t)
           =p^{-k}\sum_{\xi^{p^k}=1}\xi^{-b}F_p(\xi X-1).
$$
This is an invertible linear change of all $p^k$ translates, proving the last assertion and full support. Moreover each fixed restriction has nonzero values at all sufficiently deep primitive roots: its expansion at $X=1$ is nonzero with bounded coefficients in a discretely valued finite coefficient field, so the first coefficient of minimal valuation dominates for $|X-1|_p<1$ sufficiently close to one. The assertion is uniform over the finitely many disks of any *fixed* depth. It does not bound this threshold as the depth varies. In particular nonzero restrictions need not have nonzero total mass or first moment, and (1) does not assert nonvanishing of $F_p'(0)$.


## 补证：The small reference degree on a full allowed orbit and the innermost pole bound

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-average-first-wild-reference-and-the-innermost-circle-of-the-inert-hankel-ratio.md)。以下保留全部证明正文。

# A small denominator degree on an allowed orbit of the physical inert Hankel ratio

Let $K=\mathbf Q(\sqrt{-3})$, $r=q+1$ at a sufficiently large inert prime $q$, and let $U,V$ be the physical degree-ninety sections for $E_{225},E_{5625}$, with $V(0)=1$. Use the actual stem $D_{i,S}(Y)$ of the $i$th tame projection of $S$ in the $w^i e_*$ frame. Let $g$ be a multiple of six dividing $r$ with $g\le q^\epsilon$, where $\epsilon$ is the constant of [the prescribed first wild layer](../notes/2026-12-10-the-first-wild-layer-at-a-prescribed-inert-tame-angle-and-the-original-hankel-ideal.md). In **any Galois orbit over $K$** of tame characters of exact order $D=r/g$ there is an exponent $i$ such that the physical denominator has zero Iwasawa $\mu$ and Weierstrass degree $d_i$ satisfying
$$
 d_i\ \le\ (q-1)\left(\frac12+
         \frac{\log g+O(\log\log\log(20q))}{2\log q}\right).
                                                                    \tag{1}
$$
For an extra fixed old field the marked-place qualification below applies. At the selected $i$, the physical numerator and denominator are both nonzero at every primitive $q$th root minus one. In particular $d_i<q-1$. Every pole of $F_i=D_{i,U}/D_{i,V}$ in the open unit disk is **strictly inside** the first cyclotomic radius; its number counted with multiplicity is at most $d_i$. There is no boundary-pole case for this choice.

When testing $J_m(L)$, take $g=(c_0L,r)$ with the fixed positive-weight witness from the prescribed-angle proof. All exponents in this orbit lie in the same allowed subgroup. Write $\tau=1+v_q L$. If the ratio has no pole in the open unit disk, the same-size upper bound on its local quadratic coefficient is $\tau$. More generally, if its order at zero is at least two and it has poles, let $a$ be one in the innermost circle and let $b_i$ be the sum of their orders on that circle. Then
$$
 \limsup_{m\to\infty}\frac{v_{\mathfrak q}J_m(L)}{m^2}
 \ \le\ b_i\left(\max(\tau,1+v_q(a))-v_q(a)+\frac1{q-1}\right)
 \ \le\ b_i\left(\tau+\frac1{q-1}\right).                          \tag{2}
$$
One can use $\tau-v_q(a)+1/(q-1)$ in the parentheses whenever $v_q(a)<\tau$. In particular a **single simple pole** on the innermost circle incurs no degree multiplier. A ratio of order less than two at zero excludes this prime in every size by the actual antidiagonal argument. These conclusions apply at the specified inert marking of the original curves.

## The field of the marked reference

Use the normalized geometric old line for $a_{5625}$ in the [single-character calculation, (2)–(4)](../notes/2026-12-10-the-single-coefficient-nine-cm-form-in-the-physical-first-moment-and-its-cubic-galois-projector.md). We specify the role of its field here, since a height divided by the degree of a different old coefficient place would not give (1). The unit-norm actions $W(b)=\bar\lambda^{-1}\operatorname{Tr}_{[\bar\lambda]}[\lambda]^*$ for split lifts, on the fixed rigidified theta space of $E_1$, are defined over $K$. Their full eigencharacter on this line is $K$-valued: the cited (4) gives it relative to the pullback of the rational $G_{25}$ row, with quotient a sixth root of unity in $K$. For that comparison row the actual eigenvalue is in $K$ by the normalized rational section. The simultaneous eigenspace is a line with the complete old character conditions imposed. Indeed the corresponding finite theta space is the Schrödinger space of the nondegenerate degree-ninety old Heisenberg group; separating its prime-power factors is the tensor decomposition at $2,3,5$. The scalar ambiguity between $W(b)$ and the local Weil rotation is common to the whole representation, so it does not identify distinct toric characters. Each specified nonsplit local eigenspace has dimension one by Yang's local multiplicity calculation, including the dyadic factor. All three old unit conditions may be varied together by CRT and the split-prime lift in the cited source. At $3$ the possible missing norm-one coset of the unit Hilbert-90 map has representative $-1$; multiply by the global rotation $-1$ and then adjust the two other unit factors independently. On the required $\mu_6$-invariant space this global rotation acts identically. In particular this argument refers to the full marked line, not a proposed one-dimensional eigenspace for just a single operator. Taking $K$-linear simultaneous kernels gives descent of that line, and evaluation at its $K$-point $O$ gives precisely the normalized $V$ over $K$. The numerator descends already by its rational degree-fourteen polynomial. The change to the common degree-360 chart by $[2]$ is integral at the study prime. Fixed scale factors and bad primes can be omitted as in the underlying Hankel comparison.

## An arithmetic average of the separate denominator values

At a primitive point $P\in E_1[q]$ use the fiber vector $e(P)$ whose $q^2$th power is rigidified as in [the primitive torsion height calculation, §1](../notes/2026-12-10-heights-of-the-primitive-torsion-values-of-the-original-theta-quotient.md). It has norm one at every place. Write $Z_{i,P}$ for the **unnormalized** tame sum $\sum_{u\in\mu_r}u^{-i}(\rho(u)V)(P)$ divided by $e(P)$. Any choice among the allowed vectors changes it by a root of unity. Outside the study place the local positive logarithms at finite places have bounded total, independent of $q,i,P$. This follows directly by extending the fixed section on good models and using the rigidified equal-norm isometries for every $u$. At the finitely many bad places one can make the fixed extension of potential good reduction and clear a single fixed integer as in the same height proof.

The finite collection consisting of all $i$ in the chosen orbit and **all** primitive $P$, with all choices of the norm-one rigid vector if needed, is Galois stable over the fixed old field used for the orbit, provided the section is fixed there. For the local bound at the unique prime of $K$ over $q$, one can more explicitly fix the prescribed residue of the exponents modulo $c=(B,D)$ of the prescribed-angle proof. The character orbit is over $K(\mu_c)$, unramified at $q$ with possible several primes above $q$. To get the bound on every such orbit and at a specified prime, we explain below how to take the full average over the conjugate places, and what field restriction it proves.

For a single complex $P$ use the unnormalized finite Fourier transform on $\mu_r$. On the full subgroup of $D$ characters, the mean of the squared absolute values of its transforms is at most $g\sum_{u\in\mu_r}\|(\rho(u)V)(P)\|^2\le gr\|V\|_\infty^2$. Indeed orthogonality groups the $u$ according to cosets of the subgroup of size $g$, after which Cauchy–Schwarz applies within each coset. The fraction of members in any specified old-field primitive orbit among these $D$ characters is at least a fixed constant times $\varphi(D)/D$. Nonnegativity bounds its squared mean by $O_V(gr\log\log(3D))$, uniformly in $P$. This bound applies at every archimedean embedding, since conjugating the period lattice or the finite unit labels preserves the fixed compact metric and permutes the allowed primitive orbits. Formula (1) of the prescribed-angle source makes every $Z_{i,P}$ nonzero. The character phase on a first-division fiber specifies a primitive principal character, and its tame projection is exactly this sum.

We take an orbit over $K$, for which the averages just considered are Galois invariant under $G_K$. This field has a unique prime over the inert $q$. Thus the product formula on the collection, together with concavity of the logarithm and the fixed finite-place bounds, gives at the specified embedding
$$
 \frac1{\#\mathcal C}\sum_{(i,P)\in\mathcal C}v_q(Z_{i,P})
 \ \le\ \frac{\log(gr)+O_V(1+\log\log\log(20q))}{2\log q}.
                                                                    \tag{3}
$$
If a smaller orbit over an extra fixed old field is specified, its conjugates can occur at different places above $q$; one cannot assign their averaged bound separately to every such orbit merely by dropping the other places. In the application choose the $K$-orbit, or the entire set of exponents of exact order $D$. Both are stable over $K$ and both lie in the required stride subgroup. For any extra fixed old field (3) holds on the union of its conjugate orbits over $K$; it also holds separately on any of its orbits which are $G_K$-stable, or if that old field has just one place above the indicated prime of $K$. This qualification is needed for a marked local estimate.

At the distinguished $i,P$ obtained from (3), local first-layer evaluation gives $Z_{i,P}=rD_{i,V}(\zeta-1)e_i(P)/e(P)$ up to a root of unity. The frame contributes exactly $i/(q^2-1)$ to its valuation: $e_i=w^ie_*$, $w$ has unit linear term, the parameter of a primitive supersingular $q$-division point has valuation $1/(q^2-1)$, and the ratio of the unit frame to the normalized rigid vector has valuation zero by (7) of [the wild torsion calculation](../notes/2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md). The scalar $r$ is a unit. In (3) any fixed complex embedding of $\mu_r$ sends the abstract weight $u^{-i}$ to its complex character; hence this calculation used the same labels as the actual norm orbit. For sufficiently large $q$ the right side of (3) is less than one by $g\le q^\epsilon$. Consequently $\mu(D_{i,V})=0$, and the first unit coefficient has index $d_i<q-1$: otherwise every term at $\zeta-1$ has valuation at least one. When $d_i<q-1$, that unit term strictly dominates all earlier and later terms. Thus $v_q(D_{i,V}(\zeta-1))=d_i/(q-1)$, proving (1) for the asserted $K$-orbit. In its distinguished monic polynomial all lower coefficients are divisible by $q$. Any root has positive valuation at least $1/d_i$, as follows by comparing the leading term with the lower ones in the root equation. This proves strict interiority, including after cancelling common factors.

## Transferring the innermost circle to the actual ideal

Suppose some uncancelled pole exists; the case of order less than two at zero has already been handled. Work over a finite splitting extension and choose a pole $a$ with largest valuation. The ratio $\Psi(Y)=F_i(Y)/\log(1+Y)^2$ is regular at zero. On the closed disk of radius $|a|$ the only poles are from this innermost circle, since $v_q(a)>1/(q-1)$ and the logarithm has no nonzero zero there. Take $P(Y)$ of degree $b_i-1$ killing all other poles on this circle and reducing the chosen one to order one. Subtract its principal part in $X=Y/a$ after scaling it to $(1-X)^{-1}$, and approximate the analytic remainder by a fixed polynomial at positive precision in the Gauss norm. This is permitted because there is an actual annular gap to the next singularities. With $b_i$ terms in the exponential expansion of $P$ at most, we can now use the Cauchy and Smith transfer on the original grid.

More explicitly let $\lambda=c_0Le\log_q\gamma$ as in the last section of the prescribed-angle proof. If necessary increase the grid step by $q^v$ with $v=\max(0,\lfloor v_q(a)-\tau\rfloor+1)$, so that $\tau'=\tau+v>v_q(a)$. The translate selecting the angular residue still tends to zero $q$-adically as its real size increases; fixed scalars in the squared denominators cost only $O_{q,L}(m)$. The resulting true analytic ratio is evaluated at $Y=\exp(q^v\lambda(x+y))-1$, so $X=X_x+X_y+aX_xX_y$ with $X_x=(\exp(q^v\lambda x)-1)/a$. After the two single-variable changes $X_x\mapsto X_x/(1-X_x)$ the simple Cauchy kernel is diagonal modulo the maximal ideal with unit coefficients. Integral double Vandermonde interpolation on consecutive integer nodes therefore gives an $N$-minor of the transformed matrix of valuation
$$
    (\tau'-v_q(a))N(N-1)+2\sum_{j<N}v_q(j!)+O_{q,L}(N).
$$
The original comparison is the same-angle CRT limit on the nonzero weight tail, with all positive weights divisible by $c_0$. Every nonzero minor there is a legitimate test of $J_m(L)$. Multiplication by $P$ is a sum of at most $b_i$ copies of the original kernel with separate unit exponential factors in the rows and columns, up to fixed scalar normalizations. The approximating Gauss polynomial contributes a fixed-rank error. For $N=b_i m+O_{q,L}(1)$, the Smith convexity argument gives a valuation lower bound $b_i v_{\mathfrak q}J_m(L)-O_{q,L}(m)$ for the expansion if $v_{\mathfrak q}J_m(L)>0$. Indeed the analytic determinantal minima have nondecreasing successive differences by Smith on a common finite witness rectangle, and have no smaller minima than the original ideal whenever the latter valuation is positive. Integral normalization of the raw analytic kernel on the smaller grid costs a fixed scalar per row. The row-size sum of the $b_i$ scaled minors is at least $b_im$, so discrete convexity gives the asserted lower bound. This proves (2), using $\tau'-v_q(a)\le1$ when an extra shrink is needed. For $v_q(a)<\tau$ there is no shrink. The full two-variable Cauchy determinant and lattice transfer are given in the [quadratic pole argument, (4)–(6)](../notes/2026-12-10-a-quadratic-upper-bound-for-the-actual-hankel-numerator-ideals-from-a-cyclotomic-pole-of-the-native-measure.md).

The strict separation comes from the physical denominator and the whole allowed character orbit. The factor $b_i$ in (2) reflects the possible simultaneous poles on a circle. Removing that factor, or controlling it uniformly with the stride, remains necessary for a smaller global capacity estimate.

## 补证：Synchronized divided power blocks and a polynomial bound for the actual lower capacity

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-synchronized-divided-power-blocks-of-the-original-hankel-numerator-ideals.md)。以下保留全部证明正文。

# Synchronized divided-power blocks and a polynomial bound for the lower capacity of the original Hankel ideals

Let $90\mid L$, and let $J_m(L)$ be the numerator ideal of the physical Hankel minors for $E_{225}$ and the normalized reference for $E_{5625}$, using nonnegative increasing integer node lists, sums at least $2m$, and entries $R_{L(x+y)}/(x+y)^2$. We use the fixed set $S$ of omitted normalization primes from [the common-support theorem](../notes/2026-12-10-a-fixed-prime-support-and-an-all-size-quadratic-bound-for-the-numerator-ideals-of-the-original-hankel-matrices.md). Write
$$
 C_{\rm low}^{S}(L)=\liminf_{m\to\infty}
 \frac{\log\operatorname{Norm}^{S}J_m(L)}{[F:\mathbf Q]m^2}.
$$
Here the norm takes only the places outside $S$. The good unramified valuations below have $v_q(q)=1$. We prove that there is a fixed exponent $B$ such that
$$
 C_{\rm low}^{S}(L)\ \ll\
 (1+\log(2L))\sum_{g\mid L}g^{1+B}\log(2g).                         \tag{1}
$$
In particular the lower capacity grows at most polynomially in $L$. The result treats inert supporting primes much larger than any of the small allowed angular indices without paying their size in the local quadratic coefficient. It does this on **one common sequence of minor sizes**, which may depend on $L$.

Specifically, write $c_0$ for the fixed nonzero $89$-adic Hermite witness multiplier and $\epsilon$ for the absolute constant in [the prescribed first wild layer](../notes/2026-12-10-the-first-wild-layer-at-a-prescribed-inert-tame-angle-and-the-original-hankel-ideal.md). At the sufficiently large inert supporting primes $q$ with $(c_0L,q+1)\le q^\epsilon$, the contribution at *every* coefficient place, on this common sequence, satisfies
$$
 \limsup_{j\to\infty}\frac{v_{\mathfrak q}J_{m_j}(L)}{m_j^2}
                    \le 4\left(1+v_q L+\frac1{q-1}\right).          \tag{2}
$$
This includes the case where the denominator of the nontrivial angular branch has several uncancelled poles inside the first wild circle.

## The additive symbol of the innermost poles

Fix such an inert $q$. The [first-wild reference estimate, (1)](../notes/2026-12-10-the-average-first-wild-reference-and-the-innermost-circle-of-the-inert-hankel-ratio.md) selects a genuine allowed angle $i$ with ratio $F_i=D_{i,U}/D_{i,V}$. Its denominator has zero Iwasawa $\mu$ and distinguished degree $d_i\le 0.51(q-1)$ for all sufficiently large $q$. This uses the $K$-stable orbit, the unique place of $K$ above $q$, and the original normalized $K$-line; hence we can make the selection at the specified coefficient place. All possible poles of $F_i$ lie strictly inside the first cyclotomic radius. Both sections have nonzero primitive first-wild evaluations. If the order of the ratio at zero is less than two, the negative antidiagonal already gives valuation zero in every size. If there are no poles and the order is at least two, the first-layer Padé estimate gives the all-size bound $1+v_qL$. We treat the remaining case.

Choose a pole $a$ of largest valuation and set $\sigma=\log(1+a)$; since $v_q(a)>1/(q-1)$, $v_q(\sigma)=v_q(a)>0$. Over a finite splitting extension put
$$
   K_0(z)=\frac{F_i(\exp(\sigma z)-1)}{(\sigma z)^2}.
$$
The value at zero is removable. The exponential is an isometry on a strictly larger disk than $|\sigma z|\le|\sigma|$, so every pole on $|z|=1$ comes from an innermost pole of the original ratio, with its multiplicity. There are no poles in $|z|<1$. The sum $b$ of pole orders on $|z|=1$ is at most $d_i$, and there is a positive gap to the next singularity. Subtract the sum of the partial fractions at all these poles. What remains is analytic on a strictly larger disk. Write the sum of the partial fractions as $P/D$, with $D$ monic of degree $b$, all its roots units, and $\deg P<b$. Multiply by a constant so that $P$ has integral coefficients with at least one unit. Then $D(0)$ and the leading coefficient of $D$ are units. In the scaled analytic remainder only finitely many coefficients have valuation at most zero; remove these coefficients by a fixed polynomial. Thus for some nonzero scalar $c$ and a fixed polynomial $P_0$ the power series
$$
                K(z)=c K_0(z)-P_0(z)
$$
has integral coefficients and has as reduction at the origin a nonzero proper rational function $H$ with denominator of degree $d$, $1\le d\le b\le 0.51(q-1)$. Indeed reduction of $P/D$ cannot be a polynomial: its numerator is nonzero of degree less than that of the denominator, whose leading coefficient survives. Cancelling residue-field common factors only reduces $d$. This construction uses all poles at that radius and costs a fixed-rank additive polynomial kernel.

## A divided-power rank estimate

Let $k$ be a residue field of characteristic $q$ and $H(t)=\sum_{n\ge0}h_nt^n$ a proper nonpolynomial rational function over $k$, regular at zero with reduced denominator of degree $1\le d<q$. Put $M=q^h$ and suppose $M\ge d$. Then
$$
 \operatorname{rank}_{k}\big([X^iY^j]H(X+Y)\big)_{0\le i,j<M}
                 \ \ge\ M\left(1-\frac{d-1}{q}\right).              \tag{3}
$$

To prove it, let $\mathcal A=k[u_0,\ldots,u_{h-1}]/(u_0^q,\ldots,u_{h-1}^q)$. If $n=\sum n_jq^j<M$, put $D_n=\prod_j u_j^{n_j}/n_j!$. Lucas's formula gives $D_iD_j=\binom{i+j}{i}D_{i+j}$ when $i+j<M$. This product, and also $\binom{i+j}{i}$, vanishes when $i+j\ge M$ by a carry. Hence the matrix in (3) is the form $\ell(D_iD_j)$ with $\ell(D_n)=h_n$. Taking the coefficient of $u_0^{q-1}\cdots u_{h-1}^{q-1}$ is a perfect pairing on $\mathcal A$. Thus the rank sought is the rank of multiplication by the element $P_H$ representing $\ell$ in that pairing. The coefficient of $\prod u_j^{q-1-n_j}$ in $P_H$ equals $(\prod n_j!)h_n$.

At least one of $h_{M-d},\ldots,h_{M-1}$ is nonzero. Otherwise the denominator recurrence, valid beyond the numerator degree, makes the whole tail zero, contrary to the nonpolynomial hypothesis. Thus $P_H$ has a nonzero monomial $u_0^e$ with $e<d$. Select its lowest nonzero monomial in the sense of first total degree and then lexicographic order, writing this *selected* exponent as $\mathbf b$; its degree is at most $d-1$ even if the selected monomial differs from $u_0^e$. Multiplication by $P_H$ on the monomials $u^{\mathbf j}$ with $0\le j_t<q-b_t$ has pairwise distinct nonzero lowest monomials. They give rank at least
$$
                \prod_t(q-b_t)
 \ \ge\ M\left(1-\frac{\sum_tb_t}{q}\right),
$$
as claimed. This proof does not assume simple poles, separable reduction, or that the numerator is a monomial.

## Recovering a minor on actual integer nodes

Let $\lambda=c_0Le\log_q\gamma$, $e=(q+1)/(c_0L,q+1)$, from the tame CRT comparison; its valuation is $\tau=1+v_qL$ outside the fixed exceptional set. Increase the grid step by $q^v$, with the smallest $v\ge0$ for which $\tau+v>v_q(\sigma)$. Put $\kappa=q^v\lambda/\sigma$. Then $0<v_q(\kappa)\le\tau$: if no shrink is needed this is $\tau-v_q(\sigma)$, and otherwise it is at most one. The retained matrix evaluates $K(\kappa(x+y))$ on integer rows and columns. The term $P_0(\kappa(x+y))$ has rank at most $\deg P_0+1$, a constant independent of $M$. The remaining term is a fixed nonzero scalar times the analytic kernel of the actual ratio. Indeed the angular CRT offset tends to zero $q$-adically and tends to infinity as a real integer, so all positive-weight tails are legal, the angular residue stays $i$, and the divided factor at a sum tends to the factor $(x+y)^{-2}$ up to the fixed scale. At zero the analytic limit is taken after division; the order at least two justifies it. The original interpolation and selection of the nonvanishing reference on these grids are in the last section of the prescribed-angle proof. Shrinking the principal disk puts it strictly before all uncancelled poles. If the two unshortened stems have common roots at selected nonzero evaluation nodes, either use their analytic cancellation in this inert exact comparison or take a further common translation tending to zero that avoids the finite list of roots. No inverse ordinary Euler error is being dropped at this place.

Write $\Delta^i f(0)=\sum_{s=0}^i(-1)^{i-s}\binom is f(s)$. For all $0\le i,j<M$ the normalized entry
$$
 B_{ij}=\frac{\Delta_x^i\Delta_y^j K(\kappa(x+y))|_{x=y=0}}
                 {\kappa^{i+j}i!j!}
$$
is integral and reduces to $[X^iY^j]H(X+Y)$. In fact $\Delta^i x^n|_0/i!$ is the integral Stirling number of the second kind, zero for $n<i$ and one for $n=i$. Every higher term has a positive extra power of $\kappa$. This applies to the convergent series on the shrunken grid even though $K$ can have boundary poles. By (3) every integer $k'\le0.49 M$ occurs as the size of some unit minor of $B$. The corresponding unnormalized difference minor has valuation at most
$$
 \left(v_q(\kappa)+\frac1{q-1}\right)
                \big(2k'M-k'(k'+1)\big),                            \tag{4}
$$
since the sum of any $k'$ distinct indices in $[0,M-1]$ is at most $k'M-k'(k'+1)/2$ and $v_q(i!)\le i/(q-1)$.

For $m$ large take $k'=m+\deg P_0+1$, allowing zero rank if $P_0=0$. When (4) applies and $v_{\mathfrak q}J_m(L)>0$, its right hand side bounds $v_{\mathfrak q}J_m(L)-O_{q,L}(k')$. Indeed the difference operators are integral row and column operations on the entire integer evaluation matrix. Expand their minor by Cauchy–Binet and then expand the sum of the true analytic kernel and the fixed-rank polynomial. Any surviving term uses at least $m$ rows and columns from the true kernel. On the shrunken disk its entries are bounded; scale them once to be integral. Every $m$-subminor before scaling is a limit of actual allowed Hankel minors up to a fixed scalar per entry, and therefore has valuation at least $v_{\mathfrak q}J_m(L)-O_{q,L}(m)$. This holds because positivity of the numerator ideal forces every nonzero admissible determinant to have at least that valuation. Every larger subminor retains this lower bound up to $O_{q,L}(k')$ by integral Laplace expansion including an $m$-subminor. The discarded polynomial entries and the fixed scale factors have bounded denominators per column. This proves the asserted comparison without replacing the original determinantal ideal by the ideal of a transformed angular measure.

## A common subsequence for all the support primes

For fixed $L$ there are only finitely many relevant rational primes. For the set $\mathcal Q$ of inert primes requiring the preceding blocks choose real numbers $T_j\to+\infty$ with
$$
             \operatorname{dist}(T_j/\log q,\mathbf Z)\to0
                         \qquad (q\in\mathcal Q).
$$
For example one can take positive integers $T_j$ by simultaneous homogeneous Dirichlet approximation to the finite list $1/\log q$. If the approximating integers have a bounded subsequence as the precision tends to zero, one of them already supplies an exact simultaneous period and its positive multiples suffice. In all cases the times may be chosen strictly increasing and unbounded. Write $h_j(q)$ for a closest integer and $M_j(q)=q^{h_j(q)}$. Then $M_j(q)/e^{T_j}\to1$ for every $q\in\mathcal Q$. Use the single global integer
$$
                         m_j=\lfloor 2e^{T_j}/5\rfloor .
$$
When $\mathcal Q$ is empty any unbounded sequence suffices. For every place above each prime in the finite set requiring (4), $k'=m_j+O_{q,L}(1)\le0.49 M_j(q)$ eventually. Moreover $(2k'M_j(q)-k'(k'+1))/m_j^2\to4$. This proves (2) on the same $m_j$. No linear independence of logarithm reciprocals, or inhomogeneous simultaneous approximation, is used. The uniform lower fraction in (3) is what allows the same factor $2/5$ for every place.

It remains to bound the terms from the other primes in this same norm. Write $g=(L,q-\chi_K(q))$. For a large split prime with $g\le q^{\epsilon'}$ the [ordinary tame-support theorem, (1)](../notes/2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md) gives zero valuation for every size; here $\epsilon'>0$ is its absolute constant. We used the full ordinary theorem with the two original Euler factors and its estimate on the discarded part of the measure on the inner ball. At any other sufficiently large split prime we have $q<g^{1/\epsilon'}$. At an inert prime where the prescribed-angle size condition fails, $q<(c_0g)^{1/\epsilon}$. For either of these last two classes take the native subgrid with both row and column indices multiplied by $e'=(q-\chi_K(q))/g$. Its entries are $(e')^{-2}$ times those for the native stride $Le'$, with $q\nmid e'$ and $1+v_q(Le')=\tau$. Thus the original ideal has no larger valuation. The [fixed nonzero native layer](../notes/2026-12-10-a-fixed-positive-sign-anticyclotomic-layer-as-the-study-prime-varies.md) together with the simultaneous disk bound supplies the all-size quadratic coefficient $O(q^{n_0}(1+v_qL))$ for an absolute $n_0$. The indexing of the inert even layers and the ordinary inner-ball correction are already included in that all-size estimate; increasing $n_0$ is harmless. The finitely many remaining good primes have $O_q(1+v_qL)$ by the same native subgrid and a fixed available character. This proves that on the common sequence every valuation coefficient is bounded by $O((1+v_qL)g^B)$ for an absolute $B$ (enlarging the constant for the fixed $c_0$).

For each divisor $g\mid L$ the common-support proof bounds the sum of $\log q$ of its *actually supporting* primes by $O(g\log(2g))$. The normalized residue degrees over each good $q$ sum to one. Summing the estimates above over this one fixed finite support proves (1). The simultaneous construction is needed only for the lower capacity; the proof does not give (2) at every integer $m$. Bound (1) leaves open the substantially smaller growth required to deduce infinitely many finite whole usual primary groups from the native quadratic lower bounds.
