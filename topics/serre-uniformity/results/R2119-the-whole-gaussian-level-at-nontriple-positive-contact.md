# The whole Gaussian level at nontriple positive contact

**Proved.** Let $E/\mathbf Q$ be non-CM, $I=\mathbf Q(i)$ and
$$
 U=\prod_{\substack{q\ge5,\ v_q j(E)>0\\3\nmid v_q j(E)}}q>1.
$$
Take any nonempty set of distinct actual nonsplit-normalizer coefficients $p>37$ with rotation field $I$. At each choose any attained level $W_p=p^{h_p}$ and put $P=\prod W_p$. For the finite character $\nu_p=\lambda_p/\psi_p$ on $G_I$ at that full level, use the coefficient orientation relative to the fixed Gaussian curve $G:y^2=x^3-x$. Put $\alpha_p=\nu_p^9$, $\beta_p=\nu_p^4$. These are the quartic and cubic parts, since $9+4=1\bmod12$. Identify their values with complex roots of unity by the matched Gaussian embedding for $\alpha_p$; either identification of the cube roots suffices when comparing kernels. Let $P_\alpha$ be the level product for any group having the same quartic part. Let $M$ be the level product for any group having both the same quartic part and the same cubic kernel. With $s_0=\exp(2/3)$, for every $\epsilon>0$ one has effectively
$$
 U\gg_\epsilon
 \max\{P^{4s_0/9-\epsilon},\,P_\alpha^{8s_0/9-\epsilon},\,
                         M^{4s_0/3-\epsilon}\}.                         \tag{1}
$$
If $M_0$ denotes the product in a group with the same cubic kernel, without fixing the quartic part, then also
$$
                        U\gg_\epsilon M_0^{2s_0/3-\epsilon}.             \tag{1a}
$$
The second and third bounds of (1) include a group of one. No restriction is imposed on the number of coefficients, their occurrence in $U$, the shifted contact support at $1728$, the binary sign, or the denominator of $j(E)$. In the active branch the binary image can be treated without assuming $S_3$ or even a nontrivial sign.

For the joint support there is a bound with no further hypothesis. Since $U,V$ are coprime, let $R_{\rm out}$ be the product of the primes of $UV$ outside the selected coefficients. Then, effectively,
$$
                 UV\gg_\epsilon P^{4s_0/9+1/3-\epsilon},\qquad
        R_{\rm out}\gg_\epsilon P^{4s_0/9-2/3-\epsilon}.                \tag{1b}
$$
The latter exponent is positive (approximately $0.199$). With the odd-order pole radical adjoined, this off-coefficient bound holds effectively even when $U=1$, by (7) below. Thus the two positive contact radicals cannot both be supported by the curve's Gaussian exceptional coefficients for unbounded full Gaussian level, even if their number grows and they are all first-layer primes. Taking all maximal Gaussian levels excludes all actual Gaussian coefficient primes from $R_{\rm out}$.

In particular let $U_{\rm ext}$ be the product of the primes of $U$ outside the chosen coefficients. If every chosen coefficient dividing $U$ has $h_p\ge2$, then
$$
                    U_{\rm ext}\gg_\epsilon P^{4s_0/9-1/2-\epsilon}.     \tag{2}
$$
Thus $U>1$ supported entirely on actual Gaussian coefficients at depth at least two forces their product of attained levels to be absolutely bounded, even if there are arbitrarily many prospective coefficients. More generally (1) divides by the actual product of the chosen coefficient primes in $U$ to bound $U_{\rm ext}$. Write $V=\prod_{q\ge5,\ v_q(J-1728)>0,\ 2\nmid v_q(J-1728)}q$, where $J=j(E)$, and write $F=\mathbf Q(\sqrt{J-1728})$. Take a quartic class of largest product $P_*$. Then
$$
             P/P_*\ll_\epsilon (2V)^{9/4+\epsilon}.                       \tag{3a}
$$
If $P_*\ge\sqrt P$, the exponent in (3a) improves to $3/2+\epsilon$. If $P_*\le\sqrt P$, the full product is $P\ll_\epsilon(2V)^{3+\epsilon}$. In particular for $V=1$,
$$
        U_{\rm ext}\gg_\epsilon P^{8s_0/9-1-\epsilon},
