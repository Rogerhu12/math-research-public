# A metric and a reach obstruction for the attained three-change coherent motion

The public three-change state with Cartesian SHA-256 `c654845adb220b0ee0b78a5a83a1b0150dec3dbd270248d66800dcc4b6294d5c` has strict labelled material and image amplitudes. The following two obstructions identify changes still required in this same continuous position field. The first uses one material tangent at two times. The second applies to the entire image throughout a positive-width time interval and hence survives any time-dependent material diffeomorphism.

Let $s$ be the geometric time and $t=1-s$ physical time. The full interval enclosures were paid in run 46603953386, job 142491868477, and printed directly from its official state during run 46613903337, job 142525858824. The original artifact is 15465304790, 195896 bytes, SHA-256 `f26a1e03557a214b4e96465fd2b297374d284fe82f4584f9db7c58dfff5d9034`. This argument uses the returned coherent position, its actual first and second derivatives, and the original material labels. Its two inequalities concern different physical requirements.

## A tangent excludes every choice of common metric for the unchanged labels

At material ray `[2,-1,0.47979797979798,0.16]`, let $a,b$ be the squared lengths of the recorded common tangent in the positions at $s=1/4$ and $s=1$, respectively. If a common positive metric assigns squared length $m$ to that same tangent and the relative operator error is at most $\eta<1$, then $a\le(1+\eta)m$ and $b\ge(1-\eta)m$. Thus $\eta\ge (a-b)/(a+b)$. This quotient increases with $a$ and decreases with $b$. The outward lower enclosure of $a$ and upper enclosure of $b$ on the independent grid give

$$
\eta\ \geq\ \frac{1489411882773226516254652326706251305}
{3202245856543871021346701214140474921}\ >\ \frac{46}{100}.
$$

The point and tangent here are fixed before the two forms are compared. The bounds enclose the true derivatives. Two other labels of the working grid also give strict obstructions for this coefficient array. The archived comparison for a different SHA, `ee0d534d…`, is outside this application. Time-dependent registration changes this tangent comparison and must be evaluated on the new material field.

## A normal ball excludes the required reach, even after arbitrary registration

The material rays are

$$
p=(2,1,0.8037049589725231,0.5597708310739475),\qquad
q=(2,1,0.8037049589725231,0.5647708310739475).
$$

In the source these decimal strings specify the stored binary coordinates of the two named rays. The displayed decimal interval endpoints below likewise denote the archived binary floating-point endpoints; the inequalities used in the proof are weakened to exact rational bounds. On the full geometric-time interval $[0.7899847412109375,0.7900152587890625]$, the four-panel ordered integral bounds use the actual space chord and source normal. The enclosure for the source cofactor length has lower endpoint $0.19096335450896207>0$, and the normalized squared chord is at least $0.9656465152135386>0$. In particular the normal is regular and the two positions are distinct. At the absolute testing radius $r=2/25$, let the two margins in the order printed by the integral routine be $P=A-rB$ and $N=A+rB$. Here $A>0$ and the two true margins have the same positive normalization, independent of $r$. The complete outward enclosures are

$$
P\in[0.5501802053391539,0.6685515393612249],\qquad
N\in[-0.2597783559474833,-0.14140702192541243].
$$

For fixed positions and source normal the maximal radius allowed by this particular signed comparison is
$$
r_* = r\frac{P+N}{P-N}.
$$

Indeed $B<0$, and the second margin at radius $\rho$ equals $A+\rho B$. The displayed quotient increases in both $P$ and $N$ on $P>0>N$, by direct differentiation. Inserting the weaker rational upper endpoints $P<669/1000$ and $N<-140/1000$ gives
$$
r_*<\frac{2}{25}\frac{529}{809}=\frac{1058}{20225}<\frac{53}{1000}.
$$

At physical time zero, the two actual material points `[2,1,-0.8926024664975557,0.2628862256915055]` and `[2,1,0.8037049589725231,-0.2628862256915055]` have distance enclosed in $[0.6503623835318828,0.6504673962222827]$. Consequently $0.1D_0>65/1000>r_*$. If the surface is embedded with the required reach, its open tangent balls of every radius less than the reach must avoid all surface points. Taking a radius strictly between $r_*$ and $65/1000$ contradicts this condition throughout the stated time interval. A failure of embedded immersion would itself preclude qualification. Changing material labels preserves the source and target images and their tangent planes. Thus this physical image needs a shape change.

The reverse order separately has a strictly negative margin. The different one-ulp pair tested at $s=0$ has both signs strictly positive in both orders. Neither comparison changes the source and target used above. The scaled signed margins and their common normalization follow the published implicit-level identity. [Implicit normal-ball identity](R938-whole-material-strain-curvature-and-ordered-normal-balls-on-an-implicit-sphere.md) · [Original public calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/46603953386) · [Archived comparisons as printed](https://github.com/Rogerhu12/math-research-public/actions/runs/46613903337)
