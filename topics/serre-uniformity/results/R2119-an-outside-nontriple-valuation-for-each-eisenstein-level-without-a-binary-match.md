# An outside nontriple valuation for each Eisenstein level without a binary match

**Proved.** Let $E/\mathbf Q$ be non-CM with two-division sign field $M=\mathbf Q(\sqrt{-3})$, not necessarily with a prescribed two-division cubic extension. Let $p>37$ be an actual exceptional prime whose Cartan quotient is $M$. Then
$$
       \exists\,l\nmid6p\quad 3\nmid v_l(j(E)).                         \tag{1}
$$
This includes either exponent of the coefficient prime in the rational cube class, arbitrary exponents at two and three, and the rational cube itself is impossible. There is no torsion-comparison hypothesis in (1).

More generally suppose $P>1$ is any product of actual powers with this quotient and there exists a single rational Mordell curve $A_c:Y^2=X^3+c$ with $E[P]\simeq A_c[P]$, without any pairing restriction. Then an $l$ in (1) exists outside $6P$. With $J=j(E)$ put
$$
 J=1728(1-y^2),\quad y=M_0/(24N),\quad (M_0,N)=1,\quad N>0,\qquad
 S=\prod_{3\nmid v_lJ}l.
$$
The same explicit bounds
$$
 P^2\le\frac{128}{9\pi}\sqrt{|\operatorname{disc}\mathbf Q(\sqrt[3]J)|}<24S
 \quad(v_3y\le0),\qquad
 P^2\le24\big(\tfrac32+(S^{2/3}+S^{1/3})/\sqrt3\big)^2\quad(v_3y>0)       \tag{2}
$$
hold. We do **not** suppose $E[2]\simeq A_c[2]$. In particular neither the orientations of the two-division roots nor an equation for $[c]$ in terms of $y$ will be used.

## From the odd mark to the dyadic disk

The sign identity $[J-1728]=[-3]$ gives the displayed parametrization. By [R2005](R2005-cubic-j-and-minus-three-two-division-field-full-exclusion.md), $J$ cannot be a cube. A pole at two or three is impossible by the actual Tate congruence $q\equiv\pm1\bmod p$; this also gives $(N,6)=1$, since a factor three in $N$ gives $v_3J=1-2v_3N<0$. At primes of $P$ the original curve is potentially good by [R15](R15-ramification-splitting-and-cube-numerator.md). All those primes are inert in $M$.

Twist both curves by $c$, obtaining $E'$ and $A'=A_{c^4}$. The prescribed odd modules still match. At two the target has the model
$$
             Y^2+Y=X^3,\qquad
             y_A=c^2(1+2Y),\quad x_A=(4c^4)^{1/3}X .
$$
It has good reduction or exact tame defect three: dyadic units are cubes, and if the cube root requires ramification the discriminant valuation $4+8v_2c$ is nonzero modulo three. Potentially good inertia on both curves embeds on the same marked $p$-torsion since the principal congruence kernel is torsion free. Hence the two orders agree. In the good case the displayed good model over $\mathbf F_2$ has trace zero, and the original good twist has trace zero by the odd mark and Hasse. Thus Frobenius on $E'[3]$ has both eigenlines. In defect three the nontrivial unipotent inertia on $E'[3]$ has a unique stable line, preserved by the decomposition group. Faithfulness follows from torsion-freeness of $1+3M_2(\mathbf Z_3)$.

Consequently $E$ has a rational three-line locally at two. The [dyadic three-isogeny calculation](R2119-a-dyadic-three-isogeny-fixes-the-numerator-disk-and-the-signed-side-of-the-original-eisenstein-comparison.md), equation (5), now gives
$$
                 J=27(u^2-9)(1-u^2)^3/u^2
$$
for a dyadic unit $u$: the square class of $J-1728$ gives the substitution and integrality excludes $v_2u\ne0$. The two even factors $u^2-9,u^2-1$ have valuations at least three and one has valuation at least four. Thus $v_2J\ge13$. Nothing about the two-division representation except its sign was used.

## The traces at every negative ideal

The [actual three-line character theorem](R2119-the-actual-three-line-character-excludes-all-coefficient-supported-noncube-classes.md) now gives exactly the same nontrivial quadratic character over $F=\mathbf Q(t)$, $t^3=1-y^2$, cut out by $\sqrt{1-t}$. Its proof through the local conductors uses just the original four three-lines, the sign identity, $(N,6)=1$ and $v_2J\ge13$. In particular a negative prime $\mathfrak q$ outside the conductor lies over $q\ge5$ with $v_qJ=0$, and the same ordinary or ray class group is used according as $v_3y\le0$ or $v_3y>0$.

We replace the earlier good-model proof involving a marked discriminant ratio. At any such $q$, the target $A'$ has inertia order dividing three: adjoining a cube root to scale $X,Y$ suffices, since its constant coefficient is a square and $q\ge5$. The source $E'$ has integral invariant and $3\mid v_q\Delta_{E'}$ by $v_qJ=0$. Hence its possible defect is $1,2,4$. If $q\nmid P$, both orders are seen faithfully by any marked prime, so both are one. The good target has a rational point $(0,c^2)$ of order three and a unit-square constant coefficient on a good short model: $3\mid v_qc$ in this case, and the sixth-power scaling retains squareness.

If $q\mid P$, the original sign implies $2\mid v_q\Delta_{E'}$, since $q\ge5$ is unramified in $M$. The source defect is now one or two and a local quadratic twist has good reduction. It is supersingular: ordinary inertia at this coefficient would have projective order $q-1$ incompatible with the nonsplit normalizer. Thus its trace is zero over $\mathbf F_q$ and its three-torsion Frobenius polynomial $X^2+q$ splits with two distinct roots modulo three since $q\equiv-1\bmod3$. This contradicts negativity: Frobenius to the residue degree of $\mathfrak q$ interchanges both blocks in the selected partition, so Frobenius itself cannot fix a line. The three-lines are unchanged by the twist and their action is unramified by good reduction after twisting. This excludes $q\mid P$.

For the remaining $q$, the same no-line assertion makes the two integer traces distinct modulo three. They agree modulo $P$, so $P\le4\sqrt q$. At an inert prime the target trace is zero. At a split prime the source trace is divisible by three and the target has one of the three unit-square sextic classes, as in the [certified ordinary and ray computation](R2119-a-nontriple-valuation-away-from-six-and-all-matched-eisenstein-levels.md). Hence **all** the local inputs of that computation survive. In particular the target coefficient need not be prescribed globally for those tests.

The ordinary Minkowski argument and the two complementary integral elements in (5)–(6) of the actual three-line character theorem give (2) unchanged. The single-coefficient calculation there uses the same inequality for a negative ideal, so it excludes the two coefficient-only cube classes as well. Thus its entire support reduction applies. For $S\mid6\operatorname{rad}(P)$ the finite ordinary and ray cases are precisely a subset of the cases in the certified computation (run 48519186018, job 149057123104, script and hash in the linked proof). All were excluded. This proves the product assertion.

Finally for an individual original $p$ in (1), the sign identity forces even valuation at every $q\ge5$ with $v_q(J-1728)>0$. Thus $V=1$ in [the three fixed Frobenius traces theorem, part 1](R2119-three-fixed-frobenius-traces-with-arbitrary-eisenstein-cubic-support.md). That result supplies the required rational sextic twist at the full individual depth, with no two-level comparison. A sextic twist of $Y^2+Y=X^3$ has a rational short Mordell equation. Taking $P$ to be this prime power proves (1). Separately obtained twists at different coefficient primes have not been identified with one another.
