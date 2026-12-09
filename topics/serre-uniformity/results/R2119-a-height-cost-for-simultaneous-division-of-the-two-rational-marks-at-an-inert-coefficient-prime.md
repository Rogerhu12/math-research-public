# A height cost for simultaneous division of the two rational marks at an inert coefficient prime

Let $p\equiv11\bmod12$ be a genuine nonsplit-normalizer prime of a rational non-CM elliptic curve with invariant $J$, and write $H=h(J)$. Both fields $M=\mathbf Q(\sqrt{-3})$, $I=\mathbf Q(i)$ are inert at $p$. Take the two original rational marked pairs of [the inherited-contact theorem](R2119-inherited-contacts-and-simultaneous-kummer-extensions-for-two-rational-cm-marks.md). If the two points are both divisible over $\mathbf Q$ by $p^t,\ t\ge1$, then for all sufficiently large $p$, uniformly in $t$,

$$
                      H\ \ge\ p^{2t}(\log p-40).
\tag{1}

$$
There is no restriction on $v_pJ,v_p(J-1728)$, a rotation field, or an archimedean sign. Among the facts about actual poles this proof only needs that every denominator prime $q$ of $J$ is at least $2p-1$ and $q\ne p$. The threshold in (1) is not asserted to be effective.

Consequently if any one original nontrivial rational rotation-character orbit is missing, or if just one of the two CM coefficient orbits at an order divisible by three is missing in the case in which the [sparse-height theorem](R2119-a-sparse-cyclotomic-norm-for-missing-cm-rotation-characters-at-all-places.md) treats it, **at least one of the two actual points is globally $p$-primitive**. This holds at every sufficiently large actual $p$. Indeed the complete-height estimate of that theorem has upper bound $\tfrac12p^2\log p+O(p\log p)$ even with the factor two for half an orbit. Here $s\le p+1$ because $3\cdot2^{\omega(m)-1}\le m$ when $3\mid m$. Apply (1) at $p\equiv11\bmod12$. At the other congruences at least one CM field splits, and the [exact split-place multiplicity](R2119-the-exact-pole-multiplicity-and-an-independent-split-index-on-the-two-rational-cm-marks.md) already rules out division on that individual leg. The new case is the doubly inert case, including integral $J$ or an own-unit disk without an inherited pole. The conclusion chooses at least one genuine point; it does not specify which point or imply the absence of the exceptional prime.

## 1. Both preceding rational invariants are equal

Use $z=J/1728$ and let $s_M,s_I\in\mathbf P^1(\mathbf Q)$ be the respective normalized quotient values at the two rational $p^t$-division points. The fixed normalized models, even when the original twist is bad at $p$, are

$$
        y^2=x^3+1,\quad z_M=-x^3;\qquad
        y^2=x^3-x,\quad z_I=x^2.

$$
Their Lattès canonical heights $\widehat h_L$ are normalized to differ boundedly from $h(z)$. The explicit absolute comparisons (5) of [the Gaussian-content theorem](R2119-the-gaussian-content-of-the-four-original-mordell-sequences-and-a-comparison-at-two-supersingular-reductions.md) give

$$
\begin{split}
 |\widehat h_M(z)-\widehat h_I(z)|&<24,\\
 h(s_L)&\le H/p^{2t}+18,\qquad
 \widehat h_L(z)=p^{2t}\widehat h_L(s_L).
\end{split}\tag{2}

$$
For the second inequality use $|h(z)-h(J)|\le\log1728$ and the constants $47/3,23/3$ for the individual heights. Exclude the finitely many torsion invariants for the two rational twists as in §1 of that theorem. Serre's open image theorem bounds all exceptional primes of the finitely many non-CM invariants, uniformly in their quadratic twists. In particular none of the points used below is torsion.

