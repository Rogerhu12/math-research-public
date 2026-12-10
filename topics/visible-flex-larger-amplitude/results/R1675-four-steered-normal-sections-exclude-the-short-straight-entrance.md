# R1675. Four steered normal sections cannot complete the short straight entrance

Use the reach-one units and horizontal right-angle directions $e_i$ of [R1673](R1673-four-continued-rays-separated-by-their-whole-tangent-disks.md). Write $h$ for the vertical unit vector. Suppose four marks on **one connected closed embedded** $C^2$ surface have positions and inward tangents
$$
                 P_i=a e_i,\qquad E_i=-e_i,\qquad 2.375\le a\le2.430 .
$$
Assume their transverse unit tangents are
$$
 T_i=\cos\theta\, e_{i+1}-(-1)^i\sin\theta\, h,\qquad
                         .810\le\theta\le.815 .
$$
The normals from these four ordered tangent frames are assumed coherent, as they are along the four straight axes from a common planar circle with its angular ordering. More explicitly, if
$$
       N_i=\sin\theta\,e_{i+1}+(-1)^i\cos\theta\,h,
$$
then $(-1)^i N_i$ must all be exterior normals or all interior normals. No symmetry of the continuation is assumed.

Let $s=1.04$. From each $P_i$ take the unit-speed geodesic of length $s$ in direction $E_i$. **It is impossible that the four adjacent intrinsic distances between their endpoints are all at least $4.767$.**

For example, take the two placements of [R1672](R1672-the-two-far-normal-balls-and-an-oblique-geodesic-projection.md) at one exact metric. In the second placement assume alternating far marks of common horizontal radius $A$, signed height magnitude $Z\ge1$, and the radial frames (1) there with $|c_i|\le.16$. With entry length $d-a$ from a horizontal circle of radius $d\le4$, its equation (3) at $\psi=1.1$ gives
$$
 A\ge 4-\frac{4-2.375-1.1}{\cos(1.1)}>2.84 .
$$
Then $.905(2.84)+1.536+2(.352)>4.81$. Even the weaker $|c_i|\le.20$ suffices for $a\ge2.390$, since $4-.510/\cos(1.1)>2.875$ and $.905(2.875)+1.536+2(.315)>4.767$. This applies when the geodesics correspond, in particular for a common $C^2$ metric. At the [shorter finite entrance](../notes/2026-12-10-r1669-rim-moments-and-the-short-entrance.md) the sampled $a$ was about $2.40407$ and $\theta$ about $.81310$. The theorem excludes true traces satisfying its stated bounds. No interpolation of those samples is assumed. This extends the preceding four-ray exclusion for these angles and tilts to the shorter entrance. This goes beyond the possible $a$ in this angular window since $Z\ge1$ requires $d-a\ge\pi/2$ and $4-\pi/2<2.430$. A change to the backing alone cannot fix it.

## A separate normal section at each mark

Rotate the starting tangent at a mark from $E$ to $E\cos\beta+T\sin\beta$, $|\beta|\le.139$. The resulting geodesic has displacement at time $s$ of the form
$$
        A_1(E\cos\beta+T\sin\beta)+z(-E\sin\beta+T\cos\beta)+bN .
$$
Here $A_1\ge\sin s$, $|b|\le B=1-\cos s$, and $|z|\le s^3/(3\pi)<.1194$ by R1672. At the two extreme choices of $\beta$ its projection on $T$ has opposite signs since $\sin s\tan(.139)>.1198$. Continuity gives a zero, and then the projection on $E$ is $q=A_1/\cos\beta$. Choose a zero separately at each mark. Write the endpoints and constants as
$$
 X_i=P_i-q_i e_i+b_i N_i,\quad q_i=\sin s+x_i,\quad
 0\le x_i\le L=s-\sin s,\qquad |b_i|\le B.
$$
In particular $.8624<\sin s<.863$, $.4935<B<.494$, $L<.178$.

The intrinsic displacement of this endpoint from the unsteered one is bounded by $.139\sinh s$. Indeed the angular derivative along geodesics from a point has length controlled by the Jacobi equation with initial data $0,1$ and $|K|\le1$. Its integral equation with absolute values is bounded by the iterates for $\sinh$ and gives the same bound. For spatial $C^2$ regularity the estimate follows by smooth approximation in $C^2$ as in [R1666](R1666-a-shallow-floor-forces-positive-curvature-inside-each-sliding-low-sector.md), with $1+o(1)$ in the curvature bound and convergence of geodesics. It also follows by bounding lengths of every finite polygon along the angular arc and passing to the limit. Thus every adjacent intrinsic distance remains at least $4.767-2(.139)(1.24)>4.422$.

