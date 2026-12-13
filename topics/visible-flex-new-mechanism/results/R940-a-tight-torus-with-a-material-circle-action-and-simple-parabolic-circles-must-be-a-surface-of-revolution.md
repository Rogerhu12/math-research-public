# A tight torus with a material circle action and simple parabolic circles must be a surface of revolution

**Proved.** Let $X$ be a $C^2$ embedded torus in $\mathbb R^3$ with material coordinates
$$
   X(s,\theta+2\pi)=X(s,\theta),\qquad
   X(s+L,\theta)=X(s,\theta+\gamma),\qquad
              g=ds^2+R(s)^2d\theta^2 .
$$
Assume $R>0$ is $C^3$, with all zeros of $K=-R''/R$ simple. If
$$
                        \int |K|\,dA=8\pi,                                  \tag{1}
$$
then $\gamma=0$ modulo $2\pi$, there is one positive and one negative annulus, and the whole circle action $\theta\mapsto\theta+\tau$ is induced by rotations around a fixed spatial axis. This holds without an assumption on the angular spectrum, shape of the orbits, mirrors, or reach. The same proof allows finitely many isolated sign-changing zeros provided at least one is simple.

For a single positive and a single negative interval per period, (1) is precisely $\max R'-\min R'=2$. Merely specifying the two intervals does not imply this equality. The general necessary bound is $\int |K|\,dA\ge8\pi$. Consequently, under the simple-zero hypotheses a search for large marked motion by a material circle action on a torus must use the strict inequality. The [finite-spectrum test](R940-skew-period-resonance-forces-an-infinite-mean-curvature-spectrum-on-a-nonambient-killing-torus.md) gives a different restriction.

The argument includes a local uniqueness result. Rotational data up to a simple parabolic circle with vanishing angular and mixed rates and positive meridian rate determine the entire neighboring negative annulus when $R'$ increases from $-1$ to $1$. We use a scalar potential on each side, taking it as a coordinate on the negative side. The angular energy there includes its mean, and only an integrable loss occurs at the parabolic circle.

## Support and the parabolic circles

Take the exterior unit normal $N$, the frame $T=X_s$, $E=X_\theta/R$, and the matrix of $dN$
$$
                    \begin{pmatrix} k&m\\m&n\end{pmatrix}
$$
in this frame. Write $w=R'/R$. The fields are continuous. Besides $kn-m^2=K$ the Codazzi equations are
$$
       \partial_s(Rn)-\partial_\theta m=R'k,\qquad
                \partial_s(R^2m)=\partial_\theta(Rk).                       \tag{2}
$$
These equations hold distributionally for $C^2$ immersions. For example one can smooth the immersion locally in the coordinates, use the ordinary Gauss and Codazzi equations and integrate derivatives against tests. The smoothed Christoffel symbols and second forms converge uniformly and the first derivatives of the Christoffel symbols converge distributionally. Thus the intrinsic curvature in the continuous Gauss equation agrees with $-R''/R$.

At a maximum of a linear function with gradient a unit vector $\nu$, the exterior normal is $\nu$ and $dN$ is positive semidefinite. The union of the normal images of the finitely many zero-curvature circles has zero spherical area. Thus almost every direction occurs at least once on $K>0$. The area formula gives
$$
          4\pi\le\int_{K>0}K\,dA=\tfrac12\int |K|\,dA ,
$$
since the signed total is $-2\pi\int_0^L R''\,ds=0$. Under (1) there is exactly one positive-curvature preimage for almost every direction, and it is a support point. The normal map is locally invertible on $K>0$, so every point there is a limit of support points, hence itself a support point. This also holds on each parabolic circle by continuity.

At a point of such a circle we have $n=m=0$. In fact suppose $n>0$. Use horizontal coordinates $(x,y)$ in the tangent plane with $x$ along $E$, and write the surface near the origin as a graph of height $z=f(x,y)$ along the outward normal. We have $f\le0$, $f(0)=0$, $df(0)=0$, $f_{xx}<0$ locally. The parabolic circle projects to a curve tangent to the $x$ direction. Solve $f_x(a(y),y)=0$ with $a(0)=0$, so $a(y)=O(|y|)$. On the side of negative curvature, for all sufficiently small nonzero $y$ on that side this curve is in $K<0$ by transversality. Hence $h(y)=f(a(y),y)$ satisfies
$$
               h''=\frac{\det D^2f}{f_{xx}}>0 .
$$
Since $h(0)=h'(0)=0$, this contradicts the support inequality. Therefore $n=0$, and the Gauss equation gives $m=0$.

