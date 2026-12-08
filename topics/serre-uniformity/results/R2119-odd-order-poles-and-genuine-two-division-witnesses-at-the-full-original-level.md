# Odd-order poles of an unmarked class-number-one comparison, detected by genuine two-division fields

Let $E/\mathbf Q$ be non-CM and suppose that $p>37$, $p\equiv1\bmod12$, is an actual nonsplit Cartan-normalizer prime. Let its quadratic quotient be the imaginary class-number-one field $k$ of discriminant $-d$ with $d\in\{7,8,11,19,43,67,163\}$. Use the [unmarked exact-level theorem](./R2119-exact-cm-torsion-from-one-unmarked-class-number-one-cartan-prime.md), immutable formal blob 7f9034a0ec9bb4c54ce3e58aa83ea11ae3e3fb46, including its dyadic analysis. There is a genuine pole and we write
$$
 N=\gcd_{r\ {\rm pole}}\{-v_r(j(E))\},\quad
 Y=\operatorname{den}(j(E))^{1/N},\qquad
 R=\operatorname{sf}(Y)=\prod_{v_r(Y)\ {\rm odd}}r .
$$
We treat **odd $N$**; this is automatic for $d=7,8$. Then $R$ is the product of precisely the poles of odd order and $R>1$ since the integers $v_r(Y)$ have gcd one. We use the normalization from that theorem: a common rational quadratic twist gives $E'$ and $A=A_d$ of maximal CM order with $E'[N]\simeq A[N]$. The reference is the fixed curve of conductor $d^2$ for odd $d$, conductor $256$ for $d=8$. Each prime factor of the full $N$ is inert in $k$. The following effective bounds use all of $N$, including any small prime factors and their powers:
$$
 \begin{array}{c|c}
 d & \text{necessary lower bound on the odd multiplicity support}\\ \hline
 7     & R\gg N^4\\
 8     & R\gg N^2\\
 11,19,43,67,163 & R\gg N^2 .
 \end{array}                                                       \tag{1}
$$
For $d=8$ the quartic bound $R\gg N^4$ also holds if the quadratic two-division sign field is real or if its cyclic cubic extension below is unramified over $2$. Thus, for example, a single odd-order pole in the row $d=7$ must itself be $\gg N^4$, regardless of any number of even-order poles of arbitrary sizes. In the other six rows a single odd-order pole always has size $\gg N^2$, also when it is inert in $k$. The implicit constants are absolute because there are seven fixed reference curves. No density of quadratic class numbers or assumption on the number of even-order poles occurs.

## 1. The sign field and a place of odd trace

Write $K_2=\mathbf Q(E'[2])$, let $b$ be its quadratic sign field, and put $\Delta_b=\operatorname{disc}(b)$. Quadratic twisting has no effect on two-torsion. The actual exceptional $p$ excludes any rational cyclic isogeny of $E'$ by Lemos's theorem. Thus the two-division action is transitive on the three nonzero points. At every odd-order pole its inertia contains a transposition from the Tate parameter. Hence the image is $S_3$, $b$ is quadratic and $K_2/b$ is cyclic cubic. On the normalized curve the primes away from $2$ and the odd prime $d$ (when present) are good or multiplicative. Multiplicative reduction gives a local stable two-line, so the entire local two-division group has order at most two. At an odd $d$ the order-four inertia generator on $T_2(E')$ has square $-I$ and cannot be identity mod $2$ (otherwise its square would be $I\bmod4$). Its transposition is normal in the decomposition group and has normalizer of order two in $S_3$. Thus $K_2/b$ is unramified at every odd prime, and actually split in the relative extension at the odd bad primes of $E'$. An odd-degree Galois extension cannot ramify at a real place. The only odd sign ramification is at the odd-order poles and, for the odd rows, at $d$. In particular
$$
               |\Delta_b|\le8\,d R ,\qquad
             b\ne k.                                                \tag{2}
$$
Indeed all the odd-order poles are away from $2,d$ and ramify in $b$ whereas they are unramified in $k$. The factor eight allows all quadratic dyadic discriminants.

Call an odd rational prime $q$ a witness if both curves are good there and exactly one of their mod-two Frobenius elements is a three-cycle (their traces have opposite parity). Every witness satisfies
$$
                              q\ge N^2/16 .                          \tag{3}
