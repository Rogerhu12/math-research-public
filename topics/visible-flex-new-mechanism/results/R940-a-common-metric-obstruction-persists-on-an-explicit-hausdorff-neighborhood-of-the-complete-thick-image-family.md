# Persistence of an intrinsic obstruction under genuine image perturbations

Let $S,S'$ be connected, compact, embedded, boundaryless $C^2$ surfaces in $\mathbb R^3$, both of reach at least $r$. Suppose $d_H(S,S')\le dr$ with $0<d<1$. Write $k=2(2-d)/(1-d)$ and suppose $kd<1$. For the nearest-point projection $P:S'\to S$ we have
$$
 (1-kd)G_{S'}\ \preceq\ P^*G_S\ \preceq\ (1-d)^{-2}G_{S'} .
$$
The projection is a diffeomorphism. The argument applies at each actual time and involves no prespecified material correspondence between the two surfaces.

Orient $S$ and write $f$ for its signed distance on the open $r$-tube. Its Hessian has operator norm at most $1/[r(1-d)]$ on $|f|\le dr$, by the normal-coordinate formula. Fix $p\in S'$ and run the unit-speed geodesic of $S'$ in either direction from any unit tangent $v$. Its acceleration has norm at most $1/r$. Hence $|(f\circ\gamma)''|\le M=(2-d)/[r(1-d)]$. Completeness supplies any required pair of times $\pm h$. By choosing the sign of $v$, take $(f\circ\gamma)'(0)\ge0$. The Taylor inequalities at both ends show
$$
 h(f\circ\gamma)'(0)\le dr-|f(p)|+Mh^2/2 .
$$
Minimizing in $h$ bounds the square of the sine of the angle between the two tangent planes by $k(d-|f(p)|/r)$. This also gives zero derivative if $|f(p)|=dr$.

Set $u=|f(p)|/r$. Orthogonal projection between the tangent planes has least singular value the cosine of their angle. The remaining normal-coordinate factor in $DP$ has singular values between $1/(1+u)$ and $1/(1-u)$. Thus its squared least singular value is at least $(1-kd+ku)/(1+u)^2$. The derivative of this expression has the sign of $k-2+2kd-ku>0$ for $0\le u\le d$. The lower bound follows at $u=0$, and the upper singular value is at most $(1-d)^{-1}$. Positivity makes $P$ a local diffeomorphism; compactness makes it a finite covering of $S$. Distinct preimages lie along one oriented normal and have distinct signed distances. Their order is preserved by continuation along every loop, so each ordered sheet is globally defined. Connectedness of $S'$ gives one sheet.

Now let these be two continuous families, and retain both reach bounds and the above Hausdorff bound throughout the time interval. Nearest-point uniqueness makes $P_t$ continuous in time. A continuous registration on the primed images therefore induces one on the unprimed images. Put $a=1-kd$, $b=(1-d)^{-2}$. If a common target $g$ has relative error at most $\epsilon$ for the primed metrics, all unprimed registered metrics lie between $a(1-\epsilon)g$ and $b(1+\epsilon)g$. Rescaling that same target gives the upper error bound
$$
 \epsilon_{\rm old}\le
 \frac{b(1+\epsilon)-a(1-\epsilon)}
      {b(1+\epsilon)+a(1-\epsilon)} .
$$
In particular, insert the exact rationals $d=149/10^7$ and $\epsilon=10^{-6}$. Direct rational division gives $\epsilon_{\rm old}<45.702\,10^{-6}$. The [75-segment embedded torus](R940-the-actual-isoperiodic-thick-quartic-torus-images-exclude-any-common-metric-within-forty-six-ppm-under-continuous-material-registration.md) has an obstruction strictly above $46\,10^{-6}$. No family of surfaces staying uniformly within this two-sided Hausdorff neighborhood and satisfying the stated reach lower bound can attain one ppm. For the shared radius $r=.266501$, this excludes displacements through $0.0000039708649$ at every time. A smaller shared radius gives the corresponding smaller neighborhood. This estimate uses actual image sets over the whole time interval; a control-vector norm or one pair of endpoint sample meshes alone gives no such Hausdorff certificate.
