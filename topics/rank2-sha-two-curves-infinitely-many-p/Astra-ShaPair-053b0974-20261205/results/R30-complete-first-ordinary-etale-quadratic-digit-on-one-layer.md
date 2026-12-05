# R30. The complete first ordinary étale quadratic digit on one division layer

**Intermediate result.** For each original $d=137,219$ the first residue of the pure ordinary quadratic Katz coefficient can be evaluated in characteristic $p$ on $E[\bar\pi]$ alone. The answer uses three rational functions with the fixed old pole set, and division-polynomial derivatives on this first layer. On $\gg X/(\log X)^2$ split study primes in each sufficiently large dyadic interval $[X,2X]$, four fixed rational functions suffice for all varying division-polynomial and Fermat-quotient terms together. The formula retains the complete Teichmüller sum. At every sufficiently large split study prime an addition-law recurrence instead uses fixed chord/tangent slopes and one universal degree-$(p-1)$ carry polynomial, also wholly on the first layer. Horizontal nonvanishing of this sum remains open.

## The true opposite-study-prime layer and its normalization

Use $E=E_1:y^2=x^3-x$ with its original invariant differential $\omega=dx/(2y)$. Take the original nonscaled
$$
                    f=f_d=\frac{d\log R_d}{\omega}
$$
and the individual original ray frame for the chosen $d$ of [a091 R46](../../Astra-2Sha-a091f83b-20261203/results/R46-one-fixed-rational-function-and-the-ordinary-etale-fourier-test.md). That result already computes all digits from the level-$p^{h+1}$ étale row and the first Coates–Wiles coordinate; its equation (3) is used below for the exact named coefficient. Here the new calculation removes the **entire second étale layer** from its first pure digit. We do not claim a new description of its mixed formal weight derivative.

Fix a sufficiently large split study $p$, a formal place $v=(\pi)$ and the opposite place $\bar v=(\bar\pi)$. This exchanges the names of $\pi,\bar\pi$ in a091 R46, which embeds at the barred place. Let $\epsilon=\chi_d(p)$ and write $\beta=d_0[\bar\pi]=\bar\pi\bmod\pi\in\mathbf F_p^\times$ for the residue of the *unit* Gaussian factor in the differential. Use bars implicitly for good reductions and work over $\overline{\mathbf F}_p$. Retain all finite old markings even when their coefficient field is unramified quadratic at $v$. Write $\widehat P$ for the original primitive characteristic-zero $E[\bar\pi^2]$ generator in this frame and $P$ for its reduction, $P_1=[\bar\pi]P$, and $T=pP\in E[\bar\pi]$. The étale kernel reduces injectively at $v$, so these points have orders $p^2,p,p$ respectively. The group of the degree-$p$ one-sided ray $A/K$ of conductor $\bar v^2$ is the principal quotient of $(\mathbf Z/p^2)^\times$; the global Gaussian units lie in its tame kernel.

Here is the Selmer comparison for this conductor; the published [ordinary split-auxiliary theorem R28](R28-full-usual-fitting-of-the-raw-resolvent-at-all-scalar-auxiliaries.md), commit 932e83acafe31f0f035933059448ef245e994aef, does not by itself specialize its $Q\ne p$ assertion to this setting. In the proof of R28 take the big original coefficient ring over the ray $K(\mathfrak f_d p^\infty)$ itself, and keep $v,\bar v$ in the omitted set of the global complex. The complete local determinant basis is the same primitive-old-conductor norm-five elliptic unit. Compose its coefficient homomorphism with $[g]\mapsto\xi(g)[g|_A]$ for $\xi=\psi_{d,v}$. At finite precision JLK Definition 3.5 and Lemma 3.7 again give the genuine twist followed by whole corestriction. The localizations still commute with derived specialization, and $A$ is unramified at $v$. The actual localization chain row at $v$ is free of rank one as in R28, and its base kernel is the usual rational CM Selmer group: $T=\mathbf Z_p(1)\xi^{-1}$ is étale there with local rational Kummer zero, connected with full local rational Kummer at the opposite study place, and the old non-study local rational $H^1$ vanish. Thus its augmented square determinant has Fitting containment $I^s$ with $s=2+\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$; this alone suffices here. The complementary-cone finite elementary bound of R28 continues to hold by the same proof, but is not needed for the residue calculation.

