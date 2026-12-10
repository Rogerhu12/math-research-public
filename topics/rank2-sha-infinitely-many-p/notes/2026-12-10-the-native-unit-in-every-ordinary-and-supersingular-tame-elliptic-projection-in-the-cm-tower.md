# The native unit in every ordinary and supersingular tame elliptic projection in the CM tower

**Proved.** Keep the actual $\mu_6$ old projection, the Néron coordinate and the marked target disk for $C=E_{225}$. Put $e=p-\chi_{-3}(p)$, $e_s=e p^{s-1}$. Work over the completed strict unramified base and use the level-$s$ points $y_s$ of the [signed CM trace comparison](2026-12-10-an-exact-global-pole-lattice-for-the-signed-cm-traces-of-every-depth-and-the-horizontal-constant-term.md). We use the same target CM disk at every depth. Let $\rho$ denote the tame character on the uniformizer of the level-$s$ field. Write $D_s$ for its order-$e$ subgroup of tame automorphisms. Form the elliptic point, in the connected formal group,
$$
             U_s=\frac1e\sum_{\delta\in D_s}
                 [\rho(\delta)^{-1}]\,
                    \delta(\Phi_C(y_s)-\Phi_C(x)).
$$
Brackets mean formal CM action in the marked tangent embedding, and the sum uses the group law. All the scalars act integrally: the ordinary ones are in $\mathbf Z_p$ and the inert ones in the unramified quadratic CM integers. Set $B_s=\log_C U_s$, and use $v(p)=1$. For an elliptic point $v$ means valuation of its integral formal parameter.

For every sufficiently large prime and every $s\ge1$ one has
$$
                v(U_s)\ge b_s=(1+e)/e_s .                           \tag{1}
$$
The logarithm has the following lower bound:
$$
 v(B_s)\ \ge\
 \begin{cases}
            2-s+1/(p-1),&\chi=1,\\
            b_{s-2i}-i,\quad i=\max(0,\lfloor(s-2)/2\rfloor),
                                                     &\chi=-1 .
 \end{cases}                                                       \tag{2}
$$
For **each** $s$ equality in (1), equality in (2), and $H_{1+e}$ being a unit are equivalent. Here $G=\log_C(\Phi_C-\Phi_C(x))=\sum H_l Z^l$ uses the original horizontal axes. In particular no new exception for the ordinary critical circle is required. These tests use a single tame component at the given level with all wild components retained together; the result does not assert that each individual primitive wild character has minimal valuation.

## The integral projection

Choose $w$ on the target disk linearizing the tame action, so that $Z=cw+O(w^{1+e})$ for a unit $c$. At split primes one can take
$$
         w(q)=\frac1{p-1}\sum_{a\in\mu_{p-1}}a^{-1}(q^a-1).
$$
At inert primes take the strict Honda coordinate. Changing the framing by the tame units permutes the level-$s$ points as the Teichmüller factor of the ring class quotient: the units act on the lattice giving the quasi-canonical quotient, with the source embedding transported by the corresponding Frobenius. This is the same description as in the [second-layer lattice proof](2026-12-10-the-full-wild-trace-zero-lattice-and-the-native-inert-heegner-coefficient-at-conductor-p-squared.md) with the order $\mathbf Z_p+p^s\mathcal O_{K,p}$. The action on $w(y_s)$ is exactly by $\rho$.

In any integral target coordinate with differential normalized at zero, the series giving $U_s$ is obtained by applying the same formal group average to $\Phi_C(w)-\Phi_C(x)$ with $w$ replaced by $aw$ in summand $a$. It is integral. The logarithm of that series retains exactly the coefficients of $G(w)$ of degrees one modulo $e$. Because $H_1=0$, it begins in degree at least $1+e$, with coefficient $\gamma=c^{1+e}H_{1+e}$. Composition with the exponential preserves the first possible coefficient as a characteristic-zero identity. Thus the integral point series itself equals
$$
                    \gamma w^{1+e}+O(w^{2+e})
$$
with integral tail. This proves (1) and its equality condition since $w(y_s)$ is a uniformizer of valuation $1/e_s$.

