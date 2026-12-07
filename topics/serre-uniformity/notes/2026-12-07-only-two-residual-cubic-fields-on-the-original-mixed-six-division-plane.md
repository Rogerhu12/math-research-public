# The only residual cubic fields on the two genuinely mixed original lines

Let $M=\mathbf Q(\sqrt{-3})$, let $E/\mathbf Q$ be non-CM, and let $p$ be an actual exceptional nonsplit-normalizer prime whose normalizer quotient field is $M$. Write $J=j(E)$. Assume $3\parallel p+1$, and assume that $H_2=\mathbf Q(E[2])$ and $H_J=M(\sqrt[3]J)$ are two distinct $S_3$ fields with quadratic subfield $M$. Suppose that the actual third $S_3$ field $H_R$ of the original rotation is in $H_2H_J$ and differs from both. For every sufficiently large $p$ the following is necessary. Choose the sign of the square root in $J-1728=-3v^2$ as specified below. Then $3\mid v$ and
$$
 U=8+v/3,\qquad V=8-v/3,\qquad J=27UV,\qquad U+V=16.
$$
Precisely one of the following three shapes must hold, for some nonzero integer $x$:
$$
 \begin{array}{c|c|c}
 U&\text{the place }p&\text{the residual cubic field}\\ \hline
 2x^3 &p\mid V,\quad3\nmid v_p(V)&M(\sqrt[3]2)\\
 4x^3 &p\mid V,\quad3\nmid v_p(V)&M(\sqrt[3]2)\\
 p^c x^3 &p\mid U,\quad p\nmid V&M(\sqrt[3]p).
 \end{array}                                                     \tag{1}
$$
In the last row $c=2$ if $p\equiv2\bmod9$ and $c=1$ if $p\equiv5\bmod9$. In every row $J$ is a cube locally at $3$; $U$, $V$ are noncubes locally at $3$. The asserted field is the fourth cubic line in the original two-dimensional Kummer plane, distinct from $H_2,H_J,H_R$. There is no bound on the original numerator or denominator. The assertion is a necessity on original points and leaves all three displayed possibilities as candidates.

## The global choice of direction

The [level-six integrality theorem for the two mixed lines](2026-12-07-integrality-for-the-two-genuinely-mixed-cubic-lines-in-the-original-six-division-field.md) applies to exactly these fields, without a conductor or local condition at $3$, and gives $J\in\mathbf Z$ for $p>500$. The squareclass of $J-1728$ is $-3$ because the quadratic field of the full $S_3$ action on $E[2]$ is $M$. Hence $J=1728-3v^2$ with $v\in\mathbf Z$ (a denominator in $v$ would have its square dividing $3$). Here $J=0,1728$ are excluded by the non-CM hypothesis. We use rational Kummer classes modulo cubes, whose restriction to $M$ and to its quadratic local completions is injective.

Fix the character $c(z)$ and the actual CM orientation of [R2036, (1) and Part B](../results/R2036-six-original-cm-directions-and-the-triadic-cardano-remainder.md). For the oriented actual lowest rotation cube $\Gamma$ there is one global relation
$$
 [\Gamma]=[(v-24)/(v+24)]^{a}[J]^b,\qquad a,b\in\{1,-1\}.
$$
Indeed the Cardano calculation on the true short model in R2036 Part B identifies the first line with the full $E[2]$ cubic field. Its calculation is a rational identity for $J=1728-3v^2$, independently of the congruence class of $p$. The two lines are independent by hypothesis. Changing $v$ to $-v$ inverts the first class and fixes the second, so make this change once to take $a=b$. As $J=3(24-v)(24+v)$, this gives $[\Gamma]=[3(24-v)^2]^b$.

At the place $3$ the lines of $\Gamma$ and of the actual $E[2]$ cubic are equal. Here is why both inclusions hold for $p\equiv5$ and $11\bmod12$. Over $M_3$ the projective, potentially good inertia group sits in a cyclic rotation group. Its order is at most three: a projective element of order two in the potential automorphism group lifts to an element whose square is $-1$, and cannot act trivially on all two-torsion (otherwise its square would be $1\bmod4$) or as a three-cycle. The local restriction to $G_{M_3}$ acts on two-torsion through $A_3$. At order three both the $p$- and two-torsion actions are faithful, since the degree of $1-\zeta_3$ is $3$. The lowest rotation quotient preserves that order-three group since $3\parallel p+1$. After matching its direction or its inverse, the quotient of the two cubic characters is unramified and anticyclotomic. Such a character is trivial at the ramified quadratic extension $M_3/\mathbf Q_3$, whose nontrivial automorphism fixes the residue Frobenius. This argument also treats the case of trivial inertia. If $3\nmid v$, Cardano's ratio is a $3$-adic unit, whereas $v_3(\Gamma)\equiv b\ne0\bmod3$. Thus $3\mid v$.

