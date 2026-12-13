# R2834 — Exact specialization degrees for every Galois subgroup in one elliptic family of minimal zero-cycles

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-exact-specialization-degrees-for-every-galois-subgroup-in-one-elliptic-family-of-minimal-zero-cycles.md)。以下保留全部证明正文。

# Exact specialization degrees for every Galois subgroup in one elliptic family of minimal zero-cycles

Let $k$ be a number field, $X/k$ a smooth projective curve of genus one, and $L$ a $k$-line bundle of degree $n\ge5$. Fix a positive-rank elliptic curve $B/k$. There is a family of divisors $Z_b\in|L|$ parametrized by $b\in B$ with the following property. Its generically étale degree-$n$ incidence cover has geometric and arithmetic group $S_n$. For **every** $H\le S_n$, simultaneously, let $Y_H$ be the smooth resolvent curve obtained from the Galois closure by taking $H$-invariants, and $N_H=[S_n:H]$. Then
$$
 \operatorname{gon}_{\bar k}(Y_H)=2N_H,\qquad
 \min\{s:\#\{y\in Y_H(\bar k):[k(y):k]\le s\}=\infty\}=N_H.       \tag{1}
$$
Thus, apart from finitely many geometric parameters, the specialized action on a reduced divisor cannot lie in a conjugate of $H$ over **any** parameter field $l$ with $[l:k]<N_H$. Conversely there are infinitely many $b\in B(k)$ for which the exact subgroup $H$ is attained after an extension of degree precisely $N_H$. The same set of rational parameters works for every subgroup.

For an original class $\xi\in\Sha(E/k)$ of period $n$, the required line bundle exists and all its rational effective divisors have minimal degree. For $n=p\ge5$ prime, the minimum degree allowing irreducible **solvable** specialization for infinitely many parameters of this family is exactly
$$
                                  (p-2)! .                           \tag{2}
$$
The parameter field can vary from one divisor to the next. We also give a bound for a genuine degree-$n$ pencil on $X$, and determine exactly how elliptic families of minimal zero-cycles can move between different linear systems when $E[p]$ is irreducible.

## A family with full monodromy after every étale base change

Choose a line bundle $M$ of degree $d\ge2n!$ on $B$. A general $k$-section of $L\boxtimes M$ defines a smooth divisor $Z\subset X\times B$ which is finite of degree $n$ over $B$, with distinct simple branch points. Here general means a nonempty Zariski open of the space of sections. Smoothness is Bertini for this very ample bundle. For each $b$, evaluation on $X\times b$ is onto $H^0(X,L)$ geometrically. Vanishing on the whole fiber imposes $n$ conditions. A triple zero at a specified $x$ imposes three, and double zeros at two specified distinct points impose four. The evaluation at each of these schemes of length at most four is onto since $n\ge5$ on a genus-one curve. Varying $b$ and the indicated points still leaves a proper exceptional subset in each case. A finite nonconstant morphism between the resulting smooth curves is flat, and these conditions give simple branching. One may prescribe any finite set of reduced fiber divisors in $|L|(k)$ at distinct rational parameters, increasing $d$ if needed. Indeed interpolate their defining sections first, then use sections vanishing at the prescribed parameters. Away from them the same evaluation and Bertini arguments apply once $M$ minus the prescribed parameters is very ample. At a prescribed reduced fiber the vertical derivative at every zero already gives smoothness and étaleness.

After any connected finite étale geometric base change $B'\to B$, the divisor is still connected. In fact $H^0(\mathcal O(-Z'))=H^1(\mathcal O(-Z'))=0$ on $X_{\bar k}\times B'$ by Künneth, because both inverse factors have negative degree. The restriction sequence gives $H^0(\mathcal O_{Z'})=\bar k$; étaleness of the base change preserves smoothness. The transpositions furnished by the branch points, together with their conjugates, generate a normal subgroup of the geometric monodromy. Its orbits would give an étale intermediate covering of $B$ since every inertia generator acts trivially on this orbit set. A nontrivial such intermediate covering would disconnect the pullback after passage to its étale Galois closure. It follows that the transposition subgroup is transitive. A connected graph of transpositions generates $S_n$. In particular the Galois closure is regular over $k$.

Adjunction on $X\times B$ gives $2g(Z)-2=2nd$. Riemann–Hurwitz over $B$ therefore gives exactly $2nd$ branch points.

## Gonality by counting transpositions

Let $U\le S_n$ and $a_U$ be the number of transpositions it contains. Set
$$
 f_U=\frac{a_U}{\binom n2},\qquad N_U=[S_n:U].
$$
The fixed-point proportion of any transposition acting on $S_n/U$ is $f_U$ by counting conjugates. Hence
$$
                g(Y_U)=1+N_U\,\frac{nd}{2}(1-f_U).                 \tag{3}
$$
If $U$ is proper, the graph of its transpositions is disconnected: the edges of a connected graph generate $S_n$. Thus $a_U\le\binom{n-1}2$ and $\frac{nd}{2}(1-f_U)\ge d$.

Take a nonconstant geometric function $w$ on $Y_H$. The field generated by $w$ and $\bar k(B)$ is $\bar k(Y_U)$ for some $H\subseteq U\subseteq S_n$. If $U=S_n$, the function comes from $B$ and has degree at least $2N_H$, attained by the pullback of a degree-two elliptic function. If $U$ is proper, write $s$ for the degree of $w$ on $Y_U$. Its map to $\mathbf P^1$ and the degree-$N_U$ map to $B$ generate the function field, so the Castelnuovo–Severi inequality gives
$$
             g(Y_U)\le N_U+(N_U-1)(s-1)=1+(N_U-1)s.
$$
Together with (3) this gives $s>d$. Since $d\ge2n!\ge2N_H$, every such function has degree larger than $2N_H$ even before pulling back to $Y_H$. This proves the first equality of (1). In fact every minimum-degree geometric function on $Y_H$ factors through $B$.

Frey's theorem, using Faltings, says that infinitely many points of degree at most $s$ on a curve over a number field imply geometric gonality at most $2s$ (one may first extend the base field to obtain a rational point if required). This gives the lower half of the second equality in (1). Above every rational point of the positive-rank curve $B$ there is a point of degree at most $N_H$. These give infinitely many distinct points and all but finitely many of them have degree precisely $N_H$. [G. Frey, *Curves with infinitely many points of fixed degree*, Proposition 2](https://doi.org/10.1007/BF02758637)

Over an unbranched parameter, a point of $Y_H$ over $l$ is exactly a coset fixed by the specialized action of $G_l$. Its existence makes that action conjugate into $H$. Formula (1) proves the asserted finiteness even if $l$ properly contains the field of definition of the parameter. For all but finitely many $b\in B(k)$ the specialized group is $S_n$, by applying (1) to the finitely many proper subgroups. In its splitting field the fixed field of $H$ has degree $N_H$ and gives exact group $H$. This proves attainment. For prime $p$, any solvable transitive group of degree $p$ lies in $\operatorname{AGL}_1(\mathbf F_p)$: its minimal normal elementary abelian subgroup acts regularly, since a nontrivial normal subgroup is transitive, and the centralizer of an abelian regular group equals itself. This regular subgroup has order $p$ and its normalizer is the affine group. Conversely the affine group itself is transitive and solvable, and its index is $(p-2)!$. This proves (2). The bound $d\ge2n!$ is convenient for all subgroups. To obtain (1) just for transitive $H$ when $n=p$, it suffices to take $pd/2\ge2N_H$ and $d\ge3$. Every proper overgroup of this $H$ is primitive, and so contains no transposition.

## A genuine pencil with a growing exceptional-degree bound

For a locally soluble $X$ of period $n=p^m\ge5$, take a general pencil in a $k$-line bundle of degree $n$. Such bundles exist by the Brauer injection over $k$ and Riemann–Roch; see [R2317](R2317-the-integral-relative-zero-cycle-of-a-sha-torsor-its-norm-kernel-and-universal-incidence.md). The pencil is basepoint-free and gives a degree-$n$ map $X\to\mathbf P^1$ with $2n$ distinct simple branch points. This follows by the same interpolation in a general section of $L\boxtimes\mathcal O(1)$, which is the graph of the pencil since two general sections have no common zero. Geometric monodromy is $S_n$ since the base has no nontrivial connected geometric étale covers.

For this pencil the genus calculation on the resolvent becomes
$$
            g(Y_U)=1+N_U\left(\frac n2(1-f_U)-1\right).             \tag{4}
$$
If $w$ and the pencil coordinate generate $\bar k(Y_U)$ and $U$ is proper, then $g(Y_U)\le(s-1)(N_U-1)$ gives $s>\frac n2(1-f_U)$. A function coming from the parameter line has degree at least $N_H$ on $Y_H$. If $H$ does not contain $A_n$, then $N_H\ge n$: otherwise the action of $A_n$ on fewer than $n$ letters is nontrivial and faithful by simplicity, which is impossible by orders.

For transitive $H$ all overgroups $U$ are transitive. If $U$ is proper, its transposition graph has equal component sizes $k_0\mid n$, with $k_0\le n/p$. Hence $f_U=(k_0-1)/(n-1)$: the edge transpositions inside a component generate every transposition on it. For every transitive $H$ not containing $A_n$ this gives
$$
                  \operatorname{gon}(Y_H)>
                   \frac{n^2(1-1/p)}{2(n-1)}.                       \tag{5}
$$
For $n=p$ the right side is $p/2$. Thus a fixed general degree-$p$ pencil on an original torsor has only finitely many geometric parameters of degree $s\le p/4$ with group smaller than $A_p$. Each reduced such fiber is irreducible over its parameter field: its constituent degrees times $s$ must be multiples of the period $p$.

For composite $n$ this last period constraint also controls intransitive specializations. At a parameter of degree $s$, put $t=n/\gcd(n,s)$. Every orbit of the specialized group $H$ has size divisible by $t$. The same holds for any overgroup $U$. If $U$ is intransitive then $t\le n/2$, and
$$
             a_U\le\binom{n-t}2+\binom t2,\qquad
             \frac n2(1-f_U)\ge \frac{t(n-t)}{n-1}.                 \tag{6}
$$
For the first bound maximize the sum of the binomial coefficients of the orbit sizes; merging orbits and moving size to the larger one increases the sum. It follows from (4)–(6) and Frey's theorem that, apart from finitely many parameters, **all** fibers of degree-$s$ parameters have group containing $A_n$ whenever $2s$ is at most the right side of (5) and at most the right side of (6); omit (6) when $\gcd(n,s)=1$. In particular this holds simultaneously for every $s\le\sqrt{n/2}-1$ once $n$ is sufficiently large. Indeed $t\ge n/s$, and when (6) is relevant its right side is at least $n^2(1-1/s)/(s(n-1))$. For $s\ge2$ and $n\ge2(s+1)^2$ this is greater than $2s$; the bound from (5) also exceeds $2s$ for all sufficiently large $n$. These statements apply across all extensions of the indicated degrees. For a fixed rational parameter field $k$ the sign subcover in the genuine pencil has genus $n-1$, so Faltings also rules out all but finitely many specializations contained in $A_n$.

For a period-$p$ torsor, with $p$ sufficiently large, even an *arbitrary* degree-$p$ pencil has only finitely many $k$-rational parameters with group smaller than $A_p$. Indeed prime degree ensures geometric indecomposability. At genus one and prime degree, the other three alternatives in [D. Neftin and M. Zieve, *Monodromy groups of indecomposable coverings of bounded genus*, Theorem 1.1](https://arxiv.org/abs/2403.17167) are excluded by genus zero or square degree. Thus the geometric, hence also the arithmetic, group contains $A_p$. Over the fixed number field apply [T. Monderer and D. Neftin, *Symmetric Galois groups under specialization*, Theorem 1.1 and its number-field extension](https://doi.org/10.1007/s11856-022-2302-x). All possible infinitely recurring proper alternatives below $A_p$ are intransitive in the natural action, excluded by the period. The arguments (3)–(6) use simple branching and yield bounds on degrees over a union of fields.

Already for $p>85$ there is an elementary exclusion of solvable *geometric* monodromy in any such genus-one pencil. In a transitive affine group of prime degree, a nonidentity translation has index $p-1$. Any other nonidentity element of order $e$ has index $(p-1)(1-1/e)$. Counting translations as $e=\infty$, Riemann–Hurwitz gives $\sum_i(1-1/e_i)-2=2/(p-1)$. A positive value on the left is at least $1/42$: at least five terms give $1/2$ or more, four give at least $1/6$ when positive, and for three the maximum reciprocal sum below one is $1/2+1/3+1/7$. This contradicts $p>85$. The selected Weil pencils in [R2370](R2370-small-weil-fibers-for-every-usual-class-and-the-minimum-degree-needed-to-put-several-of-their-points-in-a-solvable-extension.md) have different prescribed branch cycles.

## Changing the line bundle in an elliptic family

Suppose $\xi=[X]\in\Sha(E/k)$ has exact period $n=p^m$ and $E[p]$ has no $G_k$-stable line. Let $q:\operatorname{Sym}^n X\to\operatorname{Pic}^n X$ be Abel's map. For any elliptic curve $B/k$ and any morphism $a:B\to\operatorname{Sym}^n X$, set $Q_0=q(a(0))$. It is represented by an actual degree-$n$ line bundle $L_0$. There is a homomorphism $v:B\to E$ and a morphism $a_0:B\to |L_0|$ such that
$$
                         a(b)=\tau_{v(b)}a_0(b).                    \tag{7}
$$
Here $\tau$ is translation on $X$ and on effective divisors. In particular the field of each point of each reduced divisor and its splitting field over $k(b)$ are unchanged by passing to $a_0$. All $k$-rational parameter line bundles lie in the single coset $Q_0+nE(k)$. If $q a$ is nonconstant its degree is divisible by $n^2$, and $n^2$ is attained. A single prescribed nonconstant homomorphism $u:B\to E$ can therefore serve as the Abel derivative of such families for only finitely many distinct study primes.

To prove this, identify $\operatorname{Pic}^n X=E$ using $Q_0$. Then $qa=u$ is a homomorphism by rigidity. The Severi–Brauer fibration $q$ has edge class $\pm\xi$, via the principal polarization of $E$, by [R2317](R2317-the-integral-relative-zero-cycle-of-a-sha-torsor-its-norm-kernel-and-universal-incidence.md). The section supplied by $a$ splits its pullback along $u$. Functoriality on geometric Picard groups gives $u^\vee_*\xi=0$ in $H^1(k,B)$; the degree-zero Picard group injects on $H^1$ for a pointed curve. If $u$ is zero take $v=0$. Otherwise the $p$-primary part of $\ker u^\vee$ is exactly $E[p^j]$ for some $j$. Indeed a nonzero stable $p$-group has nonzero $p$-torsion and irreducibility forces it to contain $E[p]$. Apply $[p]$ and iterate on the smaller order, taking preimages at each step. Consequently $u^\vee$ factors through $[p^j]$ followed by a prime-to-$p$ isogeny. The latter is injective on the $p$-primary Weil–Châtelet group by its dual, so $j\ge m$. Dualizing the factorization gives $u=[n]v$. Translation by $-v(b)$ leaves a divisor of the constant class $L_0$ since translating a degree-$n$ divisor adds $n v(b)$ to its Abel image. This proves (7). Conversely after pullback by $[n]:E\to E$ the Abel fibration becomes $E\times |L_0|$ via exactly this translation, proving attainment and giving the constant-divisor example.

The same argument applies over a field extension preserving the period and residual irreducibility. For the non-CM curve $E_*$ in R2733, at every sufficiently large $p$ these two hypotheses hold over any extension of degree $e$ with $p\nmid e$ and $p+1\nmid e$: restriction–corestriction preserves the period, and the field of definition of any line in $E[p]$ has degree $p+1$. The conclusions describe the geometric cost and availability of minimal splitting fields for a given usual class. They allow isolated small-solvable specializations and do not bound how many different $p$ support such classes.