Along any parabolic circle the frame now satisfies
$$
      N_\theta=0,\qquad T_\theta=R'E,\qquad E_\theta=-R'T .
$$
Since $X_\theta=R E$ the circle would fail to close for $R'=0$. Otherwise it is a planar circle traversed through angle $2\pi |R'|$. Closure and injectivity give $|R'|=1$. On any positive interval $R'$ decreases strictly, so it goes from $1$ to $-1$, using up $4\pi$ of the integral of positive curvature. This proves the assertion on the number of intervals.

## A potential and angular uniqueness on the positive annulus

On a closed annular strip extending from a parabolic circle, (2) gives a $C^1$ potential
$$
                      \Phi_s=Rk,\qquad \Phi_\theta=R^2m .                    \tag{3}
$$
Indeed the angular integral of $R^2m$ is constant by (2) and vanishes at the initial circle. One may construct the potential by integrating the continuous closed form along coordinate segments, using (2) on rectangles by approximation. The potential is constant on each parabolic circle.

On the positive annulus $k>0$. With $a=\Phi_s$, $b=\Phi_\theta$, we have
$$
    R n=F(s,a,b)=\frac{R^2K+b^2/R^2}{a},\qquad
           \partial_s F-\partial_\theta(\Phi_\theta/R^2)=w\Phi_s .         \tag{4}
$$
For a fixed $\tau$, put $z=\Phi(s,\theta+\tau)-\Phi(s,\theta)$. It vanishes on both boundary circles. By subtraction it solves
$$
                \operatorname{div}(A\nabla z)=-w z_s
$$
where $A$ is the average along the segment of the two gradient arguments of
$$
              \begin{pmatrix} -F_a&-F_b\\0&R^{-2}\end{pmatrix}.
$$
The symmetric part before averaging has positive upper left entry and determinant $K/a^2$. Thus on any compact inner strip the equation is uniformly elliptic with continuous coefficients.

Here is the weak maximum argument to avoid requiring derivatives of $k,m$. If $\max z=M>0$, use $v=(z-t)_+$ with $M/2<t<M$ as test. These tests have support in a fixed compact inner strip. Ellipticity and the vanishing of $\nabla z$ at a maximum give
$$
   c\|\nabla v\|_2^2
         \le C |\{t<z<M\}|^{1/4}\|v\|_4\|\nabla v\|_2 .
$$
All norms use the flat coordinate measure. By the two-dimensional Sobolev and Poincaré inequalities, $\|v\|_4\le C'\|\nabla v\|_2$ on this fixed cylinder with zero end traces. Taking $t$ close enough to $M$ is impossible. Similarly $z$ has no negative minimum. It follows that $\Phi$ is independent of $\theta$, so $m=0$, and $k,n$ are radial throughout the positive annulus.