$$
including arbitrary first-layer coefficients and all denominators. An original binary sign field $I$ has $V=1$. For arbitrary $V$, a family with $U\le P$ necessarily satisfies $V\gg_\epsilon P^{(2/3)(1-9/(8s_0))-\epsilon}$. This last statement includes support wholly confined to the chosen coefficients with no assumptions on their number or depths.

If $U_{\rm ext}=1$ and $P$ is sufficiently large, at least two distinct cubic kernels occur. The earlier [one-ray-ideal theorem](R2118-one-ray-ideal-for-all-depths-in-each-class-number-one-field.md) gives $P\ll_\epsilon U^{8+\epsilon}$ in this branch. The [common Gaussian three-mark theorem](R2119-a-common-gaussian-three-mark-and-seven-comparable-original-primes.md) treats the complementary inactive branch $U=1$. Here the full modulus constrains the possible cubic characters even when their kernels and quartic parts vary.

## The signed cubic trace at the same prime

The one-ray-ideal theorem, §§1 and 5, gives $\nu_p^{12}=1$ at every full level, with unique Teichmüller values. Each $\beta_p$ is unramified outside $6U$ and nontrivial on inertia at every prime over each $q\mid U$, including its own coefficient when appropriate. Its conductor divides $C U\mathcal O_I$ for an absolute constant $C$ supported at $2,3$. In particular every $\beta_p$ has exact order three and $p\equiv11\bmod12$. The [full-depth common-sixth-power theorem, §1](R2119-simultaneous-rational-twists-at-the-eisenstein-and-gaussian-cartan-primes.md) gives equality of all $\nu_p^6$ on $G_I$, including the coefficient places and two. Consequently all $\alpha_p^2$ agree. At each fixed $g\in G_I$, the various $\alpha_p(g)$ differ only by signs.

Consider any odd split prime $q\nmid 6U$ with $q<P$ and any chosen prime above it in $I$. Such $q$ differs from every coefficient. If it were a pole, every selected decomposition representation would be interior and preserve a primitive Tate line. A multiplication on the free rank-one unramified quadratic algebra preserving a primitive rational line is scalar, since a primitive vector is a unit in that algebra. The Tate eigenvalues have ratio $q$ or $q^{-1}$, so $q\equiv1\bmod P$, impossible. Thus $E$ is potentially good. Choose an arithmetic Frobenius lift $g$ there. In the quotient by the kernel of the finite geometric inertia on an auxiliary Tate module, the closed subgroup generated by the lift sections the projection to $\widehat{\mathbf Z}$. Its inverse image defines a totally ramified good extension with residue field $\mathbf F_q$ retaining this lift. This gives an integer trace $a$, independent of the coefficient, with $|a|\le2\sqrt q$. This construction allows $q$ in the moving shifted contact support. No bound for that support appears in the proof.

Choose the CM Frobenius of $G$ at this prime in the fixed embedding, and multiply it by $\alpha_{p_0}(g)$ at any one chosen coefficient. Denote the resulting Gaussian integer by $\pi=x+iy$ and put $t=\pi+\bar\pi$. Here $x^2+y^2=q$, $xy\ne0$ and $\pi$ generates one of the prime ideals over $q$. If just one quartic group is considered choose $p_0$ from it. At each coefficient the two eigenvalues modulo $W_p$ are $\sigma_p z_p\pi,\ \sigma_p z_p^{-1}\bar\pi$, where $\sigma_p=\pm1$ accounts for the quartic part and $z_p=\beta_p(g)\in\mu_3$. The trace identity for opposite orientations is unchanged upon conjugating both eigenvalues. Set $H_q(T)=T^3-3qT$. Then
$$
    H_q(a)\equiv \sigma_p H_q(t)\pmod {W_p},\qquad
    P\mid H_q(a)^2-H_q(t)^2 .                                         \tag{3}
$$
For real $|v|\le2\sqrt q$, writing $v=2\sqrt q\cos u$ gives $|H_q(v)|\le2q^{3/2}$. Hence $4q^3<P$ forces $H_q(a)=\pm H_q(t)$ and in fact
$$
                                       a=\pm t.                         \tag{4}
