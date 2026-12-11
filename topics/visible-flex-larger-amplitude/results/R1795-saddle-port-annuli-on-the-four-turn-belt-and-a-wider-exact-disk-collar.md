# The complete shoulder to a flexible saddle port and a wider exact disk collar

**Status.** All four registered common-metric fits completed. Each retained the exact material boundary data and failed the interior Gram and curvature tests. The following radius-$1/3$ extension of the small saddle port has a proved unit normal product over the whole time interval.

## A larger open port for the same small-disk parameters

Use the two R1789 disks with $k=1/2$, $.65\le a\le.77$ and $b=-k/a$. Their formula is
$$
 F=(I_a(x),I_b(y),(ax^2+by^2)/2),\qquad
 I_c(v)=\int_0^v\sqrt{1-(k+c^2)z^2}\,dz .
$$
Translation by $H e_z$ and any yaw are permitted, with the other disk obtained by the quarter-turn reflection. The material metric is $dx^2+dy^2-k(x\,dx+y\,dy)^2$ throughout $x^2+y^2\le1/9$. The R1789 proof gave a true continuation of the nominal $.20$ port to $.24$. Here the same disk extends with a quantitative tube all the way to $R=1/3$.

Put $M=.77$, $A=I_a'(x)$, $B=I_b'(y)$. The horizontal domain $(I_a^{-1}u)^2+(I_b^{-1}v)^2\le1/9$ is convex because the two component second derivatives are $2/A^4,2/B^4$. The graph height has Hessian $\operatorname{diag}(a/A^4,b/B^4)$, of norm at most
$$
 L=\frac{.77}{(1-1.0929/9)^2}<1 ,
$$
since $1-1.0929/9>.878$ and $.878^2>.77$. For a unit proximal normal $\xi$ at $P$, including at the boundary, the first variation along each graph lift of a horizontal domain segment makes its initial linear term nonpositive. Taylor's formula gives $\xi\cdot(Q-P)\le L|Q-P|^2/2$. Squaring the distances to $P+d\xi$ shows uniqueness for $d<1/L$. For either signed surface normal one also obtains the bound in absolute value. It gives injection of the signed unit normal map, whose differential is nonsingular by the same curvature estimate.

The disk and all its unit normal offsets have horizontal radius bounded by
$$
 1/3+\frac{.77}{3\sqrt{1-1.0929/9}}<.608 .
$$
The entire exact belt's signed unit product has horizontal radius above $1.52$ by R1789. At $H\ge1.043$ the two disks remain strictly on opposite sides of the equatorial plane even after the unit offsets: the minimum absolute height of each original disk is at least $1.043-.77/18>1$. Taking $H(0)\le4.6$ puts the initial disks in the $4.98$ ball by $4.6+1/3+.77/18<4.98$. These analytic bounds concern the prescribed pieces. The new disk geometry of [R1799](R1799-two-wide-isometric-saddle-disks-on-a-closed-four-turn-sphere.md) uses different $k,a,R,H$.

## Actual annuli fitted between both material boundary circles

The numerical input kept the nominal $R=.20$ above and the full four-turn belt from [R1777](R1777-four-alternating-cylindrical-turns-give-an-exact-closed-flat-belt-with-a-large-change-of-radius.md). Each upper connecting annulus used physical material coordinates $0\le s\le L$, $q\in\mathbb R/(2\pi\mathbb Z)$. The outer portion continued the actual belt map at $(4d q/(2\pi),1.04+.065\tanh(s/.065))$. On the inner side the disk map used its true radius, inward physical radial arclength first and second derivatives and an independent rotation about the vertical axis and height at each time control. A quintic partition and cubic-vanishing corrections preserved the two spatial jets at both material circles. Its horizontal components had odd angular harmonics and its vertical component had even harmonics, giving the required half turn. The lower annulus was the quarter-turn reflection.

The space of actual position maps used cubic radial splines, trigonometric angular coefficients and a natural cubic interpolation through five time controls. At a sampled $(s,q)$ the method eliminated the relative proper rotation between the whitened tangent pairs from the initial and later frames, and projected infinitesimal rotations out of the Gauss--Newton tangent residual. Both computed principal curvatures entered each stage with a quadratic penalty above unit absolute value. The acceptance test bounded changes in the two *world tangent vectors*. Each word ran nine steps on $13\times32\times5$ in $s,q,t$ followed by thirteen steps on $19\times48\times9$. The independent grids were $25\times64\times9$ and $37\times96\times17$.

| Word | $L$ | Initial height seed | Final independent relative $ss,sq,qq$ errors | Peak sampled $|\kappa_i|$ | Initial fitted radius |
| --- | ---: | ---: | --- | ---: | ---: |
| short forward | 4.8 | 3.00 | .965535, .120924, .140458 | 672.56 | 7.0850 |
| short reverse | 4.8 | 3.00 | .945640, .127806, .147313 | 642.40 | 7.1478 |
| wide forward | 5.6 | 3.45 | 1.172059, .129703, .132723 | 1069.52 | 6.8871 |
| wide reverse | 5.6 | 3.45 | 1.197150, .131112, .134633 | 1110.55 | 6.8455 |

Forward means $a=.65+.12t$, reverse means $a=.77-.12t$. The short and wide curvature weights were $.11,.20$ respectively. Initial and later fitted heights were free. Final relative errors on the two material boundary circles were below $10^{-15}$ and the final full half-turn errors below $10^{-14}$. The free shoulders developed small area densities, excessive curvature and large changes of their radial metric. None supplies a valid closed isometric motion or the stipulated global reach. No mathematical exclusion of other connecting annuli follows from these fits.

### Domain of the fitted outer extension

The nominal boundary and its two jets are genuine. The original numerical outer seed also evaluated the four-sector formulas at $Y=1.04+.065\tanh(s/.065)$, beyond the proved enlarged belt width $1.043$. This produces an actual sector seam at the terminal time. There $h=0$, $c=1/\sqrt2$, $k=\pm1$ and $b=d/2-S/c$ is less than $1.05$. At the junction from a positive-$k$ turn to a negative-$k$ turn, increasing $Y$ above $b$ places both one-sided expressions inside their respective turns. Write $u_*=c(d/2-Y)$. The one-sided vertical derivatives with respect to the belt material coordinate $X$ are $-c\cos\phi(u_*)$ and $+c\cos\phi(u_*)$. For example the extension at $s=.2$ has $0<u_*<B-\epsilon/2$ and both derivatives have nonzero absolute value. The outer interpolation weight is still positive there, whereas all the other angular corrections have matching derivatives. Thus these computed free-annulus maps fail to be $C^1$ at this physical junction. Their tabulated interior errors apply to the sector evaluations and do not supply a closed regular trial surface. The disk collar theorem and the two exact boundary jets are independent of this defect.

The [solver](../scripts/r1795/physical_word.py) imports the exact [four-turn rim evaluator](../scripts/r1789/four_turn_rim.py). Put both modules on the Python path, use the package versions in the [reproduction ledger](../notes/2026-12-11-r1795-four-saddle-shoulders.json), set $SADDLE\_JOIN$ to its literal word there and run the solver once for that word. The JSON history and NumPy control archive are identified separately in the ledger. Native run 48717086575 stopped at a byte-identity guard on the rim evaluator before the solver began. Restoring its final blank line allowed run 48717970957 to execute all four original words.
