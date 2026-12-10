# One common spatial pole on all six meridians of each actual positive filling

Use the [four spatial marks of the closed R607 middle](../notes/2026-12-10-e68bc6c3-R634-four-axial-spatial-positions-and-the-weak-height-test.md) and its [true normal and parallel frames on the two complete positive disks](R634-the-true-normal-and-parallel-tangent-frames-fill-both-entire-caps.md). On sufficiently close strict receiving cuts the fillings can be chosen so that all six integrations along the actual reflection meridians from the body's spatial rim points arrive at one common polar point on each wing. The normal, parallel frame and development on an open rim collar agree with the incoming body. Equivalently the vector integral of the normal torsion on each separate reflection sector vanishes. The remaining pointwise torsion admits the spatial error formula below.

Write $G$ for the normal, $\alpha=L:TD\to G^*TS^2$ for the parallel linear isometry, and $d\alpha=\tau G\,dA$. Use polar arclength $s\in[0,l]$ and $\ell=\pi/3$. At the rim let $\epsilon=+1$ in the south, $-1$ in the north. Its true polar normal at the center is $\epsilon a$, where $a=(V_0\times V_\ell)/(\sqrt3/2)$ uses the increasing physical angular tangents. Put $b_j=a\times V_j$. On each mirror the angular tangent is constant, and $T=-L^{-1}dG$ is diagonal with $\det T=K>0$. Its radial entry is positive on the matched collar and retains this sign all along the axis. If $\beta_j(s)=\int_0^s T_{ss}\,dr$, the geodesic and normal equations give
$$
 a\cdot G=\epsilon\cos\beta_j,\quad
 a\cdot L(\partial_s)=\epsilon\sin\beta_j,\quad
 b_j\cdot L(\partial_s)=-\cos\beta_j.
$$
Indeed $\partial_sG=-T_{ss}L(\partial_s)$ and $\partial_sL(\partial_s)=T_{ss}G$. At the rim $L(\partial_s)=\epsilon U$ and $b_j\cdot U=-a\cdot N$ in the original physical frame. In particular the increasing angle traverses the arc from zero to $\arccos c_j$, where $c_j=\epsilon a\cdot N_j$ and the measured $a\cdot U_j>0$.

Set $H_j=a\cdot X_j$, $x_j=-b_j\cdot X_j$ and $t=\epsilon(H_\ell-H_0)$. The two candidate poles $P_j=X_j-\int_0^l L(\partial_s)(s,j)\,ds$ belong to their respective spatial mirror planes. They agree on the common axis precisely when
$$ \int_0^l\cos\beta_j\,ds=x_j,\qquad y_j=\int_0^l\sin\beta_j\,ds,\qquad y_\ell-y_0=t.$$
Then their common height is $H_0-\epsilon y_0$. On the oriented sector Stokes gives $P_\ell-P_0=\int\tau G\,dA$, since the rim development is the original one. Symmetry gives the other sectors.

**Realization of the two moments.** Every interior point of $l$ times the convex hull of the short unit arc is realizable by a smooth increasing radial reparametrization fixed near $0,l$. For the inverse reparametrization the mean is linear in its positive density. Choose a polygon on the open arc with the normalized target strictly inside. Replace its vertices by the means of disjoint smooth bumps of unit mass on the radius. Subtract a positive smooth baseline density equal to one on short endpoint intervals, with arbitrarily small total mass. The remaining target divided by the remaining mass is still inside the perturbed polygon. Positive bump masses give its two coordinates and its total mass exactly. Integration of the density gives a diffeomorphism fixing the endpoint intervals. Extra portions of an arc, if present, are included in the positive baseline.

Precompose $G$ by an equivariant diffeomorphism preserving $K\,dA$ to implement these two choices independently. In a narrow tube of a mirror, write $K\,dA=D(s)\,ds\,d\theta$. For the Eulerian meridional velocity $v_t(s)$ of the diffeomorphism isotopy use the Hamiltonian $\pm D(s)v_t(s)(\theta-j)$ with a transverse even cutoff equal to one near the axis. Choose its sign for velocity $v_t$. The linear interpolation of two increasing radius diffeomorphisms gives the required isotopy. The Hamiltonians are supported away from the pole and rim, are odd under the orientation-reversing mirrors, and are copied by the threefold rotations. The two mirror classes have disjoint supports. The new normal map has the original area form. From the rim extend the parallel isometry as in the filling theorem, using equality of the connection curvatures and simple connectivity. On a mirror its angular tangent stays in the same spatial line and keeps its sign. The meridian tangent is therefore determined by the reparametrized normal and this line; the moments just computed are those of its actual parallel coframe. On the small unchanged polar core the two parallel isometries also coincide: a parallel fiber rotation preserving the mirror line is discrete and the isotopy starts at the identity.

