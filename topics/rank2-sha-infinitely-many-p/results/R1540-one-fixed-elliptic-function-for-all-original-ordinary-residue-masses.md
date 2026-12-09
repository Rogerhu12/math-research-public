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


## 补证：线性次数 CM 返回核与真实 Frobenius 差

完整补证原稿见 [来源笔记](../notes/2026-12-09-a-cm-isogeny-of-degree-linear-in-p-for-the-full-ordinary-scheme-traces.md)。以下保留全部证明正文。

# A CM isogeny of degree linear in p for the full ordinary scheme traces

Let $E:y^2=x^3+c$, $c=225$, $M=90$, and keep the ordinary marking, differential $\nu$, four fixed functions $F_s$ and finite étale coordinate algebra $A$ from [the two complete Teichmüller scheme traces](../notes/2026-12-09-two-full-scheme-traces-on-the-ordinary-etale-kernel-for-the-second-and-third-teichmuller-coefficients.md). Put $p=\pi\bar\pi$, $a_p=\pi+\bar\pi$, with $\pi$ a uniformizer at the marking. Work at sufficiently large good ordinary primes. Denote by $Z$ the reduced Weierstrass zeta function of the original CM lattice. At the fixed old simple poles $B$ the residues against $\nu$ of $F_s$ are $r_BZ(B)^s$, and $F_0=F$. All four are regular at the origin, with $F(O)=0$.

For an Eisenstein integer $b$ of odd norm let $\psi_b$ be a division function with divisor $[b]^*[O]-N(b)[O]$, and let $J_b=d\log\psi_b/\nu$. The divisor is principal since its finite kernel has odd order. The logarithmically differentiated equianharmonic sigma quotient gives
$$
               J_b(z)=b Z(bz)-N(b)Z(z).
$$
For completeness the quotient $\sigma(bz)/\sigma(z)^{N(b)}$ has constant translation multipliers: the terms linear in $z$ cancel by CM and $G_2^*=0$. Its logarithmic derivative is elliptic, with the displayed residues and oddness, hence agrees with that of the algebraic division function. Its possible constant difference is zero by oddness. This suffices without fixing a scalar of the quotient.

Choose $k\in\{90,180\}$ such that $\alpha=1+k\bar\pi$ is a unit at the marking. At most one of the two choices can fail for $p>5$. Then $(\alpha,90\bar\pi)=1$ and $N(\alpha)$ is prime to $p$. It is odd and
$$
          N(\alpha)=1+k a_p+k^2p=O(p).
$$
The fixed implied constant is uniform in $p$. Define the rational function
$$
                H(z)=\frac{\bar\pi}{k\alpha}J_\alpha(z).
$$
It is integral away from its pole divisor at the marked good prime. Indeed $[\alpha]$ is étale there on the smooth model and the normalized logarithmic derivative of its division function is integral at sections disjoint from the kernel. The scalar is a local unit. The element $\alpha$ is one on the old $M$-torsion and on $E[\bar\pi]$. Hence on all the nonzero points of both groups one has the exact characteristic-zero equality
$$
                          H(y)=-p Z(y).                              \tag{1}
$$
On $A$ the old $K_p=J_{p+1}$ is $(p+1)H$. Therefore $H$ is a unit in $A$ and $W_H=(H^{p-1}/a_p-1)/p$ is integral there. The reduction of $W_H-W_p$ is a constant, since $(p+1)^{1-p}$ is one modulo $p$ and $K_p^{p-1}/a_p$ is one modulo $p$. After the two lower moments have vanished, such a common shift preserves the quadratic test and, on its zero locus, the cubic test. Reduction of $H^{-s}$ on $A$ agrees with the reduction of $K_p^{-s}$.

## A trace identity for all four old functions

With the unnormalized function-field trace for $[\alpha]$, for $s,j\ge0$, $s+j\le3$, one has in characteristic zero
$$
               \alpha^{-1}\operatorname{Tr}_{[\alpha]}(H^jF_s)
                            =(-p)^jF_{s+j}.                           \tag{2}
$$
First $\operatorname{Tr}_{[\alpha]}F=\alpha F$. Indeed the individual terms $\Psi_B(Mz)$ defining $F$ have nontrivial characters under translations by $E[M]$. Trace preserves each such character since $\alpha=1\bmod M$. Its trace has the same poles and residues as $\alpha\Psi_B(Mz)$: the pole supporting the origin in the output has just one pole in its fiber, and translation gives all the others. The difference is a regular function in a nontrivial character. Consequently $\sum_{S\in E[\alpha]}F(S)=\alpha F(O)=0$.

For the other entries of (2), the old poles are mapped identically and their residues, after division by $\alpha$, are $r_B Z(B)^s H(B)^j$. These agree with the right side by (1). The only other possible pole in the trace is $O$, of order at most $j$. The function has character $v^{-(s+j)}$ under each $v\in\mu_6$. For $s>0$, $s+j\le3$ rules out every negative exponent in that range. For $s=0$ and $j>0$ only order $j$ is possible. The nonzero points in $E[\alpha]$ all have the same simple-pole residue for $H\nu$. The possible different residue at $O$ contributes nothing to this leading term because $F(O)=0$. Its coefficient is therefore zero by the preceding kernel sum. All remaining cases of (2) have nontrivial character, so equality of principal parts gives equality of functions. This calculation retains the original old character and the complete pole divisor of $F$.

## A single return kernel contains every required residue

For $j=2,3$ form the characteristic-zero function
$$
 g_j=\frac{H^{p-1}}{a_p}
       \sum_{s=0}^j{j\choose s}
        \left(\frac{1-H^{p-1}/a_p}{p}\right)^{j-s}
                  F_sH^{-s}.                                        \tag{3}
$$
This expression is polynomial in $H$ with coefficients in the fixed functions, since $p-1\ge j$. In particular the moving zero divisor of $H$ introduces no poles. On $A$ all terms are integral, and the factor in front is one modulo $p$. Thus testing both $\operatorname{Tr}_A g_j$ modulo $p$ gives exactly the simultaneous test in (2)–(3) of the linked comparison.

Apply the residue theorem to $g_j\,d\log\psi_{\bar\pi}$. At the nonzero points of $E[\bar\pi]$ its residues sum to $\operatorname{Tr}_A g_j$. At an old pole $B$, the residue of $g_j\nu$ is exactly
$$
         r_B\frac{H(B)^{p-1}}{a_p}
          \left(-\frac{H(B)^{p-1}}{p a_p}\right)^j.                 \tag{4}
$$
In fact $Z(B)=-H(B)/p$, and the binomial sum in (3) evaluates to the indicated power. If $H(B)=0$ this same identity holds polynomially, using the positive exponents $p-1-s$. Since $Z(B)$ is integral outside a fixed finite set, (4) has valuation at least $(j+1)(p-1)-j$. The additional factor $J_{\bar\pi}(B)$ is integral: $B$ has order prime to $p$, and the primitive divisor of the separable isogeny at this place is disjoint from its reduction. All other poles are in $E[\alpha]$, including the origin. We obtain
$$
 \operatorname{Tr}_A g_j\equiv
         -\sum_{S\in E[\alpha]}
             \operatorname{res}_S(g_j\,d\log\psi_{\bar\pi})
                                       \pmod p .                     \tag{5}
$$
The sum on the right is integral as a whole by the exact residue theorem and (4). Its individual residues are taken in characteristic zero before reduction of the sum. The whole kernel has $O(p)$ geometric points. The precision-$p$ reduction of the original test is still applied after the complete weighted trace. In particular the high powers and the explicit divisions by $p$ in (3) must be retained.

## The second-kind Frobenius term