The primitive ray at a rectangular level is $\mathfrak f_d\pi^n\bar\pi^2$. When the full $p$-ray system is normed to it, the exponent at $\bar v$ is lowered to two and remains positive; hence JLK Proposition 3.3(2) contributes no opposite-prime omitted Euler factor. In the chain map at $v$, the **formal** first-layer trace is still Flach's $\pi-\varphi^{-1}$, an integral unit on unramified coefficients. The entire primitive $\bar v^2$ mark, lying in the unramified field at $v$, stays in the translated Coleman function. Explicitly, with formal generator $P_n$ of $E[\pi^n]$, the original rectangular entry is
$$
          R_d([\bar\pi^{-2}]P_n+[\pi^{-n}][u]\widehat P)^{\epsilon^{n+2}},
              \qquad u\in(\mathbf Z/p^2)^\times.
$$
This is precisely the swapped-place instance of a091 R46 below (3), with the full signed Jacobi determinant already in $R_d$. At fixed $u$ the true untwisted formal Coleman derivative is $(\epsilon/\bar\pi)^2 f([u]\widehat P+[\bar\pi^{-2}]w)$ after adjusting the compatible formal basis, as in its preceding Coates–Wiles calculation. At $w=0$ the full formal tame trace contributes $p-1$. The fixed norm-five smoothing transfer is invertible on this ray by the same $5-\chi_d(5)\alpha$ calculation as in R28, including its group label. No average over $u$ has been divided by $p$. Thus the raw group vector with entries $\sum_{u\text{ in principal coset}} f([u]\widehat P)$ is in $I^s$ up to the integral invertible operations from that very local calculation. The coefficient argument applies before reduction at $v$ to the original integral evaluations. Replacing the common $R46$ pair frame by the individual $d$ frame must be done on both generators; here the latter is fixed throughout, so there is no omitted relative $d^{-1}$ in a two-row sum.

Write $u=\widetilde a(1+pk)$, with $a\in\mathbf F_p^\times$, $\widetilde a$ its Teichmüller lift modulo $p^2$, and $k\in\mathbf F_p$. Then $\ell(u)=k\bmod p$ in the generator $1+p$. In the residue field define the whole power moments
$$
 M_j=\sum_{a\in\mathbf F_p^\times}\sum_{k\in\mathbf F_p}
               k^j f([\widetilde a]P+kaT).
$$
Because rank two gives $s\ge2$, $M_0=M_1=0$ unconditionally; the binomial and power first coefficients agree up to sign on taking inverse labels. If the original usual primary group is infinite then $s\ge4$ and $M_2=0$. In a091 R46(3) at $h=1$, $J(k)=(k+2)(k+1)/2$, so the pure quadratic coordinate $a_d$ in that paper, in this swapped convention, satisfies the actual congruence
$$
                 {\rm CW}_d(a_d)\equiv -\frac{M_2}{2\beta^2}\pmod p.
$$
The factor uses $(p-1)(\epsilon/\bar\pi)^2$ and $M_0=M_1=0$. This digit gives a sufficient nonzero test for the original usual group, not the full criterion involving also R46's mixed $b_d$.

## Artin–Schreier descent along the actual étale fiber

The complete marked $f_d$ is even since $R_d(-Z)=R_d(Z)^{-1}$ by [a091 R28, (4)–(6)](../../Astra-2Sha-a091f83b-20261203/results/R28-original-integral-robert-system-and-quadratic-anticyclotomic-moment.md). It vanishes at the origin by the original central identity and positive rational rank. Its poles, all simple, lie at the nonzero fixed torsion set of order dividing $N=4d$, as is also clear from the complete sum of shifted $y/x$ terms. Outside finitely many study primes the old marked points and their poles specialize without collisions beyond their characteristic-zero coincidences. Write $S$ for the actual simple pole support and $q=[\bar\pi]$ for the separable degree-$p$ isogeny in characteristic $p$.

