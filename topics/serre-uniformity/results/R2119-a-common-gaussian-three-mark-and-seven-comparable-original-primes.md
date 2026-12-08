# A common Gaussian curve at the original three-mark, separation of its quadratic twists, seven comparable original primes, and six without comparability

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。完整源blob `b206af70ddf0b7edfceb1f83c23f44a5176dbb01`；root全文及所引full-depth、R1332、R2086解析命题核对，两同伴全文复核。分离式(1)有效，含原二挠判别式及合并四次边界的常数保留正文所述无效性。

Write $I=\mathbf Q(i)$, $M=\mathbf Q(\sqrt{-3})$. The original curve $E/\mathbf Q$ is non-CM; every original exceptional prime in this proof is an actual nonsplit-normalizer prime $p>37$. Its (possibly truncated) attained same-field normalizer depth is denoted $P=p^h$. Put

$$
 U_3=\prod_{q\ge5,\ v_qJ>0,\ 3\nmid v_qJ}q,\qquad
 V=\prod_{q\ge5,\ v_q(J-1728)>0\ {\rm odd}}q,\qquad
 d_2=|\operatorname{disc}\mathbf Q(\sqrt{J-1728})|.

$$
The discriminant of the trivial field is taken to be one.

1. If $U_3=1$, all Gaussian full-level comparison curves belong to a single quadratic-twist family. Group their powers $P$ by the actual quadratic twist character on $G_I$, with product $P_i$ for one group. For distinct groups let $T_{ij}$ be the squarefree product of primes $\ge5$ ramifying in their quotient character, viewed over $\mathbf Q$ as in §2. Then $T_{ij}\mid V$ and for every $\epsilon>0$

$$
  \min(P_i,P_j)\ll_\epsilon(1+T_{ij})^{1/(4\sqrt{\mathrm e})+\epsilon}.
                                                                  \tag{1}

$$
This effective bound uses the conductor of the difference and the same two original integer traces. An additional unconditional, possibly ineffective bound is $P_i\ll(1+d_2)^{1/4-\sigma_0}$ for each group, and the **whole product** of all Gaussian powers satisfies $\prod_iP_i\ll(1+d_2)^{1/2-2\sigma_0}$, for an absolute $\sigma_0>0$.

2. Suppose $J=t^3$ and the actual four-line rotation field $k_3=\mathbf Q(\sqrt{-3(t^2+12t+144)})$ equals $I$. Whenever there is a Gaussian original prime, one can choose a rational quartic twist $A_0$ of $y^2=x^3-x$ from the two orientations of the actual $E[3]$ such that $E[3]\simeq A_0[3]$, and all the full Gaussian comparisons are rational quadratic twists of this $A_0$. For each nontrivial such character on $G_I$, the whole product $P_i$ of its levels satisfies

$$
                         P_i\ll(1+V)^{1/4-\sigma_1}.                \tag{2}

$$
The absolute $\sigma_1>0$ does not depend on $E$ or on any class number. Thus all Gaussian levels individually larger than the right side occur on **one specified** $A_0$, with $E[3\prod P]\simeq A_0[3\prod P]$ over $\mathbf Q$; so do all the levels in every group whose product exceeds this bound. The bound permits an ineffective constant. The original field elimination outside $I$ in [the strict quartic comparison](../results/R2119-strict-fourth-power-saving-for-the-actual-gaussian-three-line-field.md) has the same exponent after taking the smaller saving. Combined with the first assertion, in this cubic stratum every original prime power, at any actual field, is $\ll(1+d_2)^{1/4-\sigma}$. One can have $d_2$ arbitrarily large in the hypotheses.

3. Fix $C\ge1$ and a rational squareclass $[c]$. Suppose $J$ is a rational cube, $k_3=I$, and

$$
        [J-1728]=[c\,p_1\cdots p_m],\qquad
        p_i=11\bmod12,\quad X\le p_i\le CX,\quad 1\le m\le7         \tag{3}

$$
for distinct original primes of this one $E$. Then $X$ is bounded in terms of $c,C$, independently of its denominator and of all the quotient fields. The hypothesis $k_3=I$ follows in (3) if every prime $\ge5$ in the squareclass support of $c$ is $2\bmod3$. For $m\le4$ comparability is unnecessary, as in the preceding strict comparison combined with [R1332 (GQ.2)](../results/R1332-original-Gaussian-cubic-difference-removal-and-variable-sign-witness.md). The extension here to five, six and seven comparable actual primes uses the quadratic-twist separation (1), the common odd Frobenius bound, and the cross-prime ramification relations. It does not impose an upper bound for a Mordell rank.

## 1. The full Gaussian comparison and a single ordinary prime for all its twists

Assume $U_3=1$ and there is an actual Gaussian prime. Write $G:y^2=x^3-x$, fix its action of $\mathbf Z[i]$, let $\psi_P$ be its character on $G_I$, and orient $\lambda_P$ of $E[P]$ to agree with this reference on the common stabilized inertia group at $p$. In [the full-depth comparison, §§1–2](../results/R2119-simultaneous-rational-twists-at-the-eisenstein-and-gaussian-cartan-primes.md), $\nu_P=\lambda_P/\psi_P$ has $\nu_P^{12}=1$. Taking the twelfth power is justified by the full-level finite flat character on inertia and the principal-ideal identity on the class-number-one field $I$. The two possible reference orientations are distinguished by their twelfth powers on the original full $I_p$, as $p+1>12$. Reduction of $\mu_{12}$ modulo $p$ is injective, with the same unique Teichmüller lift at every $p^h$. [R1332 (GQ.1)](../results/R1332-original-Gaussian-cubic-difference-removal-and-variable-sign-witness.md) kills $\nu_p^4$ when $U_3=1$, so $\nu_P$ actually takes values in $\mu_4$ at every attained depth.

