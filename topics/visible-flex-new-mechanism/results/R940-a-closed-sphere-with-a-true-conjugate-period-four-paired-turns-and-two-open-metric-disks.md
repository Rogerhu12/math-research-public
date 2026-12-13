# A closed sphere with a true conjugate period, four paired turns and two open metric disks

**Proved by construction.** The [planar period conditions](R940-what-an-exact-planar-period-requires-of-a-two-way-goursat-strip-including-a-zero-of-the-separation.md) can be met with ample movement and the whole normal tube. Use four opposite-turn pairs and four fixed corner profiles. There is a closed motion of embedded $C^2$ spheres, continuous in $C^2$, with
$$
 D_0<9.82,\qquad \inf_t\operatorname{reach}\ge1,\qquad
             \delta_{\rm mat}>3.04>.30D_0,\qquad \delta_{\rm E}>1.10
$$
at the same final pose for the two displacements.

An entire cylindrical band of area $59.796$ has a fixed metric and the periodic conjugate deformation law, including the prescribed zeros of the parameter separation. Each side of this band can retain eight more strips, four with genuine positive curvature. Keeping them all the way to the top and bottom planes gives a common-metric domain of area **greater than $117.9$**, with two complementary disks. We also prove that an isometric filling must release some of those long extensions. The shorter choice below retains area over $69.2$. The whole auxiliary sphere preserves total mean curvature and the full nonplanar side area, while the two plane areas change substantially. **The common metric on the two remaining disks is unresolved.**

## Profiles and stations

We specify smooth enough angles explicitly. Write $\eta=.001$ and let $h(x)=x^3(10-15x+6x^2)$ on $[0,1]$, continued by $0,1$ on the left and right. To turn by $\alpha>0$ over distance $l$, use zero curvature on the first and last gaps of length $g$, and inside them use the symmetric profile
$$
 k(s)=\frac{\alpha}{l-2g-\eta}
       h\big((s-g)/\eta\big) h\big((l-g-s)/\eta\big).
$$
The integral is $\alpha$ by symmetry of the two ramps. Here $g=\eta$ except for the upper and lower rim, where $g=0$. Take
$$
 L=5.20,\quad T=.80,\quad Q=1.595,\quad
 H=1.10,\quad U=1.575,\qquad
 \beta=.003+.779t,\quad 0\le t\le1.
$$

The first side, of length $L$, has tangent $(\cos\theta,\sin\theta)$ starting horizontally, turning by $\beta$ over $T$, staying straight through $L-T$, then returning with $\theta(s)=\theta(L-s)$ on the last turn. Write $(X,Y)$ for its displacement. In particular $X>Y\ge0$ since $\beta<\pi/4$. The second side interchanges the two components of this tangent. Use negatives for the third and fourth sides. For the fixed corners take the quarter turn over $Q$ from $(1,0)$ to $(0,1)$ and its rotations. The quarter displacement is $(c,c)$ by symmetry. The curvature magnitudes on the sides and corners are bounded by $.982$ and $.987$ respectively. In particular
$$
            1.013<1/.987\le c\le1+Q-\pi/2<1.025.
$$
For the lower estimate integrate $\cos\theta$ against the curvature and for the upper estimate use also the integral of $1-k$.

Put $d=(X+Y)/2$, $m=(X-Y)/2$, and take four stations
$$
                A=(-d,-d),\quad B=(m,-m),\quad C=-A,\quad D=-B .
$$
Start at $A-c e_y$ and run the first side to $B-c e_y$. The fixed corner ends at $B+c e_x$. Run the second side to $C+c e_x$ and the next fixed corner to $C+c e_y$. Central symmetry completes the planar curve $\gamma(s)$ with period $P=4(L+Q)=27.18$. Every station, join and arclength label is specified at every time. We suppress $t$ in this notation.

Write $\nu$ for the planar outward unit normal, obtained by turning the tangent clockwise by $\pi/2$, and $\kappa$ for signed curvature, positive on the fixed corners. In particular $\nu'=\kappa\gamma'$. The period is simple, as follows from the stronger estimate below.

## A radial estimate for every planar layer

For all $s,t$ one has
$$
                            \gamma\cdot\nu>1.010 .                         \tag{1}
$$
On the initial turn of the first side the scalar product is
$$
 d(\cos\theta-\sin\theta)+c\cos\theta+
                  \int_0^s\sin(\theta(s)-\theta(w))\,dw .
