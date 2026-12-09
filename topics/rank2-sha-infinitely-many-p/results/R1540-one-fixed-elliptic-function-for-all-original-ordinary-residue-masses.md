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


## 补证：原二阶与三阶系数的两个完整概形迹

完整补证原稿见 [来源笔记](../notes/2026-12-09-two-full-scheme-traces-on-the-ordinary-etale-kernel-for-the-second-and-third-teichmuller-coefficients.md)。以下保留全部证明正文。

# Two full scheme traces on the ordinary étale kernel for the second and third Teichmüller coefficients

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $M=90$, and $\nu=dx/(2y)$. For a sufficiently large good ordinary prime $p$ use the marked embedding of $K$ in $\mathbf Q_p$, and put $\pi=\psi(\mathfrak p)$, $\pi\bar\pi=p$, with $\pi$ a uniformizer there. Write $a_p=\pi+\bar\pi$. Use the rational function $F$ and the finite images of the genuine ordinary measure $C_p$ of [the fixed elliptic function for the ordinary residue classes, (1)–(2)](../notes/2026-12-09-the-ordinary-residue-masses-as-values-of-one-fixed-elliptic-function-and-the-integral-addition-kernel-at-all-depths.md). In particular $F$ retains all conductor-$90$ marks of $E$ and uses their original weights. It is invariant under $\mu_6$, vanishes at $O$, and has simple poles supported on the nonzero $M$-torsion. If $B$ is such a pole, write $r_B=\operatorname{res}_B F\nu$.

For a positive integer $m$ use the division function $\psi_m$ with divisor $[m]^*[O]-m^2[O]$, and put $J_m=d\log\psi_m/\nu$. Take $J_1=0$. The choice of scalar of the division function has no effect. In characteristic zero set
$$
                    h(B)=-J_{91}(B)/(90\cdot91).
$$
At these nonzero old points this also equals the original reduced zeta value $Z(B)$, by the division identity in (8) with $91$ in place of $p+1$. Set $F_0=F$. There are unique fixed rational functions $F_s$, for $s=1,2,3$, with only simple poles allowed at the same old points, whose residues against $\nu$ are $r_Bh(B)^s$, and which satisfy $F_s([v]P)=v^{-s}F_s(P)$ for $v\in\mu_6$. Their existence and the stated normalization will be proved below. All four are defined over a fixed number field. Exclude finitely many primes of bad reduction of the curve, normalized functions, and their old divisor, including those dividing $90\cdot91$.

Work over a good unramified coefficient ring $I$ containing the fixed data at the marking. In the coordinate algebra
$$
                 A=\mathcal O(E[\bar\pi]\setminus\{O\})
$$
over $I$, define
$$
       K_p=J_{p+1},\qquad W_p=(K_p^{p-1}/a_p-1)/p.                 \tag{1}
$$
This is a finite étale algebra of rank $p-1$. The function $K_p$ is a unit and $W_p$ is integral in this algebra. Write bars for reduction to its residue algebra, and take the following two traces in characteristic $p$:
$$
 T_j=\operatorname{Tr}_{(A/p)/(I/p)}
       \left(\sum_{s=0}^j {j\choose s}(-\bar W_p)^{j-s}
                         \frac{\bar F_s}{\bar K_p^s}\right),
                        \qquad j=2,3.                              \tag{2}
$$
With $X=[1+p]-1$ as Iwasawa parameter, one has
$$
               C_p(X)\in(p,X^4)\quad\Longleftrightarrow\quad
                              T_2=T_3=0.                             \tag{3}
$$
Thus a nonzero entry is a sufficient test for finiteness of the usual $p$-primary group on the original curve, by [the ordinary comparison](../notes/2026-12-09-the-exact-common-denominator-exponent-of-the-original-ordinary-moments-after-removing-the-horizontal-factors.md). Vanishing on the right determines a reduction modulo $p$. The order of the characteristic-zero series can require more precision. Formula (2) sums over the entire primitive étale kernel. All Teichmüller representatives and the higher-level points used to prove it have disappeared from the test.

## A cyclic trace in characteristic p

In this part work over the algebraic closure of the residue field. Put $\phi=[\bar\pi]:E\to E$ and $\lambda=\bar\pi\bmod\mathfrak p$, so $\phi$ is separable of degree $p$ and $\phi^*\nu=\lambda\nu$. For the proof let $P$ be the reduction of $[M]^{-1}Q_2$ with the precise pairing convention of the linked ordinary mass formula. Write $x=\phi P$ and $T=[p]P$. These two points have exact order $p$, and $T$ generates $\ker\phi$. All assertions about rational functions below are independent of this generator up to the explicit normalizations.

