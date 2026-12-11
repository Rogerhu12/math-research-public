# A fixed sextic unit and cancellation of the CM contribution on the odd pure cubic unit line

Assume the hypotheses and notation of [the forced ternary orientation](R2119-the-forced-ternary-orientation-on-the-odd-pure-cubic-unit-line.md). In particular we have an integral actual B2 point with sufficiently large $p>37$,
$$
     3\parallel p+1,\qquad J=6912c^3(1-c^3),\qquad
             c\in\mathbf Z\ \text{odd},\qquad Y=2c^3-1 .
$$
Write $m$ for the sign $\pm1$ congruent to $(p+1)/3$ modulo three. Put $D=1-c^3$ and take the same opposite product $L$ as in that result. Let $n$ be the positive cube-free representative of $p^m L$. Then $p\mid n$, $(n,6)=1$, $n/2$ is a cube in $\mathbf Q_3$, and $2$ is a cube locally at every prime dividing $n$.

Work in the fixed field
$$
  K=\mathbf Q(\omega,t),\qquad \omega^2+\omega+1=0,\qquad
              t=\sqrt[3]2,\qquad
  \delta=\frac{t^2+\omega^2(1-t)}{1+2\omega}.
$$
For $q\mid n$ choose $b_q\in\mathbf F_q$ satisfying $b_q^3=2$. At a prime $\mathfrak q$ of $K$ with $t\equiv b_q$, define $\chi_q(b_q)\in\mu_3$ by
$$
      \chi_q(b_q)\equiv\delta^{(N\mathfrak q-1)/3}\pmod{\mathfrak q},
      \qquad
      f_q=\begin{cases}
                  1 & q\equiv2\bmod3,\\
                  2 & q\equiv1\bmod3.
           \end{cases}
$$
The integer $f_q$ counts primes over the indicated linear factor. For a split $q$ the two primes give the same $\chi_q(b_q)$.

**Theorem.** There is a choice of the indicated roots with
$$
 \boxed{\quad
     \prod_{q\mid n}\chi_q(b_q)^{f_qv_q n}
       =
     \begin{cases}
         \omega^2 & 3\mid c,\\
         \chi_p(b_p)^m & c\equiv1\bmod3 .
     \end{cases} \quad}                                             \tag{1}
$$
These are the only possible residues of $c$ at three. In the second case (1) is equivalent to
$$
                    \prod_{q\mid L}\chi_q(b_q)^{f_qv_q L}=1 .
$$
The proof cancels the contribution at the coefficient prime by applying the same fixed-field reciprocity calculation to a rational point coming from the $j=0$ center. There is no choice of $b_q$ at an inert prime. The only possible choices are at split primes in $L$, each of which satisfies $4q\ge p^2$ by [the Cardano comparison](R2119-the-two-cardano-sides-and-the-true-symplectic-sign-without-a-common-two-division-module.md), §3.

## 1. A norm representative from the actual third

Use additive cube classes. In the forced orientation, (4) there and $[d]=[D]-[2]$ give
$$
        [\xi_{-m}]=[n],\qquad c_{-m}=-m([n]-[2]).
$$
Take the corresponding formal third $Q=Q_{-m}$ on
$E_n:y^2=x^3+n^2$, using the rational scaling by a cube root of $\xi_{-m}/n$. Write $P_n=(0,n)$ and $z_Q=-x(Q)/y(Q)$. At three $v_3(z_Q)\ge1$ by formality, since $n$ is a unit. The projected class is additive, as follows from the isogeny descent by $y-n$ and the equation $(y-n)(y+n)=x^3$. Its value at $P_n$ is $[2n]$. Thus
$$
              (x,y)=-mQ-P_n,\qquad
                 [(y-n)/(y+n)]=[2].
$$
This point is neither the origin nor $\pm P_n$, since the $p$-valuation distinguishes $[2]$ from $\pm[2n]$, and $[2]\ne0$. Also $Q$ is nonzero by its $p$-valuation. The product and ratio of $y-n,y+n$ give rational $X,Y_1$ with
$$
      X^3=(y+n)/2,\qquad Y_1^3=(y-n)/4,\qquad
       2XY_1=x,\qquad X^3-2Y_1^3=n .
