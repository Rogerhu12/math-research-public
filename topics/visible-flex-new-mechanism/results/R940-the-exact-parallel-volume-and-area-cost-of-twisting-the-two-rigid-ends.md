# Exact parallel volume and area cost of twisting the two ends

**Proved.** Use the [twisted core](./R940-a-rounded-twisted-box-with-true-initial-diameter-and-two-sided-tube.md) but allow $a,k$ to vary. Keep $H=2.54,b=1.01$, set $B=b+k$ and write $\lambda=|r|$, where $r$ is the twist rate. Put
$$
 f(x)=\sqrt{1+\lambda^2 x^2},\quad I(x)=\int_0^x f(t)\,dt,\quad
 h(x)=\lambda\arctan(\lambda x),\quad L(p)=\sqrt{1+\lambda^2(a^2+p^2)}.
$$
On the full outward distance interval $0<d<1/(\lambda+\lambda^2\sqrt{a^2+B^2})$ the volume of the parallel body is exactly
$$
             4Hak+dA+\tfrac12 d^2 J+\tfrac{4\pi}{3}d^3,
$$
where
$$
\begin{aligned}
 A&=4ak+4H(2I(a)+I(B)-I(b)),\\
 J&=-4H\{k h(a)+a[h(B)-h(b)]\}+2\pi(2a+k)\\
 &\quad+4H\!\sum_{p\in\{-b,B\}}\!
 L(p)\arccos\!\left(\frac{-\lambda^2ap}{f(a)f(p)}\right).
\end{aligned}                                                        \tag{1}
$$
The upper endpoint is infinite at $\lambda=0$. In particular area and integrated **sum** of the outward principal curvatures at distance $b$ are $A+bJ+4\pi b^2$ and $J+8\pi b$.

## Face, edge and vertex terms

The rotation of each horizontal section preserves core volume. On the two axial end faces the combined area is $4ak$. A longitudinal face with signed outward offset $p$ and local tangential coordinate $s$ has parametrization $(Q_{ry}(s,p),y)$ in suitable oriented orthogonal axes, allowing reversal of the twist sign. Its area density is $f(s)$. In the moving coordinates the outward normal has transverse part $(0,1)/f(s)$ and axial part $-rs/f(s)$. The first form has entries $1,-rp,1+r^2(p^2+s^2)$. The three normal components of the second derivatives are $0,r/f(s),-r^2p/f(s)$. The trace of the derivative of the outward normal, multiplied by the area density, is consequently $-r^2p/(1+r^2s^2)$. On the two horizontal edges of the cross section use $p=-b,B$, $s\in[-a,a]$. On both lateral edges use $p=a$ and the absolute $s$ range $[b,B]$. Integration gives $A$ and the first term of $J$.

At an edge take unit outward normals in the arc between the normals of the incident faces. Its contribution to the linear term of the parallel **area** is edge length times arc angle, integrated along the edge. On corresponding edges of the two axial faces the angles sum to $\pi$ pointwise, giving $2\pi(2a+k)$. The longitudinal corner helix at depth associated to $p$ has speed $L(p)$ with respect to $y$. The two incident normals have dot product $-r^2ap/(f(a)f(p))$: the transverse components are orthogonal, and the product of the axial components is the displayed number. There are two such edges per depth, so their contribution is the final term of (1).

For completeness the outward offsets are disjointly parametrized up to seams by the face, edge and vertex normal bundles, by the earlier core projection argument. On a face the area Jacobian of $x+dn$ is $1+d\,\mathrm{tr}(Dn)+d^2\det(Dn)$ in tangent coordinates. On an edge parametrized by arclength, the two parameter derivatives are $\dot x+d\dot n$ and $d n_\theta$ with $\theta$ arclength on the unit normal arc in the normal plane. The oriented Jacobian along $n$ is $d$ plus a quadratic term. At a vertex only the quadratic term occurs. These Jacobians keep their initial sign throughout the allowed distance range by the projection Lipschitz estimate of the core proof, or by differentiating the normal inequality along the base stratum. In each stratum the coefficient of $d^2$ is the oriented area Jacobian of its normal map. Their combined integral is $4\pi$. Indeed the offset is a sphere, and its normal map is homotopic via the normal bundle identification to that of a rounded convex box by scaling the twist continuously to zero. Equivalently pull back the spherical area form on each smooth stratum along this homotopy and use Stokes' theorem; common seams cancel and at zero twist the vertex sectors cover the unit sphere once. Integrating the area in $d$ gives the volume formula. Differentiating the parallel area gives the integrated curvature sum since the seams have zero area and the oriented normals follow the same offset rays.

## Consequence for the free side wall

For $a=2.22,k=1.10$ the following values have absolute error below .00001.

| $\lambda$ | area | integrated sum |
| --- | --- | --- |
| 0 | 146.268057 | 92.111497 |
| .185 | 151.196261 | 95.296779 |
| .19 | 151.455915 | 95.463307 |

For direct bounds use $I(x)=x\int_0^1(1+(\lambda x)^2t^2)^{1/2}dt$, expand the binomial series and integrate termwise. Use the power series of arctangent and $\arccos z=\pi/2-\arcsin z$. Keeping indices 0 through 24 suffices since $|\lambda x|<.43$ and the absolute arcsine arguments are below .18. The binomial coefficient magnitudes and the arcsine coefficients are at most one, so the corresponding geometric tails suffice. Square roots can be enclosed to $10^{-10}$ by squaring, with $3.14159265358<\pi<3.14159265360$.

In particular the exact shell at these fixed parameters cannot use a common metric within one ppm throughout the twist. On a two-surface that would place every area between $1\pm10^{-6}$ times the same area. Even corrections converging to zero in local $C^1$ graphs on the two endpoint shells leave a nonzero area discrepancy. The long thin replacement alone therefore needs a change of the macroscopic background. Formula (1) allows the transverse width and depth to change while retaining the axial height and the central line.
