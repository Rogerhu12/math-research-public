# R3138. One corrected array controls the eighth-order whole-sphere test

**Use for the moving physical Gram.** In the spatial test of R3203 one can replace the radial and angular norming costs together by a factor below $1.013$, even on positive disk cells, using just **one** transformed array per tested matrix. The relevant maxima must be collected with the transformation. This does not change a previous maximum measured without it. Arithmetic and spectral approximation still require separate allowances.

Use the full periodic grid, filling reflections with their actual component signs. In each variable separately put
$$
 H_c f_j=f_j-c(f_{j-1}-2f_j+f_{j+1}).
$$
The following choices work, with $n$ the number of consecutive interpolation nodes centered about a grid interval.

$n$ | $c$ | $\eta_n$ 
---:|---:|---:
4 | $1/6$ | $3/128$
6 | $.254$ | $5/1024$
8 | $.31$ | $35/32768$
10 | $3/8$ | $63/262144$

Let $F$ be a symmetric matrix trigonometric polynomial and $D$ a strictly positive scalar trigonometric polynomial. In one variable use step $h$, degrees $d,e$, and $\kappa=\max D/\min D$ along that variable. Assume $H_c D>0$ on the grid. If the nodal operator norms of $(H_c F)/(H_c D)$ are at most $m$, then
$$
 \sup\|F/D\|\ \le\ m\frac{1+\kappa\eta_n(eh)^n}{1-\kappa\eta_n(dh)^n}
$$
whenever the denominator is positive. For constant $D$ one takes $e=0$. For a product of positive single-variable denominators, apply the result successively in each variable to the array transformed in the remaining variables. Thus only the product filter on both numerator and denominator is needed, with the product of the stated factors. Each $H_c$ costs at most $1+4c$ in sup-norm amplification of **absolute** input errors, before allowing for the arithmetic in the filter itself.

**Why one filter suffices.** For a point $s\in[0,1]$ interpolate at the integer nodes $1-n/2,\ldots,n/2$. The interpolated value is a convex combination of the entries of $H_c f$. First, every $f_j$ itself is such a combination on a periodic grid. Indeed $H_c$ preserves constants, and its inverse exists and is positive by the minimum principle at a negative minimum.

It remains to write the Lagrange formula as a nonnegative combination of raw values and corrected ones. Ignore the immediate endpoint cases. With $m_0=n/2$ let $u_k,v_k$ be the magnitudes of the weights at $-k,1+k$, respectively, for $0\le k<m_0$ and zero outside. The signs are $(-1)^k$. Put $A=2+1/c$. For $n=8,10$ remove the two outer negative weights by including $u_3 H_c f_{-2}/c$ and $v_3 H_c f_3/c$. This leaves nonnegative coefficients at $-2,3$, since
$$
 \frac{u_2}{u_3}=\frac{m_0+2}{m_0-3}\frac{s+3}{s+2}\ge A
$$
and reflection gives the other inequality. For $n=4,6$ omit this operation. The negative coefficients still to be removed at $-1,2$ have magnitudes $a=u_1-u_3,\ b=v_1-v_3$, both positive. Include $a H_c f_0/c$ and $b H_c f_1/c$.

At zero the residual coefficient is $u_0-Aa+b$. For $n=4$ direct substitution gives $u_0/u_1+v_1/u_1=3(1+s)/s+(s+1)/(2-s)\ge8$. In general with $B=(m_0+1)/(m_0-1)$ the corresponding expression is
$$
 B+\frac B s+\frac3{2-s}-1\ \ge\ B-1+\frac{(\sqrt B+\sqrt3)^2}{2}.
$$
This is at least $A$ in every row. Also $A u_3\ge v_3$ since their nonzero ratio $v_3/u_3=(s+3)/(4-s)$ is at most $4/3$. These weight ratios follow directly from the factorial denominators in the Lagrange basis. The residual at one follows by reflection. All other remaining coefficients are nonnegative. The sum is one by constant reproduction.

**Error.** For a scalar direction of $F$, the interpolation remainder is bounded by $\eta_n(dh)^n\sup\|F\|$ by the trigonometric Bernstein inequality. Indeed the product of distances to the nodes is maximal at $1/2$ by pairing reflected factors, giving $\eta_n=\binom{n}{n/2}/4^n$ after division by $n!$. Apply the analogous estimate to $D$. Convexity bounds the interpolated numerator by $m$ times the interpolated denominator. Substituting both remainders, dividing by $D$ and absorbing the term in $\sup\|F/D\|$ proves the formula.

**Actual parameters.** Use the eighth-order row with $dh\le34\pi/84$ radially and $dh\le278\pi/768$ angularly. The two $\eta_n(dh)^n$ are below $.0074,.0031$. Use $D=1$ except for the cleared radial disk factor $(r/f)^2$ in R3203, where $e=2,\ \kappa\le1.266$. Its filtered values are positive since $1-2c(\kappa-1)>0$, and $\eta_n(eh)^n<10^{-10}$. Therefore the product is below
$$
 \frac{1+1.266\cdot10^{-10}}{(1-1.266\cdot.0074)(1-.0031)}<1.013.
$$
For cosine time with $dh\le\pi/2$ and a constant denominator, the additional eighth-order factor is below $1.042$. A varying time denominator requires its own check.
