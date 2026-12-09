# R1540 — 全部普通层原质量的同一固定椭圆函数

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-ordinary-residue-masses-as-values-of-one-fixed-elliptic-function-and-the-integral-addition-kernel-at-all-depths.md)。以下保留全部证明正文。

# The ordinary residue masses as values of one fixed elliptic function and the integral addition kernel at all depths

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$. Keep the complex lattice $\Lambda=\Omega\mathcal O_K$, $A_\Lambda=\operatorname{area}(\Lambda)/\pi_{\rm circ}$, the marked conductor $M=90$, the original 648-point orbit $\mathcal A=(\ker\eta)\Omega/90$, and the weights $w_{vA}=v/6$, $A\in\mathcal A$, $v\in\mu_6$. Sum below over these $B=vA$. Their total mass is zero. Put
$$
 \begin{split}
 Z(z)&=\zeta(z)-\bar z/A_\Lambda,\qquad
 G(z)=\sum_B w_B Z(z+B),\\
 \Psi_B(w)&=\exp(-w\bar B/A_\Lambda)\frac{\sigma(w+B)}{\sigma(w)\sigma(B)},
 \qquad F(z)=\sum_B w_B\Psi_B(Mz).
 \end{split}
$$
Both $G$ and $F$ are fixed algebraic rational functions on $E$. The characters of the individual sigma quotients under lattice translation are killed by $[M]$. Their divisors and their common leading normalization at zero give descent to a fixed number field. The simple poles at the origin in the displayed sum cancel and $F(O)=\sum_Bw_B Z(B)=G(O)=0$ by the central zero of the original curve. The first nonzero coefficient of $F$ at zero has degree six. Its poles away from zero are exactly the primitive old frequencies of the finite alternating transform of the conductor-$90$ character. These facts, including the primitive Gauss sum and the nonzero absolutely convergent central-lattice series for the degree-six coefficient, are proved in [the full finite-flat Fourier formula, (3)–(4)](../notes/2026-12-09-integral-fourier-matrices-for-the-original-elliptic-traces-and-the-complete-angular-weight-of-the-quadratic-robert-test.md). In particular all poles of $F$ are $M$-torsion and at least one of them has exact additive order $M$. The functions have weight zero under $\mu_6$.

Mark an ordinary prime $\mathfrak p\mid p$ outside the fixed excluded primes. Write $\pi=\psi(\mathfrak p)$, so $\pi\bar\pi=p$ and $\pi$ has valuation one at the marking. Use the ordinary isomorphism $\iota:\widehat{\mathbf G}_m\to\widehat E$ over the completed unramified integer ring $I$ in the normalization of [the original additive and ordinary multiplicative measures, (2)–(3)](../notes/2026-12-09-the-ordinary-teichmuller-average-of-the-original-marked-elliptic-function-and-its-rank-in-fixed-cm-jet-matrices.md). Thus $G(\iota(u))$ is the additive Amice transform of the bounded measure $\mu$ on $\mathbf Z_p$. We compute its individual residue masses, including their full mark and unit factor.

## Exact connected-to-étale Fourier transform

For $\alpha=\pi^h$, $h\ge1$, use the following sign of the isogeny pairing between $P\in E[\alpha]$ and $Q\in E[\bar\alpha]$:
$$
 e_\alpha(P,Q)=\exp\big((\alpha P\bar Q-\overline{\alpha P}Q)/A_\Lambda\big).
$$
The expression on complex representatives descends and is the perfect alternating-lattice duality for the isogeny; changing a lift uses $\alpha P,\bar\alpha Q\in\Lambda$. It is compatible with the ordinary Weil pairing as
$e_{p^h}(P,Q)=e_\alpha(P,[\alpha]Q)$ on the indicated factors. Fix compatible primitive roots $\zeta_h$ of order $p^h$, and put $P_h=\iota(\zeta_h-1)$. Let $Q_h$ be the unique generator of $E[\bar\pi^h]$ with
$$
              e_{\pi^h}(P_h,Q_h)=\zeta_h^{-1}.
$$
These generators satisfy $[\bar\pi]Q_h=Q_{h-1}$ for $h\ge2$, since $P_{h-1}=[p]P_h$ and $e_{\pi^{h-1}}([p]P_h,[\bar\pi]Q_h)=e_{\pi^h}(P_h,Q_h)^p$. Equivalently if $Q_h^{\rm std}$ is chosen with the same inverse root in $e_{p^h}$, then $Q_h=[\pi^h]Q_h^{\rm std}$ and $[p]Q_h^{\rm std}=Q_{h-1}^{\rm std}$. This distinguishes the two compatible label conventions.

