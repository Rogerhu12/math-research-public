# R2614 — A nonatomic Euler product forces strict half-length and density-one nonvanishing in moving cyclotomic packets

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-nonatomic-euler-product-forces-strict-half-length-and-density-one-nonvanishing-in-moving-cyclotomic-packets.md)。以下保留全部证明正文。

# A nonatomic Euler product forces strict half-length and density-one nonvanishing in moving cyclotomic packets

Fix $d\ge3$, put $t=\varphi(d)$, and restrict to primes $p\equiv1\bmod d$. Let $h=(p-1)/d$, choose a primitive order-$d$ character $\eta_p\bmod p$, and let $\psi$ be a fixed primitive quadratic Dirichlet character, allowing the trivial character. At primes where $\eta_p\psi$ is odd, **outside a set of relative density zero**, one has
$$
   \sum_{a\in(\mathbf Z/d)^\times}
               v_p\!\left(B_{1,\eta_p^a\psi}\right)<t/2 .                        \tag{1}
$$
Choose one embedding of $\mathbf Q(\zeta_d)$ at $p$ throughout the sum. The statement is independent of both choices. The summands are nonnegative integers at all sufficiently large $p$. It holds simultaneously for any fixed finite list of $d,\psi$ and after restricting to compatible fixed abelian Frobenius conditions over $\mathbf Q(\zeta_d)$, with the usual positive-density prime progressions in particular. When a parity in this note is specified one restricts to the residue classes on which it holds.

For every fixed $\epsilon>0$ the exceptional count up to $X$ is $O_{d,\psi,\epsilon}(X/(\log X)^{11/10-\epsilon})$, with dependence on the fixed initial condition when one is imposed.

Here are four consequences.

* On a relative-density-one set where $\eta_p$ is even, strictly more than half the residues $E_{ah}\bmod p$ for $a\in(\mathbf Z/d)^\times$ are nonzero. On a relative-density-one set where $\eta_p$ is odd, strictly more than half the residues $B_{1+ah}\bmod p$ are nonzero. In each assertion $a$ denotes its least positive representative. In particular the complete pairs at $d=3,4,6$ are simultaneously nonzero whenever the respective parity applies. For any multiplicative translate of either index set there is a pair of good indices matched by that translate.
* For every fixed multiquadratic $H/\mathbf Q$ and $d=3,4,6$, outside a relative-density-zero set of $p\equiv1\bmod d$, the **entire $p$-ideal class group** of $H C_{p,d}$ vanishes, where $C_{p,d}$ is the degree-$d$ subfield of $\mathbf Q(\zeta_p)$. More generally the strict primitive half-length bound holds for the cyclic fields of the individual characters of any fixed degree, in either parity.
* In particular both rank-two-CM progressions in [R2610](R2610-simultaneous-nonvanishing-of-two-moving-euler-or-bernoulli-residues-and-the-full-quartic-cyclotomic-class-group.md) admit its simultaneous class-group and moving-index conclusions on a set of **relative density one**. For the Gaussian two-axis quartic quotient of [R2606](R2606-strict-primitive-class-number-bounds-in-the-original-split-and-inert-cm-division-fields.md), the only possible bottom $p$-class groups are zero and $(\mathbf Z/p)^2$ on a relative-density-one subset of all $p\equiv1\bmod16$. The eleven nontrivial tame characters in R2610 vanish throughout the wild tower on a relative-density-one subset of its prescribed negative-spin progression.
* There is a limiting distribution, without atoms, for the real normalized norm $|N B_{1,\eta_p\psi}|/p^{t/2}$. The strict inequality comes from the discreteness of positive integers, not from forcing this random quantity below one.

R2610 had obtained the quartic statements on positive-density subsets by making finitely many Euler products small. Its approximation at one and local variance argument are used below. The absence of atoms, a change from smallness to a discrete-value test, the density-one conclusion, the general orders and the full sextic consequences are additional here.

## Arithmetic normalization

Let $k_d=\mathbf Q(\zeta_d)$, and $f_\psi$ be the conductor of $\psi$. We exclude the fixed primes dividing $d f_\psi$. At either orientation of the varying character, $\eta_p^a\psi$ for $(a,d)=1$ is primitive of conductor $p f_\psi$ and is odd under the hypothesis. The coefficient field of $\eta_p$ is $k_d$ and $\psi$ is rational-valued. By the functional equation of primitive odd Dirichlet $L$-functions, conjugating the first generalized Bernoulli number gives the exact identity
$$
 \frac{\bigl|N_{k_d/\mathbf Q}B_{1,\eta_p\psi}\bigr|}{p^{t/2}}
     =\left(\frac{\sqrt{f_\psi}}{\pi}\right)^t
                       \prod_{(a,d)=1}|L(1,\eta_p^a\psi)|.                      \tag{2}