Suppose $H<p^{2t}(\log p-40)$, so $h(s_L)<\log p-22$. At any rational prime $q\ne p$ with $v_q(s_L)<0$, a representative on the fixed integral Weierstrass model has $v_q(x)<0$ and lies in the formal group at $O$, over a finite extension. The pole of $z_L$ at $O$ has order six or four. Multiplication by $p^t$ preserves this formal parameter's valuation since the differential is a $q$-adic unit. Thus $v_q(s_L)=v_q(z)$. This argument uses the smooth point $O$ and an integral formal law also in characteristics two and three. For $q\ge5$ such a $q$ is a true denominator prime and $h(s_L)\ge\log q\ge\log(2p-1)$, a contradiction. At two and three one obtains $v_q(s_L)\ge-v_q(1728)$, because $J$ is integral at these places. At $p$ the fixed models are good. A point reducing to $O$ has its multiple reducing to $O$, whereas the true $J$ has no $p$-pole. Therefore

$$
                            1728s_M,1728s_I\in\mathbf Z.
\tag{3}

$$

On each fixed model over $\mathbf F_p$, Frobenius $\pi$ has trace zero and satisfies $\pi^2=[-p]$. The trace-zero assertion follows respectively from the bijective cube map and from cancellation of the quadratic-character sum at $x,-x$. Reduction in a finite extension followed by the fixed quotient thus sends multiplication by $p^t$ to $p^{2t}$-power Frobenius on the quotient line: the sign acts trivially there. This statement at rational $s_L$ does not require a good original twist or a nonbranch value at $p$. Hence $s_M\equiv s_I\equiv z\bmod p$. The two integers in (3) each have absolute value at most $1728e^{h(s_L)}<p/2$, so they are equal over $\mathbf Q$. Write their common normalized input as $s=s_M=s_I$. We have

$$
    1728s\in\mathbf Z,\quad h(s)<\log p-22,\quad
      |\widehat h_M(s)-\widehat h_I(s)|<24/p^{2t}.
\tag{4}

$$

## 2. The finite-place part of the height difference takes only finitely many values

Denote by $\mathcal F_M,\mathcal F_I$ the homogeneous integral doubling lifts

$$
  (X(X+8Y)^3,\ 64Y(X-Y)^3),\qquad
  ((X+Y)^4,\ 16XY(X-Y)^2).

$$
For primitive integers $X,Y$ representing $s$, put $G_{L,v}(X,Y)=\lim_j4^{-j}\log\|\mathcal F_L^j(X,Y)\|_v$, with the max norm. The limit is uniform after subtracting the logarithm of the norm on the projective line, by the nonvanishing resultant and telescoping. Their sum gives $\widehat h_L(s)$; the good primes contribute zero on primitive coordinates. By the resultant computation in the Gaussian-content theorem only 2,3 can contribute at finite places.

Here is the explicit computation at the remaining primes. On taking one step from a locally primitive pair, let $c$ be the common valuation of its two entries, meaning their minimum, and divide the entries by the uniformizer to that power. The total local correction is $-\log q\sum_{j\ge0}c_j/4^{j+1}$.
* At two for $M$, an odd $X$ leads to odd numerator, even denominator and no further loss. If $Y$ is odd and $v_2(X)=1$, the valuations are $4,6$, so the loss four occurs just once. For $v_2(X)\ge2$ the loss is six at every iteration: valuation two remains two; valuation three becomes at least nine; valuations larger than three increase by three. The local values are $0,-\log2,-2\log2$.
* At two for $I$, opposite parities give an odd numerator and even denominator and never a loss. If both entries are odd, one of $v_2(X+Y),v_2(X-Y)$ equals one and the other is at least two. The two entries have valuations $4v_2(X+Y),4+2v_2(X-Y)$. Their minimum is respectively four or six, followed by opposite parities. Thus the local value is $0,-\log2$ or $-\tfrac32\log2$.
* At three the Gaussian resultant is a unit. For $M$ there is no loss off $s=1\bmod3$, and the map on the other projective residues is the identity after reduction. In the disk $s=1+x$ with $b=v_3(x)>0$, the common valuation is $3\min(v_3(x+9),b)$. The identity

$$
     F_M(s)-1=(s^2-20s-8)^2/[64(s-1)^3],\qquad
                   s^2-20s-8=x^2-18x-27