We recall precisely why the prime three does not leave a hidden wild cubic in this input. The possible cubic character is unramified over $I$ outside 3: the actual geometry away from $2,3,p$ and $U_3=1$ allow only scalar or order-four inertia; the dyadic units of $I$ have no cubic quotient; at $p$ itself the ratio to the matching good CM branch has tame kernel of index dividing four by (294.4)–(294.5), since $3\mid v_p\Delta_{\min}$. At 3, writing $\mathcal O=\mathbf Z_3[i]$, the equality $(1+3\mathcal O)^3=1+9\mathcal O$, norm-one conjugation, and class number one leave at most the nontrivial powers of one anticyclotomic cubic ray character modulo 9. The $\mathbf F_3$-dimension of the minus part of $(1+3\mathcal O)/(1+9\mathcal O)$ is one. For $\pi=2+i$, $\pi^8=-527-336i=4+6i\bmod9$ has nonzero imaginary principal-unit coefficient; thus every nontrivial such character is nontrivial at $(\pi)$. The reference $G$ has ordinary good Frobenius at 5 given by a unit times either Gaussian factor of 5. If the cubic part at $(\pi)$ were nontrivial, the trace $t$ of a degree-one good lift of $E$ would give, after absorbing a fourth root into $a+bi$ and allowing conjugation,

$$
                         p\mid (t+a)^2-3b^2,\qquad
              |t|\le4,\quad \{|a|,|b|\}=\{1,2\}.

$$
The tested integer is nonzero and has absolute value at most 33. A pole at 5 is impossible from $5=\pm1\bmod p$. This is the test of R1332, applied to the finite-order part; it uses no identification of an auxiliary geometric inertia group with a finite subgroup on the *coefficient-three* torsion at 3.

All the $\mu_4$-valued $\nu_P$ have a common square as characters on $G_I$. Indeed the common-sixth-power theorem in §1 of the same full-depth source compares every pair via the exact tame kernel at either coefficient place and via their finite geometric action elsewhere; on $\mu_4$ the sixth power is the square. For each $\nu_P$ extend with value one at a fixed complex conjugation. This gives a $\mu_4$-valued cocycle for the actual action (the outside coset acts by inversion). The resulting rational quartic twist, with the sign convention chosen to multiply $\psi_P$ by $\nu_P$, is denoted $A_i$. Equality of the resulting characters on $G_I$ gives an isomorphism of the *whole* $G_{\mathbf Q}$-modules $E[P]\simeq A_i[P]$: the remaining semilinear involutions differ by a unit of norm one, which is a coboundary by Hilbert 90 for the unramified quadratic coefficient ring modulo $P$. This choice also works at prime 3, with coefficient field $\mathbf F_9$, when it is used in §3. Applying CRT to original isomorphisms realizes $E[P_i]\simeq A_i[P_i]$ for the entire group with a common $\nu_P$.

For $i,j$ the ratio $\nu_i/\nu_j$ on $G_I$ is quadratic. Its unique even rational quadratic extension $\delta_{ij}$ is obtained by setting its value to one on complex conjugation; it may be trivial. The chosen cocycles above then make $A_i$ and $A_j$ rational quadratic twists by $\delta_{ij}$. Two distinct characters on $G_I$ give a nontrivial extension, whose restriction to $G_I$ remains nontrivial. At every $q\ge5$ of possible ramification of that difference the original has positive odd $v_q(J-1728)$. To check this, a pole gives the same scalar splitting sign and the reference is good. Else $3\mid v_q\Delta_{\min}$ since $U_3=1$ (also when $J$ is a unit). If this valuation is even, the geometric inertia has order at most two and acts by the same sign on both true prime-to-place Tate modules. At a coefficient $q=p$ the ratio to the good reference has the same kernel on tame inertia and the same order as the geometric character, by (294.4)–(294.5); for order one or two the value therefore agrees element by element. Odd discriminant valuation at a potentially good place gives the positive odd shifted contact. Since $I$ is unramified at all $q\ge5$, nontrivial rational quadratic inertia remains nontrivial on $I$. Thus $T_{ij}\mid V$. No assertion at 2 or 3 is required for this support inclusion.

[R1332 §§3–4](../results/R1332-original-Gaussian-cubic-difference-removal-and-variable-sign-witness.md) supplies $q\ge5$ unramified in the actual $S_3$-field $\mathbf Q(E[2])$, with Frobenius a three-cycle and

$$
                       q\ll(1+d_2)^{1/2-2\sigma_0}.                  \tag{4}