$$
Absolute values remove the Gauss sum phases.

There is an integer $C$ depending only on $\psi$ for which $C B_{1,\eta_p\psi}$ is an algebraic integer for all sufficiently large $p$. Indeed, if $\psi$ is nontrivial, group the defining sum by the lifts $x+jp$ of $x\bmod p$. The sum of $\psi(x+jp)$ over $0\le j<f_\psi$ is zero, leaving denominator at most $f_\psi$. For $\psi=1$, the only apparent denominator is $p$. At each prime of $k_d$ above $p$, the numerator $\sum_{x=1}^{p-1}x\eta_p(x)$ reduces to the sum of $x^{1+ah}$ for some $(a,d)=1$. These exponents are between $1$ and $p-1$ strictly for $h>1$, so the sums vanish. As $p$ splits completely and is unramified in $k_d$, $p$ divides the numerator in its integer ring. We can therefore use the integer norm $N(C B_{1,\eta_p\psi})$ in (2). Its $p$-valuation is exactly the left side of (1).

## Limiting local variables over the fixed cyclotomic field

It suffices to count degree-one prime ideals $\mathfrak p$ over rational $p$ in $k_d$. Choose $\eta_{\mathfrak p}(r)=(r/\mathfrak p)_d$ for rational $r$ prime to $pd$. It is a primitive order-$d$ Dirichlet character modulo $p$; varying the prime above a given $p$ conjugates it, so the product in (2) is unchanged. For each rational prime $r$ away from a fixed finite set $S_0$, the value is Frobenius on $\sqrt[d]r$ over $k_d$. The characters for distinct such $r$ are independent and uniform in $\mu_d$ in finite tuples subject to any given fixed abelian class condition: valuation one at a fresh unramified prime of $k_d$ yields an independent inertia axis of exact order $d$. Include in $S_0$ all primes ramifying in any fixed conditions, in $k_d$, and in $\psi$. We may further condition on the finite possibilities for the local values at $S_0$. This only partitions the positive-density family into finitely many fixed classes.

The vector of logarithms $\log|L(1,\eta_{\mathfrak p}^a\psi)|$ has a limiting distribution obtained from the random independent variables $Z_r\in\mu_d$ just described. Concretely, replace each local factor at $r\notin S_0$ by $(1-\psi(r)Z_r^a/r)^{-1}$; the finite factors at $S_0$ have the chosen conditional values. We give the tail justification because the discreteness argument uses weak convergence. As in R2610, on each dyadic interval $X/2<p\le X$, a logarithmic Euler product smoothed at $Z=(\log X)^{C_d}$ differs from the true logarithm by $o(1)$ outside $O_d(\sqrt X)$ rational primes. This follows from the varying-conductor zero-density bound of [Thorner–Zaman, Theorem 1.2](https://arxiv.org/pdf/1906.07717) over $\mathbf Q$ and a fixed-width shift of the Mellin integral. Every exceptional primitive character identifies the large rational $p$ from its conductor. Only a fixed number of powers and twists are under consideration. Terms with $r>Z(\log X)^2$ have negligible weight; powers at least two with $r>y$ contribute $O(1/y)$.

The mean square of the first-power tail over $r>y$ for each fixed $a$ is at most $\sum_{r>y}r^{-2}+o_y(1)$ as $X\to\infty$, under the fixed initial class condition. An off-diagonal pair $r\ne r'$ contributes a finite-order Hecke character over $k_d$ defined by $(r/r')^a$ in Kummer theory, times an initial-condition character. It has order exactly $d$ on fresh inertia at $r$, hence is nonreal since $d\ge3$. Its conductor has norm polylogarithmic in $X$: at primes above $r,r'$ away from $d$ the conductor exponent is one, while the local possibilities at the fixed primes dividing $d$ are finite since $k_{d,v}^\times/k_{d,v}^{\times d}$ is finite. The Hecke prime ideal theorem for nonreal characters in uniform polylogarithmic conductor ranges gives the required cancellation for all polylogarithmically many pairs. Degree-greater-than-one prime ideals cost $O_d(\sqrt X\log X)$ and can be omitted. [Maynard, Lemmas 4.4–4.5](https://doi.org/10.1017/fmp.2019.8)

