# A two-mark test on the round trip requires changing the arcs

**Proved.** Use the [four complete meridional annuli](./R940-four-complete-rigid-meridional-annuli-on-a-moving-tilted-waist-through-a-round-member.md). Take the local restorations finished within $.04$ of each axis and smooth the profile switch inside a radius below $.001$. Keeping the indicated two marks in the round and high-curvature poses and retaining the initial diameter lower bound of that carrier excludes **any** completion with the required reach and common metric error at most $.00025$. Even the widths of the annuli can be arbitrarily small. The test uses no interior path on the old four disks.

Use the material angle $s=P$ at the initial pose. Compare its meridian point at $\phi=v/R=-.476$ with the waist point $s=P+.113$. Write $\sigma=.113,\alpha=.95,R=.267$. In the two poses the original data on this interval have $b=0$ and constant $a=k$ with
$$
         k_0=\sqrt{1-\alpha^2},\qquad
         k_1=(1-\alpha\cos(.015))/\sin(.015)
$$
for the round and initial members respectively. The first mark is unchanged by the local corrections because the axial frame was preserved. The second is beyond the restoration and still in the untouched plateau. Thus the chord can be evaluated on the **uncorrected** reference circles. In the starting frame $(T,U,n)$ the two vectors from the axis point are
$$
 (0,R\sin\phi,R(1-\cos\phi)),\qquad
 (\sin(l\sigma)/l,-\alpha A,-kA),\qquad
 l=\sqrt{\alpha^2+k^2},\quad A=(1-\cos(l\sigma))/l^2 .
$$
Their squared distance is
$$
 D_k^2=2A(1+R\alpha\sin\phi+Rk(1-\cos\phi))+2R^2(1-\cos\phi).
$$
The two distances obey
$$
 .16504778<D_{k_0}<.16504780,\qquad
 .16804869<D_{k_1}<.16804872 .
$$
All numerical inequalities here follow for instance by the sine and cosine series through degree 16 with absolute remainder bounded by $1/17!$ on these arguments and squaring the positive endpoints.

The two meridians through $P,3P$ give the initial diameter bound
$$
       D_0\ \ge\ 2(x+R n_x(P)+R)>2(.994+.267(1+.108))>2.578
$$
by taking their extreme $x$ coordinates. Therefore take $r=.2578$ for the two-sided reach. In the round pose the intrinsic distance between the marks is at most $2r\arcsin(D_{k_0}/(2r))<.1680051$, since $2r\sin(.1680051/(2r))>.16504787$.

For clarity, the reach estimate here follows by projecting the chord onto the surface, first to get some short path. Equivalently one can apply the following continuation argument. A chord of length $d<2r$ has its whole straight segment inside the uniqueness tube, and the projection is continuous. For any point on the segment the projected point has distance at most $d$ from the initial endpoint, by using the other endpoint as competitor. The intrinsic distance from the start along this continuous projected path therefore never reaches $\pi r$: at the first such point the minimizing geodesic of length $\pi r$ would have chord at least $2r$. Indeed every unit geodesic of length $L\le\pi r$ has curvature at most $1/r$ and its chord squared is at least $\int_0^L\int_0^L\cos((s-t)/r)\,ds\,dt$. This proves the claimed inverse bound as well.

With common relative error $\epsilon$ the intrinsic distance can grow by at most $\sqrt{(1+\epsilon)/(1-\epsilon)}$. But
$$
                 .1680051\sqrt{1.00025/.99975}<.16804869 .
$$
This proves the exclusion. The comparison involves the **intermediate** pose. The end registrations alone do not give these two curvatures. One can change the input without discarding the entire construction by turning around at a smaller inclination amplitude, by changing the meridian profile, or by changing which waist points get restored before $\sigma$.