For an isogeny $\alpha$ among $q$ and the integer prime-to-$p$ multiplications, fix a Miller function with divisor $\sum_{\alpha U=0}[U]-\deg(\alpha)[O]$; all the kernels used for this definition have odd $p$ or the usual multiplication by an integer $n$ (where the sum of all $n$-torsion points is zero). Put $b_\alpha=D\log\Psi_\alpha$ using the invariant derivative. In particular $b_q$ has simple poles with residue $1$ at each element of $C$: the order at $O$ is $1-p\equiv1\bmod p$. Translation by $T$ changes $b_q$ by a constant $d_T$ because all principal parts cancel. This constant is nonzero: otherwise $b_q$ descends through $q$ to a function with just one simple pole on a genus-one curve. Put $c=-d_T$, $h=b_q/c$; then $h(Z+T)=h(Z)-1$ and $h$ is odd by symmetry of its Miller divisor.

Put $B_j(Z)=\sum_{k\in\mathbf F_p} k^j f(Z+kT)$ and define rational functions on the target by
$$
 q^*g_0=B_0,\qquad q^*g_1=B_1-h B_0,\qquad
 q^*g_2=B_2-2hB_1+h^2B_0.
$$
They descend since translation gives $B_1\mapsto B_1-B_0$ and $B_2\mapsto B_2-2B_1+B_0$. The ordinary trace $g_0$ is the fixed old CM translate times the Frobenius differential factor. For each simple $v=y/x$ summand this follows by comparing all residues of $\sum_{k}v(Z+kT)$ with $\beta v(qZ)$ (the primary $q$ preserves $E[2]$), and then by oddness. Acting on the prime-to-$p$ old CM labels by $q$ gives $g_0=\beta\epsilon f$ in the original rigidified frame. This equality is also the original differentiated norm relation stated after R46 (3). Hence $B_0$ has a zero of order at least two at $O$. Also $B_1$ is odd and vanishes at $O$. Thus $g_1,g_2$ have no pole at $O$: the possible products $hB_0$, $hB_1$ and $h^2B_0$ are regular there. The other poles of $g_j$ are simple and occur only at $qS$. Distinct old points cannot collide under $q$. At $Z=S_0\in S$, the only polar summand is $k=0$. Therefore $\operatorname{res}_{qS_0}g_j\omega=(-h(S_0))^j\operatorname{res}_{qS_0}g_0\omega$, for $j=1,2$. This describes $g_1,g_2$ up to constants. Oddness determines the constant for $g_1$. The constant for $g_2$ drops out of the physical sum since $\sum a^{-2}=0$ for $p>3$.

There is no high isogeny at an old pole in these residues. Let $N$ kill the fixed old set and be prime to $p$. The commuting division-polynomial identity (compare divisors of both products) gives in characteristic $p$
$$
  N b_q([N]Z)-N^2 b_q(Z)=\beta b_N(qZ).
$$
Indeed $\Psi_q([N]Z)\Psi_N(Z)^p$ and $\Psi_N(qZ)\Psi_q(Z)^{N^2}$ have the identical divisor, and $d\log$ kills the $p$-power. At an old nonzero $S_0$, taking Laurent constant terms yields
$$
       b_q(S_0)=-\beta\,\operatorname{const}_{qS_0}(b_N)/N^2.
$$
Use a translated odd parameter at each point with tangent the same $\omega$: both isogenies have no quadratic term at the origin, and odd $b_q$ has constant zero at its pole $O$. Thus even the old residues of $c^jg_j$ are determined by the fixed $N$-division function at fixed old marks and powers of $\beta$.

Finally apply the same commutation formula with the integer representative $a=1,\dots,p-1$:
$$
 \frac{h([a]P)}a=h(P)+\frac{\beta\, b_a(P_1)}{c a^2}.
