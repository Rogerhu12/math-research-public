# R1805. The low aligned saddle disks clear every opposite-side unit ball of the moving belt

**A complete hard-piece check for the low polar placement.** Keep the full R1777 belt with $|Y|\le w_*=1.043$. Use the R1799 disks with
$$
 \kappa=1/36,\qquad R=6/5,\qquad
 1/8\le a\le2/9,\qquad b=-\kappa/a .
$$
The upper disk is placed by the exact Cartesian formula with its positive $a$ axis along the world first axis and its negative $b$ axis along the world second axis. The principal claim uses zero physical yaw. A final corollary allows a small yaw interval. Put
$$
 H=1.22+h(S/\sqrt2+1.044)+m_0,\qquad
 m_0=M-\sin B,\qquad0\le m_0\le.0001.                 \tag{1}
$$
The lower disk is the image of this upper disk under the R1777 quarter-turn followed by vertical reflection. This is the low two-port placement used in R1811.

For every phase in the full original interval and every pair of labels on the prescribed pieces, an open unit ball designated as inside is disjoint from an open unit ball designated as outside. The endpoint height is between $1.22$ and $1.2201$. The disks may have any allowed shape function $a(t)$ and any intrinsic material clock. Their physical principal-axis orientation in space is the one just stated for the principal estimate.

R1801 proves an orientation-independent result at larger heights. Here the alternation of the belt's high and low panels is matched to the disk's fixed positive and negative curvature directions. The proof below covers all pairs on the hard pieces. Normal balls based on an added shoulder, and a common metric on that shoulder, remain to be verified.

## Geometry and notation

Use the R1777 phase quantities
$$
 k=\sin\gamma,\quad h=\cos\gamma,\quad
 c=(1+k^2)^{-1/2},\quad s=kc,\quad
 B=\arccos(h/\sqrt2),\quad S=B+.0001 .
$$
Thus $h\ge0$ and the original motion starts at $k=-.7$ and ends at $k=1$. As in R1801, denote the upper disk's upward outward normal by $n$ and its inside center by $C=P-n$. The belt's normal $N$ points inward, so its outside center is $O=F-N$ and its inside center is $U=F+N$.

The disk estimates proved directly from its Cartesian formula give
$$
 |C_h|<1.473,\quad n_z>.962,\quad
 |f|\le.16,\quad C_z\ge H-1.16\ge.06 ,
 \qquad f=(ax^2+by^2)/2.                              \tag{2}
$$
The fixed negative curvature direction gives additional information. With $\eta=|y|\le1.2$,
$$
 |C_2|\le.883\eta,\qquad
 C_z\le H-.802-.1735\eta^2 .                          \tag{3}
$$
Indeed the second horizontal component of the inside center is
$$
 y\left(\frac{{\cal A}_{\kappa+b^2}(y)}y
                   -\frac{|b|A}{\sqrt Q}\right).
$$
The factor is positive because $B\ge\sqrt{8/9}$ and
$|b|A/\sqrt Q<.227$. It is at most
$1-\sqrt{8/9}/8<.883$. Also
$$
 f\le\frac{2}{9}\frac{R^2-\eta^2}{2}
              -\frac18\frac{\eta^2}{2}
   =.16-\frac{25}{144}\eta^2
   \le.16-.1735\eta^2 .
$$
Together with $n_z>.962$, this proves (3).

Two useful uniform belt bounds are
$$
 cS<1.111,\qquad P-\cos B>3.053.                       \tag{4}
$$
For the first, $B/\sin B$ increases on $[\pi/4,\pi/2]$, so
$$
 cS=\frac{B+.0001}{\sqrt2\sin B}
 \le\frac{\pi}{2\sqrt2}+.0001<1.111 .
$$
The second follows from the R1777 expression
$P-\cos B\ge(d-2cS)/\sqrt2$, with $d=6.54$.

## Phases with small absolute inclination

Suppose $|k|\le.7$. Every belt outside center has horizontal radius greater than $3.51$, which separates it from every polar inside center by (2).

For a panel, its radius is at least
$$
 3.27-h^2cS+2h-1.043|k| .                            \tag{5}