Write $\varphi=[\pi]$, the canonical Frobenius lift of this ordinary CM reduction; its reduction on $E/\mathbf F_p$ is the $p$-power Frobenius under the chosen convention for $\psi$. On the formal completion of the open curve with $O$ removed the rational function $\Phi_\pi=J_\pi/p$ is integral. To check the division, normalize $\psi_\pi$ by a scalar to have zero vertical valuation. Its whole horizontal divisor meets the special fiber only at $O$ since the kernel of $[\pi]$ is connected. It is a unit on the formal completion in question. Its reduction is a unit on the affine elliptic curve minus one point and therefore constant by the degree of a principal divisor. Thus $d\log\psi_\pi$ is divisible by $p$ on this open formal scheme.

Differentiation gives $d\Phi_\pi=x\nu-\bar\pi^{-1}\varphi^*(x\nu)$. Its reduction is the unique odd primitive of $x\nu$ with pole order at most $p$ at $O$. The degree bound follows by extending the disjoint generic function and its poles using the relative effective divisor $[\pi]^*[O]$: its special fiber is $p[O]$, and the now integral rational function times this divisor has no other horizontal or vertical poles. A difference of two such primitives would be in $k(E)^p\cap L(p[O])=k$, and oddness kills the constant. Explicitly, with $b=(p-1)/6$, this reduction is the following finite polynomial:
$$
 R_p=\sum_{i=0}^{b-1}d_i x^{3i+2}y,\qquad
 d_0=(4c)^{-1},\qquad
 d_{i+1}=-\frac{6i+7}{(6i+10)c}d_i
                        \quad(0\le i<b-1).                          \tag{6}
$$
Indeed differentiation of $x^l y$ gives $((2l+3)x^{l+2}+2lc x^{l-1})\nu$. The lowest term gives $x\nu$, the consecutive terms cancel, and the last coefficient of the higher power is $6b+1=p$.

The division identities give a global characteristic-zero relation
$$
 H(\varphi z)-\bar\pi H(z)
       =\frac{\bar\pi^2}{k}
                (\Phi_\pi(\alpha z)-\bar\alpha\Phi_\pi(z)).         \tag{7}
$$
This follows by substituting $H(z)=(\bar\pi/k)(Z(\alpha z)-\bar\alpha Z(z))$ and $Z(\pi z)-\bar\pi Z(z)=J_\pi(z)/\pi$. In particular on $A$, where $\alpha z=z$, one has $H(\varphi z)=\bar\pi H(z)-p\bar\pi\Phi_\pi(z)$. Let $\delta_\varphi H=(H^p-H\circ\varphi)/p$ on this finite étale algebra. It is integral since $H$ and $\varphi$ are defined over the marked $\mathbf Q_p$ and the reduction of $\varphi$ is Frobenius. Substitution in (1) of the linked trace formula yields the exact expression on $A$
$$
        W_H=\frac{\delta_\varphi H}{a_p H}
                 -\frac1{a_p\bar\pi}
                 -\frac{\bar\pi\Phi_\pi}{a_p H}.                     \tag{8}
$$
In (8) the reduction of the last numerator is the explicit primitive (6). Equation (7) also gives a relation on the special-fiber function field,
$$
          \bar H^{\,p}-(\bar\pi\bmod p)\bar H
               =\frac{(\bar\pi\bmod p)^2}{k}
                            (R_p\circ[\alpha]-R_p),
$$
where $\bar\alpha\equiv1\bmod\mathfrak p$. Recovering $\delta_\varphi H$ requires the lift in (7), since this last equation alone has only residue-field precision. Neither (2) nor (5) evaluates that next digit across primes. Nonvanishing of one of the original traces for infinitely many ordinary primes remains open.


## 补证：原完整迹的两位 Frobenius 与六次商系数式

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-two-ordinary-angular-traces-on-a-sextic-quotient-using-the-canonical-frobenius-lift-modulo-p-squared.md)。以下保留全部证明正文。

# The two ordinary angular traces on a sextic quotient using the canonical Frobenius lift modulo p squared

Continue to use the complete conductor-$90$ functions $F_s$, $0\le s\le3$, for $E:y^2=x^3+225$ and the scheme-trace test for the actual trivial Teichmüller component $C_p$. We give an explicit two-digit computation on a quotient of degree $(p-1)/6$. The only division functions needed to evaluate its inputs are those of multiplication by the integer $a_p$ on one fixed model, where $|a_p|\le2\sqrt p$. The two-digit Frobenius has an explicit finite binomial-sum expression. The Fermat quotient in its integration constant cancels on the model used below.

We use the characteristic-zero functions, full trace and normalization of [the quadratic and cubic scheme traces](../notes/2026-12-09-two-full-scheme-traces-on-the-ordinary-etale-kernel-for-the-second-and-third-teichmuller-coefficients.md) and [the CM isogeny and its Frobenius identity](../notes/2026-12-09-a-cm-isogeny-of-degree-linear-in-p-for-the-full-ordinary-scheme-traces.md). All primes are sufficiently large, good and split in the CM field at the fixed marking. Take a completed unramified integer ring $I$ containing the fixed algebraic data. All integral algebra formulas below can be base changed to this ring.

## Carrying the original test to the model with constant one quarter

Let $E_0:Y^2=X^3+c$ with $c=1/4$, and choose the fixed positive algebraic $r$ with $r^6=900$. The map $i_r:(X,Y)\mapsto(r^2X,r^3Y)$ identifies $E_0$ with $E$. Set
$$
                    F_s^0=r^{-(s+1)} i_r^*F_s .
$$
These are fixed functions with the complete transferred marking of $E$. Write $\pi_0,\bar\pi_0$ for the Frobenius and its conjugate on $E_0$, with $\pi_0$ a uniformizer, and $a=\pi_0+\bar\pi_0$. The Frobenius elements of the two sextic twists differ by a sixth root of unity: under $i_r$ the Galois action picks up the automorphism determined by the ratio of two Galois conjugates of $r$. More explicitly, if $\sigma$ is the unramified arithmetic Frobenius of the coefficient field and $u=\sigma(r)/r\in\mu_6$, then $\sigma(i_r)=i_r\circ[u^{-1}]$ in the identification $[v](X,Y)=(v^{-2}X,v^{-3}Y)$. Thus $\pi_E=u^{-1}\pi_0$ and $\bar\pi_E=u\bar\pi_0$. In particular the marked étale kernels agree, and $u\equiv r^{p-1}\bmod p$. This accounts for the possibly nontrivial Frobenius on the scaling factor. The differential pulls back by $r^{-1}$ and the reduced zeta value on the original curve pulls back by the factor $r$. The latter follows from scaling its CM lattice and the definition $\zeta(z)-\bar z/A_\Lambda$. Thus the unit $H=-pZ$ on the primitive étale kernel pulls back to $r H_0$ with $H_0=-pZ_0$ in the new normalization.

Let $a_E=a_p(E)$. Both $H_0^{p-1}/a$ and $H^{p-1}/a_E$ are one modulo $p$ by the ordinary scheme calculation; the proof there that the nonzero $p$-torsion gives a nonzero additive character for $-pZ$ uses only the isogeny and the differential, hence applies to the normalized model as well. In particular $r^{p-1}a/a_E\equiv1\bmod p$. Changing the model changes the first digit $(H^{p-1}/a_E-1)/p$ by an additive constant modulo $p$, while all the quotients $F_s/H^s$ acquire the same factor $r$. Since the zeroth and first traces vanish, the quadratic trace is multiplied by $r$. When it vanishes, the cubic trace is multiplied by $r$ as well. The simultaneous criterion with these transferred functions therefore reads the original curve. It uses no rank assertion or substituted toric character for $E_0$.

In the rest of the proof put $b=(p-1)/6$, and let $D$ denote differentiation against $dX/(2Y)$. Work on the primitive étale kernel of $[\bar\pi_0]$. There $[\pi_0]P=[a]P$ in characteristic zero. Write $J_m=d\log\psi_m/(dX/(2Y))$ for the integral multiplication division logarithm, with $J_{-m}=J_m$. Substituting $Z_0([a]P)=a Z_0(P)+J_a(P)/a$ into the CM division logarithm proves exactly
$$
         H_0(P)=-\bar\pi_0^{2}\Phi(P)
                          +\frac{\bar\pi_0}{a}J_a(P),\qquad
                       \Phi=J_{\pi_0}/p .                            \tag{1}
