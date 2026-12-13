# R2842 — All tame characters in the full cyclotomic tower and a cubic-conductor bound for its rank

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-all-tame-characters-in-the-full-cyclotomic-tower-and-a-cubic-conductor-bound-for-its-rank.md)。以下保留全部证明正文。

# All tame characters in the full cyclotomic tower and a cubic-conductor bound for its rank

Let $E/\mathbf Q$ be a fixed elliptic curve and let $p$ tend to infinity through primes of good reduction. Write $K_j=\mathbf Q(\mu_{p^j})$ and $K_\infty=\bigcup_jK_j$. The exponent $j$ denotes conductor depth, so the pure degree-$p^2$ field in R2838 is contained in $K_3$.

* Every primitive Dirichlet character $\chi$ of conductor $p^r$, $r\ge4$, satisfies $L(E,\chi,1)\ne0$. The threshold on $p$ is uniform in $r$, and the tame character at $p$ is unrestricted.
* At conductor $p^3$ the same conclusion holds if the order $d$ of the tame component satisfies $d>p^{3/13+\epsilon}$, for any fixed $\epsilon>0$ and sufficiently large $p$.
* The whole Mordell–Weil group satisfies $E(K_\infty)=E(K_3)$, and
$$
                 \operatorname{rank}E(K_\infty)
                   \ll_{E,\epsilon}p^{29/13+\epsilon}.               \tag{1}
$$
At every finite level above $K_3$, the usual Selmer corank and the divisible corank of the usual Tate–Shafarevich group, at every coefficient prime, equal their respective values at $K_3$. These are equalities at finite levels. They include the choice of coefficient prime $p$ itself. The bound (1) is for the Mordell–Weil rank.
* Restriction from $K_3$ to $K_\infty$ is injective on the entire Weil–Châtelet group, including for CM curves. In particular, for every $k\subset K_3$ the two restriction kernels from $k$ agree. For every finite $j\ge3$, the quotient $\Sha(E/K_j)/\operatorname{res}\Sha(E/K_3)$ is a finite group, with all coefficient primes taken together. The relative trace-zero abelian variety over $\mathbf Q$ at these finite levels has finite complete usual Tate–Shafarevich group.

Kato’s Theorem 14.4 gives finite generation over the tower for each fixed prime from Rohrlich’s nonvanishing. The conductor cutoff and rank bound here are uniform as the prime itself varies. The fourth-conductor argument in [R2838](../notes/2026-12-13-pure-prime-power-subfields-of-the-adelic-torsion-field-and-a-two-layer-bound-for-weil-chatelet-capitulation.md) averaged only the primitive wild orbit of trivial tame type. Here the weighted coset Fourier moment treats each tame branch, including odd characters. The cubic-conductor estimate additionally uses the order of the tame character, the evaluated odd-depth Kloosterman sum, and a sharper collision bound on short rational fractions.

## The tame factor at all conductors at least the fourth

