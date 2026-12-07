# A thick closed racetrack torus preserves the whole distance metric on a wide periodic material strip through a macroscopic chord change

## The complete family and the common strip

Lengths use the following unscaled values. Take $a=3.1$, $R=2.05$, $b=.25$, $c=.005$, $d=.01$ and $t\in[0,1]$. In the $yz$-plane let
$$
D=([-b,b]\times[-c,c])+d B_6,\qquad \gamma=\partial(D+B_R),
$$
where $B_6=\{Y^6+Z^6\le1\}$ and $B_R$ is the Euclidean radius-$R$ disk. Parametrize $\gamma$ counterclockwise by arclength $u$, with tangent $T$, outward unit normal $n$ and curvature $\kappa\ge0$ under the convention $n'=\kappa T$. The material origin is the upper right end of the top straight side, heading left. Its entire segment is $I=[0,.5]$. The boundary of $D$ is $C^5$, including the four transitions from its rounded corners to straight lines. This follows either from its implicit equation $(|Y|-b)_+^6+(|Z|-c)_+^6=d^6$ near the respective edges or directly from the superellipse tangent matching at the axes. The outward parallel $\gamma$ has $\kappa\le1/R$ and is at least $C^4$.

In the plane of meridional coordinates $(x,y)$ let $E_t$ be the solid ellipse with semiaxes $(a,e_t)$, where $e_t=.030+.025t$. Write $P_E(e)$ for the perimeter of the corresponding ellipse and fix
$$
P=P_E(e_0)+2\pi,\qquad w_t=\frac{P-P_E(e_t)}{2\pi},\qquad \Gamma_t=\partial(E_t+B_{w_t}).
$$
Then every $\Gamma_t$ has the same perimeter $P$. Parametrize it counterclockwise by arclength from its positive $x$ intercept. For $\sigma=s+tP/4$ write $(x,y)=\Gamma_t(\sigma)$ and define the full closed torus by
$$
F_t(u,s)= x\,e_x+\gamma(u)+y\,n(u),\qquad (u,s)\in\mathbb R^2/(L_\gamma\mathbb Z\times P\mathbb Z).
$$
All members have the actual induced form
$$
ds^2+[1+\kappa(u)y_t(s+tP/4)]^2du^2 .
$$
In particular $I\times\mathbb R/P\mathbb Z$ is an entire flat periodic strip of width $.5$ in every material frame. Its common metric is exactly $du^2+ds^2$, with no chosen discretization and for every point of the strip.

There is also a global distance assertion. Write $A=1+\kappa y$. We have $A\ge1-1.055/2.05>.485$. On the centerline parameter circle take the continuous map $p(u)$ that is the identity on $I$ and returns linearly across $I$ in the reverse direction in traversing the rest of the circle. Off $I$, $|p'|=.5/(L_\gamma-.5)<.05$ since $L_\gamma\ge2\pi R$. On $I$, $|p'|=A=1$. Thus $(u,s)\mapsto(p(u),s)$ is a length-nonincreasing retraction from the entire closed surface onto the material strip in each phase. For two arbitrary strip points the true complete intrinsic distance, with paths allowed to leave the strip, is exactly
$$
\sqrt{|u_1-u_2|^2+\operatorname{dist}_{\mathbb R/P\mathbb Z}(s_1,s_2)^2}.
$$
It agrees across all phases. This includes all intermediate positions, the whole interval in $u$ and the entire long meridional period. Choosing a different straight segment gives the local flat formula there too. Imposing additional inter-segment material matches is a separate problem.

## Tubes, material displacement and unmarked change on the same torus

Differentiating the ellipse perimeter integral gives $0\le P'_E(e)\le4$. Thus $1\ge w_t\ge1-.05/\pi>.98408$. Denote the meridional outward unit normal by $(\nu_x,\nu_y)$. The outward world normal is $N=\nu_x e_x+\nu_y n(u)$. For $|h|<.98408$, the parallel $F_t+hN$ uses precisely the meridional boundary $\partial(E_t+B_{w_t+h})$, followed by the same planar normal-coordinate map $(u,y_h)\mapsto\gamma(u)+y_h n(u)$. Since $y_h\ge-e_t-w_t-|h|>-2.05$, that map is injective throughout its applicable domain: the inward and outward normal parallels of $\gamma$ with offset $z>-R$ are the nested regular curves $\partial(D+B_{R+z})$. For different $h$ the meridional parallels are disjoint. The full signed normal map is therefore injective on the stated tube. Compactness supplies normal nearest points, giving reach at least $.98408$ on every phase, and embeddedness and strong $C^2$ time continuity hold for the displayed maps.