$$
The integral is at least $(1-\cos\theta)/.982$ by changing angular variable, or by inserting $\theta'/.982\le1$. Thus the expression exceeds $1.013$, and the same value is kept on the straight. On the return turn put $R=(T-3\eta)/\beta$. Integrate back from $B-c e_y$. The integral now subtracted is between $R(1-\cos\theta)$ and $R(1-\cos\theta)+3\eta$, by inserting $R|\theta'|$ and bounding the residual by its integral over the whole turn. A lower bound is
$$
           m(\cos\theta+\sin\theta)+c\cos\theta-R(1-\cos\theta)-3\eta .
$$
This is concave in $\theta\in[0,\beta]$. At zero it exceeds $1.010$, and at $\beta$ it loses at most $3\eta$ from the estimate on the straight. This proves (1) on that side. The second side is the reversed reflection in $x+y=0$, and central symmetry handles the rest. On each fixed corner the station itself has nonnegative scalar product with every normal along the turn. The remaining terms are bounded below by $c\cos\theta+(1-\cos\theta)/.987$ in its own rotated coordinates.

For each $|b|\le1.005$ the curve $\gamma+b\nu$ has positive speed factor $1+b\kappa$ and positive radial support by (1). Its polar angle increases strictly. Its winding is one since the normal itself turns once and has positive scalar product with that radius vector. This proves it is a simple radial graph. At fixed polar angle its radial coordinate increases strictly with $b$ since the normal component of the derivative is one. These assertions give the nesting and separate all these layers, including the nonconvex ones.

## The complete sphere

Use the cylinder $(\gamma(s),z)$ for $-H\le z\le H$. For the upper rim take the quarter turn of length $U$ with zero end gaps, measuring angle $\psi$ from upward toward inward. Put
$$
       r(v)=\int_0^v\sin\psi,\qquad j(v)=\int_0^v\cos\psi,\qquad
       a=r(U)=j(U),\qquad 1\le a<1.005 .
$$
Indeed $0\le\psi'<1$, so the estimate for $c$ applies with $U$ in place of $Q$. On $0\le v\le U$ use
$$
        (\gamma(s)-r(v)\nu(s),\ H+j(v)),
        \qquad \mathcal N=(\cos\psi\,\nu,\sin\psi).
$$
Attach the horizontal disk bounded by the last curve and reflect the rim and disk in the plane $z=0$ below. The material joins are regular: $1-r\kappa>0$ and the angle and curvature match the vertical side and the terminal horizontal plane. In particular the normal coordinates of the planar layers continue the chart through the terminal circle.

For a signed spatial offset $\lambda$, $|\lambda|<1$, the horizontal shift in the upper rim becomes $-r+\lambda\cos\psi$ and the height $H+j+\lambda\sin\psi$. Since
$$
          a-r(v)\ge \int_v^U\sin\psi\,\psi'=\cos\psi(v),
