# R2007 — The ordinary and supersingular curvatures of the two marked sections and their complete angular norm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md)。以下保留全部证明正文。

# The ordinary and supersingular curvatures of the two marked sections and their complete angular norm

Use the single fixed unary sections $C,S$, and the complete positive Hermitian sum $\mathcal G_r$, in [the moving split sphere](../notes/2026-12-11-the-moving-split-sphere-theta-eigenvector-and-the-actual-hurwitz-quotient-for-the-marked-cm-projection.md). The following calculations take place on a smooth integral local model at the fixed origin. They apply to a finite list of rigidified sections after clearing its one fixed coefficient denominator. They require no $p$-integral divided powers of a chosen abelian logarithm.

Put $x=\wp(z),\ y=x'/2,\ t=-x/y,\ Z=\zeta(z)$ and $b=\sigma(z)/t,\ h=Z-t^{-1}$. In the local differential ring in $t,h,b^{\pm1}$, over the local ring of $E_1$ at $O$, extend $D=d/dz$ by
$$
      Dh=-x+t^{-2}Dt,\qquad Db/b=h+(1-Dt)/t .
$$
Both are regular over $\mathbf Z[1/6]$: $x=t^{-2}+O(t^4),\ Dt=1+O(t^6)$, obtained from the smooth Néron model. The initial point is $O,h=0,b=1$. Every genuine unary section is locally $b^{90}$ times a regular function of $t$ on the elliptic curve. Its ordinary iterates under this regular vector field, evaluated at the initial point, are exactly the Hurwitz derivatives. On the double product use one copy for each coordinate. The involutions by a sixth root of unity give $t\mapsto\epsilon t,h\mapsto\epsilon^{-1}h,b\mapsto b$, fixing the initial point.

In characteristic $p>3$, let $a$ be the Hasse scalar, so $D^p=aD$ on the base elliptic curve. Write $L=D^p-aD$; it is a derivation. On the full local extension
$$
             U=L(b)/b=L(\sigma)/\sigma=Z^p+D^{p-1}Z-aZ,\qquad
              DU=-D^{p-1}x+a x = k .
$$
The Bell polynomial formula $D^p\sigma/\sigma=Z^p+D^{p-1}Z$ follows by grouping the partitions of $p$: every other Bell coefficient is a multiple of $p$. The function $D^{p-1}x-a x$ has zero derivative and only a possible pole at $O$, of order at most $p+1$. Its $p$-th root after extending the constant field would have at most a simple pole, so is constant. Also $U$ is regular in the local model and its value at the initial point is zero by its sixth-root character $\epsilon^{-p}$ (when $a\ne0$ one has $p\equiv1\bmod6$). These are identities of algebraic local functions and evaluated derivatives.

For split $p$, $a\ne0$ and $k=0$ by the nontrivial sixth-root weight of $D^{p-1}x-a x$. Thus for any of the unary sections
$$
                 u_{n+p}(F)=a u_{n+1}(F)\pmod p\quad(n\ge0).                    \tag{1}
$$
Indeed $LF=90U F$ and every derivative of $U$ as well as its initial value vanishes at the initial point. Both sections in the numerator of the marked quotient satisfy the very same recurrence.

For inert $p$, $a=0$ and $k\ne0$. To check the last assertion in the actual Néron frame, the Cartier image of $x\omega,\ \omega=dx/(2y)$, is $k^{1/p}\omega$: the invariant-vector-field Cartier formula gives $k=\omega(D^p)x-D^{p-1}x=-D^{p-1}x$ in this case. Equivalently use a separating parameter and the defining action of Cartier on monomials. Its coefficient is nonzero from the term $x^{p-1}$ of $x(x^3+1)^{(p-1)/2}$, namely $\binom{(p-1)/2}{(p-2)/3}$. Put $\gamma=90 k$, excluding 5. We have $D^p F=90U F$, $D^pU=0$. Therefore $D^{jp}F=(90U)^jF$. Applying $D^a$ and taking the value at the initial point gives zero for $a<j$, and $j!\gamma^j F(0)$ for $a=j<p$. The calculation also holds on one coordinate with the other variable free. If $r=d(p+1),1\le d\le p-2$, its consequences for the two fixed original objects are
$$
 \begin{split}
 u_r(S)&\equiv d!\gamma^d S(0)\pmod p,\\
 \mathcal G_r&\equiv(d+1)(d!)^2(\gamma\bar\gamma)^d
                              \sum_{s\in S_0}|w_+(s)|^2\pmod p .                 \tag{2}
 \end{split}
