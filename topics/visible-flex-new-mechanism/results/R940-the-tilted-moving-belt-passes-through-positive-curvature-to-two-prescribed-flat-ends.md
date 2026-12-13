# An entire moving belt through both curvature signs with two flat end metrics fixed in advance

**Proved.** The [tilted belt on a thick torus](./R940-a-moving-noncharacteristic-belt-forces-both-displacements-under-any-isometric-return.md) can be continued on both sides into open rings with precisely
$$
                g=dv^2+(1+.95v)^2 ds^2,\qquad s\bmod 2\pi .
$$
Keep the original negative curvature on a smaller open central ring. Between that ring and **each** of these two flat ends there is a whole ring of positive curvature. The belt including these extensions has an exact common metric, and the entire closed extension has $D_0<2.625$, reach $>.263$, material displacement $>.89$ and strict image change. As before the round-tube part of the return is not isometric. The [one ppm survival of the mark](./R940-three-intrinsic-distances-transport-the-rim-displacement-through-a-one-ppm-return.md) applies without modification to any adequate replacement.

The two ends have exact intrinsic developments and straight rulings with a formula below. This allows either end to be continued with the same material coordinates, or used to start a further nonflat piece. The transition does not rely on an analytic cutoff in the transverse variable.

## Uniform continuation with a smooth transverse control

Use the notation of (1)–(4) of the tilted belt, putting the material shift into the initial data, so that $s$ in the following equations is always the **material** angle. More generally allow $f=f(s,v)$ positive, periodic and analytic in $s$ on a fixed complex strip, smooth in $v$, real for real arguments. The curvature is $K=-f_{vv}/f$, with no $s$ derivatives. The equations for $a,b$ still read
$$
      c=(b^2+K)/a,\qquad
      a_v=(b_s+f_v(c-a))/f,\qquad b_v=(c_s-2f_v b)/f.             \tag{1}
$$
In the moving orthonormal frame of the previous construction the only changes are $f'$ to $f_v$ and the new $c$. Differentiating the two frame equations gives compatibility exactly by (1). Integrate the transverse frame and position equations from the periodic initial data to get $X_s=f E$, $X_v=W$ everywhere.

We give the analytic-in-one-variable existence detail because the control may turn on and off very rapidly. Assume $f,f^{-1},f_v,f_{vv}$ uniformly bounded on the fixed complex strip for a common real $v$ interval. The analytic initial data range over a compact family with $a$ separated from zero. On a smaller strip and uniform small $v$ interval the solution exists, with $a,b$ differing from their initial data by $O(|v|)$ also in every fixed number of angular derivatives. Width and bounds here are independent of higher transverse derivatives of $f$.

Indeed, around a real $s_0$, subtract the initial analytic functions, calling the two differences $u$. Then
$$
          u_v=A(z,v,u)+B(z,v,u)u_z,\qquad z=s-s_0 .
$$
The coefficients are analytic on a uniform polydisc in $(z,u)$ with uniform bounds, by Cauchy estimates also for $K_s$. Majorize the absolute Taylor coefficients of each entry by $C/(1-L(z+u_1+u_2))$, using sufficiently large $C,L$. In the integral equation from zero insert a scalar multiplier $\xi$ in front of its whole right side. Successive powers of $\xi$ are determined by the lower ones, with no time differentiation. The coefficient at $\xi^n$ in either component, in absolute angular Taylor coefficients, is bounded by that of $\xi^n$ in
$$
      U=\frac{\xi |v| C}{1-L(z+2U)} .
$$
For $v\ge0$ this scalar series satisfies $U_v=\xi C(1+2U_z)/(1-L(z+2U))$. This proves the comparison inductively by multiplying, differentiating in $z$ and integrating in $v$. Negative $v$ uses the same bound with $|v|$. The small branch converges uniformly for $|\xi|\le 2$ and $z,v$ sufficiently small, hence one can set $\xi=1$ and differentiate on smaller angular discs. The coefficient recursion is identical on overlapping charts, so the solutions agree there and are periodic. Smoothness in $v$ follows from (1). The construction depends continuously on time in every finite spatial norm for the fixed smooth controls, by convergence on smaller discs and the equations. It agrees with ordinary analytic continuation in any analytic initial neighborhood, by uniqueness there or by the same uniquely determined recursion in powers of $v$ when the data are analytic in $v$. For the latter argument the majorant construction can also be made on complex radial line segments wherever the data are bounded analytic in both variables.