**Actual strict room.** At $lc_j<x_j<l$ the chord and unit circle give the interval
$$ k_j(l-x_j)<y_j<\sqrt{l^2-x_j^2},\qquad k_j=\sqrt{(1+c_j)/(1-c_j)}.$$
Thus the common pole condition is achievable if
$$ k_\ell(l-x_\ell)-\sqrt{l^2-x_0^2}<t<
             \sqrt{l^2-x_\ell^2}-k_0(l-x_0).$$

| Wing | $l$ | $x_0$ | $x_\ell$ | upper $c_0,c_\ell$ | $t$ |
|---|---|---|---|---|---|
| S | $[1.49,1.81]$ | $[1.02758,1.09602]$ | $[.81178,1.07443]$ | $.23909,-.07325$ | $[-.08227,.16813]$ |
| N | $[1.71,2.74]$ | $[1.58728,1.66593]$ | $[1.43543,1.67978]$ | $-.30980,-.42600$ | $[-.10922,.10801]$ |

The four-mark enclosures have been enlarged slightly for passage to sufficiently close positive cuts. For arclength use the [original polar profiles](R494-complete-geometry-transfer-to-the-final-phase-corrected-threefold-scalar.md). The southern spherical piece up to $w_b=1$ has length $\arcsin(.998)/.998>1.50$. In the north write $x=w_b/W$ up to the join, so $|u_b|^2=1-.835x^2+.3975x^4\le1-7x^2/16$. The polar length exceeds $W\arcsin(\sqrt7/4)/(\sqrt7/4)>1.09W$. The [locked log-radius change](R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md) has $.999<w/w_b<1.001$; in particular the actual northern polar length exceeds $1.087w_{\rm join}$. On its remaining positive interval $|dw/ds|<.751$, since the derivative is decreasing and its endpoint magnitudes are below $.751$ (bare join $.75$ and log-radius derivative change below $.001$) and $.391$. It contributes at least $|w_{\rm join}-w_N|/.751$, giving a total greater than $1.087w_N$. At the northern turn $w_N-.127Q>1.446494$ by the [proximal normal measurement](R634-all-proximal-normals-of-the-physical-two-turn-annulus.md) and $Q>\sqrt{1-.391^2}+.182$ by the [axis computation](R634-opposite-axial-curvature-signs-on-the-closed-angle-body.md), hence $w_N>1.58644$. The upper endpoints round out the R494 bounds $1.8,2.73$, including the small metric change and the change of cut.

The two margins in the last inequality are concave functions of $l$, since $(\sqrt{l^2-x^2})''=-x^2/(l^2-x^2)^{3/2}$. The [integer calculation](../notes/r508_physical_material_integral/r634_sector_pole_moments.mjs) takes the adverse spatial entries, tests the slope bounds and squares at the two length endpoints. Both strict margins exceed **.273 in the south and .102 in the north**. This is room to retain open pole and rim collars.

**One spatial map.** Write $I_j(s)=\int_0^s\alpha_s(r,j)\,dr$ and
$$ X_L=P+I_0(s)+\int_0^\theta\alpha_\theta(s,v)\,dv,\quad
 X_R=P+I_\ell(s)+\int_\ell^\theta\alpha_\theta(s,v)\,dv.$$
Their difference is $D(s)=\int_{D_s}\tau G\,dA$, independent of $\theta$ and zero both at the pole and throughout the matched rim collar. Let $X=X_L-\chi(\theta)D$ with smooth $0\le\chi\le1$ equal to zero near $0$ and one near $\ell$. Extend by the actual dihedral symmetries. At each mirror the neighboring definitions are the same mirrored angular primitive. There is exact agreement with the incoming spatial rim and its development on the open receiving collar. Elsewhere the error is
$$
 X_s-\alpha_s=\int_0^\theta \tau G w\,dv-\chi D'(s),\qquad
 X_\theta-\alpha_\theta=-\chi'D(s).
$$
The two errors in the orthonormal frame are bounded by $w\int_0^\ell|\tau|\,dv$ and $\|\chi'\|_\infty |D|/w$. On all six meridians $dX=\alpha$ and $\nabla^2 X=\nabla\alpha$, symmetric there: reflection makes $\tau=0$, so the first error and both its first derivatives vanish at the relevant mirror and the second vanishes throughout an angular neighborhood. At the pole compare with the single smooth radial primitive $P+\int_{[0,p]}\alpha$ in normal coordinates. The difference from either sector primitive integrates $\tau G$ over part of the sector of radius $s$. Since $\tau(0)=0$ and $w=O(s)$, this is $O(s^3)$ with derivatives through order two $O(s^{3-j})$, by differentiating in polar coordinates and using $s^{-1}\partial_\theta$. This proves $C^2$ regularity at the center. At other points the formula records the remaining metric error. Uniform isometry and positivity of the symmetric part throughout the deformed interior remain open.