$$
Writing $q_p(a)=(a^{p-1}-1)/p\bmod p$, one has $\tilde a=a+pa q_p(a)\bmod p^2$. Since $h(Z+T)=h(Z)-1$, define $t_a=\beta b_a(P_1)/(c a^2)-q_p(a)$ and obtain $h([\tilde a]P)/a=h(P)+t_a$. Reindex each principal fiber by $k'=ka$. Taylor expansion of $B_j$ in the descended rational functions gives the complete formulas
$$
 M_1-h(P)M_0=\sum_a (t_a g_0(aP_1)+a^{-1}g_1(aP_1)),
$$
$$
 M_2-2h(P)M_1+h(P)^2M_0
   =\sum_a\{t_a^2g_0(aP_1)+2t_a a^{-1}g_1(aP_1)+a^{-2}g_2(aP_1)\}.
$$
In the rank-two application $M_0=M_1=0$, so the second expression gives the genuine $M_2$ on the $\bar\pi$-layer alone. This eliminates the $p(p-1)$ second-level evaluations and retains all $p-1$ original tame labels. The next calculation removes every varying Miller word and Fermat quotient from the first-layer test on an infinite subfamily.


## Fixed characteristic-zero weights for both descended corrections

Put $G_0=f$ and normalize $g_j$ by $c^j/(\beta^{j+1}\epsilon)$. At a target pole $R=qS_0$ the normalized residue is
$$
 r_{j,R}=\left(\operatorname{const}_{R}(b_N)/N^2\right)^j
                             \operatorname{res}_{R}(f\omega).
 \tag{4}
$$
Indeed $-h(S_0)=(\beta/c)\operatorname{const}_{qS_0}(b_N)/N^2$. The set $qS$ equals $S$ by $g_0=\beta\epsilon f$ and injectivity of $q$ on old torsion. Consequently the entire right side of (4), indexed by $R\in S$, is the reduction of fixed characteristic-zero data. Use the translate of the same odd local parameter at every point, normalized to tangent $\omega$. The data are defined over a fixed number field containing the old division points. The sum of these residues is zero in characteristic zero, since it reduces to zero at every sufficiently large split study prime by the already constructed $g_j$. On a genus-one curve the residue map from differentials with at most simple poles at $S$ has image precisely the single relation that their sum vanish: its kernel is the space of regular differentials and Riemann–Roch gives image dimension $|S|-1$. Choose the characteristic-zero $G_1,G_2$ with these residues for $G_j\omega$, imposing oddness for $G_1$ and $G_2(O)=0$ for the even $G_2$. Parity follows from the residues, oddness of the Miller derivative and the parity of the corresponding $g_j$; one may project by $(1\pm[-1]^*)/2$ on the functions. After deleting the finitely many primes of bad reduction of this fixed linear system, these give the normalized $g_1$ exactly and normalized $g_2$ modulo constants. Thus even the two correction functions are reductions of two single fixed characteristic-zero functions for each original row.

## Four rational edge functions suffice on a family of split study primes

For $g$ one of $2,3,5,7$ use $b_g=D\log\Psi_{[g]}$, a fixed rational function on $E_1$. On $x\in\mathbf F_p^\times$ write $\tau_x=h([\widetilde x]P)/x-h(P)$ and put $u_x=(c/\beta)\tau_x$, so that $u_1=0$. With $Z=[\widetilde x]P$, the commutation identity gives
$$
 h([g]Z)/g=h(Z)+\beta b_g([x]P_1)/(cg^2).
$$
The Teichmüller lift of $gx$ is the product of the two Teichmüller lifts; its correction to $[g]Z$ is $[gx\,q_p(g)]T$. Since translation by $T$ subtracts one, it follows that
$$
 u_{gx}-u_x=g^{-2}x^{-1}b_g([x]P_1)-(c/\beta)q_p(g).