For every $a\bmod p^h$ one has the characteristic-zero identity
$$
         \mu(a+p^h\mathbf Z_p)
             =\bar\pi^{-h} F\big([M]^{-1}[a]Q_h\big).                \tag{1}
$$
Here $[M]^{-1}$ denotes the inverse on the full étale $p^h$-group. In particular the mass at $a=0$ vanishes at every level.

Indeed for $Q\ne O$ the meromorphic function
$\sum_{P\in E[\alpha]} e_\alpha(P,Q) Z(z+B+P)$ has its antiholomorphic part zero by character orthogonality. It equals $\alpha\Psi_Q(\alpha(z+B))$. The poles and residues agree by translation from $z=-B$; under translation by $P_0\in E[\alpha]$ the two sides acquire $e_\alpha(P_0,Q)^{-1}$. Their difference is therefore an everywhere regular elliptic function in a nontrivial character and vanishes. For $Q=O$ the unweighted distribution identity is $\sum_{P\in E[\alpha]} Z(z+B+P)=\alpha Z(\alpha(z+B))$. In the variable $z+B$ its residues and antiholomorphic terms agree on both sides; oddness kills the remaining constant. Evaluate at $z=0$. If $Q=[M]Q'$ then interchanging the two sigma arguments converts $\Psi_{MQ'}(\alpha B)$ into $\Psi_{\alpha B}(MQ')$ with phase one. Indeed the alternating exponent is the period pairing of $MB$ and $\bar\alpha Q'$, both in $\Lambda$.

Crucially $\eta(\pi)=1$. For a generator $\lambda$ of $\mathfrak p$ one has $\pi=\lambda\eta(\lambda)$ and $\eta(v)=v^{-1}$ on sixth roots of unity. It follows that multiplication by **every** $\alpha=\pi^h$ permutes the actual old orbit $\mathcal A$, separately in each weight $w_{vA}$. Hence $\sum_Bw_B\Psi_{\alpha B}(MQ')$ is the very same $F(Q')$ at all these primes and depths. In the finite Fourier inversion for the Amice transform the normalization is $1/p^h$, since $\mu(a+p^h\mathbf Z_p)=p^{-h}\sum_{j\bmod p^h}\zeta_h^{-aj}G([j]P_h)$. The above sigma identity contributes $\pi^h$, giving exactly $\bar\pi^{-h}$ in (1). The calculation uses algebraic functions and torsion values upon taking the zero-mass sum, so it transports to the marked $p$-adic place.

For $\Gamma=1+p\mathbf Z_p$ and $\langle a\rangle=a/\omega_{\rm Teich}(a)$ the genuine trivial-tame Iwasawa measure therefore has finite images
$$
 C_p\bmod \Gamma^{p^{h-1}}=
  \bar\pi^{-h}\sum_{a\in(\mathbf Z/p^h)^\times}
       F\big([M]^{-1}[a]Q_h\big)\,[\langle a\rangle]
                    \quad\text{in }I[\Gamma/\Gamma^{p^{h-1}}].       \tag{2}
$$
This is the multiplicative pushforward of the restricted measure; it includes every term in each complete Teichmüller orbit. There is no factor $1/(p-1)$ in this pushforward. Equation (1) also retains the masses which were discarded by restriction to the units.

## A uniform unit statement at all depths on a relative-density-one set

There exists a fixed integer $f\ge1$ and a finite set of exclusions, depending only on $F,E$ and their chosen field of definition, such that outside these exclusions the following is sufficient for every nonzero mass in (1) to be a unit, simultaneously for all $h$:
$$
                    p\nmid a_p(E)^f-1.                              \tag{3}
$$
To see this, take a finite Galois number field containing all zeros and poles of $F$ and all fixed marking data, and take $f$ its degree. Use good reduction for $E$ and extend its finitely many geometric points there as sections. Outside finitely many primes the zero and pole divisors of $F$ extend with the same multiplicities and disjoint supports, its scalar normalization is a unit, and the reduction is nonconstant. For example this follows by spreading the map $F:E\to\mathbf P^1$ with the fibers at zero and infinity and removing the finitely many primes of collisions or vertical content. Consequently every zero of the reduction is defined over $\mathbf F_{p^f}$. No nontrivial $p$-power point is a pole of the reduction, since all poles retain their prime-to-$p$ orders. The group $E[\bar\pi^h]$ is étale, so reduction preserves the order of every one of its points. If a nonzero such point were a zero, $\widetilde E(\mathbf F_{p^f})$ would have nontrivial $p$-torsion. Its cardinality is $1+p^f-(\pi^f+\bar\pi^f)$, which is $1-a_p(E)^f\bmod p$. This proves the assertion, since $\bar\pi$ is a unit at $\mathfrak p$.

Among split primes in any dyadic range $X\le p\le2X$ the number failing (3) is $O_f(\sqrt X)$. Write $a=a_p(E)$, an integer with $|a|\le2\sqrt{2X}$. For fixed $a$ with $a^f\ne1$, the primes in this interval dividing the nonzero $a^f-1$ number $O_f(1)$ by its size. For $a^f=1$ only $a=\pm1$ can occur. For each fixed such trace the norm equation is $4p-a^2=3b^2$ with integral $b$, since $\pi$ is an Eisenstein integer of trace $a$ and norm $p$. These two traces account for only $O(\sqrt X)$ possible $p$. Condition (3) therefore holds on a set of relative density one among split primes, with this explicit power-saving exceptional count. It is a sufficient condition; its failure need not produce a zero mass.

## The integral finite-flat tensor and the actual Taylor rank

On the connected group $E[\pi^h]$, in the multiplicative parameter $u$, the functions $U^a=(1+u)^a$, $0\le a<p^h$, are an integral basis of $I[U]/(U^{p^h}-1)$. The expansion on this group is exactly
$$
 G=\sum_{a\bmod p^h} \mu(a+p^h\mathbf Z_p)\,U^a .
$$
Hence the tensor $G(P+P')$ on the product of the two connected groups is diagonal in the two character bases, with precisely the entries (1). At primes satisfying (3) this tensor, viewed as a map from the dual of the first integral function lattice to the second, has cokernel $I$. It has one zero elementary divisor and $p^h-1$ unit elementary divisors. At every sufficiently large ordinary prime the rank defect on reduction is at most the degree of the zero divisor of $F$, independent of $p,h$.

Consider the genuine fixed Néron addition matrix of size $m$,
$$
 K_m(i,j)=[t^i v^j]G(P(t)+P(v)),\qquad 0\le i,j<m .
$$
For $m=p^h$, the special fiber of the connected group has algebra $k[u]/u^{p^h}$, which agrees in the Néron coordinate by the integral invertible parameter change. Thus on the same relative-density-one set,
$$
                      \operatorname{corank}_k K_{p^h}=1
                                \qquad\text{for all }h\ge1.          \tag{4}
$$
The integral Smith assertion above is for the finite-flat tensor. The comparison with the rectangular Taylor truncation in (4) only uses its reduction modulo $p$.

For completeness one also obtains a lower bound on the spectral support before selecting a particular tame character. If $R$ is a positive integer with $C_F R^3<p^h$ for a sufficiently large fixed $C_F$, the functions $F\circ[j]$, $1\le j\le R$, are linearly independent after evaluation on the entire étale group. Indeed over the special-fiber algebraic closure, for the largest index $j$ in a nonzero relation choose a point of exact order $Mj$ with $[j]P$ a primitive pole of $F$. Such a lift exists for the prime-to-$p$ and the ordinary étale $p$-primary parts; in particular for $h=1$ all the considered $j$ are prime to $p$. The image of $P$ under any smaller positive index cannot have additive order $M$, and cannot have order dividing $M$ either, since this would require $j$ to divide that smaller index. Thus the rational function is nonzero. Its pole degree is at most $\deg(F)\sum_{j\le R}j^2$, strictly less than $p^h$ by the choice of $C_F$. It is regular at all the $p^h$ distinct étale points, so it cannot vanish at all of them. For $h=1$ these dilations permute the nonzero points and the zero entry is identically zero. Diagonalizing the cyclic $\mathbf F_p^\times$ action over the residue algebraic closure now gives at least $\gg_F p^{1/3}$ nonzero multiplicative tame components of the mass vector.

All but the zero raw coefficient in (1) are units under (3), and a sixth-root orbit of such coefficients has sum six times its common unit value. The coefficients of the native series (2) add $(p-1)/6$ such orbits, and the total augmentation is zero even on this relative-density-one set. Determining the fourth-order zero of this particular component, and establishing infinitude for the usual primary group, remain open.
