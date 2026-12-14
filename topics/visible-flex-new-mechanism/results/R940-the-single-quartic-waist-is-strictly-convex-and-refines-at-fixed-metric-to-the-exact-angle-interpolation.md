# The single quartic waist is strictly convex and refines at fixed metric to exact angle interpolation

**Proved.** Keep the original material labels, endpoint tangent fields, comparison speed $C$, transverse vertical derivative and interval $[-1,1]$ in the [single-quartic construction](./R940-the-sharp-angle-of-a-polynomial-material-tangent-and-a-single-quartic-on-the-actual-waist.md). Suppose the endpoint tangent angles $\beta_0,\beta_1$ have positive derivatives and angular gap at most $\pi/2$. Every degree $n\ge4$ gives a closed embedded waist of strictly positive curvature throughout the interval. There are no intermediate losses of turning rate below the smaller endpoint rate at the same label. As $n$ increases the positions converge with all derivatives to the exact constant-speed family with linearly interpolated angles. These conclusions and error bounds concern the waist and its prescribed first transverse derivative. They impose no metric estimate on either open cap.

| Degree | Upper bound on uniform relative Gram error |
|---:|---:|
| 4 | $6.33\cdot10^{-7}$ |
| 5 | $1.64\cdot10^{-9}$ |
| 6 | $2.80\cdot10^{-12}$ |
| 7 | $3.42\cdot10^{-15}$ |
| 8 | $3.14\cdot10^{-18}$ |

## A common bound on the parameters

Use $a_n=\cos(\pi/(4n))$ and the polynomial $B_r$ of the preceding result. At time $t$ write $\gamma_n(r,t)=\arg B_r(a_n t)$ on the branch from $r=0$. Factoring each quadratic and expanding its logarithms gives
$$
 \gamma_n(r,t)=2\sum_{k\ge1}\frac{r^k}{k}\,T_k(a_n t)
                      \sum_{j=0}^{n-1}\sin(k\phi_j),
 \qquad \phi_j=(2j+1)\pi/(2n).
$$
The inner sum is zero at even $k$ by reflection. At odd $k$ it is $1/\sin(k\pi/(2n))$ by geometric summation. Thus for $t=1$ and $0<r<1$ the first $2n-1$ terms are nonnegative. The first term and a geometric tail bound give
$$
 2\gamma_n(r,1)\ge
 \frac{2r}{\sin(\pi/(4n))}-\frac{2r^{2n}}{1-r}.
$$
At $r=.617/n$ the leading term is at least $8(.617)/\pi$ and the tail loss is less than $10^{-6}$. This exceeds $\pi/2$ in total. Consequently the solution $r_n$ of
$$
   2\gamma_n(r_n,1)=\Delta=\beta_1-\beta_0
$$
satisfies $|r_n|\le .617/n$. The preceding result also gives $|r_4|<.154$. The exact maximal error over time at this label is
$$
       \frac{2r_n^{2n}}{1+r_n^{4n}},
$$
which gives the table. Its maximum in time is attained already at $t=0$. The comparison metric used throughout is exactly the one with speed $C$.

## No curvature concentration relative to the two endpoint rates

For a factor of $B_r(x)$ put $c=\cos\phi_j$. The derivative of its phase with respect to $r$ is
$$
    \frac{2\sin\phi_j\,(x(1+r^2)-2rc)}
             {|1-2rx\,e^{-i\phi_j}+r^2e^{-2i\phi_j}|^2}.
$$
The derivative of this expression in $x$ has the sign of
$$
  (1+r^2)((1-r^2)^2-4r^2(c^2+x^2))+16r^3 c x .
$$
This is positive since $|r|\le.155$, $|x|,|c|\le1$, and
$(1-.155^2)^2-8(.155)^2-16(.155)^3>0$. Hence $\partial_r\gamma_n(r,t)$ is strictly increasing in $t$, odd in $t$, and at $t=1$ it is positive. Write
$$
    u=\frac{\partial_r\gamma_n(r_n,t)}{\partial_r\gamma_n(r_n,1)} .
$$
Then $-1\le u\le1$. Differentiating the interpolated angle in material longitude gives
$$
   \partial_\theta\!\left(\frac{\beta_0+\beta_1}{2}
          +\gamma_n(r_n,t)\right)
    =\frac{1-u}{2}\beta_0'+\frac{1+u}{2}\beta_1'.
$$
In particular the curve is strictly convex. With $E_n$ the error bound from the table (or $2(.617/n)^{2n}$ for higher $n$), its curvature at the label lies between
$$
 \frac{\min(\beta'_0,\beta'_1)}{C\sqrt{1+E_n}}
 \quad\text{and}\quad
 \frac{\max(\beta'_0,\beta'_1)}{C\sqrt{1-E_n}} .
$$

## The fixed limiting motion

Set $z=nr$. On $|z|\le .62$ the same convergent series gives
$$
  \gamma_n(z/n,t)=\frac{2z a_n t}{n\sin(\pi/(2n))}+O(n^{-2})
                 =\frac4\pi z t+O(n^{-2}).
$$
For every fixed number of derivatives in $z,t$, the tail from $k=3$ is still $O(n^{-2})$. Indeed the sine sum is bounded by $n$, and derivatives of a fixed order $l$ of $T_k$ on $[-1,1]$ are bounded by a constant times $k^{2l}$ by iterating the polynomial derivative inequality. Equivalently expand $T'_k=kU_{k-1}$ in nonnegative Chebyshev coefficients of sum $k^2$ and iterate. The powers of $z/n$ give a convergent geometric majorant after these polynomial factors.

The limiting derivative in $z$ of $2\gamma_n(z/n,1)$ is $8/\pi>0$. Inverting at $\Delta$ and differentiating the identity repeatedly shows $nr_n=\pi\Delta/8+O(n^{-2})$ in every fixed smooth norm of the angular label for smooth endpoints. Hence the phase converges to $t\Delta/2$ with all fixed derivatives. The squared normalized speed equals
$$
  1+\frac{2r_n^{2n}}{1+r_n^{4n}}T_{2n}(a_n t)
$$
and its nonconstant part goes to zero faster than every inverse power of $n$, also with all fixed derivatives. The actual tangent therefore converges to
$C\exp(i((1-t)\beta_0+(1+t)\beta_1)/2)$, and the centered primitive has the asserted convergence. No angular endpoint data, metric or parameter range vary in this refinement.
