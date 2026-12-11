# Two low Jacobi modes on a closed sphere and a positive-curvature obstruction between its equal-metric endpoints

**Status: proved for the two-endpoint construction and the obstruction.** The numerical rows below are finite full-position searches on the three specified surfaces. The endpoints have exactly the same three Gram rows. None of the three pairs can be connected by a strongly spatially $C^2$-continuous motion of embeddings with that fixed metric.

## Position and the two exact fields

Take $s$ equal to $1/10$, $1/5$ or $2/5$, $d=(16+12s)/30$, $L=3/5$, $t=\tanh(\sqrt{s}\,y)$, and put
$$
D=d(1-t^2),\quad Q=\tfrac12(1-t^2)-t^2/s,\quad B=Q+D/4 .
$$
Use even solutions $H''=DH,\ G''=(D-B)G$ with both initial values one. Here primes denote $y$-derivatives. Then $H\ge1$. For $p=t/\sqrt{s}$ the potential $D-B=-Q+3D/4$ satisfies
$$
-\partial_y^2+D-B=(-\partial_y+p)(\partial_y+p)+(1/2+3d/4)(1-t^2).
$$
A first zero of even $G$ would give a zero Dirichlet eigenfunction on the symmetric first-zero interval, contradicting integration of this identity. A decaying solution on the positive half-line would decay on both sides and contradict the same positive form. The coefficients approach constants exponentially, hence $G\sim c\exp(y/\sqrt{s})$ with $c>0$ at the north end. For example, variation of constants about $\partial_y^2-1/s$ gives a decaying and a growing fundamental solution with these leading exponents, and differentiating gives the corresponding leading derivatives. Likewise the Volterra equation for $H$, with $\int_0^\infty(1+y)D\,dy<\infty$, gives $H=O(1+y)$, $H'=a+o(1)$, $H=ay+b+o(1)$, $a=\int_0^\infty DH\,dy>0$. Decaying coefficient errors times a polynomial retain exponential decay in these last statements.

In a cylindrical frame $e_r,e_q,e_z$ write
$$
r=H/G,\quad z=L\int_0^yG^{-2}\,dy,\quad X=r e_r+z e_z,\quad u=G'/G,\quad v=H'/H .
$$
Define
$$
 f_2=(1-t^2)^{1/s},\qquad
 f_8=(1-t^2)^{4/s}\{1-(16/s+3)t^2\}.
$$
Both obey $f_j''+(j^2 B-D)f_j=0$. This follows by $\partial_y=\sqrt{s}(1-t^2)\partial_t$ and comparison of constant and quadratic coefficients after extracting $(1-t^2)^{j/(2s)}$. The quadratic coefficient condition for $j=8$ is $30d=16+12s$. Set
$$
 a_j=f_j/G,\qquad b_j=H[(u-(1-j^{-2})v)f_j-j^{-2}f_j']/L,
$$
$$
 V_j=a_j\cos(jq)e_r-(a_j/j)\sin(jq)e_q+b_j\cos(jq)e_z .
$$
In particular $b_j'=H(u-v)(f_j'-uf_j)/L$. The $yy,qq$ linearized strains vanish since $r'a_j'+z'b_j'=0$ and $V_{j,q}$ has no tangential horizontal component. The mixed row reduces to
$$
 -(j-j^{-1})r'a_j-jz'b_j-r a_j'/j=0
$$
by substitution. Thus for $Y=.332V_2+.0015V_8$ the two actual positions $F_\pm=X\pm Y$ have the same full $g=dX^\top dX+dY^\top dY$, positive definite wherever polar coordinates are regular.

Near a pole, $r$ is a monotone coordinate, $y\asymp|\log r|$, $|z-z_{\rm pole}|=O(r^2/|\log r|^2)$, $a_j=O(r^{j+1}/|\log r|^{j+1})$, and $b_j\sim c_j r^j/|\log r|^{j-1}$ for $c_j\ne0$. Indeed $f_j\sim c'_j e^{-j|y|/\sqrt{s}}$, $u\to1/\sqrt{s}$, $v=O(1/y)$ at the north pole. In $r$-coordinates, each derivative through order two costs at most one power of $r^{-1}$, by the displayed ODEs and $dr/dy\asymp-r$. The angular factors have fixed finite order. Adding the two poles in horizontal Cartesian coordinates gives regular $C^2$ closed immersions. For embedded endpoints the images are also distinct modulo Euclidean motions. Both poles, and only these points, fail to have a $C^3$ graph, by the nonzero $r^2\cos(2q)/|\log r|$ term. Their tangent planes are horizontal. Reflection in the equator is a symmetry of each endpoint. After aligning a fixed pole, the leading signed second harmonic consequently forces $q\mapsto\pm q+\pi/2\bmod\pi$. Such a map takes the complete pure-two graphs to one another. Relative to those graphs the first eighth-mode vertical displacement at fixed horizontal position has leading term $\pm c\,r^8\cos(8q)/|\log r|^7$, $c\ne0$. The eighth-mode horizontal displacement is $O(r^9/|\log r|^9)$ and the slopes tend to zero. The two-mode horizontal coordinate differs from $r e_r$ by $O(r^3/|\log r|^3)$, which also leaves that leading term unchanged. Its sign cannot be reversed by the forced quarter turn or reflection.

