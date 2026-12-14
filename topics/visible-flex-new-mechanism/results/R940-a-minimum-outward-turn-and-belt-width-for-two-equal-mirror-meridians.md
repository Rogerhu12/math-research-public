# A minimum outward turn and belt width for two equal mirror meridians

**Proved for the indicated three-mirror geometry.** Suppose the two vertical quarter meridians of an initial embedded sphere are to have equal lengths in the comparison metric. This includes a rotational comparison with the given material meridians, and a comparison invariant under their exchange. The relative Gram tolerance in this result can be as large as $.001$.

Assume the following conditions.

* The $C^2$ sphere has the three coordinate reflection symmetries, diameter $D$, and reach at least $.1D$. Its positive axis intercepts are $(X,0,0),(0,Y,0),(0,0,Z)$. Use the usual single simple mirror sections, each cut by its two axes into four congruent arcs lying in their respective quadrants. Assume $X-Y\ge .30D$.
* On the short-axis meridian from $(Y,0)$ to $(0,Z)$ in the $yz$ plane the tangent turns first outward and then inward. More precisely, in the notation below its angle $\alpha$ first decreases from $0$ to $-A$ and then increases to $\pi/2$, with weak monotonicities permitted. No monotonicity is needed on the long-axis meridian.

Then the short-axis meridian must satisfy
$$
           A>.20,\qquad
   \operatorname{length}\{\alpha'<0\}>.020D.
$$
Angles are in radians and the derivative is in arclength. Below we also give bounds depending on $X,Y,Z$ and the actual reach. The explicit [two positive caps with a single negative belt](./R940-positive-curvature-on-two-whole-caps-with-a-single-negative-belt-and-unequal-polar-curvatures.md) have an initial relative error **greater than .715** for every comparison giving the two meridians equal lengths.

The half-chord difference is a particular method of obtaining a large displacement in an axis-exchanging motion. We do not infer the half-chord condition from a displacement threshold. General material changes need not preserve the named arcs. The result allows a wider negative belt or other turning patterns and gives no obstruction to a comparison assigning unequal lengths to these arcs.

## Angle convention and curvature signs

Write $L_X,L_Y$ for the two physical arclengths. In either vertical plane, from waist to pole take
$$
 T(\alpha)=(-\sin\alpha,\cos\alpha),\qquad n(\alpha)=(\cos\alpha,\sin\alpha).
$$
The outward surface normal on the arc is $n$. Indeed the reflection fixes this normal, so it lies in the plane, and the section has its outward normal on the positive coordinate axis at the first endpoint. The lifted turning angle starts at $0$ and ends at $\pi/2$ by the turning theorem on the simple closed planar section and its two symmetries. Each quarter contributes the same signed turn when the boundary orientation is used on all four quarters.

The signed rate $\alpha'$ is a principal curvature in the convention $dn=S\,dX$. The mirror diagonalizes $S$ along the section. In particular the turning assumption holds if on the short-axis meridian there is a connected initial region of negative Gaussian curvature, a single change to positive curvature followed by a positive cap, and the other principal curvature at the waist is positive. The meridional rate starts negative, remains negative until the sign change and must be positive on the cap by the total turn. In this case the lower bound on length applies to the meridian crossing of the negative belt in **one** hemisphere. The proof below uses just the turning assumption.

## Inner centers and a first necessary inequality

Take $0<R\le {\rm reach}$ and put $P=D/2-R$, $x=X-R$, $y=Y-R$, $z=Z-R$, $H=\pi/2$. The three lower-case intercepts are nonnegative since opposite axis points have opposite normals and their open normal segments of length $R$ cannot meet. Central symmetry puts the body in the ball of radius $D/2$ about zero. Every inward tangent ball of radius $R$ is contained in the body, by first using smaller radii and passing to the limit. Thus the plane curve of centers
$$
        c=\gamma-Rn,\qquad c'=(1-R\alpha')T
$$
stays within the disk of radius $P$. Here $\gamma$ is the physical meridian. Since $|\alpha'|\le1/R$, the center curve has length $L-RH$ even if stationary on subintervals. The chord on the long-axis side gives
$$
             L_X\ge RH+\sqrt{x^2+z^2}.                         \tag{1}
