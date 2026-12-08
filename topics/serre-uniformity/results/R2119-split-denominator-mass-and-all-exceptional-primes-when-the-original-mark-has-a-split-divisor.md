# The split part of the denominator and each CM annihilator of a multiple of the rational Mordell mark

Let $E/\mathbf Q$ be an original non-CM curve, let $J=j(E)$, and let $H$ be its positive reduced denominator. Write $M=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\zeta_3]$, and
$$
                 H_+=\prod_{q\equiv1\bmod3} q^{v_q(H)} .
$$
The actual mark is $R=(c_4,c_6)$ on $y^2=x^3-1728\Delta$, where $c_4^3-c_6^2=1728\Delta$. A rational scaling gives $R$ on $C:y^2=x^3+D$ with $D$ a nonzero sixth-power-free integer, retaining $J=-1728x(R)^3/D$. In the original large exceptional-prime problem this mark has infinite order, as previously proved. The following estimates apply to every such mark of infinite order.

Suppose $R=[m]S$ in $C(\mathbf Q)$, with $m>0$. Let $u>1$ be any divisor of $m$ all of whose prime factors split in $M$, and put $v=m/u$. The two integers can have a common factor. For an effective absolute constant,
$$
                 u v^2 \ll 1+\log H_+.                                      \tag{1}
$$
In particular, if $r$ is the smallest prime divisor of $m$ congruent to $1\bmod3$, then $m^2/r\ll 1+\log H_+$. This holds irrespective of the exponents or number of the other denominator primes. If $H_+=1$ and $m$ has such a divisor, the whole $m$ is bounded by an effective absolute constant, since $r\le m$. One may apply this with the entire prime-to-six part of the content of the mark in the free rational Mordell–Weil group. Indeed, for $l\ge5$ choose a prime $s\nmid6D$ with $s\equiv2\bmod3$, $s\equiv1\bmod l$. Cubing is bijective on $\mathbf F_s$, so $\#C(\mathbf F_s)=s+1\equiv2\bmod l$. Good reduction excludes rational $l$-torsion. The torsion term may therefore be absorbed by multiplication by the given prime-to-six index.

There is also an estimate for individual sets of poles. Suppose additionally $(u,H)=1$. For each $r^a\Vert u$, choose one of the two primes of $\mathcal O$ above $r$ and let $\mathfrak a$ be the product of the chosen powers. There are $2^{\omega(u)-1}$ unordered pairs $\{\mathfrak a,\overline{\mathfrak a}\}$. Let $H_{\{\mathfrak a,\overline{\mathfrak a}\}}$ be the full part of $H$ on split primes $q$ where $C$ has good reduction and where the annihilator of the reduction of $[v]S$ as an $\mathcal O$-module, for one of the two reductions of the CM action, is exactly $\mathfrak a$ or $\overline{\mathfrak a}$. Each such reduction has exact integer order $u$. With a second effective absolute constant one has
$$
 \left|\frac{\log H_{\{\mathfrak a,\overline{\mathfrak a}\}}}{12}
                  -\varphi(u)\widehat h_C([v]S)\right|
             \ll 2^{\omega(u)}\log(2u).                                     \tag{2}
$$
These parts are pairwise coprime. For every sufficiently large $u$ each part contains at least one rational pole. If $u$ is supported on genuine original exceptional primes, $(u,H)=1$ follows from their local potential good reduction. At every one of the resulting poles their original Tate conditions hold in addition to the indicated CM annihilator.

Streng established the ideal-indexed primitive divisor theorem for a fixed CM elliptic curve and point, including split primitive primes and a size estimate. His archimedean estimate in Proposition 3.20 and Theorem 3.21 uses the fixed elliptic logarithm of the chosen point. Here the twist, its rational point, and the multiplier $v$ all vary. Comparison with the conjugate CM endomorphism gives uniform absolute errors and separates the original split denominator, including its full valuations, from all inert poles. [M. Streng, *Divisibility sequences for elliptic curves with complex multiplication*, Algebra & Number Theory 2 (2008), pp. 183–208, Main Theorem, Corollary 1.2, Proposition 3.20, Theorem 3.21](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-p.pdf).

## The fixed curve and local heights

