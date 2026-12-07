# A common metric reconstructs the heights and registered pose of convex hoops in parallel planes

Let a C² embedded annulus have coordinates (s,u), with u periodic of period 2π. At each time the s-circles lie in parallel planes, each forming a regular simple plane curve of strictly positive curvature. The plane normals may have a common time-dependent rotation. Suppose the planes' oriented heights x_t(s) have positive derivative. If the first fundamental form in these material coordinates is fixed, the complete immersion is determined by the registered pose of the first circle, up to a spatial rigid motion. In particular, changing the spacing of the planes, transverse centroids, or oval profiles cannot permit relative twisting of two registered circular ends within this class.

Normalize the common plane normal to the first world axis. Write the immersion as (x(s),γ(s,u)), the outer normal within the plane as n=(cosθ,sinθ), and the positive unit tangent as e=(-sinθ,cosθ). Along a full circle the normal angle increases by 2π. Write γ_u=R e and γ_s=h n+Q e. The metric determines

    R=√g_uu,   Q=g_su/R,   D=√(g_ss−Q²)>0.

Commutation of the mixed derivatives gives two exact equations,

    A:=R_s−Q_u=θ_u h,          θ_s−(Q/R)θ_u=−h_u/R.

Here θ_u>0, and x_s²+h²=D². At a station s where A vanishes at even one angle u, the positive height speed is exactly x_s=D(s,u) there. Otherwise A is continuous and has one sign all around the circle. Integrating θ_u gives the scalar identity

    ∫₀²π |A(s,u)| / √(D(s,u)²−x_s²) du = 2π.

The left side is strictly increasing for positive x_s below min D, so it recovers the unique actual height speed. This proves equality of the speed for any two such embeddings at every station. All values of h follow pointwise from the sign of A, with h=0 at its zeros. For a pair of existing C² embeddings these recovered C¹ functions agree, hence their u derivatives agree, including at zeros. The angle difference between two registered immersions solves the homogeneous first-order transport equation with coefficient Q/R and zero initial values. Its periodic characteristics give zero throughout the annulus. Finally γ_s=h n+Q e fixes the remaining positions. One may align a registered circular initial hoop by a plane rotation and translation before this comparison.

This is a fixed-foliation, exact-metric result. A nonconvex hoop whose signed curvature vanishes, a tilt of the individual planes relative to one another, a nonplanar space curve, and a material latitude that changes the foliation require different arguments. No lower bound in the finite 1 ppm norm follows from the transport argument alone.

## A related closed-surface height test

For any connected closed orientable C² family of immersions with the same metric and a single fixed world height function h=e·X, the images are rigidly congruent throughout a path continuous in the spatial C² topology. Indeed in the nonvertical region the two shape forms agree because the sign of N·e cannot change along time there and ∇²h=(N·e)II in the positive convention. At the boundary of the vertical region this identity of forms follows by continuity. In any open component with |∇h|=1, the common gradient field has dX(∇h)=e. A material gradient line staying in the component therefore maps to a straight world line, with h increasing at unit speed. Compactness bounds h, so a maximal interval of residence has finite ends. Completeness of the gradient flow places each endpoint in the boundary of the open vertical set. On every compact subsegment in the open set, the flow φ_s satisfies X∘φ_s=X+s e on a neighborhood. Hence φ_s pulls both fundamental forms back unchanged. Letting s approach a finite boundary time gives equality of the two forms at the original point, since the bounded-time flow differential exists and remains invertible. If the gradient field is only C¹, shape-form transport still follows directly from the unit normal and its differential under this translation. The common fundamental forms on the connected surface extend the same Euclidean motion globally. This proof requires no time derivative.

The tilted-hoop world construction used for the next physical test varies the normals of individual hoop planes and gives the first world coordinate real dependence on u. It retains a common perimeter and arclength coordinate on each material circle, so that the two remaining Gram components can be measured directly.