$$
If $|k|\le.6$, use $S<1.044$ and $c\le1$. The resulting lower bound decreases with $|k|$ and at $.6$ is $3.57604$.

If $.6\le|k|\le.7$, use $c<.858$ and $S<1.044$, so $cS<.896$. The resulting lower bound again decreases with $|k|$ and at $.7$ is greater than
$$
 3.27-.896(.51)+2(.714)-1.043(.7)=3.51094 .
$$
The bound $S<1.044$ at $|k|=.7$ is the original R1777 trigonometric enclosure and remains valid for smaller absolute inclinations.

A turn's outside center has horizontal $p$ coordinate at least
$$
 P+\cos B=(P-\cos B)+\sqrt2h .
$$
Since $h>\!.714$ in this case, (4) gives a stronger bound. Thus the radial gap from every disk inside center exceeds $3.51-1.473>2$.

The remaining phases have $k>.7$. In all of them $0\le h<.715$.

## The high panels and the disk's negative curvature direction

For $k>.7$, the two high outside-panel strips are at the positive and negative second horizontal directions. Their constant outside-center heights at the panel centers are $Z+k$. Consider the one on the negative second axis.

Projection of $C$ onto the panel's unit ruling $E=k e_2+h e_3$ has material coordinate
$$
 Y_*=k C_2+hC_z+kA-hZ=k C_2+hC_z+3.27k .
$$
The last equality is exact from the definitions of $A,Z$. By (2)--(3),
$$
 Y_*\ge k(3.27-.883(1.2))>1.043 .
$$
Thus the closest point in the panel extended without restriction in its longitudinal coordinate, with $|Y|\le1.043$ uses $Y=1.043$. Allowing the other panel coordinate to be arbitrary only decreases this distance.

Set $\beta=.883$ and $d_0=.1735$. Define
$$
 \begin{split}
 R_h&=3.27+2h-1.111h^2-1.043k,\\
 D_h&=2k+h^2-2.2226h-.4181 .
 \end{split}                                         \tag{6}
$$
Then the squared distance from $C$ to every outside center of either high panel is at least
$$
 (R_h-\beta\eta)^2+
                 [D_h+d_0\eta^2]_+^2,               \tag{7}
$$
where $[v]_+=\max(v,0)$.

For the horizontal part use (5) and (3). For the vertical part use
$$
 \begin{split}
 Z+k+1.043h-C_z
 &\ge2k-hS(kc+1/\sqrt2)-.001h-.418\\
 &\hspace{1em}+(\sqrt2kc-1)m_0+d_0\eta^2\\
 &\ge2k-\sqrt2hS-.001h-.4181+d_0\eta^2\\
 &\ge D_h+d_0\eta^2 .
 \end{split}
$$
The last step follows from
$$
 S\le\pi/2-h/\sqrt2+.0001,\qquad
 \pi/\sqrt2+.0001\sqrt2+.001<2.2226 .
$$

For fixed $h$, the expression (7) decreases on $0\le\eta\le1.2$. Its first term has negative derivative. Where the second term is active, the total derivative is negative by the rational comparison
$$
 2d_0(1.2)(1.5819+1.44d_0)
       <\beta(2.227-1.2\beta).
$$
Here $D_h\le1.5819$ and $R_h\ge2.227$ were used. At inactive points only the negative first derivative remains. Therefore it suffices to set $\eta=1.2$.

Since
$$
 k\le1-h^2/2,\qquad k\ge1-\frac{h^2}{1.7},
$$
the two resulting terms have positive lower bounds
$$
 A(h)=1.1674+2h-.5895h^2,\qquad
 L(h)=1.83174-2.2226h-\frac3{17}h^2 .
$$
In particular $L(h)>0$ on $[0,.715]$. The full distance square is at least
$$
 \begin{split}
 A(h)^2+L(h)^2
 &\ge4.718-3.475h+5.79h^2\\
 &\ge4.718-\frac{3.475^2}{4(5.79)}>4.19>4 .           \tag{8}
 \end{split}
$$
For a direct coefficient check, the square sum has constant term greater than $4.718$, linear coefficient greater than $-3.475$, quadratic coefficient greater than $6.917$, cubic coefficient greater than $-1.574$, and nonnegative quartic coefficient. Use $h^3\le.715h^2$ to obtain the first line. This proves all high-panel pairs on their entire physical widths.