Choose $\delta^6=D$, put $B:y^2=x^3+1$, and carry $Q\in C(\mathbf Q)$ to $\iota Q=(x(Q)/\delta^2,y(Q)/\delta^3)$. All its Galois conjugates are $\mu_6$-multiples on $B$. Set $U=\iota([v]S)$, so $Z=[u]U=\iota R$ and $(12x(Z))^3=-J$. The canonical height is preserved by $\iota$. Every $\iota S$ has degree at most six. There is an effective absolute lower bound $\widehat h_B(\iota S)\ge c_0>0$ for points of infinite order in these degrees. For completeness, on the fixed rational curve there is a computable $C$ with $|h(x(P))/2-\widehat h_B(P)|\le C$, obtained by iterating the degree-four duplication map and its resultant height bound. Enumerate algebraic $x$ of degree at most six and height at most $2(C+1)$ by bounding the coefficients of their primitive integer minimal polynomials. Lift both ordinates where necessary. Run the duplication sequences of the resulting finite set in parallel. For a torsion point an iterate repeats. At an infinite-order point an iterate eventually has naive half-height exceeding $C+1/2$, which supplies a positive lower bound after dividing by its height multiplier $4^a$. Strict comparison can be made with improving arithmetic precision, also in parallel with the equality tests. The minimum of these bounds and $1$ suffices.

Work over a finite Galois field $L/\mathbf Q$ containing $\delta$, $M$, and a fixed normal extension over which $B$ has everywhere good reduction. For example the rational $5$-torsion field of $B$, enlarged by $M$, suffices: $B$ has good reduction away from $2,3$, while at $2,3$ its inertia in the $5$-adic representation is finite by potential good reduction and reduction modulo $5$ is injective on it. The good model over each local field gives a formal depth
$$
 d_w(P)=\tfrac12\max(0,-v_w(x_{\rm good}(P))),\qquad v_w(q)=1\quad(w\mid q).
$$
This definition is independent of the chosen good integral Weierstrass equation: the coordinate changes relating two such equations have unit scale and integral translation. For positive depth it is the valuation of the formal parameter. Its subgroups $d_w(P)\ge s$ for $s>0$ are preserved by all integral CM endomorphisms, including by all six automorphisms in both directions. Indeed endomorphisms extend to the good elliptic scheme and their power series at the identity have integral coefficients. At a prime not dividing the degree, the linear coefficient is a unit, so they preserve positive depths exactly. All comparisons below omit the identity point, which cannot arise from $U$ by a nonzero endomorphism.

Use weights $\lambda_w=[L_w:\mathbf Q_q]/[L:\mathbf Q]$ and the usual archimedean embedding average. Uniformly on $B$,
$$
 \widehat h_B(P)=\sum_{q,w\mid q}\lambda_w d_w(P)\log q
       +\frac{1}{2[L:\mathbf Q]}\sum_{\sigma:L\hookrightarrow\mathbf C}
                         \log^+|x(\sigma P)|+O_B(1).                         \tag{3}
$$
Here $\log^+t=\max(0,\log t)$. The short equation of $B$ is good at $q\ge5$. At $2,3$ its coordinate and a good coordinate differ by a fixed affine change over a fixed good-reduction field. The difference of the two truncated valuations is uniformly bounded by the valuations of its coefficients and inverse coefficients. Averaging these finitely many constants and using the duplication height comparison proves (3) with constants unaffected by $D,S$ or any extension of $L$.

## Comparison with the conjugate ideal

Choose a generator $\alpha$ of $\mathfrak a$. Thus $\alpha\bar\alpha=u$, $(\alpha,\bar\alpha)=1$, and $|\alpha|=\sqrt u$. Write
$$
                b\alpha+c\bar\alpha=1,\qquad |b|+|c|\ll\sqrt u .
$$
One can take $b$ in a fundamental parallelogram for $\bar\alpha\mathcal O$ representing $\alpha^{-1}$ modulo $\bar\alpha$, and then $c=(1-b\alpha)/\bar\alpha$. The same estimates hold for any ideal divisor $\mathfrak b$ of $\mathfrak a$, with $u$ replaced by its norm and $\alpha$ by a generator $\beta$.

For any nonsplit $q$, including the ramified prime $3$, and any $w$ above it, the decomposition group at $w$ surjects onto the decomposition group in $M$, which contains conjugation. An element lifting it preserves depth, sends $U$ to a $\mu_6$-multiple of $U$, and sends $\alpha$ to $\bar\alpha$. Hence $[\alpha]U$ and $[\bar\alpha]U$ have the same depth. Each is at least as deep as $U$. Conversely if their common depth is positive, the displayed Bézout relation shows that $U$ has at least that depth. Consequently
$$
                         d_w([\alpha]U)=d_w(U) \qquad(q\ {\rm nonsplit}).
$$
At a split place there is always the chain
$$
                d_w(U)\le d_w([\alpha]U)\le d_w([u]U),                       \tag{4}