$$
Indeed the remaining roots of $H_q(T)-H_q(t)$ satisfy $T^2+tT+t^2-3q=0$. Its discriminant $3(4q-t^2)=12y^2$ is nonsquare. Replacing $t$ by $-t$ handles the opposite sign. In a fixed quartic group all $\sigma_p=1$ so already $4q^{3/2}<P_\alpha$ forces $a=t$. These intervals automatically have $q$ below the appropriate product. For a group with a fixed cubic kernel as well, if the kernel misses this Frobenius, all of its members have $z_p\ne1$ and $M$ divides $a^2+ta+t^2-3q$. This integer is nonzero by its discriminant and has absolute value at most $9q$. Thus $\beta_p$ in that group is trivial at every such split $q<M/10$.

For a fixed cubic kernel alone, at a prime missing the kernel one instead has
$$
 M_0\mid(a^2+ta+t^2-3q)(a^2-ta+t^2-3q).
$$
Each factor is nonzero with absolute value at most $9q$. Thus the representing character is trivial at every split $q\nmid6U$ with $q<\sqrt{M_0}/10$.

## The exceptional prime ideals in the unsigned trace interval

Apply (4) with $Y=P^{1/3}/4$. Let $W=p^h$ be the largest selected level and let $\beta$ be its cubic character. For a split prime $q\le Y$ away from $6U$ with $\beta(g)\ne1$, choose the sign in (4) and use the original trace congruence at $W$. In the coefficient ring this reads
$$
               z\pi+z^{-1}\bar\pi=v(\pi+\bar\pi),\qquad
                     v\in\{1,-1\},\quad z\in\mu_3\setminus\{1\}.
$$
Both $z-1$ and $z+1$ are units at $p>37$. It follows that $\pi/\bar\pi=z^{-1}$ or $-z^{-1}$ modulo $W$. Thus $\pi$ lies in one of four plane lattices
$$
        \Lambda_u=\{b\in\mathbf Z[i]: b=u\bar b\bmod W\},\qquad
        u\in\{\pm z_0,\pm z_0^{-1}\}
$$
for a fixed primitive Teichmüller cube root $z_0$ at $p$. The four possibilities are closed under inversion. Multiplying a generator by a Gaussian unit only changes its ratio with its conjugate by a sign. Each relevant prime ideal therefore has a generator in the indicated union, even when its quartic phase was ramified at $q$.

Each $\Lambda_u$ has index $W$. Indeed $1+u$ is a unit in the quadratic coefficient ring and $(1+u)/\overline{(1+u)}=u$, so the solutions are exactly $(1+u)(\mathbf Z/W)$. For each nonzero $b\in\Lambda_u$, one of $(\operatorname{Tr} b)^2-Nb,\ (\operatorname{Tr} b)^2-3Nb$ is a multiple of $W$, by $u+u^{-1}=-1$ or $1$. Neither expression can be zero for nonzero $b$: otherwise $b/\bar b$ would be a primitive third or sixth root in $\mathbf Q(i)$. The relevant absolute value is at most $3Nb$, so the shortest length in each lattice is at least $\sqrt{W/3}$. Its covolume is $W$, and a reduced basis has diameter $O(\sqrt W)$, by planar Minkowski and reduction of a complementary vector modulo the shortest vector.

Here are the estimates allowing the number of coefficients to grow. Fix a squarefree product $L$ of split Gaussian rational primes, with $c_L=\prod_{\ell\mid L}(1-1/\ell)^2$. It is prime to $p$. Reduction of each lattice modulo $L$ identifies $\Lambda_u/L\Lambda_u$ with $\mathbf Z[i]/L$, so the proportion of residue classes with norm prime to $L$ is $c_L$. In each such coset, counting translates of the fundamental parallelogram inside a disk of radius $\sqrt B$ gives
$$
      \frac{\pi B}{L^2W}+O\left(1+\frac{\sqrt B}{L\sqrt W}\right)
$$
points, where $\pi$ in this estimate denotes the real circle constant. Below $W/3$ there are no nonzero points. For $W$ sufficiently large the primes dividing the fixed $L$ cannot occur. Summing over cosets and the four lattices, then partially summing from $W/3$ to $Y$, bounds the reciprocal norm sum of all exceptional prime ideals by
$$
                O\left(c_L\frac{\log(2Y)}{W}\right)+O_L(1/W).          \tag{5}