$$
shows that $b=1$ stays one and the loss three repeats. For $b=2$ the next $b$ is zero, and for $b>2$ the next value has a pole; in either case the loss six is paid just once. The three corrections are $0,-\log3,-\tfrac32\log3$.

The branch points $s=0,1,\infty$ are already excluded. In particular there is an absolute finite set $\mathcal A$ of constants, independent of $s$, giving the complete finite-place contribution to $\widehat h_M(s)-\widehat h_I(s)$. No lower bound for linear forms at varying places is involved.

## 3. The first archimedean terms have different orders

For the complex place write $g_L(z)=G_{L,\infty}(z,1)$. As $|z|\to\infty$,

$$
                 g_L(z)-\log|z|
                    =a_L |z|^{-2/w_L}(1+o(1)),
       \qquad a_L>0,\quad w_M=6,\quad w_I=4 .
\tag{5}

$$
We give the local argument, including the nonzero coefficient. The homogeneous lifts take $(1,0)$ to $(1,0)$; continuity and homogeneity give $g_L(z)-\log|z|\to0$. Uniform convergence on compact sets of the subharmonic escape potentials shows that the angularly normalized distribution $\mu=(2\pi)^{-1}\Delta g_L$ in the affine plane gives a probability measure on the sphere, since $g_L(z)=\log|z|+o(1)$ at infinity. It has no atoms, as its local potentials are continuous. From the degree-four functional identity $G_{L,\infty}(\mathcal F_L v)=4G_{L,\infty}(v)$, one gets $F_L^*\mu=4\mu$ locally off its poles in affine coordinates. The omitted points and their finite inverse images have zero mass, giving the global relation.