## Both transitions and the closed surface

Write $\alpha=.95$, $f_b=1+\alpha v$, and let $f_*$ solve $f_*''=(.94+v)f_*$ with the same value and derivative at zero. Use
$$
               f=f_b+\chi(v)(f_*-f_b)
$$
with a smooth cutoff equal to one near zero and zero for $|v|\ge d$. Use the logarithmic transition between $d^2$ and $d$ so that $|v\chi'|+|v^2\chi''|=o(1)$. Since the difference has zero first jet, for small $d$ we have $-.97<K<.10$ in a fixed small neighborhood. At the very center the curvature is negative. On either side the equality of the slopes at zero and on the flat end requires both signs of $f_{vv}$ on the way, giving the positive rings.

For completeness, in the interval script of the tilted belt replace the single numerical input $.94$ inside the function bounds in the expression for the shape norm by $.97$ and then by $-.10$ (JavaScript literals .97 and -.10). The respective upper bounds on sMax are $3.341$ and $3.664$. The norm is convex as a function of $K$, since the matrix is affine in $K$ at fixed $a,b$. Thus on the smoothed varying profiles the norm at the initial frame data is below $3.68$ simultaneously for the whole control interval, by taking sufficiently small perturbations. By the uniform continuation above, choose the strip small enough that throughout it the actual norm is below $3.70$ at every time. In particular this works at positive curvature and through the exact zeros of the curvature on the flat portions.

Take $d$ sufficiently small, retaining flat rings beyond $|v|=d$ in the exact solution. For example glue back to the original physical tube with a second logarithmic cutoff starting at $|v|=3d$ and ending at $|v|=\sqrt{3d}$. All second derivatives of the exact solution are uniformly bounded there by the frame equations, including the term $f_s$ in $X_{ss}$. Since the value and first jet agree on the central circle, the two surfaces differ by $O(v^2)$ in position and $O(|v|)$ in first derivatives. Thus the principal norm of the closed patch is bounded by $\max(3.70,1/.267)+o(1)$ as in the original gluing. Compact off-diagonal pairs and the short graph chord estimate there give the claimed reach. The original marks away from the seam, the strict diameter bound and the noncongruence test on the central negative ring persist. All widths are chosen positive and fixed before evaluating the movie.

## The end in explicit straight lines

At any chosen transverse station $v_0$ in either flat end, evaluate $a,b,E,W,n$ there and put $j=-b/a$. For small $u$ the continuation into that flat side is
$$
           X(s,v_0)+u\{ W(s,v_0)+j(s)E(s,v_0)\}.                  \tag{2}
$$
Its material assignment is given by the identical straight construction on the intrinsic development
$$
 D(s,v)=(\alpha^{-1}+v)(\cos\alpha s,\sin\alpha s),\qquad
 D(s,v_0)+u\left(D_v+j(s)D_s/f_b(v_0)\right) .
$$
Indeed $c=b^2/a$ and the derivative of the spatial ruling vector is
$$
            (\alpha+j_s)E-\alpha j W .
$$
There is no normal component. This is exactly the same differentiation rule in the developed plane. The two maps therefore have matching first forms, with transverse differential nonsingular near zero. At the seam the first jets agree in the development coordinates and the second jets agree by the known angular and mixed terms and Gauss. The development is used on the cover; adding $2\pi$ rotates it by $2\pi\alpha$, giving a well-defined local parameter change on the annulus. In particular the varying $j$ is not being treated as a fixed material slope. Formula (2) itself suffices as an exact $C^2$ continuation. Equivalently on the flat neighborhood in the smooth solution the null direction of the shape matrix has straight integral lines: the Codazzi identity in an orthonormal principal frame gives zero geodesic curvature of the null direction wherever the other curvature is nonzero. Its normal curvature also vanishes. This identifies (2) with the existing smooth continuation.