$$
If $A<\pi/2$, let $q=(1+\sin A)/\cos A$. For $-A\le\alpha\le H$ one has $(-1,q)\cdot T(\alpha)\ge1$, with equality at both ends. On the descending part $1-R\alpha'\ge 2R(-\alpha')$. Integrating the excess of the projection over length gives
$$
 L_Y-RH\le U_0(A)=y+qz-2R(q-1-A).                              \tag{2}
$$
In fact the excess on that part alone is at least
$$
  2R\int_{-A}^0 (\sin\alpha+q\cos\alpha-1)\,d\alpha
       =2R(q-1-A).
$$
With exact equality of meridian lengths and $A=0$ we get $\sqrt{x^2+z^2}\le y+z$. For $X>Y$ this requires $y>0$ and
$$
            Z\ge X+\frac{(X-Y)^2}{2(Y-R)} .
$$
At $R=.1D$ and $X-Y\ge .30D$ the right hand side is at least $.95D$ by minimizing $Y+.30D+.045D^2/(Y-.1D)$ over $.1D<Y\le .20D$.

## Using the intermediate centers inside the diameter ball

Fix $0<B<H$ and put
$$
 t=\tan((B+A)/2),\quad u=\tan((H-B)/2),\quad
 h=T(B)+t n(B)=(-a,b),\quad j=T(B)-u n(B)=(-1,u).
$$
Then $h\cdot T\ge1$ on $[-A,B]$ and $j\cdot T\ge1$ on $[B,H]$. In each case the vector is the unit tangent at the midpoint of the angle interval divided by the cosine of the half-width. Split the short-axis center curve at a point $c_B$ where the increasing angle reaches $B$. The intermediate contribution in the projection sum is $(h-j)\cdot c_B\le (t+u)P$. Subtracting the descending excess again gives
$$
 \begin{aligned}
 L_Y-RH&\le U_B(A)=a y+u z+(t+u)P-2R I_B(A),\\
 I_B(A)&=\int_{-A}^{0}(h\cdot T(\alpha)-1)\,d\alpha
       =b\sin A-a(1-\cos A)-A .                                 \tag{3}
 \end{aligned}
$$
There is one sign convention to note here. The first component of $h$ is $-a$, so $h\cdot T=a\sin\alpha+b\cos\alpha$.

For the numerical conclusion divide all lengths by $D$ and take $R=.1$, $P=.4$, so $0\le y\le .1$. Suppose $0\le A\le .20$, and take $B=1.13$. The split bound is increasing since
$$
   U'_B=t'\big[P-y\cos B-2R(\cos B-\cos(B+A))\big]>0.
$$
For (2) we have $U_0'=q'(z-2R)+2R$. If $z<.2$ this need not be positive. In that case we could discard the excess entirely and use
$$
 L_Y-RH\le y+q(.20)z,\qquad
 \sqrt{x^2+z^2}\ge\sqrt{(y+.30)^2+z^2}.
$$
The difference between the latter square root and $y+q(.20)z$ decreases in $y,z$ and remains above $.10$ at $(.1,.2)$. This already contradicts $L_X\le 1.001002 L_Y$.

For $z\ge .2$, both bounds may be evaluated at $.20$. Their convex combination gives
$$
 \begin{aligned}
 L_Y-RH&\le .448 U_0(.20)+.552 U_{1.13}(.20)\\
       &< .76256 y+.67160 z+.21897 .
 \end{aligned}
$$
For example, the values of $(q,t,u,a,b)$ are within $.00000001$ of $(1.22304888,.78414788,.22403753,.56984780,1.13585271)$. These bounds follow by writing tangents as ratios of sine and cosine and using their Taylor polynomials through degree 16 with error bounded by the first omitted term, with $3.14159265358<\pi<3.14159265360$.

Since $.7402^2+.6723^2<1$, (1) gives
$$
 L_X\ge RH+.7402(y+.30)+.6723z.
$$
Subtracting $1.001002$ times the upper bound on $L_Y$ leaves more than $.0004$ over the rectangle $0\le y\le .1,\ 0\le z\le .4$, by direct substitution of its endpoints. A common comparison length and relative Gram tolerance $\epsilon\le .001$ require
$$
        L_X\le\sqrt{(1+\epsilon)/(1-\epsilon)}\,L_Y
                     <1.001002 L_Y.
$$
This contradiction proves $A>.20$, and integrating $|\alpha'|\le 1/R$ proves the length claim.

