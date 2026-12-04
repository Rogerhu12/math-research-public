# A single registered Smyth disk forces reach below .3027 on every one-ppm completion

Let the complete $W=.15$, $h=1.17$, $0\le a\le1$ Smyth disk sit in a closed embedded $C^2$ sphere. Assume the intrinsic material quarter shift sends its two opposite strong rim labels to the two opposite weak rim labels and distorts all induced lengths by a factor at most $k=1.000002$. Then the reach of the completed surface is strictly less than $.3027$. In particular every thick completion satisfying $\operatorname{reach}\ge D/10$ has $D<3.027$. This applies when the induced metric is within relative error $10^{-6}$ of any rotational reference in the prescribed angular registration, since the true length distortion is at most $\sqrt{(1+10^{-6})/(1-10^{-6})}<k$. Every part of the other pole and free annulus may be chosen independently, including asymmetric continuations of the two initial tangent rays.

## Two unrestricted spatial geodesics

Write the two strong positions as $p_\pm=(\pm R,0,z_0)$. Their outward meridian unit tangents are $v_\pm=(\mp m,0,-c)$, where $m=-\cos\theta$, $c=\sin\theta$. The [true hard-rim enclosures](R938-the-fixed-moderate-smyth-poles-exclude-every-quarter-swapped-mirror-bridge-at-one-part-per-million.md) give $.3644<R<.365549$, $2.229<\theta<2.24$, $0<m<.62$, and weak horizontal radius $R_w>.996690$. Each pair belongs to the one original upper disk. Only its true boundary position and tangent enter below.

Assume reach at least $r=.3027$. Launch any unit-speed induced geodesics $p_\pm(t)$ with those initial data. The complete surface supports such continuations through $s=r(2.229-\pi/2)<.201$. For $C^2$ embeddings the Christoffel coefficients are continuous, so local existence suffices. Compactness and unit speed continue a branch to this finite time. The extrinsic acceleration is normal and has norm at most $1/r$. No uniqueness or prescribed material path is needed.

For a unit vector $d=(x,y,z)$, a unit tangent initially making dot product $a$ with $d$ can have dot product at most
$$
 f_\delta(a)=\cos((\arccos a-\delta)_+),\qquad \delta=t/r .
$$
This is concave in $a\in[-1,1]$. Its lower branch is $a\cos\delta+\sqrt{1-a^2}\sin\delta$ up to $a=\cos\delta$, meeting the constant one with zero slope. Apply it to the positive velocity of one ray and the reversed velocity of the other, whose initial dot products are $-mx-cz$ and $-mx+cz$. Concavity yields
$$
 d\cdot(p_+(s)-p_-(s))\le
   2Rx+2\int_0^s f_{t/r}(-mx)\,dt.
$$
The right side increases for $-1\le x\le1$. Indeed where $|a|\le m$ the slope of $f_\delta$ is at most $1/\sqrt{1-m^2}$, by its angle formula (and is zero on saturation). Thus the derivative after dividing by two is at least $R-ms/\sqrt{1-m^2}>.20$. The entire three-dimensional chord is consequently bounded by the support at $x=1$. Since $\theta\ge2.229$ throughout the initial enclosure,
$$
 \frac{|p_+(s)-p_-(s)|}{2}
 \le R+\int_0^s\cos(2.229-t/r)\,dt
 < .365549+r(\sin 2.229-1)< r .
$$
For example $\sin 2.229<.792$ follows by using the alternating series through degree five for $\sin(\pi-2.229)$ and $\pi<3.141593$.

## Moving the two endpoints

The positive-reach chord bound gives induced distance at most $\pi r$ between the two geodesic endpoints. The material quarter shift then puts their images at Euclidean distance at most $k\pi r<.952$. Each image is also at induced distance at most $ks$ from its own weak hard starting label, by transporting the entire geodesic. The two images therefore have Euclidean separation at least $2R_w-2ks>1.59$. This proves the assertion using only induced lengths and data on the retained disk.