The initial surface is contained in a ball centered at the origin, with
$$
D_0\le 2[1+\sqrt{a^2+(R+e_0+\sqrt{(b+d)^2+(c+d)^2})^2}]<9.769.
$$
Indeed $\gamma$ has norm at most $R+\sqrt{(b+d)^2+(c+d)^2}$, and the last meridional offset from the original ellipse adds at most one in world norm. Fix any $u$ in the chosen strip. The two material marks $s=0,P/2$ have initial chord $2(a+1)=8.2$. Their terminal chord is $2(e_1+w_1)\le2.11$. The half-chord difference gives $\delta_{\rm mat}\ge3.045>.3117D_0$ including all proper and improper alignments.

Sweeping out the meridional area under the same planar normal map shows that the actual enclosed volume is $L_\gamma\,\operatorname{area}(E_t+B_{w_t})$. The extra integral of $\kappa y$ is zero by the symmetry of the meridional disk. Similarly the surface area is exactly $L_\gamma P$ at every phase. The meridional area equals
$$
\pi ae+(P^2-P_E(e)^2)/(4\pi).
$$
Its derivative is at least $\pi a-8(a+e)/\pi>1.69$ on the prescribed interval, using $P_E(e)\le4(a+e)$ and $P_E'(e)\le4$. Hence the change of bounded volume is strictly positive, and $\delta_E>0$ by compactness of possible rigid alignments. This is genuine shape change of the whole smooth image as well as motion of fixed material points.

## Complete jets and the remaining metric condition

Let $k_m$ be the positive meridional curvature, $\Gamma'_t(\sigma)=(x',y')$ and $T'=-\kappa n$. With the material frame ordered $(s,u)$ the actual six jets are
$$
F,\quad F_s=x'e_x+y'n,\quad F_u=A T,\quad F_{ss}=-k_m N,\quad
 F_{su}=\kappa y'T,\quad F_{uu}=\kappa' yT-A\kappa n.
$$
The principal curvatures with convention $dN$ are $k_m$ and $\kappa\nu_y/A$. The Gaussian curvature is $k_m\kappa\nu_y/A$; both the transverse principal curvature and the Gaussian curvature are zero on the full retained strip.

On the curved parts of the centerline, the coefficient $[1+\kappa(u)y_t(s+tP/4)]^2$ is a true function of phase. The formula is an explicit whole-geometry reference and supplies a common-metric boundary strip. A successful completion must change the actual soft region or produce another full marked common metric there; no equality of that displayed coefficient follows from the strip retraction or from the constant total area. In particular the two hard marks may stay on one side-by-side plane section, and do not exchange inner and outer components of a nested reflection section.

The [reproduction source](../scripts/r940_generate_the_true_periodic_racetrack_strip_and_entire_thick_torus_with_all_world_six_jets.py) and [configuration](../computations/20261207-true-racetrack-ring-torus-with-a-wide-retracting-periodic-strip.json) specify the parameters and arclength conventions above.

## Reproduced physical meshes

The two whole meshes use $64\times96$ and $96\times192$ points through nine material phases. The area is $261.118183899$ throughout. The enclosed volume changes from $221.301159895$ to $224.527033450$. The two marked points' chord changes from $8.2$ to $2.107965513$. On the natural soft part of the complete torus, the transverse Gram discrepancy reaches $7.94933$ on the refined grid. The archive holds all world two-jets and normals for all nine whole closed meshes, both individual curvature fields and the separately registered strip. [Run 47803937245](https://github.com/Rogerhu12/math-research-public/actions/runs/47803937245) · [Archive 16052702529, SHA-256 e4ef2f998d6a2ee6d8862590b4d576743727aaf0581d17824497eb1c5b5757e8](https://github.com/Rogerhu12/math-research-public/actions/runs/47803937245/artifacts/16052702529)