From (2) we obtain $(Rn)^2+(R')^2=1$ there by differentiating and using either endpoint. Thus
$$
          n=\sqrt{1-(R')^2}/R,\qquad k=K/n .                                 \tag{5}
$$

## Entering the negative annulus with a new independent variable

Choose a simple zero on the boundary of the negative annulus. Reverse $s$ if necessary and put this circle at $s=0$, with $K<0$ for $0<s<l$ and $R'(0)=-1$. Here $R'$ increases strictly to $1$. Set $\kappa=-K'(0)>0$. We have
$$
           1-(R')^2=R(0)\kappa s^2+o(s^2).
$$
By (5) the actual meridian rate on the initial circle is the constant $k_*=\sqrt{R(0)\kappa}>0$. The radial comparison on $0<s<l$ is
$$
          n_0=-\sqrt{1-(R')^2}/R,\qquad k_0=K/n_0,\qquad m_0=0 .            \tag{6}
$$
These fields satisfy (2) and extend continuously at zero with $k_0(0)=k_*$. In particular both actual and comparison meridian rates are positive near zero.

On this strip set $\Phi(0,\theta)=0$. Use $h=\Phi(s,\theta)$ as the independent variable instead of $s$. The inverse $s=S(h,\theta)$ is $C^1$ on a common interval from zero and
$$
             S_h=\frac1{Rk},\qquad S_\theta=-\frac{Rm}{k}.
$$
The comparison inverse $S_0(h)$ uses $\Phi_0(s)=\int_0^s R k_0\,ds$. In the first equation of (2) the two transformed fluxes and the transformed source are
$$
 \begin{aligned}
        R n+m S_\theta&=R K/k=R^2 K S_h,\\
                 -m S_h&=S_\theta/R^2,\qquad
                  R'k S_h=w .
 \end{aligned}
$$
For example insert a test $\psi(\Phi(s,\theta),\theta)$ and change variables using $ds\,d\theta=S_h\,dh\,d\theta$. This gives the distributional equation
$$
         \partial_h(R^2 K S_h)+\partial_\theta(S_\theta/R^2)=w(S),
$$
with the radial functions on the left evaluated at $S$.

Define the increasing function $A(s)$, and scalar functions $G,W$ on its range, by
$$
       A(s)=\int_0^s -R^2K\,ds,\qquad
          G(A(s))=\int_0^s R^{-2}\,ds,\qquad W(A(s))=w(s).
$$
Writing $x=A(S)$ and $x_0=A(S_0)$ we obtain for either field
$$
                   x_{hh}=\partial_{\theta\theta}G(x)-W(x).                \tag{7}
$$
Both $x$ and $x_h$ vanish at $h=0$. The issue of uniqueness here is that the derivative of $G$ is unbounded at zero.

## The relative energy

Let $u=x-x_0$, $p=G(x)-G(x_0)$, $b=W(x)-W(x_0)$. On the angle circle put $J=(1-\partial_{\theta\theta})^{-1}$, acting on **all** modes. Write
$$
 \mathcal E(h)=\frac12\langle u_h,Ju_h\rangle+
          \int_0^{2\pi}\int_{x_0}^{x}\big(G(v)-G(x_0)\big)\,dv\,d\theta .
$$
It is nonnegative since $G$ increases, and continuous down to zero with $\mathcal E(0)=0$. On open intervals of $h>0$ in this coordinate strip,
$$
 \mathcal E'=\langle p-b,J u_h\rangle+
      x_0'\int_0^{2\pi}\big(p-G'(x_0)u\big)\,d\theta .                      \tag{8}
$$
Indeed $J\partial_{\theta\theta}=J-1$, so the $-\langle p,u_h\rangle$ from the first term cancels the corresponding derivative of the second. This calculation holds at the stated regularity. One can first project (7) onto finitely many angular Fourier modes in the quadratic term. The projected coefficients are twice differentiable in $h$ from (7). Pass to the limit in the integrated identity on compact inner intervals by $L^2$ convergence and boundedness of all the functions in the pairings. The potential term uses only ordinary first derivatives.

For small $s>0$,
$$
       G'(A(s))=\frac1{-R^4 K},\qquad
       W'(A(s))=\frac{w'(s)}{-R^2K}.
$$
The first function decreases there since $(-R^4K)'(0)>0$. Thus $G$ is concave there and the last term of (8) is nonpositive since $x_0'>0$. The comparability of $S,S_0$ to $h$, uniformly in angle, gives on the full interval between $x$ and $x_0$
$$
            c/h\le G'\le C/h,\qquad |W'|\le C/h .
$$
It follows that
$$
 \|u\|_2^2\le C h\,\mathcal E,\quad
 \|p-b\|_2\le C h^{-1/2}\sqrt{\mathcal E},\quad
 \|Ju_h\|_2\le \sqrt{2\mathcal E}.
$$
The factor $h^{-1/2}$ is integrable. Applying the differential inequality from (8), starting at positive $h$ and then letting that starting point decrease to zero, gives $\mathcal E=0$ throughout a small strip. Consequently $S=S_0$, and (3) and Gauss give exactly (6).

The equality continues through the whole negative annulus. At any putative first stopping circle $s_1<l$ in its interior we still have $k=k_0(s_1)>0$ by continuity. In common $h$ coordinates near it, $G'$ is positive, bounded and locally Lipschitz, and $W'$ is bounded. Thus the second term of (8) is bounded above by $C\|u\|_2^2$, and $\mathcal E'\le C\mathcal E$ suffices. This extends equality beyond that circle. No hypothesis on the sign of the unknown $k$ far from the initial circle has been made.

## The resulting motion

We now have $m=0$ everywhere and $k,n$ independent of $\theta$. The identity $(Rn)^2+(R')^2=1$ holds everywhere. For a direct description, $E_s=-mN=0$ and $E_\theta=-R'T-RnN$. On the initial parabolic circle $E$ is a once-traversed unit circle of tangent directions in a fixed plane. It is therefore the same circle as a function of angle at every $s$. Write $E=e'(\theta)$ with $e$ a centered unit circle in that plane. Integration gives
$$
                           X(s,\theta)=C(s)+R(s)e(\theta).
$$
The condition $X_s\cdot E=0$ puts $C'(s)$ perpendicular to that plane, so $C$ lies on a fixed line. The skew period requires $E(\theta+\gamma)=E(\theta)$, hence $\gamma=0$ modulo $2\pi$. Angular shifts are precisely spatial rotations about the line. In this class the optimal registered discrepancy for the angular motion is zero.