$$
including when the residue characteristic divides $u$. Each positive difference is therefore supported on an actual pole, since every split $q$ is at least seven and
$$
                  d_w([u]U)=\max(0,-v_q(J))/6 .
$$

At infinity use Euclidean distance to zero on the fixed complex torus $\mathbf C/\Lambda$ with its shortest-lift metric. Conjugation and all $\mu_6$ actions are isometries. For every embedding, the conjugate of $\sigma U$ is again a $\mu_6$ multiple of $\sigma U$, so the distances of $[\alpha]\sigma U$ and $[\bar\alpha]\sigma U$ to zero agree. Multiplication by a CM coefficient is Lipschitz with constant its complex absolute value. The bounded Bézout coefficients and the triangle inequality give, with $d$ denoting complex distance,
$$
  (|b|+|c|)^{-1}d(\sigma U,0)\le d([\alpha]\sigma U,0)
                            \le \sqrt u\,d(\sigma U,0).
$$
The function $\tfrac12\log^+|x(P)|-\log^+(1/d(P,0))$ is bounded on the torus away from zero and extends boundedly over zero by the double pole. The archimedean terms of (3) for $U$ and $[\alpha]U$ thus differ by $O(\log(2u))$, an effective absolute error independent of the position of $U$.

Write $F(\beta)=\sum_{q\ {\rm split},\,w\mid q}\lambda_w d_w([\beta]U)\log q$. The canonical height of the CM multiple is $N(\beta)\widehat h_B(U)$ by the degree formula. The preceding comparisons applied to each $\mathfrak b\mid\mathfrak a$ give the two-sided estimate
$$
          F(\beta)-F(1)=(N(\mathfrak b)-1)\widehat h_B(U)
                              + O(\log(2N(\mathfrak b))).                    \tag{5}
$$
In particular (4) gives $(u-1)\widehat h_B(U)\le (\log H_+)/6+C\log(2u)$. Now $\widehat h_B(U)=v^2\widehat h_C(S)\ge c_0v^2$. Above an effective constant the logarithmic term can be absorbed into half the left side. For bounded $u$ both $u/(u-1)$ and $\log(2u)$ are absolutely bounded. This proves (1).

## Recovering the actual primitive parts

Assume $(u,H)=1$. At every split $q\mid u$, the right side of (4) is zero. At every other split $q$, reduce $U$ in the good fiber of $B$ over $w$ and put
$$
          \mathfrak d_w=\{\gamma\in\mathcal O:[\gamma]\overline U_w=0\}.
$$
This is a nonzero ideal, since the residue field is finite. For $\mathfrak b\mid\mathfrak a$, the depth $d_w([\beta]U)$ is positive exactly when $\mathfrak d_w\mid\mathfrak b$. Whenever positive, it is equal to $d_w([u]U)$: the quotient endomorphism $u/\beta$ has degree prime to $q$ and hence unit linear term. The sum of these local depths is finite. Möbius inversion on the ideal divisors of $\mathfrak a$ now gives exactly the mass of the places with $\mathfrak d_w=\mathfrak a$:
$$
 \sum_{\mathfrak b\mid\mathfrak a}\mu(\mathfrak a/\mathfrak b)F(\beta)
              = \sum_{\substack{q\ {\rm split}\\w\mid q,\ \mathfrak d_w=\mathfrak a}}
                       \lambda_w d_w([u]U)\log q .                          \tag{6}
$$
In (5), the constant $F(1)$ cancels. The main term is
$\widehat h_B(U)u\prod_{r\mid u}(1-1/r)=\varphi(u)\widehat h_B(U)$,
since precisely one degree-one prime ideal of each prime $r$ occurs. At most $2^{\omega(u)}$ terms have nonzero Möbius coefficient. The total absolute error in (6) is therefore $\ll 2^{\omega(u)}\log(2u)$.

For a place on the right in (6), $\mathfrak a\cap\mathbf Z=u\mathbf Z$. In fact each of its degree-one prime ideal powers above $r$ has contraction $r^a\mathbf Z$. The order of $\overline U_w$ is thus exactly $u$. The rational curve $C$ has good reduction at this $q$: inertia on the fixed good curve fixes its residue points and sends $U$ to $[\eta]U$ under the twisting marking. A nonidentity $\eta\in\mu_6$ has $N(\eta-1)\le4$, and cannot fix $\overline U_w$ of order divisible by a prime at least seven. Consequently inertia fixes the twisting sixth root (the point action is faithful on the twist), giving $6\mid v_q(D)$ at $q\ge7$ and thus $v_q(D)=0$ in the chosen model. Transfer of the reduction identifies $\overline U_w$ with the image of the original rational $[v]S$ and the indicated reductions of the CM action. In particular $u\mid\#C(\mathbf F_q)$.

