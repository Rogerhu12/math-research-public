# R2214. Bound the covariant shape derivative on the actual fine sphere

**Computer-assisted bound on the actual R2151 movie.** In its instantaneous metric the shape operator satisfies $\|\nabla S\|_{\rm op}<3.1\cdot10^6$ almost everywhere, uniformly in time. In [R2206](R2206-common-normal-heights-and-the-curvature-cost-of-smoothing.md) this pays the curvature cost of any height with
$$
 F\le2\cdot10^{-6},\quad p\le2\cdot10^{-5},\quad j\le .00026 .
$$
Indeed $m>.999993$, $FL\le6.2$, so $K_f<3.0234$. This controls the geometry. R2210 separately shows why heights alone cannot give the required metric precision.

### Old physical third derivatives

Take every original R2118 positive-weight time control separately. Scale knots, endpoint values, radial jets and seam constants by $2^{200}$ to exact integers, checking integrality. Reconstruct the last shoulder jet from the cap before taking differences. For a quintic cell of width $h$ with initial jet $(a,b,c)$ use the first three Bernstein controls $a,a+hb/5,a+2hb/5+h^2c/20$ and the reversed ending formula. Repeated forward differences with degree factors and division by $h$ give the controls for every derivative needed below. Sum absolute component bounds over coordinates and frequencies. The temporal convex average preserves every resulting bound.

The four shoulder derivatives in order $xxx,xxq,xqq,qqq$ have vector norm at most $195,23,11,26$ by including the angular frequency powers. Thus the flat third tensor norm is at most $323$ by the triangle inequality, counting multiplicities. For the disk let $M_m(r)$ sum absolute third radial derivatives of the three physical Fourier coefficients at order $m$, in physical radius. The following sums are bounded at every regular radius.

|Weight multiplying $M_m$|Upper bound after summation|
|---|---:|
|$1$|8034|
|$m/3$|17827|
|$(m^2+3)/6$|98469|
|$m(m^2+11)/6$|1298835|

Use the flat radial and unit angular frame. For a complex mode $f(r)e^{imq}$ the last three third derivatives in that frame, suppressing the angular exponential, are
$$
 im(f''/r-2f'/r^2+2f/r^3),\quad
 f''/r-(1+m^2)f'/r^2+2m^2 f/r^3,\quad
 im(3f'/r^2-(m^2+2)f/r^3).
$$
They follow by differentiating the polar Hessian, including the two rotating frame slots. The initial radius Taylor polynomial through degree two has zero Cartesian third derivative by the verified pole orders. Insert the integral remainder measured from zero. With $u=(r-s)/r$ the three kernels on $0\le u\le1$ are $im(1-u)^2,(1-u)(1-m^2u),im(3u-(m^2+2)u^2/2)$ acting on $f'''(s)$. The table therefore gives upper bounds
$$
 17827,\qquad 8034/2+98469,\qquad
 3(3\cdot17827)/2+1298835 .
$$
Here each nonnegative power term is integrated separately with its uniform weighted sum bound. The weighted maxima need not occur at the same radius. Including the radial derivative and multiplicities gives flat third tensor norm below $1.75\cdot10^6$.

### Addition of the repaired fields

R2249 gives the fine correction's flat directional Hessian norm below $5$, hence the same bound in arbitrary pairs of flat unit slots by polarization. The three degree triples are $(25,23,13),(46,45,25),(59,57,32)$. On the shoulder, Markov's interval and Bernstein's circle inequalities give a further third derivative norm at most $10\cdot59^2/X+5\cdot57$ with $X>3.19$. On the disk the Jacobi harmonics are Cartesian polynomials of degree at most $D=119$. On radii $r\ge R/2$ apply Markov along the whole diameter to the Cartesian Hessian in fixed slots and Bernstein to the circle, giving $5(D^2+2D)/R$. Inside, each straight chord through the point has length at least $\sqrt3 R$ and gives $10D^2/(\sqrt3 R)$. Here $R>1.18$.

Let $T$ denote the resulting flat third tensor bound and $s$ the R2159 lower singular value, $.22777$ or $.86250$. In flat coordinates differentiating the second form gives the normal contraction of the third derivative and three terms pairing the second form with the connection difference. On a pair of instantaneous unit vectors the latter difference has intrinsic length at most $355/s^2$ by the R2249 flat Hessian estimate and tangential projection. Hence
$$
 \|\nabla S\|\le T/s^3+3\cdot3.0229\cdot355/s^2<3.1\cdot10^6
$$
in either chart. Matching second jets preclude jump measures in the weak third derivatives.

[third.py](../scripts/r2214/third.py) prints the exact integer calculation. Use R2162 settings with SECTION 0, 1, 2. [Run 48904672518](https://github.com/Rogerhu12/math-research-public/actions/runs/48904672518) ZIP identifiers and SHA-256.

```
Third 0 16586618180 ec82621bbd13c2fb7b1cb919cfca41bd5ce113af3455b2f455308dcb95a818e9
Third 1 16587101864 5cf544a8b78e1f5a92ce3ef3250599aa1cb8f57125e4c1aa22d8b78e3b3ada5f
Third 2 16585794007 7a73914b5d40e60da9e7c435e682b6d0083f7331b34bf6983821ae0ad0987dbf
```
