# R1672. The two far normal balls and an oblique geodesic projection

**Proved.** For the single moving disk in [R1661](R1661-four-moving-marks-on-a-single-circular-disk-and-a-deep-backing.md), the orientations at the far marks force a larger intrinsic distance after continuing both incoming geodesics. This uses only the given positions and tangent frames. The continuation need not be radial and the two continued arcs need not be symmetric.

Normalize the reach lower bound to one on a closed $C^2$ embedded surface. Take horizontal orthogonal unit vectors $e_1,e_2$ and vertical unit vector $h$. With $\sigma_1=1,\sigma_2=-1$ suppose the marks, incoming unit geodesic tangents and a choice of unit normals are
$$
 P_j=A e_j+\sigma_j Z h,\quad
 E_j=-c_j e_j+\sigma_j w_j h,\quad
 N_j=\sigma_j w_j e_j+c_jh,\quad
 w_j=\sqrt{1-c_j^2}.
 \tag{1}
$$
Use $A\ge2.5$, $Z\ge1$. Continue from $P_j$ along $E_j$ for arbitrary lengths $s_j\in[.75,1.04]$. Then the **intrinsic distance** of the two new endpoints is greater than
$$
 .905 A+1.536 Z+G_1+G_2 .
 \tag{2}
$$
Choose the entries independently.

| upper bound for $\lvert c_j\rvert$ | $G_j$ |
|---|---|
| $.16$ | $.352$ |
| $.20$ | $.315$ |
| $.25$ | $.268$ |
| $.28$ | $.268$ |
| $.31$ | $.208$ |

In particular $|c_j|\le.28$ and $A\ge2.717$ give distance greater than $4.53$. Already $A\ge2.65$ suffices for $4.47$ at that tilt. At $|c_j|\le.16$, $A\ge2.74$ gives distance greater than $4.719$. With four alternating marks the bounds apply simultaneously to all adjacent pairs. If the corresponding near configuration is isometric, the intrinsic distances are preserved. Under a length comparison factor $B\ge1$ in both directions divide these lower bounds by $B$ for the same material endpoints.

## Projecting the first meridian

Here is an independent way to obtain the horizontal input. A unit-speed geodesic starts at radius $d$ in the horizontal plane, with horizontal tangent pointing towards the axis. At length $T$ its vertical change has magnitude at least one. Then $T\ge\pi/2$ by the turning bound, and for any $0<\psi<\pi/2$ its endpoint has horizontal radius at least
$$
 d-\frac{T-\psi}{\cos\psi} .
 \tag{3}
$$
Indeed the projection of the tangent on the direction inclined through $\psi$ from its initial tangent towards the signed vertical is at most $\cos(\max(\psi-t,0))$ up to length $t$. Thus if $H$ is the displacement along the initial tangent, $\cos\psi\,H+\sin\psi\le\sin\psi+T-\psi$. This gives (3). For $T>\pi/2$ the optimal $\psi$ solves $\psi+\cot\psi=T$, with the limiting choice $\psi=\pi/2$ if $T=\pi/2$.

If $d\le4$ and $T=d-a$, where $a$ is the radius of the straight incoming axes on that latitude, the right side of (3) decreases with $d$. Thus $a\ge2.34$ gives $A>2.779$ by $\psi=.96$ and $a\ge2.295$ gives $A>2.704$ by $\psi=.90$. Even $a\ge2.255$ gives $A>2.643$ by $\psi=.84$, hence distance greater than $4.46$ if $|c_j|\le.28$. This calculation concerns the initial horizontal radius of each far mark. The alignment and tilt in (1) are separate inputs.

## The transverse displacement of a geodesic

Let a unit geodesic from $P$ have tangent $E(t)$, parallel orthogonal tangent $T(t)$, and unit normal $U(t)$. Set $E=E(0),T=T(0),U=U(0)$. Write the displacement at distance $s$ as
$$
 aE+b_1 U+zT .
$$
Reach at least one bounds the operator norm of the shape operator by one, by tangent balls and second order Taylor expansion. In the parallel frame
$$
 E'=lU,\quad T'=mU,\quad U'=-lE-mT,\qquad l^2+m^2\le1 .
$$
Thus $|U(t)\cdot T|\le |T(t)-T|\le\int_0^t|m|$. It follows that
$$
 |E(t)\cdot T|\le\int_0^t |l(x)|\int_0^x |m(y)|\,dy\,dx
 \le\frac{2t}{\pi}\|l\|_2\|m\|_2\le\frac{t^2}{\pi}
