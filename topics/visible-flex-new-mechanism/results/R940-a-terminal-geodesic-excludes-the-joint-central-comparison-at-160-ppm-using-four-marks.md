# A terminal geodesic excludes the joint central comparison at 160 ppm using four marks

**Proved.** The [input with a simultaneous central assignment](R940-simultaneous-prices-at-all-junctions-in-both-central-rectangles-of-a-half-diameter-sphere.md) requires common relative squared metric error greater than $160$ ppm, if its initial metric and four terminal first jets are retained and the terminal rolling radius is at least $.9989$. This is an open exclusion around those data. It still permits changing the physical input and in particular the initial metric on the two disks.

The joint test there allowed one common position for each unmarked point in the two rectangles. The additional information used here is that an **actual terminal minimizing geodesic** through those material points has a single tangent at every interior parameter. We use no curvature transport by a near isometry. The junction is selected after finding the geodesic, and its first coordinate in the initial body is uncertain to first order in the square root of the error. Averaging the two far routes eliminates that first-order cost.

## 1. The data

Use horizontal coordinates $(x,z)$ and suppress the common height $h$ in the four prescribed points. The notation and numerical data of the linked result are
$$
 B=2.005,\ b=1.002,\ F=2.01,\ G=.8325,\ P=1.444,\ L=2.946,\ H=1.9817,\ h=.05.
$$
As there let $R=B+b$, $D=BF$, $S=P+D+L$, $W=2H+\pi b$, $U=W-2h$. The inner and outer middle labels at height $h$ have terminal positions
$$
        I=(0,b),\qquad O=(0,-b)
$$
and both normal lines are the $z$ direction. The two outer labels on the respective arms are at arclength $m=S+b\alpha=10.12345$ from $O$ on the rim, where $\alpha=1.70$. At the terminal clocks $G,G$ they are on the caps. Write $s=\sin\alpha$, $c=-\cos\alpha$, both positive. Their positions and normal lines are
$$
     P_\pm=(\pm X,Z)+bN_\pm,\qquad N_\pm=(\pm s,c),
$$
where $X=P+D\sin G/G+L\cos G$ and $Z=D(1-\cos G)/G+L\sin G$.

For clarity the ideal initial diameter is greater than $9.9899$. Indeed take the initial right axial endpoint $E(F)$ and the farthest point from it on the circle of radius $B$ centered at $(-P,B)$. The latter lies on the actual left arc since the angle from the downward radius is $\arctan((P+E_1(F))/(E_2(F)-B))\in(0,\pi/2)\subset(0,F)$. Use opposite height extremes of the core and ball offsets along their joining line. Their separation is
$$
       \sqrt{(B+|E(F)+(P,-B)|)^2+4H^2}+2b>9.9899
$$
by the endpoint bounds in the linked article. The rolling radius $\rho=.9989$ is consequently smaller than the required tenth of the initial diameter with strict room.

Set
$$
   \epsilon=.00016,\qquad
   \gamma=\sqrt{(1+\epsilon)/(1-\epsilon)},\qquad
   M=\gamma U,\qquad \eta=(\gamma^2-1)U<.00225 .
$$
Any two metrics within the indicated relative error of a single metric give length ratios in $[1/\gamma,\gamma]$. We prove that even these length comparisons are impossible.

## 2. Location of the moving label in the initial rectangle

In the initial surface consider the **whole** central product cylinder $[-P,P]\times(\mathbb R/2W\mathbb Z)$. Use transverse arclength $a$ from $I$ through the upper meridian to $O$, which is at $a=U$. Every excursion from either end section back to itself can be shortened weakly by replacing it along the section. Indeed away from the terminal cut the transverse coordinate on the side circle is length nonincreasing, while a visit to the terminal cut and back costs at least $2(S-bF-P)>W$. The two exterior arms are disjoint. Replacing countably many excursions works by fitting each replacement into its original parameter interval at speed at most one. The resulting map is Lipschitz by comparison through the original contact points. Therefore the initial distance $I$ to $O$ is $U$, since $2W-U=U+4h>U$.