$$
The split primes of the fixed field have divergent reciprocal sum, and $\log P\le\sum_{\ell^j\le W}\log\ell\ll W$. Also $W\to\infty$ with $P$. First choosing $L$ and then $W$ gives an effective $o(1)$ in (5). For a single quartic group use its own largest level, product and $Y=P_\alpha^{2/3}/4$. Its signed identity gives the required $a=t$, so the same lattice estimate applies. The reduction here uses both order-three and order-six lines; keeping only the former would omit one sign in (4).

## The product outside a single quartic part

Fix one of the characters $\alpha_0$ and write $\delta_j=\alpha_j/\alpha_0$ for the differences indexed by distinct quartic parts. They are quadratic characters over $I$ and each extends to a quadratic character on $\mathbf Q$ by prescribing its value at complex conjugation; invariance follows from anticyclotomicity. Their finite conductors over $I$ all divide $C_1 V\mathcal O_I$ for an absolute integer $C_1$ supported at $2,3$. At odd $q\ge5$ of potentially good reduction, geometric inertia has cyclic order $1,2,3,4$ or $6$. For orders dividing six the ninth power of either eigenvalue is determined by the order: it is $-1$ for order two or six and $+1$ for order one or three. This tests each inertia element separately and cancels the finite factor of the fixed reference. At a coefficient the matched finite tame character has the same order and inertia kernel as the geometric action, by the common-sixth-power theorem cited above, so the same test applies. Only order four can leave a difference. It has odd minimal discriminant valuation and therefore positive odd $v_q(J-1728)$, by $c_6^2=\Delta(J-1728)$ and potential good reduction. At a pole the splitting signs agree and the whole Tate unipotent part vanishes in each attained Cartan. Thus every ramified odd $q\ge5$ divides $V$ and the quadratic ramification is tame. Above two and three the groups of units modulo squares are fixed finite groups, giving $C_1$. This argument bounds the conductors of the differences even when the individual quartic parts are ramified.

Let $\mathcal G$ be the joint image of the $\delta_j$ over $I$, write $w_j=\log P_j$ for the level product of each quartic part, and let $w=\log P$. For $g\in\mathcal G$ let $S_\pm(g)$ be the sum of weights with $\delta_j(g)=\pm1$ and put $d(g)=\min(S_+(g),S_-(g))$. This function is subadditive: for each of two sign vectors choose the overall sign attaining the least weight of negative entries, and multiply these representatives. A negative entry in the product has to be negative in one of the two factors. Taking the minimum over the signs of the product proves the assertion.

At a split rational prime $q\nmid C_1 V$, consider a Frobenius lift for the prime ideal. At a potentially good prime (3) was an identity for the values of the actual characters on a lift; it is valid even at $q\mid U$ because cubing kills $\beta_p$ on each selected lift. The two signed products divide the corresponding integers $H_q(a)-H_q(t)$ and $H_q(a)+H_q(t)$. They cannot both vanish: $H_q(t)=\pi^3+\bar\pi^3$ is nonzero, as $\pi$ and $\bar\pi$ have different prime ideals. Both integers have absolute value at most $4q^{3/2}$. Thus $d(\mathrm{Fr}_{\mathfrak q})\le\log(4q^{3/2})$. At a pole $P\mid q-1$ by the primitive Tate line, which suffices. Inert prime ideals have trivial value under every $\delta_j$ since their Frobenius over $I$ is the square of a rational Frobenius and each character has a quadratic rational extension. Indeed quadratic ramification outside $C_1V$ would survive the unramified base change to $I$.

We show that each $g\in\mathcal G$ has an integral ideal representative prime to $6V$ of norm $\ll_\eta (2V)^{1/2+\eta}$. Write $B=\operatorname{rad}(6V)$ and take $X=B^{1/2+\eta}$ with $0<\eta<1/4$. All the rational quadratic extensions above have conductor dividing $C_2B$ for an absolute constant $C_2$ supported at two and three: outside those primes $I$ is unramified and tame quadratic ramification has exponent one. In particular $|\mathcal G|\le 2^{\omega(B)+O(1)}=B^{o(1)}$. For any nonprincipal character of $\mathcal G$ choose a rational quadratic lift $\chi$; the two primitive rational characters inducing $\chi,\chi\chi_{-4}$ are both nonprincipal because only $1,\chi_{-4}$ restrict trivially to $G_I$. Their conductors have squarefree odd parts and bounded dyadic parts. The norm coefficients for the ideal sum of this character, away from $B$, are the convolution of $f(n)=1_{(n,B)=1}\chi(n)$ and $f'(n)=1_{(n,B)=1}\chi(n)\chi_{-4}(n)$, by $\zeta_I(s)=\zeta(s)L(s,\chi_{-4})$ and multiplication by $\chi(n)$.