$$
One can shrink the absolute $\sigma_0>0$; the constant in (4) inherits the quadratic-residue lower bound in that theorem. Such a $q$ cannot be a pole (Tate mod two stabilizes a line) or an actual exceptional coefficient (the degree-one good supersingular trace is zero, but this trace is odd). At $q$ all comparison curves have potentially good reduction. A fixed lift of Frobenius may be kept in a totally ramified common good extension by taking the intersection of their inertia kernels and a procyclic Frobenius section. Equivalently one can do this for $E,A_i$ and the finite family of quadratic-twist characters together. The integer trace $a$ of $E$ is odd and that of a chosen $A_i$, say $b$, is even because of rational two-torsion. The other twists read traces $b$ or $-b$ on the same lift. It follows that $P_i\le4\sqrt q$ for every group and that the entire Gaussian product divides the single nonzero integer $a^2-b^2$, of absolute value at most $4q$. This proves the two discriminant bounds in assertion 1.

## 2. A square-root-of-e saving for two nonidentical twists

Here $\mathrm e=\exp(1)$. Fix two distinct groups, put $\delta=\delta_{ij}$, $T=T_{ij}$, $L=\min(P_i,P_j)$, and $\lambda=\delta\circ N_{I/\mathbf Q}$. Its conductor away from $2,3$ is exactly $T\mathcal O_I$, because norms of the units of unramified local extensions are surjective. At $2,3$ all quadratic phases have bounded conductor. The restriction to $G_I$ is nontrivial. At every $r\nmid6T$ split in $I$ with $\delta(r)=-1$, the two rational comparison curves have opposite traces on every Frobenius lift. After any totally ramified common good extension these are $t,-t$, with $t\ne0$ because $j=1728$ is ordinary in split characteristic $r\equiv1\bmod4$, $r>3$. The prime cannot be any Gaussian original coefficient, all of which are inert in $I$. At a potentially good $r$, the true simultaneous congruences of the trace $a_E$ therefore give $L\le4\sqrt r$: if $L>4\sqrt r$, both congruences between Hasse-bounded integers become equalities and force $t=0$. At a pole $r\equiv1\bmod P_iP_j$ because $r$ splits in their common original field. The pole estimate will only need $r=1\bmod P_i$.

We give the least-nonresidue estimate on this Gaussian norm lattice, including the cost of true poles and all primes dividing $T$. For fixed small $e_0>0$, $X=T^{1/2+e_0}$, the class-number-one disk Burgess estimate gives

$$
 S_\lambda(X)=\sum_{\substack{N\mathfrak a\le X\\(\mathfrak a,6T)=1}}
                   \lambda(\mathfrak a)=O_{e_0}(X T^{-b(e_0)}).

$$
Indeed in §3 of [the quartic comparison](../results/R2119-strict-fourth-power-saving-for-the-actual-gaussian-three-line-field.md) the small modulus now consists only of the fixed 2- and 3-powers. The variable factor is the quadratic norm character, nontrivial on each residue factor above $T$; the same complete moment, Gaussian divisor energy and disk boundary estimates there apply to this single long sum. All constants in this paragraph are effective. Put $A(u)=\#\{\mathfrak a:N\mathfrak a\le u,(\mathfrak a,6T)=1\}$ and $\kappa_T=\operatorname{Res}_{s=1}\zeta_I^{(6T)}(s)$. Möbius and the elementary Gaussian disk estimate give, uniformly for $1\le u\le X$,

$$
 A(u)=\kappa_T u+O_\gamma(T^\gamma(1+\sqrt u)),\qquad
               \kappa_T\gg(\log(3T))^{-C}.

$$
The omitted correction to the main term from ideal divisors of norm exceeding $u$ is bounded by their number $T^{o(1)}$. No factor depending on the support of a comparison-curve equation is deleted.

Fix $1<v<\sqrt{\mathrm e}$, put $y=X^{1/v}$, and suppose that no potentially good negative-norm-character prime lies below $y$. A prime ideal with negative $\lambda$ must be above a degree-one split prime, since an inert-prime norm is a square and the ramified Gaussian prime was deleted. For an ideal of negative character whose norm is at most $X$, either it is divisible by one of the negative prime ideals of norm $\le y$, all true poles, or it has at least one prime ideal of norm $>y$. Counting the latter without imposing any sign gives

$$
 A(X)-S_\lambda(X)
  \le O\big(X\log^2(2X)/L\big)
         +2\sum_{y<N\mathfrak l\le X} A(X/N\mathfrak l).             \tag{5}

$$
For the first error one may use the unrestricted Gaussian count $O(u)$ for $u\ge1$, at most two primes above each rational $r$, and $\sum_{jP_i+1\le X,\ j\ge1}(jP_i+1)^{-1}\ll\log(2X)/P_i$. The integer $1$ is not a pole. The sum in (5) is over prime ideals, and ignoring primes removed from the product only increases it.

We justify its normalized leading constant; an upper bound with uncontrolled constant would not supply the stated exponent. Select a fixed $0<\alpha<1-1/v$. On $y<N\mathfrak l\le X^{1-\alpha}$ the displayed disk estimate gives $A(X/N\mathfrak l)=(1+o(1))\kappa_T X/N\mathfrak l$ uniformly: here $X/N\mathfrak l\ge X^\alpha$, and one can choose $\gamma$ in terms of $\alpha$. Mertens' theorem for prime ideals of the fixed Gaussian field gives

$$
 \sum_{y<N\mathfrak l\le X^{1-\alpha}}(N\mathfrak l)^{-1}
                       =\log(v(1-\alpha))+o(1).

$$
Equivalently use the rational prime theorem in the fixed progression $1\bmod4$, count both primes above each such rational prime, and bound the tail of the degree-two contributions by a convergent square sum. For the terminal interval interchange the ideal and the prime sums. The prime-ideal upper bound gives