## The low panels

The low panels have the opposite sign of $k$ in their local formula. Their outside-center heights are $-Z-k+hY$. By (1)--(2), for any upper disk inside center,
$$
 \begin{split}
 C_z-O_z
 &\ge H-1.16+Z+k-1.043h\\
 &=.06+2k+hS(1/\sqrt2-kc)+.001h
                      +(1+\sqrt2kc)m_0\\
 &\ge2k .
 \end{split}                                         \tag{9}
$$
Their horizontal outside-center radius is at least
$$
 2.227+2h-1.111h^2\ge2.227+1.2h .
$$
Consequently (2) gives the full distance estimate
$$
 \begin{split}
 |C-O|^2
 &\ge(.754+1.2h)^2+4k^2\\
 &=4+.568516+1.8096h-2.56h^2\\
 &\ge4+.568516-.0208(.715)>4.55>4 .                  \tag{10}
 \end{split}
$$
This handles both low panels and all their labels.

## All four complete turns

It remains to check every turn without replacing it by a planar boundary sample. Use its orthonormal directions $p,R,D$. Its outside center is exactly
$$
 O=(P+a(u)+\cos\phi)p+vR+(m(u)+\sin\phi)D .
$$
Set $P_0=P-\cos B$. The profile estimates give
$$
 a(u)\ge\cos\phi-\cos B,\qquad
 |m(u)-\sin\phi|\le.0001 .
$$

If $h\ge.4$, its $p$ coordinate alone separates it from $C$, since
$$
 O\cdot p-C\cdot p
 \ge P_0+\sqrt2h-|C_h|
 >1.58+.4\sqrt2>2.14 .                                  \tag{11}
$$
This includes all possible turn labels and ruling coordinates.

Suppose now $0\le h\le.4$. Then $c<.738$. From (1)--(2),
$$
 0<C_z\le.4181+2.156h .
$$
As $D=chq-\sqrt2s e_3$ with horizontal unit vector $q$,
$$
 |C\cdot D|
 \le ch|C_h|+\sqrt2|s|C_z
 <.4181+3.244h .                                     \tag{12}
$$
Also $x_0=P_0-C\cdot p>1.58$.

Projection onto the $p,D$ plane can only decrease distance. Ignoring an error vector of length at most $.0001$, its squared distance from the turn is bounded below by
$$
 (x_0+2\cos\phi)^2+(2\sin\phi-y_0)^2,
 \qquad y_0=C\cdot D .
$$
For fixed $x_0>0,y_0$, the minimum over $\phi\in[-B,B]$ is at one of the two endpoints. This follows by differentiating
$x_0\cos\phi-y_0\sin\phi$, whose only possible interior critical point is a maximum. The endpoint minimum is
$$
 (x_0+2\cos B)^2+(2\sin B-|y_0|)^2 .
$$
The second difference is positive in the present range by (12). Since
$2\cos B=\sqrt2h$ and $2\sin B\ge2-h^2$, the actual distance is at least
$$
 \sqrt{(1.58+1.414h)^2+
                (1.5819-3.244h-h^2)^2}-.0001 .
$$
The polynomial under the square root has the uniform lower bound
$$
 \begin{split}
 &(1.58+1.414h)^2+(1.5819-3.244h-h^2)^2\\
 &\hspace{1em}\ge4.998-5.796h+9.359h^2\\
 &\hspace{1em}\ge4.998-\frac{5.796^2}{4(9.359)}>4.1 .
 \end{split}                                         \tag{13}
$$
The cubic and quartic coefficients omitted in the first bound are positive. Thus the distance remains strictly greater than two after the full profile error is included. No assumption on which ruling of the turn is nearest has been made.

Equations (5), (8), (10), (11) and (13) prove all upper-polar-inside to belt-outside comparisons. The prescribed quarter-turn and vertical reflection preserves the whole enlarged belt, so it proves all the corresponding lower-disk comparisons as well.

## Remaining opposite-side pairs