Moreover a path from $I$ to $O$ of length at most $U+\eta$ stays inside the central product. For a visit to an end section its product replacement would still visit that section and would need length at least $\sqrt{4P^2+U^2}$, by summing absolute longitudinal and transverse variation in the Euclidean product. This exceeds $U+\eta$. The shorter path must also lift with ending coordinate $a=U$ since all other lifts cost at least $U+4h$.

Take a unit-speed **terminal** minimizing geodesic $Y$ from $I$ to $O$, of length $l\in[U/\gamma,M]$. It exists by compactness and is $C^2$ in space. For a $C^2$ embedding the intrinsic metric is $C^1$, and the first variation of energy makes the momentum of a constant-speed minimizer absolutely continuous with continuous derivative once velocity is continuous. In detail, the Euler equation first gives locally bounded weak derivative of the momentum from bounded speed and the $C^1$ metric. Inversion of the metric then yields continuous velocity and the equation gives continuous acceleration. In the terminal embedding the geodesic acceleration is normal and has magnitude at most $1/\rho$.

Use its label at
$$
                             d=2.05 .
$$
The entire pulled-back path has length at most $\gamma l\le U+\eta$. Write $(x,a)$ for the initial coordinates of this label in the above lift. The two subpaths give
$$
       \gamma d-\eta\le a\le\gamma d,\qquad
       x^2\le\frac{(U+\eta)^2-U^2}{4}=m_x^2,\qquad m_x<.09 .          \tag{1}
$$
For the first bounds use $a\le\gamma d$ and $U-a\le\gamma(l-d)$. For the last use the sum of absolute longitudinal variations, at least $2|x|$, and the transverse variation at least $U$.

## 3. Height in the horizontal plane