Let $D=\phi^*[O]$. The space of functions with poles bounded by $D$ has dimension $p$ by Riemann–Roch. The invariants of translation by $T$ in this space descend under the cyclic étale quotient and have poles bounded by $[O]$ there. They are the constants. The translation is unipotent in characteristic $p$, so the dimension of the invariant space gives exactly one Jordan block. There is a function $U$ with $U(Z+T)-U(Z)=1$. Replacing it by $(U(Z)-U(-Z))/2$ preserves this difference and makes $U$ odd. All its poles are simple, and the residues of $U\nu$ at the kernel points have the same nonzero value $d$: translation moves them transitively and $U$ is nonconstant. Put $L=U/(\lambda d)$ and $\gamma=1/(\lambda d)$. Then
$$
                   L(Z+T)=L(Z)+\gamma.
$$
The residue of $L\nu$ at each kernel point is $1/\lambda$. For a sixth root $v$, the functions $L([v]Z)$ and $v^{-1}L(Z)$ have equal principal parts at every kernel point. Oddness gives equality.

For every positive $m$ prime to $p$ there is a useful exact addition formula:
$$
            L([m]Z)=mL(Z)+m^{-1}J_m(\phi Z).                       \tag{4}
$$
Indeed the difference $L([m]Z)-mL(Z)$ is invariant under translation by $T$, and descends to a function on the target of $\phi$. Its poles are at most simple. At a nonzero target point with $[m]Y=O$, its residue against $\nu$ is $1/m$. The residue at $O$ is $1/m-m$. The factor $\lambda$ from descending a residue cancels the factor $1/\lambda$ in the residue of $L$. These are exactly the residues of $m^{-1}J_m\nu$, by the divisor of the division function. Both functions are odd and therefore their difference is zero. This also proves the formula when the residues vanish at a particular point.

Define $S_s$ on the target by
$$
           S_s(\phi Z)=\lambda^{-1}
                    \sum_{i\bmod p} L(Z+iT)^s F(Z+iT),
                              \qquad 0\le s\le3.                    \tag{5}
$$
For $s=0$ the function is $F$. To verify this with the old marking, the residue of $F\nu$ at an $M$-torsion point $B$ in its old pole support is $M^{-1}$ times the finite alternating Fourier sum of the old weights at that frequency. Multiplication by $\bar\pi$ on frequencies is adjoint to multiplication by $\pi$ on the old arguments, and $\eta(\pi)=1$. Thus $r_{\phi B}=r_B$ and the support is permuted. The two functions in (5) at $s=0$ consequently have the same poles and residues. Their values at $O$ agree: $\sum_{i\bmod p}F(iT)=0$ follows by summing the original masses in the zero residue class from level two to level one, both of whose zero masses vanish. This also gives the required identity in the residue field.

For $s\ge1$, apply (4) with $m=91$ at an old pole. Since $[91]B=B$, it gives $L(B)=h(\phi B)$. Over the old divisor, exactly one possible pole of $F$ belongs to each fiber of $\phi$, as $\phi$ permutes $E[M]$. The residue of $S_s\nu$ at the image point is consequently $r_{\phi B}h(\phi B)^s$. The only additional possible pole is $O$, of order at most $s$. The coefficient of its top order is proportional to $\sum_i F(iT)=0$, using the equal principal parts of $L$ at the kernel. Moreover $S_s([v]Z)=v^{-s}S_s(Z)$. In a local parameter linear under $\mu_6$ (for instance $-x/y$), no negative exponent strictly between $-s$ and zero has this character for $s=1,2,3$. Thus $S_s$ is regular at $O$.

The sum of the fixed algebraic numbers $r_Bh(B)^s$ vanishes in characteristic zero: it reduces to zero by the residue theorem just proved at all sufficiently large ordinary primes. There are infinitely many split primes. In characteristic zero the residue sequence for differentials with simple poles on a smooth projective curve now supplies a differential with these residues. Divide by $\nu$ and project onto the $v^{-s}$ character. The residues already have that character for the function (the pullback of $\nu$ scales by $v$), so projection preserves them. The only ambiguity was a constant function and its projection is zero. This constructs $F_s$ over a fixed number field. After spreading out, (5) equals the reduction of $F_s$ by the same uniqueness. In particular all $S_s$ are obtained from the four characteristic-zero functions specified above.

## Exact weights on every Teichmüller orbit

For $1\le r<p$, let $P_r=[r^p]P$ and $q_p(r)=(r^{p-1}-1)/p\bmod p$. The integer $r^p$ is the Teichmüller representative modulo $p^2$. Multiplication of this representative by $(1+p)^b$ gives the point $P_r+brT$, $0\le b<p$. By (4) and the translation formula,
$$
 \frac{L(P_r)}{r}=L(P)+\beta_r,\qquad
          \beta_r=\frac{J_r(x)}{r^2}+\gamma q_p(r).            \tag{6}