We now use $U,V$ in the statement. The classes of $H_J$, $H_2$, and $\Gamma$ are respectively $UV,\ V/U,\ V^{-b}$; the fourth line is $U$ since $\Gamma J^b=U^b$. At any $q\ge5$, $q\ne p$, the integers $U,V$ cannot both be divisible by $q$. If $3\nmid v_qU$, then $v_qJ>0$ is not divisible by $3$. The true potential good reduction inertia contains an element of order three. This follows from $v_qJ=3v_q(c_4)-v_q(\Delta)$ and $12\mid e\,v_q(\Delta)$ over a good-reduction extension. This element maps to a true rotational order three on $E[p]$, preserved by the quotient because $3\parallel p+1$. It belongs to $G_M$ since $M$ is unramified at $q$. This contradicts $\Gamma=V^{-b}$, which is unramified at $q$. Consequently $3\mid v_qU$ at every $q\ge5$ other than $p$.

## The single small direction and its two central signs

We spell out which sign is being consumed. In the notation of R2029, R2032 and R2036, $D=1$ is an allowed representative since $\delta=\chi_{J-1728}|_{G_M}=1$. The quadratic parameter $d$ of the odd packets also equals $1$ for both prime progressions. If $3\nmid v_2J$, its dyadic inertia class in [R2029, first appendix](../results/R2029-varying-cubic-twists-square-denominators-and-uniform-three-slot-exclusion.md) is obtained from $J-1728=-3v^2$ by ignoring an unramified quadratic character, and is trivial. If $3\mid v_2J$, the two admissible actual cubic-root readings are $t_2\equiv0,20\bmod32$, with $d=1,-1$ respectively. The latter would give $v_2(J-1728)=7$: $v_2(t_2-12)=3$, and $t_2=4z$ with $z$ odd gives $v_2(t_2^2+12t_2+144)=4$. This contradicts the even valuation of $-3v^2$.

Write $\lambda=\delta\eta c(m)\xi$ in the same orientation. Put $n=\pm(p+1)/3\equiv1\bmod3$ and define $c(\beta)=\xi^n$. As in [the relative-conductor proof, final section](2026-12-07-the-original-relative-cubic-twist-at-small-prime-to-p-conductor.md), the actual lowest quotient gives $[\Gamma]=[m\beta]$. Its fixed factor $\beta$ is a cube at $3$, has local angle $\xi_2^n=\xi_2$ at $2$, and is unramified away from $2,p$. In the direction $i=b$ the actual class of the mother at $3$ is therefore $Jm^b=U$. At $2$ the tame phase of $\xi_2^n$ in $b_{i,2}$ gives exactly $J\Gamma^b=U$ again. Outside $2,3,p$ the residual radical in this single direction is $1$ by the preceding paragraph. This uses the true products before taking their conductors, including the full unramified Euler factors at all canceled primes. The fixed-direction heat kernel and original positive-sign jet exclusions of R2034, R2036 and R2052 Part V thus apply with fixed radical $1$ in both parities. No bound on the radicals in the other two directions is used. Since $D=d=1$, (1) of R2036 requires
$$
 -w_2(U^4)w_3(-U^4)=-1,\qquad w_2(U^4)w_3(U^4)=-1.       \tag{2}
$$

If $U$ is a cube in $\mathbf Q_3$, $w_3(U^4)=w_3(-U^4)=+1$, contradicting (2). The local equality of lines already proved becomes $\langle V\rangle_3=\langle V/U\rangle_3$. In the $\mathbf F_3$-space of local cube classes, $U\ne1$ then forces $V\ne1$ and $V/U=V^{-1}$, hence $U=V^{-1}$. Thus $J=27UV$ is locally a cube. At most one of $U,V$ has positive $3$-adic valuation since $U+V=16$. It follows that $3\mid v_3U$ and $3\mid v_3V$, including the case of positive valuation divisible by three. Strip this cube from $U$ when taking its unit residue.

Let $i_2\in\{0,1,2\}$ be $v_2U\bmod3$. R2029's Mordell table gives $w_2(U^4)=+1$ precisely when $i_2=1$: the potential exponents at two are $0,4,2$, and the unit part of a fourth power is $1\bmod4$. For the remaining two nontrivial cubic unit classes at $3$, the same table gives
$$
\begin{array}{c|cc|c}
 U_3\pmod{\mathbf Q_3^{\times3}}&w_3(U^4)&w_3(-U^4)&\text{required by (2)}\\ \hline
 [2]&-1&+1&i_2=1\\
 [4]&+1&-1&i_2=0\text{ or }2.