## A joint cost from opposite sides of the whole surface

For either $\delta\in\{-1,1\}$ put
$$
                 \Delta_i=B-\delta b_i+.574 x_i .
$$
We claim that for every adjacent pair
$$
                    \Delta_i+\Delta_{i+1}>.08.                          \tag{1}
$$
This is a restriction on actual displacements, including the meridional loss $x$. It cannot be inferred from the four separate displacement balls alone.

At $P_i$ take the unit ball with centre $C_i=P_i+\delta N_i$. For $Y_i=X_i-P_i$, the directed ball of [R1661](R1661-four-moving-marks-on-a-single-circular-disk-and-a-deep-backing.md) with $\lambda=\tan(s/2)<.574$ gives
$$
        |Y_i|^2\le 2B+2\lambda x_i,\qquad
        |C_i-X_i|^2-1\le 2\Delta_i .
$$
Indeed the ball inequality uses the rotated initial direction with component $A_1\le q_i$, and $\sin^2s+B^2=2B$. At $X_i$ take the unit ball **on the opposite side** of the surface, with centre $D_i$. Its interior cannot intersect the first ball. By the parallelogram law,
$$
      |D_i-(2X_i-C_i)|^2
          =2+2|C_i-X_i|^2-|D_i-C_i|^2\le4\Delta_i .
$$
By coherence the two balls with centres $D_i,D_{i+1}$ are also on opposite sides of the whole surface. In particular their centres must be at least two apart.

If the sum in (1) were at most $.08$, write
$$
      2X_i-C_i=(a-2q_i)e_i+(2b_i-\delta)N_i .
$$
The first coefficient belongs to $[0,.706]$ even allowing $a\le2.430$. The two absolute transverse coefficients sum to at most $2(1-2B)+2(.08)<.186$. The two actual centres would therefore have distance less than
$$
       \sqrt{2}(.706)+.186+2\sqrt{2(.08)}<2 .
$$
Here strictness uses $B>.4935$, and $\sqrt{2}(.706)<.999$. This proves (1). Taking averages over the four indices and choosing the sign of the mean of $b$ gives
$$
             |\bar b|\le .454+.574\bar x,\qquad |\bar b|\le .494 .      \tag{2}
$$

## Separating all four endpoint disks

