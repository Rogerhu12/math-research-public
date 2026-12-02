# A short anisotropic ring and a wide turning cap with a global initial normal tube

**Proved.** The short-wide input is a closed $C^2$ sphere with initial reach at least $.235$ and initial image diameter $2\le D<2.081$. Its waist-normal geodesics cross the entire ring and mantle and cover the true spherical polar circle without a caustic. This fixed initial metric differs from that of the $.47$ ring and $.24$ turning radius.

## Ring and prescribed meridian

Set $R=.235$, $h=.01$, $d_0=.0005$, $l=.105$, $B=.001$, $r_f=.85$, $d=.55$, $d_*=.551$ and $\epsilon=10^{-5}$. Keep the circular waist and straight collars through height $z_0=h+d_0=.0105$. On auxiliary $0\le z\le l$ use the normal-angle support
$$
H=1-R+.35B\sin^4(\pi z/l)w(\phi),\qquad
w=.02+.98\cos^{96}\phi .
$$
The physical ring is its outer $R$-parallel. With $q=(1+H_z^2)^{-1/2}$ and $\rho=H+H_{\phi\phi}$ one has $\rho\ge.765-.35(.001)(96)>.731$, because $w\ge0$ and $w''\ge-96$. Also $(H_{zz})_+\le.35(4)(.001)(\pi/.105)^2<1.254$; the trigonometric factor is $3x-4x^2\le1$ for $x=\sin^2(\pi z/l)$.

For a signed physical offset $a\in(-R,R)$ put $T=R+a\in(0,.47)$. Its height $Z=z_0+z-TH_zq$ has $Z_z=C_T=1-TH_{zz}q^3>.410$. Each offset spans the same slab $[z_0,z_e]$, $z_e=z_0+l=.1155$. The fixed-height curvature radius and variation of horizontal support are
$$
P_T=\rho+Tq+Tq^3H_{z\phi}^2/C_T>0,\qquad
(\partial_T\bar H)_Z=1/q>0 .
$$
Thus all these convex sections are embedded and strictly nested. At $T=R$ their support is at most $1+.35B$, and all the initial ring points have norm at most $\sqrt{1.00035^2+.1155^2}<1.008$. [Signed-support lemma](R938-an-area-preserving-anisotropic-flare-with-a-global-normal-tube.md)

From the upper pole toward the equator use meridian arclength $v$ with radial and vertical velocities $(p',z_m')=(\cos\beta,-\sin\beta)$. Initially prescribe $\beta=v$ through $d_*$, then constant $d_*$ for length $S$, then slope $1/r_f$ until vertical, then constant $\pi/2$. Extend the first linear portion past zero. For the ideal unsmoothed meridian the final radius equals one precisely at
$$
S_*=(1-r_f)(1-\sin d_*)/\cos d_*,\qquad .083<S_*<.085 .
$$
The latter bounds follow from $.523<\sin d_*<.524$ and $.852<\cos d_*<.853$.

Convolve $\beta$ in $v$ with the normalized even smooth mollifier $\exp[-1/(1-(v/\epsilon)^2)]$ supported on $|v|<\epsilon$. End at $v_e=d_*+S+r_f(\pi/2-d_*)+\epsilon$ with vertical tangent and zero meridional curvature. The exact sphere persists through $v=d$. The ideal angle is $1/r_f$-Lipschitz, so the angular perturbation is at most $\epsilon/r_f$. At $S_*$ the common length is less than $1.51$, giving a total radial-integral change less than $(1+1.51/r_f)\epsilon<2.78\epsilon$, including the extra end interval. The three smoothing neighborhoods are disjoint. Increasing $S$ translates the last two neighborhoods together and adds the same length at constant angle $d_*$. The exact radial integral thus has slope $\cos d_*>.852$ in $S$. A unique $|S-S_*|<3.3\epsilon$ gives $p(v_e)=1$. Place the equator at height $z_e$ and reflect the complete upper surface below the waist.

## Diameter

The ideal spherical piece at $S_*$ has center height $z_e-S_*\in(0,.033)$: substitute the formula for $S_*$ into $z_e+1-\cos d_*+S_*\sin d_*+r_f\cos d_*$ for the pole height. The ideal outer arc lies on a circle of radius $.85$ about $(.15,.1155)$ in the meridian plane, so its norm is at most $.85+\sqrt{.15^2+.1155^2}<1.0394$. The straight segment stays in the ball containing its two endpoints.

At fixed $S$ the integrated unit velocities on the common interval differ by at most $1.51\epsilon/r_f$. The vertical translation used to fix the equator changes by at most $1.51\epsilon/r_f+\epsilon$. The extra end interval stays within $\epsilon$ of its initial endpoint. Changing $S$ to $S_*$ costs at most $2|S-S_*|$ in positions: match the corresponding pieces and endpoints of the straight segment, allowing its length change and the height-placing translation. The total positional change is bounded by $(2(1.51)/.85+2+6.6)\epsilon<.00013$. Every initial point has norm less than $1.03953$, giving $D<2.081$. The waist has two points at distance two.

