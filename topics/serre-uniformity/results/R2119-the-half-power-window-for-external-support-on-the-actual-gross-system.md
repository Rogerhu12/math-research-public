# The half-power window for external support on the actual Gross system

**Proved.** Let $p\equiv3\bmod8$ be an actual exceptional prime of a non-CM elliptic curve over $\mathbf Q$ with invariant $J$. Write $K$ for the actual quadratic quotient, $\delta$ for the sign on binary roots and
$$
 U_0=\prod_{\substack{q\ge5,\ q\ne p\\v_qJ>0,\ 3\nmid v_qJ}} q,\qquad
 S_{\rm odd}=\prod_{\substack{v_qJ<0\\2\nmid v_qJ}}q .
$$
If two is inert in $K$, actual projective inertia there has order three and $\delta$ is unramified there, then
$$
            U_0 S_{\rm odd}\gg_\epsilon p^{1/2-\epsilon}                 \tag{1}
$$
whenever $K$ has class number one, or more generally when $|\operatorname{disc}K|\le p^{1-\eta}$ for fixed $\eta>0$ and sufficiently large $p$ depending also on $\eta$. The implied threshold is ineffective. This includes integral $J$ and arbitrary $\omega(p+1)$. With all widths even, including no poles, (1) forces the **positive** cubic support outside $6p$ itself to be this large. No bound on the positive odd contacts with $1728$ is imposed.

We give the analytic statement also with the second positive dyadic local type. For fixed imaginary quadratic $K$ of class number one, $p$ inert in $K$, take the data $\nu,\sigma,C$ of [the Gross nonvanishing theorem](R2119-nonvanishing-on-the-gross-class-and-rotation-family-and-the-actual-conductor.md), with $C$ fixed. Set $\mu=\nu\sigma$ and $B=N\mathfrak f^{(2p)}(\mu)$. Allow either

* two inert, with $\nu$ of conductor exponent one and $\sigma$ unramified there, or
* two ramified, with $\mu$ unramified there.

If $\sqrt B\le p^{1/2-\epsilon}$, then for sufficiently large $p$ one has
$$
           L((f_\lambda)_K,\nu^j\sigma,1)\ne0                          \tag{2}
$$
for some exact-conductor-two Gross form and some $j$ prime to the order of $\nu$. This is a statement about the simultaneous family, without an assumption on actual occurrence.

## 1. Local checks and length

Write $d=|\operatorname{disc}K|$, $k=\mathbf Q(\sqrt{-p})$, $R=kK$, $F_0=R^+$. The discriminants of the two imaginary fields are coprime, $D_{F_0}=dp$, and $R/F_0$ is unramified at finite places by the biquadratic discriminant formula. Use (4)–(6) of the Gross nonvanishing theorem. For odd lifts of $j$ used there the twisted character is $\mu^j$ and is primitive on the same conductor. At $p$ its order on residue units is at least $(p+1)/(2C)>4$ for large $p$, excluding any cancellation with the quartic labels. At two in the second case $R$ has one prime of norm four. The norm to the unramified quadratic $k_2$ from the ramified extension squares on residue units. Hence the pulled-back cubic remains nontrivial and the other character is unramified. This gives exponent one and no Euler factor, with the extra sign minus by [the dyadic calculation, §2](R2119-the-exact-dyadic-test-for-quadratically-many-even-sign-rankin-zeros-in-an-original-neighbour-field.md). All signs are positive in both cases. Consequently the same weighted central identity holds with
$$
       Q=4d^2p^4B^2,\quad H=Q^{1/4}/(2\pi)\asymp_K p^{1+b},
                 \qquad b=\log\sqrt B/\log p\le1/2-\epsilon .
$$
The polynomial $P(s)$ in the weight is $1+2\cdot4^{-s}$ in the first case and one in the second.

## 2. A positive real-generator contribution

Use the same average over ring class characters and unit powers. On the part with real generator for the norm to $k$, the descent (8)–(10) in the Gross theorem uses ideals away from two and $R/F_0$ unramified at finite places. It applies unchanged at even $d$. Thus for each $j$ the Euler identity (1) of [the positive-power proof](R2119-positive-powers-for-both-the-moving-field-and-the-missing-rotation-index.md) holds with $\eta_j=(\chi_k\circ N_{K/\mathbf Q})\mu^{2j}$. Both $\eta_j$ and $\eta_j^2$ remain nontrivial on units at $p$.

Here are the changes for longer external conductor in §§2–4 of that proof. For the rational character of conductor $p$ take the undeleted estimate with period one for the bounded multiplier. For $X\ge p^{.33}$ remove the primes in $S=\{2,p\}\cup\{\ell:\ell\mid B\}$ by inclusion-exclusion. Divisors up to $p^{.01}$ retain the bound there starting at $p^{.32}$ and larger ones save $O(Xp^{-.01+o(1)})$ trivially. The number of divisors is $p^{o(1)}$. For $\chi_K$ the threshold $p^{.01}$ still works by periodicity.

For the ideal character take threshold $X\ge p^{.63+b}$. In the disk summation over $\mathcal O_K$ one can use a rational period $D_*\ll_K\sqrt B$ in the bounded multiplier. Indeed the conductor ideal is stable by anticyclotomicity. At any split or inert external prime the rational period factor $\ell^a$ for conductor exponent $a$ is paid exactly by the square root of its norm. At a ramified prime the required factor $\ell^{\lceil a/2\rceil}$ loses at most $\sqrt\ell$, bounded over the fixed ramified support. This retains the deletion test when squaring lowers the conductor. The period at two is bounded, the class representative is the unit ideal, and the argument uses an integral basis also for even discriminant.