The same tail bound holds for the independent random model, by orthogonality; its log series converges in $L^2$ after adding the absolutely summable higher powers. Finite factors converge in law by Chebotarev, and tails tend to zero in probability on both sides. Approximation of bounded Lipschitz test functions first by a fixed truncation and then by the full product now proves the asserted weak convergence. It holds for the real sum
$$
                \sum_{(a,d)=1}\log|L(1,\eta_{\mathfrak p}^a\psi)|
$$
and by continuous mapping for the right side of (2). The same distribution holds on prime counts up to $X$ by dyadic summation.

## No atoms and the integer test

At an unramified rational prime $r$ with $\psi(r)=1$ the random local log contribution to the last sum is
$$
                   g_r(z)=-\sum_{(a,d)=1}\log|1-z^a/r|.
$$
For a fixed primitive $\zeta\in\mu_d$, $g_r(1)>g_r(\zeta)$, since $|1-\zeta^a/r|>1-1/r$ term by term. There are infinitely many such $r$ outside $S_0$. Choose any $N$ of them and condition on all the other random variables. Among the $N$ chosen, the number $M$ taking values in $\{1,\zeta\}$ has binomial distribution with parameters $N,2/d$. Conditional on their positions and on the other values, these $M$ choices are independent fair binary choices with strictly positive differences $g_r(1)-g_r(\zeta)$. The subsets producing any specified real sum form an antichain under inclusion. By Sperner's theorem the probability of that sum is at most $\binom{M}{\lfloor M/2\rfloor}/2^M\ll1/\sqrt{1+M}$. Its expectation tends to zero as $N\to\infty$. Thus the limiting distribution of the log sum has no atoms. Exponentiation, fixed nonzero multiples and the finite mixture over $S_0$ preserve this property.

If $v_p(N(CB_{1,\eta_p\psi}))\ge t/2$, then
$$
                     |N(CB_{1,\eta_p\psi})|/p^{t/2}\in\mathbf Z_{\ge1}.
$$
The exponent is integral for $d\ge3$, and none of these Bernoulli numbers is zero by (2). The positive integers form a closed subset of the real line. By weak convergence and the closed-set inequality, the upper density of this event is at most its probability in the limiting law, which is zero. This proves (1), with a finite intersection for any fixed list of parameters. No boundedness assumption on the varying positive integer is needed.

## A logarithmic saving in the exceptional prime count

For fixed parameters and every $\epsilon>0$ the number of exceptional rational primes in (1) up to $X$ is in fact
$$
                    O_{d,\psi,\epsilon}\bigl(X/(\log X)^{11/10-\epsilon}\bigr),   \tag{3}
$$
with dependence also on any fixed Frobenius condition. We include the finite-scale argument. In a dyadic interval put
$$
     Y=\sqrt{\log X}/\log\log X,\qquad \delta=Y^{-2/5}.
$$
Let $S_Y$ be the sum of the logs of the complete Euler factors up to $Y$ for the $t$ characters on the right in (2), including the fixed logarithmic constant needed to normalize $|N(CB_{1,\eta_p\psi})|/p^{t/2}$. Outside the zero-density-rectangle exceptional set, the mean-square estimate for the smoothed log tail past $Y$ is $O_{d,\psi}(1/Y)$, up to $O((\log X)^{-10})$. This time the initial Frobenius class is fixed throughout; the nonreal cross-character estimate is uniform for all the pairs up to $Z(\log X)^2$. One may bound the second moment of the smoothed prime polynomial on **all** primes first, then discard the $O(\sqrt X)$ zero-density exceptions when invoking the log approximation. The higher-power tail is $O_d(1/Y)$. The smoothing error on $r\le Y$ is $o(\delta)$, upon enlarging the fixed exponent in $Z$: for $r^j\le\sqrt Z$ use $1-\exp(-r^j/Z)\le r^j/Z$, while the sum of reciprocals of higher prime powers $r^j>\sqrt Z$, $j\ge2$, is $O(Z^{-1/4}\log Z)$. The Mellin-shift error can likewise be made $O((\log X)^{-10})$. Thus outside a fraction $O(Y^{-1/5})$ the true normalized logarithm is within a fixed constant multiple of $\delta$ of $S_Y$.