\end{array}                                                       \tag{3}
$$
Here $[2],[4]$ mean unit congruence $\pm2,\pm4\bmod9$ after dividing by the cube valuation. This is a statement about the root of the specified small-conductor packet on the original point.

## The residual prime

First $p\mid UV$. Indeed if $p\nmid J$, then both $U,V$ are $p$-adic units and $[\Gamma]=[V]^{-b}$ is a cube locally because $p\equiv2\bmod3$. But $E$ has a good supersingular quadratic twist at $p$ in this case. To see the good twist, in an integral minimal model $3\mid v_p(\Delta)$ from $v_p J=0$, and $2\mid v_p(\Delta)$ from $v_p(J-1728)=2v_p(v)$. For $p>3$ a potentially good curve with minimal discriminant valuation divisible by $6$ has a good quadratic twist. An ordinary good twist is inconsistent with the original nonsplit normalizer, and good supersingular inertia acts on the projective $p$-torsion through the full group of order $p+1$ (equivalently use R294, (294.4)–(294.5)). Its lowest cubic quotient is ramified, a contradiction. The same argument applies whenever $3\mid v_pJ$, using $v_pJ=3v_p(c_4)-v_p(\Delta)$ and the even valuation of $J-1728$. Here $p$ divides at most one of $U,V$. If $3\mid v_pJ$, then $3\mid v_pV$ and the unit part of $V$ is a cube at $p$, giving exactly the same contradiction. This proves $p\mid J$ and $3\nmid v_pJ$.

From the global valuations of $U$ it now has the shape $U=2^{i_2}p^c x^3$, $c=0,1,2$, $x\in\mathbf Z$, with the sign absorbed into $x$. If $p\mid V$, $c=0$. Its nontrivial unit class at $3$ forces $i_2=1$ or $2$. Conversely $p\mid U$ implies $c\ne0$ by $3\nmid v_pJ$. Both $p\equiv2,5\bmod9$ are noncubes of exact order three as $3$-adic units, so $[p^c]_3\ne1$. If $i_2=1$, (3) would require $[U]_3=[2]$, contrary to this nontrivial $p^c$ factor. If $i_2=2$, (3) would require $[U]_3=[4]$, with the same contradiction. Thus $i_2=0$ and $[p^c]_3=[4]$, giving the asserted $c$. The 3-Kummer fields of $U$ have the stated form, and (1) follows.

This proof uses no tests on a chosen original prime. The three-division graph hypothesis and the restriction $3\parallel p+1$ enter respectively in integrality and in faithfully reading the local order-three inertia.
## The deeper power of three in the rotation order

Under the same hypotheses on the three distinct splitting fields and their plane, suppose instead that $9\mid p+1$. The integrality theorem still applies. The lowest cubic rotation is unramified at every finite prime of $M$ outside $p$: at a Tate pole projective inertia is trivial, and at a place of potential good reduction the cyclic projective inertia has $3$-part at most $3$ even in characteristics $2,3$. Raising to $(p+1)/3$ kills that part. This uses the full order-$p+1$ original rotation at $M$; equivalently its generator can be changed to an inverse without changing the cubic line. The extension is anticyclotomic and cyclic of degree three over $M$. Its Kummer generator can be chosen rational, since conjugation acts both on the cubic character and on $\mu_3$ by inverse; restriction from rational cube classes gives the invariant Kummer classes by degree-two restriction/corestriction. At every $q\ne p$ its rational valuation must be divisible by three: the local ramification indices of $M/\mathbf Q$ are at most two, and a Kummer cube with valuation nonzero modulo three is ramified, also above $3$. Thus its rational generator is $p$ or $p^2$ modulo cubes. It really is nontrivial and $p\equiv-1\bmod9$ is a local cube at $3$, consistently with the required unramified character.

The same sign choice in the Cardano relation now gives $[3(24-v)^2]^b=[p]^{\pm1}$. In particular $3\mid v$, for otherwise the left side has $3$-adic valuation nonzero modulo three. With $V=8-v/3$ this is $[V]^{-b}=[p]^{\pm1}$. Hence
$$
 V=p^c y^3,\qquad U=16-V,\qquad p\mid V,\quad p\nmid U,\quad
 c\in\{1,2\},\quad y\in\mathbf Z.
$$
Here the field $M(\sqrt[3]p)$ is the **original rotation field**. The fourth field need not be unramified away from $p$. Combining the two depth cases, every sufficiently large original prime on a genuinely mixed plane has
$$
 J=27z(16-z),\qquad
 z=Cx^3,\qquad C\in\{2,4,p,p^2\}.
$$
This uniform parametric restriction omits no rational denominators in the original hypotheses. The local coefficient and the identification of the actual fields are more precise in (1).