$$
Here $a$ is a nonzero integer prime to $p$. At this precision $\bar\pi_0\equiv a-p/a\bmod p^2$. We next compute both $\Phi\bmod p^2$ and the kernel on which to apply (1).

## Both digits of the second-kind primitive

The rational function $\Phi$ is integral on the completion of $E_0\setminus\{O\}$ along its special fiber. In fact the zeros of the primitive division function $\psi_{\pi_0}$ specialize to $O$, and after scalar normalization its reduction on the complement is a regular unit, hence constant. Logarithmic differentiation gives the factor $p$. On this open formal curve one has
$$
                D\Phi=X-(\pi_0/\bar\pi_0)X\circ[\pi_0].
$$
Take the following specified $p$-integral lift of its reduction:
$$
 R=\sum_{i=0}^{b-1} d_i X^{3i+2}Y,\quad d_0=(4c)^{-1},\quad
 d_{i+1}=-\frac{(6i+7)d_i}{(6i+10)c}\quad (0\le i<b-1).
$$
The coefficients in this formula are rational. The reduction assertion follows either from the previous Frobenius calculation or directly from $DR=X+p d_{b-1}X^{(p+1)/2}$ and the fixed pole bound $p[O]$ of $\Phi$ after reduction. An odd primitive with this bound is unique, since two primitives differ by a $p$th power and $L([O])$ consists of constants.

The integral function $(\Phi-R)/p$ reduces to an odd rational function $V$ whose only pole is $O$ of order at most $2p-1$. To verify the bound before any differential is integrated, take the relative divisor $p[O]+([\pi_0]^*[O]-[O])$. In characteristic zero it bounds all poles: $R$ has pole order $p$ at $O$ and $\Phi$ has at most one simple pole at each of the other $p-1$ connected-kernel points. The function divided by $p$ has no vertical pole because it is integral at the generic point of the special fiber. On the smooth model, the horizontal divisor bound therefore extends; the whole bounding divisor specializes to $(2p-1)[O]$. Reduction of its differential gives
$$
                     DV=-d_{b-1}X^{(p+1)/2}-a^{-2}X^p.             \tag{2}
$$
The right side uses $X\circ[\pi_0]\equiv X^p$ and $\pi_0/\bar\pi_0=p/\bar\pi_0^2$. Again any ambiguity has to be in $k(E_0)^p\cap L((2p-1)[O])=k$, and oddness excludes it. Explicitly $V=\sum_{i=b}^{2b-1}e_i X^{3i+2}Y$, with coefficients in the residue field. One starts at $e_b=-d_{b-1}/((6b+4)c)$ and follows the same recurrence as for $d_i$ through $i=2b-1$. To see this, the $\mu_6$ character is $-1$ and the odd polynomials with this pole bound are spanned by $X^{3i+2}Y$, $0\le i<2b$. Differentiating and matching successively the coefficients of $X^{3i+1}$ gives the stated recurrence and zero entries below $b$. None of the denominators $6i+4$ in this range vanishes modulo $p$. Existence proved above gives the last coefficient of (2). Thus on the affine completion
$$
                        \Phi\equiv R+pV\pmod {p^2},                  \tag{3}
$$
where any lifts of the coefficients of $V$ give the same result.

## The Frobenius coordinate and its exact integration constant

Write $\varphi=[\pi_0]$. The first coordinate of this canonical lift of Frobenius is even. Hence its expansion on the open formal curve takes the form
$$
                     X\circ\varphi=X^p+p M(X)\pmod{p^2}.
$$
The reduction $M$ is a polynomial in $X$ of degree at most $2p-1$. Indeed the numerator of the difference has possible poles of order $2p$ at $O$ and at most two at each of the other $p-1$ points of $\ker[\pi_0]$. Division by $p$ is integral away from that cluster by the Frobenius congruence. The relative divisor specializes to $(4p-2)[O]$, and an even rational function with this bound and no other poles is a polynomial of the stated degree. Since $D(X\circ\varphi)=2\pi_0(Y\circ\varphi)$, ordinary polynomial differentiation gives
$$
               M'(X)=a^{-1}(X^3+c)^{(p-1)/2}-X^{p-1}.               \tag{4}
$$
Put $h=(p-1)/2$ and $d=(p-1)/3$. The coefficient of $X^{p-1}$ on the right of (4) must be zero; equivalently $a\equiv{h\choose d}c^{h-d}\bmod p$. This gives the usual Hasse coefficient in the same convention as the Frobenius endomorphism. The $\mu_3$ character excludes a constant term in $M$. Its only undetermined term after integrating (4) is a multiple of $X^p$. Define
$$
 P(X)=a^{-1}\sum_{0\le i\le h,\ i\ne d}
                       {h\choose i}c^{h-i}\frac{X^{3i+1}}{3i+1}.
$$

To evaluate this last coefficient, the same calculation works for any fixed nonzero rational $c$ of good reduction. Take a nonzero point of order two with coordinate $X_B^3=-c$. Frobenius permutes the three such coordinates, so $X(\varphi B)/X_B$ is a third root of unity. Its reduction equals the reduction of $X_B^{p-1}$. The unit $X(\varphi B)/X_B^p$ is therefore one modulo $p$, and its cube is $(-c)^{1-p}$. It follows that
$$
     M(X_B)/X_B^p=-q_p(c)/3\pmod p,\qquad
                      q_p(c)=(c^{p-1}-1)/p\bmod p .
$$
The binomial coefficient in (4) and $X_B^3=-c$ give
$$
          P(X_B)/X_B^p=(H_d-H_{h-d})/3\pmod p ,
$$
where $H_i=\sum_{l=1}^i l^{-1}$. Indeed expanding
$\sum_{i=0}^h(-1)^i{h\choose i}/(z+i)=h!/(z(z+1)\cdots(z+h))$
at $z=-d$ gives its finite constant term $(-1)^d{h\choose d}(H_d-H_{h-d})$. This proves that $[X^p]M=-(q_p(c)+H_d-H_{h-d})/3$.

For clarity $H_d-H_{h-d}=2q_p(2)$ here. In fact it equals $\sum_{i=1}^{2b}(-1)^{i-1}/i$. Filtering the multiples of three in $\sum_{i=1}^{p-1}(-1)^i/i$ expresses the latter alternating partial sum as $-L_p(-1)-L_p(-\omega)-L_p(-\omega^2)$, where $L_p(z)=\sum_{i=1}^{p-1}z^i/i$ and $\omega^2+\omega+1=0$. The integral binomial formula $L_p(z)\equiv(1-z^p-(1-z)^p)/p$ gives zero for the last two values because $1+\omega=-\omega^2$ and $p=1\bmod6$. It gives $-L_p(-1)=2q_p(2)$. Thus $c=1/4$ cancels the coefficient in question exactly. In this model the true two-digit first coordinate is
$$
                        X\circ\varphi=X^p+pP(X)\pmod{p^2}.          \tag{5}
$$
On the locus $Y\ne0$ modulo $p$ the second coordinate follows uniquely by solving the curve equation with reduction $Y^p$:
$$
 Y\circ\varphi=Y^p+p\,
 \frac{3X^{2p}P(X)+(X^{3p}+c-(X^3+c)^p)/p}{2Y^p}\pmod{p^2}.       \tag{6}
$$
The displayed divided polynomial has $p$-integral coefficients. Its constant term uses the same rational $c$ at numerator and denominator; all mixed binomial coefficients are divisible by $p$.

## A trace of degree (p minus one) divided by six

