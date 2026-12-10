# An exact shear joint between moving translation patches, and a circuit that cannot close

A possible replacement for the rotational carrier is a collection of smooth patches of translation. The relevant distinction here is between one global sum $A(u)+B(v)$ and a construction where each joint actually changes the material chart and possibly the physical plane of the next generating curve. The theorem below allows the latter changes. It uses a nonstraight **open interval** of cylinder sections at each joint. It does not apply to an arbitrary discrete net. For the related discrete problem see Georg Nawratil, [Flexible discrete translational surfaces](https://arxiv.org/abs/2609.39517), 2026, concerning nets that stay translational. No discrete classification is used in this proof.

## A local construction

In a time-dependent orthonormal frame $X,Y,Z$, take $P=A(u)+B(v)$ up to translation with
$$
 A'(u)=\sqrt{1-p(u)^2/w}\,X+\frac{p(u)}{\sqrt w}Z,\qquad
 B'(v)=\sqrt{1-w b(v)^2}\,Y+\sqrt w\,b(v)Z .
$$
Here $p,b$ are fixed smooth functions, $w=w(t)>0$ and both radicands are strictly positive. Primes in this display refer to material arclength. The metric is exactly $du^2+2p(u)b(v)\,du\,dv+dv^2$. On a strip with $p=p_*$ constant write $H=A'$ there. The position in that strip can be written $uH+B(v)$. Reflect the generating curve by
$$
 \widetilde B=B-2(H\cdot B)H .
$$
Then $\tilde u H+\widetilde B(v)=uH+B(v)$ when $\tilde u=u+2H\cdot B(v)$. Choose $B(0)=0$ or any fixed base label with zero position. The shear $2H\cdot B(v)=2p_*\int_0^v b$ is independent of time. These two patches agree on an open cylinder, with all derivatives in the common chart. The reflected plane for the generator need not agree with the old one. Indeed writing $R=I-2HH^\top$, one may choose $\widetilde X=-RX,\widetilde Y=RY,\widetilde Z=RZ$ and the constant value $\tilde p_*=-p_*$ to keep $H$ as the advancing direction. Beyond the joint $\tilde p$ may change smoothly. More generally a shear $\tilde u=u+s(v)$ with the same unit transverse speed on both sides satisfies $s'(s'-2H\cdot B')=0$ by taking norms.

## Circuit theorem

Consider finitely many patches of the displayed type. All scalar profiles and all atlas transitions are fixed in material coordinates. The frames and $w_i$ are continuous in time. Suppose there is a closed material path of positive length advancing through these patches in succession along the $u$ directions, with $v$ constant on each piece, smoothly through their cylindrical overlaps. Orient each chart to advance along this path. At each transition assume a common open cylinder with both $u$ directions equal to the same oriented ruling, and with a nonstraight projected transverse curve. The profiles on the two sides can be different. The same patch may be visited more than once. **No $w_i$ along that circuit can vary continuously on a time interval.**

In particular this excludes closing an entire row of the shear joints by replacing different corners with differently calibrated translation patches. A return label for such a path exists, for example, if the successive overlaps identify the whole of each compact transverse interval with the next and the return is a self-map of the first interval. This follows by the intermediate value theorem, provided the patches and overlaps are regular at the resulting label. The assertion is conditional on this circuit, not on any topology of an unspecified completion.

### Matching cross sections forces an affine change of parameter

Project normally to the common ruling $H$. For patch $i$ with terminal value $p_i^*$ let $s$ be transverse **projected** arclength. Its differential in absolute value is
$$
 |ds|=\sqrt{1-(p_i^* b_i(v))^2}\,|dv| .
$$
This is independent of time. Both sides identify the same arc by the fixed overlap. After a possible constant reversal of transverse traversal we can take $v$ increasing with $s$ on either side, changing $Y_i,b_i$ to their negatives if necessary. Put
$$
 h_i(s)=\frac{b_i(v(s))}{\sqrt{1-(p_i^* b_i(v(s)))^2}},\qquad
 d_i=w_i-(p_i^*)^2 .
$$
In the orthonormal basis $Y_i,L_i$ of $H^\perp$ with $L_i$ the normalized projection of $Z_i$, the projected unit tangent has components
$$
 \left(\sqrt{1-d_i h_i^2},\sqrt{d_i}\,h_i\right).
$$
It follows that on an open interval of nonzero curvature $\kappa$ of the projected section,
$$
 \kappa^{-2}=\frac{d_i^{-1}-h_i^2}{(h_i')^2}
             =\frac{d_j^{-1}-h_j^2}{(h_j')^2}.
$$
The interval can be chosen the same for every time since nonvanishing is equivalent to $h_i'\ne0$. If $w_i$ varies, evaluation at one label makes $d_j^{-1}$ a positive affine function of $d_i^{-1}$, so $w_j$ varies too. By taking two distinct values, the slope $A=(h_j'/h_i')^2>0$ and intercept $h_j^2-A h_i^2$ must be constant in $s$. Integrate $h_j'=\sigma\sqrt A\,h_i'$ locally with constant sign $\sigma$. The intercept can then be constant only if the integration constant vanishes, because $h_i$ varies. Therefore
$$
 h_j=\sigma\sqrt A\,h_i,\qquad
 d_j=d_i/A,\qquad
 w_j=(p_j^*)^2+(w_i-(p_i^*)^2)/A .
$$
Comparing the actual projected unit tangents at two labels with linearly independent tangents now gives $Y_i=Y_j$, $L_i=\sigma L_j$ after the possible orientation choices. In particular the unoriented $Y$ axes coincide. The advancing paths all lie in one plane perpendicular to these axes at a given time. This conclusion also applies on the rest of the same straight ruling or adjoining flat portion of that cylinder, since each patch has a single frame.

### Closure has an impossible real analytic continuation

Take a varying $w=w_1$ on the circuit. Every $w_i$ is an affine function of $w$ with strictly positive slope by the preceding calculation. Fix the initial point and tangent of the planar path by a rigid motion in its plane. In each arc of the path the angle change from that piece's initial label $u_i$ is
$$
 \eta_i\left(\arcsin\frac{p_i(u)}{\sqrt{w_i}}-
             \arcsin\frac{p_i(u_i)}{\sqrt{w_i}}\right)
$$
for a fixed sign $\eta_i$. This uses an orientation of the plane transported by the first frame. Each sign is fixed by continuity. The total tangent angle at any label is obtained by adding the completed changes and the current partial change, since tangents match. Its sine and cosine can be integrated against the fixed material arclength on each piece. The resulting end-to-end vector is real analytic as a function of $w$ on the interval where every $w_i>\max p_i^2$ on its traversed piece. This follows also from locally uniformly convergent power series, using compactness of the pieces. This interval contains the realized parameters and extends to $+\infty$.

The vector vanishes on an interval because the material path closes and $w$ varies continuously. It must vanish throughout that analytic interval. Yet as $w\to+\infty$ every angular change tends uniformly to zero, so the vector tends to the positive total length times the initial unit tangent. This contradiction proves the theorem. The transverse arcs need not themselves be real at large $w$. Only the planar advancing path formula was analytically continued.

A useful distinction for a new construction is that a flat-only connection has no nonzero projected curvature to impose this affine transfer. Also a changing ruling direction in the material atlas, or a nontranslational region with nonzero intrinsic curvature interrupting each such path, is outside the argument.