$$
For the second line, Lucas's theorem leaves only $i=i_1p+i_0,\ j=j_1p+j_0$ with $i_1+j_1=i_0+j_0=d$. Nonzero Hurwitz terms require $i_0\ge i_1,j_0\ge j_1$. Thus $i_0=i_1=t,\ j_0=j_1=d-t$. Each binomial weight is $\binom dt^2$ modulo $p$, while the holomorphic derivative is $t!(d-t)!\gamma^d V_{+,s}(0,0)$. Summing over all $0\le t\le d$ gives (2). All integrations and sums are on the original tensors. The fixed positive algebraic norm $\sum|w_+(s)|^2$ is nonzero; both entries of (2) are therefore units away from a fixed finite set. In particular $J_{r,+}$ is nonzero at every such exponent even when $u_r(C)=0$. In those cases the proof of the moving-sphere formula still applies (its character line is spanned by the nonzero $J_{r,+}^0$); giving exactly zero for the marked Fourier coefficient. For these primes and weights the valuation of the individual classical marked coefficient is exactly $v_p(u_r(C))$. The higher-angular quotient $\mathcal G_r$ contributes no valuation there.

In fact both inert recurrences hold at *every* index:
$$
 \begin{split}
    u_{m+p+1}(F)&=(m+1)\gamma\,u_m(F),\\
    \mathcal G_{m+p+1}&=(m+1)(m+2)(\gamma\bar\gamma)\mathcal G_m
                                      \quad\bmod p,\qquad m\ge0.                 \tag{3}
 \end{split}
$$
For the first identity apply $D^{m+1}$ to $90UF$ at the initial point. For the second use $\mathscr D=D_1D'_1+D_2D'_2$ on the double section and its algebraic coefficient conjugate in independent primed variables. Its $p$th power acts on their product by $90^2(U_1U'_1+U_2U'_2)$. In $\mathscr D^{m+1}$ applied to this expression the initial value requires exactly one derivative on each of the two displayed $U$ factors in the chosen coordinate. At derivative pairs $(i,j)$ with $i+j=m$ the resulting binomial multiples for the two choices are $(m+1)(i+1){m\choose i}$ and $(m+1)(j+1){m\choose i}$. This gives (3) for the full sum with no bound on $m$. Consequently at $r=b+d(p+1)$ where $1\le b<p$, $b+d+1<p$, and $u_b(C)\mathcal G_b$ is a unit at $p$, formula (1) of the moving-sphere theorem gives
$$
                 [q]P_rH_{1,r}\equiv
                   \frac{b+1}{b+d+1}[q]P_bH_{1,b}\pmod p .
$$
The two rising factorials from the numerator have been canceled against the **different** two from the Gram denominator. This is an exterior denominator exclusion also at inert primes off the native residue; on the native residue $b=0$ use (2) and the original $C(0)=0$.

## The fixed ordinary prime 19 and all positive angular weights

There is a stronger unconditional conclusion for the first factor: $u_r(C)\ne0$ for **every** positive multiple of six. At the fixed good split prime $l=19$ its exact valuations are
$$
 v_{19}(u_r(C))=
 \begin{cases}
     0,&r\equiv6,12\bmod18,\\
     1+v_{19}(r),&18\mid r.
 \end{cases}                                                                  \tag{4}
$$
The first two values follow already from (1), since $u_6(C)=35\cdot6!$ and $u_{12}(C)=-1300\cdot12!$ are 19-units. We include the extra argument for the trivial residue class, for which the residue modulo 19 alone vanishes.

