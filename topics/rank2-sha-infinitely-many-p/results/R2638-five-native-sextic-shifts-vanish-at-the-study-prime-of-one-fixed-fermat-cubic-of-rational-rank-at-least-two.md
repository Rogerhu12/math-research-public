# R2638 — Five native sextic shifts vanish at the study prime of one fixed Fermat cubic of rational rank at least two

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-five-native-sextic-shifts-vanish-at-the-study-prime-of-one-fixed-fermat-cubic-of-rational-rank-at-least-two.md)。以下保留全部证明正文。

# Five native sextic shifts vanish at the study prime of one fixed Fermat cubic of rational rank at least two

There exist a positive cube-free integer $n$, two independent rational points of $C_n:x^3+y^3=n$, and a set $\mathcal S$ of split rational primes of positive upper natural density such that, writing $K=\mathbf Q(\sqrt{-3})$,
$$
 \operatorname{Sel}_3(C_{np^a}^{(p^b)}/\mathbf Q)=0,\qquad
 \operatorname{Sel}_{p^\infty}(C_{np^a}^{(p^b)}/K)=0
 \quad(p\in\mathcal S,\ 0\le a\le2,\ 0\le b\le1,\ (a,b)\ne(0,0)).
                                                                    \tag{1}
$$
Here the superscript denotes quadratic twisting. All five curves have analytic rank zero. In particular, after omitting finitely many $p$,
$$
 \begin{split}
   C_n(K)&=C_n(K(\sqrt[6]p)),\\
   \operatorname{Sel}_{p^\infty}(C_n/K)&\xrightarrow{\ \sim\ }
           \operatorname{Sel}_{p^\infty}(C_n/K(\sqrt[6]p)),\\
   \Sha(C_n/K)[p^\infty]&\xrightarrow{\ \sim\ }\Sha(C_n/K(\sqrt[6]p))[p^\infty].
 \end{split}                                                        \tag{2}
$$
The ten nontrivial translates in the two CM slots of the curve's own division tower have zero $p$-class group and one-sided $p$-ray group components through the wild layers, in the sense of R2634. The remaining unshifted usual $\Sha$ is exactly the one appearing on both sides of (2).

[R2634](R2634-a-fixed-cubic-twist-with-two-dimensional-three-selmer-has-all-five-native-sextic-shifts-zero-at-infinitely-many-primes.md) obtained (1) for one $65D$ with two-dimensional full $3$-Selmer but without a rank lower bound. The present construction realizes two independent rational points *on the curve having all five vanishings*. The specialization used to do so changes the fixed cubic twist once more. We do not assert that the integer $65D$ selected in R2634 already has rank two.

## A rational family with two points and split prime divisors

Use the birational model $E_n:y^2=x^3-432n^2$. For a rational solution $(u,v)$ of $u^3+v^3=n$ its corresponding affine point has coordinates
$$
              \left(\frac{12n}{u+v},\frac{36n(u-v)}{u+v}\right).
$$
On $E_{65}$ the independent points $P=(129,567)$ and $Q=(156,1404)$ give sums and differences
$$
 (s,x_0)=(260/43,63/43),\qquad (t,y_0)=(5,3).
