# An exact thick two-three resonance and a mixed vertical chord at one fifth of a turn

**Proved.** There is a smooth rotational reference with diameter below $2.001$, reach at least $.212$, positive equatorial waist, exactly one negative belt on each half and an ellipsoidal end, with the two gap conditions of the [positive-waist theorem](./R940-genuine-thick-spheres-with-positive-physical-waist-and-a-separated-negative-belt.md). The complete set of integral decaying linear resonances with Neumann waist data is $\{2,3\}$. There are none with Dirichlet waist data.

In particular the [all-integer construction](./R940-all-integral-waist-harmonics-and-the-automatic-first-mode-return-without-a-half-turn.md) gives genuine closed $C^2$ embedded spheres, with one meridian mirror and no ambient realization of the material half turn, for arbitrary prescribed nonzero first amplitudes at 2 and 3. For equal unit amplitudes and sufficiently small nonzero parameter $e$, translate the angular material coordinate by $2\pi t/5$ for $0\le t\le1$. These embeddings have diameter below $2.001$, reach above $.212$, and for every $0\le s<t\le1$ satisfy
$$
 d_{\rm mat}(F_s,F_t)>
 2|e|\sin(2\pi/5)\bigl(.53757\sin\Delta+.70638\sin(3\Delta/2)\bigr),
 \qquad \Delta=2\pi(t-s)/5 .
$$
The endpoint lower bound exceeds $2.25|e|$. The angle translations keep one metric and one image. There is no large-amplitude estimate or claim of image change here.

## The simultaneous regular modes