$$
Set $h=X-tY_1$. Its norm from $\mathbf Q(t)$ to $\mathbf Q$ is $n$.

At a prime $q\ge5$ remove a common denominator of $X,Y_1$ locally. If the resulting norm is divisible by $q$, the new coordinates are both units. Indeed their minimum valuation is zero, since $n$ is cube-free. Thus the integral element vanishes only at the linear factor $t\equiv X/Y_1\bmod q$, and its valuation there is precisely that of the new norm. Removing the denominator changes the norm valuation by a multiple of three. Consequently away from six all valuations of $h$ are multiples of three, except above $q\mid n$ with $t\equiv b_q=X/Y_1\bmod q$. There they equal $v_q n$ modulo three. This also holds after adjoining $\omega$, an unramified extension at these primes. At two, the unequal valuations of $X^3$ and $2Y_1^3$ show $X$ is a unit and $Y_1$ is integral, so $h$ is a unit.

## 2. Reciprocity with one fixed unit

The numerator of $\delta$ is integral and its product with its complex conjugate is three. There is only one prime above three, since the ramification indices of the two subfields at three are three and two. For the pure cubic field use $(t+1)^3-3(t+1)^2+3(t+1)-3=0$. It follows that $\delta$ is a unit, with $\bar\delta=\delta^{-1}$. At a split prime the conjugation takes $\delta$ and $\omega$ both to their inverses. This proves independence of the choice of prime above the indicated root.

For $w\in K^\times$ define
$$
            D_0(w)=\prod_{\mathfrak q\nmid3}
                    (\delta/\mathfrak q)_3^{v_{\mathfrak q}w}
$$
using the cubic power residue symbol. Tame cubic Hilbert symbols and global reciprocity imply that this product depends only on the class of $w$ modulo cubes at the sole place over three. Indeed if $w$ is a cube there, the pairing with $\delta$ is trivial there, and away from three the tame pairing is the displayed symbol or its inverse with a common convention. Thus $D_0(h)$ is the left side of (1). Two global values give the calibration
$$
                       D_0(t)=\omega^2,\qquad D_0(t+3)=\omega .
$$
At two there is only one prime, its residue field is $\mathbf F_4$, $t$ is a uniformizer and $\delta$ reduces to $\omega^2$. The cubic norm of $t+3$ is $29$, inert in $\mathbf Q(\omega)$. At $t=-3\bmod29$ the unit $\delta$ reduces to $15+5\omega$, whose $280$th power is $\omega$.

At three the point $(x,y)$ is near $-P_n$. Translation by the formal point $-mQ$ gives
$$
      x=2mn z_Q+O(z_Q^2),\qquad y=-n+O(z_Q^3).
$$
Indeed the linear coefficient of the abscissa at $-P_n$ is $-2n$ by the invariant differential and the formula for $y$ follows from the equation. The expansions are integral since $2n$ is a unit. Consequently $Y_1$ is a unit, and
$$
 h=-t Y_1(1+z/t),\qquad z=-X/Y_1=-x/(2Y_1^2),
            \qquad j=z/3\bmod3=-mn z_Q/3\bmod3 .
$$
All rational three-adic units are cubes in $K_3$, since their cube classes are generated by $2$. All elements of $1+9\mathcal O_{K_3}$ are cubes by the logarithm and exponential. Thus locally at three
$$
              h\equiv t\big((t+3)/t\big)^j\bmod K_3^{\times3}.
$$
Indeed $(1+3/t)^j$ and $1+z/t$ agree modulo nine for an integer lift of $j$. This proves
$$
                    D_0(h)=\omega^{2+mn z_Q/3},                    \tag{2}
$$
where the exponent is read in $\mathbf F_3$.

## 3. The center and the two branches of the marked family

The residue $c=-1\bmod3$ is impossible. It would give $D\equiv2\bmod9$ and $d=4c^3D\equiv1\bmod9$, contrary to the noncube condition in B2. Thus $v=v_3d\ge2$. Use the formal parameter $T=-x/y$ on $A:y^2=x^3+1$ and set $v_3T(O)=+\infty$. Under the identification of $E_n$ with $A$, $T(Q)=\sqrt[3]n\,z_Q$. Therefore
$$
          n z_Q/3\bmod3=\operatorname{res}(T(Q)/3),                 \tag{3}