$$
with both norms taken on $[0,t]$. The middle inequality follows by Cauchy-Schwarz and $\|f\|_2\le(2t/\pi)\|f'\|_2$ for $f(0)=0$. To see this last inequality expand the integral of $(f'-\omega\cot(\omega x)f)^2$ with $\omega=\pi/(2t)$ and integrate by parts. The endpoint terms vanish for $f(x)=\int_0^x|m|$. Consequently
$$
 |z|\le s^3/(3\pi)<.120 \qquad (s\le1.04).
 \tag{4}
$$

We also have $a\ge\sin s$ and
$$
 (a-\sin s)^2+b_1^2+z^2\le(1-\cos s)^2 .
 \tag{5}
$$
The first follows by integrating the tangent projection. For the second use the directional ball of R1661 with $\lambda=\sin s$, allowed since $s\le\pi/2$. Directly, the support bound for a direction of initial cosine $q\le\cos s$ is $q\sin s+\sqrt{1-q^2}(1-\cos s)$. For $q\ge\cos s$ it is $s-\arccos q+\sqrt{1-q^2}$, with derivative at most $\tan(s/2)\le\sin s$. Subtract $q\sin s$ in both cases to obtain (5).

## The two missing parts of a straight chord

Put $x=.64,\ y=\sqrt{1-x^2},\ H=x/\sqrt2$ and $d_j=H(e_j-e_{3-j})+\sigma_j yh$. These unit directions are opposite. Use $U_j=-\sigma_j N_j$ and ball centre $C_j=P_j+U_j$. Write
$$
 q=d_j\cdot E_j=yw_j-Hc_j,\quad
 b=-d_j\cdot U_j=Hw_j+yc_j,\qquad |d_j\cdot T|=H .
$$
For each endpoint $X$ let $u=d_j\cdot(X-C_j)$ and $v$ be the transverse distance of $X-C_j$ to the $d_j$ axis. We first take $-.02\le c_j\le.31$, so $q>.590$ and $b>.436$. By (4) and (5),
$$
 \begin{split}
 u&\ge qa+b(1-b_1)-.453(.120)>0,\\
 u^2+v^2&\le1+2\sin s(a-\sin s)+2(1-\cos s-b_1).
 \end{split}
 \tag{6}
$$
Both bracketed excesses are nonnegative. Any path on the surface to the plane through $C_j$ perpendicular to $d_j$ must meet that plane outside the open unit disk about $C_j$ by the tangent ball property. Its length is therefore at least
$$
 \sqrt{u^2+(1-v)_+^2}\ \ge\ \sqrt{1-.36^2}\,u+.36(1-v).
$$
Use $v\le(.60^2+u^2+v^2-2(.80)u+.80^2)/1.20$ and (6). Setting $\alpha=\sqrt{1-.36^2}+.48$, the lower bound for this length minus $b$ becomes
$$
 \alpha u-.24-b-.6\big[\sin s(a-\sin s)+1-\cos s-b_1\big].
$$
The coefficients of the two excesses after inserting the bound for $u$ are nonnegative since $\alpha q>.6\sin s$ and $\alpha b>.6$. A lower bound for the gain is thus
$$
 \alpha(q\sin s+b\cos s-.453(.120))-.24-b .
 \tag{7}
$$
The minimum is at an endpoint in $s$ by concavity. For the five table rows respectively use $q>(.685,.661,.630,.610,.590)$ and $b<(.571,.598,.631,.650,.669)$ in the sense of the corresponding entries. At $s=.75$ the coefficient of $b$ is positive, so instead use $b>.436$. All rows except $.28$ follow by substitution with $\alpha>1.4129$, $\sin(.75)>.6816$, $\cos(.75)>.7316$, $\sin(1.04)>.8624$, $\cos(1.04)>.5062$. These trigonometric inequalities and those used in (3) follow from the alternating series through order ten and the next term.

For $-.31\le c_j<-.02$ one has $q>.777$ and $b>0$. The projection of the displacement on $d_j$ is at least $q\sin s-\sqrt{1-q^2}(1-\cos s)>.352$ by (5), checking both endpoints again. This gives $u>b+.352$ directly and suffices for all rows.

## The range $.25\le c_j\le .28$

Here a path must also go around the part of the ball *before* the central plane. Write $R=\sqrt{u^2+v^2}\ge1$. We have
$$
 u\ge .80+.63(R^2-1)/2 .
 \tag{8}