## Why the endpoints cannot belong to one exact movie

At $(y,q)=(0,0)$ both endpoints have tangents $L e_z,e_q$. Take common normal $e_r$. Write $B_0=1/2+d/4$ and $k=3(.332)+63(.0015)=1.0905$. Since $r''(0)=B_0$ and $a_j''(0)=-(j^2-1)B_0$, the two second forms in these coordinates are
$$
 \operatorname{II}_{\pm}=\operatorname{diag}(B_0(1\mp k),-1\mp k).
$$
The mixed component vanishes by symmetry. The intrinsic curvature is $B_0(k^2-1)/L^2>0$ and the two forms have opposite signs.

For an embedded endpoint the choice of outward normal gives the same relative orientation on both parameterizations. In fact the horizontal radial coefficient is positive for $r>0$. As $H\ge1$ and $(1-t^2)^{4/s}\le e^{-(8/s)t^2/2}$, the bound $|f_8|\le1+2.15(2/\mathrm e)$ holds throughout all three inputs. Thus $F_\pm\cdot e_r\ge r[1-.332-.0015(1+2.15(2/\mathrm e))]>0$. The positive vertical ray from the north pole never meets the surface again, so the north pole has upward outward normal for each embedding. Each north-pole horizontal chart has identical first derivative on both surfaces. By connectedness this determines the relative orientation at $(0,0)$. An ambient reflection also preserves intrinsically specified outward orientation. Along a continuous movie of embeddings, outward normals and second forms at a fixed material point vary continuously in the strong spatial $C^2$ topology. The determinant there is the same strictly positive number times $\det g$, so the forms cannot reverse definiteness. If an endpoint is not embedded, it already fails the movie requirement. This excludes all three frozen endpoint pairs independently of trial basis, clock and iteration count.

## Complete position searches

The source fixes the equatorial quadrupole clock and allows all three world-position components, both angular parities and both temporal directions about the midpoint. The smooth pole corrections have factor $r^3$. The successive training arrays $(y,q,t)$ are $(45,48,5),(65,64,7),(83,96,9)$, with iteration budgets $200,350,460$. Each stage is evaluated on $17$ phases and a finer spatial grid; the final evaluation is $165\times192\times17$. Entries below are maxima on that last grid. Diameter-column values are twice the sampled distance from the origin, and marks are the sampled full-$O(3)$ eight-point RMS after optimizing translations.

| $s$ | Iterations in sequence | $yy,yq,qq$ maxima | Midpoint maxima | Minimum area ratio | Sampled diameter column | Mark/diameter | Endpoint curvature diagnostic |
|---|---|---|---|---:|---:|---:|---:|
| .10 | 119,256,460 | .015168,.013957,.028517 | .013792,.009787,.020040 | .98694 | 3.191293 | .208068 | 9.0627 |
| .20 | 103,316,460 | .016099,.013978,.029512 | .013732,.009668,.021480 | .98649 | 3.186079 | .208409 | 9.0391 |
| .40 | 110,350,460 | .018660,.014520,.031263 | .013620,.009571,.023697 | .98537 | 3.174276 | .209184 | 8.9565 |

The curvature diagnostic omits $r\le.10$. All three searches missed the common-metric target. No reach bound or grid-independent diameter certificate is inferred. The endpoint identity follows from the two fields, independently of floating-point arithmetic.

Workflow claim at trigger f93754a3b84796216e5184f2d8b0e47e912c880b, run 48702780531. The complete producer is [jacobi_two_eight_movie.py](../scripts/r1735/jacobi_two_eight_movie.py), Git blob 5ae2fb035f04b85923c8e50854cd3ae885695f59. With each value of JACOBI_MOVIE it produces jacobi_movie.json and jacobi_movie.npz (coefficients for every stage).

| Word | Job | JSON SHA-256 | NPZ SHA-256 |
|---|---:|---|---|
| slow | 149706256180 | fd484dd52dc2cc5e97bd7c2d68e4e20f161dc87e36b5ae3cac82e7a96283ac1b | d14c97bd5c7ee3abbe02473464d4fbb57720cb87a7e73a53da8cc1ee139904f4 |
| medium | 149706256410 | 4695d4196c0097f20ff23c50d7685bb6c6074826a2d2eb38e53433239efd35d9 | a584ecd3e2208e237eb9efaf79d49ca5a3549705ae5670d8c40aa84e4d7a15da |
| fast | 149706256377 | f23b2758012b6ae2fa76ab96f3c1bb863cd92588b9bb9380f7c811c8279aa2ac | 1dbdd7cef20a96e0d3fc7d9b8d8920f57971bb171d8b2a8d71f6f60aa436f08c |
