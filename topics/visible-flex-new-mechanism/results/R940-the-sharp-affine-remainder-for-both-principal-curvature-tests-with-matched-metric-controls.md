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
Indeed $\sqrt{\det G}$ is the length of the cross product. The curvature bound $R|\kappa_j|<1$ for both principal curvatures is exactly $\sqrt{\det G}\,G\pm N\succ0$. Convex combination followed by (1) gives these two inequalities. In (2) the norm hypotheses can instead be replaced by a separate bound $\|E\|_{\rm op}\le\delta$ on the actual forms. Coefficient-dependent losses are also possible, as shown below.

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

## Local losses and nearly isotropic coefficients

One may replace the single loss in (2) by the separate $\eta(d_k)$, where $\|E_k\|_{\rm op}\le d_k<1$. Indeed $\eta$ is increasing and convex, with
$$
       \eta''(d)=\frac{2d}{\sqrt{1-d^2}}+\frac{1+d}{(1-d^2)^{3/2}} .
$$
The norm of the combined error is at most $\sum\lambda_k d_k$, so the loss on the combined form is at most $\sum\lambda_k\eta(d_k)$.

There is another version which costs zero for pure scalar strain. Write
$$
    q(E)=\|E-h(E) I\|_{\rm op},\qquad
    \zeta(d,q)=\frac{3q^2}{4(1-d)} .
$$
In (2) one may use $\zeta(d_k,q(E_k))$ at each coefficient instead. This constitutes a second complete test. In particular one may choose the better of the two complete tests on a subinterval.

To prove the claim put $q=q(E)$, $d=\|E\|_{\rm op}=|h|+q<1$. At the eigenvalue $h\pm q$ the remainder in (1) before adding the loss is
$$
 h^2\pm hq-q^2\frac{1\pm \xi}{1+\sqrt{1-\xi^2}},\qquad \xi=\frac{q}{1+h}.
$$
The first two terms together are at least $-q^2/4$. Also $0\le\xi\le d$, because $q\le d-|h|$. The scalar loss divided by $q^2$ for $q>0$ is thus at most
$$
  \frac14+\frac{1+d}{1+\sqrt{1-d^2}}\le \frac{3}{4(1-d)} .
$$
For the last inequality multiply by $1-d$ and use $x^2/(1+x)\le 1/2$ for $0\le x\le1$. At $q=0$ the remainder is $h^2$. The coefficient $3/4$ cannot be reduced uniformly in this version, by taking $q\downarrow0$ and $h=-q/2$ at the plus eigenvalue. Finally $\zeta$ is increasing in both variables on this domain and convex by the quadratic-over-linear inequality. Both $q$ and $d$ are convex in $E$, so the same weighted argument applies.
