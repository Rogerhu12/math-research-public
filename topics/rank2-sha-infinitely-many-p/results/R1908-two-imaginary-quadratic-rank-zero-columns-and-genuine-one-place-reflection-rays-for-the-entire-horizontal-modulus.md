# R1908 — Two imaginary quadratic rank-zero columns and genuine one-place reflection rays for the entire horizontal modulus

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-two-imaginary-quadratic-rank-zero-columns-and-genuine-one-place-reflection-rays-for-the-entire-horizontal-modulus.md)。以下保留全部证明正文。

# Two imaginary quadratic rank-zero columns and genuine one-place reflection rays for the entire horizontal modulus

Let $E/\mathbf Q$ be $y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $N_E=24300=2^2 3^5 5^2$. We construct two fixed negative quadratic characters $\chi_1,\chi_2$ with fields $F_1,F_2$ and use the actual Kato classes of the elliptic curves $E_i=E\otimes\chi_i$. The resulting cups have coefficient $E[b]$ over $\mathbf Q$ itself. They provide a variant of [the two ordinary Euler factors and the reflection construction](../notes/2026-12-11-the-two-ordinary-euler-factors-and-the-single-reflection-norm-ideal-on-the-conjugate-division-axis.md), with an automatic global ray character at each study factor.

There is a fixed positive integer $W$ and a positive-density set of rational primes $q$ such that, on writing $q=Wn-1$, every $p^a\Vert n$ simultaneously has the following properties.

* The primes $q$ are inert in $K,F_1,F_2$. The study primes $p$ are good and nonanomalous for all three elliptic curves. The two integral Kato columns are primitive at $p$.
* In each $F_i$ there is an anti-invariant ray character of exact order $p^a$, ramified only at its unique place above $q$, with primitive inertia there. The local character at a split study place can be unramified and nonzero. The characters for different study factors combine to single-site characters of exact order $n$ in the two fixed fields.
* The two individual cups are locally zero away from $q$. Their local values at $q$ are the two actual unramified Kato readings $s_{1,p}(q),s_{2,p}(q)$ in the same rank-one module, with compatible bases. Multiplying the first cup by $s_{2,p}(q)$ and the second by $s_{1,p}(q)$ gives a locally zero difference, and these differences combine over the original $E[n]$. Primitivity of the global Kato columns does not imply that both readings at any particular $q$ are units.

For any fixed eligible $p$ and any fixed depth, simultaneous unit readings do occur on a positive-density Chebotarev class of reflection primes. The last assertion fixes the study prime before the auxiliary primes vary. It does not impose unit readings at all study factors of the varying integer $n$.

## The negative quadratic characters and the native integral columns

Require the two characters to be odd, unramified and nontrivial at $2,3,5,11$. These local conditions are compatible: for instance a negative prime discriminant can meet them by quadratic reciprocity and Dirichlet's theorem. For a negative fundamental discriminant $D$ prime to $N_E$, the modular quadratic-twist sign formula gives
$$
       w(E\otimes\chi_D)=w(E)\chi_D(-N_E)=-\chi_D(3)=+1 ,