$$
since the square of the chosen cube root reduces to one. Here $\operatorname{res}$ is taken in $\overline{\mathbf F}_3$.

To specify the fixed residue $\mathfrak r_p$, use the equianharmonic source at $Y=1$ with any ordered binary marks giving this sign and any three-necklace. On its $p$-lines take one orbit of the cubes in the projective CM Cartan. Sum the transported points on $A$ over this block, obtaining $S^0$ as in [the marked center comparison](R2119-a-cm-comparison-removing-the-shallow-third-at-three-in-the-second-aligned-family.md), §1. The test on this branch requires $v_3T(S^0)\ge1$ and
$$
                     \mathfrak r_p=\operatorname{res}(T(S^0)/3)
                                               \in\mathbf F_3 .     \tag{4}
$$
Use zero for the parameter at the origin. We verify below that the actual center gives this construction, independently of its choices.

For the proof use the integral family in [the quadratic CM parameter estimate](R2119-a-quadratic-gain-in-the-cm-parameter-for-the-deeper-b2-blocks.md), §1. Its construction uses the marked $p$-kernels and $p\equiv2\bmod3$ and applies unchanged when $3\parallel p+1$. The orbit decomposition in §2 there changes, as made explicit below. Write $w$ for the parameter denoted by $\delta$ there, with
$$
           d=-4w^3/(1-w^3)^2,\qquad v_3w=v/3,\qquad
                         g^3=1-w^3 .
$$
Choose $v_3(g-1)=v-1$ by taking the near-one root. The source cube root is $-\sqrt[3]4\,w/g^2$ up to a fixed power of $\omega$. After scaling all neighbor coordinates by $x'=x/g^2,\ y'=y/g^3$, the curve is
$$
                  (y')^2=(x')^3+(1-w^3)^{-2}.
$$
The scaled neighbors are integral series in $w$ on the smooth locus, as proved in §1 of that estimate. Their block sums $S'_j(w)$ reduce to $O$ at the closed point by the reduction of the actual blocks in the marked center comparison. The logarithms in the scaled formal group are integral series in $w$. In fact $T'=-x'/y'$ has constant term of positive valuation on each block, and the formal logarithm in $T'$ has integral coefficients since all exponents are one modulo six. We use
$$
                         F(w)=\log S'_0(w).
$$
This means the formal logarithm in the displayed parameter, normalized to linear coefficient one. The scaling multiplies the logarithm by $g$. At $w=0$ it gives the central block on $A$.

## 4. Fourier selection of the central coefficient

Use the roots and the chart of §2 of the forced orientation, now writing $a^3=D$ instead of $t^3=D$. The roots are
$$
                       e_i=c\omega^i a-\omega^{2i}a^2 .
$$
In the chart based on $e_0,e_1$, these reduce in order to $0,1,-1$. The special automorphism cycling them by $+1$ moves the blocks by $+m$. This identification in the forced orientation includes the case of trivial local binary action. On the marked central source the reduction of its order-three automorphism cycling these roots is the same automorphism. The actual Cartan on $p$-torsion equals its centralizer since the order-three operator lies in the Cartan and has irreducible polynomial $X^2+X+1$. Thus on the center the blocks are precisely the cube orbits of the projective CM Cartan.

First let $3\mid c$. Then $a$ is chosen near one and $w=-c/a$ up to a fixed cube root of unity, with $g=1/a$. Under $w\mapsto\omega w$ take $c\mapsto\omega c$ at fixed $a$. The isomorphism from the old source to the new one is $x\mapsto\omega^2x$, with unchanged ordinate. It sends the old $e_i$ to the new $e_{i+1}$. Thus it carries old block $j$ to new block $j+m$. Indeed after passing to the ordered good charts it specializes to the indicated translation on the binary roots, up to the central sign which has no effect on the lines. The identification of the kernels extends uniquely on the disc by prime-to-three étaleness.