$$
 \sum_{X^{1-\alpha}<N\mathfrak l\le X}A(X/N\mathfrak l)
  \ll {X\over(1-\alpha)\log X}
     \sum_{\substack{N\mathfrak a\le X^\alpha\\(\mathfrak a,6T)=1}}
                                  {1\over N\mathfrak a}
  \ll {\alpha\over 1-\alpha}\kappa_T X .

$$
For the last estimate bound the sum by
$\mathrm e\,\zeta_I^{(6T)}(1+1/(\alpha\log X))$. The complete zeta has residue fixed, and the removed Euler factors have logarithmic derivative $O((\log\log(9T))^2)$ for $s\ge1$, so that their ratio to their values at one tends to one for each fixed $\alpha$. The implied constant in front of $\alpha/(1-\alpha)$ is thus absolute once $T$ is sufficiently large.

Since $2\log v<1$, take $\alpha$ so small that twice this terminal error as a proportion of $\kappa_T X$, plus $2\log v$, is bounded away from one. The first error in (5) is negligible if $L$ exceeds a sufficiently large fixed power of $\log(3T)$; otherwise (1) already holds. The left side in (5) equals $(1+o(1))\kappa_T X$. This contradiction produces a potentially good $r\le y$, so $L\le4T^{(1/2+e_0)/(2v)}$. For a given $\epsilon>0$ take $v$ sufficiently close to $\sqrt{\mathrm e}$ and $e_0$ sufficiently small. This proves (1). The bounded-$T$ ranges are effective by testing a split rational prime with $\delta(r)=-1$ outside $6T$ in the finitely many nontrivial characters: Dirichlet's theorem supplies one, and at a pole the alternative is $P_iP_j\mid r-1$. This simple one-character estimate needs no lower bound for a *varying* real $L$-value.

## 3. Matching the original three-torsion over the rational field

Assume now $J=t^3,\ k_3=I$, and consider all original Gaussian coefficients simultaneously. In particular $U_3=1$. The actual $E[3]$ is a nonsplit Cartan representation over $I$, with a semilinear outside action. In either orientation write $\lambda_3:G_I\to\mathbf F_9^\times$; the reference character $\psi_3$ of $G[3]$ uses the fixed Gaussian CM embedding at the inert coefficient three. Determinants imply that $\eta=\lambda_3/\psi_3$ belongs to the norm-one subgroup, canonically identified with reductions of $\mu_4$. Its conjugate over $\mathbf Q$ is its inverse. Thus the cocycle of §1 gives a rational quartic twist $A_\eta$ with $E[3]\simeq A_\eta[3]$. The other orientation gives $\eta'=\lambda_3^3/\psi_3$, so