In the translated average replace the first radius by $p^{.255-b/2}$ and keep the second radius $p^{.045}$. The first radius is at least $p^{.005}$, so the set size is $\asymp_K p^{.51-b}$. The shifts have length $O_K(p^{.30+b/2})$, giving a relative boundary loss $O_K(p^{-.015})$ in a disk of radius $\sqrt X$. With $A$ the first set size, the second moment in that proof now has factor $1+Xp^{.51-b}/p^2$, by spacing $p$ between congruent products. The complete twenty-fourth moment is unchanged since the second set has size $\asymp_K p^{.09}$. Thus the parenthesis in the Hölder bound becomes
$$
                      \frac{p}{XA}+\frac{p^{.51-b}}{pA}
                                   \ll_K p^{-.14}.
$$
For $X\ge p^{10}$ completion by boundary tiles gives $O_K(p^3\sqrt X)$ since $D_*\ll_K p^{1/2}$. These estimates hold also with $\eta_j^2$. The three partial sums therefore save at least $p^{-1/3000}$ above their respective thresholds.

The correction cutoff $p^{.01}$ gives product of the four short lengths $p^{.98+b}$, smaller by a power than $H$. Thus the weight replacement and positive Euler logarithm argument of §§3–4 of the positive-power proof give the real contribution for every $j$ as
$$
                    P(1)D_j(1)+O_K(p^{-.0002}),\qquad
                       D_j(1)\gg_{K,\delta'} p^{-\delta'}
$$
for every $\delta'>0$. Here $D_j$ is the Euler product (1) there. In particular the tail beyond $p^{10}$ remains negligible by the same rapid decay since $H\ll_K p^{3/2}$, and all deleted reciprocal factors still cost only $p^{o(1)}$.

## 3. Nonreal generators

Take $0<\epsilon<1/2$. By rapid decay truncate the central identity at $2\sqrt{N\mathfrak A}\ll H p^{\epsilon/4}$. The unit average gives the Ramanujan ratio at order $t$, bounded by $1/\varphi(t)$, and at most $48Ct$ projective residue directions at that order by the product formula of §3 in the Gross proof. Both norm ideals are principal on the surviving terms, by the class average and $h(K)=1$. At dyadic scale $2\sqrt{N\mathfrak A}\asymp Z$ write their generators as $(x+y\sqrt{-p})/2$ and $(u+v\sqrt{-d})/2$, using even $u$ at even discriminant. The nonreal part has $y\ne0$ and
$$
                   x^2+p y^2=u^2+d v^2\ll Z^2.
$$
The absolute weight is $O(1/Z)$ and each norm gives at most $p^{o(1)}$ ideals. By [the dual conic estimate](R2119-the-three-halves-scale-by-dual-conics-and-two-cosets-at-each-discriminant.md), each direction costs at most
$$
      p^{o(1)}\left(p^{-1/3}+(Z/p^{3/2})^{2/3}\right)
                  \ll_K p^{o(1)}(p^{-1/3}+p^{-\epsilon/2}).
$$
The sum of $t/\varphi(t)$ over divisors of the order of $\mu$ is $p^{o(1)}$. The nonreal contribution thus saves a power, proving (2) by choosing $\delta'$ small in §2.

## 4. Original support

The [trace-plane theorem](R2119-a-trace-plane-and-a-near-linear-discriminant-bound-for-every-nonprincipal-rotation-field.md) already forces class number one for $d\le p^{1-\eta}$ and sufficiently large $p$. For those nine fields [the full-height theorem](R2119-full-absolute-height-from-a-single-missing-cm-rotation-for-every-actual-field-and-either-congruence-class.md) forces every allowed order on the indicated system.

In the first dyadic case take a primitive rotation of order $p+1$ and $\sigma=\delta|_{G_K}$. Its local kernel at $p$ is bounded by twelve by [R21, Theorem A](R21-twelfth-power-signature-and-cm-twists.md). The [actual conductor calculation](R2119-a-moving-rotation-field-and-exact-cancellation-of-positive-odd-shifted-contacts.md) gives $\sqrt B\asymp U_0 S_{\rm odd}$. The positive odd shifted contacts cancel. Since the full primitive order occurs, [the common-order theorem](R2119-one-rotation-order-for-all-ideal-class-twists-of-the-gross-system.md) forces every central value of (2) to vanish. This contradiction when $\sqrt B\le p^{1/2-\epsilon}$ proves (1), allowing a smaller $\epsilon$ to absorb fixed factors.

For completeness, in the ramified case $K=\mathbf Q(\sqrt{-d_0})$ with $d_0$ odd and $v_2(J-1728)$ even, take $m=(p+1)/\gcd(6,p+1)$. It kills both $T[2]$ and $T[3]$ with bounded index, so the dyadic test §3 makes the product unramified and its coefficient-prime kernel is at most $72$. At every linear positive odd $1728$ contact the binary sign survives, while cubic inertia is killed, reflected contacts are unramified on restriction to $K$, and the binary sign survives at odd-width poles. Thus $\sqrt B\asymp V_C S_{\rm odd}$ with $V_C$ the linear positive odd shifted radical outside $6p$. The same argument implies $V_C S_{\rm odd}\gg_\epsilon p^{1/2-\epsilon}$. In the class-number-one case here $K=\mathbf Q(i)$ and this last consequence is weaker than [the available binary rows](R2119-the-two-available-binary-rows-up-to-the-quadratic-scale-outside-the-gaussian-field.md): the even valuation gives a unit dyadic squareclass, so precisely one of $\delta,\delta\chi_{-4}$ is unramified at two, their infinity signs are opposite, and at least one row applies. We count only (1) as a new original support consequence of this argument.
