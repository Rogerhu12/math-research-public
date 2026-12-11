# R2162 — The directed CM rotation potential, its ordinary weight constant and transcendence over the universal vector tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-directed-cm-rotation-potential-its-ordinary-weight-constant-and-transcendence-over-the-universal-vector-tower.md)。以下保留全部证明正文。

# The directed CM rotation potential, its ordinary weight constant and transcendence over the universal vector tower

Let $C=s_{225}$ be the original degree-$d=90$ section of the Eisenstein lattice $\Lambda$, with Néron Taylor coefficients $u_n=u_n(C)$, so $C(z)=\sum_{n\ge1}u_n z^n/n!$ and $C(0)=0$. For $r$ distinct auxiliary rational split primes $\ell_i$ prime to the old level choose $g_i=\lambda_i/\bar\lambda_i$ with $\ell_i=\lambda_i\bar\lambda_i$ and put $R_i f(z)=f(g_i z)$. All $g_i$ have complex absolute value one, and their fractional ideal valuations show that they are multiplicatively independent modulo roots of unity. Omit the finitely many auxiliary study primes, and when using $19$ choose them different from $19$. Write
$$
 P=\frac1r\sum_{i=1}^r R_i,\qquad G=\prod_{i=1}^r g_i,\qquad
 b_n=r-\sum_i g_i^n\quad(n\in\mathbf Z).
$$
The fixed function
$$
                 B(z)=\sum_{n\ge1}\frac{u_n}{b_n}\frac{z^n}{n!}        \tag{1}
$$
solves the directed equation $(r-\sum_i R_i)B=C$ with $B(0)=0$. It has algebraic Taylor coefficients, one complex Abel representative and one readily identified weight constant at every ordinary study prime. Its ratio to $\sigma_\Lambda^d$ is transcendental over the union of the function fields of the universal vector extensions at all commensurable levels.

## The complex Abel representative and its Hilbert norm

For $n\ne0$,
$$
 \operatorname{Re} b_n=\tfrac12\sum_i |1-g_i^n|^2>0.
$$
For positive $n$, the numerator $\lambda_1^n-\bar\lambda_1^n$ is a nonzero algebraic integer of the imaginary quadratic field, of absolute value at least one. Thus $\operatorname{Re} b_n\ge \ell_1^{-n}/2$, which already proves that (1) converges on all of $\mathbf C$. The usual lower bound for a nonzero linear form in logarithms of fixed algebraic numbers also gives $|1-g_1^n|\gg n^{-c}$ for some fixed $c$: apply it to $n\log g_1-2k\log(-1)$ with the nearest $k=O(n)$. The elementary exponential bound suffices throughout. Coefficient comparison proves the equation and uniqueness among entire solutions with the given value at zero.

For $0<\rho<1$ put
$$
                  B_\rho=r^{-1}\sum_{k\ge0}\rho^k P^k C .
$$
This converges uniformly on every compact disk, since rotations preserve the disk and each average has sup norm bounded by that of $C$ there. Its coefficient at $z^n/n!$ is $u_n/(r-\rho\sum g_i^n)$. For $|a|\le1$ one has $|1-\rho a|^2\ge \rho|1-a|^2$, by expansion. Together with the preceding bound and entire convergence for $C$, this gives $B_\rho\to B$ uniformly on compact disks as real $\rho\uparrow1$.

For the same approximants there is convergence in the old complex mean Hilbert space precisely when $r\ge4$. By [the rotation spectral density calculation](../notes/2026-12-11-a-retraction-for-all-finite-cm-rotation-relations-and-the-exact-hilbert-threshold.md), the cyclic subspace of $C$ identifies with $L^2(w_C\,d\mathbf t)$ on the $r$-torus, with $C$ sent to one, $R_i$ to multiplication by $t_i$, and $w_C$ positive continuous and bounded away from zero. The squared norm required by this single potential is
$$
                      \int\frac{w_C(\mathbf t)\,d\mathbf t}
                                  {|r-\sum_i t_i|^2}.                  \tag{2}
$$
The only vanishing point of the denominator is the identity. In real coordinates $t_i=e^{i\theta_i}$ use $x=\sum_i\sin\theta_i$ as one local coordinate and a linear basis $y$ of the $r-1$ transverse coordinates, choosing it so $(x,y)$ is a local diffeomorphism. Then $r-\sum\cos\theta_i$ is comparable to $x^2+|y|^2$. The squared denominator is comparable to $x^2+|y|^4$ near zero. Integrating first in $x$ gives a quantity comparable to $|y|^{-2}$ for $r\ge2$, integrable precisely when $r-1>2$. For $r=1$ the one-variable singularity is already nonintegrable. The Abel multipliers converge in norm when (2) is finite by the displayed bound and dominated convergence. If the norms stayed bounded when (2) diverges, Fatou would give a contradiction. In particular a common directed potential for four independent rotations and the separate-input Hilbert divergence equation for three rotations have different thresholds. The Abel procedure selects the same approximants in the compact-open topology and in the Hilbert topology. Arbitrary point evaluation on a mean-Hilbert completion need not be continuous.