For $c\equiv1\bmod3$, take $w=-a/c$ up to a fixed cube root of unity, so $g=1/c$. Under $w\mapsto\omega w$ take $a\mapsto\omega a$ at fixed $c$. The identity on the original source sends old $e_i$ to new $e_{i-1}$, hence old block $j$ to new block $j-m$. This calculation still uses the good charts even when the unscaled equation degenerates at the center. The chart changes are defined generically by the ratios of the root differences and their square roots. These ratios extend as units at the center since both ordered root triples have distinct reductions there. Equivalently the changes are the cyclic relabelings of the ordered Legendre family.

In either case the signed binary coordinate is unchanged. The chosen cube root of $d$ acquires the factor $\omega$, so the transported necklace change is $[\omega^{-1}]$ on $A$, by the determinant $p=-1\bmod3$. This is exactly the sign calculation for (4) of the quadratic CM parameter estimate. The common scaling is unchanged. Consequently
$$
      S'_{\ell e m}(w)=[\omega^\ell]S'_0(\omega^\ell w),
       \qquad \ell=0,1,2,\qquad
       e=\begin{cases}-1 & 3\mid c,\\ 1 & c\equiv1\bmod3 .\end{cases}   \tag{5}
$$
The identity first holds on the generic marked family, then on its integral series. At the center the three blocks differ only by multiplication by powers of $\omega$. Changing the source necklace has this same effect. The orderings with the chosen binary sign differ by cyclic permutations. All geometric equianharmonic sources with these marks are identified up to these changes and the choice of block, and the Cartan is the CM centralizer just computed. Hence if the block is formal of depth at least one, its parameter divided by three has the same residue for every such choice, since $\omega$ reduces to one. This proves the independence asserted for (4).

Apply the formal logarithm at the actual specialization. By [the exact rational thirds](R2119-exact-rational-thirds-of-the-two-actual-cubic-hecke-traces.md), the point $3Q$ on $A$ equals the sum of the three $S_j$ weighted by $[\omega^{-mj}]$. Therefore
$$
              g\log_A Q=\frac13\sum_{\ell=0}^2
                            \omega^{(1-e)\ell} F(\omega^\ell w).
$$
This selects exactly the powers of $w$ congruent to $e-1\bmod3$ in $F$. There is no loss of precision from division by three.

If $3\mid c$, the selected degrees are $1,4,7,\ldots$ and $v_3w=v_3c\ge1$. To check the linear term when $v_3c=1$, use [the additional cancellation](R2119-unshifted-thirds-and-a-nonprincipal-dyadic-prime-at-every-positive-b2-depth.md), §1. For the unscaled block the difference from its central point has depth strictly greater than $v/3=1$. The center here is the same one, since the near-one cube root of the Legendre factor is $g/(1-w)$ and $g$ specializes to one. The scaling changes the logarithm by a factor $g$ with $v_3(g-1)=v-1=2$. It follows that $v_3(F(w)-F(0))>1$. All terms from degree two on already have valuation at least two. Thus the selected part has depth strictly greater than one in this case as well. Since $T(Q)=\sqrt[3]n\,z_Q$ has integral valuation, we get $v_3z_Q\ge2$.

If $c\equiv1\bmod3$, only degrees $0,3,6,\ldots$ occur in the projection. Its difference from $F(0)$ has valuation at least $3v_3w=v\ge2$. As $v_3T(Q)\ge1$ and $v_3(g-1)=v-1\ge1$, we obtain
$$
                   v_3(\log_A Q-\log_A S^0)\ge2 .
$$
Here $S^0$ is the chosen center with sign $Y=1$. It is formal of depth at least one. The logarithm is isometric on the positive valuation ideal and agrees with the parameter through degree six, so $\operatorname{res}(T(Q)/3)=\mathfrak r_p$. This belongs to $\mathbf F_3$ by (3). For $3\mid c$, (2) and the depth estimate already prove (1). It remains to eliminate the residue (4) in the other case.

## 5. The center gives the same reciprocity calculation at the single prime

Assume $c\equiv1\bmod3$. We show that $S^0$ in (4) can be chosen as a rational point on $E_{n_0}$, with $n_0$ the positive cube-free representative of $p^m$. Use the rational CM source
$$
                          B_0:y^2=x^3-1.