For either sequence and $T\ge\sqrt X$ its sums through $T$ are $O_\eta(T B^{-\kappa})$ with some $\kappa>0$ depending only on $\eta$. Here are details of uniformity. For a nonprincipal primitive quadratic character of odd squarefree conductor $Q\ll B$, [D. A. Burgess, *On character sums and L-series II* (1963)](https://doi.org/10.1112/plms/s3-13.1.524) gives the interval bound $O_{r,\epsilon}(H^{1-1/r}Q^{(r+1)/(4r^2)+\epsilon})$. This holds at lengths exceeding $Q$ by periodicity. A bounded dyadic factor is handled by splitting into progressions modulo eight: when the odd part is nonprincipal, a progression reduces, up to a constant unit, to a translate of an interval modulo the odd conductor. When the odd part is principal the full primitive character is nonprincipal of bounded conductor, with bounded ordinary partial sums. Thus there is a power saving on lengths $\ge B^{1/4+\eta/4}$, by fixing $r$ sufficiently large and then taking the Burgess epsilon sufficiently small. To remove primes of $B$, use Möbius inversion. Terms with divisor $d\le B^{\eta/8}$ retain the needed length (including bounded progression factors); their total loss is $B^{o(1)}$. Larger divisors contribute $O(T\sum_{d\mid B,d>B^{\eta/8}}1/d)=O(TB^{-\eta/8+o(1)})$. The same proof works with primitive representatives of the two characters, since all imprimitive primes are removed.

Dirichlet's hyperbola formula for the convolution at $X$ sums in both orientations over $m\le\sqrt X$ with inner lengths $X/m\ge\sqrt X$, and subtracts the product of the two sums through $\sqrt X$. The preceding bounds give $O_\eta(XB^{-\kappa/2})$ for every nonprincipal ideal character sum, absorbing the harmonic sum. For the principal sum the fixed Gaussian ideal count $\kappa_I T+O(\sqrt T+1)$, with ideal Möbius inversion over the primes above $B$, gives
$$
 \kappa_I X\prod_{\mathfrak l\mid B}(1-1/N\mathfrak l)
                        +O(B^{o(1)}\sqrt X).
$$
The main factor is at least $B^{-o(1)}$ and the number of squarefree ideal divisors is $B^{o(1)}$. These estimates also cover divisors of norm above $X$ by the $O(1)$ term in the counting formula. Orthogonality gives a positive class count for every $g$, since even after division by $|\mathcal G|$ the principal main term is $X B^{-o(1)}$ and the averaged nonprincipal error is power saving. For bounded $B$ the fixed finitely many ray classes admit bounded representatives by ordinary ray class theory. All bounds are effective.

Factor such a representative. Discard inert factors and even multiplicities. The product of the norms of the remaining distinct prime ideals is at most $X$, and a fixed factor per prime ideal costs $O_\eta(X^\eta)$. By subadditivity, uniformly in $g$,
$$
               d(g)\le (3/4+\eta')\log(2V)+O_{\eta'}(1)               \tag{5a}
$$
for every $\eta'>0$, by first choosing $\eta$ sufficiently small.

Write $b=\max_j w_j/w$. Under the uniform measure on $\mathcal G$, distinct characters disagree on exactly half the elements. If $b\ge1/2$, the weight opposite the largest class always realizes the minimum, giving $\mathbf E[d]=(1-b)w/2$. For $b\le1/2$, the normalized weights belong to the polytope $\{x\ge0:\sum_jx_j=1,\ x_j\le1/2\}$. Its extreme points have exactly two entries equal to $1/2$: two strictly intermediate entries admit an opposite perturbation, and exactly one such entry violates the sum condition. The expectation of the minimum of two linear forms is concave in the weights, so its value is at least the minimum over these extreme points. The two characters disagree on half the group, giving $\mathbf E[d]\ge w/4$. This proves $P\ll_\epsilon(2V)^{3+\epsilon}$ in the latter case. To bound the product outside the largest class uniformly, orthogonality also gives
$$
 \mathbf E[d]/w=(1-\mathbf E|\sum_j(w_j/w)\delta_j|)/2
                    \ge(1-\sqrt b)/2.
$$
For $b\le1/4$ this is at least $(1-b)/3$. For $1/4\le b\le1/2$, use $1/4\ge(1-b)/3$, and the case $b\ge1/2$ was computed exactly. Hence $(1-b)w\le3\mathbf E[d]$, or $2\mathbf E[d]$ in the majority case. Inserting (5a) proves (3a) and its stronger majority bound. In the inactive branch $U=1$ the same weighted argument works with the linear trace differences $a\pm t$ since $\beta_p=1$ by R1332. It yields exponents $3/4+\epsilon$ and $1/2+\epsilon$ for the product outside the largest quartic class in the two respective bounds, without invoking (1).

## The conductor bound and the original contacts

Let $\widetilde\beta$ equal $\beta$ on prime ideals away from $6U$ and one at all primes over $6U$, extended completely multiplicatively. Inert prime ideals away from this set have value one by anticyclotomicity and odd order. The conductor norm and the product of the filled prime norms are both $O(U^2)$. The [fixed imaginary quadratic Hecke Burgess and smooth ideal estimates, R229, §§2–4](R229-cubic-hecke-burgess-and-stronger-conductor-growth.md) therefore give, for each $\eta>0$,
$$
 \left|\sum_{\mathfrak a}\widetilde\beta(\mathfrak a)e^{-N\mathfrak a/X}\right|
                  \ll_\eta U^{3/8+\eta}\sqrt X .                       \tag{6}
$$
This uses the filled Euler factor bound with upper parameter $C'U^2$; fixed ramification and growing ramification are both covered. All analytic constants are for the fixed base $I$.

Fix $1<s<s_0$ and $X=Y^s$. The total exponential weight of $Y$-smooth ideals divisible by an exceptional prime ideal is $o(X)$, since the weight of its multiples is $O(X/N\mathfrak q)$ for $N\mathfrak q\le Y<X$, by the fixed-field ideal count. All the other smooth ideals have value one; the real part on every remaining ideal is at least $-1/2$. The fixed-field smooth ideal formula of R229, (229.10)–(229.12), now gives real part at least
$$
             \operatorname{Res}_{s=1}\zeta_I(s)\,X(1-\tfrac32\log s)+o(X)
                         \gg_s X.
$$
With $Y=P^{1/3}/4$, (6) gives $U^{3/8+\eta}\gg_s P^{s/6}$, yielding the first exponent in (1) by choosing $s$ sufficiently close to $s_0$ and $\eta$ sufficiently small. With $Y=P_\alpha^{2/3}/4$ the identical inequality gives the second. With $Y=M/10$ there are no exceptional prime ideals for the character representing that kernel, by the nonzero quadratic trace polynomial above, so the same argument gives the third exponent. Taking $Y=\sqrt{M_0}/10$ in the last polynomial test gives (1a) in precisely the same way. Bounded products are absorbed into the constants. Finally the product of the chosen coefficient primes dividing $U$ is at most $\sqrt P$ under the hypothesis of (2), proving that assertion. For $V=1$, (3a) gives $P_*\gg P$, and (1) applied to that quartic part gives $U\gg_\epsilon P^{8s_0/9-\epsilon}$. The chosen coefficient primes have product at most $P$, so division gives the stated bound for $U_{\rm ext}$. If $F=I$, all positive odd shifted contacts at $q\ge5$ ramify in the sign field $\mathbf Q(\sqrt{J-1728})$, hence $V=1$. For arbitrary $V$, if $P_*\le\sqrt P$, (5a) and concavity give $P\ll_\eta(2V)^{3+\eta}$. If $P_*\ge\sqrt P$ and $U\le P$, (1) gives $P_*\ll_\eta P^{9/(8s_0)+\eta}$ whereas (3a) gives $P/P_*\ll_\eta(2V)^{3/2+\eta}$. Since $0<(2/3)(1-9/(8s_0))<1/3$, both cases yield the asserted exponent.

For (1b) put $b=\log P_*/\log P$. If $b\le1/2$, then $V\gg_\epsilon P^{1/3-\epsilon}$ and (1) gives the claimed product. If $b\ge1/2$, the exponents supplied by (1) and the majority bound in (3a) add to $(8s_0/9)b+(2/3)(1-b)-O(\epsilon)$, increasing in $b$ and taking value $4s_0/9+1/3$ at $b=1/2$. A prime $q\ge5$ of positive $v_qJ$ cannot have positive $v_q(J-1728)$, so the two radicals are relatively prime and stripping coefficient primes costs at most $P$. This proves both inequalities.

In the inactive branch one can transfer the signs of the effective binary witness to a smaller ideal. Suppose $U=1$. The original binary group is $S_3$ by [R1332, §3](R1332-original-Gaussian-cubic-difference-removal-and-variable-sign-witness.md), without a restriction on the signature of $F$. Indeed the actual quartic comparison gives binary inertia of order at most two at odd primes (including the own coefficient and three), and Lemos excludes a rational two-isogeny. A cyclic cubic field unramified outside two is impossible by Kronecker–Weber. Let $D=|\operatorname{disc}F|$. Choose the [effective R2118 three-cycle](R2118-a-small-odd-three-cycle-and-all-Gaussian-depths.md) at an odd prime $r\le16D$. It is neither a pole nor a selected coefficient, and the true integer trace $a$ over its degree-one good model is odd. If $r$ is inert in $I$, all the exterior traces vanish modulo their levels and $P\mid a$ gives $P\le2\sqrt r$. If $r$ splits, evaluate all the relative signs at the one witness lift $g$. Every cubic part is trivial by R1332, and $t$ is an even Gaussian trace. Each of the two products with weights $S_\pm(g)$ divides its respective integer $a\mp t$, nonzero and of absolute value at most $4\sqrt r$. Therefore
$$
          w-\log(4\sqrt r)\le d(g).
$$
In the proof of (5a) for $U=1$, the local cost is $\log(4\sqrt q)$ instead of $\log(4q^{3/2})$, since the two signed linear traces cannot both vanish at a split prime ($t\ne0$). At a split pole $P\mid q-1$ implies $d(g)\le w/2\le(\log q)/2$, which pays the same smaller cost. The short-ideal representation of this specific $g$ now gives $d(g)\le(1/4+\epsilon)\log(2V)+O_\epsilon(1)$. Consequently
$$
                   P\ll_\epsilon \sqrt D\,(2V)^{1/4+\epsilon}
                      \ll_\epsilon D^{3/4+\epsilon}                    \tag{7}
$$
effectively, using $V\mid D$. This argument needs the uniform bound on each $g$, not merely its average. With the smaller potentially ineffective R1332 witness one likewise has $P\ll_\epsilon D^{1/4-c}(2V)^{1/4+\epsilon}$ for an absolute $c>0$.

For any $U$ let $S$ be the product of primes $q\ge5$ with $v_qJ<0$ odd, and let $R'$ be the radical of $UVS$ away from the chosen coefficients. When $U=1$, the odd part of a quadratic discriminant is squarefree, its dyadic part divides eight, and any prime $q\ge5$ of odd valuation of $J-1728$ belongs either to $V$ or to $S$. Thus $D\le24VS$ and (7) gives $R'\gg_\epsilon P^{1/3-\epsilon}$ effectively after paying at most the product of the selected coefficient primes. When $U>1$, (1b) already applies without $S$. Consequently the single effective bound
$$
                       R'\gg_\epsilon P^{4s_0/9-2/3-\epsilon}
$$
holds for every actual Gaussian input, including trivial, real or imaginary binary sign field, integral and nonintegral $J$, and first and higher levels.



If $U_{\rm ext}=1$, then $U\le P$. The exponent $2s_0/3$ in (1a) is strictly greater than one, so a single cubic kernel bounds $P$ absolutely. 

This proves growth of the actual positive contact support and the stated exclusion when that support is confined to deep coefficients. Unrestricted growing supports and arbitrary first-layer coefficients remain open.