## The arithmetic weight constant

At a good ordinary prime use $\nu,\Omega,e=e_{C,p}$ and $q=\pi/\bar\pi$ from the [original Cauchy comparison](../notes/2026-12-11-the-original-ordinary-logarithm-as-a-connection-constant-of-one-fixed-series-and-its-transcendental-boundary.md). The positive moments are $(1-eq^n)\Omega^n u_n$; put $H_p=\int\log_p x\,d\nu(x)$. When $n>0$ tends to infinity in the ordinary sense, tends to zero $p$-adically, and runs through multiples of $p-1$, one has the exact limit
$$
                   \lim \Omega^n B^{(n)}(0)=-H_p/\log_p G.            \tag{3}
$$
Indeed the analytic function $s\mapsto\int\langle x\rangle^s d\nu(x)$ has zero constant and derivative $H_p$ at zero. On the specified integers it equals $(1-eq^n)\Omega^n u_n$, while $1-eq^n\to1$. Also $g_i^n=\langle g_i\rangle^n$ there and $b_n/n\to-\sum_i\log_p g_i=-\log_p G$. The latter is nonzero at every indicated prime: $G$ is a local unit and its nontrivial fractional ideal excludes a root of unity. For example $n=(p-1)p^k$ suffices. The fixed-prime calculation at [the ordinary reference prime 19](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md) makes (3) nonzero there; on the strong ray (3) is nonzero exactly when the usual primary is finite.

More generally, on a tame branch of exponent $j$ modulo $p-1$, the formal weight quotient without the vanishing Euler tail has denominator $r-\sum_i\omega(g_i)^j\langle g_i\rangle^s$, with $\omega$ the Teichmüller character. At $s=0$ this denominator vanishes exactly when every $\omega(g_i)^j=1$: transport the root-of-unity equality to $\mathbf C$ and take real parts. At such a branch the denominator has a simple zero of slope $-\log_p G$. Other branches have analytic quotient near zero. This description does not identify the other tame masses with the native one.

For $p\nmid r$ and $|\rho|_p<1$ the same series $r^{-1}\sum\rho^kP^k\mu_C$ converges in the bounded-measure norm, where $P$ now averages pushforwards by the $p$-adic units $g_i$. Its Taylor coefficients in the Néron logarithm are exactly those of $B_\rho$. Every rotation has the same unit logarithmic readout $H_p$ since the unit mass of $C$ vanishes. Consequently
$$
                H_p(B_\rho)=\frac{H_p}{r(1-\rho)} .                    \tag{4}
$$
This is a meromorphic continuation in the Abel parameter of that scalar reading. A nonzero residue at $1$ prevents passage to the complex Abel limit under the bounded-measure functional. The finite-place weight constant in (3) is not prescribed by $B(0)=0$.

## Meromorphic solutions and finite algebraic models

Every single-valued meromorphic solution of the directed equation on the complex plane is entire. On a circle of nonzero radius only finitely many poles can occur. Take the highest pole order there and its coefficient $c(z)$ in the coordinate $w/z-1$, set to zero away from these poles of highest order. Comparing coefficients gives $r c(z)=\sum_i c(g_i z)$ on the circle. At a point where $|c|$ is maximal, equality in the triangle inequality forces every $c(g_i z)=c(z)$. Iteration gives the same nonzero value on an infinite orbit, a contradiction. At zero a negative Laurent coefficient of degree $n$ would be killed by $b_n\ne0$. Thus all meromorphic solutions are of the form $B+\text{constant}$.

Let $E_N=\mathbf C/(N\Lambda)$ and write
$$
     \mathcal F=\bigcup_{N\ge1}\mathbf C(E_N)(\zeta_\Lambda(z)).