Let $z_L:A_L(\mathbf C)\to\mathbf P^1(\mathbf C)$ be the same finite elliptic quotient. Its degree is $w_L$, its unique pole at $O$ has that multiplicity, and $z_L\circ[2]=F_L\circ z_L$. Thus the probability $\nu=z_L^*\mu/w_L$ satisfies $[2]^*\nu=4\nu$. Every translation by a $2^j$-torsion point preserves $\nu$, using $[2^j]^*\nu=4^j\nu$; density and continuity under translation show that $\nu$ is Haar measure. This also recovers the projected Haar property without a degree-two quotient restriction. For the standard Lattès potential description compare [L. De Marco, X. Wang and H. Ye, *Torsion points and the Lattès family* (2014), pp. 4–5](https://people.math.harvard.edu/~demarco/Lattes.pdf#page=4).

Take a linear uniformization parameter $u$ at $O$, for which this Haar measure has positive constant planar density. Off the centre on a small disk,

$$
         D_L(u)=g_L(z_L(u))-\log|z_L(u)|

$$
has strictly positive constant Laplacian: the first term pulls back $\mu$ and the second is harmonic there. Since $D_L$ is continuous with $D_L(0)=0$, subtracting a positive multiple $c_L|u|^2$ gives a bounded harmonic function on the punctured disk and hence a harmonic function on the whole disk. This remainder is invariant under multiplication by a primitive $w_L$-th root of unity, since both the quotient function and $|u|^2$ are invariant. Its harmonic expansion with zero constant term therefore starts in degree at least $w_L$. As $z_L(u)$ has nonzero leading Laurent term of degree $-w_L$, this proves (5), uniformly in direction.

For primitive $X,Y$, homogeneity cancels the common $\log|Y|$ in the archimedean difference. From (5) and $1/3<1/2$,

$$
      g_M(s)-g_I(s)=a_M |s|^{-1/3}(1+o(1)).
\tag{6}

$$
If the finite correction from §2 is nonzero, it belongs to a fixed finite list bounded away from zero and dominates (6) for large $|s|$. If it is zero the leading coefficient in (6) remains positive. Hence there are absolute constants $S_0,c>0$ such that for real $|s|>S_0$,

$$
                 |\widehat h_M(s)-\widehat h_I(s)|
                         \ge c|s|^{-1/3}.
\tag{7}

$$
In (4), $|s|\le e^{h(s)}<p$, so (7) is incompatible with (4) for large $p$, uniformly in $t\ge1$. If $|s|\le S_0$, (3) leaves a fixed finite list. With the two source invariants fixed to $s$, equations (3)–(4) of the Gaussian-content theorem put every output $z$ on a fixed smooth genus-two curve. Faltings' theorem thus leaves finitely many rational $z$. For each allowed nontorsion input $s$, $\widehat h_M(z)=p^{2t}\widehat h_M(s)$ grows without bound with $p$, so these remaining $s$ are impossible as well. This proves (1).

The finite-place discreteness and the archimedean term in (5) are both needed: congruence only identifies the small rational inputs, and positivity of a single local correction alone would not bound the global height difference. The proof uses the two different actual CM marks; applying the same calculation twice to one quotient would remove the difference in the exponents in (6).

## The finite denominator and the impossibility of one common rational predecessor at all heights

First, in the doubly inert theorem one can replace the full height on the left of (1) by the finite height $\log D_J$, increasing 40 to 41 and the sufficient threshold for $p$. Indeed let $n=p^t$. It is enough to work with $\log D_J\le 2n^2\log p$. Apply the [finite-height calculation, (3), (4), (8), (9)](R2119-the-prime-to-six-divisibility-of-the-original-mark-and-the-denominator-of-j.md) on the rational Mordell leg, or its uniform version in the [exact-multiplicity proof](R2119-the-exact-pole-multiplicity-and-an-independent-split-index-on-the-two-rational-cm-marks.md). It gives $h_G=\widehat h_{\rm ell}(G)\ll n^2\log p\ll n^3$ for $R_M=[n]G$, and

$$
 \log D_J\ge6n^2h_G-C(\log(2n))^8\max(1,h_G)-C,\qquad
 H=6n^2h_G+O(1).

$$
This height calculation uses the normalized Mordell curve over degree at most six and the displayed polynomial bound for $h_G$; it has no splitting requirement at $p$. The positive coefficient of $h_G$ in this inequality and the assumed upper bound now sharpen $h_G\ll\log p$, so $H-\log D_J\ll(\log(2n))^8\log p=o(n^2)$, uniformly for $n=p^t\ge p$. Estimate (1) proves the assertion. This also allows a proved upper bound for the finite norm alone to exclude simultaneous division.

This conclusion also holds for every sufficiently large actual coefficient prime $p$, in all congruence classes modulo twelve:

$$
 R_M\in p^t B_M(\mathbf Q),\quad R_I\in p^t B_I(\mathbf Q)
 \quad\Longrightarrow\quad
 \log D_J\ge p^{2t}(\log p-41).
\tag{7a}

$$
Outside $p\equiv11\bmod12$, at least one CM field splits at $p$. The exact split-place multiplicity theorem gives a full-height lower bound with leading coefficient at least two. The same finite-height recovery on the Mordell leg requires no splitting hypothesis and makes $H-\log D_J=o(p^{2t})$ under the tentative bound $\log D_J\le2p^{2t}\log p$. This proves (7a). Thus every original curve with $\log D_J<p^2(\log p-41)$, including every integral original $J$, has at least one globally $p$-primitive actual mark. No missing-character or positive-contact premise is needed. This does not exclude the exceptional prime when a mark is primitive.


There is an independent conclusion with **no upper bound on $H$ or $D_J$**. For every sufficiently large integer $n$ prime to six, the two quotient multiplication-by-$n$ maps cannot have the same nonbranch output at the same rational input $s$ if $1728s\in\mathbf Z$. More generally any fixed bound on the denominator of $s$ suffices. In this assertion omit torsion outputs. For an actual original invariant $z=J/1728$ the integral-predecessor condition follows automatically whenever every true denominator prime exceeds $n+1$ and is prime to $n$. In particular this holds for $n=p^t,\ 1\le t\le a$ at any attained $p^a$, in **all** congruence classes of $p$, including when $D_J=1$. Thus for simultaneous rational $p$-division at any large actual prime, the two preceding rational invariants are always distinct. This statement does not assert that the two division points have to have a common preceding invariant.

For the number-theoretic implication suppose $q\ge5$ divides the denominator of $s$. On both fixed normalized models the relevant point is formal. Its multiple remains formal and $q$ is a true pole. For $(q,n)=1$, write $T$ for a formal parameter at $O$. With $w=6$ or 4 the quotient has a Laurent expansion $aT^{-w}(1+T\mathcal O[[T]])$ with $a=\pm1$; $[n]T=nT+T^2\mathcal O[[T]]$. Therefore the common rational quotient $z/s$ reduces to $n^{-6}$ and $n^{-4}$ at this prime. This forces $q\mid n^2-1$, impossible when $q>n+1$. The same argument for negative valuations at two and three preserves the valuation of $s$, since $n$ is prime to six. Thus $1728s\in\mathbf Z$ if the pole condition holds. For $n=p^t,\ t\le a$, every true pole is distinct from $p$ and at least $2p^a-1>n+1$. For bounded $s$ and bounded denominator the genus-two argument at the end of §3 already gives the assertion.

It remains to rule out a sequence with $|s|\to\infty,\ n\to\infty$, even with no denominator restriction in this range. Put $D_\infty(x)=g_M(x)-g_I(x)$, and let $\delta(s)$ be the sum of the finite-place differences in §2. The common-source relation gives

$$
 n^2\bigl(D_\infty(s)+\delta(s)\bigr)
            =\widehat h_M(z)-\widehat h_I(z),\qquad
           |\widehat h_M(z)-\widehat h_I(z)|<24.
\tag{8}

$$
Since $D_\infty(s)\to0$, finiteness of the list forces $\delta(s)=0$ eventually. The explicit table gives a useful exact description: for the two dyadic terms to agree one must have $v_2s<0$; the three-adic difference vanishes exactly off the residue disk $s\equiv1\bmod3$, poles included. The coefficients of $\log 2$ and $\log3$ are rational, so their sum vanishes only when both vanish. These same zero corrections persist at the output. At two, both preimages are formal and an odd multiplication preserves their negative quotient valuation. At three the Gaussian resultant is a unit. The only singular affine point of the fixed Weierstrass fibre $y^2=x^3+1\bmod3$ is $(-1,0)$, of quotient value one. A smooth reduced point, including $O$, stays in the smooth group after multiplication. Thus $z$ remains off this disk and $\delta(z)=0$.

By (6) and (8), $|s|\gg n^6$. Choose a complex Gaussian preimage with linear uniformization coordinate $u$ near zero. Its quotient has Laurent form $a u^{-4}(1+o(1))$ with $a\ne0$; all the preimages are near zero for large $|s|$. Hence $n|u|\ll n|s|^{-1/4}\ll n^{-1/2}$, and the elementary Laurent expansion at both $u$ and $nu$ gives

$$
                    |z|=(1+o(1))\,|s|/n^4\ \longrightarrow\infty .

$$
Both finite sums in (8) vanish. Applying the positive leading term of (6) at both ends now gives

$$
                 n^2=\frac{D_\infty(z)}{D_\infty(s)}
                     =(1+o(1))(|s|/|z|)^{1/3}
                     =(1+o(1))n^{4/3},

$$
a contradiction. The incompatibility uses the larger ramification index six for the first archimedean height correction, but the smaller index four for the actual size of the common output. It applies to arbitrarily large original height under the explicit common-input condition.

## Recovering the same small square root and testing each mark separately

Write $d_2$ for the signed squarefree integer with $J-1728=d_2 b^2,\ b\in\mathbf Q^\times$, and $D_2$ for the absolute discriminant of its quadratic field, taking $D_2=1$ for the trivial character. Put $U=\prod_{q\ge5,\ v_qJ>0,\ 3\nmid v_qJ}q$. Let $n=p^t$, where $p>37$ is an actual coefficient prime. The following conclusions concern each individual candidate before making a simultaneous comparison.

If $R_L=[n]S$, put $J_L=1728z_L(S)$. Always $h(J_L)\le H/n^2+26$ by the canonical comparisons (2). In every fixed range $H/n^2\le C_0\log p$ and for all sufficiently large $p$, $J_L$ is an **integer**. To check the strengthened denominator control, a pole of $z_L(S)$ at $q\notin\{2,3,p\}$ is preserved with its exact exponent: use the integral formal group with $q$-unit multiplier $n$ as in §1. Its exponent is therefore that of a true pole of $J$, a multiple of the entire attained product and in particular at least $p$. Such a pole would contribute at least $p\log(2p-1)$ to $h(z_L(S))$, beyond the stated range. The primes $2,3,p$ are treated exactly as in (3). This integral assertion does not require that $p$ be inert in either CM field.

For the Mordell leg the two squareclasses of $J_M-1728$ and $J-1728$ agree, and the two cube classes of $J_M,J$ agree, directly by (3) of the Gaussian-content theorem on the same twist. On the Gaussian twist $y^2=x(x^2-d')$, one has $z_I-1=y^2/(d'x)$. The map $P\mapsto[x(P)]_2$ to rational squareclasses on this curve is the usual two-isogeny descent homomorphism, with the customary separate values at $O,(0,0)$. This follows also by intersecting a line with the cubic: the product of the three $x$-coordinates is the square of its intercept, with the tangent and torsion cases by the same two-isogeny formula. Thus the odd multiplier $n$ preserves $[x(P)]_2$. In particular **both** legs satisfy

$$
                     J_L-1728=d_2 u_L^2,\qquad u_L\in\mathbf Z\setminus\{0\}.
\tag{9}

$$
Integrality of $u_L$ follows prime by prime from squarefreeness of $d_2$ and integrality of $J_L-1728$. In particular $D_2\le4|J_L-1728|\le\exp(H/n^2+C)$. In addition $U\mid J_M$ on the Mordell leg, since a prime contributing to $U$ has nonzero valuation modulo three on the integer $J_M$.

Suppose now $p\equiv11\bmod12$. As before $J_L\equiv J\bmod p$, with this relation valid independently for each leg at every original residue. At an invariant with $v_p(J-1728)=0$, (9) gives $u_L\equiv\pm b\bmod p$. If $v_p(J-1728)>0$, division along either leg implies $b/p^t\in\mathbf Z_p$ and

$$
                       u_L\equiv\pm b/p^t\bmod p.
\tag{10}

$$
Indeed the source reduces to $z_L=1$. On both fixed normalized good models every point over this value is a nonzero two-torsion point; lift the reduced point to its unique two-torsion section $P_*$ over the unramified field of its definition. Around $P_*$ use the odd parameter $T=-x/y$ of the formal difference from $P_*$. The normalized function has expansion $z_L(P_*+T)-1=aT^2(1+O(T^2))$ with a unit $a$ and integral coefficients: the quotient is tame with ramification two also on the special fibre, and negation fixes $P_*$. Since the source $z_L-1$ is rational, $v_p(T)=v_p(z_L-1)/2\ge1/2$. The odd formal logarithm has coefficients of degree $j$ integral after multiplying by $j$, by integrating its integral invariant differential. For odd $j\ge3$,
$(j-1)/2-v_p(j)\ge1$. Thus its ratio to $T$ is $1\bmod p$, with valuation normalized absolutely. It preserves the valuation here, and the same estimates after multiplication give $[n]T/(nT)\equiv1\bmod p$. The odd multiple fixes $P_*$, so

$$
       \frac{z-1}{p^{2t}(z_L(S)-1)}\ \equiv\ 1\bmod p

$$
as units. In particular $b/(p^t u_L)$ is a unit whose square reduces to one. This proves (10), including the case $p\mid d_2$.

For $x\in\mathbf Z_p$ let $L_p(x)$ be the least strictly positive absolute value of a nonzero integer congruent to $x$ or $-x\bmod p$: in particular $L_p(0)=p$. Put $x=b$ in the nonbranch case and $x=b/p^t$ in the branch case, where a nonintegral $x$ already precludes the division. Every individual leg in the logarithmic range then satisfies

$$
                 H/n^2\ \ge\ \log|d_2|+2\log L_p(x)-C .
\tag{11}

$$
For instance, a known full height upper bound violating (11) makes **both** true points $p$-primitive when $t=1$, rather than just leaving the choice of a primitive mark. The residue test reads the rational invariant itself, including the correcting factor at a branch.

If both legs are divisible, (9) and (10) impose the same sign pair on $u_M,u_I$. For $|u_M|,|u_I|<p/2$ this forces $u_M^2=u_I^2$, hence a common rational predecessor $s$. In the logarithmic range it has bounded denominator by (3), so the no-common-predecessor proof above rules it out uniformly for large $p$, even when $t$ exceeds the attained local depth. Thus at a doubly inert prime

$$
          H\ge p^{2t}(2\log p-C);
       \quad \text{if }p\mid d_2,\quad H\ge p^{2t}(3\log p-C).
\tag{12}

$$
To see the constants directly, below either proposed bound $|1728(z_L(S)-1)|\le\exp(H/n^2+C_1)$; in the second case $|d_2|\ge p$. Enlarging $C$ forces $|u_L|<p/2$. The first bound now holds for simultaneous division at **all** sufficiently large actual primes by the earlier split-place inequality, which has coefficient at least two. It holds for $\log D_J$ as well after an absolute additive change in $C$: when $\log D_J$ is below the proposed bound the finite Mordell-height calculation in the preceding section again gives $H-\log D_J=o(n^2)$. The same applies to the second bound under its additional doubly inert premise.

Finally the single-mark estimates couple to an existing witness on a different representation. Suppose the quadratic two-division sign field $k_2$ differs from the original rotation field $K$. For $k_2$ quadratic, [R1325, (VL.1)](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md) gives an absolute $\delta>0$ with

$$
 p^2\ll_\epsilon
 D_2^{5/6-2\delta+\epsilon}U^{1-4\delta+\epsilon}.

$$
Taking $\delta$ smaller if necessary, both exponents are positive. If the Mordell mark alone is divisible by $p^t$, (9) and $U\mid J_M$ give $\log D_2,\log U\le H/n^2+C$ throughout the logarithmic range. For a sufficiently small fixed $\epsilon>0$ this proves, with some absolute $\eta>0$,

$$
       H,\ \log D_J\ \ge\
         (12/11+\eta)\,p^{2t}\log p
       \qquad (p\text{ sufficiently large}).
\tag{13}

$$
For the finite version first assume $\log D_J\le2n^2\log p$ and recover the full height as above, decreasing $\eta$ if needed. If $k_2=\mathbf Q$, R1325 gives $U\gg_\epsilon p^{6-\epsilon}$, so (13) holds here as well. A nonlogarithmic $H/n^2$ already exceeds the full-height threshold under discussion. Consequently at **every** $k_2\ne K$ input with a missing actual CM coefficient orbit as in the opening theorem, the *Mordell mark itself* must be $p$-primitive, including the previously undetermined doubly inert row. If $D_2\gg p^{1/2+\epsilon_0}$ for any fixed $\epsilon_0>0$, (9) makes the Gaussian mark $p$-primitive as well under that same missing-orbit premise. In particular both are primitive in the $k_2\ne K$ quadratic cases where R1325 unconditionally gives $D_2\gg p^{12/5+\eta_0}$ (namely $p\equiv1\bmod3$ or $U=1$). These statements reuse R1325's original curve and its effectiveness limitations; they do not infer a trivial ordinary class group or impose $k_2\ne K$ on (11)–(12).


There is also a single-leg conclusion at either positive contact of the coefficient prime. Suppose $v_pJ>0$ or $v_p(J-1728)>0$. If $p$ is inert in a chosen CM field, the source invariant satisfies $J_L\equiv J\bmod p$ by the same fixed supersingular quotient calculation. In a bounded logarithmic range it is an integer; it is neither zero nor $1728$, since those sources are torsion. Thus respectively $|J_L|\ge p$ or $|J_L-1728|\ge p$, and single-leg division forces $H\ge p^{2t}(\log p-C)$. Outside that logarithmic range the bound already holds. If the field splits at $p$, the exact split-place theorem supplies its stronger lower bound. It follows that at either positive contact, in every congruence class and every rotation field, the missing-orbit height upper bound forces **both** actual marked points to be $p$-primitive. The unit branch is not covered by this last argument.