$$
Here and below divisions by $r$ are in the residue field. Taking $m=p+1$ in (4) at $P$ gives $\gamma=J_{p+1}(x)\ne0$. More generally taking it at $[r]P$ gives $J_{p+1}([r]x)=r\gamma$. The endomorphism induced by arithmetic Frobenius on $E[p]^{\mathrm{et}}$ acts by $a_p\bmod p$ (also by the characteristic polynomial $X^2-a_p X+p$). The function $J_{p+1}$ is defined over $\mathbf F_p$, so
$$
                        \gamma^{p-1}=a_p\bmod p.                    \tag{7}
$$

We next use the characteristic-zero étale kernel on the canonical CM model to identify the combined correction in (6), including its Fermat quotient. For any nonzero point $y$ in that kernel take an additive uniformizing representative $z_y$ on the complex curve and $Z(y)=\zeta(z_y)-\bar z_y/A_\Lambda$. This quantity is algebraic on the marked torsion. For $N=p+1$, $[N]y=y$. Logarithmically differentiating $\sigma(mz)/\sigma(z)^{m^2}$ gives $J_m(y)=m Z([m]y)-m^2 Z(y)$ whenever both arguments are regular. Consequently
$$
 K_p(y)=-p(p+1)Z(y),\qquad
 \frac{K_p([r]y)}r-K_p(y)=-p(p+1)\frac{J_r(y)}{r^2}.              \tag{8}
$$
These algebraic identities pass to the marked local field. All division functions used in (8) have integral logarithmic derivatives at the indicated nonzero étale points: their degrees are prime to $p$ and the respective kernels have disjoint reductions there. The special-fiber calculations preceding (7) show that $K_p$ is a unit everywhere on the finite étale scheme and that $K_p^{p-1}-a_p$ vanishes identically on its reduced special fiber. This proves the integrality in (1), without choosing a point for the definition of $W_p$.

For $y$ lifting $x$, equation (8) gives
$$
 \frac{(K_p([r]y)/K_p(y))^{p-1}-1}{p}
        \equiv q_p(r)+\frac{J_r(x)}{r^2\gamma}
                         =\beta_r/\gamma\pmod p .
$$
In fact $K_p([r]y)/(rK_p(y))=1-p(p+1)J_r(y)/(r^2K_p(y))$, and $-(p-1)(p+1)\equiv1\bmod p$. Multiplying by $K_p(y)^{p-1}/a_p\equiv1$ proves the exact relation
$$
                       \bar W_p([r]x)-\bar W_p(x)=\beta_r/\gamma .
                                                                       \tag{9}
$$

It remains to insert these identities into the original group ring. For $Z=P_r+brT$ one has $b=L(Z)/(r\gamma)-L(P)/\gamma-\beta_r/\gamma$. By (9) this becomes
$$
 b=\frac{L(Z)}{\bar K_p([r]x)}-\bar W_p([r]x)+c,
                  \qquad c=\bar W_p(x)-L(P)/\gamma .
$$
For this fixed $r$ the $p$ choices of $b$ run through the whole fiber at $[r]x$. Equation (5) calculates the sum of each power of $L(Z)$ against $F(Z)$. Summing over all $r$ therefore gives the raw $j$th power moment $\sum_{r,b} b^j F(P_r+brT)=\lambda\sum_{i=0}^j\binom ji c^{j-i}T_i$, with $T_0,T_1$ given by the same trace expression as in (2). The finite image of $C_p$ has the additional unit factor $\bar\pi^{-2}$ and uses the binomial coefficients $\binom bj$ for its $X^j$ coefficients. All these normalizations are units or lower-triangular basis changes for $j\le3$. The two lowest moments of $C_p$ vanish by the unconditional rank-two zero, as in [the ordinary moment criterion](../notes/2026-12-09-the-exact-common-denominator-exponent-of-the-original-ordinary-moments-after-removing-the-horizontal-factors.md), so $T_0=T_1=0$. This gives (3); if $T_2=0$ the cubic coefficient reduces to $\bar\pi^{-2}\lambda T_3/6$, and the quadratic coefficient always reduces to $\bar\pi^{-2}\lambda T_2/2$. Passing to the quotient at level two retains all degrees below four modulo $p$, since $(1+X)^p-1=X^p$ there.

The four characteristic-zero functions in (2) have fixed old pole divisors. The remaining inputs are the primitive étale kernel, its full algebra trace, and the first $p$-adic digit of the single division logarithm in (1). Infinitude would follow if either trace in (2) were nonzero for infinitely many ordinary primes. This nonvanishing has yet to be proved.
