# The total normal rate on each meridian locks a whole spatial pipe and prices the bent capsule

**Proved.** On the circular side of a constant radius tube, an exact isometric immersion with squared angular normal speed of mean at most one on each meridian is a single rigid motion. This requires neither a fixed base section nor any assumed extrinsic planarity of the new meridians. There is a quantitative version using only these mean bounds. For the [bent capsule](R940-a-constant-length-spine-gives-a-full-clock-thick-sphere-with-a-true-inner-geodesic-and-two-rigid-sleeves.md), keeping the initial **reference** pipe metric and sending the two terminal meridian centers to the final ones would require the squared mean bound on some rings to exceed $1.00027$.

This explains an obstruction to retaining a complete round tube to solve the remaining disk. The real geodesic strip and the subsequent modifications in the cited construction already change the reference metric. The estimate below does not exclude them. Compare the [single ring estimate relative to its own base frame](R940-nearly-minimal-closed-meridian-geodesics-bound-the-world-motion-of-an-entire-torus-relative-to-its-moving-spine-frames.md) and [the forced system along a planar spine](R940-the-averaged-meridian-tangent-and-both-first-harmonics-obey-a-coupled-rolling-curvature-budget-through-a-nonaxisymmetric-pipe.md). Here we propagate a spatial frame determined by the first two harmonics, without using a bound on the longitudinal normal curvature.

## 1. The estimate

Use the material metric
$$
             h^2 ds^2+b^2 d\theta^2,\qquad
          0<h\le H,\quad \langle h\rangle=1,\qquad b>0
$$
on a cylinder of length $L$. Brackets denote the normalized angular integral over $2\pi$. Put
$$
          k=\frac2b\langle h(\cos\theta,\sin\theta)^t\rangle,\quad
          |k|\le K .
$$
Use a reference frame $(F_0,n_0)$ with two orthonormal columns in $F_0$, solving
$$
          F_0'=n_0 k^t,\qquad n_0'=-F_0 k,\qquad c_0'=n_0.                \tag{1}
$$
A unit speed space spine has precisely this description in a parallel normal frame. For its radius $b$ tube with positive longitudinal coefficient one has $h=1+b k^t(\cos\theta,\sin\theta)^t$.

Let $X$ be an exact isometric immersion, $N$ its unit normal. One can use $C^2$ immersions or allow piecewise $C^{1,1}$ in these coordinates across a finite number of stations, with positions, $X_\theta$ and the unit longitudinal tangent $X_s/h$ continuous across them. Suppose almost everywhere in $s$ that
$$
      \langle|N_\theta|^2\rangle\le1+\epsilon,\qquad 0\le\epsilon\le .04 .
$$
Write $c=\langle X\rangle$ and define
$$
 \begin{aligned}
 t&=\sqrt{3\epsilon/2},\qquad
 \rho^2=2\left(1-\sqrt{1-\epsilon-2\epsilon/(1-t)^2}\right),\\
 G^2&=\frac{2H^2\rho^2}{b^2}+
    \left(\frac{(2t+t^2)K+H\rho^2/b}{1-t}\right)^2.
 \end{aligned}
$$
Then
$$
  \left||c(L)-c(0)|-|c_0(L)-c_0(0)|\right|
                \le L(t+H\rho)+L^2G/4 .                                  \tag{2}
$$
If $\epsilon=0$, $X$ agrees with $c_0+b F_0(\cos\theta,\sin\theta)^t$ under one ambient isometry. In this case the equation also forces $h$ to contain only the indicated constant and first angular harmonics.

## 2. Proof

Write $U=X_\theta/b$ and $B=X_s/h$. Since the angular lines are geodesics and the tangents are orthogonal,
$$
       U_\theta=aN,\qquad B_\theta=mN,\qquad
       |N_\theta|^2=a^2+m^2 .
$$
Indeed $\langle U\rangle=0$, and differentiating $X_\theta\cdot X_\theta=b^2$ in $s$ gives $B\cdot X_{\theta\theta}=0$. These identities hold in the stated regularity by almost everywhere differentiation and Fubini. Let
$$
      F=\frac2b\langle X(\cos\theta,\sin\theta)\rangle .
$$
Its columns are the first harmonic coefficients of $X/b$. The first harmonic of $U$ is $U_1=F(-\sin\theta,\cos\theta)^t$. By Parseval and $|U|=1$,
$$
    \sum_{|j|\ge2}(j^2-1)|U_j^{\rm Fourier}|^2
              +\langle |B_\theta|^2\rangle\le\epsilon .