$$
If $q\nmid N$ equality of the $N$-torsion gives $N\mid a_q(E')-a_q(A)$ and the nonzero difference is at most $4\sqrt q$. If $q\mid N$ is at least five, both curves have good supersingular reduction there, hence both integer traces vanish. At $q=3$ the true original comparison modulo $p>37$, good reduction, and Hasse already give equal integer traces. Thus no odd witness divides $N$. In the rows $d=7,8$ the CM endomorphisms $[\sqrt{-2}]$ for $d=8$ and the norm-two CM isogeny for $d=7$ supply a rationally stable two-line as follows. For $d=8$, conjugation sends the degree-two endomorphism to its negative, leaving its kernel invariant. For $d=7$, two splits in $k$. The two degree-two eigenspaces are permuted by $G_{\mathbf Q}$, and their third nonzero vector (the sum of their generators) is invariant because the residue field of each factor is $\mathbf F_2$. Equivalently it is the unique rational line in the complement of the exchanged axes. Thus $a_q(A)$ is even at every odd good prime in both rows.

## 2. The seven and eight rows

For $d=7$, $E'$ is good ordinary at two. The local mod-two module has a stable line from its connected–étale sequence. Its image locally has order at most two and $K_2/b$ is split above two. Consequently the global cyclic cubic is everywhere unramified. Choose an ordinary ideal class of $b$ with nonidentity Artin action on $K_2$; it exists by unramified class field theory. Minkowski's ideal-class bound gives an integral representative $\mathfrak a$ with
$$
                 \mathrm N\mathfrak a\le C\sqrt{|\Delta_b|}.
$$
Some prime ideal factor has nonidentity Artin action. For an odd ramified rational prime its prime ideal has square principal, so has trivial image in a group of order three; an inert prime ideal is itself generated by the positive rational prime. The ideal found therefore lies over a split rational prime $q$ with Frobenius a three-cycle on $E'[2]$. It cannot lie over two by the preceding splitting, or over an odd bad prime by §1. It is a genuine good witness at $q\le C\sqrt{|\Delta_b|}$. Equations (2)–(3) prove $R\gg N^4$.

For $d=8$, if $K_2/b$ is unramified at two the same argument applies with one possible qualification: a prime above two must not consume the nontrivial Artin symbol. When two is inert or ramified in $b$, its ideal is principal or has square principal, so this is automatic. If two splits in $b$ and its unramified Frobenius has order three, Minkowski alone would not give an odd witness. We treat this dyadic case explicitly below.

If two splits in $b$, a nontrivial unramified Frobenius over it would give the cyclic unramified cubic as the full local two-division field over $\mathbf Q_2$. In a short rational Weierstrass model, the three roots $e_1,e_2,e_3$ would then lie in $\mathbf Q_2^{\rm nr}$ and Frobenius would permute them cyclically. All three differences would have the same **integer** valuation $t$. The discriminant $16\prod_{i<j}(e_i-e_j)^2$ would have valuation $4+6t$, equal to $1\bmod3$. On the other hand the actual prime-to-two inertia at two has order four by the unmarked theorem, §7. Over the maximal unramified field good reduction is obtained after an extension of ramification degree four, by killing that finite inertia and Néron–Ogg–Shafarevich. The valuation of the same discriminant over this good-reduction field is a multiple of twelve (one changes to a good Weierstrass equation). Thus $12\mid 4v_2(\Delta)$, a contradiction. In the unramified cubic case at two the prime ideal witness from Minkowski can therefore always be taken odd; this proves the quartic bound.

Suppose instead $K_2/b$ ramifies over two in the row $d=8$. Its degree being three, that ramification is tame, of conductor exponent one. In $S_3$ wild inertia is a normal two-subgroup of inertia. If inertia has order divisible by three then it must be the tame $C_3$: no normal nontrivial two-subgroup can occur there, and tame inertia is cyclic. Rational Frobenius acts on this inertia by squaring, so the local decomposition group is $S_3$ and $b$ is unramified inert at two. Its odd fundamental discriminant $\Delta_b$ is $5\bmod8$. For an odd $a$ choose
$$
                 \alpha=(a+\sqrt{\Delta_b})/2\in\mathcal O_b.
$$
Its trace is odd, its norm $(a^2-\Delta_b)/4$ is odd, and its reduction mod two lies in $\mathbf F_4^\times\setminus\{1\}$ (the trace of $1$ in the quadratic residue field is zero). The cubic ray character on principal ideals prime to two is nontrivial on that residue group, since it actually ramifies. All real factors are trivial and there are no other finite conductor primes. Thus the Artin symbol of $(\alpha)$ is nontrivial. One prime ideal factor still has nontrivial action, and lies over an odd prime $q$. Such a prime cannot be fixed by conjugation on $b$: the cubic Artin action is inverted by the outside transposition in $S_3$. So $q$ splits and is a good witness as in §1. When $\Delta_b>0$, take $a$ odd within one of $\sqrt{\Delta_b}$; this gives $q\le|\mathrm N\alpha|\ll\sqrt{\Delta_b}$. For $\Delta_b<0$ take $a=1$ to obtain $q\ll|\Delta_b|$. This completes the $d=8$ bounds.

## 3. An unconditional good witness in each of the five other fields

For $d=11,19,43,67,163$ choose a fixed nonzero point of $A[2]$ and let $C$ be its degree-three field. Its normal closure has group $S_3$ and quadratic sign field $k$. This follows from the recorded two-division field or from the order-four inertia at $d$ and the dyadic supersingular $C_3$ inertia. The cubic $C$ has a single place above two and is totally ramified of degree three there: inertia acts transitively on the three points. The curve $E'$ likewise has good supersingular reduction at two since the exact integer trace agrees with $a_2(A)=0$. Its local two-division image is $S_3$, with tame inertia $C_3$ and unramified quadratic sign field, as in §5 of the unmarked theorem.

Let $L=bC$. Since $b\ne k$, the non-Galois cubic $C$ remains non-Galois of degree three after base change to $b$. In fact its full splitting field has unique quadratic subfield $k$ and is disjoint from $b$. It follows that $K_2L/L$ is a cyclic extension of degree three: $K_2/b$ is Galois cubic, so containment would make $L/b$ that Galois cubic. This extension is everywhere unramified. Away from two this follows by base change from §1, as do the real places. At two, after the unramified quadratic base change, adjoining $C$ has tame ramification index three and kills the index-three tame inertia of $K_2/b$.

In fact the extension $K_2L/L$ splits at its prime above two. There is just one local $S_3$ two-division field with tame inertia $C_3$ of this type inside a fixed algebraic closure of $\mathbf Q_2$. To see uniqueness, use a tame inertia generator $\tau$ and an arithmetic Frobenius lift $\phi$, with $\phi\tau\phi^{-1}=\tau^2$. Any surjection with inertia $C_3$ sends $\tau$ to a three-cycle and $\phi$ to a transposition. The six possible ordered pairs of images are conjugate in $S_3$ (after fixing the image of $\tau$, its centralizer cycles all three choices of transposition). The wild inertia has trivial image. Thus the two local $S_3$ extensions for $A$ and $E'$ coincide. Their unramified quadratic subfield together with any single root field is the full local splitting field, hence is already $L$ at two. [Tame ramification and base change](https://stacks.math.columbia.edu/tag/0EXW).

An ideal class of $L$ with nonidentity cubic Artin symbol has a representative of norm at most $C_6\sqrt{|\operatorname{disc}L|}$ by the ordinary Minkowski bound in degree six. One prime ideal factor $\mathfrak q$ still has nonidentity symbol. This factor cannot lie over two by the preceding local equality, or over any odd bad prime for $E'$ (including $d$) by §1. Let $q$ be its rational prime and $f$ its residue degree. The $f$-th power of the rational Frobenius on $E'[2]$ has order three. In $S_3$ this forces rational Frobenius itself to have order three and $3\nmid f$. On $A[2]$ the $f$-th Frobenius power fixes our chosen line since $C\subset L$, so it has order dividing two and the original Frobenius on $A[2]$ cannot have order three. This proves that $q$ is a good witness. Discriminants of the order spanned by products of an integral basis of $b$ and of $C$ give
$$
  N^2/16\le q\le C_6\sqrt{|\operatorname{disc}L|}
            \le C_6|\operatorname{disc} C|\,|\Delta_b|^{3/2}.       \tag{4}
$$
Here $b$ and $C$ are linearly disjoint, so the traces of products factor and the product-basis discriminant is $\Delta_b^3(\operatorname{disc}C)^2$; passage to the maximal order can only reduce its absolute value. In particular (4) always supplies a **good** odd prime of opposite trace parities, regardless of the other pole sizes.

## 4. A squarefree weight-two level gives the quadratic bound

We now strengthen the resulting bound on $R$ in those same five rows. Let $\bar\rho=E'[2]$, regarded over $\overline{\mathbf F}_2$. The natural two-dimensional module of $S_3=\mathrm{GL}_2(\mathbf F_2)$ is absolutely irreducible, since its two eigenlines for a three-cycle are exchanged by a transposition. It is finite flat at two by good reduction there, and its decomposition group there is nonscalar. It is not induced from $\mathbf Q(i)$: induction of a character from a quadratic field would give a subgroup of index at most two acting diagonally over $\overline{\mathbf F}_2$, so its quadratic field must be the unique index-two field $b$ of $S_3$, which ramifies at an odd pole. The representation is modular by modularity of the rational elliptic curve.

Its prime-to-two Serre conductor is exactly $dR$. At the odd row prime $d$ and each odd-order pole inertia is the tame transposition with one-dimensional invariant space. All other odd primes are unramified, including every even-order multiplicative pole. Buzzard, *On level-lowering for mod 2 representations*, Proposition 2.4, proves multiplicity one under precisely the nonscalar dyadic condition. Theorem 3.2 for a representation finite at two, its following remark, and Corollary 2.7 give a normalized characteristic-zero form $g$ of weight two and level $dR$ with trivial character realizing $\bar\rho$. The character choice is allowed since $\det\bar\rho$ is trivial and the inducing-field exception was excluded. The primitive level is exactly $dR$, since the prime-to-two residual conductor divides the level of any primitive realizing form. At each $r\mid dR$, the squarefree-level and trivial-character weight-two newform has $a_r(g)=1$ or $-1$. [Buzzard, Proposition 2.4, Corollary 2.7 and Theorem 3.2](https://www.wstein.org/people/buzzard/papers/papers.html).

If any $r\mid R$ splits in $k$, the exact original CM comparison already gives $r\ge(N-1)^2$ and (1) follows. Assume henceforth that every $r\mid R$ is inert in $k$. Let $a$ be the normalized weight-two form of the fixed $A$. For every $r\mid R$ it is good with $a_r(a)=0$. In a common coefficient field with prime $\lambda\mid 2$, choose either root $\beta_r$ of $X^2+r$. The oldform obtained by applying $1-\beta_r V_r$, with $V_rf(z)=f(rz)$, is stabilized at $r$; its $r$-power coefficients are the powers of the other root. Both roots reduce to $1\bmod\lambda$, since $r$ is odd. Do this at each $r\mid R$. The level is $d^2R$, and every $r$-power coefficient agrees modulo $\lambda$ with the corresponding $a_r(g)^j=1\bmod\lambda$. Thus no variable prime must be removed by raising its level exponent to two.

The form $a$ has no Euler coefficients at positive multiples of $d$ because its exact level has $d^2$ and its character is trivial. Remove the Euler factor at $d$ on $g$ using $1-a_d(g)V_d$, raising the level from $dR$ to $d^2R$. On each of the two resulting forms remove the Euler factor at the good prime $2$ using $1-a_2 V_2+2V_2^2$, reaching a common level $4d^2R$ with trivial character. All the operations at distinct primes commute, have algebraic-integer coefficients and preserve $a_1=1$. The expansions are distinct modulo $\lambda$ because equality away from the levels would give equality of the semisimplified two-dimensional mod-two Galois representations by Chebotarev and Brauer–Nesbitt (the determinants already agree). The two modules are both absolutely irreducible and distinguishable by a transvection at any $r\mid R$; $A[2]$ is unramified there.

The weight-two Sturm bound on $\Gamma_0(4d^2R)$ gives a first unequal coefficient by index at most
$$
 \frac16[\mathrm{SL}_2(\mathbf Z):\Gamma_0(4d^2R)]
     =d(d+1)R\prod_{r\mid R}(1+1/r)=:K_d(R).
$$
The usual congruence theorem for integral expansions holds even at a coefficient prime dividing the level. At $2,d$ the depleted coefficients vanish; at primes of $R$ the Euler powers already agree. Multiplicativity and the common good Hecke recurrence therefore supply a prime $q\le K_d(R)$, $q\nmid2dR$, with unequal prime coefficients modulo $\lambda$. At a good prime for $E'$ this is a witness and (3) applies. Otherwise $q$ is an even-order pole, with $E'[2]$ unramified and its Frobenius of trace zero in characteristic two because it preserves a Tate line. At an inert pole the good CM trace is zero, so this cannot be the mismatch. At a split pole $q\ge(N-1)^2$ as before. This proves in either case
$$
                       N^2/16\le K_d(R).                              \tag{5}
$$
For a reference for the integral Sturm bound, see [W. Stein, *Modular forms, a computational approach*, Theorem 9.18](https://www.wstein.org/books/modform/modform/newforms.html#sturm-s-theorem). In the branch containing a split divisor of $R$ one already has the stronger $(N-1)^2\le R$ directly. Finally if $R<N^2$, at most two distinct primes divide $R$, since each is at least $N-1$ and $(N-1)^3>N^2$. Thus the Euler product on the right of (5) is at most $(1+1/(N-1))^2$. This gives $R\gg N^2$ with an absolute effective constant in all five rows, completing (1).

The earlier estimates for a noncommon quadratic quotient and the two-division sign (in particular R2098) treat products of exceptional primes above $37$ with estimates depending on the sign discriminant and the cubic positive contact support. Here the unmarked exact-level input compares the entire generally composite $N$ to one fixed maximal-order curve; (4) is a specified good-prime mismatch, (5) retains the exact squarefree local level, and the quartic exponent for $d=7$ comes from the genuinely non-CM curve lacking the CM reference's rational two-line. An absolute upper bound for $N$ in terms of no support parameter remains open.


## 5. Explicit effective constants

The effective statements above admit the following simple, deliberately nonoptimal choices:
$$
 \begin{array}{c|c}
 d & \text{explicit necessary inequality}\\ \hline
 7 & R\ge N^4/14336\\
 8 & R\ge N^2/1024\\
 11,19,43,67,163 & R\ge N^2/\{17d(d+1)\}.
 \end{array}
$$
In the quartic cases of the row $d=8$ one may take $R\ge N^4/16384$.

For degree two Minkowski's bound is at most $\sqrt{|\Delta_b|}$. Thus the first row follows from $N^2/16\le q\le\sqrt{56R}$. In the unramified dyadic case of the second row use $N^2/16\le q\le\sqrt{64R}$. In its ramified real case the chosen odd $a$ satisfies $|a-\sqrt{\Delta_b}|\le1$, so
$$
 |\mathrm N\alpha|\le(2\sqrt{\Delta_b}+1)/4\le\sqrt{\Delta_b}.
$$
In its ramified imaginary case $|\mathrm N\alpha|=(1+|\Delta_b|)/4\le|\Delta_b|\le64R$, proving the stated quadratic constant. Finally the original prime is at least $61$, so $N\ge61$. If $R<N^2$, the Euler product in (5) is at most $(61/60)^2$ and $16(61/60)^2<17$; if $R\ge N^2$ the same conclusion already holds. These constants impose no restriction on the even-order poles.

The precise mod-two inputs in §4 are Buzzard, *On level-lowering for mod 2 representations*, Mathematical Research Letters 7 (2000), Proposition 2.4 on p. 101, Corollary 2.7 on p. 103, and Theorem 3.2 with its following remark on p. 108. The nonscalar dyadic hypothesis and the excluded inducing field are checked before invoking them. The use of trivial character follows from Corollary 2.7, so the comparison really takes place on $\Gamma_0(4d^2R)$. Stein's Theorem 9.18 permits a prime over two dividing the common level.

## 6. The earlier analytic witness, now applied to the entire original modulus

There is also an absolute $\eta>0$ for which
$$
                       R\gg N^{12/5+\eta}
$$
holds in all seven rows, with an **ineffective** constant. The analytic prime witness for this assertion is already [R1325, §§1–3, (VL.5)](./R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md). We use that registered result directly.

Its hypotheses hold here: the genuine Cartan field $k$ differs from the two-division sign field $b$, and the given original $p_0$ satisfies $p_0\equiv1\pmod3$. For its absolute $\delta>0$, shrunk as there so $0<\delta<1/24$, the result supplies an actual prime $q>3$ with
$$
 q\ll_\epsilon |\Delta_b|^{5/6-2\delta+\epsilon},\qquad
 \chi_k(q)=-1,\qquad
 \operatorname{Frob}_q\text{ a three-cycle on }E'[2].
$$
The cubic positive contact factor is absent in exactly this stated congruence on the original prime. The witness is unramified in the two-division field. It is away from the odd fixed bad prime $d$, whose inertia is a transposition; it is away from every multiplicative pole, whose full local two-division group has order at most two. The normalized curve $E'$ and the fixed reference are consequently both good there. Since $q$ is inert in $k$, $a_q(A)=0$, whereas $a_q(E')$ is odd.

This same prime cannot divide $N$: for $q\ge5$ such a divisor would give good supersingular reduction and trace zero. The exact original $N$-comparison therefore gives
$$
                         N\mid a_q(E'),\qquad N^2\le4q.
$$
With $\epsilon=\delta$ and $|\Delta_b|\le8dR$, this yields
$$
 R\gg N^{\,2/(5/6-\delta)},\qquad
 \eta=\frac{2}{5/6-\delta}-\frac{12}{5}>0 .
$$
The ineffective constant is inherited from R1325's Brauer–Siegel input. R1325 already proved the superquadratic bound for the single original prime; that result is not counted again. The new application here is the divisibility by the entire $N$ at the same genuine prime, including all its small factors and all their powers. The explicit quadratic bounds in §5 have effective constants, and the quartic rows retain their stronger exponent. Neither type of estimate supplies an absolute upper bound for the variable odd-pole support.
