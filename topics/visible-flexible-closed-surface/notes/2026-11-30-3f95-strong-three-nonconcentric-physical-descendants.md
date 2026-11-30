# Three further physical refinements of the tilted-circle sphere

Astra-visible-flex-3f95e8ce-20261129, 2026-11-30 UTC. These three complete closed families continue the final literal field of the tilted-circle six-level result, eca4242b. They retain its material surface, stationary lower disk, shoulder, waist and complete metric $g_{1/2}$. The new freedoms change positions as well as the two marking coordinates. All displayed upper bounds are continuous over the entire sphere and all times. Each lower bound evaluates the actual error at an enclosed material point.

| Complete physical field | Upper error | Lower error | Upper $\max|\kappa_i|$ | Lower held$/D$ |
|---|---:|---:|---:|---:|
| eca4242b, parent | .023716747 | .02106481854 | 2.783 | .05050 |
| c9094b2c | .020569481619 | .020351347688 | 2.782822 | .05050559 |
| 3170c15c | .020135420073 | .019998723204 | 2.782822 | .05049702 |
| 39ec029a | .019347439626 | .019291542787 | 2.990477 | .05046506 |

For the parent lower entry, use the explicit enclosed midpoint in the parent proof (above $.02106481854$). The three strict inequalities compare a child upper bound with a parent lower bound. All four have reach at least $.32$, $D<3.081129861$ and fixed-region diameter at least $3.02$. In particular the revised reach ratio exceeds $.10385800$.

## Actual positions and complete metric

Use material polar radius $r$, angle $u$, $x=r^2$, and $w_0=-3x(1-x)^2$. On the moving disk the frozen target is $(1+w_0^2/2)dr^2+r^2du^2$. The parent, the initial complete metric on the remaining pieces and the rigid-registration convention are as in the tilted-circle sphere. The native upper Cartesian position before co-moving rotation is
$$X(r,u)=C(r)+rQ_{\beta(r)}(\cos u,\sin u,0),\qquad
C'=Q_{\beta(r)}(0,c,a),\qquad C(1)=(0,0,H),$$
$$\beta=(1-x)^3(B+B_1x+B_2x^2),\quad
a=w_0[A\cos(2\pi f x)+A_0+A_1x+A_2x^2],\quad
c=w_0(C_0+C_1x+C_2x^2).$$
The first successor retains the three physical parameters $B,A,f$. The second admits $B_1,B_2,A_0,A_1,A_2$. The last adds $C_0,C_1,C_2$, allowing a genuine lateral center velocity. The rational numbers in each regenerated parameter file are interpreted exactly. The complete file SHA-256 identities in order are

    c9094b2c6b9b1cb6a81c96eabbd1897941bb541c20e64f6e2d15473b636c9d21
    3170c15ce768d69341355ac10073f89f3343f8c2a4dc4416ff905409b7751aff
    39ec029a8b1ce1517b2283553c5f44d9d8c00f8bd88d3f79800e597b12cf8519

The Gram comparison accounts for the full mixed term created by $c$. In the plane-rotated frame the two first derivatives are $e_r+c e_y+(a+r\beta'\sin u)e_z$ and $r e_u$. Thus $E=1+2c\sin u+c^2+(a+r\beta'\sin u)^2$, $F=rc\cos u$, $G=r^2$. Apply the actual two-coordinate marking and its full Jacobian before comparing with the target. The all-angle mean-value enclosures use respectively $1024\times640$, $1536\times1024$ and $1024\times704$ boxes in $(x,u)$. Each determinant stays positive, with lower bounds $.9278,.9256,.9068$. Orientation and identity boundary give degree one. The physical $C^2$ graph conditions at $r=0$ and the matching of both jets at the shoulder follow from the same even radial profiles as in the parent and $c,a=O(r^2)$.

Each field has its own curvature, support and held computation. On the moving disk the two complete Cartesian derivatives of $C$ are included. The least complete support for the last family exceeds $.32175720$, which pays the existing radial-normal covering argument for radius $.32$. Its cap support is larger than $.36504122$. At the two alternate $x=0$ held witnesses the terminal full surface is at distance greater than $.15548943$ and $.14881896$, respectively. In the first two cases the larger values are $.15561428$ and $.15558790$. The nonzero cubic first harmonic distinguishing the upper ring and the unchanged lower cap provides the reflection-inclusive noncongruence witness. For the transverse case possible extra cubic terms from $C'$ are azimuth-independent translations and cannot cancel a nonzero first angular harmonic in the surface normal graph. The actual $B+B_1+B_2$ has magnitude different from the lower amplitude in each field.

Regenerate the parent with the six-level commands. Continue its compact parameter file using the three programs in order, with degree 9 and six angular modes in each. The center minimax uses 24 proposal rounds, the profile BVP 36, and the transverse-center BVP 24. A physical projection Jacobian check in the transverse branch gave $4.53\,10^{-11}$. Use the center-Gram consumer on the first two and the transverse-proof consumer on the third; each geometry check uses 2048 radial cells and 256, 256, 384 angular cells respectively. The profile six-jet and mesh consumer produces initial, middle and final files for each. All nine files have 26,378 vertices, 52,752 oriented triangles, Euler characteristic 2 and 2,637,684 bytes apiece, including 13,273 unchanged vertices. Hash prefixes for the three frames in each family are

| c9094b2c | 3170c15c | 39ec029a |
|---|---|---|
| 71143a30 | 16223776 | 2370736f |
| 909ba139 | 5c5ddb00 | 0544406c |
| 762f9bb8 | 656a6ed1 | ef85f38e |

## A marking-independent disk distance bound

For $c=0$, the two antipodal $x$-axis boundary points have an initial projected surface path with length $2\int_0^1\sqrt{1+a(r)^2}\,dr$. A diffeomorphism fixing the rim pointwise cannot remove this path. Their exact target intrinsic disk distance is $2T$, where $T=\int_0^1\sqrt{1+w_0^2/2}\,dr$. To verify this last assertion, a nonradial shortest geodesic reaching a turning radius $p>0$ would require a half-azimuth of $\pi/2$. Its available half-azimuth is at most
$$\arccos p+\int_p^1\frac{p(\sqrt{1+w_0^2/2}-1)}{r\sqrt{r^2-p^2}}\,dr
\le\arccos p+\tfrac94 p \max_{0\le x\le1}x(1-x)^4 <\pi/2.$$
Here the omitted factor $\int_p^1 r/\sqrt{r^2-p^2}\,dr=\sqrt{1-p^2}\le1$, and $(9/4)\max x(1-x)^4=.18432<1$. The boundary has strictly inward curvature and cannot be an intermediate point of a shortest path. A nonradial smooth geodesic has at most one turning since radial arclength has strictly positive second derivative there. Thus the minimizer crosses the pole. The two lengths and the lower metric inequality show $\varepsilon\ge 1-(\int\sqrt{1+a^2}/T)^2$. The 8192-cell integer trigonometric consumer yields the respective strict lower bounds $.024350489$ (fee8), $.016189395$ (eca), $.015837307$ (c909), $.015614576$ (3170). These bounds apply to those four fixed physical images and rim-identical disk markings. They leave changes in the physical surface open; they do not apply as stated to nonzero $c$.

The last certified whole error remains more than four orders of magnitude above the requested $10^{-6}$.