Apply the separating direction result of R1673 at $t=.64$, $\kappa=.54$, $\eta=.003$, so $M=1.994$. It gives four unit vectors $h_i$ such that for $D'_i=X_i-X_{i+1}$ and some signs $\sigma_i$,
$$
 M\le\frac14\sum_{i=0}^3
 \left(D'_i\cdot h_i+\kappa\sigma_i h_i\cdot h_{i-1}\right)-\kappa .  \tag{3}
$$
Each individual $D'_i\cdot h_i$ is at least $M$. Thus $(e_i-e_{i+1})\cdot h_i>0$ since
$|X_i-(a-\sin s)e_i|\le\sqrt{L^2+B^2}<.526$.

There are six signs up to cyclic shift, allowing a simultaneous reversal in height. For five of the six patterns a free box calculation suffices. Increase $a$ to $2.430$ on the right of (3), justified by the positive radial differences. For each fixed set of unit directions the right hand side is affine in the four radii and four signed normal displacements. For the box take radii in $[2.430-s,2.430-\mathrm{down}(\sin s)]$ and signed normal displacements in $[-\mathrm{up}(B),\mathrm{up}(B)]$, rounded out to $10^{-6}$. Hence 256 corners suffice.

Here are strict upper bounds on the right of (3) over the larger $\theta$ interval $[.75,.85]$. The [integer verification](../scripts/r1675/corners.py) uses selector 3. The [reproduction note](../notes/2026-12-10-r1675-steered-sections-and-oriented-normal-tests.md) includes all selectors and the additional tests on this same geometry.

| signs of the four dot products | upper bound |
|---|---|
| $----$ | 1.921 |
| $+---$ | 1.971 |
| $++--$ | 1.976 |
| $+-+-$ | 2.030 |
| $+++-$ | 1.926 |
| $++++$ | 1.805 |

Here is the certificate for a corner. For integer-grid trial vectors $z_i$ and weights $w_i\ge\kappa+.05$, subtract $\sum_i w_i(|h_i|^2-1)$ from the sum inside (3). Its quadratic part in the deviations from $z$ is at most $-.05\sum_i|h_i-z_i|^2$ by the two-neighbor inequality. The value is thus bounded by its value at $z$ plus
$$
        5\sum_i|D'_i+\kappa(\sigma_i z_{i-1}+\sigma_{i+1}z_{i+1})
                         -2w_i z_i|^2.
$$
The iterates merely supply trial vectors. After rounding $z,w$ to thousandths and the chord components to the millionth grid, this upper bound is evaluated in signed 64-bit integers on scale $10^{12}$. The explicit checks bound each coordinate of $z$ by one, $w$ by three, and each component in the last norm by eleven. Even the bound $5(12)(11^2)10^{12}$ leaves ample space for all remaining terms. Two rounded transverse coordinates per position cost at most $2\sqrt{2}\,10^{-6}$ on the right of (3). On angular intervals of length $.01$ interpolate the scalar objective at fixed directions and fixed corner. The second derivative is at most $2\,\mathrm{up}(B)<1$ in absolute value, so the interpolation cost is at most $.01^2/8$. The corresponding raw grid maxima were below $1.92042,1.97065,1.97510,2.02920,1.92539,1.80485$, respectively. Thus all patterns except the alternating one are excluded.

## An exact spectral estimate in the alternating case

Return to the **actual** radius and signs $+,-,+,-$. Write
$$
 U=(X_0-X_2)/2,\quad V=(X_1-X_3)/2,\quad
                 Z=(X_0-X_1+X_2-X_3)/4 .
$$
For any $l>\kappa$ the right of (3) is at most
$$
    l-\kappa+\frac14\left(\frac{|U|^2}{l+\kappa}
              +\frac{|V|^2}{l-\kappa}+\frac{4|Z|^2}{l}\right).      \tag{4}
$$
To verify this subtract $l\sum(|h_i|^2-1)$ inside the sum as above. The signed adjacency operator $(S h)_i=(\sigma_i h_{i-1}+\sigma_{i+1}h_{i+1})/2$ has eigenvectors $(1,1,-1,-1)$, $(-1,1,1,-1)$ and $(1,-1,1,-1)$ of eigenvalues $-1,1,0$, respectively. The chord list is these three vectors multiplied by $U,V,2Z$, respectively. Completing squares for the positive matrix $lI-\kappa S$ proves (4).

Put $R=a-\sin s$, $p=\sin\theta$, $c=\cos\theta$. Then $1.512<R<1.568$, $c^2\in[.470,.476]$, $p^2\le.530$, $p<.729$. Use $m_e,m_o$ for the two means of $x$ on even and odd indices and $\xi_e,\xi_o$ for the two half differences, in order $0,2$ and $1,3$. Denote the corresponding quantities of $b$ by $n_e,n_o,\zeta_e,\zeta_o$. We have
$$
 \begin{split}
  |U|^2&=(R-m_e)^2+p^2 n_e^2+c^2\zeta_e^2,\\
  |V|^2&=(R-m_o)^2+p^2 n_o^2+c^2\zeta_o^2,\\
  4|Z|^2&=(-\xi_e+p\zeta_o)^2+(-\xi_o-p\zeta_e)^2+4c^2\bar b^2 .
 \end{split}                                                          \tag{5}
$$

## A joint inequality using all four ball centres

Take $B_*=.494$, $\delta$ a sign of $\bar b$ and
$$
      d_i=B_*-\delta b_i,\quad m=\bar d=B_*-|\bar b|,\quad n=\bar x,\quad
                        Q=|\zeta_e|+|\zeta_o| .
$$
Then
$$
           Q\le 2m,\qquad Q\le2m+2.296n-.08 .                            \tag{6}
$$
Indeed the minimum even deficit plus the minimum odd deficit equals $2m-Q$. This pair is adjacent and the corresponding $x$ terms sum to at most $4n$. Apply (1).

We will need a bound stronger than the sum of the individual inequalities,
$$
                         m+1.15 n\ge.086 .                              \tag{7}
$$
Suppose otherwise. Then $n<.075$, $m<.086$, $Q<.092$ by (6). Use $J_i=2X_i-C_i$ and $D_i=J_i+E_i^*$, where $\langle|E^*|^2\rangle\le 4(m+.574 n)$ by the ball calculation. Write $U_J,V_J,Z_J$ for the same three linear combinations as in (4) but using $J$. The four squared distances between adjacent $D_i$ are all at least four. We obtain
$$
 4\le\langle|D_i-D_{i+1}|^2\rangle\le
       5\langle|E^*|^2\rangle+\frac53(|U_J|^2+|V_J|^2)+5(4|Z_J|^2).       \tag{8}
$$
In detail the cycle Laplacian has eigenvalues $0,2,2,4$ on the constant vector, the two opposite differences and the alternating vector. On a component of eigenvalue $k$ use $k|v+w|^2\le5|w|^2+5k|v|^2/(5-k)$. The opposite-difference contribution to the original average is $|U_J|^2+|V_J|^2$, and the alternating one $4|Z_J|^2$.

The $J$ positions have radial entries $a-2\sin s-2x_i$ and signed normal entries $-\delta(.012+2d_i)$. The common leading radius lies between $.649$ and $.706$. Consequently by (5),
$$
 \begin{split}
 |U_J|^2+|V_J|^2
 &\le 2(.706)^2-3.76n
       +2(.530)(.184^2+.172^2)+4(.476)(.092)^2\\
 &<1.081-3.76n,\\
 4|Z_J|^2
 &\le 4(.476)(.184)^2+4(2n+.729(.092))^2<.083+2.28 n .
 \end{split}
$$
The radial loss in the first line uses $8(.649-.178)>3.76$. For the normal entries their absolute means on even and odd positions have overall mean at most $.012+2m<.184$ and half difference at most $2m<.172$. The two half differences within the groups have absolute sum $2Q$. Also $|\xi_e|+|\xi_o|\le2n$. This proves the estimates, including the cross terms in the last line. The right side of (8) is therefore below
$$
     20(.086-.576n)+\frac53(1.081-3.76n)+5(.083+2.28n)<4 ,
$$
a contradiction proving (7).

## The last two scalar ranges

Take $l=1.45$ in (4), and denote the three-term expression in parentheses there by $H$. To contradict (3) it suffices to prove $H<4.336$. A common upper bound for the first two terms is
$$
 \left(1.568^2+.530 B_*^2\right)(1/1.99+1/.91)-2.85n<4.145-2.85n.
$$
This follows from (5), $2R-L>2.84$, $2(2.84)/1.99>2.85$ and $n_e^2+\zeta_e^2,n_o^2+\zeta_o^2\le B_*^2$.

First let $0\le m\le .2$. Refine that bound using the two means $d_e,d_o$ of the deficits. They are nonnegative and sum to $2m$. The squares $n_e^2,n_o^2$ are $(B_*-d_e)^2,(B_*-d_o)^2$. Relative to the preceding estimate with $.530 B_*^2$ in each term, the two changes together are bounded above by
$$
 -\frac{.530}{1.99}(4B_*m-4m^2)+\frac{.476}{.91}Q^2,
$$
since $d_e^2+d_o^2\le4m^2$. Using (5) we find
$$
 H\le4.145-2.85n-1.065m(B_*-m)+.524Q^2+
            \frac{(2n+.729Q)^2+1.904(B_*-m)^2}{1.45}.
$$
Use the smaller of the two upper bounds (6), relaxing $2.296$ to $2.30$. On each side of $n=.08/2.30$ the expression after substitution is convex in $(m,n)$. Subject to (7), $0\le m\le.2$, $0\le n\le.178$, the vertices and rational upper bounds are as follows.

| $m$ | $n$ | upper bound |
|---|---|---|
| $.086$ | $0$ | $4.335$ |
| $.2$ | $0$ | $4.289$ |
| $.046$ | $.08/2.30$ | $4.307$ |
| $.2$ | $.08/2.30$ | $4.272$ |
| $0$ | $.086/1.15$ | $4.270$ |
| $0$ | $.178$ | $4.048$ |
| $.2$ | $.178$ | $4.064$ |

For $m\ge.2$ the vector of the four signed displacements lies in the box $[-B_*,B_*]^4$ truncated by $|\bar b|\le.294$. The convex quadratic
$$
       .530(\zeta_e^2+\zeta_o^2)+1.904\bar b^2
$$
is at most $.260$ there. At uncut vertices there are either three equal signs giving $|\bar b|=.247$ and one absolute half difference $.494$, or two of each giving mean zero. At new vertices three coordinates have one common extreme value and the fourth is fixed by $|\bar b|=.294$, giving one absolute half difference $.4$ and the other zero. These are all the vertices since only one of the two truncations can be active at once. Relative to this bound the squared horizontal part in (5) costs at most $4n(.51+n)\le2.76n$ extra, by $p\sqrt{2}B_*<.51$ and the bound on $\xi$. Hence
$$
                   H<4.145-2.85n+(.260+2.76n)/1.45<4.336 .
$$
This proves the last contradiction. All elementary sine, cosine and hyperbolic sine bounds here follow by Taylor expansion through order twelve with the next-term bound for alternating series and a geometric tail for $\sinh$.