Use $x$ outwards from the waist, $f''=k f$, $f(0)=1$, $p=f'$, $p(0)=0$, $Z'=1/f^2$, $Z(0)=0$. For a frequency $j$ take $(Y_j,Y_j'/j)$ with initial value $(1,0)$ and $Y_j''=j^2 kY_j$. A block with $k=-d^2$ and length $T/d$ acts by
$$
 M_j(d,T)=\begin{pmatrix}\cos(jT)&\sin(jT)/d\\-d\sin(jT)&\cos(jT)\end{pmatrix}.
$$
A positive block uses $\cosh,\sinh$ and a positive lower-left entry. All decimals in the following input are exact.

| Block | sign | $d$ | $T$ |
|---:|:---:|---:|---:|
| 1 | $+$ | 2.1642 | $2.1642\cdot .1721$ |
| 2 | $+$ | 2.8853 | .1842 |
| 3 | $+$ | 4.0369 | .2400 |
| 4 | $-$ | 3.9942 | .1558 |
| 5 | $-$ | 2.9395 | .0924 |
| 6 | $-$ | 2.1502 | .1098 |
| 7 | $-$ | $b$ | .9249 |
| 8 | $+$ | $q$ | $\infty$ |

Let $(u,v),(w,z)$ be the pairs after block 6 at 2 and 3 respectively. Write $T=.9249$. Choose $b$ as the positive root of
$$
             (uw\sin T)b^2+(vw-uz)(\cos T)b+vz\sin T=0.                 \tag{1}
$$
Indeed the determinant after acting on the two pairs by $M_2(b,T)$ and $M_3(b,T)$ vanishes precisely then, by the angle difference formula. With $(U,V),(W,S)$ the new pairs, take $q=-V/U=-S/W$. Both modes now decay on block 8.

[The elementary interval script](../scripts/r940_enclose_a_thick_second_and_third_mode_resonance_and_its_mixed_chord.js) runs in Node with no dependencies. It gives
$$
 \begin{split}
 (u,v,w,z)&=(3.002487,1.014409,6.027965,-2.964370),\\
 (U,V,W,S)&=(4.023479,-.859684,-10.915762,2.332336),
 \end{split}
$$
each within $10^{-6}$. In particular (1) has positive leading and negative constant coefficient. The enclosures give $.20105370<b<.20105373$ and $.21366683<q<.21366686$.

For reproducibility the arithmetic uses endpoint integers of scale $10^{36}$. Each product or quotient truncated toward zero is enlarged in both directions by one unit. Integer square roots bracket by two consecutive integers. All arguments of circular and hyperbolic functions lie in $(0,3)$, so the series through degree 57 have remainder bounded by $30\cdot3^{58}/58!<10^{-36}$. The script also checks every displayed numerical output against its interval to within $10^{-8}$ before the rounding used in this text.

## Geometry and the normal layer

The meridian has radius $1/f$ and height $Z$. Compute $f,p$ by frequency one. The height increment on a finite block equals the upper right entry of the transfer matrix at one divided by the product of the two endpoint values of $f$, by differentiating a ratio of fundamental solutions with unit Wronskian. On the final block the increment is $1/[F(qF+P)]$, where $(F,P)$ is the last finite pair. Denote the angular curvature by $n=f/\sqrt{1+p^2}$. The meridional curvature is $k n^3$.

Here are the finite joins, with errors below $10^{-5}$ in the four coordinate columns. The last column is a strict upper bound on the maximum of the two absolute meridian curvatures at the ends of the indicated block, using that block's coefficient.

| End | $f$ | $p$ | $Z$ | $n$ | upper bound |
|---:|---:|---:|---:|---:|---:|
|1|1.070168|.824842|.164560|.825563|4.684|
|2|1.141332|1.410862|.217124|.659991|4.685|
|3|1.259046|2.568122|.258894|.456847|4.686|
|4|1.343565|1.756683|.281860|.664680|4.685|
|5|1.392974|1.384783|.298632|.815508|4.687|
|6|1.455158|1.048234|.323774|1.004442|4.686|
|7|5.039337|.397317|.865416|4.683228|4.153|

The final height $L$ lies in $(1.000036,1.000038)$ and $1/q$ lies in $(4.68018,4.68019)$. We have $p>0$ away from the waist by the transfer formulas and the signs at both ends, since all negative blocks have phase below $\pi/2$. The derivative of $n$ is $p(1-kn^2)/\sqrt{1+p^2}$. Its sign is constant within each block since $p^2-k f^2$ is constant there. The angular and absolute meridian curvatures thus stay below $4.69$, also on the final block since $q^2n^3<4.69$ at both ends.

The squared radius from the origin has derivative $2(Z-p/f)/f^2$. The expression in parentheses has derivative $(1+p^2-k f^2)/f^2$, negative throughout the first three blocks and positive on all the negative blocks. On the final block it is enough that the expression itself is positive at the finite join and at infinity where it tends to $L-q>0$, since its derivative has constant sign there. Hence the largest radius is $L$.

For the smooth profiles below the curvatures have absolute values below $4.70$ and the maximal radius is below $1.0005$. Here is the normal-layer argument. At signed offset $\tau$ with $|\tau|\le.2125$, the radius becomes $(1+\tau n)/f$, positive off the poles. The height becomes $Z+\tau p/\sqrt{1+p^2}$, with derivative $(1+\tau k n^3)/f^2>0$. Reflect to the lower half. The open height intervals for these offsets are nested, with endpoints $\pm(L+\tau)$ using the new polar height. At fixed common interior height the radius increases with $\tau$, with derivative $\sqrt{1+p^2}$ by implicit differentiation. Consequently there are no collisions even between distinct offsets, including at the poles, and no focal points. This gives the asserted reach, with slack for sufficiently small $C^2$ changes.

## Smooth reference with both gaps

For completeness adapt the smoothing and transversality argument of [the two-four reference](./R940-two-independent-resonances-of-a-single-thick-rotational-reference-and-a-nonzero-quadratic-coupling.md). Keep the first negative endpoint fixed. Let $\ell$ be the sum of the lengths of blocks 4 through 7. On the normalized interval $u\in[0,1]$ let $s_4,s_5,s_6$ be the locations of the three internal jumps after dividing by $\ell$. Approximate the negative values there by
$$
 -[1-(2u-1)^{2N}]
 \left(d_4^2+\sum_{i=4}^6(d_{i+1}^2-d_i^2)
                   \frac{1+\tanh(N(u-s_i))}{2}\right).
$$
The parenthesis is positive by the ordered switches. This gives an analytic negative interval with simple zeros. Choose positive quadratic irrationals $\gamma_N/\pi$ tending to $1.2829/(2\pi)$ and use physical length equal to $2\gamma_N$ divided by the integral of the square root of the negative of this expression over $[0,1]$. This length tends to $\ell$. Continue analytically over width $N^{-2}$ in $u$ on both sides and blend smoothly to the adjacent positive constants over a further width $N^{-2}$. Smooth the jumps between positive blocks by convex interpolation over shrinking intervals. Keep the constant waist and eventual constant positive end.

The profiles converge in $L^1$ on every compact interval. Each limiting value of coefficients at a moving point tending to a jump lies between its two one-sided values. The transfer equations yield uniform convergence of $f,p,Z$ on compact intervals. The last constant block is explicit in the joining pair, giving convergence also at the pole, including the curvature bounds. Thus the strict bounds in the preceding section persist.

To restore the two shooting equalities, choose two smooth controls on a fixed compact subinterval strictly inside the final constant region. For an infinitesimal coefficient change $h$, the row for mode $j$ has differential proportional at resonance to $\int Y_j^2 h$ with nonzero proportionality factor. Indeed
$$
                    (Y_j\dot Y_j'-Y_j'\dot Y_j)'=j^2 hY_j^2 ,
$$
and at a fixed station beyond the support the Wronskian equals $Y_j$ times the variation of $Y_j'+j qY_j$. On the control interval $Y_j$ is a nonzero multiple of $e^{-jq x}$. Independence of the two squared exponentials therefore allows an invertible two-by-two matrix. Continuous dependence of the rows and their differentials on the compact interval gives restorations tending to zero by the implicit function theorem.

Now fix a sufficiently large $N$. Apply the cubic coordinate variation on the negative interval and analytic collars of [the positive-waist gap calculation](./R940-a-positive-waist-between-two-analytic-saddle-belts-with-a-large-favorable-second-order-coefficient.md), cut off in the positive regions. It preserves $2\gamma_N$ and has nonzero first derivative of the common shift by the two strictly negative variations $-3(\psi_i')^2$ of the transformed potentials in that proof. Restore both rows by the terminal controls disjoint from these collars. The excluded shifted lattice for this fixed quadratic irrational is discrete. Hence the variation can be arbitrarily small with both gaps valid. The same high-frequency determinant bound of that proof for either waist parity applies to all integers. To eliminate the finitely many other resonances use a fresh terminal interval beyond the old controls. The same exponential independence, now for the finite list of frequencies, gives a change annihilating both intended rows to first order and moving each other zero transversely. A Neumann and a Dirichlet solution cannot both decay at the same frequency since the decaying space is a line. A second-order correction by the two old controls keeps both desired rows zero. The high-frequency bound is uniform for these small changes supported outside the belt. This proves the required reference exists, with changes arbitrarily small after smoothing.

## A material test using one vertical chord

At the location corresponding to the end of block 5 the [meridian displacement formula](./R940-a-monotone-quantity-for-the-meridian-gain-and-the-price-at-the-pole.md) gives the first-order vertical coefficients
$$
                V_j=\frac{pY_j/f-Y_j'/j^2}{j^2-1}.
$$
The formula uses the linear isometry identities mode by mode and is valid for the odd frequency as well. The interval script gives $V_2\in(.5375930,.5375932)$ and $V_3\in(.7063895,.7063898)$ on the block limit. Fix the smooth reference close enough that $V_2>.53758$ and $V_3>.706385$ at this station. These depend only on continuous transfer quantities.

Use the all-integer construction with $a_2=a_3=1$. The half-length of the chord between the upper label at this station and its waist reflection is the height above the waist plane. It equals
$$
         H_e+e(V_2\cos(2\theta)+V_3\cos(3\theta))+o(|e|)
$$
in the angular $C^1$ norm. Rotational profile changes enter the constant $H_e$. Indeed the physical normalized second form has the two first variations, so its development agrees at first order with the sum of the meridian displacement formulas up to a rigid variation. Taking chord length eliminates any such rigid term. Its zeroth-order length is positive.

For two shift times choose the pair of labels so the mean of their two actual upper angles is $\pi/5$. The two sine factors at this mean, $\sin(2\pi/5)$ and $\sin(3\pi/5)$, coincide. The absolute difference of the two chord lengths divided by two lower bounds marked displacement under either rigid sign by the triangle inequality. The differentiated remainder contributes $o(|e|)\Delta$ uniformly, absorbed by the strict inequalities on the coefficients since both indicated sines of the increments are bounded below by a fixed positive multiple of $\Delta$ in this interval. This proves the claim. At the endpoint $2\sin^2(2\pi/5)=(5+\sqrt5)/4$, giving the stated numerical bound.
