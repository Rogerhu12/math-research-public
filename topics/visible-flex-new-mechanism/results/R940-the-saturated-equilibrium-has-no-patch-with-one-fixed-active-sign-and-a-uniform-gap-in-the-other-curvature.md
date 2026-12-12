# The saturated equilibrium has no patch with one fixed active sign and a uniform gap in the other curvature

**Proved.** Take the limiting peak sphere of [the superlacunary objective](./R940-one-saturated-equilibrium-testing-superlacunary-directions-in-the-physical-octant.md), which exists at almost every permitted $R$ if the uniform log error infimum is positive. Write $k=1/R$. There is **no** nonempty open patch on which the two eigenvalues of $dN$, in some order, are
$$
                   \sigma k,\qquad \lambda,\quad |\lambda|\le k-\delta
                                                                    \tag{1}
$$
almost everywhere for a fixed sign $\sigma$ and fixed $\delta>0$. The metric here is the actual peak metric. In particular any open $C^2$ portion is locally spherical of radius $R$. The first assertion needs no continuity of the transverse curvature and excludes rough tubes as well as smooth ones. It does not by itself exclude measurable alternation of the active sign.

## Which directions can carry focal force

Suppose (1) holds. Take a smaller patch off all mirrors and the finite active net, with image in the positive octant after reflection. By [the Lipschitz strip theorem](./R940-a-lipschitz-strip-of-actual-circles-on-a-one-sign-focally-saturated-patch.md) we can use (1)–(2) there for an actual strip of circles. Denote the material unit tangent to the circles by $a$ and the strip coordinates by $(s,t)$. Almost everywhere there $dN(a)=\sigma k\,dX(a)$ by differentiating along a circle. Write $\rho$ for the calibrated measure in [the saturation theorem](./R940-actual-principal-curvature-saturation-almost-everywhere-with-no-exception-for-other-contacts.md). It is supported on this strip only in directions $\pm a$ with sign $\epsilon=-\sigma$.

Indeed on any relatively compact substrip, for every tagged unit tangent $v$ and either sign,
$$
 \epsilon N\cdot\nabla_G^2 X_\ell(v,v)
          \le k-\delta(1-G(v,a)^2)+o(1)
$$
for the smoothings of the calibration, uniformly as $\ell\downarrow0$. For $\epsilon=\sigma$ the stronger upper bound $k-\min(k,\delta)+o(1)$ holds. Both follow by averaging the corresponding almost-everywhere inequalities with the normal, metric and continuous line field frozen at the base, as in the calibration proof. The convention is $N\cdot\nabla^2 X=-\langle dN,dX\rangle$. Strong mean calibration gives the claim even on sets of zero material area.

## Test fields with rough transverse dependence

The equilibrium implies, for smooth velocities supported inside a fixed such substrip with their reflected copies,
$$
             |DS_X[V]|\le C\left(\|V\|_\infty+
                         \|(\nabla^2_G V)(a,a)\|_\infty
                                      +\|dV(a)\|_\infty\right).      \tag{2}
$$
The diameter-pair term uses only values, and the finite net log terms are bounded by $C\int|V|$ by off-net integration by parts. The focal term uses only this line and has finite mass. We will also use (2) for compactly supported Lipschitz velocities whose derivative along $a$ is Lipschitz and whose first two derivatives along the circular geodesics are bounded. There is no need for continuous or bounded second transverse derivatives.

Here are details of the extension. Work in one smooth material chart with componentwise convolution by a positive mollifier of radius $\ell$. Let $g=a\cdot \partial V$ be Lipschitz. For every component the distributional products satisfy
$$
          (\partial^2 V)a=\partial g-(\partial a)^{\!T}\partial V ,
$$
with the matrix convention $(\partial a)_{ij}=\partial_j a_i$. Thus this contraction is bounded. Products of first derivatives of bounded functions with Lipschitz coefficients in distributional expressions are understood by integration by parts, equivalently by the product rule. Since $\partial_a a=-\Gamma_G(a,a)$ along geodesics, almost everywhere
$$
      (a\otimes a):\partial^2 V-\Gamma_G(a,a)\cdot\partial V
                                =\partial_a g .
$$
The almost-everywhere directional identities follow also by the bi-Lipschitz strip coordinates. In the convolution at $x$ replace the constant $a(x)$ by $a(y)+r(y)$ at the integration point. The mixed term costs $O_V(\ell)$ by $|r|\le C\ell$ and the bounded contraction. The term with $r\otimes r$ costs $O_V(\ell)$ by one integration by parts using $\|dr\|_\infty\le C$ and the $L^1$ derivative bound $C/\ell$ of the kernel. Freezing the continuous Christoffel coefficients costs $o_V(1)$. It follows that the limsup of the directional Hessian norm of the mollifications is bounded by $\|\partial_a g\|_\infty$, and similarly for the first derivative. In (2), $DS$ passes by the two estimates (3) of the superlacunary proof, using convergence in $W^{1,1}$ and bounded $C^0$ norms. This proves the extension, taking $\ell\downarrow0$ for each velocity before any frequency limit.