Use the mollified weight-two approximate functional equation of [Chinta, Section 3](https://doi.org/10.1515/crll.2002.021), in the notation (4)–(7) of R2838. Fix the tame component $\beta$ and average over the primitive wild components $\xi$. The first average in the approximate functional equation for $\chi=\beta\xi$ is multiplied by $\beta(n)$ and has the same absolute bound. In the second average $F(v)$ the completed Gauss-square calculation now puts the weight $\beta(h)$ on the Kloosterman sum at $c_0vh$, $h\in H=\mu_{p-1}$. There is also a harmless scalar of absolute value one depending on $v$ or on the fixed parity. Indeed the two Gauss-sum variables have product in $c_0vH$, and $\beta$ evaluated on their product gives this factorization. The weight-two functional equation has the same exponential kernel in either parity. The imprimitive Gauss sums still vanish because dropping the last wild layer drops the full conductor.

For $5\le r\le8$ the absolute Kloosterman estimate of R2838 now applies unchanged. At $r=4$, set $q=p^4$. Each coset $c_0vH$ yields the coset $sH$ of all its square roots. With $z=st$ and $t\in H$, the weight is a phase times $\beta(t)^2$. Consequently the fourth moment over the cosets $vH$ is bounded by
$$
       \frac{C}{q^2|H|}\sum_{a\bmod q}
             \left|\sum_{t\in H}\beta(t)^2 e_q(at)\right|^4
          \le \frac{C E_+(H)}{q|H|}.
$$
This follows by additive orthogonality and bounding the weights on the zero-sum quadruples by one. Here and below $E_+(U)$ counts ordered quadruples $x+y=z+w$ in $U$ modulo the indicated modulus. The R2838 bound for the second half of the approximate functional equation follows with the same exponents. For $r\ge9$ the index of $\langle\chi\rangle$ in the full character group is $(p-1)/d\le p-1$, so Chinta's Theorem 3 supplies uniform nonvanishing just as in R2838. In the finite range the nonzero average first gives one wild character at the specified tame component. Its conjugates over $\mathbf Q(\beta)$ run through all the wild primitive characters, since $p$ is coprime to $d$. Shimura algebraicity preserves nonvanishing. This proves the first assertion.

## Averaging the full primitive orbit at the cubic conductor

Put $q=p^3$, $h=(p-1)/d$, and $H=\mu_{p-1}\bmod q$. We now average also over all conjugates of $\beta$. These and the wild primitive characters vary independently by coprimality. For $k\mid d$ let $D_k$ be the subgroup of $H$ of order $hk$. Möbius inversion on the tame characters of order dividing $d$ shows that the first average is the sum, with signed coefficients bounded by $(d/\varphi(d))/k$, of the indicator of $D_k$ and the indicator of its $p$-fold enlargement by the last wild layer. The two wild coefficients are $p/(p-1)$ and $-1/(p-1)$, respectively. The $\ell^1$ norm over one residue period is $O_\eta(p^\eta h)$ for every $\eta>0$, because each $D_k$ term has size $hk$ and the number of divisors of $d$ is $p^{o(1)}$.

Write $X=p^b$ for a short mollifier with fixed small $b>0$. For a dyadic interval $T<n\le2T$, multiply $j$ integers from any one of the subgroups appearing in the first average. The product has at most $O_{j,\eta}(p^\eta)$ factorizations for bounded $j$ and $T\le q$, and lies in the same subgroup. Taking $j$th roots and including the coefficients $1/k$ and, when present, $1/(p-1)$ gives
$$
 \frac1{\sqrt T}\sum_{T<n\le2T}|A(n)|
 \ll_{j,\eta}p^\eta
       \left(h^{1/j}T^{-1/2}
                 +(h/q)^{1/j}T^{1/2}\right).                       \tag{2}
$$
When $h\le p^{10/13}$ and $p^b\le T\le p^{7/4}$ take $j=\lceil(7/4)/\log_pT\rceil$. The resulting $j\log_p T$ lies in $[7/4,7/2]$, and both terms on the right of (2) save a fixed power of $p$ depending on $b$. For $p^{7/4}\le T\le q$ the period bound divided by $\sqrt T$ suffices. Beyond $q$, summing whole periods against $n^{-1/2}e^{-cn/(qY)}$ gives $\ll_\eta p^\eta h\sqrt{Y/q}$ including the divisor-bounded convolution coefficients, as in R2838. Thus the first error tends to zero for $h\sqrt{Y/q}$ smaller than a fixed negative power of $p$.

The completed second average is a signed sum of functions $F_D(v)$ with coefficient bounded by $O_\eta(p^\eta/k)$ for $D=D_k$, where
$$
         F_D(v)=q^{-1}\sum_{u\in D}S(1,c_0vu;q).
$$
The factor $p/(p-1)$ from completing to all wild characters is bounded. All tame conjugates of a fixed character have the same parity (for $d$ even the conjugating exponent is odd), so the root-number sign is constant on the family. The relation also follows directly using the root number $w_f\chi(\pm N)\tau(\chi)^2/q$, with a fixed sign convention absorbed into $c_0$.

Let $\eta_p$ be the quadratic residue symbol on units. The evaluation at $q=p^3$ is
$$
       S(1,u;p^3)=\varepsilon_p p^{3/2}
                    \sum_{z^2=u\bmod p^3}\eta_p(z)e_{p^3}(2z),
                  \qquad |\varepsilon_p|=1 .                      \tag{3}
$$
Indeed, shifting a unit by $p^2$ first forces its square to agree with $u$ modulo $p$. For each surviving square root $z$ lifted to the full modulus, put $x=z+pt$ with $t\bmod p^2$. Its phase is $2z+p^2t^2/z\bmod p^3$. The remaining quadratic Gauss sum gives (3), including zero when there is no root.

Write $D'=\{t\in H:t^2\in D\}$. Its order is $|D|\gcd(2,[H:D])$. Each nonempty set of roots of $c_0vD$ is a coset of $D'$. The nonempty $vD$ correspond bijectively to such root cosets, by squaring modulo $D$. This uses invertibility of squaring on the principal units. Formula (3) and additive orthogonality as above give
$$
         \sum_{vD}|F_D(v)|^4
                \ll \frac{E_+(D')}{q|D'|}
                \ll_\eta\frac{p^{19/13+\eta}}q.                   \tag{4}
$$
For the last inequality multiply the quadruples in $D'$ by representatives of $H/D'$ to obtain disjoint families of quadruples in $H$. Thus $E_+(D')/|D'|\le E_+(H)/|H|$. Every quadruple in $H$ reduces injectively to one in the Heilbronn subgroup modulo $p^2$, whose energy is $O(p^{32/13}\log^{14/13}p)$. [Shkredov, Solodkova and Vyugin, Theorem 24](https://arxiv.org/pdf/1302.3839)

## Collision counts and the cubic cutoff

For a subgroup $D$ of units modulo $q=p^3$, of order $H_0\le p=q^{1/3}$, let $B_C$ count integers in $[1,U]$ prime to $q$ in the coset $C$. Then
$$
               \sum_C B_C^2\ll_\eta q^\eta
                     \left(U+\frac{H_0U^2}{q}\right),\qquad U<q. \tag{5}
$$
Here is the composite-modulus check on the rational-fraction argument of [Shekhar, Singh and Singh, Lemmas 2.3–2.4](https://arxiv.org/html/2612.16888v1). Let $J(T)$ count reduced fractions $a/b$ with $1\le a,b\le T$, $(ab,q)=1$, and residue in $D$. The product-set inequality for fractions of bounded height bounds $J(T)^j$ by $O_{j,\eta}(T^\eta)$ times the size of the $j$-fold product set of these rational numbers. [Cilleruelo and Garaev, Lemma 1](https://arxiv.org/abs/1404.5070) That set consists of reduced fractions of height at most $T^j$ in $D$. For a single residue $a=ub\bmod q$ the congruence lattice has determinant $q$, also for composite $q$. Primitive positive vectors of height at most $V$ on one line number at most one. If there are two independent vectors, the successive minimum bound gives $O(V^2/q)$ lattice points. Consequently
$$
        J(T)\ll_{j,\eta}q^\eta
           \big(H_0^{1/j}+(H_0/q)^{1/j} T^2\big).
$$
For $T\ge H_0$ take $j=1$. For $T\le q^\eta$ use $T^2\le q^\eta T$. Otherwise choose the least $j$ with $T^j\ge H_0$. It is bounded in terms of $\eta$, and $T^j<H_0T\le H_0^2\le q/H_0$. This gives $J(T)\ll_\eta q^{O(\eta)}(T+H_0T^2/q)$. Divide each counted pair in (5) by its gcd and sum this bound over the gcd. Since the loss exponent can be made arbitrarily small, this proves (5).

In the dual approximate functional equation truncate at $n\le p^\eta qX/Y$. For fixed $m\le X$ and a dyadic block with upper endpoint $U$, Cauchy–Schwarz twice, (4), and (5) bound the normalized sum of $|F_D(n/m)|$ by
$$
   O_\eta(p^{O(\eta)})
     \left((U+hkU^2/q)\frac{p^{19/13}}q\right)^{1/4}.
$$
Multiplication by $m^{-1}$ permutes the cosets. Sum the weight $1/k$ over $k\mid d$; the coefficient $k^{1/4}$ of the second fourth-root term is absorbed. Summing the mollifier coefficients divided by $\sqrt m$ costs $O_\eta(X^{1/2}p^\eta)$. Deligne's coefficient bound and all dyadic partitions cost $p^{O(\eta)}$. The whole second error is
$$
     O_\eta(p^{O(\eta)})
       \left(X^{3/4}(p^{19/13}/Y)^{1/4}
                    +X(hp^{19/13}/Y^2)^{1/4}\right).              \tag{6}
$$
If $d>p^{3/13+\epsilon}$ then $h<p^{10/13-\epsilon}$. One may decrease $\epsilon$ so that $0<\epsilon<1/10$. Set $Y=p^{19/13+\epsilon}$ and take $0<b<\epsilon/10$, then $\eta$ sufficiently small relative to $b,\epsilon$. The first error tends to zero by $h\sqrt{Y/q}<p^{-\epsilon/2}$. Both terms of (6) tend to zero as well. The mollified primitive-orbit mean tends to one. Algebraic Galois conjugacy gives the cubic assertion.

## Rank and Selmer consequences

For $r\le2$ there are at most $p^2$ characters. At depth three the number with $d\le p^{3/13+\epsilon}$ is at most
$$
        p^2\sum_{\substack{d\mid p-1\\ d\le p^{3/13+\epsilon}}}\varphi(d)
             \ll_\eta p^{29/13+\epsilon+\eta}.
$$
All other character components in every $K_j$ have zero Mordell–Weil rank and zero rationalized usual Selmer dual by [Kato, Theorem 14.2 and Corollary 14.3](https://archive.numdam.org/item/AST_2004__295__117_0.pdf). The latter assertion is characteristic zero at the coefficient prime and does not require integral character idempotents. Restriction and corestriction identify invariants at a finite Galois extension after tensoring with the coefficient field, including for Selmer groups by the local Kummer conditions. The usual Selmer sequence then gives the asserted finite-level equalities of coranks. For the integral assertion, Ribet's theorem makes $E(\mathbf Q^{\rm ab})_{\rm tors}$ finite. Its points generate a fixed number field $T$ unramified at all sufficiently large $p$, and we can also exclude the prime divisors of the order of this torsion group. Total ramification at $p$ gives $T\cap K_\infty=\mathbf Q$. Hence $E(K_\infty)_{\rm tors}=E(\mathbf Q)_{\rm tors}$ and this common torsion has order prime to $p$. For $P\in E(K_j)$, equal rational ranks imply that $gP-P$ is torsion for $g\in\operatorname{Gal}(K_j/K_3)$. These differences now define a homomorphism from a $p$-group into rational torsion of order prime to $p$, so they all vanish. This gives the asserted equality of actual point groups. Inflation–restriction shows that the kernel on all of $H^1(K_3,E)$ is zero, since the finite-level kernel equals $\operatorname{Hom}(\operatorname{Gal}(K_j/K_3),E(K_3))=0$. A point on a torsor over the union is defined at a finite level. [K. Ribet, *Torsion points of abelian varieties in cyclotomic extensions*](https://math.berkeley.edu/~ribet/Articles/kl.pdf)

We justify the all-prime assertion about the usual relative groups. Write $B_j=\operatorname{Res}_{K_j/\mathbf Q}E$, $B_3=\operatorname{Res}_{K_3/\mathbf Q}E$ and $P_j$ for the connected kernel of trace $B_j\to B_3$. This trace has connected kernel since it is a product of coordinate sums after base change to an algebraic closure. The pullback from $B_3$ and the inclusion of $P_j$ define an isogeny $B_3\times P_j\to B_j$. The rational character projectors on $B_j$ for the new rational orbits give, up to isogeny, a product decomposition of $P_j$. For each orbit use the abelian subvariety defined by the image of an integer multiple of its rational projector. Its usual Selmer group maps, via Shapiro and inclusion into $B_j$, to the corresponding rational-character part of the full Selmer group over $K_j$. The kernel of the map is killed by a fixed integer, since the inclusion has a retraction up to isogeny; its bounded torsion kernel is finite by finiteness of the finite-coefficient Selmer groups over a number field. The image lies in the character part integrally because the integral annihilator ideal of the character acts as zero on this abelian subvariety. By Kato, Corollary 14.3(1), that entire character part is finite, with all coefficient primes taken together. Each new factor and hence $P_j$ has finite usual Tate–Shafarevich group. The isogeny then gives a finite cokernel on the full Tate–Shafarevich groups. Indeed this cokernel is killed by the isogeny degree, and a bounded-exponent quotient of a torsion group with finite $n$-torsion for every $n$ is finite, by the cofinitely generated primary decomposition. Under Shapiro the map from $B_3$ is precisely restriction on elliptic Tate–Shafarevich groups. Together with injectivity this establishes the stated finite quotient.

For completeness, the uniform upper estimate on the remaining point multiplicities extends from prime conductor in [Shekhar, Singh and Singh, Section 3](https://arxiv.org/html/2612.16888v1) to all the conductors here. Let $L$ be the field of a character of order $t$ and conductor dividing $p^3$. Then $[L:\mathbf Q]=t$ and $\log|\operatorname{disc} L|\le 3t\log p$ by the abelian conductor–discriminant formula. Set $F=\mathbf Q(E[2])$, of fixed degree, and $M=FL$. For large $p$ the fixed field $F$ and $L$ have disjoint ramified primes and are disjoint since $L$ has no nontrivial subextension unramified at $p$. Thus $[M:\mathbf Q]\ll_E t$ and $\log|\operatorname{disc} M|\ll_E t\log p$. By Minkowski every class of $M$ has an integral ideal of norm at most $\sqrt{|\operatorname{disc}M|}$ times a factor $\exp(O_E(t))$. The number of ideals of norm at most $B$ is at most $B^2\zeta_M(2)\le B^2\zeta(2)^{[M:\mathbf Q]}$, by comparison of Euler factors for real argument $2$. Hence $\log |\operatorname{Cl}(M)|\ll_E t\log p$. For the places above $2$ and the fixed bad primes, the $S$-unit rank is $O_E(t)$. Kummer theory and the fact that $E[2]$ is constant over $M$ now give $\dim_{\mathbf F_2}\operatorname{Sel}_2(E/M)\ll_E t\log p$. The rank over $L$ is bounded by that over $M$. Each of the $\varphi(t)$ conjugate primitive characters of $\operatorname{Gal}(L/\mathbf Q)$ has the same point multiplicity, which is therefore $O_E((t/\varphi(t))\log p)=O_E(\log p\log\log(3p))$. Summation gives (1), shrinking the initial loss exponent if needed.

The trivial character and the two low wild levels with small tame order can contribute both Mordell–Weil classes and usual divisible Tate–Shafarevich classes. The finite-level stabilization does not bound the finite reduced parts as the layer grows. In particular it leaves the original rank-two trivial-character corank problem open.