## The global signed tube and reach

The upper mantle has outward meridian normal $(\sin\beta,\cos\beta)$. Its signed physical parallel satisfies
$$
p_a=p+a\sin\beta,\quad z_a=z_m+a\cos\beta,\quad
(p_a',z_a')=(1+a\beta')(\cos\beta,-\sin\beta).
$$
Here $0\le\beta'\le1/.85$ and $1+a\beta'>0$. On the sphere $p=\sin\beta$ and on the remainder $p\ge\sin d>.522$, so $p_a$ stays positive off the smooth pole. The height decreases strictly from $z_{\rm pole}+a$ to $z_e$. At fixed regular height $(\partial_a p_a)_{z_a}=\sin\beta+\cos^2\beta/\sin\beta=1/\sin\beta>0$. Admissible $a$ form an interval since the height range is $[z_e,z_{\rm pole}+a]$. At the pole the radius vanishes for just the signed offset corresponding to that pole height. All signed mantle parallels are therefore mutually disjoint.

At the far circle the mantle parallel has radius $1+a$ and height $z_e$, exactly the ring parallel. At the near circle the ring parallel has radius $1+a$ and height $z_0$, exactly the straight cylinder parallel. The latter has radius $1+a$ throughout $[-z_0,z_0]$. The interiors of the two mantle slabs, two ring slabs and the central cylinder slab are disjoint in height. Each common circle has just the one glued parametrization. This proves signed-normal-map injectivity including pairs from different pieces and opposite halves. The ring bulge vanishes to fourth order at both ends, and its height correction starts in cubic order, so its second jets match a cylinder. On the mantle the vertical tangent has $\beta'=0$ at the far seam. Both poles are spherical neighborhoods. The joined surface is closed and $C^2$. Every point at distance less than $R$ from this compact surface has a nearest foot on a normal line of length less than $R$; signed normal injectivity makes the foot unique.

## Actual waist-geodesic registration

Use the [physical ray and Jacobi equations](R938-a-thick-closed-source-and-the-true-boundary-of-an-exact-moving-polar-disk.md) for the new support. With transverse angle $\alpha=0$ initially and ray arclength $r$ they are
$$
\phi'=(\sin\alpha-H_{z\phi}q\cos\alpha/C_R)/P_R,\quad
z'=(q\cos\alpha+Rq^3H_{z\phi}\phi')/C_R,\quad
\alpha'=-H_zq\phi',\quad K=-H_{zz}q^4/(P_R C_R).
$$
The maximum derivative magnitude of $B\sin^4(\pi z/l)$ is $(3\sqrt3/4)B\pi/l<.039$, giving $|H_z|<.01365$. Also $|w'|\le .98\sqrt{96}(95/96)^{95/2}<5.9$, so $|H_{z\phi}|<.081$, $C_R>.705$ and $P_R>.965$. Therefore $|\phi'|<1.037|\alpha|+.120$ and $|\alpha'|<.0146|\alpha|+.00168$. Until $.11$ or exit Gronwall gives $|\alpha|<.00019$. The physical height speed $q\cos\alpha>.9998$ makes the true exit time $r_e<.106$, and the numerator of $z'$ exceeds $.997$.

Each of the positive and negative parts of $.35(B\sin^4(\pi z/l))''$ has integral at most $2(.35)(.039)$. Changing variables from $r$ to $z$ in the curvature formula gives $\int K_+dr,\int K_-dr<.0285$. Here the ring arclength is reset to zero at its lower edge; the preceding straight cylinder leaves the Jacobi data unchanged. The transverse Jacobi length starts from $j=1,j'=0$. Its Volterra formula gives $\sup j<1/(1-.106(.0285))<1.004$, $j>1-.106(.0285)(1.004)>.9969$ and $|j'_e|<.029$. This prevents a ring caustic.

On the rotational mantle the Clairaut constant is $c_0=\sin\alpha_e$. In inward meridian length $s_m$ the rotational Killing Jacobi field has normal component $j_1=\sqrt{p^2-c_0^2}$. Since $p\ge\sin d>.522$ and $v_e-d<.96$,
$$
J=\int\frac{ds_m}{p^2(1-c_0^2/p^2)^{3/2}}
<\frac{.96}{.522^2(1-(.00019/.522)^2)^{3/2}}<3.53 .
$$
The reduction-of-order formula reads $j=j_1[j_e/j_1(0)+j'_e j_1(0)J]$, with $J$ integrated to the given latitude. The bracket exceeds $.9969-.029(3.53)>.894$. All rays cross every latitude transversely. The local angular hit maps have degree one and hence cover their circles diffeomorphically. The true far angles, arclengths and oblique directions concern this new reference. This establishes the initial closed sphere and its registration; a full noncircular closed isometric motion with the required reach remains open.
