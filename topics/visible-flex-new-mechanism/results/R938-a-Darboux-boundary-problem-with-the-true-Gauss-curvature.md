# R938. A Darboux boundary problem with the true Gauss curvature

## 1. One registered material meridian and its two hard frames

Use the R924 first collar-to-collar metric $ds^2+D(s)^2d\phi^2$, with $0\le s\le L=47/40$, and the two original hard embeddings. Write $y=\phi-\pi/2$, $T=Y_s$, $b=Y_\phi/D$, $N=T\times b$. A solution of the surface problem restricts on $y=0$ to
$$
 X'=T,\qquad T'=kN,\qquad b'=\omega N,\qquad N'=-kT-\omega b,\qquad
 S=\begin{pmatrix}k&\omega\\\omega&A\end{pmatrix},\quad
 kA-\omega^2=K=-D''/D.                                             \tag{1}
$$
These are necessary equations on a material geodesic. They come from the Christoffel symbols $\Gamma^\phi_{s\phi}=D'/D$, $\Gamma^s_{\phi\phi}=-DD'$ and the Gauss equation. In particular the mixed curvature is coupled to the rotation of the actual registered transverse vector. Prescribing it without also rotating this vector changes one of the two physical boundary frames.

Let $r_0+r_0^3/3=3/4+(3/4)^3/3+1/200$, $r_1=1/32-1/2048$, and $a_0=1,\ a_1=(6/5)/[(1/32)+(1/32)^3]$. Write $Q_0=I$ and let $Q_1$ be the actual R914 rotation about $e_y$, with $(Q_1e_x)_z=-2(1/32)/(1+(1/32)^2)$. Put $h_0=0,\ h_1=4/25$. On the open Enneper ends,
$$
 \begin{split}
 X&=a_iQ_i(0,r-r^3/3,-r^2)+h_ie_z,\\
 T&=Q_i(0,1-r^2,-2r)/(1+r^2),\quad b=-Q_ie_x,\\
 N&=T\times b,\qquad
 k=-2/[a_i(1+r^2)^2],\quad \omega=0,\quad A=-k.
 \end{split}                                                        \tag{2}
$$
Here $r+r^3/3=r_i+r_i^3/3+(s-s_i)/a_i$, $s_0=0,\ s_1=L$. Thus $X,T,b,N$ are specified on two whole hard subarcs. A shooting problem starts from the first pose and matches the second position and frame. Even zero endpoint discrepancy on an approximating grid needs an independent continuous root before it yields a solution of (1) with the prescribed boundary values.

## 2. Two free functions with the exact determinant

Let $B=25/3-3/50$. At any material coordinate where $|K|<B^2$ pick a nonzero signed $p$ with $|K|/B<|p|<B$, and rotate the diagonal matrix $\operatorname{diag}(p,K/p)$ through an angle $t$. In the original frame this gives
$$
 k=p\cos^2t+(K/p)\sin^2t,\quad
 \omega=(p-K/p)\cos t\sin t,\quad
 A=p\sin^2t+(K/p)\cos^2t.                                         \tag{3}
$$
Every such choice satisfies (1)'s determinant constraint and the two signed curvature bounds pointwise. In particular it permits $k=0$ in negative curvature without ever dividing by $k$. In positive curvature it automatically forbids a straight geodesic. The two signs of $p$ give different choices of coordinates on the allowable shape matrices. The finite family has two real cubic spline fields with envelopes vanishing throughout both open hard collars. There the eigenvalue and angle are set by (2). Inside, one bounded sigmoid represents the eigenvalue magnitude between $\sqrt{K^2+10^{-16}}/B$ and $B$, with the upper and lower bounds checked separately. These are controls of the fixed boundary-value problem. The function $D$ retains the original two quintic transition weights and both original Enneper germs.

For integration let $F=[T,b,N]$, $v=(\omega,-k,0)$, and $[v]_\times w=v\times w$. Then $F'=F[v]_\times,\ X'=Fe_1$. A constant cell of size $h$ advances $F$ by $\exp(h[v]_\times)$ and advances $X$ by $F\int_0^h\exp(t[v]_\times)e_1\,dt$. Differentiating both matrix functions and the two controls yields the endpoint Jacobian on the same computational mesh. Cells contained in the true open collars instead use the relative poses from (2) directly. Fourfold radial refinement then tests the resulting control vector against a second discretization of the same actual boundary data. Coarse and refined endpoint discrepancies, all control values, every sampled frame and curvature, and the largest signed ordered normal-ball ratio accompany the result. Finite residuals and binary matrix exponential errors remain debits.

## 3. An explicit transverse surface jet

The two true transverse Cartesian traces which follow from this shooting solution are
$$
 V=Db,\qquad W=-DD'T+D^2 A N.
$$
On a smooth material cell the registered polynomial patch $Z(s,y)=X+yV+y^2W/2$ has $E=|Z_s|^2=1,\ F=Z_s\cdot Z_y=0,\ G=|Z_y|^2=D^2$ on its entire center meridian. In addition all three first angular variations of these target equations vanish. Indeed $V'=D'b+D\omega N$, $V\cdot W=T\cdot V'=0$, and $V'\cdot V+T\cdot W=0$. The second angular variation of the first equation also vanishes:
$$
 \tfrac12 E_{yy}=|V'|^2+T\cdot W'
 =D^2(\omega^2+K-kA)=0.                                          \tag{4}
$$
This distinguishes a curvature-compatible equation for the unknown axis from setting the three zero-order Gram entries alone. A true transverse expansion of a smooth solution has precisely these six registered Cartesian traces. On either smooth hard interval the full physical germ is given by (2) with the original angular dependence and is available beyond its quadratic Taylor polynomial.

The explicit computation records each of the three normalized Gram debits of this neighboring-angle polynomial at both signs of four angular offsets, with the original $D,D',D''$ at the actual radial marks and the numerical derivative of $A$ on each reported mesh. Interpolation between the midpoint curvature and output nodal locations is an additional numerical debit. Formula (4) is an exact implication for differentiable coefficient fields. Controlling the remaining angular variations, tracing the two Codazzi equations across material transition circles, closing the inner and outer full boundary circles, and establishing all mixed and global physical inequalities are distinct tasks. The frame solve and the previous three-turn radius test concern different spatial fields on the same material.