## Evaluation for the explicitly curved caps

Take the initial sphere of the linked proof. In its units $R=.287$, $X>1.344$, $Y<.42751$ by the [waist estimates](./R940-explicit-closed-caps-and-both-flat-poles-in-a-large-three-mirror-motion.md#turns-and-half-chords), and $Z\le .001+.303+.303(\pi/2)(.01)/.99<.309$. The polar map fixes the center and the waist correction leaves all three intercepts unchanged.

The unique change of curvature sign on the short meridian occurs by original meridian coordinate $.0015$. Its physical speed in that coordinate is below $1.001$ there. Indeed that axis has $q=\theta-\phi=0$ in the notation of the waist proof, and the added velocity is bounded by $.0002(1.362)$. The planar waist curvature is positive. Thus the descending angle has size $A<.00151/.287<.0053$. Equations (1) and (2) imply
$$
         L_X>1.5078,\qquad L_Y<.6135,\qquad
         \epsilon\ge\frac{L_X^2-L_Y^2}{L_X^2+L_Y^2}>.715.
$$
This last obstruction concerns the unchanged initial geometry and the specified comparison of arcs. An optimization changing the actual meridians needs a new evaluation.

## Synchronized meridians with ordered turns

**Stronger necessary conditions under additional hypotheses, allowing finite metric error.** Continue with the three mirrors, $X-Y\ge .30D$, $R=.1D$, and suppose the metric restriction of the comparison to the two named meridians agrees pointwise under a fixed orientation-preserving identification, not just in total length. Use its common arclength as parameter. Assume relative Gram error at most $.001$. There is one common division into belt and cap, with the following properties of the **physical** angles in this parameter.

* On the belt both angles are nonincreasing from zero, with $\alpha_X-\alpha_Y$ nondecreasing.
* On the cap both are nondecreasing to $H$, with $\alpha_X-\alpha_Y$ nonincreasing.

If $d_X,d_Y$ denote the actual physical lengths of the two belt arcs in this hemisphere, then
$$
                         d_Y>.072D,\qquad X<.490D.                \tag{4}
$$
Thus, even allowing other meridian profiles, the axis half-chords and diameter of the explicit initial cap above are incompatible with this class. Indeed $X>1.344$ and $D<2.724$ there. The assumptions have to be checked separately after any physical change.

For an exact isometry in the rotational setting, the cap ordering of the rates follows, for example, where the [mixed-curvature sign theorem](./R940-a-one-sign-mixed-curvature-forces-the-mirror-order-on-the-entire-positive-cap.md) applies, with the short mirror in its stated position. The belt ordering remains a separate requirement. Small Gram error alone does not preserve these curvature inequalities. In particular (4) does not rule out the possibility of changing the order.

### The cost of a long-axis outward excursion

Scale $D$ to one, $R=.1$, $P=.4$. The physical speeds $v_X,v_Y$ in the common parameter lie in $[\sqrt{1-.001},\sqrt{1+.001}]$. Write $\Lambda=\sqrt{1.001/.999}<1.001002$. In the belt measure physical arclength $s$ along the long-axis meridian and write $\beta=-\alpha_X$. For $s\le .1$ one has $0\le\beta(s)\le1$. The inward center satisfies
$$
 \begin{aligned}
 c(s)\cdot T(-\beta(s))
 &=x\sin\beta(s)+\int_0^s (1+R\beta'(r))
                    \cos(\beta(s)-\beta(r))\,dr\\
 &\ge X\sin\beta(s)+s\cos\beta(s)\ge s .
 \end{aligned}
$$
The last inequality follows from $X\ge .4$ and $s\tan(\beta(s)/2)\le X$. Since $c'=(1+R\beta')T$, this yields
$$
             x^2+\min(d_X,.1)^2\le P^2.                         \tag{5}
$$
In particular if $X\ge.490$ then $d_Y\le\Lambda d_X<.089$. We shall obtain contradictions under either of two hypotheses, $d_Y\le .072$ or $X\ge .490$. In both cases $d_Y<.089$, so all negative angles have modulus at most $.89$. Equation (2), dropping its subtracted term and using $q(.89)<2.83$, gives $L_Y<1.39$. Hence the total mismatch of the physical speeds satisfies
$$
          \int |v_X-v_Y|\le(\Lambda-1)L_Y<.00142.               \tag{6}
$$

### Two means with the same turning variable

Identify the two meridian planes by their outward horizontal and upward coordinates. Use common parameter $r$ with positions $p_X,p_Y$, midpoint $m=(p_X+p_Y)/2$ and difference $\Delta=p_X-p_Y$. Write
$$
 \theta=(\alpha_X+\alpha_Y)/2,\qquad
 w=(\alpha_X-\alpha_Y)/2,\qquad t=\tan w,\qquad
 W=\max w,\qquad T_*=\tan W.
$$
Here $0\le w\le W\le d_Y/(2R)<.445$. With $J(u,v)=(-v,u)$, direct differentiation gives the exact identity
$$
      \Delta'=2tJm'+(v_X-v_Y)\frac{T(\theta)}{\cos w}.            \tag{7}
$$
Primes in (7) use $r$. The endpoints have $t=0$, $\Delta(0)=(g,0)$ with $g=X-Y$, and $\Delta$ vanishes at the pole. Thus by integration by parts
$$
 \left| \int_{\rm cap}m\,(-dt)-
        \int_{\rm belt}m\,dt -(0,g/2)\right|
                    \le .00071\sec W .                          \tag{8}
$$
The measures in the two integrals are nonnegative and each has mass $T_*$. Flat intervals cause no difficulty. On the cap the midpoint differs from the average of the two inward centers by $R\cos w\,n(\theta)$. Consequently
$$
      \left|\int_{\rm cap}m\,(-dt)\right|
               \le P T_*+R\operatorname{asinh} T_*.             \tag{9}
$$

On the belt write $-\alpha_X=\beta,\ -\alpha_Y=\beta+2w$. At every current location the horizontal coordinate of $p_X$ is at least $X$. That of $p_Y$ is at least $Y+R(1-\cos(2w))$ by integrating the outward velocity with the curvature bound. Thus
$$
              m_1\ge(X+Y)/2+R\sin^2 w .
$$
For an angle increasing from zero to $b$ with rate at most $1/R$ in physical arclength, its accumulated vertical height at length $s$ is at least $R\sin b+(s-Rb)\cos b$ when $b\le\pi/2$. Indeed the integrand $\cos\beta-\cos b$ is nonnegative all along, so it can be integrated against $R\,d\beta$ instead of arclength for a lower bound. The lengths already traversed satisfy $s_Y\ge R(\beta+2w)$ and $s_X\ge s_Y/\Lambda$. Therefore
$$
 2m_2\ge R[\sin\beta+2w\cos\beta+\sin(\beta+2w)]-.00016.
$$
The speed loss is at most $R(1-1/\Lambda)(\pi/2)<.00016$. For fixed $w$ the bracket is nondecreasing in $\beta$ up to $\beta+2w=\pi/2$, because $\cos\beta\ge(\pi/2-\beta)\sin\beta$. It follows that
$$
       m_2\ge R(w+\sin w\cos w)-.00008.
$$
Integration in $t$ gives
$$
 \int_{\rm belt}m\,dt\ \ge\
 \left( \frac{X+Y}{2}T_*+R(T_*-W),\
                        RWT_*-.00008T_*\right)                 \tag{10}
$$
componentwise. In fact the two elementary primitives are $t-\arctan t$ and $t\arctan t$. At exact equality of speeds both numerical loss terms in (8) and (10) are zero. In that case for any belt with $\beta+2w\le\pi/2$ the resulting test is
$$
 \left[\frac{X+Y}2 + R\left(1-\frac{W}{T_*}\right)\right]^2+
 \left[\frac{g}{2T_*}+RW\right]^2
 \le\left[P+R\,\frac{\operatorname{asinh}T_*}{T_*}\right]^2 .
$$
Here $T_*=0$ is already impossible by (8). This last test also holds in unscaled units by homogeneity.

### Two explicit separating directions

Test (8)–(10) against $(a,b)$ with nonnegative entries and $a^2+b^2\le1$. In each row of the following table, $X\ge X_0,\ W\le W_0$. The first row uses $X\ge Y+.30\ge .40$. The second uses (5).

| Hypothesis | $X_0$ | $W_0$ | $a$ | $b$ |
|---|---|---|---|---|
| $d_Y\le .072$ | .40 | .36 | .5 | .866 |
| $X\ge .490$ | .49 | .445 | .695 | .719 |

In both cases $b>aT_*$. Use $(X+Y)/2=X-g/2$ and minimize the resulting expression at $X=X_0,\ g=.30$. Necessarily $F(W)\le0$ where
$$
 \begin{aligned}
 F(W)={}&[a(X_0-.15+R)-P]\tan W-aRW\\
        &+b[.15+RW\tan W-.00008\tan W]\\
        &-R\,\operatorname{asinh}(\tan W)-.00071\sec W .
 \end{aligned}
$$
But $F'(W)\cos^2 W\le a(X_0-.15+R)+2bRW_0-P<0$ in both rows. Direct evaluation at $W_0$ gives $F(W_0)>.00135$ and $F(W_0)>.00039$ respectively. For these decimals one may enclose sine and cosine as before and use $\operatorname{asinh}(\tan W)=\operatorname{atanh}(\sin W)$, summing the first 15 positive terms of the latter series and bounding the tail by $\sin^{31}W/[31(1-\sin^2 W)]$. Both contradictions prove (4).

## Testing a proposed constant negative belt before solving for the cap

Here is a direct upper bound for the outward turn from a full initial curvature profile. It keeps the actual characteristic feet. Use a smooth exact realization on a belt of metric
$$
       dy^2+J(y)^2 ds^2,\qquad J(y)=\cosh(ky),\quad k>0,
$$
with the three mirrors, physical waist arclength $s$ and positive waist rate $a_0(s)$. The mixed curvature vanishes on the waist by reflection. Write $L$ for the waist quarter-length, $R$ for the reach lower bound and $d$ for the proposed belt depth. For $0\le y\le d$ define
$$
 C(y)=ky+L(J(y)-1)/R,\qquad
 E(y)=ky[C(y)+kL\delta] .
$$
The test below assumes
$$
       2C(d)<\pi/2,\qquad E(d)<\delta,\qquad
       \max_s\arctan(k/a_0(s))+\delta<\pi/2.                     \tag{11}
$$
If $a_0$ is nondecreasing from the short to the long mirror, let $a_*(b)$ be its value after the first $b$ radians of turning from the short mirror. Then the short meridian's total outward turn is at most
$$
             \int_0^d k\tan\big(\arctan(k/a_*(ky))+E(y)\big)\,dy. \tag{12}
$$

To verify this, use entries $a,m,n$ of $dN$ in the parallel and meridian frame. With $H=J'/J$, put
$$
 F=\arctan((k+m)/a),\qquad G=\arctan((k-m)/a),\qquad
 D_+=\partial_y+\frac{\tan G}{J}\partial_s,\quad
 D_-=\partial_y-\frac{\tan F}{J}\partial_s .
$$
Start with $F=G=f(s)=\arctan(k/a_0(s))$. The [constant-curvature characteristic equations](./R940-a-one-sign-mixed-curvature-forces-the-mirror-order-on-the-entire-positive-cap.md#3-sign-on-the-flared-belt-including-points-arbitrarily-near-either-mirror) are $D_+F=H\tan G$, $D_-G=H\tan F$. Work first while both angles stay in $(0,\pi/2)$. On a lifted waist let $\Delta s,\Delta b$ be the initial arclength and turning between the two feet. The integral of $Ja$ between the characteristics has derivative $-2k+J'\int n\,ds$ by Codazzi. Here $-1/R\le n<0$, and the interval shrinks. Thus
$$
             2ky\le\Delta b\le2ky+(J(y)-1)\Delta s/R .
$$
Before the first $\Delta b=\pi/2$ we have $\Delta s\le2L$ by periodicity, so (11) prevents this first event and $\Delta b\le2C(y)$.

Give each initial foot the coordinate $d\xi=ds/(2\sin f)$ and write $u,v$ for the $D_+,D_-$ feet respectively. Then
$$
           y_v=\cos G,\quad y_u=-\cos F,\quad
           F_v=H\sin G,\quad G_u=-H\sin F.
$$
Indeed these identities for $y$ hold initially by the two slopes. Equating the mixed derivatives of $s$ from $s_v=y_v\tan G/J$ and $s_u=-y_u\tan F/J$ gives $y_{uv}=-H y_u y_v\tan F\tan G$, so $y_v/\cos G$ and $y_u/\cos F$ stay constant along the required characteristics. Their coordinates are regular by the transverse slopes and uniqueness of the smooth flows.

While the increases over the respective foot values are at most $\delta$, integrate $F_v$ using $\sin G\le\sin f(v)+\delta\cos f(v)$, where $f(v)$ means the starting value at that foot. Since $H\le k^2y$ up to the proposed point, this gives
$$
     F-f(u)\le ky(\Delta b+k\delta\Delta s)/2\le E(y).
$$
The other bound is identical after reversing the waist direction. Thus (11) keeps the increases below $\delta$ throughout. The angles cannot leave the indicated interval since they do not decrease on their own characteristics and $a=2k/(\tan F+\tan G)$ stays positive. On the short mirror the two feet are symmetric, so each has initial turning at least $ky$ from it. Here $F=G$ and $n=-k\tan F$. This proves (12).

### An example with an exponential rate

To state the geometry used for this example explicitly, assume $X\ge1.327$, $D\le2.9184$, $X-Y\ge .30D$, $R=.1D$. Use $L=1.5343981$, $k^2=.2$ and
$$
  a_0(s)=p\exp(1.9(1-\cos(\pi s/L))),\qquad
         .0719<p<.0721,\quad 0\le s\le L
$$
from the short end, with quarter turn $\pi/2$. The range includes the normalized value since
$$
 p=\frac{\pi/2}{L e^{1.9}\sum_{j\ge0}(.95)^{2j}/(j!)^2},
$$
by expanding the exponential and averaging even powers of cosine. Both meridional rates on this belt are negative since they start negative and their products with the other principal rates on the mirrors remain $-k^2$.

Equation (5) gives $d<.54$ here. For detail, until the long-axis outward angle reaches $\pi/2$ its inner center's horizontal coordinate grows by at least $2R(1-\cos\beta)$ by integrating $(1+R\beta')\sin\beta$. Reaching $\pi/2$ would exceed $P$ since $X+R>P$. Thus the argument of (5) applies through length $.54$ if available, using $s\tan(\beta/2)\le .54<X$. Yet $P^2-x^2<.54^2$.

Use $R>.265$, $L<1.535$ and $\delta=.12$. At $.54$, $2C<.83$ and $E<.1193$, so (11) holds. Here is a small upper sum for (12) on $[0,.54]$.

| Left end $y$ | Test arclength $s$ | Lower bound $b$ for $a_*(ky)$ | Upper bound on integrand through $y+.06$ |
|---:|---:|---:|---:|
| 0 | 0 | .0719 | 2.84 |
| .06 | .316 | .105 | 1.98 |
| .12 | .505 | .18 | 1.17 |
| .18 | .620 | .27 | .79 |
| .24 | .700 | .36 | .60 |
| .30 | .760 | .46 | .49 |
| .36 | .810 | .56 | .42 |
| .42 | .850 | .65 | .38 |
| .48 | .890 | .76 | .35 |

For each positive left end, the 128 equal right rectangles for $\int_0^s a_0$ at $p=.0721$ sum to less than $.4472 y$, and the value at $s$ with $p=.0719$ exceeds $b$. The last column uses $k(k+b\tan E)/(b-k\tan E)$ with $k=.447214$ and $E$ evaluated at the right end using the indicated conservative constants. These comparisons can be made by Taylor sums through degree 24 for exponential and trigonometric functions with absolute remainder below $10^{-10}$ on arguments of modulus at most $2.5$, using the earlier bounds on $\pi$. The total turn is below $.55$.

Suppose there remains at most $.004$ of arbitrary transition, then both meridians turn monotonically inward to the pole with $\alpha_X-\alpha_Y$ nonincreasing there. This is impossible. The individual belt turns are less than $\pi/2$ by the two estimates above. On the transition each angle changes by at most $.004/.265$, and the long-axis angle at belt exit has modulus below $1.4$ by $x+2R(1-\cos\beta)\le P$. Thus the mean height is nondecreasing throughout. The angle difference is at most $.55+.008/.265$ at every depth. Integrating the first component of (7) with exactly equal speeds gives
$$
           X-Y=2\int\tan((\alpha_X-\alpha_Y)/2)\,dm_2
               \le D\tan((.55+.008/.265)/2)<.30D .
$$
This test requires the stated cap order and transition length. It does not infer them for an arbitrary extension of this initial waist.