$$
Indeed division of the old abscissa by $a$ gives roots $c\omega^i-\omega^{2i}a$, with central values $\omega^i$. The central automorphism $[\omega]$ multiplies this abscissa by $\omega$, so it moves the blocks by $+m$. Take the source binary sign $Y=1$ as before. Among the three level-three necklaces choose one fixed by complex conjugation, and index the blocks with $0$ fixed by complex conjugation. The latter choice is possible since conjugation inverts the CM rotations and acts as a reflection on the three blocks. The relation (5) at the center is
$$
                            S_j^0=[\omega^{mj}]S_0^0 .              \tag{6}
$$
It persists after either change of choices by the common necklace multiplier and cyclic block shift. The sum $S_0^0$ is fixed by complex conjugation. Indeed its source necklace and block are fixed, and the conjugation of the binary ordering is odd, cancelling conjugation of $\sqrt{-3}$ in the signed ordinate. The same holds at every transported binary order after identifying the conjugate kernels.

For $g\in G_M$, $M=\mathbf Q(\omega)$, write $\chi_b(g)$ for the Kummer exponent of $b$ relative to $\omega$. By [the complete local character calculation](R2119-the-complete-local-cubic-character-of-the-actual-b2-cartan-field.md), (7), the projective cubic character of $B_0$ is
$$
                         V_0=-[p]+m[2].
$$
We may use the same CM orientation since $[\omega]$ moves the blocks by $m$ and its exponent in the indicated character is $-m$. Thus $g$ moves block zero to $-\chi_{V_0}(g)$. The three-necklaces on $B_0$ are the partitions of its four three-lines into two pairs. The line abscissas are $0$ and the three cube roots of $4$, by the three-division polynomial. A partition is specified by the partner of zero. Hence $g$ changes the source necklace by $[\omega]^{\chi_4(g)}$ and fixes the three binary points individually. Undo the necklace change by the inverse CM automorphism on the source. Its binary permutation is even, so this keeps the signed ordinate. The resulting block has index $-\chi_{V_0}(g)-m\chi_4(g)$. This proves by (6) that
$$
           g S_0^0=[\omega^{-m\chi_{V_0}(g)-\chi_4(g)}]S_0^0
                  =[\omega^{m\chi_p(g)}]S_0^0 .
$$
Together with conjugation this is precisely the descent to $E_{n_0}$ by the real cube root. This argument uses the actual partitions at the center although the three numerical choices of the source abscissa all vanish there.

Now reduce at $p$. The CM source has good supersingular reduction. Every kernel specializes to the unique subgroup of order $p$ on that reduction and every quotient to relative Frobenius. The transported abscissa on $A$ is zero, and the transported signed ordinate is $-1$, since the binary parameter goes to its $p$th power and $\sqrt{-3}$ changes sign under that power. This is the specialization of [the ordered binary lift](R2119-both-individual-descent-classes-from-the-ordered-binary-cover-of-the-actual-b2-blocks.md), §4, which uses only supersingularity and the transported marks at this step. Thus $S_0^0$ reduces to $-mP$ on $A$, where $P=(0,1)$. The projected class of the descended point has $p$-valuation $-m v_p n_0=-1\bmod3$. At every odd prime other than $p$ it has zero valuation modulo three by the Mordell equation. At three it is locally trivial by (4), since its normalized ordinate has valuation at most $-3$. These data give exactly
$$
                       c(S_0^0)=-[p]+m[2]=-m([n_0]-[2]).
$$
Thus §§1–2 apply to this rational point on $E_{n_0}$ with the same sign $m$. They needed only the displayed projected class, the prime conditions on $n_0$ and formality at three. Formula (3) applies too. Since $n_0$ has just the single prime $p$, with $v_p n_0=m\bmod3$, we get
$$
                           \chi_p(b_p)^m=\omega^{2+m\mathfrak r_p}.
$$
Substitution in (2) gives (1), completing the proof.

The product in (1) concerns only the primes of $pL$ with their prescribed exponents. It does not require a search for the actual Mordell point or for a prime of the direct support. It gives a necessary condition and leaves open whether all surviving parameters can be excluded.
