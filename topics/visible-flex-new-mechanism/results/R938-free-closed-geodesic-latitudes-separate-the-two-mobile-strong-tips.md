# Free closed geodesic latitudes give a lower bound on the distance between two mobile tips

On the analytic [strong rounded-strip reference](../scripts/r938_the_rounded_material_strip_and_its_whole_cartesian_reference.py), every $C^2$ isometric embedding of reach at least $.1D_0$ has distance greater than $.460$ between the two axial material tips. The two lower quarter-cap labels have distance greater than $.295$. The cuts, the two complete caps, all four corners and the tip labels may move. In particular two specific chord contractions in the [113-change state](https://github.com/Rogerhu12/math-research-public/actions/runs/46543759933) exceed the possible exact contractions, even though the four labels were released. This gives a spatial recovery direction. The proof uses the connection of the exact metric. It gives no numerical tolerance for a perturbation of that metric.

## An averaged physical direction on the complete central band

Use $L=.78,W=.02,R=.105,\sigma=2^{-30}$. On $-L/2\le s\le L/2$ use the arclength $p$ of the material transverse curve $h^2+p_\sigma(|y|-W)=R^2$, of perimeter $P$. Its analytic metric is
$$
 g=M^2ds^2+dp^2,\qquad M=1+k(s)h(p),\quad
 0\le k(s)\le .03/.212<.142,\quad \int k(s)\,ds=.03\pi .
$$
The section contains the stadium of radius $R$ about the segment $[-W,W]$ and lies in the one of radius $R+\sqrt2\sigma$. Monotonicity of convex perimeter gives $.739<P$ and $P/(2\pi)<.118$. The axial tip chord gives $D_0>.988$ as in the [cap estimate](R938-four-moving-round-corners-and-the-two-adjoining-material-tips.md). Use $\tau=.0988$ and $C=1/\tau<10.122$.

In any of the stated embeddings $Y$, set $e=Y_s/M,\ T=Y_p$, select a unit normal $n$, and denote the entries of the second form in $(e,T)$ by $(a,\omega,\kappa)$. The closed latitudes are unit-speed geodesics since both $\Gamma^s_{pp}$ and $\Gamma^p_{pp}$ are zero. Thus $T_p=\kappa n$. Their total absolute curvature is at least $2\pi$ by Fenchel's theorem. This applies when $\kappa$ vanishes or changes sign. See [Milnor, *On the total curvature of knots*, Theorem 3.4, p. 254](https://doi.org/10.2307/1969467). For circle averages write $\langle\,\cdot\,\rangle=P^{-1}\int_0^P(\cdot)\,dp$.

Both principal curvatures have absolute value at most $C$. The sum of their absolute values is at most $C+|K|/C$. Indeed if their larger absolute value is $m$, the sum is $m+|K|/m$, increasing for $m\ge\sqrt{|K|}$; the zero cases follow directly. The absolute values of the two diagonal entries in any orthonormal frame have sum bounded by that same sum. The Gauss equation then yields
$$
 \langle |a|\rangle\le C-2\pi/P+\tau\langle|K|\rangle,\qquad
 \langle\omega^2\rangle\le C\langle|a|\rangle+\langle|K|\rangle .
$$
On this metric $K=-M_{pp}/M$. The convex generating curve gives $\int |h_p|\,dp=4R$ and $\int|h_{pp}|\,dp\le4$. The first identity is the vertical variation of a convex boundary; the second follows from the total variation of the vertical component of its monotone unit tangent angle over one turn, including the straight pieces. Consequently
$$
 .985<M<1.015,\quad
 \langle|M_p|\rangle<.082,\quad
 \langle|K|\rangle\le 4(.142)/(.985\cdot.739)<.782 .
$$
In particular $\langle|a|\rangle<1.728$ and $\langle\omega^2\rangle<18.28$. The Gauss formulas from this same metric give $e_p=\omega n$ and $e_s=-M_pT+Ma n$. The periodic Wirtinger inequality applied to each world component yields
$$
 v(s)=\langle e\rangle,\qquad
 |v(s)|^2=1-\langle|e-v|^2\rangle>1-.118^2(18.28)>.744,\qquad
 |v'(s)|<.082+1.015(1.728)<1.84.
$$

## The quarter arcs into both moving caps

At a boundary label $(s,y,h)$, $s=\pm L/2$, put $y_0=\min(W,\max(-W,y))$. In the material end use the plane through $(y_0,0)$ in the transverse radial direction $(c,d)=(y-y_0,h)/|(y-y_0,h)|$. Its material quadrant is
$$
 u=\pm(L/2+x),\quad y=y_0+b c,\quad h=b d,\quad
 p_\sigma(x)+p_\sigma(b|c|)+b^2 d^2=R^2,\qquad x,b\ge0.
$$
This holds also on the flat-width parts, where $c=0$. The arc starts with outward axial unit tangent and ends at the genuine label $(\pm(L/2+d_0),y_0,0)$, where $d_0=\sigma/2+\sqrt{R^2-\sigma^2/28}$. The initial bend is straight on each cap, so this is also an actual plane arc of the initial surface.

Reflect this quadrant across both coordinate axes in the $(x,b)$ plane. It bounds a convex oval containing the radius $R$ disk, since $p_\sigma(q)\le q^2$. The oval lies in the radius $R+\sqrt2\sigma$ disk since $p_\sigma(q)\ge(q-\sigma)_+^2$: clipping the transverse component $b|c|$ by $\sigma$ changes its transverse vector's length by at most $\sigma$. The length $l$ of any of the four congruent quadrants thus satisfies $\pi R/2\le l\le\pi(R+\sqrt2\sigma)/2$. Its total planar turning is $\pi/2$, including the two endpoint tangents.

The surface normal can have a small component perpendicular to this plane. The squared hinge satisfies $|p_\sigma'(q)-2q|\le\sigma$ for $q\ge0$. On $[0,\sigma]$ this follows from $0\le p_\sigma''\le2$ and the endpoint values, and it is equality on the quadratic tail. Thus the material defining gradient differs from the radial vector with components $2(x,bc,bd)$ in the signed cap coordinates by norm at most $\sqrt2\sigma$. Its length is at least $2R-\sqrt2\sigma$. Its component perpendicular to the section plane is at most $\sigma$ before normalization. For the flat-width part that component is zero. Consequently the total absolute geodesic curvature of each arc is at most
$$
 \varepsilon_g=\frac{\pi}{2}\frac{\sigma}{2R-\sqrt2\sigma}<10^{-8}.
$$
Indeed its geodesic curvature is its planar curvature times the absolute component of the unit surface normal perpendicular to the plane. This estimate is intrinsic and remains valid after the exact isometry. The normal curvature in the new embedding has absolute value at most $C$.

Let $u_0$ be the outward unit tangent at the start of such an arc in $Y$, and $\gamma$ its isometric unit-speed image. At arclength $t$ the tangent has spherical distance at most $Ct+\varepsilon_g$ from $u_0$. Up to $t_0=\pi\tau/2$ it follows that
$$
 |\gamma'(t)-\cos(Ct)u_0|\le\sin(Ct)+\varepsilon_g.
$$
For a unit vector at angle at most $Ct$ this follows by squaring; an additional angular error costs at most $\varepsilon_g$ in Euclidean distance. Beyond $t_0$ compare the tangent to zero. Since $l>t_0$ this gives the uniform vector estimate
$$
 |\gamma(l)-\gamma(0)-\tau u_0|
 \le \tau+l-t_0+l\varepsilon_g<.10855 .
$$
At each end the segment joining all labels with $|y_0|\le W$ at this axial extreme is a unit-speed intrinsic geodesic, since it is straight in the original cap. Relative to the tip $y_0=0$, its position in $Y$ is its tangent term plus an error at most $C y_0^2/2$. The distribution of $y_0$ for uniform rim arclength is symmetric. Its tangent term cancels in the average. The resulting error between the averaged arc endpoints and the genuine tip is at most $W^2/(2\tau)$ on each cap.

## The complete tip-to-tip displacement

The difference of the centers of the two material rim curves in $Y$ is $\int\langle Me\rangle ds$. Replacing this integrand by $v(s)$ costs at most $R\int k\,ds<.0099$. Combining the two cap averages shows that the tip-to-tip vector differs from
$$
 \int_{-L/2}^{L/2} v(s)\,ds+\tau\bigl(v(-L/2)+v(L/2)\bigr)
$$
by less than $.0099+2(.10855)+W^2/\tau<.23105$. There is no relative rotation assumed between the caps. Let $\mu$ be length measure plus an atom of mass $\tau$ at each end, normalized after adding both atoms, with total weight before normalization $J=L+2\tau=.9776$. Its scalar variance about zero is
$$
 \operatorname{Var}_{\mu}s=(L^3/12+2\tau L^2/4)/J<.072 .
$$
By integrating $|v(s)-v(t)|^2\le1.84^2|s-t|^2$ against two independent copies of $\mu$,
$$
 |\mathbb E_\mu v|^2
 =\mathbb E_\mu |v|^2-\tfrac12\mathbb E_{\mu\otimes\mu}|v(s)-v(t)|^2
 >.744-1.84^2(.072)>.500 .
$$
The tip chord therefore exceeds $.9776\sqrt{.500}-.23105>.460$. The arcs from these tips to the two lower quarter labels lie on the original circular meridians $y=0$, $x\ge\sigma$. Their radius is $r_c=\sqrt{R^2-\sigma^2/28}$ and each length is $r_c\arcsin(R/(\sqrt2 r_c))<.0825$. This follows for instance from $\sin(\pi/4+10^{-5})>R/(\sqrt2 r_c)$ and $R(\pi/4+10^{-5})<.0825$. Hence the lower-quarter spatial chord in $Y$ exceeds $.460-2(.0825)=.295$.

The initial axial chord is less than $.993$ and the initial lower quarter chord is less than $.936$. For the latter, bound its centerline chord by $.78+2(\sigma/2+\sqrt{R^2/2-\sigma^2/28})$ and its two equal normal offsets' difference by $(R/\sqrt2)(.03\pi)$. Thus the physical half contractions are below $.2665$ and $.3205$ respectively. The measured 113-step values $.295235$ and $.334321$ still have substantial Gram errors. The proof does not fix either terminal pose or prohibit a different material-displacement witness. It concerns the named analytic initial metric; the common finite primitive has to be compared to that metric if the conclusion is applied to it.

## The signed spherical corners exclude both old amplitude witnesses

The preceding bound allowed either sign of an elliptic patch. On this particular closed sphere its signed curvature measure forces the convex choice on all four genuine spherical corners, in every exact embedded realization. This sharpens the tip chord to greater than $.509$ and the lower-quarter chord to greater than $.344$. Thus **neither of these two pairs, separately or by taking their maximum, can certify $.3D_0$** on any such embedding. Their failure as lower-bound witnesses leaves the full, rigidly registered material displacement open.

Orient the embedded sphere by its outward normal. For each regular Gauss value $n$ there is at least one global supporting point with outward normal $n$ and with positive Gauss curvature, of the convex sign for its second form. Indeed maximize $x\cdot n$ on the compact enclosed body; the curvature there is semidefinite and regularity of $n$ makes it definite. The numbers of positive and negative Gauss preimages differ by one, since the outward Gauss map has degree one. Therefore the number of elliptic preimages of the *opposite* sign of the second form is no greater than the number of negative Gauss preimages. Integrating by the area formula shows that the total Gaussian area of all such inward-curving elliptic patches is no greater than $\int K_-\,dA$. The $C^1$ Gauss map of a compact $C^2$ surface has critical values of measure zero by the equal-dimension form of Sard's theorem.

For this reference, the ends inherited from the straight rounded body are convex. On the central band $K\,dA=-k(s)h_{pp}\,dp\,ds$. The positive variation of $h_p$ around the convex section is two, so the whole negative curvature mass is $.06\pi$. Each true spherical corner in the material has $r=\sqrt{R^2-\sigma^2/14}$ and, in signed coordinates about its center, consists of $x_1>\sigma/2,\ x_2>\sigma/2$ on the radius-$r$ sphere. It contains the spherical cap of angular radius $\pi/6$ about $(1,1,0)/\sqrt2$, in unit angular coordinates. Each of its points has the first two components at least $\cos(5\pi/12)$. Its Gaussian area is $\pi(2-\sqrt3)>.06\pi$. Since the second form cannot switch its definite sign on a connected $K>0$ patch, all four full patches have the convex sign in the new embedding.

Return to the complete family of planar quarter arcs in the preceding section. On either curved side keep those with $|c|\ge.01$; the flat sides and the omitted curved endpoints comprise less than $.115$ of the rim arclength. To see this, the two flat lengths total $4W=.08$. On each omitted curved interval, $0\le |y|-W=b|c|<.01(R+\sqrt2\sigma)<.001051$ and $|dh/dy|=|p_\sigma'(|y|-W)|/(2|h|)<.011$. Its length is less than $.001052$. There are four intervals and $P>.739$.

On a retained quarter arc the portion with $x\ge\sigma,\ b|c|\ge\sigma$ lies in one of the genuine spherical patches. The length outside it is less than $104\sigma$. Here are details for the thin ends. On $x\le\sigma$, $b>R/2$ by the defining equation, and the derivative of $p_\sigma(b|c|)+b^2d^2$ with respect to $b$ is at least $2b-\sigma$. Its total drop there is at most $\sigma^2$. The length is at most the sum of the changes of $x,b$, hence less than $2\sigma$. At the other end $b\le100\sigma$, $x>R/2$ and $p_\sigma'(x)\ge R-\sigma$. Thus $d_0-x\le (100\sigma)^2/(R-\sigma)<\sigma$ and the omitted length is at most $101\sigma$.

Use the material-relative orthogonal frame $Q$ which sends initial tangents to their final tangents and the initial outward normal to the final outward normal. One can choose the Euclidean orientation of the final embedding so the induced intrinsic orientations agree, without changing chords or either displacement measure. On the true spherical region the [relative-frame estimate](R938-positive-curvature-cap-control-from-the-normal-tube-and-the-relative-material-frame.md) gives $|Q'|\le C-1/r<.601$ per unit arclength: the two positive principal magnitudes lie between $\tau/r^2$ and $C$ and the matched reference endomorphism is scalar. On the two omitted parts use $|Q'|<21$, since $|S_Y|\le C$ and the original straight cap satisfies $|S_X|<10$. For the latter bound, its defining Hessian has norm at most two. Its gradient differs by at most $\sqrt2\sigma$ from $2(x,bc,bd)$, whose norm is at least $2R$, as above. The whole estimate only uses two spatial derivatives. For the relative frame $Q_0$ at the beginning of the arc, integration gives
$$
 |\Delta Y-Q_0\Delta X|
 \le .601\,l^2/2+21(104\sigma)l < .0083.
$$
In the original straight cap $\Delta X=d_0\,u_{\rm ref}-b_{\rm start}(0,c,d)$ in the signed axial and transverse frame, where $R\le b_{\rm start}\le R+\sqrt2\sigma$. The original rim normal differs from $(0,c,d)$ in length by at most $2\sigma/(2R-\sigma)$, using the gradient with $x=0$. Also $0<d_0-R<\sigma$. Since $Q_0$ matches both tangents and normals, writing $n$ for the new outward rim normal gives on every retained arc
$$
 |\Delta Y-(R u_0-R n)|<.0085 .
$$
For the omitted arcs the general estimate in the preceding section gives instead $.10855+(R-\tau)+R<.2199$. The mean error on the entire circle is therefore less than $.0085+.115(.2199-.0085)<.033$.

The outward normal around each rim is, with a single sign, $e\times T$. The closure $\langle T\rangle=0$ and the original Wirtinger estimate give
$$
 |\langle n\rangle|
 \le\sqrt{\langle|e-v|^2\rangle}
 =\sqrt{1-|v|^2}<.506.
$$
The tip chord now differs from the norm of $\int v\,ds+R(v(-L/2)+v(L/2))$ by at most
$$
 .0099+2(.033+R\cdot .506)+W^2/\tau < .187 .
$$
For the endpoint weights $R$ the total weight is $.99$ and the scalar variance is $(L^3/12+2R L^2/4)/.99<.073$. The resulting lower bound on the axial chord is
$$
 .99\sqrt{.744-1.84^2(.073)}-.187 > .509 .
$$
Its adjacent material quarter-tip arcs therefore give lower-quarter chord greater than $.344$. The half contractions are bounded above by $(.993-.509)/2=.242$ and $(.936-.344)/2=.296$. Each is less than $.2964<.3D_0$. For lengthening, go along $y=0,h=R$ across the cylinder and along its two meridian quadrants to the axial tips. Its total material length is at most $.78+.105(.03\pi)+\pi(R+\sqrt2\sigma)<1.121$. The initial axial chord exceeds $.988$, so that pair can lengthen by less than $.133$. The initial lower-quarter chord exceeds $.988-2(.0825)>.823$. Its true distance through the two tips is below $1.121+2(.0825)=1.286$, so its chord can lengthen by less than $.463$. Even the larger of these length increases is below $.6D_0$. This is a restriction on using these particular two chords to certify material motion. The defining displacement uses every material label and minimizes over both components of the Euclidean group. A physical search can keep the registered witness while increasing both of these short chords.
