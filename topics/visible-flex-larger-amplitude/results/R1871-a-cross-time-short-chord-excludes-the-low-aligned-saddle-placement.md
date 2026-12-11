# A cross-time short chord excludes the low aligned saddle placement

**Status.** Proved. No completion of the specified low belt and disk images has both a fixed material metric and terminal reach at least one tenth of its initial diameter. In fact its terminal reach would have to be below $.54$, less than $.064D_0$. The contradiction uses the full surface distance between two specified hard components. It allows arbitrary free shoulders and arbitrary time-dependent material clock on the saddle rim. The positive-width isometric strips of R1867 and the earlier hard rolling results remain valid as partial constructions.

## Two true port positions

Use $d=6.54$, $w=1.04$, $\epsilon=.0002$, $R=6/5$, $k=\sin\gamma$, $h=\cos\gamma$, $c=1/\sqrt{1+k^2}$, $s=kc$, $B=\arccos(h/\sqrt2)$ and $S=B+\epsilon/2$. Let $M$ be the terminal integral on one smoothed turn from R1777. The profile equals its circular arc up to $B-\epsilon/2$, and the remaining integration interval has length $\epsilon$ with nonnegative cosine. Thus $M\ge\sin(B-\epsilon/2)\ge\sin B-.0001$. Also $\sqrt2 c\sin B=1$.

At the material upper belt point $P$ with $X=0,Y=w$, the actual position is
$$
 P=(0,-r_B,Z+hw),\quad
 r_B=A-kw,\quad A=3.27-h^2cS+\sqrt2 Mc h,\quad
 Z=-s h S+\sqrt2 M s.
$$
The opposite belt label at $X=2d,Y=w$ has the same vertical coordinate and opposite horizontal one. Initially $k=-.7$, $h^2=.51$, $.71<h<.715$, $c<.82$. Here $B<1.1$: the alternating cosine series gives $\cos(1.1)\le1-1.1^2/2+1.1^4/24<.5<h/\sqrt2$. Hence $S<1.101$. The preceding lower bound for $M$ gives $\sqrt2 Mc h> .71-.0002$. It follows, using only finite decimal rationals, that
$$
 r_B>3.27+.728-.51(.82)(1.101)+.71-.0002>4.24,
 \qquad D_0\ge2r_B>8.48 .                                    \tag{1}
$$

The aligned upper disk is the graph in Cartesian material coordinates
$$
 F=(I_a(x),I_b(y),H+(ax^2+by^2)/2),\quad
 I_d(z)=\int_0^z\sqrt{1-(1/36+d^2)v^2}\,dv,\quad
 x^2+y^2\le R^2,\quad ab=-1/36 .
$$
Its entire horizontal projection lies in radius $R$, since $|I_d(z)|\le |z|$. Therefore initially the Euclidean distance from $P$ to **every** disk material point exceeds $4.24-1.2=3.04$. This argument does not depend on the initial height or disk clock.

At the terminal time $k=1$, $h=0$, $c=s=1/\sqrt2$, $B=\pi/2$ and $a=2/9,\ b=-1/8$. Exactly $P=(0,-2.23,M)$. With the specified low height $H=1.22+h(S/\sqrt2+1.044)+M-\sin B$, take the physical disk rim point $Q$ with $x=0,y=-R$. Then
$$
 Q=(0,-I_{-1/8}(R),M+.13),\quad
 I_{-1/8}(R)\ge R\sqrt{1-(1/36+1/64)R^2}
                    =3\sqrt{15}/10>1.16 .
$$
Thus
$$
 d=|P-Q|<\sqrt{1.07^2+.13^2}<1.08 .                         \tag{2}
$$
If the material clock rotates the disk, choose whichever material rim label occupies that physical point at the terminal phase. Its initial distance from the same belt material point still exceeds $3.04$. The fixed intrinsic distance $D_g(P,Q)$ would therefore exceed $3.04$ in both states.

## Applying reach to the whole closed surface

For a closed Euclidean set of reach at least $r$, any two points of Euclidean distance $d<2r$ have intrinsic length distance at most $2r\arcsin(d/(2r))$. This applies to the shortest-path metric of the entire image and requires no choice of mirror meridian. It is the metric distortion theorem of J.-D. Boissonnat, A. Lieutier and M. Wintraecken, *The reach, metric distortion, geodesic convexity and the variation of tangent spaces*, Theorem 1 and Lemma 3, [journal article](https://doi.org/10.1007/s41468-019-00029-8). The present compact $C^2$ embedded surface is a closed set and its Riemannian distance equals this intrinsic length distance. If its terminal reach exceeded $d/2$, choose $r>d/2$ arbitrarily close to $d/2$ and below the reach. The distortion bound would imply $D_g(P,Q)\le\pi d/2<1.70$, using $\pi<22/7$. This contradicts the initial bound. Therefore
$$
 \operatorname{reach}(F_1)\le |P_1-Q_1|/2<.54<.064D_0 .       \tag{3}
$$

There is also a short elementary contradiction at the required threshold. Suppose the reach is at least $.84$, weaker than $.1D_0$. On the closed $a$-tube, $0\le a<.84$, the nearest point map has Lipschitz constant at most $(1-a/.84)^{-1}$. Indeed write $x=p+n,\ y=q+m$ with $p,q$ their closest points and $|n|,|m|\le a$. The empty tangent balls of radius $.84$ give $n\cdot(q-p)\le a|q-p|^2/(2\cdot.84)$ and $m\cdot(p-q)$ bounded the same way. Dotting $x-y$ with $p-q$ proves the assertion. The straight chord from $P$ to $Q$ lies in the tube at distance bounded by its distance to the nearer endpoint. Its outer two quarters have distance at most $d/4$ and its inner two at most $d/2$. The projected chord is a surface path of length at most
$$
 \frac{d/2}{1-d/(4\cdot.84)}+\frac{d/2}{1-d/(2\cdot.84)}
 < .54\left(\frac{.84}{.57}+\frac{.84}{.30}\right)<2.32 .
$$
This gives the contradiction without the sharp arc estimate. Even a terminal length lower comparison by a factor greater than $2.32/3.04$ relative to the initial metric rules out this placement under the same reach assumption.

## A necessary height range for a replacement input

Keep the same aligned disk and horizontal center but allow a different terminal height. The initial bound (1) and the $3.04$ bound are independent of that height. At target reach take $r=.848$. If the chosen terminal rim point were at distance less than $1.696$, the full intrinsic distance would be at most $\pi(.848)<3.04$. Thus necessarily
$$
 (2.23-I_{-1/8}(R))^2+(H_1-.09-M)^2\ge1.696^2 .
$$
For an upper placement with $H_1\ge1.16$, the vertical difference is positive, since $M\le1.0002$. Using $M>.9998$ and $2.23-I_{-1/8}(R)<1.07$ yields
$$
 H_1>M+.09+\sqrt{1.696^2-1.07^2}>2.40 .                     \tag{4}
$$
The strict terminal threshold here uses only the initial hard belt diameter and one real terminal saddle direction. It does not assert that satisfying this one inequality produces an isometric motion. For instance the distinct high placements of R1801 have adequate separation for this pair; their free metric and quantitative free reach require new work. Results and numerical words on the original low placement cannot be counted as results on the raised arrangement.