$$
For $e_g=\operatorname{ord}_p(g)$ sum this along the $g$-cycle through $1$. Its telescoping sum is zero and $e_g$ is a unit in characteristic $p$. The resulting edge formula is
$$
 u_{gx}-u_x=g^{-2}\left(x^{-1}b_g([x]P_1)
       -e_g^{-1}\sum_{j=0}^{e_g-1}g^{-j} b_g([g^j]P_1)\right).       \tag{5}
$$
All points in (5) are nonzero $p$-torsion and hence avoid the poles of the fixed $g$-division functions. This specifies the original potential uniquely whenever these four integers generate $\mathbf F_p^\times$, since all vertices are then connected and $u_1=0$. All cycle relations hold by the derivation from the genuine lifts. With $M_0=M_1=0$, the result is the following scalar on the complete first étale layer:
$$
 \frac{c^2}{\epsilon\beta^3} M_2=
 \sum_{x\in\mathbf F_p^\times}\left(
 u_x^2 f([x]P_1)+2u_x x^{-1} G_1([x]P_1)+x^{-2}G_2([x]P_1)\right).
                                                                    \tag{6}
$$
The constant ambiguity for $G_2$ cancels in this formula. Neither $c$ nor $\epsilon\beta^3$ need be computed to test nonvanishing. Each row uses its own original frame $P_1$. All four Miller functions are fixed over $\mathbf Q$, with their poles supported on $E[g]$, of cardinality at most $49$.

