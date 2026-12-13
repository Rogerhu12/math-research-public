# Local correction of all metric differences at any finite number of poses, with no spread of support

**Proved.** Consider $n\ge2$ smooth isometric patches of a common smooth negatively curved metric, with one noncharacteristic material curve for them all. At a point where their $2n$ asymptotic lines are pairwise different, arbitrarily small generic changes of their free Cauchy data give the following property. At the resulting tuple $X=(X_1,\ldots,X_n)$ the operator
$$
 {\cal D}_X Y=
 \left(\operatorname{sym}(dX_i^T dY_i)-\operatorname{sym}(dX_1^T dY_1)\right)_{2\le i\le n}
$$
has a **differential right inverse** on a neighborhood. The same formula works at all sufficiently close tuples, even when the perturbed maps no longer have a common metric. Its support property is exact. A tensor error supported on an arbitrary closed set in this neighborhood has a solution supported on that set. There are no moment conditions or integrations to solve after the coefficients have been prepared.

The exceptional jets at separated directions have codimension at least three in a precise sense below. Thus on a fixed compact short annulus, after preparation one can have this property at *every* point of separated directions, even when there are also direction crossings. This supplies the local operator for the whole-circle problem. An inverse on a compact subset away from crossings can have constants depending on the subset and the finite list. This result has no uniform-in-$n$ assertion.

## A finite test by prolonging the stress equations

Use ordinary coordinates in a patch, absorbing the coordinate density into symmetric contravariant tensors $S_i$. Take $\sum_i S_i=0$, so that the independent entries are $S_2,\ldots,S_n$. Integration by parts gives the components of the formal adjoint as
$$
             -\partial_a(S_i^{ab}\partial_b X_i).
$$
Resolution in tangent and normal directions shows that its vanishing is equivalent to
$$
 \partial_a S_i^{ab}+\Gamma^b_{i,ac}S_i^{ac}=0,\qquad
                 h_{i,ac}S_i^{ac}=0,                                  \tag{1}
$$
with $h_i$ the second form of $X_i$, either sign. In particular the second row is algebraic. When the maps are isometric the connection is common.

For an integer $M$ take the equations on $M$-jets of $S$ obtained from the first equation through order $M-1$, the second through $M$, with the sum condition imposed through $M$. Call the test successful if this finite matrix has zero kernel. For a successful tuple and on an open neighborhood of its jet, use the matrix left inverse $(A^T A)^{-1}A^T$ in the independent variables. For any smooth $S$, the measured rows on its jet come from the adjoint output by the tangent and normal projections and differentiation. Keeping the value entries gives an operator $\mathcal B_X$ of order at most $M$ with
$$
       \mathcal B_X{\cal D}_X^* S=S.
$$
This is an identity on arbitrary sections, with no constant rank condition on the projection of possible inhomogeneous rows. Taking formal adjoints proves the claim, by $\mathcal R_X=\mathcal B_X^*$. Its coefficients are smooth functions of jets of $X$ through at most $2M+2$. Coordinate versions can be combined on compact subsets by first partitioning the **right hand side** and then summing the supported solutions.

## High derivatives with all lower orders zero

A homogeneous difference of two prolongations at order $m\ge1$ has components $T_i^{ab}{}_{c_1\ldots c_m}$ symmetric in the two upper and separately in all lower indices. The principal divergence conditions contract one upper with one lower to zero. Use a fixed area form at the point to lower the two upper indices by the quarter turn, or equivalently write $T_i$ by applying the inverse area form to the first two slots of a covariant array $P_i$. The contraction condition says precisely that these slots are symmetric with each lower slot, since an alternating contraction in dimension two tests the full antisymmetric part. Thus $P_i$ is a symmetric binary form of degree $m+2$ and $\sum P_i=0$.

For a covector $\xi$ write $d_\xi$ for its rotation by the inverse area form. The remaining principal equation contracts two slots of $P_i$ by the quadratic form $h_i(d_\xi,d_\xi)$ on covectors. Its kernel is spanned by
$$
                  \xi_{i,+}^{m+2},\qquad \xi_{i,-}^{m+2},              \tag{2}
$$
where the two covectors annihilate the two asymptotic directions. Indeed in this covector basis it is a nonzero mixed derivative up to a scalar. Distinct projective powers of degree $m+2$ are independent up to $m+3$ terms by ordinary polynomial interpolation. Therefore when $m\ge 2n$ the prolonged jet, if it exists, is uniquely determined by the preceding orders. The procedure of taking its least squares value also defines a smooth candidate when the equations fail. The same symbol description applies to the *first* nonzero order of a stress jet, including order zero by (2) without divergence.

## Available variations in the second forms

Keep the metric fixed. Use along the chosen curve the two free entries $h_{ss},h_{sv}$ of each second form, in coordinates where $\partial_s$ is tangent. The remaining entry follows from the Gauss equation by division by $h_{ss}\ne0$. The [noncharacteristic continuation](./R940-exact-full-time-attachment-on-arbitrarily-many-open-arcs-of-one-negative-annulus.md) realizes these functions locally and smoothly. At a point the independent derivatives of each order $m\ge1$, with lower ones kept fixed, vary the array of order $m$ derivatives of $h_i$ by arbitrary combinations of
$$
                         \xi_{i,\pm}^{m+2}.                            \tag{3}
$$
In fact Codazzi makes the array fully symmetric at this order. The determinant equation gives contraction by the cofactor, whose two null covectors are just the ones in (2). Restriction to the two free derivatives is invertible since $\xi_{i,\pm}(\partial_s)$ are both nonzero and the covectors are independent. Equivalently one can solve the Gauss and Codazzi equations recursively for all the derivatives with a transverse index. These are coordinates for the jets used below.

