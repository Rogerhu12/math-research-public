# Even the centerline jets of the screw at zero pitch force too large an initial closed diameter

**Proved.** No $C^2$ closed embedded surface containing a positive-width neighborhood of the entire original centerline of the [widened screw](./R940-an-exact-screw-band-can-be-widened-at-its-two-crossing-strands-and-an-oblique-return-ribbon-has-six-independent-rigid-controls-in-each-gap.md) at pitch zero can have reach at least one tenth of its own diameter. The reach to diameter ratio is below $.099883$ even for arbitrarily thin such neighborhoods. Retaining the two indicated outer material sites lowers this bound to $.09310$. The proof uses no return annulus, seam, topology of the proposed filling, metric of the filling or later pose. It rules out keeping that initial strip physically unchanged while redesigning the rest of the surface. The obstruction survives sufficiently small changes of its finitely many jets.

## The diameter paid by interior balls

Let $N$ be the outward normal of any connected closed embedded surface $S$ of reach at least $R>0$. Write $D$ for its diameter. For $p,q\in S$ put $d=p-q$ and $e=N_p-N_q$. Then
$$
               D\ge 2R+|d-Re|.                                      \tag{1}
$$
Indeed the radius $R$ open balls centered at $p-RN_p$ and $q-RN_q$ avoid the surface by the normal tube condition. One may first use any smaller radius and pass to the limit. Both balls lie in the bounded component because they contain points on the short inward normals. The diameter of the closure of this component equals $D$, since a distance-maximizing pair cannot have either end in its interior. Opposite extremities of the two balls give (1). No second ball on the outer side has been used.

If a retained connected patch has a known continuous normal $n$ with unknown global sign, put $e=n_p-n_q$. Suppose the retained data also include a second pair with differences $Od,-Oe$ for an orthogonal $O$. Testing both pairs takes care of both possible orientations and gives
$$
       D/R\ \ge\ 2+\sqrt{|d|^2/R^2+2|d\cdot e|/R+|e|^2}.             \tag{2}
$$
Thus a necessary radius for $D\le10R$ is
$$
    R\ge \frac{|d\cdot e|+
          \sqrt{(d\cdot e)^2+(64-|e|^2)|d|^2}}{64-|e|^2}.          \tag{3}
$$
In particular (2) also holds for a single pair perpendicular in these differences. For generating other starting shapes one can use (1) with each of the two possible global choices, retaining a single sign throughout a connected patch.

## Explicit upper radius and two lower radii

Write $f=\sin(w/2)$, $r=12/5+\sin w$, $\theta=s+7f/10+2f^7/5$, $E=(\cos\theta,\sin\theta,0)$ and $Z=(0,0,1)$. Use the [actual screw input](./R940-all-ordered-normal-balls-of-the-actual-moving-tapered-screw-strip-pass-through-the-full-pitch-interval.md) at $h=0$, with
$$
  X=rE-\tfrac{16}5\cos(w/2)Z,\qquad
  n=\frac{-\tfrac85 f E+\cos(w)Z}{\sqrt{\cos^2 w+\tfrac{64}{25} f^2}} .
$$
A translation in height is immaterial. The substitution $(s,w)\mapsto(-s,w+2\pi)$ gives $(OX,-On)$ for $O=\operatorname{diag}(1,-1,-1)$. It suffices that these paired data are retained.

Locally this is a surface of revolution in $(\theta,w)$. On its meridian the absolute curvature, obtained by the planar determinant of the first two derivatives divided by the cubed speed, is
$$
     \frac{\tfrac45\sqrt{1-z}(1+2z)}
           {(1-\tfrac{36}{25}z+4z^2)^{3/2}},\qquad z=\sin^2(w/2).
$$
It is a normal curvature at every angular position. Set $z=(12/25)^2$ at a retained centerline foot. Its reciprocal is less than $.806$ by squaring, so $R<.806$ for any possible normal tube.

On the centerline $s=0$ use $w=\pi/9$ and $w=2\pi+4\pi/9$, and also their partners under the substitution. Direct substitution gives
$$
  34.93818<|d|^2<34.93820,\quad
 -3.32947<d\cdot e<-3.32945,\quad
 2.14542<|e|^2<2.14544.
$$
For reproducibility the two positions and normals are given here to within $2\cdot10^{-9}$ in each component.

|foot|position|normal|
|---|---|---|
|first|$(2.721787344,.332487775,-3.151384810)$|$(-.281442298,-.034380395,.958962054)$|
|second|$(3.020714309,-1.527157029,2.451342218)$|$(.879978023,-.444883059,.166486465)$|

These enclosures follow, for example, by using $3.14159265358979323846<\pi<3.14159265358979323847$, removing the $2\pi$ shift by the indicated symmetry, and summing the sine and cosine Taylor polynomials through degree 24 with error at most $1.5^{25}/25!$ for each remaining argument. Enclose each positive square root by rounding its endpoints outward to multiples of $10^{-13}$, checked by squaring. Equations (2) and (3) give $D/R>10.01175$ and, if $D\le10R$, $R>.8073$, already incompatible with the focal bound.

For the full actual tapered strip take $(s,w)=(7/20,\pi/3)$ and $(-7/20,7\pi/3)$. The taper is one at these stations. Now $d$ lies in the $yz$ plane and $e$ is parallel to the first coordinate direction. Here $\theta=7/10+1/320$ at the first foot,
$$
 |d|^2=4(12/5+\sqrt3/2)^2\sin^2\theta+768/25,\qquad
 |e|=\frac{(8/5)\cos\theta}{\sqrt{.89}}.
$$
Thus $|d|>6.96844$, $|e|>1.29374$, by the same Taylor bounds. Formula (2) gives $D/R>10.74196$ and (3) would require $R>.88267$. Even if a seam cuts away the exact outer boundary stations, the latter estimates persist when the same jets are approached from within the retained material.

All contradictions use strict inequalities on positions, first and second jets only. For perturbed data the two separate tests (1) can be used continuously with either sign, even if the reflection identities are lost. The zero-pitch physical geometry itself or the choice of initial time must therefore change for a viable closed film based on this core.