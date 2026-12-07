# The two complete $E_{24}$ tame coordinates on one rational distribution at all good inert primes

Use the rational curve $E':y'^2=x'^3-648$, the rational function $U$, $h=24^{1/6}$ and $a=\delta h$ from [the common unit proof, (1)–(7)](2026-12-07-one-rational-elliptic-unit-for-both-e24-tame-angles.md). The rank-two curve is $E_{24}$, rationally $3$-isogenous to $E'$. This note extends the complete tame coordinate comparison from the single class $-1\bmod72$ to every sufficiently large inert $p$, retains the fourth and coupled fifth digits, and gives a finite global rational function for the required two projections. It does not assert their failure at infinitely many primes.

## Removing the pointwise condition on the conductor

Let $p>7$ be inert in $K=\mathbf Q(\sqrt{-3})$, $q=p^2$, $M=q-1$, $\Phi=K_p$. On every such $p$ the character of [the primitive source](2026-12-07-the-native-six-torsion-lame-sum-for-e24.md) satisfies
$$
 w(p)=-1,\qquad w(-p)=1.                                          \tag{1}
$$
Indeed $\mu(p)=-1$ by $p\bmod2\delta$, the quadratic symbol on $p^2$ is trivial, and $\delta^{p-1}=-1$ in the residue field while $(p+1)/3$ is even. Thus $[-p]$ permutes $\mathcal P$ and every rotated orbit in the divisor of $U$. Matching divisors and pairing the opposite nonzero $p$-torsion points at $O$ give the exact identities
$$
 \prod_{Q\in E'[p]} U(P+Q)=U([-p]P),\qquad
 \prod_{Q\in E'[2]} U(P+Q)=\prod_{Q\in E'[\delta]}U(P+Q)=1.     \tag{2}
$$
Only the first one depends on $p$.

For the actual original global unit $u_0={}_{(5)}z_{72p}$, put $F_0=K(72p)$ and $L=K(E_{24}[p])=K(E'[p])$. Over $K$, the image on $E'[p]$ is all $\mathbf F_q^\times$ already on $p$-inertia. The kernel of the residual CM character in $\operatorname{Gal}(F_0/K)$ has order $432$. Its prime-to-$p$ averaging is the normalized global norm. The two original conjugate idempotents both factor through this norm. The completion of $L$ at its unique $p$-place is $\Phi(\pi)$, $\pi^M=p$. This is true even when the old marks of conductor $72$ require a larger unramified field. The finite Gras and class-rank inequality of [R1250, §1](../results/R1250-three-global-tame-digits-and-the-coupled-fifth-local-digit.md) applies to $u_0$ for this conductor as in [the original $E_{24}$ proof](2026-12-07-the-native-six-torsion-lame-sum-for-e24.md); no new prime divides the index of that norm when $p>7$.

Use the Lubin–Tate group for $[-p]Y=Y^q-pY$, and its strict maps to the good models, with tangent coefficient $1$ in Néron coordinates. Both strict maps are defined over $\mathbf Z_p$: the two model endomorphisms are defined there, the reductions are the $q$-power Frobenius, and the strict isomorphism is unique. The sixth root $h$ and hence the unit $a$ belong locally to $\Phi$, because cubing is bijective on $\mathbf F_p^\times$ and its square roots belong to $\mathbf F_q$. Passing from the old $E_1$ point $P_1(Y)$ to its image on $E'$ under $(x,y)\mapsto (a^2x,a^3y)$ corresponds to $P'([a^{-1}]Y)$, by its Néron tangent coefficient. At $Y=\pi$ this is exactly $P'(\langle a\rangle_{\rm T}^{-1}\pi)$, where $\langle a\rangle_{\rm T}$ denotes the Teichmüller lift of the residue of $a$. This last substitution holds at the $p$-division point. In an individual characteristic-zero Néron coefficient the original factor is still $a^{-k}$, including its principal unit.

Here is the comparison of the full pair. For $v$ on $\Phi(\pi)$ use the two operations from R1250
$$
 x(v)=(p/\pi)P_1\log v,\qquad y(v)=\phi\big((p/\pi^p)P_p\log v\big),
 \quad P_j=M^{-1}\!\sum_{\zeta\in\mu_M}\zeta^{-j}\sigma_\zeta,\quad
 \sigma_\zeta\pi=\zeta\pi,
$$
where the unramified $\phi$ fixes $\pi$. In the tame/wild CRT for the primitive class use the tame mark $p^{-1}/72$ and the actual $p$-mark determined by $72^{-1}\bmod p$. In the first projection, reindexing $b=b_0p^{-1}$ gives the old weights $-w(b)$ by (1); in the second it gives $-w(b)^{-1}$ before $\phi$. The common external normalization is $1/2592$. For the inverse Kato–Robert smoothing, its logarithmic differential at $T+z$ is the negative of the $25$ times pole term plus the $5$ times $5T+5z$ term, up to an additive constant in the scalar derivative. This constant is zero for the reduced CM differential: the two translated weights add to the corresponding expression in $\mathcal E$ by the multiplication formula, or check for the unshifted theta that the difference of the scalar derivatives is a constant and both are odd. Summing with the two CRT weights and using $w(5)=-1$ gives $25G^\pm(z)+5G^\pm(5z)$. Any constants of integration disappear under both nontrivial $p$-tame projections. This calculation may be performed over the unramified splitting field of the tame marks, followed by the global character norm above. Each complete weighted product (using integer weight coordinates) descends to $\Phi$ since arithmetic Frobenius at $(p)$ acts by $[-p]$ on the old marks and preserves the complete weights by (1).

By (6) of the common unit proof these are the two angular parts of the same negative logarithm of $U(P')^{25}U([5]P')$. The residue classes $1$ and $p\bmod M$ detect only the direct and inverse $\mu_6$ types, respectively. Both operations acquire exactly the same Teichmüller scalar under any change $\pi\mapsto\tau\pi$: for the second use $\phi(\tau^p)=\tau$. On $E'[p]$, $[5]$ likewise gives the same Teichmüller scalar in both. Hence, up to one shared unit from the primitive $p$-mark, the pair of the actual global smoothed idempotent is
$$
 -\frac{25+\langle5\rangle_{\rm T}}{2592}\,
   \langle a\rangle_{\rm T}^{-1}
       \big(x(U(P'(\pi))),\,y(U(P'(\pi)))\big).                 \tag{3}
$$
The vector on the right lies in $\mathbf Z_p^2$: $U$ and the strict parametrization on $E'$ have rational $p$-adic coefficients. This permits dropping $\phi$ on this vector only. The two original Néron coefficient rows separately still have the twist factors just described.

Write $s_p=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_{24}/\mathbf Q)$. For all sufficiently large inert $p$, the fourth-digit finite-line argument of R1252 applies without a change of local field. More explicitly, $E'[p]\simeq E_{24}[p]$ by the rational isogeny, the ordinary virtual-unit Kummer argument has one $p$-place in $L$, and at $2,3$ the fixed inertia character acts nontrivially on the residual line outside finitely many $p$. At other places away from $p$ the actual finite Selmer classes are unramified. These are the local hypotheses in addition to Rubin's finite Gras and the inert class-rank comparison. For the vector $(x,y)$ on the right of (3) one therefore has
$$
 s_p\le\min\{v_p(y),\,1+v_p((x-(1+p)y)/p^2)\}.
                                                                    \tag{4}
$$
In particular infinite whole usual primary $\Sha$ implies $x,y\in p^4\mathbf Z_p$ and $x-(1+p)y\in p^5\mathbf Z_p$. Failure of one congruence implies $s_p\le3$ and hence $\Sha(E_{24}/\mathbf Q)[p^\infty]=0$, by even usual corank, rational rank two and Cassels as in R1257. The arithmetic application of (4) is only for the complete vector.

For completeness the earlier bare single-column third-digit test also extends. The first-layer normal basis and the cyclotomic and anticyclotomic lower bounds of [R1231](../results/R1231-two-native-inert-directions-and-one-low-coefficient.md) are over any unramified field containing the tame marks. The common rank-zero partner is $E_{-3}$ at ideal conductor $18$: the complete $16$-lift distribution from $18$ to $72$ multiplies its central mass by $4$. At order-$p$ interpolation the same change permutes the common wild coordinate by $4$ and contributes a character unit. This computation works at every inert $p\nmid 6$, since both tame supports are the same. Refining the old modulus in the CRT by a rational $p$-unit likewise permutes its complete tame labels; no pointwise Frobenius condition enters R1231. Thus $h_2=h_{p+1}=0$ for the full direct row as in [the single-column proof](2026-12-07-the-single-e24-tame-coefficient-and-its-sixfold-trace.md). Cartier fixes each dyadic logarithmic differential and conjugates the two finite weights. The trace in the other step there uses the sum of the complete row over $E[p]$: (2) or the permuted old-mark distribution and zero central value give the same trace zero. The resulting conclusions $b_p\in p^2$ and $b_{q+p-1}\equiv0\bmod p$ therefore hold on all sufficiently large inert primes, and so does the single-column *third*-digit sufficient test. This argument does not erase any of the higher columns in (4).

## All digits by fixed-pole rational functions

Set $S=P'(\pi)$ and $m_T=\operatorname{ord}_T U$. For a positive multiple $j$ of $M$ let $F_j(P)$ be the rational function on $E'$ with only pole $O$, Laurent principal part exactly $Y^{-j}$ in the strict coordinate, and any fixed choice of constant coefficient. It lies in $\mathbf Z_p[x'^3]$. Indeed the strict map is odd and $\mu_6$-equivariant, $x'^3$ starts in $Y^{-6}$ with leading coefficient one, and successive integral polynomial subtractions remove every negative exponent of $Y^{-j}$. Its sole ambiguity is a constant. Write
$$
 Z_k(P)=\sum_T m_T F_{kM}(P-T) .
$$
These functions are rational over $\mathbf Q_p$, integral away from the indicated tubes, and odd, since $m_{-T}=-m_T$ and each $F_{kM}$ is even. In particular $Z_k(O)=0$.

On this complement consider $V_p(P)=U([-p]P)/U(P)^q$. It equals $1$ modulo $p$, since $U$ is defined over $\mathbf Z_p$ outside its horizontal divisor and $[-p]$ reduces to the square of $p$-Frobenius. Exclude once and for all the finitely many primes of bad vertical coefficients of $U$. For $1\le n\le5$, there is a full rational congruence
$$
 {1\over p}\log V_p(P)=-\sum_{k=1}^{n}{p^{k-1}\over k} Z_k(P)
                       \pmod {p^{n}} .                            \tag{5}
$$
To prove it, pass to the unramified splitting field of all fixed tame marks and expand at a mark $T$ in the translate of the strict $Y$. Write $U(T+P'(Y))=Y^{m_T} u_T(Y)$ with $u_T$ an integral unit. Since $m_{[-p]T}=m_T$, the ratio is
$$
 (1-pY^{-M})^{m_T}\,
   \frac{u_{[-p]T}(Y^q-pY)}{u_T(Y)^q}.
$$
The second factor is a regular power-series unit congruent to $1\bmod p$, by Frobenius on both marks and residue coefficients. Its divided logarithm is regular. The principal part of the first divided logarithm modulo $p^n$ is exactly $-m_T\sum_{k=1}^n p^{k-1}Y^{-kM}/k$; the tail vanishes for $p>7$. The principal part agrees at every possible pole. The difference between the two sides of (5) is thus regular everywhere on the proper smooth curve modulo $p^n$, where global functions are constants. To see this argument integrally, the divided logarithm modulo $p^n$ is the finite rational expansion of $\log(1+pA)/p$ on the $p$-adically completed complement. Modulo $p^n$ use its Laurent expansions at the missing disjoint étale sections; absence of negative powers extends the difference across each section. The constant vanishes at $O$, as $V_p(O)=1$ and $Z_k(O)=0$.

As $[-p]S=O$, (5) gives $p\log U(S)\equiv Z(S):=\sum_{k=1}^5p^{k-1} Z_k(S)/k\bmod p^5$. Consequently the two exact coordinates needed in (4) are recovered modulo $p^5$ by
$$
 x=\pi^{-1}P_1 Z(S),\qquad y=\pi^{-p}P_p Z(S) \pmod {p^5}.       \tag{6}
$$
The error has the stated precision even after division: in the $a$-angle, integral elements of $\Phi(\pi)$ lie in $\pi^a\mathcal O_\Phi$ for $a=1,p$. Alternatively the seven finite ghosts in R1250 (3) may be applied to the single integral series $U(P'(Y))$, retaining the same normalization (3). For each $k$, both small pushforwards of $Z_k$ vanish. Its translated pole weights are primitive in the sense $[2]_*(\operatorname{div}U)=[\delta]_*(\operatorname{div}U)=0$ by (2); summing over either kernel first leaves identical functions for each image mark with zero total multiplicity. Thus full averaging at $2$ does not yield a surviving fixed $\log 2$ scalar at any of the five orders. Which of the two explicit projections in (6) violates (4) for infinitely many $p$ remains open.