Put $\beta(y)=\arcsin(Y'(y)\cdot e_z)$, the signed elevation of the tangent toward the $z$ direction. This angle is $1/\rho$-Lipschitz by the curvature bound, including at vertical tangent directions by spherical distance. Both endpoint values are zero. Write
$$
   f(t)=\begin{cases}1-\cos t,&0\le t\le\pi/2,\\
                      1+t-\pi/2,&t\ge\pi/2.
       \end{cases}
$$
Choose $\theta=.449$. If $\beta(d)\le\theta$, the $z$ displacement $Y_z(d)-b$ is at most
$$
       Z_1=\rho\left[2 f\left(\frac{d/\rho+\theta}{2}\right)
                                -f(\theta)\right].                  \tag{2}
$$
Indeed $\beta(y)\le\min(y/\rho,\theta+(d-y)/\rho,\pi/2)$ on the first part. Integrate the sine of that upper bound, splitting where the two linear terms agree.

If instead $\beta(d)\ge\theta$, traverse the rest backwards from $O$. The new endpoint angle is at most $-\theta$. This gives
$$
       Z_2=\rho\left[2 f\left(\frac{(M-d)/\rho-\theta}{2}\right)
                                -f(\theta)\right]-2b               \tag{3}
$$
as an upper bound on the same displacement $Y_z(d)-b$. In the integral the descending part of the angle bound extends to $-\theta$, where the primitive of sine from zero is again $1-\cos\theta$. The formula is increasing in the available length here, so we have used $M$ in place of $l$. In both cases the two straight bounds meet inside the appropriate parameter interval.

Consequently $Y_z(d)\le b+\max(Z_1,Z_2)$. Neither the other two coordinates nor the surface normal at that label were specified.

## 4. Two flexible competitors and the price of their mean

The [reproduction script](../scripts/r940_price_a_mobile_point_on_a_terminal_geodesic_by_reflected_initial_paths.js) uses two paths in the **initial** surface from the pulled-back label $(x,a)$ to $P_\pm$. On the respective straight rectangles follow straight segments to the transverse coordinate $v_0=4.9319$ at the turn. The initial transverse coordinate is $W-h-a$, so both absolute transverse changes are at most
$$
                         k=W-h-d-v_0+\eta<.082 .
$$
This follows from (1) and $(\gamma-1)d<\eta$. The first two leg lengths averaged together are at most
$$
   \tfrac12\left(\sqrt{(P-x)^2+k^2}+\sqrt{(P+x)^2+k^2}\right)
       \le\sqrt{P^2+k^2}+\frac{m_x^2 k^2}{2(P-m_x)^3}.                \tag{4}
$$
The second derivative of the norm with respect to its longitudinal argument gives the stated error. In particular the linear charge in $x$ cancels.

On the initial turn use the 17 decreasing transverse entries `turns` of the script, interpolating linearly over 16 equal angles starting at $v_0$. Use 1024 right rectangles on each part for
$$
               \sqrt{dv^2+\rho_0(v)^2d\vartheta^2},\qquad
     \rho_0(v)=B+b\cos(\min(\pi,\max(0,(v-H)/b))) .
$$
These are upper sums by monotonicity. Finish by a straight segment to the outer mark at height $h$ across longitudinal length $m-P-RF=2.63538$. Including (4), the mean initial length is less than $8.71119$, and the corresponding terminal mean is at most $8.71259$.

For the opposite bound project each terminal path from the selected point to its corresponding $P_\pm$ onto $N_\pm$. From the marked end, integration of normal rotation pays $\rho(\pi/2-1)$ beyond the projected displacement, as in the [junction bound](R940-three-initial-paths-exclude-the-half-diameter-input-even-after-every-pair-pays-both-normal-costs.md). Each path has sufficient length, since even the initial longitudinal projection from (1) to the terminal straight exceeds $P-.09+rF+2.635$ with $r=B-b$, and the length ratio is bounded. The signed projections averaged together eliminate the unknown terminal $x$ coordinate. Therefore the terminal mean is at least
$$
          b+sX+c\big(Z-b-\max(Z_1,Z_2)\big)+\rho(\pi/2-1)
                      >8.71278.                                    \tag{5}
$$
This contradicts the upper bound.

## 5. Arithmetic and stability

Running the linked JavaScript with no arguments gives

```
{"growth":100016002,"transverse":8161981,"mx":8870060,"correction":1053,"early":127003178,"late":127054538,"required":871278952,"upper":871118014,"expanded":871257404,"delta":21548}
```

The fields are scaled by $10^8$, rounding the required lower bound and final gap down and all other fields up. The SHA-256 with one final LF is `1c6645a3ac2bfbe34e12bcc4e1d49ff1a204b406e0e404aa5529f1281451a25d`. As in the linked path calculations, the degree 36 and 37 polynomials cover angles in $[0,\pi]$ here and $10^{-10}$ suffices for the sine and cosine values. The nonzero roots in the length sum exceed $.00012$, so the checked squared residual and input errors give under $10^{-10}$ per subinterval. Positive summation and all these errors together are covered by $.000004$. For the remaining operations including (4) $10^{-6}$ suffices, since $P-m_x>1.35$ and all other nonconstant root arguments are bounded away from zero. The contradiction persists with these allowances.

Finally, the proof persists if the initial lengths in the indicated material charts have uniformly small relative changes and the four final positions and normal lines are sufficiently close. Indeed one may enlarge $\gamma$ by an arbitrarily small amount for the initial identification. In (2) and (3) the initial angle at either end then differs from zero by at most the small normal-line error, giving at most that error times $M$ in the integrated bound. In (5) keep the same projection directions to retain exact cancellation and use continuity of the initial end costs. These changes preserve the strict gap, including the smooth versions sufficiently close to these data. Thus the favorable simultaneous junction tests leave a further geodesic condition for the next physical input.
