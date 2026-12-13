# A quantitative closure test for meridian orbits of a Killing torus

**Proved.** Consider a $C^2$ embedded torus in $\mathbb R^3$ with a material circle action by isometries. Use the model
$$
  X(s,\theta+2\pi)=X(s,\theta),\qquad X(s+L,\theta)=X(s,\theta+\gamma),
  \qquad g=ds^2+R(s)^2 d\theta^2,\quad R>0 .
$$
Here $s$ is arclength orthogonal to the circles and the shear $\gamma$ is arbitrary. Write
$$
       T=X_s,\qquad E=X_\theta/R,\qquad N=T\times E,\qquad
       dN=\begin{pmatrix} k&m\\m&n\end{pmatrix}
$$
in the frame $T,E$. A bar or angle brackets mean average over one circle with measure $d\theta/(2\pi)$. Put
$$
   \delta^2=\langle m^2+(n-\bar n)^2\rangle,\qquad R_*=\min R.
$$

Suppose the reach is at least $r=D/10$ for the Euclidean diameter $D$, and $\bar n$ does not change sign. Either of the following hypotheses suffices.

* $R_*\le 1.9r$.
* $R_*\le 2.78r$ and the frame $(T,E,N)$ goes around the nontrivial class in $\mathrm{SO}(3)$ along a circle. This includes a meridian bounding a smooth embedded disk transverse to the torus along its boundary.

Then **at some circle**
$$
                         \delta>.22|\bar n| .                              \tag{1}
$$
There is no bound on the Fourier degree of any of the fields. This test concerns an angular motion along the short circles of a thick torus. It rules out a search in which all the cross sections retain nearly uniform angular curvature and small mixed curvature relative to that mean. It leaves open designs with a change of sign of the mean or with large enough fluctuations. The [finite-spectrum obstruction](R940-skew-period-resonance-forces-an-infinite-mean-curvature-spectrum-on-a-nonambient-killing-torus.md) uses a different hypothesis.

## The derivative of the area vector

By reversing $s$ if necessary take $\bar n\ge0$. Define
$$
 \begin{aligned}
 C&=\langle X\rangle,\qquad Y=(X-C)/R,\qquad
 a=\langle Y\times E\rangle,\\
 v&=R\bar n,\qquad w=R\delta,\qquad \mu=\sqrt{\langle m^2\rangle}.
 \end{aligned}
$$
Thus $\pi R^2a$ is the signed area vector of the orbit. Both $C$ and $a$ are periodic in $s$, also for a skew period. The connection gives
$$
 \begin{aligned}
 E_s&=-mN,& T_\theta&=R'E-RmN,\\
 E_\theta&=-R'T-RnN,& N_\theta&=RmT+RnE.
 \end{aligned}                                                            \tag{2}
$$
In particular $\langle E\rangle=\langle mN\rangle=0$. The angular derivative of $N-vY$ has root mean square $w$. Since $Y_\theta=E$, integration by parts and (2) give
$$
    a'=2\langle Y\times E_s\rangle=2\langle mN\times Y\rangle .
$$
By the periodic Wirtinger inequality and subtraction of the mean of $N-vY$,
$$
 \begin{aligned}
  |C'+v a|&=|\langle E\times(N-vY)\rangle|\le w,\\
  v|a'|&=2|\langle mN\times(N-vY)\rangle|\le 2\mu w .
 \end{aligned}                                                             \tag{3}
$$
This is the quadratic gain in the test. A mixed entry can change the direction of the signed area, but its first-order effect is suppressed when $N$ is an affine approximation to the normalized position $Y$ with a scalar linear part.

Assume (1) fails and put $\epsilon=.22$. Thus $w\le\epsilon v$. If $v=0$, then $m=n=0$ on this circle, so $a'=0$. On all circles
$$
                      |a'|\le 2\epsilon^2 v/R .                            \tag{4}
$$
We will obtain two conflicting bounds on the weighted size of $a$.