The required primitive scheme over $I/p^2$ is given on the complement of $O$ by $[a]P=\varphi P$. In characteristic zero this equality is $[\bar\pi_0]P=O$. Its kernel extends as a finite étale group of rank $p$ over $I$ since this isogeny has unit differential. The equations with (5) and (6) therefore give its exact reduction modulo $p^2$. One works on the open set where the second coordinate and the denominators of $[a]$ are units; this includes every nonzero point of the étale kernel since $p$ is odd and $a$ is a $p$-unit. No missing points on the complementary locus can belong to the primitive scheme. In particular the equation involving $Y$ preserves the sign of the Frobenius eigenvalue. The coordinates of $[a]$ can be obtained by ordinary integral multiplication on this fixed curve; $a$ is also the unique Hasse-congruent integer in $[-2\sqrt p,2\sqrt p]$ for $p>16$.

In this algebra define $H_0$ by (1) and (3) through precision $p^2$, and let $W_0=(H_0^{p-1}/a-1)/p$ through precision $p$. Both reductions are well defined by the unit and divisibility assertions above. The $\mu_6$ action on the primitive scheme is free: a fixed point of a nonidentity sixth root would have order supported above $2$ or $3$. Its quotient is finite étale of rank $b=(p-1)/6$. The coordinate $S=X^3$ separates the orbits also on the special fiber; the quotient map $E_0\to E_0/\mu_6$ is unramified there and its branch points have orders prime to $p$. Consequently the algebra of the quotient over $I/p^2$ is generated by $S$, for instance by applying Nakayama to its powers through degree $b-1$ using the distinct special-fiber values. These claims refer to the primitive étale factor of the equalizer above.

Both $W_0$ and $F_s^0/H_0^s$ are invariant under the six rotations. It follows that each full trace on the normalized model is exactly **six times** the trace on the $S$-algebra of rank $b$ of the same expression
$$
          \sum_{s=0}^j{j\choose s}(-W_0)^{j-s}F_s^0/H_0^s
                              \pmod p,\qquad j=2,3.