For places over the same rational split prime, two conjugate markings change $\overline U$ only by a $\mu_6$ automorphism. An element fixing $M$ preserves its annihilator, and an element inducing conjugation on $M$ conjugates the annihilator. The two primes of $M$ over a split $q$ each account for total local weight $1/2$. Since $\mathfrak a\ne\overline{\mathfrak a}$, the right side of (6) is precisely $\tfrac1{12}\log H_{\{\mathfrak a,\overline{\mathfrak a}\}}$. This proves (2), as well as disjointness of the different unordered pairs. Finally $2^{\omega(u)}\le u^{\log2/\log7}$ and $\varphi(u)\ge u^{\log6/\log7}$, since all prime factors of $u$ are at least seven. With $\widehat h_B(U)\ge c_0$, the main term in (2) exceeds the error for all $u$ greater than an effective absolute threshold. This yields the stated actual pole for each pair.

For example, if all true poles are inert in $M$ and a sufficiently large genuine exceptional prime $p\equiv1\bmod3$ existed with $R\in p C(\mathbf Q)$, (1) applied to $u=p$ would be impossible. The original mark is therefore $p$-primitive, and the previous joint Kummer theorem gives its full translation group at every $p$-power over the original division field with the allowed quadratic abelian extensions. This conclusion concerns the mark at an original exceptional prime. A primitive mark alone places no absolute upper bound on those primes for $E$.

## Bounding every exceptional prime of the original curve

Put $X=1+\log H_+$. Suppose the free content has at least one prime factor $\ell\equiv1\bmod3$. Apply the preceding proof with $u=\ell$ and $U=\iota([m/\ell]S)$, so $Z=[\ell]U$ remains the normalized original mark. Formula (1) gives $\ell\ll X$. The inequality following (5) gives
$$
 \widehat h_B(Z)=\ell^2\widehat h_B(U)
       \le\frac{\ell^2}{\ell-1}\left(\frac{\log H_+}{6}+C\log(2\ell)\right)
       \ll \ell X \ll X^2 .
$$
Since $J=-(12x(Z))^3$ and $h(x(Z))=2\widehat h_B(Z)+O(1)$ on the fixed curve, this yields $h(J)\ll\ell X\ll X^2$. Consequently $H_+\le B_0$ leaves an effectively enumerable finite set of rational $J$, even if no inert pole or inert valuation is fixed. The possible numerators and denominators of $J$ are bounded by exponentiating this height bound. The same argument applies if the divisibility by $\ell$ is given directly as $R=[\ell]S_\ell$.

There is also a direct bound on every actual exceptional prime $p$ of this $E$:
$$
                         p\ll\ell(1+\log H_+)\ll(1+\log H_+)^2 .             \tag{7}
$$
There is no condition that $p$ divides the content or that $p$ splits in $M$. To see this, use the stable-height inequality $h_F(E)\le h(J)/12+O(1)$, with an effective absolute constant (the different standard normalizations of the stable height differ by a fixed additive constant). For $\tau$ in the standard fundamental domain with $j(\tau)=J$, the absolute modular estimate $e^{2\pi\operatorname{Im}\tau}\le |J|+2079$ gives $\max(0,\log\operatorname{Im}\tau)\ll 1+\log(1+h(J))$. Furiò and Lombardo's Theorem 4.1(2), applied over $\mathbf Q$ to the original non-CM curve with image contained in the nonsplit normalizer, gives
$$
 p < 2908\bigl(h_F(E)+2\log p+
                 \tfrac32\max(0,\log\operatorname{Im}\tau)+2\bigr).
$$
For all $p$ above an effectively computable numerical threshold, $5816\log p\le p/2$. Below that threshold the desired linear bound in $1+h(J)$ follows by enlarging its absolute constant. Combining with the preceding height bounds proves (7), including quadratic twists of the same $J$. Thus if all poles are inert and the mark has a split prime factor in its free content, the original exceptional primes themselves are bounded by an effective absolute constant. The argument leaves curves whose marks have no such prime factor.