Let $Q=p$ or $p^2$ according as the reduction is ordinary or supersingular. On positive depths multiplication by $p$ has valuation at least $\min(1+v,Qv)$ with equality except possibly at $v=1/(Q-1)$. This follows from the linear coefficient $p$ and the first unit coefficient in degree $Q$. At depths strictly above the threshold the logarithm preserves valuation: iterate multiplication by $p$ until the point is in a disk where the logarithm is an isometry and then divide its logarithm by the same power of $p$.

Inertly, $b_1,b_2,b_3>1/(p^2-1)$, while all $b_s$ for $s\ge4$ are strictly smaller. Also $p^2 b_s=b_{s-2}$ for $s\ge3$. Exactly $i$ iterations bring this lower bound strictly above the threshold, with no critical equality. Strictness of any initial inequality is preserved by the strictly increasing minimum function. This proves the inert row of (2).

## The ordinary critical class

Here $b_1=1+1/e$, $b_2=1/e$ and $p b_s=b_{s-1}$ for $s\ge2$. Only the case of equality in (1) at $s\ge2$ needs analysis. If (1) is strict then $s-2$ multiplications by $p$ already give depth strictly above $1/e$, and if $s=1$ the result is immediate.

Choose a compatible sequence of primitive $p^s$-roots $\xi_s$, so the Serre–Tate parameters are $\xi_s$; a generator change scales the first graded terms by residue units in $\mathbf F_p$. Write $\lambda_s=\xi_s-1$. Then $\lambda_s^p$ has the same initial form as $\lambda_{s-1}$ for $s\ge2$, $w(\xi_s)$ has initial form $\lambda_s$, and $\lambda_1^{p-1}/p\equiv-1$ in the residue field. Identify the critical graded piece by dividing by $\lambda_1$. 

In the unit case the leading class of $U_2$ in that piece is $\bar\gamma$, and the leading class of $B_1/p$ in the tangent line is $-\bar\gamma$. The latter follows from (1) at $s=1$ and the isometry with unchanged first term above the critical depth. The first-orbit vector is taken with the **actual old character** as in the [split point comparison](2026-12-10-the-split-serre-tate-logarithm-of-the-tame-heegner-point-and-its-exact-local-index-on-the-original-curve.md). In this comparison the averaging denominator, generator change and old character phases are $p$-adic rational units (in particular $\mu_6\subset\mathbf Z_p^\times$ here). We use the projected morphism itself, with no extra unramified change of the target differential. Thus the nonzero graded vector of $B_1/p$ lies on the $u_C=\omega[\kappa]^{-2}$ line for the full decomposition action, where $\kappa=\psi_C^c$ is the unramified étale character. Division by $p$ preserves this action on the tangent line. The critical class of $U_2$ therefore does not belong to the reduction of formal $p$-torsion, whose character is $\omega[\kappa]^{-1}$. Indeed the two characters differ: $a_p(C)\equiv1\bmod p$ would imply $a_p(C)=1$ for large $p$ and $\#C(\mathbf F_p)=p$, incompatible with the rational point of order three. This uses the comparison of the two graded vectors in the same disk, without extending a conductor-one global eigencharacter to the full wild orbit.

More explicitly, let $a$ be the nonzero coefficient of degree $p$ in the reduced multiplication-by-$p$ series. On the critical piece the exceptional classes are exactly the solutions of $a z^p=z$, by comparing the initial forms of $pt$ and $a t^p$ at $t=z\lambda_1$. These are precisely the reductions of formal $p$-torsion by simple-root lifting in the scaled equation. The map $z\mapsto a z^p$ is bijective on the residue field and preserves this exceptional set pointwise. Starting at $U_s$ and taking $s-2$ powers of $[p]$ from below the critical depth, the leading class on reaching it is the $(s-2)$-fold iterate of this map on $\bar\gamma$, since $\lambda_k^p$ has initial form $\lambda_{k-1}$. The class is still nonexceptional. The next multiplication raises the valuation by exactly one, after which the logarithm is an isometry. This gives $v(B_s)=1/e-(s-2)$ and finishes (2).

By the [both-type unit comparison](2026-12-10-one-primitive-hermite-ratio-at-the-first-weight-above-either-study-prime-and-the-complete-ordinary-horizontal-row.md), equality in any one of these bounds gives triviality of the entire usual primary group. The universal quantifier on conductor depth does not replace the required infinitely many study primes.