## Centroid closure

The two-sided curvature bound $|dN|\le1/r$ follows from reach by the tangent balls of radii tending up to $r$. To recall the normal-segment argument, the map from the open distance tube of radius $r$ to the product of the surface and $(-r,r)$ given by the nearest point and signed displacement is continuous and injective. It is open by invariance of domain, and its image is relatively closed by continuity, using $X+zN$ as the inverse on that image. Thus all the normal segments of length less than $r$ are minimizing. The curvature bound follows by the second derivative test for the squared distance to a point of such a segment.

At a minimum of $R$ we have $R'=0$. By (2) and Wirtinger on $E$,
$$
                   1\le R_*^2\langle n^2\rangle\le R_*^2/r^2 .
$$
Consequently $R_*\ge r$, and $v$ cannot vanish at the minimum under our assumed fluctuation bound.

There is a point $p$ such that $|C-p|\le D\sqrt{3/8}$ everywhere. Indeed take the smallest enclosing ball of the surface. Its center belongs to the convex hull of the contact points, since otherwise a small translation toward that hull reduces the radius by compactness. Use at most four contacts with nonnegative barycentric weights summing to one. The squared radius is half the weighted average squared distance of two independent draws from them, hence at most $D^2(1-1/4)/2$. The same ball contains the centroids.

Let $V=\int_0^L v\,ds>0$ and $A^2=V^{-1}\int_0^L v|a|^2\,ds$. By (3), (4) and periodicity,
$$
 \begin{aligned}
    VA^2
      &\le \int_0^L w |a|\,ds-\int_0^L C'\cdot a\,ds\\
      &\le \epsilon VA+\int_0^L(C-p)\cdot a'\,ds\\
      &\le \epsilon VA+2\sqrt{3/8}\,(D/R_*)\epsilon^2 V .
 \end{aligned}
$$
This gives
$$
                   A\le \frac{1+\sqrt{1+80\sqrt{3/8}}}{2}\epsilon<.888 .
                                                                            \tag{5}
$$

## The angular frame fixes a frequency interval