$$
                        (\eta'/\eta)^2=\lambda_3^4
                                      =\chi_{-3}|_{G_I}=:\xi .        \tag{6}

$$

Consider $\nu_P^2/\eta^2$. This is quadratic and unramified over $I$ outside 3. At a potentially good rational prime $q\ne3,p$, restriction of finite geometric inertia to each of the actual $3$- and $p$-adic representations has the same order for every element. For $q\ge5$ its order divides four in the present cubical input. At $q=2$ [R2097 §1](../results/R2097-the-ramified-dyadic-cartan-field-and-the-original-trace-zero-frobenius.md) gives the actual quaternion group of order eight for the Gaussian quotient, so every element still has order at most four; on restriction to $I$ its image is cyclic inside the nonsplit Cartan. Reduction at 3 is faithful on this finite 2-group, as the congruence kernel is pro-three. The same is true at the other, large coefficient. Thus in the two orientations the squares of the eigenvalues on inertia are equal: they detect exactly order four. For the fixed reference the same assertion holds, so it also holds for the two ratios. At a Tate prime, the cube $J$ kills the upper unipotent on $E[3]$, the attained Cartan level kills it on $E[P]$, and the remaining scalar signs square to one. At $q=p$, use the order and kernel of $\nu_P$ on tame inertia from (294.4)–(294.5) as in §1. Its order $1,2$, or $4$ equals that of the finite geometric action on the three-torsion; equality of the tame cyclic kernels and squaring give the same evaluation on every inertia element. The good Gaussian reference contributes no finite geometric angle here.

At the remaining coefficient place 3 we make **no** comparison of finite geometric inertia with the characteristic-three representation. A quadratic character there is at most tame, and $\mathrm{Cl}_I(3)=(\mathbf F_9^\times)/\mu_4$ is cyclic of order two. This computation uses $h_I=1$ and that $\mu_4$ reduces injectively. The nontrivial character is $\xi$, ramified at the unique prime above three. Consequently $\nu_P^2/\eta^2$ is $1$ or $\xi$, for all $P$ with the same choice by §1. Equation (6) therefore selects **one common orientation** with $\nu_P^2=\eta^2$ for every $P$. Fix $A_0=A_\eta$ in this orientation.

For a level group let $\beta=\nu_i/\eta$, on $G_I$, and extend it by one on complex conjugation as above to a rational quadratic character $\delta$. If $\beta=1$ the original $E[P_i]\simeq A_0[P_i]$, and the $3$-mark is independent of $P_i$, giving the asserted CRT isomorphism. If $\beta\ne1$, $A_i=A_0^{(\delta)}$ as a chosen rational twist. Its odd conductor $T=\prod_{q\ge5,\ q\mid\operatorname{disc}\delta}q$ divides $V$ by the same inertia calculation: away from $V,2,3$ the two ratios agree on the scalar order-at-most-two inertia, including the exact tame kernel at the original $p$. At each $q\mid T$ the projective rotation $\omega$ on $E[3]$ has tame quadratic inertia by the quartic comparison §2. Hence $\tau=\omega(\delta\circ N_I)$ is unramified there and has the conductor bounds of its (5), with the complementary modulus $V/T$; $\tau^2=\xi$, unchanged. This step uses the actual original order-four geometric action at **every** prime of $T$.

At $r$ split in $I$ with $\delta(r)=-1,\ \tau(\mathfrak r)\ne1$ outside $6V$, the original $E[3]$ trace is nonzero as in that comparison (6). At a potentially good such prime take simultaneous degree-one good reduction of $E,A_i,A_0$. Then

$$
       a_E\equiv a_{A_i}\pmod{P_i},\qquad
       a_E\equiv -a_{A_i}\not\equiv0\pmod3 .

$$
Thus the integer difference $a_E-a_{A_i}\ne0$ gives $P_i\le4\sqrt r$. At a pole we have $P_i\mid r-1$, which gives the same $O(\log(2X)/P_i)$ harmonic error as the original comparison (7). The coefficient $r$ cannot itself belong to $P_i$, since $r$ splits in $I$. For the weak conductor bound use the **analytic sign-prime assertion** in [R2086, complete proof II](../results/R2086-fourth-power-conductor-scales-from-the-original-cubic-and-four-cycle-detectors.md), applied to the three independent rational characters $\chi_I,\chi_M,\delta$. Its proof supplies a prime $r=5\bmod12$ with $\delta(r)=-1$ and $r\ll_\epsilon (1+T)^{1/2+\epsilon}$. It only prescribes these characters, with no quotient-field hypothesis on the quadratic $\delta$. The original cube and $k_3=I$ imply at **every** such prime nonzero original trace modulo 3 and no pole, even if the four-line field or a comparison curve is ramified there. Thus the same nonzero trace difference gives $P_i\ll_\epsilon(1+T)^{1/4+\epsilon}$. If the three rational characters are dependent, the only nontrivial possibility for this chosen even $\delta$ is $\chi_I\chi_M$. This is already impossible at $r=5$, whose nonzero comparison difference has absolute value at most $4\sqrt5<37$.

The sharp Gaussian sums, the positive quartic Euler comparison and the pole bound in §§3–4 of the strict comparison now apply to these $\lambda=\delta\circ N_I,\tau$ with exactly the displayed detector estimates. They give $(1+T)\gg P_i^{4+c}$ if $V/T\le T^\eta$, with effective constants (absorbing a fixed factor in the small-modulus condition). Combining with the preceding weak bound if $T\le V^{1-\beta_0}$, $0<\beta_0<\eta/(1+\eta)$, gives (2) by the same exponent split. No preceding theorem has been applied with an auxiliary twist character falsely assumed to be a normalizer quotient. It is the new simultaneous trace difference that transfers both analytic bounds to $\delta$.


## 4. Ramification rows and exclusion up to seven

We give the argument with constants uniform over all curves and all quotients in (3). The implied constants here may depend on the fixed $c,C$. All lower statements about the number of primes in a support are for $X$ sufficiently large in terms of these data. Apart from a fixed finite set (including 2,3 and the squarefree support of $c$), every possible prime of $V$ is one of the $m$ displayed primes. Also $d_2\ll_{c,C} X^m$. If the stated sufficient condition for $k_3=I$ holds, then every prime of $V$ equals $2\bmod3$. The norm $t^2+12t+144=N_{M/\mathbf Q}(t-12\zeta_3)$ has even valuations at all such inert primes and at poles of $t$ outside six. Any other odd prime $\ge5$ of odd norm valuation would be a positive shifted contact because its other factor $t-12$ is then a unit. Its squareclass is therefore $1$ or $3$; the former would give $k_3=M$, incompatible with odd rotations of the actual four-line group. Thus $k_3=I$.

Let $g$ count the $p_i$ whose quotient is $I$, and $h=m-g$ the others. None has quotient $M$: at five the original three-line trace is nonzero modulo three on every lift, as recalled in §3, and $M$ is inert. For each of the remaining $h$ vertices $i$ draw an edge toward $j$ precisely when $p_j$ is ramified in $K_{p_i}$. The original $p_i$ is inert in its own quotient, so there is no loop. No distinct $p_i,p_j=3\bmod4$ can give both directions, by [the actual cross-prime ramification theorem, §1](../results/R2119-all-original-neighbor-characters-on-one-mordell-curve.md). Its sign is important: ramification of $p_j$ in $K_{p_i}$ gives $(-p_j/p_i)=-1$ and hence $(p_j/p_i)=1$; the reverse would contradict reciprocity. Gaussian vertices have no outgoing edges. Write $S_i$ for this set of targets.

Each $S_i$ has at least four elements. Indeed the only other odd ramification of $K_{p_i}$ is in the fixed subset of $V$, by R1318 §1. The analytic Hasse comparison R2086 (2086.2) for $k_3=I$ yields $p_i\ll_\epsilon(1+|\operatorname{disc}K_{p_i}|)^{1/4+\epsilon}$. Three moving primes give only $O_{c,C}(X^3)$ for this discriminant, impossible with fixed sufficiently small $\epsilon$. For $m\le7$ two of the non-Gaussian vertices cannot have the same actual field: the product of their levels is at least $X^2$, whereas the same R2086 bound at the **whole group product** is $\ll_\epsilon X^{m(1/4+\epsilon)}=o(X^2)$. Thus all the fields recorded by distinct non-Gaussian rows are distinct.

For two such rows the symmetric difference $S_i\triangle S_j$ also has at least four elements. To see this form the nontrivial even character $\delta=\chi_{K_{p_i}}\chi_{K_{p_j}}$. At $5$, every potentially good Frobenius lift has a trace nonzero modulo three with absolute value $\le4$. Therefore each original quotient character evaluates to $+1$ on every such lift: even if the individual field ramified there, an exterior lift would instead give trace zero modulo $p_i>37$. The chosen-lift good model can be taken separately for each lift. Hence neither field can ramify there and both split there. In particular $\delta$ cannot equal the even character $\chi_I\chi_M$, which has value $-1$ at 5. Since it is nontrivial and even, $\chi_I,\chi_M,\delta$ are independent. Use the analytic sign-prime assertion of R2086 as in §3 to take $r=5\bmod12,\ \delta(r)=-1$ outside its conductor with
$r\ll_\epsilon (1+|\operatorname{disc}\delta|)^{1/2+\epsilon}$. At such a prime the original trace on every Frobenius lift is again nonzero modulo three, and there is no pole. At least one of these original $K_{p_i},K_{p_j}$ has exterior sign for this lift, even if an individual character ramifies there. The same integer trace gives $X\le2\sqrt r$; equality of $r$ with an original coefficient is excluded by potential supersingularity. Since only $S_i\triangle S_j$ remains in the moving odd ramification of $\delta$, a weight at most three is impossible. This row-distance argument compares signs on the actual curve, with no assumption that the product character is itself an original quotient.

In the Gaussian subset, two chosen primes cannot belong to the same comparison group: §1 and $d_2\ll X^m$ would give $X^2\ll X^{m(1/4-\sigma_0)}$, impossible for $m\le7$. For two different comparison groups their difference character $\delta_{ij}$ can ramify outside the fixed set only at the moving primes of $V$. These are among the given $p_i$, with no need to exclude either coefficient place (its exact local inertia was paid in §1). Since $4\sqrt{\mathrm e}>6$, inequality (1), taken with fixed sufficiently small $\epsilon$, implies that the difference must ramify at **at least seven** of the moving primes. Otherwise $T_{ij}\ll X^6$ gives $X\ll X^{6(1/(4\sqrt{\mathrm e})+\epsilon)}=o(X)$. Quadratic ramification outside two is one bit at each prime. To record these bits for the groups one can fix any reference group and take differences from it; pairwise difference vectors are then the sums in $\mathbf F_2^m$. It follows that $g\le1$ when $m\le6$. When $m=7$, each pair differs at every one of the seven coordinates, so there are at most two Gaussian vertices.

Finally $h>0$ implies the edge count

$$
                4h\le hg+\frac{h(h-1)}2,\qquad g\ge9-m .             \tag{7}

$$
If $5\le m\le6$, this contradicts $g\le1$; if $h=0$ the Gaussian bound already gives the contradiction. For $m=7$ we must have $g=2,h=5$, with equality in (7). Every non-Gaussian row then has edges to both Gaussian vertices and has precisely two internal targets among the five non-Gaussian vertices. Two different rows agree on the two Gaussian coordinates. By their symmetric-difference bound their two-element internal target sets must be disjoint. Five pairwise disjoint two-element sets inside a set of five are impossible. This finishes (3) through seven. All of these contradictions use traces and ramification before any non-torsion or height conclusion and apply equally to integral $J$.

For completeness, when $m\le4$ the strict quartic comparison outside $I$ and (4) inside $I$ give $p_{\max}\ll(1+d_2)^{1/4-\sigma}$. As $d_2\ll_c\prod_i p_i\ll_c p_{\max}^4$, the largest selected coefficient is bounded in terms of $c$ even without comparability. The seven-vertex proof above uses comparability essentially in converting an integer conductor bound to a count of moving prime factors. It gives no assertion for unrestricted larger supports.


## 5. A weighted argument removes comparability through five primes

Keep $J=t^3$, $k_3=I$, and let $c$ be any nonzero signed squarefree integer. Suppose
$$
 [J-1728]=[c\,p_1\cdots p_m],\qquad p_i\equiv11\pmod{12},
                                                               \tag{8}
$$
with distinct actual exceptional primes of the same original curve. There is now **no comparison of their sizes**. Let $h$ be the number of the displayed primes whose actual quotient is different from $I$, and let $g=m-h$. The entire family has a bound depending only on $c$ in each of the following cases:
$$
 h\le3;\qquad g=0,\ h\le8;\qquad g=1,\ h\le5.                       \tag{9}
$$
In particular (9) covers every $m\le5$. With $m=6$ only $(h,g)=(4,2)$ is left by this weighted argument. More quantitatively there are absolute constants $A,C_0>0$, not made effective, such that in each case of (9)
$$
 \prod_{i=1}^m p_i\le C_0(2+|c|)^A,\qquad
 p^a\le C_0(2+|c|)^A
 \quad\text{for every actually attained original level }p^a.
                                                               \tag{10}
$$
Enlarge $A,C_0$ once to cover both bounds. The second bound includes every other original exceptional prime, whether or not it was displayed in (8), at every quotient field. When $h\le3$ no bound on $g$ is assumed in advance.

Here is the weighted proof, with constants retained. Write $x_i=\log p_i$ and
$$
 H=\sum_{K_{p_i}\ne I}x_i,\qquad
 G=\sum_{K_{p_i}=I}x_i,\qquad
 Q=\sum_{K_{p_i}\ne I}x_i^2 .
$$
The symbols $H,G$ in this section denote real logarithmic weights. As before $K_{p_i}=M$ is impossible. For each non-Gaussian $i$ let $S_i$ consist of the displayed indices $j$ for which $p_j$ ramifies in $K_{p_i}$. All other ramification at primes at least five is in the support of $c$. Thus
$$
 |\operatorname{disc}K_{p_i}|
       \le24|c|\prod_{j\in S_i}p_j .
$$
For any fixed $\varepsilon>0$, (2086.2), with $k_3=I$, gives
$$
 (4-\varepsilon)x_i
       \le\sum_{j\in S_i}x_j+B_c,\qquad
 B_c=O_\varepsilon(\log(2+|c|)),                                  \tag{11}
$$
where the implicit constant is absolute but may be ineffective. Increase $B_c$ to be positive. There is no loop in these rows and no pair of opposite edges, since all displayed primes are $3\bmod4$. Distinct rows are not required to have distinct fields in this argument. Multiplying (11) by $x_i$ and summing over the non-Gaussian indices gives
$$
 (4-\varepsilon)Q
       \le HG+\frac{H^2-Q}{2}+B_cH,
 \qquad
 (9-2\varepsilon)Q\le H^2+2HG+2B_cH .                             \tag{12}
$$
The first term allows every possible edge to a Gaussian vertex. Each unordered pair of non-Gaussian vertices contributes at most $x_ix_j$ by the actual no-opposite-edge theorem. If $h>0$, Cauchy--Schwarz and division by $H>0$ give
$$
 (9-h-2\varepsilon)H\le 2hG+2hB_c .                              \tag{13}
$$

The entire product of the selected Gaussian primes is one permitted finite subproduct in §1. Also
$$
                  d_2\le4|c|\exp(H+G).
$$
Its strict half-power bound therefore supplies an absolute $\theta<1$ and an absolute $B'_c=O(\log(2+|c|))$ such that
$$
                            G\le\theta H+B'_c.                    \tag{14}
$$
To see the strict factor explicitly, shrink $0<\sigma_0<1/8$ in §1 and use
$G\le(1/2-2\sigma_0)(H+G)+O(\log(2+|c|))$.
If $g=1$, this selected prime belongs to one Gaussian comparison group; its stronger group bound gives
$$
                      G\le\theta_1H+B''_c,\qquad \theta_1<1/3,
                      \qquad B''_c=O(\log(2+|c|)).                \tag{15}
$$
These bounds concern the same original curve and the same discriminant as (11). They do not require the selected group to contain every Gaussian coefficient of the curve.

Choose $\varepsilon>0$ sufficiently small in terms of the absolute $\theta$ and $\theta_1$, also with $\varepsilon<1/4$. If $h=0$, (14) bounds $G$. For $1\le h\le3$, insert (14) in (13). The coefficient
$9-h-2\varepsilon-2h\theta$ is strictly positive; its smallest required value is at $h=3$. Thus $H+G=O(\log(2+|c|))$, uniformly even when $g$ was not bounded. If $g=0$ and $h\le8$, the same conclusion follows from (13), because $9-h-2\varepsilon>0$. If $g=1$ and $h\le5$, insert (15): now
$9-h-2\varepsilon-2h\theta_1>0$, also at $h=5$ since $\theta_1<1/3$.
The finitely many coefficients of these inequalities have an absolute positive minimum after the choice of $\varepsilon$. This proves the first bound in (10).

It also bounds $d_2$ by an absolute power of $2+|c|$. Assertion 2 and the original strict quartic comparison then bound every actually attained prime power, at every field, by another such power. This proves the second part of (10) without treating an undisplayed coefficient as one of the ramification vertices. The dependence on $c$ and the ineffective constants are retained. The remaining six-prime pattern and the unrestricted support cases are not resolved by these inequalities.


## 6. The remaining six-prime configuration is also impossible without comparability

In (8) the uniform bounds (10) hold for every $m\le6$, with no size comparison among the original primes. We prove this by closing the only case left by §5, namely four non-Gaussian displayed primes and two Gaussian ones. All constants below are absolute; the bound on $c$ remains a polynomial with constants not made effective.

Suppose there were no such polynomial bound for the product of the six displayed primes. There would be a sequence of inputs with
$$
 W=\sum_{i=1}^6\log p_i,\qquad
 \frac{W}{\log(2+|c|)}\longrightarrow\infty .
$$
Normalize the six logarithms by $W$ and take a convergent subsequence. Their limits sum to one. Write $x_1,\ldots,x_4$ for the non-Gaussian limits and $y\ge z$ for the two Gaussian limits, and put
$$
 H=\sum_{i=1}^4x_i,\qquad G=y+z,\qquad
 Q=\sum_{i=1}^4x_i^2,\qquad \Delta=Q-H^2/4 .
$$
Fix also, along a subsequence, the finitely many ramification rows and equality patterns among actual fields and among Gaussian comparison groups. Every $O_\varepsilon(\log(2+|c|))$ error from §5 divided by $W$ tends to zero. For each fixed $\varepsilon>0$ pass to the limit, then let $\varepsilon$ decrease to zero. Thus (12) gives
$$
                 9Q\le H^2+2HG=2H-H^2.                            \tag{16}
$$
Moreover (14) implies $G\le\theta H$ with $\theta<1$. Hence $H>0$, and Cauchy--Schwarz in (16) gives $H\le8/13$, or $G\ge5/13$.

If the two Gaussian primes had the same comparison group, §1 would give $G\le1/4$, a contradiction. They therefore have distinct comparison groups. The individual group bound and their difference-conductor bound (1), with that conductor supported inside $c\prod p_i$, give
$$
 y\le\frac14,\qquad
 z\le\frac1{4\sqrt{\mathrm e}}<\frac{19}{125}.
$$
Here one first applies (1) with each fixed positive error exponent and then lets it decrease to zero; all its constants vanish after division by $W$. The strict rational estimate follows already from
$\mathrm e>1+1+1/2+1/6+1/24=65/24>(125/76)^2$.
It follows that
$$
 \frac{299}{500}\le H\le\frac8{13},\quad
 y>\frac{23}{100},\quad z>\frac{13}{100},\quad
 0\le\Delta\le\frac{H(8-13H)}{36}<\frac1{250}.                       \tag{17}
$$
The polynomial on the right decreases on the displayed interval. The individual deviations from their mean satisfy
$|x_i-H/4|\le\sqrt{3\Delta/4}$, while
$|(x_i+x_j)-H/2|\le\sqrt{\Delta}$.
Consequently
$$
                x_i>\frac9{100},\qquad
                x_i+x_j>\frac{23}{100}\quad(i\ne j).               \tag{18}
$$
For example $\sqrt{3\Delta/4}<11/200$ and $\sqrt\Delta<8/125$ suffice. In particular none of the four non-Gaussian weights is zero.

Two of these four primes cannot have the same actual quotient field. That field is unramified at both its own coefficient primes, whereas its whole group contains their product. The weak whole-group bound of R2086 therefore gives
$$
                    4(x_i+x_j)\le1-x_i-x_j .
$$
It would force $x_i+x_j\le1/5$, contrary to (18). Thus all four rows have different quotient fields. As in §4, their pairwise difference characters are nontrivial and cannot equal $\chi_I\chi_M$, by the actual ordinary trace at five. The sign-prime argument for these difference characters now gives the weighted row-distance bound
$$
 \operatorname{dist}(S_i,S_j)
   :=\sum_{\ell\in S_i\triangle S_j}w_\ell
           \ge4\min(x_i,x_j),                                    \tag{19}
$$
where the six coordinate weights are $x_1,\ldots,x_4,y,z$. This is the same original trace estimate as §4 with unequal logarithmic weights; no product character is assumed to be an actual quotient.

Let $E_{\rm row}=\sum_i x_i\sum_{\ell\in S_i}w_\ell$ be the total edge weight. Each row has weight at least $4x_i$, so $E_{\rm row}\ge4Q$. With no opposite internal edges it is at most $HG+(H^2-Q)/2$. Therefore the total weight of missing edges, measured against all Gaussian targets and one possible direction for each internal unordered pair, is at most
$$
 HG+\frac{H^2-Q}{2}-4Q
       \le H\left(1-\frac{13H}{8}\right)<\frac9{500}.               \tag{20}
$$
The final polynomial also decreases on the interval in (17). A missing edge from any non-Gaussian row to the larger Gaussian coordinate would alone cost
$x_i y>(9/100)(23/100)>9/500$. None is missing. Two missing edges to the smaller Gaussian coordinate would cost more than
$2(9/100)(13/100)>9/500$. Hence at most one of those four edges is missing.

Sum (19) over the six pairs of non-Gaussian rows. In each of the four internal columns, the number of row pairs with different bits is at most four; these columns contribute at most $4H$. The larger Gaussian column contributes zero, and the smaller one at most $3z$. Thus
$$
                 \sum_{i<j}\operatorname{dist}(S_i,S_j)
                         \le4H+3z<4H+\frac{57}{125}.              \tag{21}
$$
For the lower bound, sort $x_1,\ldots,x_4$ increasingly. The sum of the six minima is $3x_1+2x_2+x_3$. Centering the coefficient vector $(3,2,1,0)$ at its mean $3/2$ has squared norm five. By Cauchy--Schwarz and (17),
$$
 \sum_{i<j}\operatorname{dist}(S_i,S_j)
      \ge4\sum_{i<j}\min(x_i,x_j)
      \ge6H-4\sqrt{5\Delta}
      >6H-\frac35.                                               \tag{22}
$$
But $2H\ge299/250>3/5+57/125$, so (21) and (22) contradict each other.

This excludes every sequence for which $W/\log(2+|c|)$ is unbounded. Hence $W\ll\log(2+|c|)$ with absolute, possibly ineffective constants, proving a uniform polynomial bound for the selected product. As in §5, the resulting bound for $d_2$ and the already proved bounds at every actual quotient control all original prime powers, including those not displayed in (8). This argument concerns exactly the six-prime case. The seven-prime result of §4 still retains its comparability hypothesis.