## Excluding every possible lowest stress order

Put $m_0=2n$ and $d=3n(m_0+1)(m_0+2)/2$. A stress jet through order $m_0$ uses at most $d$ real numbers even before the constraints. Use
$$
           m_j=j(m_0+1),\quad 1\le j\le d+3,\qquad
           M=m_{d+3}+m_0 .
$$
Any nonzero kernel jet through $M$ is nonzero already through $m_0$ by the preceding uniqueness. Denote its first nonzero order by $\ell\le m_0$. Select $i$ with a nonzero coefficient of one of the two powers (2) at that order. Call that covector $\zeta$ and call the other one $\xi$.

At each stage $j$ vary the free derivative of order $m=m_j$ of $h_i$ by the direction $\xi^{m+2}$ in (3). Fix the seed stress entries through $m_0$ and all lower shape data. In the stress equations below order $b=m+\ell$, this new derivative has no effect. Indeed the connection is fixed, and any new derivative of the shape multiplies stress of order less than $\ell$. By uniqueness, all the intervening stress derivatives are unchanged. At order $b$ the algebraic equation for $i$ acquires a nonzero multiple of
$$
                           \xi^m\zeta^\ell .                           \tag{4}
$$
The product is the symmetric tensor product. The coefficient includes a nonzero binomial factor and the square of $\xi(d_\zeta)\ne0$. The other component of the leading stress for that pose contributes zero. Higher derivatives of the shape still multiply zero.

This inhomogeneous term is **not** in the range of the principal system on the new stress derivatives. Otherwise the other $n-1$ arrays $P_k$ of degree $b+2$ would all be sums of their two pure powers by (2), and $P_i$ would be minus their sum. Contraction at $i$ would express (4) as a sum of the $2n-2$ pure powers of degree $b$ at the other covectors. Test this identity by a homogeneous polynomial on covectors vanishing at those $2n-2$ directions, with a zero of order exactly $\ell$ in the direction $\xi$ (nonzero value if $\ell=0$). Such a polynomial of degree $b$ is the product of the corresponding linear factors with repetitions and enough extra factors nonzero at $\xi$, since $m\ge 2n-2$. Its evaluation on (4) is nonzero by taking $\ell$ directional derivatives towards $\zeta$. This is the required contradiction.

## Uniform genericity in two material dimensions

Here is the dimension argument, also for families depending on the evaluation point. Work in any finite-dimensional smooth preparation family for which the map to the two free derivative lists through $M$ is submersive at the point in question, at fixed metric. Use these lists as part of local parameter coordinates. Adjoin an unrestricted list of $d$ seed stress variables (impose zero below $\ell$). At the given nonzero kernel jet and nearby, use smooth principal left inverses to compute the unique candidate successive stress derivatives above $m_0$. Require that the residual orthogonal to the principal range vanish at each order $b=m_j+\ell$.

By (4) at the kernel jet there is at least one scalar component at each such order whose derivative in the selected free direction is nonzero. Earlier selected residuals do not involve that new derivative. Equivalently the $d+3$ scalar equations have triangular derivative with nonzero diagonal. In using this argument one can restrict the seed variables at order $\ell$ to the two leading powers for each pose, in smoothly varying covector bases, and keep lower entries identically zero. The derivative argument then applies also to the recursively computed candidates, regardless of whether a nearby residual vanishes. These are local necessary conditions, so requiring only these selected rows enlarges the bad set. The ordinary implicit function theorem covers the incidence of failure by countably many smooth charts of dimension at most the number of preparation parameters plus the dimension of the material base plus $d-(d+3)$. One may take a countable cover by second countability, with finitely many choices of $\ell,i$ and sign. The images in parameter space have measure zero if the material base has dimension at most two. Indeed on compact coordinate boxes the maps are Lipschitz and the dimension has decreased. This proves the stated codimension assertion in the sense of these incidence parametrizations.

For a closed noncharacteristic seam there is such a finite-dimensional preparation family simultaneously at every point. Near one point prescribe the two free functions by cutoff polynomials with all derivatives through $M$ free there. Restore the end position and frame of the closed seam by six independent controls on a disjoint subinterval using the [rigid motion columns](./R940-exact-full-time-attachment-on-arbitrarily-many-open-arcs-of-one-negative-annulus.md). This produces tangent directions with unchanged local jets of the correction part. Choose finitely many such lists to cover the circle by openness. Integrate the combined directions in the local manifold of closed data: at the origin each is in the kernel of the closure derivative, so a final six-variable correction by the implicit function theorem has zero first derivative in all these parameters. Do this independently for the finite list of poses. A smooth movie may use disjoint time cutoffs equal to one at the selected times and the same final closure correction depending smoothly on time. Where a single choice of correction columns is needed for a time interval, take the continuous right inverse from the integral of the six by six generator Gram matrix in that proof.

The submersion persists on a short full annulus by continuity of the derivatives of the Cauchy solutions in the finite parameters. Here one uses jets in the local coordinates of the constant transverse levels. Equivalently, differentiate the strictly hyperbolic first-order system in each parameter and solve the resulting linear systems there. Only finitely many derivatives are needed, so the common strip may be reduced before taking the measure-zero exceptional set. Consequently one preparation, arbitrarily small in any prescribed finite norm, passes the test simultaneously on the entire separated subset of this annulus. Two directions can still coincide on curves. The differential inverse just proved is used away from those curves.