## A stationary angular phase and an unbounded response

Choose a repeated direction $d$ from the dense set. At an interior point it can be chosen so its projection on the circle plane has length near $1/2$, points nearly along the radius, and $|d\cdot(u\times v)|$ is bounded below. Shrink to a rectangle so that $|d\cdot N|<.7$, and on every longitudinal slice
$$
    d\cdot Y(s,t)=d\cdot C(s)+H(s)\cos(t-t_*(s)),\quad
                H(s)=R\sqrt{(d\cdot u)^2+(d\cdot v)^2}\ge c_0>0 .
$$
The angular maximum $t_*(s)$ lies in the interior, with a common interval of angular support around it containing no other stationary point. All these functions of $s$ are Lipschitz. Put $\psi(s)=d\cdot C(s)+H(s)$. Then $|\psi'|$ is bounded below almost everywhere. In fact the moving angle contributes zero to this derivative. At the maximum the projection of $d$ on the tangent plane lies along $u\times v$ with magnitude bounded below. Formula (2) of the strip theorem gives $|\psi'|=|d\cdot(u\times v)|J(s,t_*)/R$. The density bound holds for all angles at almost every $s$.

For $K=K_l$ in the subsequence for $d$, choose
$$
 V(Y(s,t))=\xi(s)\zeta(t)N(s,t)\cos(K\psi(s)-\pi/4)
$$
in image notation. Here $\xi,\zeta$ are smooth nonnegative interior cutoffs with $\xi$ nonzero and $\zeta=1$ on the range of the maxima above $\operatorname{supp}\xi$. Use reflected copies. This is a Lipschitz field with Lipschitz constant $O(K)$, with first and second circular derivatives bounded independently of $K$ and Lipschitz first circular derivative for each $K$. Bound (2) therefore gives $|DS_X[V]|\le C$.

For the active term use the flux formula (2) of the superlacunary proof. For almost every fixed $s$,
$$
 \int J\chi(Y)\zeta(t)\cos(K d\cdot Y)\,dt
  =\sqrt{2\pi/(K H(s))}\,(J\chi(Y))(s,t_*)\cos(K\psi(s)-\pi/4)+O(K^{-1})
$$
uniformly on the support of $\xi$. For example set $q=2\sin((t-t_*)/2)$, reducing the phase to $\psi-H q^2/2$. The transformed amplitude is smooth in $q$ with uniform derivative bounds by (2) of the strip theorem. Subtract its value at zero times a fixed smooth cutoff equal to one near zero. Integrate the remaining $q$ times a smooth amplitude once by parts. The cutoff Gaussian integral has the displayed main term by the Gaussian integral with positive damping sent to zero, with $O(K^{-1})$ tail by integration by parts. This proves the uniform estimate without a stationary phase assertion in the transverse variable.

The main term is multiplied by $K\xi(s)\cos(K\psi(s)-\pi/4)$ in the flux formula. The cosine square has weighted mean tending to $1/2$ because the integrable weight pushed forward by $\psi$ is absolutely continuous. Indeed $\psi$ is Lipschitz with derivative bounded away from zero in absolute value almost everywhere, so the one-dimensional area formula gives zero preimage measure for null sets. Use the Riemann–Lebesgue lemma for the resulting density. All remaining factors at the stationary point are positive on a set of positive measure, and the cutoff derivative in the flux formula costs $O(1)$. Thus the $l$-th contribution including its series weight is at least $c K^{1/4}$ for large $l$.

The lower frequencies cost at most $C\sum_{i<l} K_i^{3/4}=o(K^{1/4})$, and the higher ones at most $C K\sum_{i>l} K_i^{-1/4}=o(K^{1/4})$ by (3) of the superlacunary proof and $K_{l+1}=K_l^8$. The final arctangent derivative is a fixed positive factor. This contradicts (2) and excludes (1).

## Consequence on any open part with continuous second derivatives

There the almost-everywhere saturation holds everywhere by continuity. If exactly one principal curvature has magnitude $k$ at some point, (1) holds on a neighborhood. Thus both must have this magnitude on the entire open part. The possibility of opposite signs on any small open patch is excluded directly by the strip theorem. In fact one can take $\sigma=1$ and there is no spherical piece since the eigenvalues are opposite. Writing $w=u\times v$, on the strip $C=Y-R N$ is independent of $t$ and
$$
         C'\cdot w=2Y_s\cdot w
         =2(C'\cdot w+R u'\cdot w\cos t+R v'\cdot w\sin t).
$$
The first equality uses the second principal curvature $-k$. For almost every $s$ equality of these trigonometric polynomials on an interval forces $C'\cdot w=0$, contradicting the strictly positive area factor. With the two equal signs, $d(X-\sigma R N)=0$, so the patch is spherical. In particular the whole sphere cannot be $C^2$ unless it is round of radius $R$. The prescribed opposite axis points have distance $>2R$ by the initial strict tube margin and the mirrors, excluding this last possibility for this peak.