[Bilu–Parent–Rebolledo, *Rational points on* $X_0^+(p^r)$, Ann. Inst. Fourier 63 (2013), Proposition 4.4(ii)](https://www.numdam.org/item/10.5802/aif.2781.pdf#page=16). [Bilu–Luca–Pizarro-Madariaga, *Rational products of singular moduli*, Proposition 2.1](https://arxiv.org/pdf/1410.1806#page=4). [L. Furiò and D. Lombardo, *Serre's uniformity question and proper subgroups of* $C_{\rm ns}^+(p)$, Theorem 4.1(2)](https://arxiv.org/pdf/2305.17780#page=14).



## All original Cartan depths at once

For each actual exceptional prime $p>37$, let $b_p$ be the largest integer for which the image on $E[p^{b_p}]$ is contained in a nonsplit Cartan normalizer. These integers exist and are finite, and only finitely many such primes occur, by the open image theorem for the original non-CM curve. Put $P(E)=\prod p^{b_p}$, with empty product one. If the original mark has a split prime divisor $\ell$ as above, then for every $\epsilon>0$ there is an effective absolute constant depending only on $\epsilon$ such that
$$
 p^{b_p}\ll \ell X,\qquad
 P(E)\ll_\epsilon(\ell X)^{1+\epsilon}
                 \ll_\epsilon X^{2+2\epsilon},\qquad X=1+\log H_+ .          \tag{8}
$$

Indeed, the integral-period construction in [R1838, Section 1](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) applies to the actual full depths on this same curve. If $d$ is the degree of the compositum of their quadratic Cartan quotient fields, it gives
$$
 P(E)\le \sqrt{10^7}\,d\bigl(\max\{h_F(E),985\}+4\log d\bigr).
$$
For one prime $d=2$, giving the first inequality of (8) directly from $h_F(E)\ll 1+h(J)\ll\ell X$. For the full set, $d\le2^{\omega(P(E))}$. For every $\eta>0$, this implies $d\le C_\eta P(E)^\eta$ with an effective constant: outside the finite set of primes below $2^{1/\eta}$ the factor two is at most the $\eta$-th power of the prime. Also $\log d\le C'_\eta P(E)^\eta$. Since $\ell X\ge1$, the displayed period bound therefore gives
$$
                 P(E)\le C''_\eta P(E)^{2\eta}\ell X .
$$
Taking $\eta=\epsilon/(2(1+\epsilon))$ and raising the resulting inequality to $1/(1-2\eta)=1+\epsilon$ proves (8). If all the original quadratic quotient fields coincide, $d=2$ for the full set as well, and one obtains the sharper $P(E)\ll\ell X$.

The period input is Le Fourn's Proposition 4.1, which is for a non-CM elliptic curve, an abelian surface, and an isogeny over a number field satisfying the integral-period-basis condition. It does not impose the strict quadratic $\mathbf Q$-curve hypothesis of the article's main theorem. R1838 verifies that condition at every embedding for the simultaneous full-depth graph quotient. Root has read both that proof and the original proposition. [S. Le Fourn, *Surjectivity of Galois representations associated with quadratic Q-curves*, Proposition 4.1](https://arxiv.org/pdf/1212.4713#page=19).

## Root audit

The original 13981-character argument was independently read by root and the Kummer worker. Root also read Streng's Main Theorem, Corollary 1.2, Proposition 3.20 and Theorem 3.21 directly. The archimedean comparison uses the shortest-lift torus metric, not chosen representatives of elliptic logarithms. Both metric inequalities are required: the upper Lipschitz bound and the lower bound from coprime conjugate ideals. At every nonsplit place, including ramified three, the local decomposition group supplies conjugation and the formal filtration is intrinsic to good reduction. The variable sextic twist does not enter the constants of the fixed good models of B.

For (2), the hypothesis (u,H)=1 removes the residue characteristics at which the selected ideal degree is not a unit. The Möbius sum then counts exactly one annihilator ideal, with no multiplicity from its proper divisors. For a rational split pole the selected prime of M has weight one half, while v_q(H)=6d_w(Z); hence the coefficient is exactly 1/12. The descent to good reduction of the original C uses the actual rational [v]S and the fact that every nontrivial sextic twist automorphism minus the identity has degree at most four, whereas u has a prime factor at least seven.

The appended exceptional-prime bound was separately reviewed from the displayed inequalities. Root directly checked Bilu–Parent–Rebolledo Proposition 4.4(ii), Bilu–Luca–Pizarro-Madariaga Proposition 2.1, and Furiò–Lombardo Theorem 4.1(2). They apply to the same original j-invariant and give an effective linear bound in 1+h(J) after absorbing the logarithm of p. Thus the final statement is a bound on every actual exceptional prime of E in the specified branch, rather than only a bound on the prime factors of its Mordell–Weil content. The branch with no split prime in that content is retained.

The final depth-product corollary was separately checked by the global worker, including the empty product, finiteness of the maximal depths, the degree of the actual quadratic compositum, and effectiveness of the prime-factor estimate. No bound on that compositum independent of E is assumed.