Here is a quantitative unconditional supply of such study primes. Let $X$ be sufficiently large, set $z=X^{2/9}$, and first sieve primes $p\in[X,2X]$ with $p\equiv5\bmod8$ for which $(p-1)/4$ has no odd prime factor $<z$. For odd squarefree $d$ the condition $d\mid(p-1)/4$ singles out one coprime residue class modulo $8d$, by CRT. Relative to density $1/4$ among primes, the multiplicative sieve density is $1/\varphi(d)$. It has dimension one, since the product of $1-1/(\ell-1)$ over odd primes $\ell<z$ is comparable to $1/\log z$ by Mertens and a convergent positive product. The dimension estimate on subintervals also follows from $\sum_{w\le\ell<z}(\log\ell)/(\ell-1)=\log(z/w)+O(1)$. The errors summed to $D=X^{1/2}/(\log X)^B$ are $O_A(X/(\log X)^A)$ for every prescribed $A$, taking $B$ large and allowing the fixed factor $8$ in the moduli, by Bombieri–Vinogradov and partial summation. The dimension-one linear lower sieve thus supplies $\gg X/(\log X)^2$ such primes: $\log D/\log z\to9/4>2$, where its lower function is positive. The original statements used here are [Bombieri, §7, Théorème 17](https://www.numdam.org/item/AST_1987__18__1_0/) and [Iwaniec, *Rosser's sieve*, Theorem 1, (1.5), §2.2, Table 2](https://doi.org/10.4064/aa-36-2-171-202).

Let $H_p$ be the subgroup generated by the four prime integers. If $|H_p|\le Y=2X/z$, then two distinct elements of the box of exponent vectors $[0,\lceil Y^{1/4}\rceil]^4$ have the same image. Thus $p$ divides one of the nonzero integers $\prod_g g^{u_g^+}-\prod_g g^{u_g^-}$ with $0<\max|u_g|\le\lceil Y^{1/4}\rceil$, where $u_g^\pm=\max(\pm u_g,0)$. Multiplicative independence over $\mathbf Q$ gives nonzero differences. Their product in absolute value has log $O(Y^{5/4})$. The number of such exceptional primes in this dyadic interval is $O(X^{35/36}/\log X)$. At every remaining sieve prime the index of $H_p$ is $<z$. It is odd since $2$ is a quadratic nonresidue at $p\equiv5\bmod8$; hence it divides the odd integer $(p-1)/4$. The sieving condition forces index one. In particular (5)–(6), with a fixed finite collection of characteristic-zero rational functions independent of the studied prime and no Fermat-quotient input, apply to $\gg X/(\log X)^2$ split study primes in every sufficiently large dyadic interval. The estimate counts primes on which the formulas work; no lower bound for the number where either original scalar in (6) survives has been established.


## A single addition-law recurrence at every split study prime

Here is a complement to the four bounded-degree multiplicative edges (5). It works at every sufficiently large split study prime wholly in the residue field and uses one universal polynomial of degree $p-1$. Keep each original $P_1$, with its first-layer subgroup and tangent convention. Define the symmetric slope on the fixed Weierstrass model by
$$
 \mathscr A(Z,W)=\frac{y(Z)-y(W)}{x(Z)-x(W)},\qquad
 \mathscr A(W,W)=\frac{3x(W)^2-1}{2y(W)}.
$$
For $x=1,\dots,p-2$ put $A_x=\mathscr A([x]P_1,P_1)$ with the tangent at $x=1$. All denominators are units, as the only other exception would be $x=-1$. Define
$$
 B_p(X)=\sum_{j=1}^{p-1}\frac{(-1)^{j-1}}j X^j\in\mathbf F_p[X],
 \qquad S(P_1)=\sum_{x=1}^{p-2} A_x .
$$
Starting with $u_1=0$, compute all the $u_x$ in (6) by
$$
      (x+1)u_{x+1}-x u_x=A_x+B_p(x)S(P_1),
                 \qquad 1\le x\le p-2.                           \tag{7}
$$
In particular this uses one copy of the first étale torsion group, additions and slopes on $E_1$, and arithmetic in characteristic $p$. There are no second-layer evaluations, local periods or division polynomials of growing degree in (7).

To prove the formula, work first in the function field in characteristic $p$. The identity for the Miller derivative is
$$
 b_q(Z+W)-b_q(Z)-b_q(W)=\beta\mathscr A(qZ,qW).                \tag{8}
$$
Indeed for generic $W$ the left side, in variable $Z$, has only the points of $-W+C$ and $C$ as poles, all simple with residues respectively $+1$ and $-1$ in $\omega$. The slope on the target has the corresponding simple poles at $-qW$ and $O$ with the same signs, and multiplying by $\beta$ gives the correct principal parts after pullback. The remaining constant in $Z$ is zero: at $Z=O$ the regular part on the left after its pole is zero since $b_q$ is odd, and the slope is $-1/t+O(t)$ in an odd parameter with first derivative $\omega$ and zero quadratic term. This proves (8) in the rational function field of two variables, hence also at the points used below by regular specialization.

For each $x=1,\dots,p-2$, the Teichmüller lift satisfies
$$
   (\widetilde{x+1}-\widetilde x-1)/p=B_p(x)\pmod p,
$$
since $\widetilde x=x^p\bmod p^2$ and $\binom pj/p\equiv(-1)^{j-1}/j\bmod p$. At $Z=[\widetilde x]P$, $W=P$, formula (8) gives
$$
 h(Z+W)=h(Z)+h(W)+(\beta/c)A_x.
$$
The actual target $[\widetilde{x+1}]P$ is $Z+W+[B_p(x)]T$, so its $h$-value changes by $-B_p(x)$. For the already defined $x u_x=(c/\beta)(h([\widetilde x]P)-x h(P))$, this yields the left side of (7) as $A_x-(c/\beta)B_p(x)$. Oddness of $h$ and $\widetilde{-1}=-1$ in the original level give $u_{-1}=u_1=0$. The sum over the indicated $p-2$ steps telescopes to zero. Furthermore $B_p(0)=B_p(-1)=0$ (the latter also from its binomial definition), and $\sum_{x\in\mathbf F_p}B_p(x)=-1$, since only the top power contributes and its coefficient is one. Consequently $c/\beta=-S(P_1)$, proving (7) with its displayed sign. Formula (6) follows unchanged at every split study prime. The four-function multiplicative version on the sieved subfamily has no degree-$p-1$ edge polynomial. Both computations retain the entire original quadratic sum.
