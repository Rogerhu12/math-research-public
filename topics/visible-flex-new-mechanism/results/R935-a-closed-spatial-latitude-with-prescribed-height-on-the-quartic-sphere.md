# Closing every material latitude after a prescribed vertical motion on the whole quartic

Take a width-selected rotational metric $g_\ell=(1+\ell^2\rho'^2)dz^2+\ell^2\rho^2dp^2$ and the explicit bearing $\Pi=\theta+tg(z)\sin(m\theta)$ and height $Z=z+\ell^2H$ from the [finite horizontal bending](R935-a-finite-horizontal-bending-and-its-full-euclidean-remainder-on-the-closed-quartic.md). Here $m\ge2$, $h=\ell t$, $c=S^{m/2}C$, $\rho=\sqrt S R$ and $S=1-z^2$. The old construction gives
$$
 Z_p=-\ell^2tmc\sin(m\theta),\qquad
 \lambda(z)=hm c/\rho .
$$
This identity follows by differentiating $H$ in $\theta$ and cancelling the same positive $\Pi_\theta=1+tmg\cos(m\theta)$ from its numerator. It holds for the retained polynomial $A$ as well as for a true ground. Assume $\sup|\lambda|<1$ and $\inf\Pi_\theta>0$ on the chosen load range.

In the complex horizontal plane, fix the new *spatial* tangent and retain the old, actual vertical height:
$$
 (\widetilde Y)_p=i\ell\rho\, e^{i\theta}\sqrt{1-\lambda^2\sin^2(m\theta)},\qquad
 \widetilde X=(\widetilde Y,Z).
$$
Its $\theta$ primitive includes the factor $\Pi_\theta$. Its integrand is $e^{i\theta}$ times a $2\pi/m$-periodic function. The sum of the $m$ phase factors is zero, so the horizontal integral over the material circle is zero. The unique primitive equivariant under rotation by $2\pi/m$ fixes the integration constant. Then $|\widetilde X_p|^2=\ell^2\rho^2$ exactly on every circle. This step changes horizontal positions; it does not reassign material labels. The two remaining components are $|\widetilde X_z|^2$ and $\widetilde X_z\cdot\widetilde X_p$ in the original material coordinates. Both must be read from the same primitive.

For the exact square root write $\sqrt{1-u}=1+\sum_{j\ge1}b_j u^j$, $b_1=-1/2$, $b_{j+1}=b_j(2j-1)/(2j+2)$. The coefficients of $\sin^{2j}\varphi$ at frequency $2k$ are $d_{j,k}=(-1)^k {2j\choose j-k}/4^j$ for $-j\le k\le j$. For every $q=1+2km$ the position term in the primitive is
$$
 \ell\rho\, b_j\lambda^{2j}d_{j,k}
 \left(\frac{e^{iq\theta}}q+
 \frac{tmg}2
 \left[\frac{e^{i(q+m)\theta}}{q+m}+
       \frac{e^{i(q-m)\theta}}{q-m}\right]\right).
$$
None of these frequency denominators vanishes. The zeroth term is exactly the former horizontal position. In a polar chart of radius $s=\sqrt S$, each additional term is $O(s^{1+2j(m-1)})$ before the optional extra factor $g=O(s^m)$. Its material derivatives of order $d\le2$ are $O(s^{1+2j(m-1)-d})$. This follows by differentiating the smooth radial factors and the angular exponent of the regular implicit bearing. Polar angular differentiation costs at most $s^{-1}$ per Cartesian derivative. In any fixed smaller pole chart, $|\lambda|\le c s^{m-1}$ and $\sup|\lambda|<1$. The finite angular frequencies grow linearly in $j$, the sums of $|d_{j,k}|$ are one and the differentiated series converge uniformly there, including the estimates just given. Away from the poles, uniform convergence of all the required differentiated series follows from the same strict slope margin. All additional position, tangent and second derivative traces at both poles are zero. The full sphere is $C^2$.

The numerical field keeps terms $j\le N$ in the horizontal position and keeps the same explicit $Z$. If $v$ bounds $\lambda^2$ over all labels and time, its full relative angular Gram error in this *unblended* finite field is at most $2e+e^2$, where $e=|b_{N+1}|v^{N+1}/(1-v)$. Indeed its tangent speed polynomial differs from $\sqrt{1-u}$ by at most $e$. The cyclic closure holds exactly in the finite trigonometric model. The load derivative differentiates the power $h^{2j}$, the additional $h/\ell$ in $\Pi_\theta$, and every $e^{iq\theta}$ at fixed original label. Real Cartesian corrections and horizontal blends change all three Gram entries again. The proposed spatial run evaluates them on both actual legs with the same frozen metric. It separately retains the close-to-target-amplitude negative twofold H64 parent and the lower-Gram H66 branches without adding the counts of independent parents.

The rational whole-initial-body diameter may also be bounded using a second order angular and radial interpolation of the *actual polynomial part*. If a horizontal/vertical Cartesian component contains $\sin^k\vartheta\,B(\cos\vartheta)$, its second polar derivative is
$$
 \sin^k\vartheta[\sin^2\vartheta B''-(2k+1)\cos\vartheta B'-kB]
 +k(k-1)\sin^{k-2}\vartheta\cos^2\vartheta B .
$$
The last term is zero for $k=0,1$. Bilinear interpolation adds at most $M_{\vartheta\vartheta}\Delta\vartheta^2/8+M_{pp}\Delta p^2/8$ in each coordinate: interpolate first in one coordinate and then in the other, using positive interpolation weights. Fixed rational stereographic meridian nodes and the support-direction cover from the all-width calculation give a bound for the complete polynomial body. Every additional nonlinear displacement must receive its own entire-domain bound before using this result for a modified body. Directed endpoint witnesses use the same candidate and the two rigid handednesses. These bounds and the latitude identity leave the full-time metric, embedding and reach requirements in force.