$$
the horizontal shift stays in $[-a,1]$. At each fixed $\lambda$ the heights increase strictly up to the terminal plane, by the derivative $(1+\lambda\psi')\cos\psi$. The plane at its top is exactly the interior of the terminal radial graph, including its edge. The vertical cylinder and reflected part lie at their respective remaining heights. Thus every fixed offset is embedded. At a fixed height below the terminal plane of a given layer and above $H$, implicit differentiation gives the derivative of the horizontal shift with respect to $\lambda$ as $1/\cos\psi>0$. This orders all layers at that height by (1). A layer meeting the height by its terminal plane is the innermost one present there. The central height interval uses the planar nesting directly, and reflection treats the lower end. Consequently the whole open normal tube is single-valued. Every closest point on a closed surface lies on a normal, proving reach at least one.

For full material coordinates extend the prescribed arclength and rim labels slightly into the plane by the map $s,b\mapsto\gamma_t(s)-b\nu_t(s)$ with $b\ge a$ near $a$. This is a regular annular chart on a uniform neighborhood by (1). In that chart take the time derivative at fixed labels as a planar velocity field, with a smooth cutoff in $b$ equal to one near $a$ and supported in that neighborhood. Extend by zero outside and integrate the time-dependent field on each terminal plane using horizontal coordinates. The field has at least two continuous spatial derivatives with joint time continuity. The flow is a diffeomorphism and carries the terminal chart exactly near the edge. This realizes the whole family on one fixed sphere with the asserted regularity.

## Area of the common-metric part

The entire cylinder has product metric $ds^2+dz^2$. Its second form in the outward orientation has entries $-\kappa,0$ with zero mixed term. To obtain the periodic law in the preceding proof take $b=1$, $a_{\rm par}=0$ on the paired bends, $a_{\rm par}=1$ on the fixed turns and change smoothly in the straight gaps. Here $a_{\rm par}$ denotes the first parameter function of that proof, distinct from the terminal displacement $a$. With positive reference angle $\beta_0$, use parameter $(\beta/\beta_0)^2-1$. On the active parts of the turns the signed curvatures therefore scale exactly as required, and the changes within the zero-curvature gaps have no effect.

Each rim has metric
$$
                      (1-r\kappa)^2 ds^2+dv^2 .                          \tag{2}
$$
It is common in each of the four fixed corners and over each of the four middle straights. The cylinder contributes $2HP=59.796$. Retaining the two rims on these intervals all the way to the planes contributes
$$
          8(L-2T)U + 8\left(QU-\frac\pi2\int_0^U r(v)\,dv\right).
$$
Here $r\le 1-\cos\psi+U-\pi/2\le1-\cos v+.005$ on the interval up to $\pi/2$ and $r\le1.005$ afterwards. Thus $\int_0^U r<.584$ and the total area exceeds $117.9$. Across the interior of each fixed corner and its rim where both rates are positive, the Gaussian curvature is positive. Over a straight section the rim itself is a moving cylindrical surface. In either case the formulas extend through the horizontal edge. The two open disks left in the sphere have boundaries with alternating retained and unretained intervals at each end.

One can shorten the retained lengths independently. Taking $v\le.60$ on the corners and $v\le.08$ on the middle straights still gives area greater than $69.2$, using $r(v)\le v^2/2$. The cylinder by itself or with these shorter extensions gives a separate starting point for attempting a common metric on the two disks.

## Global measurements

At the initial angle each side differs in tangent from its zero-angle counterpart by at most $.003$ at every material point. Its displacement error is at most $L(.003)=.0156$. The stations differ from the four centers $(\pm L/2,\pm L/2)$ by at most $.0156$, by taking half sums and differences of the two side vectors. For $0\le r\le a$ the initial horizontal norm satisfies
$$
             |\gamma-r\nu|\le L/\sqrt2+|1-r|+.066 .                    \tag{3}
$$
On a side compare with the corresponding straight segment of the square, shifted outward by $1-r$. The error is at most $.0156+.0156+(c-1)+1.005(.003)<.066$. On a corner compare with the unit circle arc about its station with the same tangent angle, also displaced inward by $r$. The error is at most $.0156+(c-1)+Q-\pi/2<.066$ by integrating $1-k$.

On the upper rim $|1-r|\le\cos\psi+.005$ and $j\le\sin\psi+.005$ by the same angular integration. The cylinder has the corresponding bound at $\psi=0$ and the disk norm attains its maximum on its edge. Thus
$$
         D_0\le2\left(1+\sqrt{(L/\sqrt2+.071)^2+(H+.005)^2}\right)<9.82 .
$$

For reproducible inequalities on the displacements, write subscripts $0,1$ for the initial and final poses. Directly from the angles,
$$
                X_0-Y_0>5.184,\qquad X_0+Y_0\ge L.
$$
For the final side, replacing the two turns by constant rate $\beta/T$ changes the angle on each by at most $3\eta\beta/T<.003$ by integrating the ramp losses. The resulting pair is
$$
      \left(\frac{2T}\beta\sin\beta+(L-2T)\cos\beta,\
       \frac{2T}\beta(1-\cos\beta)+(L-2T)\sin\beta\right).
$$
At $\beta=.782$ these two entries are in $(3.9960,3.9962)$ and $(3.1312,3.1314)$, for instance by the alternating series through degree eleven with the next term as error. Each sum or difference changes by less than $2T\sqrt2(.003)$. Thus
$$
                X_1-Y_1<.873,\qquad X_1+Y_1>7.120 .
$$

At a fixed corner the mark at half its arclength lies on the corresponding diagonal ray from the station, at a fixed distance $\rho$ with $1\le\rho<1.049$. The lower bound follows from the support estimate on the turn after subtracting its station, the upper by comparison to a unit circle as in (3). Use the marks on the cylinder at height zero. The opposite pair at $B,D$ has distance $\sqrt2(X-Y)+2\rho$. Its change forces the lower bound
$$
                   \delta_{\rm mat}>(5.184-.873)/\sqrt2>3.04 .
$$
The opposite pair at $A,C$ has distance $\sqrt2(X+Y)+2\rho$, giving $D_0>9.3$ and $D_1>12.06$. The diameter change alone gives $\delta_{\rm E}>1.10$ under all rigid alignments.

## Which global quantities vary

The whole rim area for one end is $PU-2\pi\int r$ by (2), exactly independent of the pose. The same is true of total mean curvature on the entire sphere. Indeed the sum of the two principal curvatures, using $-\mathrm d\mathcal N$, is $-\kappa$ on the cylinder and
$$
                   -\frac{\kappa\cos\psi}{1-r\kappa}-\psi'
$$
on each rim. Multiplying by the respective area densities makes the dependence on $\kappa$ affine, and its signed integral is fixed. The terminal planes contribute zero.

The planar area enclosed by $\gamma$ equals
$$
                        X^2-Y^2+4c X + C_0                              \tag{4}
$$
with $C_0$ constant. Each of the four sides and its chord have zero signed area between them by central symmetry about the chord midpoint, since their tangent profile is symmetric in arclength. The parallelogram of stations has area $X^2-Y^2$. The four translated chords add a signed parallelogram of area $cX$ each, and the remaining four corner pieces are fixed translates and rotations. This proves (4) by addition of oriented boundaries. The area of the inward planar layer at $a$ subtracts $aP-\pi a^2$ by integrating the nested layer Jacobian $1-r\kappa$. In particular the drop in whole sphere area between the endpoints exceeds $50$. For example $X_0>5.1999$, $Y_0<.016$, $X_1<4.001$, $Y_1>3.126$, $c>1.013$ suffice in twice the difference of (4). The auxiliary filling therefore cannot itself have a common metric.

## A restriction on retaining the full corner extensions

For the longest retained domain above, use the marks on the terminal plane edge corresponding to the same middle points of the $B,D$ corners. Their distances satisfy
$$
          d_0>7.30,\qquad d_1<1.34 ,
$$
since they are $\sqrt2(X-Y)+2(\rho-a)$. Any replacement of the remaining pieces keeping those marks and the central stations must use reach at least $.93$, by $D_0>9.3$. The [short-chord comparison](R940-a-common-triangulation-of-the-three-oval-shell-and-a-quantitative-limit-on-the-widths-retained-in-an-isometric-replacement.md) then bounds the intrinsic distance at the final pose by
$$
                   1.86\arcsin(1.34/1.86)<1.51 .
$$
Thus a relative metric error $\epsilon<1$ on the complete surface must satisfy
$$
                    \epsilon>\frac{7.30^2-1.51^2}{7.30^2+1.51^2}>.91 .
$$
This exclusion uses the fully extended corner marks. It does not apply to the shorter retained lengths stated above. Common-metric completion for those lengths has not been proved.

## Reproduction

The [generator](../scripts/r940_generate_the_closed_sphere_with_four_paired_turns_and_exact_period_on_a_conjugate_collar.js) implements the angle primitive, side symmetries, rim and both plane disks. Run without arguments for diagnostics. For example the following writes the last physical sphere.

```sh
node scripts/r940_generate_the_closed_sphere_with_four_paired_turns_and_exact_period_on_a_conjugate_collar.js 1 16 > paired-turns-final.obj
```

Use the same subdivision count at the other times. The two short ramp integrals use composite Simpson quadrature and the rest of each turn uses the circular or straight integral. On the terminal planes the triangulation takes a fan subdivided along the rays certified in (1). It samples the physical images there, with the smooth material extension through those disks specified separately above. The arclength and rim labels are common in the meshes. With subdivision $16$ every mesh has $36\,482$ vertices, $72\,960$ triangles, opposite orientations on shared edges, and Euler characteristic two.

The following are **numerical diagnostics** of the meshes, separate from the analytical tube and displacement bounds.

| Time | Area | Oriented volume |
|---|---:|---:|
| $0$ | $192.7573$ | $204.9268$ |
| $1/4$ | $188.9443$ | $196.9099$ |
| $1/2$ | $178.1658$ | $174.2485$ |
| $3/4$ | $161.6434$ | $139.5107$ |
| $1$ | $141.2228$ | $96.5773$ |

The task for this shape is to replace the two caps, including portions of the rims, while keeping the periodic motion and satisfying the full metric and two-sided tube.
