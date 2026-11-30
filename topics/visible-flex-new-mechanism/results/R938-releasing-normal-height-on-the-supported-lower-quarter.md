# Releasing the normal height while preserving the embedded lower loop and its two material witnesses

The [fixed normal-height identity](R938-an-intrinsic-curvature-obstruction-to-locking-the-weak-normal-coordinate.md) forces a small effective turn on the $5/32$ lower latitude when its material normal height is prescribed exactly. Take instead the complete embedding from [the supported lower rings](R938-convex-developed-lower-rings-and-two-exact-quarter-meridians.md) and use its actual coordinates $(V,Y,h)$ in the tubular chart $(C_a(V)+hN_{a\alpha(V)},Y)$. The turn strength $a=\epsilon+(1-\epsilon)S(t)$ and the weak initial metric are unchanged. On this same closed material define
$$
\widehat h=h+(b-1)S(t)\xi(V)P(h),\qquad 1\le b\le1.8,
$$
with $\xi(V)=S((V-A)/.12)S((B-V)/.12)$ and
$$
P(h)=h-.05\,I_S((h-.05)/.05)-.075\,S((h-.12)/.30).
$$
Here $S$ is the clipped quintic and $I_S(x)=\int_0^x S(s)\,ds$ includes its affine right extension. Use the actual spatial position $(C_a(V)+\widehat h N_{a\alpha(V)},Y)$.

The complete ambient change acts on each normal ray by one strictly increasing function. Indeed $P=h$ for $h\le.05$, $P=0$ for $h\ge.42$, and
$$
P'=1-S((h-.05)/.05)-\tfrac14 S'((h-.12)/.30)\ \ge-15/32.
$$
Thus $\partial_h\widehat h\ge1-.8(15/32)>0$. The positive layers remain nonnegative, the negative marks are outside the support in $V$, and the distinct exterior rays are distinguished by nearest projection to the same convex offset $h_*=-.02$. This is a $C^2$ embedded complete family. At time zero the positions and induced metric are exactly the original weak reference. It leaves the two opposite exterior meridians and both distinguished marked-center paths of the supported family unchanged. Their established bounds $\delta_{\rm mat}>.824$ and $\delta_E>0$ therefore still hold. It also preserves the lower unmarked disk metric ($h=0$ there identically) and the three Gram entries on both lower meridians for $h\le.05$. On a ring through the support, the change in actual normal height can change the angular metric as well; all three entries must be evaluated on this physical field.

## Why the signed curvature suggests an increase in height

Consider a point of the analytic $5/32$ latitude. Put $k=g_\epsilon-dh^2$, $H=\operatorname{Hess}_k h$, $m=|\nabla_kh|^2$, and $K_0=K_k$. For a *constant* height factor $b$ on a neighborhood write $\lambda=1-b^2$, $d=1+\lambda m$. As long as $d>0$, the residual metric $k_b=g_\epsilon-b^2dh^2=k+\lambda dh^2$ satisfies
$$
\operatorname{Hess}_{k_b} h=H/d,\qquad
K_{k_b}=K_0/d+\lambda\det_k H/d^2 .
$$
For the first identity the change of Christoffel symbols is $\lambda\,(\nabla_k h)^i H_{jk}/d$, by differentiating the metric and applying its rank-one inverse. For the second, view $k_b$ as the graph metric of $\sqrt{|\lambda|}h$ over $(M,k)$ in its product with a line, with line metric of sign $\operatorname{sgn}(\lambda)$. The graph tangent plane has projected area ratio $1/\sqrt d$ and its normal second form has components $\sqrt{|\lambda|}H/\sqrt d$ up to sign. The Gauss equation gives the stated two terms, including the negative extrinsic term when $\lambda<0$. The graph is spacelike in that case since $d>0$.

Choose the horizontal $k$-unit tangent $E$ to the material latitude. It remains $k_b$-unit. The curvature compatibility residual multiplied by $d^2$, if the target generator coordinate is in the strong plateau of slope $1/.28$ and the proposed target $Y$-direction is $E$, is
$$
\mathcal R(b)=(K_0+b H(E,E)/(.28+b h))d+(1-b^2)\det_k H .
$$
The preceding normal-height proof gives $H(E,E)>.39$, $-.007<K_0\le0$, and $.249<m<.423$. For the determinant estimate, choose the Euclidean radial and circumferential frame of the material quarter. The same perturbation bound $.016$ gives $H_{rr}>2.984$, $H_{\theta\theta}>.40$, $|H_{r\theta}|<.016$. Since $1\le q_0<1.0001$ and $E=e_\theta/|e_\theta|_k$, one obtains
$$
\frac{\det_kH}{H(E,E)}
=\frac{|e_\theta|_k^2}{\det k}\left(H_{rr}-\frac{H_{r\theta}^2}{H_{\theta\theta}}\right)>2.97 .
$$
Here $\det k$ is measured in the same Euclidean radial-circumferential orthonormal frame. At $b=1$ the residual is greater than $-.007+.39/(.28+.05)>0$. Up to $b=1.8$ we have $d\ge1-2.24(.423)>0$. At the right endpoint $d<.443$ and
$$
\mathcal R(1.8)/H(E,E)<(1.8/.28)(.443)-2.24(2.97)<0.
$$
The intermediate value theorem supplies a factor $b\in(1,1.8)$ at which this scalar equation holds at the given point. The calculation treats $b$ as locally constant; choosing such roots independently pointwise would produce derivatives of $b$ and would require an additional compatibility argument. It guides simultaneous finite changes of the complete sphere and its own labelled metric rows, signed principal curvatures and all ordered ball pairs. It makes no claim of a common isometric factor or of positive reach for the completed family. For the stored quarter the curvature calculation has the same four local derivative hypotheses as the original normal-height proof.