$$
The union is directed by divisibility. The extension fields of the vector coordinate at finite level are the displayed fields since $\zeta_{N\Lambda}-N^{-2}\zeta_\Lambda$ is elliptic for $N\Lambda$. The equianharmonic reduced zeta has period increment $\bar\lambda/\mathscr A$ for $\lambda\in\Lambda$, $\mathscr A=\operatorname{area}(\Lambda)/\pi_{\mathbf R}$. Any finite commensurable lattice can be passed to a common sublattice $N\Lambda$. Rotations $R_g$ with $g\in K^1$ preserve $\mathcal F$, since $\zeta_\Lambda(gz)-\bar g\zeta_\Lambda(z)$ is elliptic on a common finite level. The functions $q_g(z)=\sigma_\Lambda(gz)^d/\sigma_\Lambda(z)^d$ are likewise elliptic on a common finite level by cancellation of the degree-$d$ Gaussian multipliers.

We claim that whenever $S(z)=\sigma_\Lambda(z)^d R(P,\zeta_\Lambda(z))$ is entire with $R\in\mathbf C(E_N)(v)$, the rational function $R$ has no finite $v$-pole over the generic base point. If one existed, normalize and compactify its irreducible multisection to a finite cover $X\to E_N$ and write $w$ for its meromorphic fiber coordinate. There is a point of $X$ where $w-\zeta_\Lambda(z)$ has a pole, using a local lift $z$ of the base logarithm. Otherwise $w$ would be regular outside the inverse images of the points $\Lambda/N\Lambda$ and have at each such inverse image precisely the principal part of $\zeta_\Lambda(z)$, including ramification. The differential $w\,dz$ would have strictly positive residue equal to the ramification index at each of these points and no other pole. This contradicts the residue theorem. Near a pole of $w-\zeta_\Lambda(z)$ all sufficiently large complex values are attained; in particular choose values $\bar\lambda/\mathscr A$ for infinitely many $\lambda\in N\Lambda$. One can avoid the finitely many points where pole branches collide, numerator and denominator specialize with cancellation, or the sigma frame vanishes. At the translated argument $z+\lambda$ the base point is the same and $\zeta_\Lambda(z+\lambda)=w$, so $S(z+\lambda)$ would have a pole. This proves the claim, and $R$ must be a polynomial in $v$.

Now suppose $S$ is a meromorphic solution with $S/\sigma_\Lambda^d\in\mathcal F$. It is entire by the circle argument, so write $S=\sum_{k=0}^m S_k(z)\zeta_\Lambda(z)^k$ with $S_k=\sigma_\Lambda^d R_k$, $R_k$ elliptic on some $N\Lambda$. The leading $S_m$ is itself a holomorphic theta section on that lattice: the normalized translates of $S$ by integer multiples of a nonzero period are entire and polynomial in that integer, with leading coefficient $S_m$ times a nonzero constant. Taking finite differences isolates it. In translating the drift equation, choose $\lambda\in N\Lambda$ with all $g_i\lambda\in N\Lambda$. The Gaussian multipliers in the common variable agree because $|g_i|=1$. If $m>0$, its highest-degree coefficient gives
$$
                   rS_m=\sum_i\bar g_i^m R_i S_m .                     \tag{5}
$$
The rotations are unitary for the complex mean norm of theta functions on a common sublattice. In (5) the average of $r$ vectors of the same norm equals a vector of that norm, so every summand equals $S_m$ individually. Norm zero of a difference of finite-level theta sections implies the entire function vanishes. An entire eigenfunction of a nontorsion scalar rotation has at most one Taylor monomial. No nonzero polynomial is a theta section of positive degree, by its growth under periods. This rules out $m>0$. If $m=0$, $S$ is a genuine finite-level theta section and its directed equation gives a forbidden finite rotation relation for $C$ by the cited retraction theorem. Thus there is no such rational solution.

Finally suppose $y=(B+\mathrm{constant})/\sigma_\Lambda^d$ is algebraic over $\mathcal F$. The finite-extension normalized trace $\operatorname{Tr}_{L/\mathcal F}/[L:\mathcal F]$ is independent of the finite field containing an algebraic input, by transitivity. It is $\mathcal F$-linear and commutes with every indicated rotation on algebraic meromorphic functions, since the rotation sends a finite extension isomorphically to another one over its induced automorphism of $\mathcal F$. Apply it to
$$
                  r y-\sum_i q_{g_i} R_i y=C/\sigma_\Lambda^d .
$$
The traced value lies in $\mathcal F$ and after multiplying by $\sigma_\Lambda^d$ would give a rational meromorphic solution of the directed equation, already excluded. This proves transcendence even after allowing every finite algebraic cover of the finite-level vector extensions. In particular an algebraic integral model over a fixed ring of $S$-integers of this kind cannot provide the comparison constant in (3). It remains open whether (3) is nonzero at infinitely many distinct primes.