$$
Explicitly, let $D_b(S)$ be the monic defining polynomial of the quotient and $f_j(S)$ the representative of the displayed invariant in its reduction modulo $p$. The full trace is $6[S^{b-1}]\big(f_j(S)D_b'(S)\bmod D_b(S)\big)$ in the residue field: interpolation at the distinct roots shows that the leading coefficient of the remainder of $f_j D_b'$ is the sum of the $f_j$-values. The exact original criterion is simultaneous vanishing for these two indices, using the two unconditional lower zeros as in the linked proof. This reduces both Witt digits to finite arithmetic with the fixed old functions, $p$, $a$ and the normalized model. It removes the moving complex-multiplication division functions from the computation while keeping the complete elliptic addition by the integer $a$ and the entire finite-scheme trace. A proof of nonvanishing across infinitely many ordinary primes is still required.


## 补证：有限 sigma 截断给出的原两系数完整式

完整补证原稿见 [来源笔记](../notes/2026-12-09-a-finite-sigma-expansion-for-the-etale-kernel-polynomial-and-the-two-complete-ordinary-angular-coefficients.md)。以下保留全部证明正文。

# A finite sigma expansion for the étale kernel polynomial and the two complete ordinary angular coefficients

Let $E_0:Y^2=X^3+c$ with $c=1/4$. Use the fixed transferred functions $F_s^0$ of [the two-digit ordinary comparison](../notes/2026-12-09-the-two-ordinary-angular-traces-on-a-sextic-quotient-using-the-canonical-frobenius-lift-modulo-p-squared.md), including the original $648$-point marking of $E:y^2=x^3+225$. Write $D$ for derivative against $dX/(2Y)$, $p=6b+1$ for the good ordinary study prime, $\pi_0,\beta=\bar\pi_0$ for the marked CM Frobenius and its conjugate, and $a=\pi_0+\beta$. Thus $\beta$ is the $p$-adic unit root of $B^2-aB+p=0$. The previous comparison reduces the native condition $C_p(X)\in(p,X^4)$ to two complete traces on the primitive étale group $E_0[\beta]\setminus\{O\}$, transferred to $E_0$ with their actual old character. Here we give both traces by finite coefficient formulas. All terms of these formulas are determined by fixed functions and their first $b$ series coefficients.

## The primitive divisor polynomial through two digits

Let $S=X^3$. The orbits of the sixth roots on the primitive étale group in characteristic zero consist of six points each. Let $D_b(S)$ be the monic polynomial of degree $b$ whose roots are their $S$-coordinates. Its distinct roots on reduction were established in the linked comparison. The polynomial admits an explicit truncated expansion with no division-point inputs.

Use the uniformization $X=\wp(z),Y=\wp'(z)/2$ and the formal parameter $u=X^{-1/2}=z+O(z^7)$. Write $t=u^6$ and define
$$
 \begin{split}
 d(t)&=(1+ct)^{-1/2}=\sum d_i t^i,\
 V(t)&=\sum_{i\ge0}\frac{d_i}{6i+1}t^i,\
 U(t)&=-\sum_{i\ge0}\frac{d_i}{6i-1}t^i,\
 B(t)&=\exp\left(\sum_{i\ge1}
                    \frac{[t^i](U(t)d(t))}{6i}\,t^i\right).
 \end{split}                                                        \tag{1}
$$
In fact $dz/du=d(t)$ since $Y=-u^{-3}\sqrt{1+ct}$, and $z=uV(t)$. Integrating $d\zeta/du=-u^{-2}d(t)$ gives $\zeta(z(u))=u^{-1}U(t)$. Differentiating $\log(\sigma(z(u))/u)$ gives precisely the last formula, including the zero constant of the logarithm by $\sigma'(0)=1$. Hence $B(t)=\sigma(z(u))/u$.

Define the unit series $g(t)$ with constant one by the triangular equation
$$
                      g(t)V(\beta^6t g(t)^6)=V(t).
$$
Equivalently $\beta u g(t)$ is the formal parameter of $[\beta]P(u)$. Then exactly in characteristic zero
$$
 t^bD_b(t^{-1})=
          g(t) B(\beta^6 t g(t)^6) B(t)^{-p}.                        \tag{2}
$$
To see this, the quotient $\sigma(\beta z)/\sigma(z)^p$ is elliptic. The linear and constant exponential multipliers under a period cancel since its quasi-period is its conjugate divided by the lattice area constant and $N\beta=p$. The remaining sign also cancels: the odd-norm $\beta$ acts invertibly modulo $2$ on the lattice, preserving the sign which distinguishes the zero vector modulo $2$ from all the nonzero vectors. The divisor of the quotient is $[\beta]^*[O]-p[O]$. Its leading coefficient at $O$ in the additive parameter is $\beta$. Thus it equals $\beta D_b(X^3)$, since $S^b$ has pole order $p-1$ and leading coefficient one. Substituting the parameter $u$ gives (2).

Only powers through $t^b$ are used. The coefficients of $B$ in this range are $p$-integral by (1), since $6i-1<p$, $i<p$, and the factorials in the exponential have unit denominators. In $V$, the only potentially nonintegral coefficient is the top one $d_b/p$. In the recursion for $g$ it occurs only in $(1-\beta^{p-1})d_b/p$, which is integral. Consequently two digits of the monic $D_b$ are given by (1)–(2) using $\beta$ only modulo $p^3$; taking $\beta\equiv a-p/a-p^2/a^3\bmod p^3$ suffices. The trace $a$ itself is fixed by its Hasse congruence and the Weil bound, as in the linked comparison.

## Recovering the division logarithm from the same polynomial

Put $J=X^2Y$, $P(S)=S^4(S+c)^3$, so $J^6=P(S)$. For every nonzero point $y$ of $E_0[\beta]$ the quantity $H_0(y)=-p Z_0(y)$ of the original comparison has the exact formula
$$
 H_0(y)=J(y)L_b(S(y)),\qquad
 L_b(S)=3\frac{D_b''(S)}{D_b'(S)}
                      +\frac{7S+4c}{2S(S+c)}.                       \tag{3}
$$
Primes here denote ordinary polynomial derivatives. Indeed at a simple zero $z_y$ of $\psi_\beta(z)=\sigma(\beta z)/\sigma(z)^p$, its second coefficient divided by its first derivative is
$$
              \frac{D^2\psi_\beta(y)}{2D\psi_\beta(y)}
                   =\beta\overline{\beta z_y}/A_\Lambda
                       -p\zeta(z_y)=-p Z_0(y).
$$
The first contribution comes from translating the sigma numerator away from the period $\beta z_y$. In the algebraic parameter, $DS=6J$ and $DJ=X(7S+4c)$, so differentiation of $D_b(S)$ twice gives (3). In particular the true $H_0$ is recovered from the already computed étale polynomial. Formula (3) is taken at its simple roots, where $S$, $S+c$ and $D_b'$ are units after reduction. The earlier nonzero additive character on $E_0[\beta]$ shows $L_b$ is also a unit on the primitive quotient.

For $s=0,1,2,3$ set $R_s(S)=F_s^0/J^s$. These are fixed rational functions in $S$: the numerator has character $v^{-s}$ and $J$ has character $v^{-1}$. On the primitive quotient they are regular at every sufficiently large ordinary prime. In the free algebra $(I/p^2)[S]/D_b(S)$ define
$$
       W=\left(P(S)^b L_b(S)^{p-1}/a-1\right)/p\pmod p.             \tag{4}
$$
The numerator is zero modulo $p$ in this algebra because it is $H_0^{p-1}/a-1$ at the whole primitive étale kernel. Division is performed on the representative of degree below $b$ after reduction modulo the lifted polynomial $D_b$ with two digits. In particular reduction modulo only the special-fiber polynomial before taking this quotient can lose a carry.

The two desired complete traces on the normalized model are
$$
    6[S^{b-1}]\left(
       D_b'(S)\sum_{s=0}^j {j\choose s}(-W)^{j-s}\frac{R_s(S)}{L_b(S)^s}
                     \bmod D_b(S)\right)\pmod p,
                       \qquad j=2,3.                                \tag{5}
$$
The remaining remainder and divisions in (5) use the residue polynomial. Over each root its summand has the value in the complete scheme-trace formula. Lagrange interpolation identifies the indicated leading coefficient with the sum of these values over the quotient, and multiplication by six restores every marked point. The original ordinary criterion modulo $(p,X^4)$ is simultaneous vanishing of (5). A nonzero coefficient yields finiteness of the usual primary group for that prime.

Formula (5) uses one reciprocal polynomial of degree $(p-1)/6$ computed by the fixed series (1) and (2), its first two derivatives, and the four fixed old rational functions. It eliminates the coordinates of all the variable division points, multiplication by the variable integer $a$, and the explicit lift of the Frobenius morphism from the calculation of the traces. The top binomial carry in (2) and the reduction modulo the lifted polynomial in (4) remain part of the formula. No nonvanishing assertion for infinitely many $p$ follows from finiteness of these coefficient computations alone.


## 补证：全部原幂迹的固定极点留数与精度窗

完整补证原稿见 [来源笔记](../notes/2026-12-09-an-elliptic-residue-identity-for-all-powers-of-the-ordinary-etale-division-logarithm.md)。以下保留全部证明正文。

# An elliptic residue identity for all powers of the ordinary étale division logarithm

Let $F_s$, $0\le s\le3$, be the four fixed functions on $E_0:Y^2=X^3+1/4$ with the transferred conductor-$90$ marking of $E:y^2=x^3+225$ from [the finite sigma formula](../notes/2026-12-09-a-finite-sigma-expansion-for-the-etale-kernel-polynomial-and-the-two-complete-ordinary-angular-coefficients.md). Keep $D=d/dz$, $\beta=\bar\pi_0$, $a=\pi_0+\beta$, $p=N\beta$ and $p=1\bmod6$. The residue of $F_s\,dz$ at each old pole $B$ is $r_B Z(B)^s$. Define
$$
 N_{s,k}=\sum_{0\ne y\in E_0[\beta]} F_s(y)(-pZ(y))^k,\qquad k\ge0.
$$
The following identity evaluates every one of these characteristic-zero traces in terms of the fixed old divisor and the origin.

## A generating function with fixed remaining poles

Use the normalized equianharmonic sigma function and put
$$
 {\cal K}(w,z)=\frac{\sigma(\beta w+\beta z)}
                   {\sigma(\beta w)\sigma(\beta z)}e^{-p\zeta(w)z}
              =\Psi_{\beta w}(\beta z)e^{-pZ(w)z}.
$$
Each Laurent coefficient in $z$ is elliptic in $w$. In fact translating $w$ by a period changes the sigma quotient and the exponential by inverse multipliers since $N\beta=p$. At a nonzero $y\in E_0[\beta]$ the residue in $w$ is $\beta^{-1}e^{-p Z(y)z}$, by translation from the period $\beta y$ in the numerator and denominator. Apart from these points and the poles of $F_s$, only $O$ can contribute to the coefficientwise residue theorem. Consequently
$$
 N_{s,k}=-\beta k![z^k]\left(
       \sum_B r_B Z(B)^s\Psi_{\beta B}(\beta z)e^{-pZ(B)z}
        +\operatorname{res}_{w=0}F_s(w){\cal K}(w,z)\,dw\right).       \tag{1}
$$
The old arguments $\beta B$ range over fixed prime-to-$p$ torsion. All residues and coefficients in (1) use the given additive coordinate. The poles in $z$ have their ordinary Laurent interpretation.

## The actual precision of the origin term

Put $m_s=6-s$. One has $\operatorname{ord}_O F_s\ge m_s$: the assertion for $s=0$ uses the true degree-six zero, and for $1\le s\le3$ it follows from regularity and character $v^{-s}$ under $v\in\mu_6$. Write $\log(\sigma(z)/z)=\sum_{6\mid n,\ n\ge6} c_n z^n$. For $m,n\le4(p-1)$ one has
$$
 v_p(c_n)\ge-\lfloor n/(p-1)\rfloor,\qquad
 v_p([w^m]F_s(w))\ge-\lfloor(m-m_s)/(p-1)\rfloor\quad(m\ge m_s).
$$
Indeed in $u=X^{-1/2}$ the parameter is $z=uV(u^6)$ as in (1) of the finite sigma formula. The sole nonintegral coefficient of $V$ in this window is at $u^{p-1}$ and loses at most one digit. Products and unit inverses preserve the bound $-\lfloor n/(p-1)\rfloor$ in degree $n$, as does compositional inversion after removing the leading parameter, by successive substitution. The integral algebraic-parameter expansion of $u^{-m_s}F_s$ gives the second bound. Also $\sigma(z(u))/u$ has integral logarithm through this window: all possible $6i-1$ are prime to $p$ for $6i\le4(p-1)$, as are the $6i$. The additional logarithm in $u(z)/z$ uses denominators at most $4(p-1)/6<p$ because the unit has first possible positive degree six. This gives the first bound.

At the origin the generating kernel is
$$
 \beta^{-1}(w^{-1}+z^{-1})e^{-pz/w}
 \exp\sum_{6\mid n,\ n\ge6}c_n
   \left(\beta^n((w+z)^n-w^n-z^n)-pnzw^{n-1}\right).
$$
Every term of the last exponent is divisible by $wz$. Fix $j\in\{2,3\}$, $0\le s\le j$, $0\le l\le j-s$, and $k=(l+1)(p-1)-s$. For a term $[w^m]F_s$ contributing to $[z^kw^{-1}]$ one has $m+\sum n=k$ by homogeneity. Its index $i$ in $e^{-pz/w}$ satisfies $m_s\le i\le k+1$. All factorials in the other exponential are units by the total degree and the lower bound six. The possible remaining loss from $F_s$ and the $c_n$ together is at most $\lfloor(k-m_s)/(p-1)\rfloor=l$, exactly $v_p(k!)$. Since $i-v_p(i!)\ge m_s$ throughout the indicated window, this proves
$$
      v_p\left(k![z^k]\operatorname{res}_{w=0}
                 F_s(w){\cal K}(w,z)\,dw\right)\ge 6-s.                \tag{2}
$$
The bounds $m+\sum n=k$ and $i\le k+1$ also justify the finite coefficient extraction in this expansion.

## Summing the complete old terms

Set $G_t(z)=\sum_B r_B Z(B)^t\Psi_{\beta B}(z)$ and $A_{t,n}=n![z^n]G_t(z)$ for $n\ge0$. For fixed $t$ these are drawn from a finite family as $\beta$ varies modulo $90$. The functions are regular at zero for $0\le t\le3$ since the total residue of $F_t\,dz$ vanishes. This remains true at $t=4$ by the nontrivial sixth-root character of the sum of residues. In these cases all the derivatives $A_{t,n}$ are integral at good primes: rescaling the argument by $90$ makes each sigma quotient an elliptic function, and $[90]^{-1}$ is integral on the formal curve. For all other $t$ its possible simple pole costs at most one digit in $A_{t,n}$ in the range $0\le n\le4(p-1)$. This follows from the same parameter bound for a Laurent series with a simple pole, giving a loss $\lfloor(n+1)/(p-1)\rfloor$ before multiplying by $n!$. The fixed old powers $Z(B)^t$ are integral.

The polynomial regularization of [the return-kernel calculation, (3)](../notes/2026-12-09-a-cm-isogeny-of-degree-linear-in-p-for-the-full-ordinary-scheme-traces.md) gives the following expression before reduction, with $v_l=(l+1)(p-1)$:
$$
   a^{-1}\sum_{s=0}^j\sum_{l=0}^{j-s}
       {j\choose s}{j-s\choose l}(-1/a)^l p^{s-j} N_{s,v_l-s}.
$$
The origin terms vanish modulo $p$ by (2). In the old terms of (1) let $t=s+i$ where $i$ is the index in the exponential $e^{-pZ(B)z}$. Combining the contributions at each $t,l$ uses
$$
 \sum_s(-1)^s{j-l\choose s}{v_l-s\choose t-s}
     ={v_l-j+l\choose t},
$$
by extracting a coefficient of $(1+X)^{v_l}(1-X/(1+X))^{j-l}$. Terms $t\ge j+1$ vanish modulo $p$ after their factor $p^{t-j}$: at $t=j+1\le4$ the derivatives are integral and all later terms lose at most one digit. A bare $z^{-1}$ term at the last exponential index has valuation at least $k+1-v_p(k+1)$ before division by at most $p^j$, so does not affect this truncation. Accordingly the $j$th power trace equals modulo $p$ the value of
$$
 -\frac{\beta}{a p^j}\sum_{l=0}^j {j\choose l}(-1/a)^l\beta^{v_l}
     \sum_{t=0}^j(-p/\beta)^t
               {(l+1)p-j-1\choose t}A_{t,v_l-t}.                    \tag{3}
$$

Every $t\ge1$ in (3) in fact disappears after summing $l$. On the ring of integral formal elliptic germs the invariant derivation satisfies $D^p=aD\bmod p$, by the restricted power of that derivation and the Hasse invariant of its dual differential. Rescaling by the integral formal isomorphism $[90]^{-1}$ above preserves the congruence, since $90^{p-1}=1\bmod p$. Put $L=(\beta^{p-1}/a)D^{p-1}$. Thus $D(1-L)$ is divisible by $p$ on the entire integral local germ ring and commutes with $D,L$. For $0\le t\le j<p$, the coefficient of $l^u$ in the binomial polynomial of (3) is divisible by $p^u$. Expanding the monomial in falling factorials gives $l$-sums which are multiples of $L^d(1-L)^{j-d}$ for $d\le u$. The spare factor $D^{p-1-t}$ supplies the $j-d$ required powers of $D$. The full sum at fixed $t$ is therefore divisible by $p^j$ before the factor $p^{t-j}$. It follows that the actual residue is
$$
            -\frac{\beta^p}{a}
            \left.D^{p-1-j}
                 \left(\frac{D(1-L)}p\right)^jG_0\right|_O
                                                   \pmod p.          \tag{4}
$$
The simultaneous quadratic and cubic test is unchanged, using the two unconditional lower zeros. Formula (1) gives the full power sums in characteristic zero, and (2)–(3) quantify the disappearance of the origin and the higher old weights at the target precision. The final derivative (4) involves the ordinary moment sequence of [the common-denominator criterion](../notes/2026-12-09-the-exact-common-denominator-exponent-of-the-original-ordinary-moments-after-removing-the-horizontal-factors.md). Nonvanishing of the original residue for infinitely many ordinary primes remains open.


## 补证：两个固定多变量对角准确读取原普通门

完整补证原稿见 [来源笔记](../notes/2026-12-09-two-fixed-multivariate-diagonals-in-residue-characteristic-for-the-original-ordinary-angular-test.md)。以下保留全部证明正文。

# Two fixed multivariate diagonals in residue characteristic for the original ordinary angular test

Let $E_0:Y^2=X^3+1/4$ with the transferred markings of $E:y^2=x^3+225$. For the fixed positive $r^6=900$ put $i_r(X,Y)=(r^2X,r^3Y)$. On $E$ take the original $G(z)=\sum_A w_A Z(z+A)$, indexed by the complete primitive conductor-$M$ orbit and its sixth-root rotations with $M=90$ and $w_{vA}=v/6$. Write $G^\circ=r^{-1}i_r^*G$ and fix the algebraic germ $f(P)=G^\circ([M]^{-1}P)$ at the origin. It is independent of the study prime.

Use $u=X^{-1/2}=z+O(z^7)$, $d(t)=(1+t/4)^{-1/2}=\sum d_it^i$, and $V(t)=\sum d_i t^i/(6i+1)$. Thus $z=uV(u^6)$ and $dz=d(u^6)\,du$. Write $P(u)$ for the formal point. For $j=2,3$ let
$$
          A_j(u_0,\ldots,u_j)=f(P(u_0)+\cdots+P(u_j)).
$$
In variable $u_i$, $1\le i\le j$, define $Q_i H=H-u_i[u_i^1]H$, keeping all other variables free. Form the two characteristic-zero germs
$$
 N_j=d(u_0^6)V(u_0^6)^j
       \prod_{i=1}^j\frac{d(u_i^6)}{V(u_i^6)}
                      \,(Q_1\cdots Q_j A_j).                         \tag{1}
$$
For every sufficiently large good ordinary $p$ the two coefficients
$$
               n_j(p)=[u_0^{p-1-j}u_1^p\cdots u_j^p]N_j
$$
are integral at the marking. For the original complete trivial-tame Iwasawa measure,
$$
              C_p(X)\in(p,X^4)\quad\Longleftrightarrow\quad
                          n_2(p)=n_3(p)=0\bmod p.                    \tag{2}
$$
A nonzero entry implies finiteness of the usual primary group at that prime by the original ordinary comparison. Both germs in (1) involve only the fixed addition law, the actual old function and the fixed one-variable Abel integral and its reciprocal.

## One fixed physical function in the residual derivative

Let $D=d/dz$, $\beta=\bar\pi_0$, $a=\pi_0+\bar\pi_0$ on the normalized model. The function surviving [the complete old power-sum calculation, (4)](../notes/2026-12-09-an-elliptic-residue-identity-for-all-powers-of-the-ordinary-etale-division-logarithm.md) is $G_0(z)=\sum_B r_B\Psi_{\beta B}(z)$. It agrees with $f$ up to a sixth-root scalar with sign and an additive constant. Indeed the old pairing is $e_M(A,B)=\exp(M(A\bar B-\bar A B)/A_\Lambda)$. The residue of $\sum_Aw_A\Psi_A(Mz)$ at $B$ is $r_B=M^{-1}\sum_Aw_Ae_M(A,B)$. These residues are unchanged on pulling the original function and differential together onto $E_0$. The residue of $G_0(Mz)$ at $C$ is therefore
$$
             M^{-2}\sum_{A,B} w_Ae_M(A,B)e_M(\beta B,C)
                            =w_{\bar\beta C}.
$$
This uses the perfect pairing on the entire $E_0[M]$ and the adjoint $\bar\beta=\pi_0$. On the support $w_{\pi_0 C}=\eta(\pi_0)^{-1} w_C$ for the full finite character of $E$; extend the weights by zero off their support. The residue of $G^\circ$ is $w_{-C}=-w_C$. Thus $G_0(Mz)+\eta(\pi_0)^{-1}G^\circ(z)$ is constant. The scalar relating the two germs is a unit, and all derivatives used below annihilate the additive constant.

## A residue-field operator with integral coefficients

The Hasse invariant gives $D^p=aD\bmod p$ on the integral formal elliptic germ ring. Put $\mathcal B=(D^p-aD)/p$, an integral operator descending to its residue ring. At a formal point $P$ write $h(u)=g(P+P(u))$ for any integral germ. Then $\mathcal B\equiv\mathcal L_p+c_pD$ with a common scalar $c_p$, where
$$
 \mathcal L_p g(P)=[u^p]\left(\log V(u^6)
                \big(u\partial_u h-u Dg(P)\big)-h\right).            \tag{3}
$$
In fact $[z^p]u(z)^i=(i/p)[u^{p-i}]V(u^6)^{-p}$ by Lagrange inversion. For $1<i<p$ the needed degree is below $p-1$, so $V$ is integral there and $V^{-p}\equiv1-p\log V\bmod p^2$ through that degree. In that calculation the log and exponential denominator indices are smaller than $p$. Multiplication by $(p-1)!\equiv-1\bmod p$ gives exactly the contribution of $u\partial_u h$ in (3). The term $i=p$ gives $-[u^p]h$, and the constant has zero contribution. For $i=1$ the Hasse congruence makes the coefficient integral after the subtraction in $\mathcal B$: one may apply the operator at the origin to the algebraic parameter itself to check this coefficient. Its contribution for general $P$ is a common scalar times $Dg(P)=[u^1]h$. The same calculation is valid with independent formal parameters in the coefficient ring.

The logarithm can be removed exactly in this coefficient. Write $\tilde h=h-uDg(P)$. Its linear coefficient is zero. The only possible nonintegral term of $\log V(u^6)$ up to degree $p$ is at $p-1$. Hence $[u^p](\tilde h\log V)$ is integral even when its constant factor $\tilde h(0)$ is a unit. Taking $[u^p]$ of $u\partial_u(\tilde h\log V)$ gives zero modulo $p$. Since $1+u\partial_u\log V=d(u^6)/V(u^6)$, integration by parts in (3) yields
$$
        \mathcal L_p g(P)=
           -[u^p]\frac{d(u^6)}{V(u^6)}(h-uDg(P))\pmod p .           \tag{4}
$$
Only this coefficient needs to be integral. The $u^{p-1}$ coefficient of the reciprocal factor can lose one digit, and the subtraction retains all other rows of the actual addition germ.

## The two lower zeros and the fixed diagonals

Use $L=(\beta^{p-1}/a)D^{p-1}$ as in the power-sum calculation. The reduction of the integral operator $D(1-L)/p$ is a nonzero multiple of $\mathcal L_p$ plus a scalar multiple of $D$, because $\beta^{p-1}=1\bmod p$. These operators commute: $\mathcal B$ commutes with $D$ and their residues are related by (3). Consequently for $j=0,1,2,3$ the expression $D^{p-1-j}(D(1-L)/p)^j f(O)$ is a triangular combination of $D^{p-1-i}\mathcal L_p^i f(O)$, $0\le i\le j$, and the diagonal coefficient is a unit. The complete residue calculation cited above applies also at $j=0,1$ with the same proof and greater surplus precision. The actual zeroth and first moments vanish by the unconditional rank-two zero. Thus the lowest two entries of the triangular system are zero modulo $p$. The simultaneous quadratic and cubic vanishing is unchanged by the scalar shift. In particular in the cubic row the possible quadratic term is retained until the quadratic test vanishes.

Finally for $n=p-1-j$, $j=2,3$, the coefficient change gives
$$
 \frac{D^n g(O)}{n!}=[u^n]g(P(u))d(u^6)V(u^6)^{-n-1}
        \equiv [u^n]g(P(u))d(u^6)V(u^6)^j\bmod p .
$$
Here $n<p-1$, so $V$ is integral and $V^p$ is one through degree $n$. Iterating (4) in independent variables on the actual group addition gives $D^{p-1-j}\mathcal L_p^j f(O)=(-1)^j(p-1-j)!\,n_j(p)\bmod p$. Each $Q_i$ deletes the full linear row before multiplication by the reciprocal in that variable, so the indicated multivariate coefficient is integral. The final factorial is a unit. This proves (2).

The factor $d(u^6)\,du/(uV(u^6))$ in the coefficient residue is the pullback of $\nu/z$ along the formal Abel logarithm. Formula (2) neither supplies a rational diagonal presentation nor identifies these two entries at $O$ with the entire $p$-curvature of a fixed algebraic connection. Establishing nonvanishing of either diagonal on infinitely many ordinary primes remains open.


## 补证：两个原普通角系数在固定两穿孔直线上的整原函数

完整补证原稿见 [来源笔记](../notes/2026-12-09-integral-exactness-on-a-fixed-two-punctured-line-for-the-two-ordinary-angular-coefficients.md)。以下保留全部证明正文。

# Integral exactness on a fixed two-punctured line for the two ordinary angular coefficients

Let $E_0:Y^2=X^3+1/4$, $M=90$, and let $G^\circ$ be the pullback of the complete original conductor-$90$ function for $E:y^2=x^3+225$, with its differential transferred as in [the two fixed diagonal formulas](../notes/2026-12-09-two-fixed-multivariate-diagonals-in-residue-characteristic-for-the-original-ordinary-angular-test.md). We work over a fixed number field containing the transferred markings. The residue field at a sufficiently large good split rational prime $p$ is written $k$, and $R$ denotes the integer ring at the chosen place. We can pass to a finite unramified extension to take all the indicated fixed torsion points. The uniformizer remains $p$.

Put $D=d/dz$ for the transferred Néron coordinate on $E_0$, take $a=\pi_0+\bar\pi_0$ as in the diagonal formulas, and set
$$
 {\cal B}=(D^p-aD)/p,\qquad
 h_j=D^{p-1-j}{\cal B}^jG^\circ,\qquad 0\le j\le3.                 \tag{1}
$$
These are integral rational functions on the complement of the fixed set of old poles. In fact the restricted derivation identity $D^p=aD$ on the special fiber holds on its rational function field, since the $p$th iterate is an invariant derivation and its scalar is the Hasse invariant. Differentiation increases the order of a pole by at most one. On the smooth integral model the numerator in $\mathcal B$ therefore vanishes on the special fiber and can be divided by $p$ in the corresponding sheaf with the indicated allowed pole orders. Iteration gives poles only at the original primitive $M$-division points, of orders at most
$$
                        m_j=1+(j+1)(p-1).                           \tag{2}
$$
Every $h_j$ is invariant under $\mu_6$. Indeed $G^\circ(vP)=G^\circ(P)$ for $v\in\mu_6$ by its weights, and $\mathcal B$ transforms as $D$ under these units since $v^p=v$.

The preceding diagonal formulas imply that $h_0(O)=h_1(O)=0$ in $k$ and that the original condition $C_p\in(p,X^4)$ is equivalent to
$$
                            h_2(O)=h_3(O)=0\quad\text{in }k .       \tag{3}
$$
To check the change from their germ $f$ to $G^\circ$ in (1), use $G^\circ(P)=f([M]P)$. If $\alpha\in\mathcal O_K$ is a unit at the study prime, then
$$
 {\cal B}[\alpha]^*=
 [\alpha]^*\bigl(\alpha^p{\cal B}+t_\alpha D\bigr),\qquad
 t_\alpha=a(\alpha^p-\alpha)/p\in R.                                \tag{4}
$$
Here and throughout $K=\mathbf Q(\sqrt{-3})$. Its residue at a split place is $\mathbf F_p$. With $\alpha=M$, (4) gives an invertible triangular change on the four evaluations. The change from the operator $\mathcal L_p$ of the diagonal formulas to $\mathcal B$ is another triangular change with unit diagonal, including its linear correction before the lower entries vanish.

## A fixed prime of norm seven

Fix a generator $\lambda$ of one of the prime ideals of norm seven in $\mathcal O_K$ and let $B$ be any nonzero point of $E_0[\lambda]$. The six choices of $B$ are its $\mu_6$-orbit. Write $\eta$ for the fixed primitive finite character in the convention $w_{\alpha A}=\eta(\alpha)^{-1}w_A$ when $\alpha$ is prime to $M$. The exact old distribution, up to an additive constant, is
$$
 \sum_{T\in E_0[\lambda]}G^\circ(P+T)
                   =c_\lambda\, G^\circ([\lambda]P)+\mathrm{constant},
 \qquad c_\lambda=\lambda\eta(\lambda).                              \tag{5}
$$
In the original reduced-zeta sum each simple pole of $\sum_T Z(z+T)$ has residue one, as does $\lambda Z(\lambda z)$ there. Their antiholomorphic linear terms also agree since $|\lambda|^2=7$. Their difference is an everywhere regular elliptic function. Translating by all the actual old marks and reindexing the weights gives (5), and transferring by the fixed sextic isomorphism preserves it. In particular $c_\lambda-1$ is a fixed nonzero algebraic number.

The uniform distribution operators in (1) commute with translations. Consequently (4) and (5) give the exact triangular relation
$$
 h_j(O)+6h_j(B)=c_\lambda\lambda^{p-1-j}
 \sum_{i=0}^j\binom ji\,\lambda^{pi} t_\lambda^{\,j-i}h_i(O).
                                                                         \tag{6}
$$
No unknown constant survives since $p-1-j>0$. The coefficient of $h_j(O)$ on the right reduces to $c_\lambda$ after reduction. Excluding the fixed divisors of $6(c_\lambda-1)$, the two conditions (3) are therefore equivalent to simultaneous vanishing of $h_2(B)$ and $h_3(B)$ in $k$. In the cubic row the quadratic coordinate is retained until its vanishing is established.

## A global differential with an integral polynomial primitive

Let $s=X^3:E_0\longrightarrow\mathbf P^1$, let $\varphi=s\circ[M]$, and put $\xi=s(B)$. These objects are fixed. The point $\xi$ belongs to $K$ since the kernel of $[\lambda]$ is defined over $K$ and its six nonzero points form a single orbit under the rational CM units over $K$. Since $90=-1\bmod7$, $s([M]B)=\xi$. Define the trace of a genuine meromorphic differential on the curve by
$$
                  \Theta_j=\varphi_*
                 \bigl(h_j\,d\log(s-\xi)\bigr).                       \tag{7}
$$
The coordinate on the target is denoted by $S$. For $0\le j\le3$ there is an identity over the local integer ring
$$
 \Theta_j=6h_j(B)\,d\log(S-\xi)+dP_{p,j}(S),\qquad
 P_{p,j}\in R[S],\quad P_{p,j}(0)=0,\quad
 \deg P_{p,j}\le\left\lfloor\frac{(j+1)(p-1)}6\right\rfloor.        \tag{8}
$$

Indeed the six nonzero points of $E_0[\lambda]$ are simple zeros of $s-\xi$, and all their images under $\varphi$ equal $\xi$. The trace of the differential has residue $6h_j(B)$ there, by the residue trace formula. Every old pole of $h_j$ maps to infinity. The pole of $d\log(s-\xi)$ at the origin is disjoint from the old poles, so the bound (2) suffices on the whole original fiber above infinity. There are no other poles: the trace of a regular differential through a separable map of smooth curves remains regular. At these primes $[M]$ is étale and $s$ has tame index six at the origin. In local parameters the trace of a differential of pole order at most $m$ at a point of index six has pole order at most $1+\lfloor(m-1)/6\rfloor$ downstairs. This follows by writing the downstairs parameter as the sixth power of an upstairs parameter after a unit change and summing over the sixth roots. These coordinate changes and the trace are integral at the good primes. Equivalently one can apply the trace map on relative dualizing sheaves away from the two marked fibers and this local calculation at the two fibers.

Subtract the logarithmic term in (8). The remaining differential has the form $Q_{p,j}(S)dS$, with integral polynomial coefficients and $\deg Q_{p,j}+1\le\lfloor(j+1)(p-1)/6\rfloor$. The bound is strictly below $p$, including when $j=3$. Integrating its coefficients thus gives the specified integral primitive. In the special fiber the Cartier operator gives the entire identity
$$
 \operatorname{Car}(\overline{\Theta}_j)
          =(6h_j(B)\bmod p)^{1/p}d\log(S-\bar\xi).                   \tag{9}
$$
Here one may take $k$ perfect, and Cartier fixes logarithmic derivatives. In particular (3) is equivalent to exactness of both reduced global differentials in (7), with ordinary polynomial primitives of the degrees in (8). It is also equivalent to the vanishing of both entire forms in (9). A nonzero form in (9) implies finiteness of the usual primary group at the study prime. Formula (1) still depends on $p$. The passage to a fixed punctured projective line does not identify (7) as the ordinary reduction of a fixed connection.

## Other fixed translates forced by the two native zeros

When (3) holds, each $\bar h_j$, $0\le j\le3$, vanishes on the fixed thirty-point set
$$
 E_0[2\delta]\ \cup\ E_0[\delta^2]\ \cup\
 E_0[\lambda]\ \cup\ E_0[\bar\lambda],\qquad \delta^2=-3.          \tag{10}
$$
For the old prime $2$, the primitive finite character on $(\mathcal O_K/2)^\times$ is a nontrivial cubic. The sum of the extended-by-zero coefficients in any coset of $E_0[2]$ in the marking group vanishes: the other old coordinates are fixed and at $2$ it is the sum of that character on $\mathbf F_4^\times$. At $\delta$, its conductor exponent is four. Summing the coefficients over $E_0[\delta]$ adds the last additive digit modulo $\delta^4$. For a unit this is a sum over the nontrivial character of $1+\delta^3\mathcal O_K$ modulo $\delta^4$; at a nonunit all terms vanish. These are the actual local characters from [the primitive conductor calculation](../notes/2026-12-09-a-fixed-hamilton-shell-whose-isogeny-norm-gives-the-original-robert-function-on-the-curve-with-coefficient-225.md). Thus each of the two translation sums of $G^\circ$ over these old kernels is constant by its residues. Its translation sums for $h_j$ are identically zero.

The units act transitively on the nonzero points of $E_0[2]$ and $E_0[\delta]$, the points of exact annihilator $(\delta^2)$, and the points of exact annihilator $(2\delta)$. Indeed the respective residue-unit groups have orders $3,2,6,6$, and the reductions of $\mu_6$ give all of each. The sums of $h_j$ over all of $E_0[\delta^2]$ and $E_0[2\delta]$ vanish by summing the previous zero traces over their cosets. Successive removal of the smaller exact-annihilator sets proves the asserted vanishing there. The two norm-seven kernels follow from (6) and its conjugate. The first two sets in (10) have sizes twelve and nine with intersection of size three; each norm-seven kernel adds six new points. All these points are distinct in the indicated good reductions. This propagation maintains the original finite character and imposes no assertion about the nonvanishing of the required two residues at infinitely many primes.
