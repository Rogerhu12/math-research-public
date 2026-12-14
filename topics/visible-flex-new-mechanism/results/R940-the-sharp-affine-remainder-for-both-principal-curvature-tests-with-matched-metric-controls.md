# The sharp affine remainder for both principal curvature tests with matched metric controls

**Proved.** Fix any material frame in dimension two and write the actual first form in it as $G=I+E$. For $\|E\|_{\rm op}\le\delta<1$ set
$$
 h(E)=\tfrac12\operatorname{tr}E,\qquad
 \eta(\delta)=\frac{(1+\delta)\delta^2}{1+\sqrt{1-\delta^2}} .
$$
Then
$$
 \sqrt{\det G}\,G\succeq I+E+h(E)I-\eta(\delta)I.                    \tag{1}
$$
This is the **least uniform scalar loss for this affine function**. In particular at $\delta=.000298$ the loss is less than $4.442\times10^{-8}$. The result controls a local principal curvature test. The other conditions in a global normal tube test still have to be checked.

## Matched controls

Write $X_i=dX(e_i)$, let $D_{ij}$ be the second derivatives of $X$ in this frame, and put
$$
    N_{ij}=R\,(X_1\times X_2)\cdot D_{ij},\qquad R>0 .
$$
Any choice of connection for the second derivatives gives the same contraction since tangential terms drop out. Suppose we have nonnegative weights $\lambda_k$ summing to one and simultaneous representations
$$
       E=\sum_k\lambda_k E_k,\qquad N=\sum_k\lambda_k N_k .
$$
The common weights are essential here. For instance, the [quartic motions](../notes/R940-paired-and-crossing-material-directions-on-the-seventeen-physical-positions.md) have time degrees at most eight for $E$ and twelve for $N$ in a fixed frame. Both can be represented in the same degree-twelve or higher Bernstein basis on the same time subinterval. A time-independent frame may still depend on the material point. A spatial interval enclosure of each resulting matrix inequality can be used.

It suffices that for all $k$, with both signs,
$$
 \|E_k\|_{\rm op}\le\delta,\qquad
 I+E_k+h(E_k)I\ \pm\ N_k\succ\eta(\delta)I.                         \tag{2}
$$
Indeed $\sqrt{\det G}$ is the length of the cross product. The curvature bound $R|\kappa_j|<1$ for both principal curvatures is exactly $\sqrt{\det G}\,G\pm N\succ0$. Convex combination followed by (1) gives these two inequalities. In (2) the norm hypotheses can instead be replaced by a separate bound $\|E\|_{\rm op}\le\delta$ on the actual forms. Differing upper bounds for the separate $E_k$ need care, because a coefficient-dependent scalar loss in (2) would require a further inequality for its weighted sum.

For a bound $R|\kappa_j|<q$ with $q>0$, replace $N_k$ by $N_k/q$. A simpler scalar sufficient condition without $\eta$ is
$$
          \|N_k\|_{\rm op}+2q\|E_k\|_{\rm op}<q\qquad\text{for all }k.
$$
In fact with $d=\|E\|_{\rm op}$ the left side of (1) dominates $(1-d)^2 I\succeq (1-2d)I$. The scalar comparison keeps the same time index in the norm and the error. An estimate using separate suprema of the two terms can lose this information. Neither test requires a determinant polynomial in time.

## Proof of (1)

The matrices involved commute. Take either eigenvalue $e$ of $E$ and denote the other by $y$. The difference before adding the loss is
$$
    r(e,y)=(1+e)^{3/2}\sqrt{1+y}-1-\tfrac32 e-\tfrac12 y .
$$
It is concave in $y$ on the specified interval, so its minimum for fixed $e$ is achieved at an endpoint. Its derivative in $e$ is
$$
        \tfrac32\big(\sqrt{(1+e)(1+y)}-1\big).
$$
When $y=-\delta$ this is nonpositive throughout. At $e=\delta$ the value is $(1+\delta)(\sqrt{1-\delta^2}-1)=-\eta(\delta)$. When $y=\delta$ the minimum is at $e=-\delta/(1+\delta)$ with value $-\delta^2/(2(1+\delta))\ge-\eta(\delta)$. This proves (1), including equality for $E=\operatorname{diag}(\delta,-\delta)$ in the first coordinate.