We need an upper comparison with the finite random model at this growing $Y$. The initial finite abelian field and all the Kummer extensions from rational primes $r\le Y$ have an abelian compositum over $k_d$ whose group has order $\exp(O_d(Y))$ and all of whose characters have conductor norm $\exp(O_d(Y))$. Away from $d$ the growing modulus is supported with tame exponent one, and at the fixed primes over $d$ all local exponent-$d$ Kummer possibilities are bounded. Both bounds lie in $\exp(o(\sqrt{\log X}))$. By finite character orthogonality and the uniform prime ideal theorem, the weighted count in any individual Frobenius class $g$ of a group of order $J$ is at most $O(X/J)+O(X\exp(-c\sqrt{\log X}))$. The trivial Fourier term gives the first term; there is at most one primitive real exceptional character, and its possible real-zero term in the dyadic count is in absolute value $O(X/J)$. The others give the error just stated. Imprimitive factors at modulus primes and terms from higher powers or residue degrees can be absorbed in that error. Since $J=\exp(o(\sqrt{\log X}))$, for any union of classes the proportion among the relevant fixed-class prime ideals is bounded above by a fixed constant times its uniform finite-model probability plus $O(\exp(-c'\sqrt{\log X}))$. This upper comparison suffices and does not require removing a possible exceptional real character.

For primes with the tail under control, a positive integer value of the normalized norm requires $S_Y$ within $O(\delta)$ of $\log m$ for some $1\le m\ll(\log Y)^t$: the deterministic finite Euler product is at most a fixed constant times $\prod_{r\le Y}(1-1/r)^{-t}$. In the finite model take the primes $r\le y=c_1Y^{2/5}$ with $\psi(r)=1$, excluding $S_0$, where $c_1>0$ is sufficiently small. There are $\gg_\psi y/\log y$ such primes. At each, $g_r(1)-g_r(\zeta)\ge c_d/r$ for all sufficiently large $r$, as follows by expanding the logarithms at zero or from $1-\Re(\zeta^a)>0$. The difference exceeds the length of each test interval of width $O(\delta)$ by the choice of $c_1$. Consequently the subsets landing in *an interval* are still an antichain, and the two-choice argument used above bounds the probability by $O_d(\sqrt{\log y/y})$. Summing over the possible integers and using the finite upper comparison gives $Y^{-1/5}(\log Y)^{O_d(1)}$ for the exceptional proportion, including the tail exceptions. Substitution of $Y$ and dyadic summation prove (3).

## Moving residues and the whole small-degree cyclotomic fields

In the even-$\eta_p$ case take $\psi=\chi_{-4}$. At a prime of $k_d$ over $p$ the powers $\eta_p^a$ reduce to the powers $x^{ah}$ of the residue variable in some order. For any positive even $n=ah<p-1$, the corresponding reduction of $B_{1,\eta_p^a\chi_{-4}}$ is $-E_n/2$. Here is a verification also for $p\equiv3\bmod4$. As in (8) of R2610 the defining sum grouped by lifts $x+jp$ has coefficient $-\tfrac12(1,1,-1,-1)$ according to $x\bmod4$ if $p\equiv1\bmod4$. The exponential sum of that periodic sign vector, truncated to $0\le x<p$, reduces in degrees below $p$ to $\operatorname{sech}t$. For $p\equiv3\bmod4$ the coefficient is instead $+\tfrac12(1,-1,-1,1)$. Writing $z=e^t$, its truncated generating polynomial is
$$
       \frac{1-z}{1+z^2}(1-z^{p-3})+z^{p-3}(1-z-z^2)
              \equiv -\frac{2z}{1+z^2}\pmod{p,t^p}.
$$
Here $z^{p-3}\equiv z^{-3}$. This proves the same Euler reduction; the artificial $x=0$ term contributes nothing for $n>0$. For odd $\eta_p$ take $\psi=1$. Formula (9) of R2610 gives $B_{1,\omega^{ah}}\equiv B_{1+ah}/(1+ah)\bmod p$, by Teichmüller reduction modulo $p^2$, Faulhaber's formula and the ordinary Kummer congruence. Thus each zero moving residue costs at least one in (1), proving the strict-majority statements. Two subsets of the same finite group of size greater than half intersect after any prescribed translation; this also gives a pair of inverse or opposite indices when the relevant translation is multiplication by $-1$.

For the class group implications let $\varphi=\eta_p\psi$ cut out a cyclic field $F$ of fixed degree $m$. Here $m=d$ or $2d$, and the latter possibility only occurs for odd $d$ and nontrivial $\psi$, so $\varphi(m)=\varphi(d)$, with $\varphi(m)$ in this sentence denoting Euler's totient. For all large $p$ the absolute degree is prime to $p$ and the primitive rational subgroup idempotent is integral over $\mathbf Z_p$. If the character is odd, $F$ is CM. In any subfield of this cyclic extension, the classical relative class number formula at an odd $p$ identifies the $p$-valuation of the order of its minus class group with the sum of $p$-valuations of $B_{1,\xi}$ over its odd Dirichlet characters $\xi$, using their primitive conductors. Indeed the roots of unity and the Hasse unit index are $p$-units for bounded degrees and sufficiently large $p$, and this is the quotient of the two analytic class number formulas, with the usual regulator ratio for a CM field. In a totally real subfield there are no odd terms on either side. Taking the Möbius combination over subfields gives the same identity for the faithful packet in $F$: lower $p$-class groups identify with the corresponding invariants by restriction and norm, so the combinations isolate exact-order components. All faithful characters of this odd packet are $\eta_p^a\psi$ up to permutation. Consequently (1) is also the strict $p$-class length bound for this packet.

For even $\varphi$, $F$ is totally real, and the same strict length bound holds on a density-one set by the regulator argument. We spell out the adjustment to [R2606](R2606-strict-primitive-class-number-bounds-in-the-original-split-and-inert-cm-division-fields.md). At the study prime the inertia has order $d$; the faithful characters all have conductor at most $f_\psi p$. The totally real logarithmic unit representation is the regular representation of $\operatorname{Gal}(F/\mathbf Q)$ minus its trivial character. A nonzero faithful log vector has trivial stabilizer; for a nontrivial study inertia element $\tau$, the norm of $\tau u/u-1$ for its representing unit is divisible by a fixed positive power of $p$, hence $h(u)\gg_m\log p$. Packing in primitive rank $\varphi(m)$ gives primitive covolume $\gg_m(\log p)^{\varphi(m)}$. In the strong ambiguous formula of R2143 the unit Herbrand quotient for each subgroup is again the reciprocal of its order, since the infinite place splits completely into real embeddings and the unit representation is regular minus trivial. The proof of the exact projected-lattice cancellation carries over verbatim with one real log at each place. All constants from archimedean normalization, subgroup orders, roots of unity and fixed degree are bounded. Equivalently, the resulting primitive integer has upper bound
$$
        \ll_{m,\psi}
        \frac{p^{\varphi(m)/2}}{(\log p)^{\varphi(m)}}
                    \prod_{(a,d)=1}|L(1,\eta_p^a\psi)|.
$$
The finite-conductor zero-density bound of R2606 gives $|L(1,\eta_p^a\psi)|\ll_{m,\psi}(\log\log p)^2$ except at $O_{m,\psi}(\sqrt X)$ study primes in a dyadic interval. This proves the strict bound, including the asserted exceptional count, for the real primitive packet as well.

Finally the characters of $HC_{p,d}$, with $d=3,4,6$, are $\eta_p^a\psi$ for quadratic characters $\psi$ of the fixed $H$ and $0\le a<d$. Fixed or quadratic characters give fixed fields or quadratic discriminants $O_H(p)$ with class number less than $p$ for large $p$. All others come from primitive order $3,4,6$ powers of the study character with a fixed quadratic twist. Their primitive bounds are strictly less than one. Descend each character to the cyclic field cutting it out and use the integral norm and extension idempotents to deduce that the complete class group is $p$-free. On intersections of the finitely many prescribed progressions, all conclusions hold simultaneously. For example $p\equiv1\bmod24$ supports the complete quartic, cubic and sextic Euler pairs at once (the quartic character is even because $8\mid p-1$).

As a further small-degree consequence, for each $d=5,8,12$ the *entire* $p$-part of $\operatorname{Cl}(C_{p,d})$ has order at most $p$ on a relative-density-one set of $p\equiv1\bmod d$. Every proper divisor of these $d$ has totient at most two, and its class packet just treated vanishes (the quadratic case follows from the class number bound). The sole remaining packet has totient four and hence length strictly less than two, in either parity.

The characters actually addressed have fixed orders while $p$ varies. The unshifted isogeny character of the rank-two elliptic curve in R2606 has increasing order, so these horizontal nonvanishing results leave that case open.