$$
These are the two rational generators used in [R2630](R2630-quadratic-and-cubic-study-prime-shifts-vanish-together-for-the-rank-two-fermat-curve-of-parameter-sixty-five.md). See also [Everest–Ingram–Stevens, Table 2](https://doi.org/10.1112/S1461157000000024).

Vary the differences $(x,y)$ keeping the sums fixed. The conic and its common value are
$$
        3s x^2-3t y^2=t^3-s^3,\qquad
        N=(s^3+3s x^2)/4=(t^3+3t y^2)/4.                            \tag{3}
$$
The line of slope $w$ through $(x_0,y_0)$ gives the parametrization
$$
 x=x_0+\frac{2(t y_0w-sx_0)}{s-tw^2},\qquad y=y_0+w(x-x_0).
$$
At $w_0=sx_0/(ty_0)=1092/1849$ these specialize to $(x_0,y_0)$. Put $d=s/t=52/43$ and $c=w_0^2-d\ne0$. To prescribe the splitting of primes dividing the denominator, consider the smooth projective quadric
$$
                  m^2-d b^2=c(X^2+3Y^2),\qquad
                  O=(w_0:1:1:0).                                      \tag{4}
$$
Intersect it with a rational plane through $O$. Choose the plane nontangent to the quadric, avoiding the two geometric points at $m=b=0$ and the two at $X=Y=0$, and containing none of the four geometric lines given by $m=\pm\sqrt d\,b$, $X=\pm\sqrt{-3}\,Y$. These exclusions are proper closed conditions in the space of planes through $O$. Indeed $O$ is off the four lines, and the tangent planes through $O$ form a proper subset of that space (equivalently use polarity for the nonsingular quadric). Thus the section is a smooth rational conic $\Gamma$ with marked point $O$.

Parametrize $\Gamma$ by binary quadratics $m,b,X,Y$ over $\mathbf Q$, with affine parameter $T=0$ at $O$. Select the point at infinity away from all four lines. Then
$$
      V=s b^2-tm^2=-tc(X^2+3Y^2),\qquad
      U=x_0V+2(ty_0mb-sx_0b^2),\qquad x=U/V.                       \tag{5}
$$
The quartic $V$ has four distinct finite roots. Each is the unique intersection of the plane with one of the four lines, hence all belong to the fixed biquadratic field $L=K(\sqrt d)$. Distinctness follows from avoidance of the four crossings. At any such root $b\ne0$ and $m/b=\pm\sqrt d\ne w_0$, so $U$ and $V$ have no common root. Likewise $X$ and $Y$ have no common root. The rational polynomial
$$
           F(T)=\tfrac{s}{4}\,V(s^2V^2+3U^2)=N(T)V(T)^3               \tag{6}
$$
has a simple zero at each root of $V$. It has $F(0)=65V(0)^3\ne0$. At all rational parameters under consideration $N(T)>0$.

Choose a finite exceptional set $B$ of rational primes including $2,3,5,13$ and the primes of the coefficients, leading coefficients, discriminant of $V$, common-root resultants just used, and nonzero constants of (4)–(6), as necessary to preserve these assertions after reduction. Enlarge $B$ by the primes in $F(0)$ and by all primes $\le2\deg F+3$. At an integral parameter $T$, every $\nu\notin B$ dividing $F(T)$ splits in $K$. At a divisor of $V$, the identity $X^2+3Y^2=0\bmod\nu$ with coprime $X,Y$ proves this. For a divisor of the second factor the same follows from $(sV)^2+3U^2=0\bmod\nu$. This controls all numerator and denominator contributions to the cubic twist class via the identity (6).

We also fix a rational prime $h\notin B$ of good reduction where the reductions of $P,Q$ have independent images in $E_{65}(\mathbf F_h)/2$. R2630 proves that the simultaneous halving extension over the split two-division field has translation kernel $E_{65}[2]^2$. Choosing a Frobenius in that kernel with its two entries an ordered basis gives infinitely many such $h$ by Chebotarev and the unramified finite-field Kummer map. Enlarge $B$ to include $h$. Impose $T$ sufficiently close to zero at every place in $B$. Then $F(T)/65$ is a local cube at these places and $N(T)/65$ is a $5$-adic unit of valuation zero. The two points from (3), with coordinates $(u,v)=((s+x)/2,(s-x)/2)$ and $((t+y)/2,(t-y)/2)$, reduce at $h$ to $P,Q$ on the common reduction of the Weierstrass models. Hence they are independent modulo $2$. The curve has no rational $2$-torsion: the valuation at $5$ of $432N(T)^2$ is $2\bmod3$. Its two points are therefore independent in the rational Mordell–Weil group. This argument uses the reduction of actual points for every chosen specialization.

## Infinitely many disjoint corrections of bounded support

In the construction of the auxiliary primes $\ell_i$ of R2634, require them also to split completely in $L$ and to avoid $B$. This is compatible with all the old cubic conditions. Over $K$ the independent exponent-three Kummer radicals used in that choice have degree a power of three, while $L/K$ is quadratic. The R2634 upper sieve permits *any* fixed sufficiently long list of such primes and retains its absolute exceptional-density bound. In particular we may apply that result with this strengthened list.

Consequently there is a fixed subset $I$ of the list, fixed $e_i\in\{1,2\}$, $D=\prod_{i\in I}\ell_i^{e_i}$, and a set $\Sigma$ of primes of positive upper density $\gamma$ on which all three quadratically twisted curves $C_{65D p^a}^{(p)}$, $a=0,1,2$, have zero full $3$-Selmer. For the two pure twists $C_{65D p^a}$, $a=1,2$, the square system of necessary $\mu_3$ descent equations at $13$, at the $\ell_i$ for $i\in I$, and at $p$ is invertible after removal of the torsion line. To recall the calculation, use the notation $[u]_v$ for the additive cubic symbol in $\mathbf F_3$ at a chosen prime of $K$ over a split $v$. The imposed conditions give
$$
 [5]_{13}=[\ell_i]_{13}=[13]_{\ell_i}=[p]_{\ell_i}
 =[\ell_j]_{\ell_i}=0\ (i\ne j),\qquad
 [5]_{\ell_i}=[p]_{13}=[5]_p=1.
$$
Normalize the $13$-valuation of a class to zero. For a candidate $5^x\prod_i\ell_i^{e_i v_i}p^z$, these equations successively force $z=0$, all $v_i=x$, and $(1+\sum_i e_i[\ell_i]_p)x=0$. The signs of the $e_i$ were chosen so the last coefficient is nonzero. By further finite pigeonholing fix all $[\ell_i]_p$ on $\Sigma$, redefining $\gamma>0$. All $p$ satisfy $p\equiv1\bmod72$. These are properties of one and the same set of positive upper density.

For each active $\ell_i$, the polynomial $V$ has simple rational roots modulo $\ell_i$ by the splitting in $L$. The value of $F$ at such a root is also simple. Hensel lifting yields an integral parameter in $\mathbf Z_{\ell_i}$ with $F(T)=65D$ there, since $65D$ is divisible by $\ell_i$. Require the integral global parameter to be sufficiently close to this lift that $v_{\ell_i}(F(T))=e_i$ and $F(T)/(65D)$ is a cube unit. At the unused primes of the auxiliary list require $T\equiv0$, avoiding them as divisors of $F$. At $v\in B$ use the preceding conditions at zero. In particular
$$
         F(T)/(65D)\in\mathbf Q_v^{\times3}
               \quad(v=2,3,5,13\text{ or } v=\ell_i,\ i\in I).        \tag{7}
$$
Indeed $D$ is a local cube at $13$ by the symbol conditions, at $3$ since the $\ell_i$ are $1\bmod9$, and at $2,5$ by bijectivity of cubing on units. At the other primes of $B$ the valuation of $F(T)/(65D)$ is a multiple of three. Signs have no effect modulo rational cubes.

Write the resulting cube class as $65D R$, where $R$ is positive cube-free and coprime to $B$ and the full auxiliary list. All its prime factors split in $K$. By (7), $R$ is a local cube at all the indicated places. We can obtain as many corrections $R_j$ as desired with pairwise disjoint supports and a bound
$$
                  \#\operatorname{supp} R_j\le b_0                       \tag{8}
$$
independent of $j$. If any correction is $1$, its empty support is allowed and no further choices will be needed.

For the bound, prescribe $T\equiv0$ also at every prime in the supports of previous corrections. None divides $F(0)$ by the choice of $B$. All conditions amount to a nonempty progression $T=T_0+M u$. Sieve $1\le u\le H$ by primes not dividing $M$ or belonging to $B$, clearing the fixed denominators of $F$. At every such prime $v$ the number $\nu(v)$ of roots is $\le g=\deg F$ and $<v$; the parameter change is invertible modulo $v$. For square-free $d$ the divisible count is $H\nu(d)/d+O(g^{\omega(d)})$ by the Chinese remainder theorem. The sieve dimension upper bound $g$ follows from Mertens' product and $\nu(v)\le g$, with absolute constants depending on the fixed polynomial, since deleting primes only improves the dimension inequality. For the level $H^{1/2}$ the sum of the remainders is $O_g(H^{1/2}(1+\log H)^{O_g(1)})$. The lower-bound fundamental lemma with $z=H^{c_g}$, $c_g>0$ a sufficiently small fixed constant, gives $\gg_M H/(\log H)^g$ survivors. More explicitly choose $\log(H^{1/2})/\log z$ sufficiently large for the lower weights to retain at least half of $\prod_{v<z}(1-\nu(v)/v)$. This choice is uniform in the deleted primes. The implied size threshold for $H$ can depend on the progression. [Friedlander–Iwaniec, *Opera de Cribro*, §6.4–6.5](https://books.google.com/books?id=GJSKAwAAQBAJ)

For these survivors $|F(T)|\ll_M H^g$ after clearing a fixed denominator, and every prime of $R$ is at least $H^{c_g}$. Hence $b_0=\lceil g/c_g\rceil+1$ suffices once $H$ is large relative to the progression. Discard the finitely many parameters where the displayed formulas have poles or $F=0$. Repeating the construction proves (8). Each resulting fixed $C_{65DR_j}$ is rationally isomorphic to $C_{N(T_j)}$, since their parameters differ by a rational cube. In particular each has rank at least two.

## An invertible pair of cubic descent matrices after adding a correction

Fix one correction $R=\prod_{u\in J}u^{f_u}$, $f_u=1,2$. The finite set $J$ consists entirely of split primes. Give the additive cubic residue symbol at each $u$ a fixed orientation. We construct an event for study primes that requires, at each $u$,
$$
         (p/u)=-1,\qquad [u]_p=0,\qquad [p]_u=X_u                 \tag{9}
$$
for a particular vector $X\in\mathbf F_3^J$. The first condition alone preserves the three mixed vanishings for every $p\in\Sigma$ in this event. Indeed, for both global isogeny modules $\mathbf F_3(\chi_p)$ and $\mathbf F_3(\chi_{-3p})$, the full $H^1(\mathbf Q_u,-)$ is zero, by the local Euler characteristic, since the module and its dual have nontrivial unramified quadratic character there. At $p$ both local $H^1$ were zero already. At the old primes (7) identifies the cubic twists and their local isogeny conditions. The remaining primes away from $3$ have the good unramified conditions. Thus both isogeny Selmer groups for each of the three mixed curves after multiplying by $R$ agree with their zero counterparts in R2634.

For the pure cubic twists let $a=1,2$, $N=65DRp^a$. The rational $\mu_3$-isogeny Selmer candidates normalized at $13$ are
$$
          d'=5^x\prod_i\ell_i^{e_i v_i}\prod_{u\in J}u^{f_u w_u}p^z.
$$
The torsion class $N$ allows this normalization. The support assertion follows from the unramified conditions at good primes and the condition of valuation zero at $3$ for $3\nmid N$ as in R2626 (equivalently the cubic covering descent only allows primes dividing $N$). At a split prime $v\mid N$ with $v_v(N)\not\equiv0\bmod3$ the local image is the line generated by $N$. Thus at $\ell_i$ one must test the unit $d'/N^{v_i}$ for cubeness, at $u$ the unit $d'/N^{w_u}$, at $13$ the unit $d'$ and at $p$ the unit $d'/N^{z/a}$. Here a unit denotes the prime-to-$v$ part, removing any cubical valuation first, and divisions by $a$ are in $\mathbf F_3$. This gives a square homogeneous linear system whose variables are $(x,(v_i),(w_u),z)$ and rows are indexed by $13$, the active $\ell_i$, the $u$, and $p$. We only require these necessary local equations.

In the row at $u$, the variable symbol $X_u=[p]_u$ has coefficient the linear form $z-a w_u$. The remainder of the row is independent of every $X_v$. In the other rows the only new symbols at $p$ would be $[u]_p$, which were set to zero. All old coefficients at $p$ are fixed on $\Sigma$ (including $[13]_p$). Thus each $X_u$ occurs in its own row only. Its cofactor for the simultaneous determinant requires care because the row contains $z$ as well as $w_u$.

Specifically, the coefficient of $\prod_{u\in J}X_u$ in the determinant is the determinant of the system replacing *every* new row by $z-a w_u=0$. This replaced system has trivial kernel. Substitute $w_u=z/a$ at all the new primes. In the rows at $13$ and the $\ell_i$, the extra factors are powers of $R$, local cubes there by (7). In the row at $p$ the same factors cancel exactly (also $[R]_p=0$). The equations left on $(x,(v_i),z)$ are precisely the old invertible equations for $65Dp^a$. This proves the claimed nonzero coefficient for each $a$, including the case $J=\varnothing$.

Let $H_a(X)$ denote the two determinants. Each has degree at most one in each variable. Their product has degree at most two in each variable and has nonzero coefficient of $\prod_u X_u^2$. A polynomial over $\mathbf F_3$ with degree at most two in each variable injects into functions on $\mathbf F_3^J$, by induction using univariate interpolation. Hence we can fix **one** vector $X$ making both determinants nonzero. For any $p\in\Sigma$ satisfying (9), the $\mu_3$-isogeny Selmer groups of both pure twists have dimension exactly one, the torsion line. Their dual Selmer groups are zero. Indeed Satgé's dimension-difference formula has value one as in R2634: the only inert prime dividing $N$ is $5$, and the unit at $3$ has class $65\bmod\mathbf Q_3^{\times3}$ since $R$ is a local cube and $p,\ell_i$ are $1\bmod9$. Another verification is to use the isogeny ratio for $65Dp^a$: local factors at the old primes are unchanged by (7), at $p$ and every additional split $u$ the ramified local image has order three and the local kernel also has order three. The global kernel ratio is unchanged. The rational-isogeny exact sequence then gives zero full $3$-Selmer. [Kezuka, §3, including the dimension difference and descent](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1183.pdf)

## Independent prime events and passage to one fixed curve

Conditional on a rational prime $p$ splitting in $K$, the event (9) for a fixed $R$ has density $18^{-|J|}$. For clarity, write $u=\alpha_u\bar\alpha_u$ with primary Eisenstein generators. Over $K$, Chebotarev in the Kummer extension generated by their cube roots assigns independent values to the symbols of $\alpha_u,\bar\alpha_u$ at an oriented prime above $p$. The sum gives $[u]_p$ and the difference gives $[p]_u$ up to one fixed sign by cubic reciprocity. Concretely for primary generators $\pi,\bar\pi$ of $p$, one has
$$
 (p/\alpha_u)_3=(\alpha_u/\pi)_3(\alpha_u/\bar\pi)_3
               =(\alpha_u/\pi)_3(\bar\alpha_u/\pi)_3^{-1}.
$$
The two coordinates are independent since their change of basis has determinant $\pm2$ modulo three. Primes over distinct $u$ are independent by their valuations. For the quadratic conditions adjoin the square roots of $u^*=(-1)^{(u-1)/2}u$ over $K$. These quadratic classes are independent by valuations and their compositum is disjoint from the exponent-three radical extension. Quadratic reciprocity identifies the Frobenius signs with $(p/u)$. The event is invariant under interchanging the two primes over $p$, since the rational symbol $[p]_u$ is fixed and $[u]_p=0$ is invariant. Prime-ideal density over $K$ therefore gives the stated relative density on split rational primes. The same argument proves mutual independence of the events for any fixed finite set of our pairwise coprime corrections. This uses no independence of those events from the Selmer-defined set $\Sigma$.

By (8), each event has conditional density at least $\epsilon_0=18^{-b_0}>0$. Take a finite number $m$ of corrections with $(1-\epsilon_0)^m<\gamma/2$, or just the single empty-support correction if available. The set of split primes avoiding all their events has upper density at most $(1-\epsilon_0)^m$ among all primes. Since $\Sigma$ is itself a subset of the split primes and has upper density $\gamma$, the union of the intersections of $\Sigma$ with the $m$ events has positive upper density. At least one fixed index $j$ has positive upper density in this intersection. On that set take $n=65DR_j$ and exclude the finite set of primes in the supports already used. The rank assertion was proved before selecting any study primes, and all five rational full $3$-Selmer vanishings now hold for this fixed $n$.

Burungale–Tian's rank-zero CM converse applied at $3$ gives the five analytic rank-zero assertions. For fixed $n$ the five sextic shifts have models $y^2=x^3-432n^2p^j$ up to rational isomorphism, $1\le j\le5$. Their conductors are $O_n(p^2)$ and their complex periods over $K$ are $\gg_n p^{-j/3}$. As in R2634, convexity over $\mathbf Q$, the $-3$ self-twist up to rational $3$-isogeny, and full CM rank-zero BSD imply $|\Sha/K|\ll_{n,\eta}p^{1+j/3+\eta}$. Over $K$ the two quadratic components of this finite $\Sha[p^\infty]$ are isomorphic by the isogeny. A nonzero rational component would have order at least $p^2$ by its perfect alternating pairing, forcing total order at least $p^4$. This contradicts the bound for large $p$. This gives the five full study-primary vanishings in (1). The native characters, the CM componentwise descent and prime-to-$p$ decomposition yielding (2) now apply word for word as in the last section of R2634, with the fixed rational Fermat parameter $n$. [Burungale–Tian](https://annals.math.princeton.edu/2026/203-1/p01) · [Burungale–Flach](https://arxiv.org/abs/2206.09874)

The construction concerns the same fixed rank-at-least-two curve for every prime in $\mathcal S$, and the same five actual nonidentity characters of the sextic extension for each $p$. It gives no upper bound on the corank of the identity-character $\Sha[p^\infty]$ in (2).