$$
since the original rank-two curve has sign $+1$. Thus the sign needed for the central-value form of [Friedberg–Hoffstein, Theorem B(1)](https://annals.math.princeton.edu/1995/142-2/p04) is compatible with the prescribed finite and infinite local types. The theorem gives infinitely many such twists with nonzero central value. Select them successively outside the finite quadratic character groups already generated, so that $K,F_1,F_2$ are independent quadratic fields. This uses two separate applications of single-twist nonvanishing, with both original elliptic twists fixed thereafter. The rank-zero implication for each follows from the modular Gross–Zagier–Kolyvagin theorem. No rational three-torsion is assumed for either twist.

Write $T_{i,p}=T_pE\otimes\chi_i$. Fix an integral smoothed Kato class $z_{i,p}$ for the weight-two newform of $E_i$ with nonzero real modular-symbol period. More explicitly, in Kato's construction one can use fixed smoothing integers $c,d>1$ congruent to $1$ modulo the conductor and prime to the old set, a fixed modular parametrization and a fixed modular symbol whose plus projection is nonzero. Its period is a nonzero rational multiple of the real Néron period. Outside finitely many $p$ the resulting isogeny lattice agrees with $T_{i,p}$. Kato's integral formula (Theorems 6.6 and 9.7, or the smoothed formula (2.1.5) of Burns–Kurihara–Sano in [*On derivatives of Kato's Euler system for elliptic curves*](https://arxiv.org/abs/1910.07404)) gives, with the Néron differential on $E_i$,
$$
              p\,\exp^* \operatorname{loc}_p z_{i,p}
                    =u_i\,\#E_i(\mathbf F_p),\qquad u_i\in\mathbf Q^\times .  \tag{1}
$$
Here $u_i$ incorporates the fixed nonzero factors $cd(c-1)(d-1)$, the period, the algebraic central value, and the fixed old Euler factors. In particular the omitted good study Euler factor is $1-a_p(E_i)/p+1/p$, including both roots. Taking a fixed common old set only changes $u_i$ by fixed nonzero factors. For large $p$ of good nonanomalous reduction, the elliptic logarithm of $E_i(\mathbf Q_p)\otimes\mathbf Z_p$ is $p\mathbf Z_p$ in this differential. Local Tate duality therefore makes $p\exp^*$ integral on the singular lattice. Equation (1) is a unit there for all such $p$ outside a fixed finite set. This proves integral primitivity in global cohomology for the two actual columns.

## Removing every anomalous study divisor of a horizontal integer

The only possibly anomalous large good study primes for either quadratic twist are in
$$
     \mathcal A=\{p:\ p\text{ splits in }K,\quad |a_p(E)|=1\}.
$$
Indeed the inert traces vanish, and at a split prime the twisted trace is $\chi_i(p)a_p(E)$. The Hasse bound makes $p\mid\#E_i(\mathbf F_p)$ equivalent to trace $1$ for $p>5$. A CM Frobenius in $\mathcal O_K$ of trace $\pm1$ gives $4p=1+3v^2$ for some integer $v$, so $\#\{p\in\mathcal A:p\le X\}\ll\sqrt X$. In particular $\sum_{p\in\mathcal A,\,p>Y}1/p\ll Y^{-1/2}$ by partial summation. The original $E$ is also nonanomalous outside this set. In fact its rational three-torsion precludes trace $1$ at a good split prime.

Choose $W$ divisible by $360$, both character conductors, both class numbers, all exceptional primes in (1), and all the fixed small or bad study primes. Take
$$
                    q\equiv W-1\bmod W^2,\qquad n=(q+1)/W.
$$
Thus $n\equiv1\bmod W$ and $q$ induces complex conjugation on every quadratic field in question. Impose $q\not\equiv-1\bmod p$ for all $p\in\mathcal A$ outside $W$. For $p\le Y$ these finite exclusions have relative density $\prod_{p\le Y,\,p\in\mathcal A,\,p\nmid W}(1-1/(p-1))$ in the fixed progression. The product has positive limit. For $Y<p\le\sqrt X$ the Brun–Titchmarsh inequality bounds the number of lost primes $q\le X$ by $O((X/\log X)\sum_{p>Y,\,p\in\mathcal A}1/p)$. For $\sqrt X<p\le X+1$ counting integer multiples in $q+1$ instead gives $O(X^{3/4}+\sqrt X)$. First let $X$ grow for each fixed $Y$ and then let $Y$ grow. The resulting set of $q$ has positive natural density among rational primes. This exclusion applies to every study divisor of the same $n$, with no squarefreeness requirement. The set of study primes so occurring is unbounded, since integers supported on any fixed finite set have at most a fixed power of $\log X$ elements up to $X$.

## One actual ramification place and the local cup

In $F_i$ the place $w_i\mid q$ is unique, with residue field $\mathbf F_{q^2}$. The exact ray sequence for modulus $w_i$ has finite ordinary-unit group at the left and fixed ideal class group at the right. Their orders are prime to every $p\mid n$. Hence for $b=p^a\Vert n$ there is, up to a unit, a unique order-$b$ additive ray character on $G_{F_i}$ primitive on inertia at $w_i$. The $p$-primary residue group comes entirely from the norm-one group because $p\nmid q-1$. Conjugation acts by inversion on its quotient of order $b$. By restriction and corestriction for the quadratic extension, this character is the restriction of
$$
                            \eta_{i,q,b}\in H^1(\mathbf Q,R_b(\chi_i)),
                    \qquad R_b=\mathbf Z/b .
$$
Choose a basis of the quadratic sign line. The same tame inertia generator at $q$ can be used in both fields, since the two local extensions are unramified quadratic. Normalize both readings there to one. Their Chinese remainders give the corresponding characters of exact order $n$ separately in the two fixed fields. This existence has no condition involving the reduction of a nontorsion unit, since an imaginary quadratic field has none.

Reduce $z_{i,p}$ modulo $b$ and take its cup with $\eta_{i,q,b}$. The quadratic characters cancel and its value lies in $H^2(G_{\mathbf Q,S\cup\{q\}},E[b])$, where $S$ contains the old bad and smoothing places, $p$ and infinity. The classes can also be regarded in the group with all primes of $n$ included. At any additional good prime distinct from $p,q$ both factors are unramified, hence their local cup vanishes. At any fixed old finite place $v\ne p$ the dual local invariant group $E[b](\mathbf Q_v)$ vanishes for all sufficiently large $p$, since the prime-to-$v$ torsion of the fixed local elliptic curve is finite. The same conclusion at $p$ follows from good nonanomalous reduction of the original curve and the torsion-free formal logarithm. Thus the target local $H^2$ vanishes at these places, including split places of $F_i$ where $\eta_{i,q,b}$ need only be unramified. The infinite place gives zero since $b$ is odd.

At $q$, write $g=\operatorname{Fr}_q$. Its characteristic polynomial on $E[b]$ is $Z^2+q$, so $g^2=1$ and its two eigenspaces $T^+,T^-$ are free real rank-one $R_b$-modules (trace zero and $2$ invertible). The twist $E[b]\otimes\chi_i$ has Frobenius $-g$. The finite part of the localization of $z_{i,p}$ is its unramified Frobenius value modulo $(-g-1)$, hence it lies on the line $T^-$. On the target, the residue is the class in $E[b](-1)/(g-1)$, where the Tate factor multiplies the untwisted Frobenius by $q^{-1}=-1$ modulo $b$. This is the same $T^-$ line. The finite–tame cup with the normalized character identifies these two lines, with a common sign under the common reciprocity convention. Write this scalar as $s_{i,p}(q)$. No complex conjugation of the unit in only one of the two rows is involved.

It follows that the two cups, after multiplication by $s_{2,p}(q)$ and $s_{1,p}(q)$ respectively, have the identical local value $s_{1,p}(q)s_{2,p}(q)$. Their difference is locally zero everywhere. Take the direct sum over $p^a\Vert n$ via $E[n]=\bigoplus_{p^a\Vert n}E[p^a]$ to obtain the asserted usual-coefficient class. In particular the order of the common local term is exactly $\prod_{p^a\Vert n}p^{a-\min(a,v_p(s_{1,p})+v_p(s_{2,p}))}$, with the exponent zero if either reading is zero modulo $p^a$. A missing one-place ray plays no role in this formula.

## Nonvacuity of the two unit readings at a fixed study prime

Fix one of the eligible $p$, and write $L=KF_1F_2$. The restriction from $\mathbf Q$ to $L$ of each residual Kato class is nonzero by prime-to-$p$ descent. Over $L(E[p])$ the first-order evaluation of each is still nonzero. The full Cartan over $L$ comes from inertia at the good study prime (both inertia groups in the split case), since $L/K$ is unramified there. A scalar $2$ kills the degree-one group cohomology of this Cartan on $E[p]$ by the central-element argument. Each evaluation image equals all of $E[p]$: at an inert prime the Cartan acts irreducibly, while at a split prime complex conjugation exchanges the two axes and the Cartan separates them. The same residual image persists over $L(E[b])$ because $L(E[b])/L$ is abelian, while the scalar $2$ has no trivial quotient on the translations. The two joint readings can be independently prescribed there. Indeed the two quadratic characters restrict differently to $\operatorname{Gal}(L/K)$, whose lifts can act trivially on the division coordinates by the full inertia image of the Cartan over $L$. The two distinct sign projectors separate the columns, and the single-column surjections give the joint surjection.

Start at complex conjugation on $L$ and the division coordinates. Multiply it by a translation on the two residual columns. On squaring, the change on each twisted column is $v+(-c)v$, which surjects onto the original minus line. Thus both readings may be made nonzero; the square reads twice the unramified Frobenius coordinate on that line. The chosen translation may be taken to fix the $b$-division data, so $q\equiv-1\bmod b$ on the resulting nonempty Chebotarev class. The class consists of reflection primes in all three quadratic fields and supplies unit readings at all lifts of the residual coordinate. This argument fixes $p$ and $b$. The positive-density horizontal exclusion above, in contrast, handles every factor of $q+1$ but only establishes the existence of the single-place rays and the global crossed cups at those factors. Neither assertion bounds the usual primary Tate–Shafarevich groups of $E$.