The arguments of R1801 for pairs within one polar disk and within the belt apply unchanged. The disk graph has Hessian norm at most $9/32<1$. Extending its one-variable summands with this bound separates its inside and outside open unit balls by a global graph. The belt's support inequalities give $|U_i-O_j|\ge2$ for every two belt labels.

For a belt inside center, the turn expression and the monotonicity of $m-\sin\phi$ give the full vertical bound
$$
 U_z\le h(S/\sqrt2+1.043)+m_0 .
$$
The panel endpoints obey the same estimate. By (1), every upper polar outside center has height at least $H-.16+.962$. Hence its vertical separation from every belt inside center is greater than
$$
 1.22+.001h-.16+.962=2.022+.001h>2 .                  \tag{14}
$$
Reflection gives the lower-polar-outside assertion.

Finally an upper polar inside center has height at least $H-1.16$, whereas a lower polar outside center has height at most $-H-.802$. Their vertical separation is at least
$$
 2H-.358\ge2(1.22)-.358=2.082>2 .
$$
The opposite ordering is the reflected case. All opposite-side pairs among the three prescribed components have now been included.

## A small physical yaw interval

The estimates give a uniform distance greater than $2.02$ for every pair consisting of a polar inside center and a belt outside center. For small absolute inclination this follows from the radial gap $2.037$. For the high and low panels it follows from (8) and (10). For the turns it follows from (11) and (13), including the complete profile error.

A physical yaw of magnitude at most $.01$ radians moves either polar unit-ball center by at most
$
 1.473(.01)=.01473 .
$
The original bound (2) gives this for both inside and outside centers. Therefore all polar-inside to belt-outside distances remain greater than $2.00527$. The vertical comparisons (14) and the upper/lower polar comparisons are unchanged by yaw. Each disk's own inside/outside separation is invariant under a rigid rotation.

Consequently the full conclusion also permits each polar disk to have an additional physical yaw with magnitude at most $.01$ radians from the specified alignment. This gives an open interval of physical pose choices. Larger yaw is outside the scope of the certificate.

## Scope for the complete shoulder construction

The two complete large saddle disks can occupy the low positions (1), with the fixed physical axes stated above, while retaining these all-point, all-time rolling-ball inequalities. This is a substantial lowering from the orientation-independent bound in R1801. The finite radius, angular dependence and normal directions of the true disks are all used.

The proof concerns balls based on the disks and the original enlarged belt. A star-shaped connecting shoulder adds a continuum of new centers, which must also be tested against each other and against these prescribed centers. It must additionally realize a single common material metric throughout the motion. Those obligations remain open here.

The earlier endpoint diameter witness of R1799 used a much higher final placement and therefore does not apply to (1). An independent whole-image argument, such as the isolated intrinsic-center test for the genuine saddle disks, is required for a completed low family.

## Native exact rational verification

The companion [rational_hard_balls.py](../scripts/r1805/rational_hard_balls.py) uses exact fractions to check the numerical inequalities in this proof and the four separation bounds of R1801. All $49$ assertions passed in native GitHub Actions. There is no floating-point grid, optimization or reuse of a paid fit.

The trigger was `78ea3d057a5b806004002672df4c62a0b1fbd69a`, run `48722403922`, job `149771762479`. The actual main pull was at `2026-12-11T05:40:22Z` with HEAD `a51137e0fb90dfb9f5eab7585240d4956eecf527`. All three governing README blobs were unchanged from the R1797 baseline.

The complete source and fraction returns are in artifact `16490916168`, named `spatial-hard-ball-rationals-97`, of $7067$ bytes. Its ZIP SHA256 is
`34519e9c64788e09c16910aeeca2e6b0ffdf4cb0b6d9b1f18825880976d69e1a`.
The native launcher and output SHA256 values are respectively
`6fdd7eeb97e9a40bda07ec7eab4aa2d25582018c1e39d06c3f82fe4d67b1b643`
and
`5aa1b4b12248f7a9e0f339684ec6cb699a4c911553f402273fb0fe19728743a2`.

For example the high-panel quadratic minimum exceeds $4.19$ by
$30571/4632000$, and the turn quadratic minimum exceeds $4.1$ by
$61/95500$. These are exact returned rational margins. The analytic reduction from the complete surfaces to these inequalities is given above.