$$
Indeed in (6), $q\ge.610>.63\sin s$ and $b\ge.630$. Thus it suffices to check $q\sin s+b\cos s-.453(.120)>.80$. This is concave separately in $s$ and in $c_j$, and follows at the four corners using $(q,b)>(.630,.630)$ at $.25$ and $(q,b)>(.610,.649)$ at $.28$ componentwise. If $v\ge1$, then (8) implies $u\ge.80+.315u^2>1$ using $u\ge.80$. This gives the gain at once.

For $v<1$ the distance on the surface to the central plane is bounded below by
$$
 f(u,v)=\arcsin(u/R)+\sqrt{R^2-1}-\arccos(1/R).
$$
Indeed projection to the axial coordinate and transverse radius does not increase lengths. On $u\ge0,R\ge1$ extend $f$ by $u$ for $v\ge1$. The two definitions match at $v=1$. In polar coordinates the angular derivative on $v<1$ is one in absolute value, and the radial derivative is $\sqrt{R^2-1}/R$, giving gradient of norm one. The formula is continuous to the bounding circle with the same tangential estimate. Its value is zero on $u=0,R\ge1$, proving the lower bound by integrating up to the first encounter with the plane.

Write $\delta=R-1$. The radial term is at least $(2\sqrt2/3)\delta^{3/2}/R$ by integrating its derivative. By (8), $u/R\ge.80-.17\delta/R$. Use the tangent inequality for arcsine at $.80$ to conclude
$$
 f\ge\arcsin(.80)+\frac{(2\sqrt2/3)\delta^{3/2}-(.17)(5/3)\delta}{R}>.923 .
$$
The numerator is greater than $-.0039$ by minimizing a cubic in $\sqrt\delta$, and $\arcsin(.80)>.927$. Subtracting $b<.650$ proves the required $.268$ throughout this range.

Finally, the two parallel planes are in order, with separation
$$
 x\sqrt2\,A+2yZ-b_{\rm first}-b_{\rm second}>0.
$$
Any path between the continued points must reach the first plane and then the second. The two terminal portions have respective lower bounds $b_j+G_j$ by the preceding estimates, and the middle portion costs at least the plane separation. Adding proves (2). The extra length uses both empty normal balls at the measured marks, without any hypothesis on the second form farther in.

## The full $[2.20,2.375]$ interval of straight axes at one continuation length

Under the assumptions of (3) take $d\le4,\ T=d-a,\ a\ge2.20$, and $s_1=s_2=1.030$. Suppose the two tilts in (1) have the same value $c$ with $|c|\le.28$. Then the intrinsic distance is greater than $4.422$. Indeed (3) with $\psi=.77$ gives $A\ge4-1.03/\cos(.77)>2.565$. For $c\le.20$ use the $.20$ row of (2), also valid for all the negative values here by the direct projection estimate.

For $.20\le c\le.28$ use the same argument with $x=.54$, $y=\sqrt{1-x^2}$. Then $H<.382$, and the bound in (4) improves to $.116$. At the endpoints of the tilt interval respectively $(q,b)>(.748,.542)$ and $(q,b)>(.701,.602)$, with $b<.603$ throughout. Substitution with $\sin(1.03)>.8572$, $\cos(1.03)>.5148$ gives
$$
 u\ge .865+.54(R^2-1)/2
$$
by the same concavity argument as for (8). For $v\ge1$ this gives $u>1.06$. Otherwise $u/R\ge.865-.325\delta/R$. Use the arcsine tangent at $.865$ with slope less than $2$ to get
$$
 f\ge\arcsin(.865)+\frac{(2\sqrt2/3)\delta^{3/2}-.65\delta}{R}>1.045-.046.
$$
The last bound uses the minimum of the numerator and $\sin(1.045)<.865$. Thus each gain is greater than $.396$ and the distance is greater than $.7636(2.565)+1.683+2(.396)>4.422$.

In particular, assume that the four far marks have a common tilt in this interval of absolute values and the same radial entry length $T$, with $Z\ge1$. If an isometric second placement gives the straight axes of [R1673](R1673-four-continued-rays-separated-by-their-whole-tangent-disks.md) at $2.20\le a\le2.375$, their length $1.030$ continuations would have all four adjacent intrinsic distances greater than $4.422$. The exclusion in that result applies. This uses geodesic correspondence, for example with a common $C^2$ metric. The interval of shorter entries with $a>2.375$ and different near configurations need separate analysis.