Take the connected generator $\pi\mid19$ and $a=\bar\pi$. Over the completed maximal unramified extension the ordinary formal multiplicative parametrization has unit period $\Omega$; write $\mu_C$ for the bounded measure with Amice transform $C(\Omega\log(1+T))$. No bad denominator at 19 enters this fixed section: the [ordinary sigma integrality theorem of Mazur–Stein–Tate, Theorem 1.3](https://www.emis.de/journals/DMJDMV/vol-coates/mazur_stein_tate.pdf) gives the integral normalized sigma in the Néron parameter, with their constant $c=0$ by the order-three CM action and uniqueness. Indeed scaling the parameter by a cubic root gives the same normalized solution and scales $c$ by a nontrivial square of the root. The formal multiplicative parametrization is integral, and the polynomial formula for $C$ has integral local coefficients on using $\sigma(t)/t$ and $t^2x,t^3y$. Thus $\int x^r\,d\mu_C=\Omega^r u_r(C)$, including $r=0$. The old level 180 is prime to 19.

The original unary sector satisfies the [exact split trace and unit-ball identity](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md) with no finite-character translate. In these conventions,
$$
 \int_{\mathbf Z_{19}^\times} x^r\,d\mu_C=
    (1-\eta_C(a)a^{-1}(\pi/a)^r)\,\Omega^r u_r(C).
$$
Here $\eta_C(a)$ is the true old unary eigenvalue of the normalized $W(a)$ acting on $C$, a root of unity. Briefly the discarded coset has indicator $19^{-1}\sum_{\xi^{19}=1}\xi^x$. Its Amice transform is the normalized trace of the translates at the connected 19-torsion. In the common pullback frame the trace identity is $19^{-1}\sum_D C(z+aD)=a^{-1}(W(a)C)((\pi/a)z)$, with the same group of connected points since $a$ is a local unit. This accounts for the displayed Euler factor in all weights, including at $r=0$; the trace uses the theta transport on the line. The constant of the unit-ball measure is therefore exactly zero by $C(0)=0$. At positive $r$ the Euler factor is a 19-unit.

The fixed old computation [from the complete degree-fourteen section](../scripts/check_original_fixed_prime_euler_budgets.py) gave $v_{19}(u_{18}(C))=1$, by exact rational sigma expansion and division. Its public Actions run 48429218560 records the row for $p=19,r=18$; it does not compare any other rank-zero reference. Equivalently the same order-18 rational number is obtained by the independent two-coordinate reconstruction in the last section below. For completeness form
$$
       f(k)=\int_{\mathbf Z_{19}^\times}\exp(k\log\langle x\rangle)\,d\mu_C
                   \qquad(k\in\mathbf Z_{19}).
$$
Its constant vanishes. Its linear coefficient is in $19\mathcal O$ and all coefficients of degree $n\ge2$ are in $19^2\mathcal O$, by $n-v_{19}(n!)\ge2$ and integrality of the measure. The integral converges uniformly on the closed disk. Only the mass statement at weight zero from the theta trace is needed for this argument. For every positive $18\mid r$ the difference $\Omega^r u_r(C)-f(r)$ is the integral of $x^r$ on $19\mathbf Z_{19}$, so it belongs to $19^r\mathcal O$. In particular $18$ is a unit and $f(18)$ has valuation exactly one. The linear coefficient has valuation exactly one. Consequently $f(k)/k$ has valuation one throughout the disk, including at zero by continuation. At every positive $r$ divisible by 18 one has $1+v_{19}(r)<r$. The preceding integral bound gives (4) even without using the precise Euler multiplier in positive weights.

Now for **every sufficiently large inert prime** $p$ and every $1\le d\le p-2$ the scalar at $r=d(p+1)$ in the moving-sphere formula is a nonzero characteristic-zero number, and its exact valuation at the study prime is $v_p(u_r(C))$ up to the fixed old exclusions. Formula (4) supplies the first numerator, while (2) gives the other numerator and denominator units at $p$. In particular no selection by a positive-density progression is necessary for characteristic-zero nonvanishing on the study weights. Finiteness of the usual primary groups still requires information at the varying study place beyond characteristic-zero nonvanishing or the exact valuation at 19.

## Unconditional simultaneous nonvanishing

Fix $b=6$, for which $u_6(C)=35\cdot6!$. Choose a sufficiently large split $l_0$ avoiding this number. Formula (1) shows that $u_r(C)$ is a unit there whenever $r\ge6$ and $r\equiv6\bmod l_0-1$. For those weights having even a single large inert divisor $p+1\mid r$ in the range (2), the *other* numerator $u_r(S)$ and the full denominator $\mathcal G_r$ are units at that study place by (2). Thus the classical individual first coefficient is nonzero on every such weight. In particular requiring $\gcd(5,l_0-1)=1$ gives nonzero first coefficients at every large prime $p\equiv5\bmod(l_0-1)$, a positive-density set of inert primes, with $r=p+1$. The two unit tests use two different places of the very same rational algebraic numerator. Its valuation at the study prime is exactly $v_p(u_{p+1}(C))$; its characteristic-zero nonvanishing does not decide whether that valuation is one.

For an optional version without a study divisor, suppose one positive $b=6k$ has $u_b(C)u_b(S)\ne0$. Choose one fixed sufficiently large split prime $l_0$ coprime to these two actual numbers and their denominators. For every $r\ge b,\ r\equiv b\bmod l_0-1$, (1) makes both derivatives units at this same place; consequently the *actual individual first coefficient* $[q]P_rH_{1,r}$ is nonzero by the scalar identity, independently of the prime divisors of its norm denominator. This uses neither a conjecture about ordinary $p$-adic heights nor a small-prime comparison of different rank-zero reference tensors.

One may insist on $\gcd(b-1,l_0-1)=1$ and $\gcd(l_0-1,N_0^\infty)\mid6$, where in the last notation one retains only prime divisors of the old modulus $N_0$ (supported at $2,3,5$). Indeed require $v_2(l_0-1)=v_3(l_0-1)=1$, $l_0\not\equiv1\bmod5$ and $l_0\not\equiv1\bmod t$ for primes $t\mid b-1$. These finitely many prime progressions are compatible since $6\mid b$. Dirichlet's theorem supplies infinitely many choices before the finitely many additional exclusions.

For any desired fixed $h$, use $a_i=6A^i,\ 1\le i\le k$, $A>1$ coprime to $l_0-1$ and congruent to one modulo $l_0-1$, with $k$ sufficiently large in terms of $h$. Set $D=6A^k,\ r=Dv$, $v=b/6+(l_0-1)u$. Then $r\equiv b\bmod l_0-1$. In the unconditional version use $b=6$ and only the unit of $u_6(C)$ at $l_0$; the simultaneous primes themselves then supply the second unit in (2). The linear forms $a_i v-1$ are admissible: at a prime dividing $l_0-1$ their common residue $b-1$ is nonzero, and elsewhere choose $v=0$. They are primitive by the same argument. The fixed-coefficient Maynard argument of the simultaneous theorem now yields infinitely many $r$ with $h$ distinct actual inert primes $p_i=a_i v-1\asymp_h r$ and bounded $r/(p_i+1)$. The density of this set of $r$ also exceeds the exceptional count for the complex savings there. On these weights the individual nonzero coefficient has unconditional numerator divisibility by $\prod p_i$; cofinite infinite usual parts would give $\prod p_i^2$. Formula (2) identifies the location of each of these extra factors precisely in the single univariate derivative $u_r(C)$. The denominator is a divisor of the explicit finite Gram sum and all these primes are units in that sum.

There is also a cofinal sequence with the exterior Linnik divisibility and assured characteristic-zero nonzero simultaneously. In the exterior ray-prime construction restrict generators by additional fixed ray conditions ensuring $l=N\pi\not\equiv1\bmod t$ for each $t>3$ dividing $l_0-1$. At these $t$ the degree-two residue norm on units is surjective (also in the split algebra), so such a generator class exists. No old prime conflicts with this restriction by the choice of $l_0$. The prime theorem in this one ray class still gives logarithmic exterior mass $\gg Y$. Its least common multiple $D_Y$ with the factor six satisfies $\gcd(D_Y,l_0-1)=6$; the bound $\log D_Y=o(Y)$ is unchanged. Thus the congruences $p+1\equiv0\bmod D_Y,\ p+1\equiv b\bmod l_0-1$ are compatible and primitive for $p$. Apply Linnik to their common progression. Here too use $b=6$ unconditionally: the resulting inert study prime with $r=p+1$ supplies the unit of $u_r(S)$ via (2). The exterior superpolynomial lower bound applies to the very same nonzero genuine first coefficient for these inert study primes. It is still below the general size bound $e^{O(r)}r!$ for the explicit Gram sum.

## The exact finite overlap and the exceptional denominator primes in a split progression

The following check is supplementary to the unconditional proof above and supplies a positive-weight anchor even for exponents without a study divisor. In the basis $B_j=\sigma^{90}x^{3j}$, $0\le j\le15$, the linear functionals $F\mapsto[z^{6k}]F$ for $1\le k\le16$ form a matrix of rank 16 modulo the auxiliary prime 1009. All of the 16 corresponding rational coefficients of $C$ are nonzero. In particular some $b\in\{6,12,\ldots,96\}$ satisfies $u_b(C)u_b(S)\ne0$: otherwise all 16 independent functionals would kill the nonzero section $S$. This is an exact rational implication from full rank over a finite field. It does not require the enormous old finite table to compute the particular $b$.

The complete check uses [the finite overlap script](../scripts/check_marked_theta_jet_overlap.py), with the original section reconstructed to $z^{216}$ by the earlier rational Lagrange expansion in $w=x^{-1/2}$. Independently it constructs every basis column using $q=z^6,\ x=z^{-2}X(q),\ X_1=-1/7$, the recurrence from $x''=6x^2$, and $(\log\sigma)''=-x$. Thus $B_j=q^{15-j}X^{3j}(\sigma/z)^{90}$, and the original degree-fourteen polynomial in this basis is checked coefficientwise in the field against the independent rational source. Gaussian elimination uses positive indices only and reports the independent list $6,12,\dots,96$. The bounds and prime are fixed in the script. The public Actions run 48762234947 reports rank 16 and agreement of both reconstructions. Recorded SHA-256: a15b56b6b8d8ab5a4e231b6f506f2b93602b8c062f7f9c03c977c61e0fb44e69.

There is a simultaneous local **upper** bound on the exterior denominator of the same genuine coefficient. For a split $l$ outside the fixed bad set use the regular model of (1) in four independent coordinates, two for a double section and two for its complex conjugate algebraic coefficients embedded at the same finite place. Let $\mathscr D=D_1D'_1+D_2D'_2$. The definition of the norm gives precisely $\mathcal G_n=\mathscr D^n\sum_s V_{+,s}\overline V_{+,s}$ evaluated at all four origins; here the barred section is in the two primed variables. From (1) separately in each variable, after arbitrary prior derivatives, the binomial identity in characteristic $l$ gives
$$
               \mathcal G_{n+l}=a_l^2\mathcal G_{n+1}\pmod l .
$$
Indeed the two summands of $\mathscr D$ commute and their $l$th powers are $D_i^l D_i'^l$; the terms $\mathscr D^n$ merely supply prior derivatives. In particular for any fixed $b>0$ with $u_b(C)\ne0$ one has $\mathcal G_b>0$. For $r=b+k(l-1),\ k\ge0$, the exterior denominator at $l$ is identically absent unless $l$ divides the fixed old denominator or $\mathcal G_b$. More precisely if $u_b(C)\mathcal G_b$ is a unit, formula (1) for the quotient at the two weights and the scalar ordinary recurrences give
$$
                       [q]P_r H_{1,r}\equiv [q]P_b H_{1,b}\pmod l .
$$
Here the two factors $a_l^k$ in the numerator cancel the factor $a_l^{2k}$ in the *actual* norm; if $u_b(S)$ also is a unit the two coefficients are exterior units, simultaneously at every such split $l$. This comparison does not require the ordinary no-Steinberg-congruence hypothesis at this auxiliary prime.

For the positive anchor just certified one can impose this absence at a superpolynomial product of split exterior primes in a *single* sequence of inert study primes. Take all sufficiently large split $l\le Y$ in one fixed class where $\gcd(b-1,l-1)=1$; such a positive-density class exists by prescribing $l\equiv1\bmod6$ and $l\not\equiv1\bmod t$ for every $t\mid b-1$. Exclude the finitely many fixed numerator and norm primes of the anchor. For $D_Y$ the least common multiple of their $l-1$ with 6, one has $\log D_Y=o(Y)$ by the split exterior theorem, and $\gcd(b-1,D_Y)=1$. Linnik supplies $p\equiv b-1\bmod D_Y$ with $\log p=o(Y)$; the positive representative $b-1$ might itself be a prime. To force $p>Y$ in that case, add one fixed modulus coprime to $D_Y$ on a smaller fixed positive-density prime class: choose a prime $t>b$ coprime to $6(b-1)$, prescribe also $l\not\equiv1\bmod t$, and impose $p\equiv-1\bmod t$ while ensuring $b-1\not\equiv-1\bmod t$. Thus every eligible prime has $p>b-1$ and $p\gg D_Y>Y$ eventually. On this sequence $r=p+1$ has the anchored congruence at every listed $l$. Their logarithmic mass is $\gg Y$, and the valuation of the original individual coefficient is zero at each of them. This excludes all those primes from its **reduced** denominator. It is a set of exterior places, not an Archimedean bound on the contributions from its complement.

For completeness the fixed split place gives congruences to all precisions on an anchored branch of the actual quotient. Fix a sufficiently large split prime $l$, choose a Néron ordinary multiplicative parametrization with unit period $\Omega_l$, and take all four formal variables over the same completed unramified field. Each transported section in the finite Gram sum is integral there. The two-variable Amice measure of the unprimed section and the measure of its coefficient-conjugate in the primed variables have product; push this product forward by $(x_1,x_2,y_1,y_2)\mapsto x_1y_1+x_2y_2$, and add over $s$. The result is a bounded measure $\mu_G$ with $\int x^r\,d\mu_G=\Omega_l^{2r}\mathcal G_r$, by the binomial formula. No norm pushforward of a single section substitutes for this four-variable product. Use similarly the two measures of $C$ and the coefficient-conjugate of $S$. For any pair of positive weights $r,b$ congruent modulo $l-1$, their ordinary moment differences for each of the three measures belong to $l^t\mathcal O$ with
$$
t=\min\{b,r,1+v_l(r-b)\}.
$$
Indeed on units this is the binomial congruence, and on nonunits it follows from the factor $x^{\min(r,b)}$. If $\mathcal G_b$ is a unit, the two denominators are units and division shows $X_r-X_b\in l^t\mathcal O$, where $X_r=[q]P_rH_{1,r}$. The normalizing $\Omega_l$ cancels between numerator and denominator in both quotients. Here we apply the identity at exponents where the denominator is nonzero; unit norm ensures that hypothesis. Equivalently, restricting the three measures to units gives three analytic Mellin functions on each Teichmüller branch. When the norm at $b$ is a unit, its restricted Mellin function is a unit throughout that branch; the quotient of the three restricted functions differs from $X_r$ by at most $l^{-r}$ in the normalized $l$-adic absolute value. Thus at $r=d(p+1)$ the bound applies with $t=\min\{b,d(p+1),1+v_l(d(p+1)-b)\}$, at precisely the split exterior places on this branch. It controls the reduced denominator at that place and does not estimate a sum over its complement.