The [six-label displacement and spherical mark](R938-one-nonround-smyth-pole-and-a-round-receiving-cap-suffice-for-the-macroscopic-material-mark-and-a-changing-image.md) still use their stated pole placement and diameter budget. This reach estimate applies also when the free surface has neither of the vertical reflections and its true geodesics leave their initial meridian planes. It leaves the design radius $.29$ open.

## The same single disk pays the material displacement of every thick completion

Suppose also that $\operatorname{reach}\ge D/10$, the reference error is at most $10^{-6}$, and the two material poles lie on the same vertical axis at separation at least $1.30$. The final material quarter displacement after any Euclidean registration is then greater than $.913$, hence greater than $.3D$. In fact the reach bound above gives $.3D<.9081$. The pointwise length comparison holds with the same $k<1.000002$ for **each** material rotation, including all four powers of the quarter shift.

Here is a finite-error estimate for continuing a set of hard markers a short distance past any hard circle. Use a unit-speed induced geodesic $\gamma$ consisting of a known inward segment $[-s,0]$ and an arbitrary continued branch $[0,s]$. For a reference isometry $\sigma$ with induced length distortion at most $k$, put $B=\sigma\gamma(-s)$, $A=\sigma\gamma(0)$, $Y=\sigma\gamma(s)$, writing positions in the actual world. Assume the known image segment from $B$ to $A$ is also a true unit-speed geodesic and let $T$ be its directed terminal tangent. Suppose $s/r_0<1/2$ and actual reach at least $r_0$. Each original tangent on $[-s,s]$ has dot product at least $\cos(|t|/r_0)$ with the midpoint tangent. Thus the source chord is at least $2r_0\sin(s/r_0)$. The induced distance of its image endpoints is at least $2r_0 k^{-1}\sin(s/r_0)$. Inverting the short-chord bound (or using $|Y-B|\ge 2r_0$ directly) gives
$$
 |Y-B|\ge 2r_0\sin\big(k^{-1}\sin(s/r_0)\big)\ge 2s(1-\eta),
 \qquad \eta=k-1+s^2/(3r_0^2).
$$
The second inequality follows twice from $\sin t\ge t-t^3/6$. Since $|Y-A|\le ks$, $|A-B|\le s$ and $|(A-B)-sT|\le s^2/(2r_0)$, the parallelogram identity implies
$$
 |Y-(A+sT)|\le s\sqrt{2(k^2-1)+8\eta}+s^2/(2r_0).
$$
This argument asks for a hard geodesic on the known side of the rim. Its continued images on the free side may be arbitrary material paths.

The opposite weak hard points give $D>1.99338$, so $r_0=.199$ is available. Set $s=.005$ and rotate one continued strong geodesic by the four phases $0,\pi/2,\pi,3\pi/2$. The four backward traces are unit-speed radial geodesics of the genuine Smyth disk. With $\eta<.000214$ all four new true endpoints differ by less than $.000272$ from their four linear extrapolations. Those extrapolated points still have the two axial pairs in the six-label calculation. On the strong and weak axes their outgoing velocities have radial and vertical components $(\cos\theta_s,-\sin\theta_s)$ and $(\cos\theta_w,-\sin\theta_w)$. The same directed hard data give $\cos\theta_s<-.60$, $\sin\theta_s>.78$, $\cos\theta_w>.99$ and $\sin\theta_w<.111$. The extrapolated radius and height gaps therefore exceed
$$
 .996690-.365549+.005( .99+.60),\qquad
 .9924547-.341536+.005( .78-.111).
$$
Their squared sum exceeds $.914^2$. Both extrapolated radii exceed $.359$ and $.996$, and the height gap remains below $.73$. Hence their radius product exceeds half the squared height gap, exactly as required for the orthogonal trace argument in the [six-label theorem](R938-one-nonround-smyth-pole-and-a-round-receiving-cap-suffice-for-the-macroscopic-material-mark-and-a-changing-image.md). That calculation bounds the extrapolated six-label discrepancy below by $.914$, also on the improper branch since $1.30/\sqrt2>.914$. Replacing source and target by their actual endpoints costs at most $2(.000272)$ for every rigid motion. The claimed $.913$ follows.