$$
Cauchy-Schwarz and $\sum_{|j|\ge2}1/(j^2-1)=3/2$ give $\|U-U_1\|_\infty\le t$. Both singular values of $F$ are therefore in $[1-t,1+t]$.

Let $p=\langle B\rangle$. The circle Poincaré inequality gives $\langle|B-p|^2\rangle\le\epsilon$ and $|p|^2\ge1-\epsilon$. Since $U\cdot B=0$,
$$
     |F^t p|^2/2=\langle (p\cdot U_1)^2\rangle
                \le\langle(p\cdot U)^2\rangle\le\epsilon .
$$
Thus the component of $p$ in the plane of $F$ has norm at most $\sqrt{2\epsilon}/(1-t)$. Choose $n$ perpendicular to $F$ by $p\cdot n>0$. The estimate shows this is a continuous choice, also through station breaks, with
$$
          \langle |B-n|^2\rangle\le \rho^2 .
$$
The bounds on $F,p$ pass by continuity from almost every station. The choice of $n$ is Lipschitz since the two columns of $F$ stay uniformly independent.

Write $F'=nk^t+D$. By Bessel's inequality,
$$
     \|D\|_{\rm F}\le \sqrt2\,H\rho/b,\qquad
     |D^t n|\le H\rho^2/b .
$$
Here the second estimate uses $n\cdot(B-n)=-|B-n|^2/2$. Differentiating $F^t n=0$ and using $n'\perp n$ gives
$$
       |n'+Fk|\le\frac{(2t+t^2)K+H\rho^2/b}{1-t}
$$
since $F^t(n'+Fk)=(F^tF-I)k-D^t n$. Thus $(F,n)$ satisfies (1) up to a matrix error of Frobenius norm at most $G$.

At $s=L/2$ choose one orthogonal transformation $Q$ matching the reference frame to the orthonormal polar factor of $(F,n)$. This costs at most $t$ in operator norm. The homogeneous frame equation has skew generator, so for the same $Q$ at all stations
$$
    \|(F,n)-Q(F_0,n_0)\|_{\rm op}\le t+G|s-L/2|.
$$
Also $|c'-n|=|\langle h(B-n)\rangle|\le H\rho$. Integration proves (2). At zero error $U=U_1$ and the frame and center are the reference ones up to a single orthogonal transformation and translation. Integrating $X_\theta$ proves the claim about $X$, and comparing the longitudinal speed in the $n$ direction proves the claim about $h$.

## 3. Consequences for round bodies

Two full circular tubes of radius $b$ about $C^2$ spines with curvature strictly below $1/(2b)$ have absolute principal curvatures at most $1/b$. The same holds for terminal hemispheres attached at straight ends. These bounds follow directly by differentiation in the parallel frame above. Hence for an exact isometry to such a target, $\epsilon=0$ on the given source tube side even if the isometry initially specifies no corresponding target stations. On a closed spine one can cut a single station to use the calculation. Neither the cut nor parallel-frame holonomy affects the conclusion.

For capped pipes the source side therefore has rigid image, and the same argument applies to the inverse on the target side. An open part of a side cannot be sent into a hemispherical interior since there the two absolute principal curvatures are $1/b$, while only one is $1/b$ on the side. Thus the closed sides correspond and the attached hemispheres are determined as well. Their maps agree with the same rigid motion by distances within a round hemisphere to its marked equator. This also works for piecewise smooth spines with continuous tangent and the stated bound on every piece, using the indicated chart regularity for the map and its inverse. For example, a material map of class $C^{1,1}$ in regular surface graph charts has this regularity in the parallel coordinates for piecewise smooth spines smooth up to each break.

For the reference spine in the bent capsule take $b=1.005$, $L<15.34$, $H=1.5$, $K=.5$. At the two terminal circle stations the center distance is $2\sqrt{2.4^2+7.305^2\sin^2 q}$. Its increase from $.08$ to $.63$ exceeds $4.915$. At $\epsilon=.00027$ the right side of (2) is below $4.783$ by direct substitution. This proves the stated obstruction even for a new realization of that side of arbitrary shape, if it retains the initial exact metric and the indicated mean normal bounds. The full closed tube condition at one tenth of the initial diameter alone does not give this particular small mean bound.