Put $q^2=v^2+(R')^2$. Wirtinger on $E$ gives
$$
              1\le\langle|E_\theta|^2\rangle
                    =q^2+R^2\operatorname{Var}(n)\le(1+\epsilon^2)q^2 ,
$$
so $q>.973$. On each circle take the unit vectors
$$
                P=(-vT+R'N)/q,\qquad F=P\times E .
$$
Here $P$ is a field along the orbit, while $q,v,R'$ are constant on it. Formula (2) gives
$$
 \begin{aligned}
    P_\theta&=\big[R'R(n-\bar n)E+Rm(R'T+vN)\big]/q,\\
    \omega&=F\cdot E_\theta=P\cdot(E\times E_\theta)
               =q+vR(n-\bar n)/q.
 \end{aligned}
$$
In particular $\langle|P_\theta|^2\rangle\le w^2$ and $\langle\omega\rangle=q$.

For the first hypothesis form the complex unit vector $Z=(E-iF)/\sqrt2$ and multiply it by $\exp(i\int_0^\theta(q-\omega)\,du)$ to obtain a periodic $G$. The part of $Z_\theta$ orthogonal to $P$ is $i\omega Z$. Hence $G_\theta-iqG$ is a complex multiple of $P$ with squared length $|P_\theta|^2/2$. Parseval gives an integer-valued distribution with weights $|\widehat G_j|^2$, total mass one, mean $q$ and variance at most $w^2/2$. Since $(j-1)(j-2)\ge0$ at all integers,
$$
                    (q-1)(2-q)\le w^2/2 .                                  \tag{6}
$$

For the second hypothesis, the frame $(E,F,P)$ also has the nontrivial class because the change of frame is constant on each circle. Lift it to unit quaternions $U$ carrying the standard imaginary frame $(i,j,k)$ to $(E,F,P)$ by conjugation. Then $U(\theta+2\pi)=-U(\theta)$. The body angular velocity $2U^{-1}U_\theta$ has component $\omega$ along $k$, with perpendicular squared length $|P_\theta|^2$. Multiply $U$ on the right by $\exp(k\int_0^\theta(q-\omega)\,du/2)$ to obtain an antiperiodic unit quaternion $G$. Right multiplication by $k$ is a complex structure. We have
$$
         2G_\theta\cdot (Gk)=q,\qquad
         |2G_\theta-qGk|^2=|P_\theta|^2 .
$$
Fourier expansion in $\exp(k j\theta/2)$ on the right now gives a distribution on **odd** integers $j$ with mean $q$ and variance at most $w^2$. Therefore
$$
                        (q-1)(3-q)\le w^2 .                                 \tag{7}
$$
For the disk condition in the statement, take a frame tangent to that disk over its full extent and complete it by its normal. Relative to this frame the unit boundary tangent and inward conormal turn once, as follows by pulling back to a parameter disk. A direct way to compare these turns is to orthonormalize the two coordinate derivatives of a disk parametrization by polar decomposition. The remaining positive definite factor can be homotoped to the identity. The inward conormal has a nonzero component along $N$ of constant sign by transversality, so it can be rotated to $N$ or $-N$ through the shorter arcs in the plane perpendicular to the boundary tangent. These frame loops all give the nontrivial class. That class is independent of $s$ by homotopy.

In (6) the difference $(q-1)(2-q)-\epsilon^2 q^2/2$ is positive on $[1.027,1.9]$, by concavity and the endpoint values. In (7) the difference $(q-1)(3-q)-\epsilon^2 q^2$ is positive on $[1.027,2.78]$ for the same reason. At a minimum of $R$, $q=v\le R_*/r$. Under either hypothesis continuity along the meridian thus forces
$$
                     .973<q<1.027,\qquad w<.226                             \tag{8}
$$
on the entire torus.

## Lower bound on the signed area

By Wirtinger on $P$, $p_0=|\bar P|\ge\sqrt{1-w^2}>.974$. Write $\nu=\bar P/p_0$. Since $E\times E_\theta=qP-R(n-\bar n)T$ and $P\cdot T=-v/q$ is constant on the circle,
$$
 \begin{aligned}
  \nu\cdot\langle E\times E_\theta\rangle
    &=q p_0-\frac{R}{p_0}\langle(n-\bar n)(\bar P-P)\cdot T\rangle\\
    &\ge q p_0-w^2/p_0.
 \end{aligned}                                                             \tag{9}
$$
The unit vector $\nu$ is fixed on the circle. Identify its oriented perpendicular plane with the complex plane and let $h_j$ denote the Fourier coefficients of the orthogonal projection of $E$ onto that plane. We have $h_0=0$ and $Y_\theta=E$. Consequently
$$
 \nu\cdot\langle E\times E_\theta\rangle=\sum_{j\ne0}j|h_j|^2,\qquad
 \nu\cdot a=\sum_{j\ne0}\frac{|h_j|^2}{j}.
$$
Use $j-1/j\le(j^2-1)/2$ for all nonzero integers. Adding the nonnegative contribution of the remaining real coordinate to the right hand side gives
$$
 \begin{aligned}
    |a|&\ge \nu\cdot a
       \ge q p_0-\frac{w^2}{p_0}
            -\frac12\big(\langle|E_\theta|^2\rangle-1\big)\\
       &\ge 1-\frac{(q-1)^2}{2}
             -w^2\left(\frac{q}{1+p_0}+\frac1{p_0}+\frac12\right)\\
       &>1-\frac{.027^2}{2}-.226^2\left(\frac{1.027}{1.974}+
                                            \frac1{.974}+\frac12\right)>.895 .
 \end{aligned}
$$
The bound holds at every $s$ and contradicts (5). This proves (1).