Only the original north disk and the aligned pole positions are required here. For the marked-family application take the swept dent in a round open patch near the southern pole, separated from the north-rim points and their $.005k$ neighborhoods. This leaves all six labels used above unchanged. The positive displacement margin also permits a sufficiently small uniform change of diameter. The construction of one complete thick sphere with the required metric and the actual image-separating dent remain independent requirements.

## An aligned reflected copy cannot supply the other hard disk at any axial separation

Consider replacing the free receiver by an equally large copy of this entire Smyth disk, reflected in a horizontal plane. Its two horizontal principal axes are parallel to the respective upper axes, the polar centers are on the same vertical line, and the labels on each disk use its rotational metric. An independent constant angular phase and either orientation on each disk are allowed. There is no thick completion within one part per million under these assumptions, for any pole separation. In particular this replacement cannot eliminate the receiving boundary condition. The proof imposes no symmetry on the free annulus.

Translate the origin vertically to the plane midway between the two poles and write $Z$ for the height of the upper strong-axis boundary point and $Z_w$ for that of either upper weak-axis boundary point. The lower values are $-Z,-Z_w$. The upper pole is above the plane. If $Z\le0$, the upper strong meridian meets the plane and its reflected copy has the same point, contradicting embedding of the two material disks. Thus $Z>0$ and $Z_w>Z+.6509$. The two weak points on opposite horizontal rays of the upper rim yield $r=D/10>.199$. The single-disk result already gives $r<.3027$. Use $k<1.000002$ for the material quarter shift.

Select the strong points on the **same** horizontal ray, one on each disk. They have vertical separation $2Z$ and outward material tangents $(-m,0,-c)$ and $(-m,0,c)$ after choosing the positive $x$ axis along their common ray. Here $.60<m<.62$, $.78<c<.8$ and $m^2+c^2=1$. A single material shift by $\pi/2$ on the completed rotational reference takes these strong labels to weak labels on their respective disks, irrespective of the two choices of angular origin and orientation. Their vertical separation becomes $2Z_w$. If $0<Z<r$, the original strong chord is shorter than $2r$, whereas $2Z_w>1.3018>k\pi r$. This contradicts the reach distortion inequality.

Suppose $Z\ge r$ and follow the actual unit geodesic from each of these strong points for $s=.8r$ in the indicated tangent direction. For a spatial unit vector of vertical component $w$, the two initial tangent projections in the difference of the developments have mean $-cw$. Concavity of $f_\delta$ from the first section bounds the directed chord by
$$
 2Zw+2\int_0^s f_{t/r}(-cw)\,dt .
$$
Concavity also bounds $f_\delta'(-cw)$ above by $f_\delta'(-c)=\cos\delta+(c/m)\sin\delta$. Hence the last display increases in $w$; its derivative is at least $2[Z-.8r(.718+(.8/.60)\,.304)]>0$. Evaluation at $w=1$ bounds the spatial chord by
$$
 2[Z-r(c\sin(.8)-m(1-\cos(.8)))]<2(Z-.370r).
$$
The shifted endpoints each lie within $ks$ of their own weak hard point. Their chord is at least $2(Z_w-ks)>k\pi r$. Consequently $Z\ge1.370r$.

For the diameter use a *different pair*, the upper weak point on the positive $y$ ray and the lower weak point on the negative $y$ ray. Each admits an interior tangent ball of radius $r$, using smaller radii and passage to the limit if necessary. These two centers have horizontal separation at least $2(.9966-.110r)$ and vertical separation at least $2(Z_w-r)$. The true horizontal normal component along each of the weak axes has absolute value below $.110$. The separation bounds hold for either choice of surface orientation. Two balls in the bounded solid give center distance plus $2r$ at most $D=10r$. It follows that
$$
 16r^2\ge(.9966-.110r)^2+(.6509+.370r)^2 .
$$
The left side minus the right side is strictly increasing on $[.199,.3027]$ and is still below $-.04$ at the right endpoint. This excludes every height. A receiving cap with a different shape or genuinely different orientation has different hard pairs and remains a separate problem.
