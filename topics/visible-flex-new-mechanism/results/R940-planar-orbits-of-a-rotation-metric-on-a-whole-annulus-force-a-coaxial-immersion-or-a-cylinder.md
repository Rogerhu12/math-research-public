# A rotational metric carried by planar orbits with freely turning planes

**Proved.** Let $x$ vary in a connected interval. Suppose $X(x,u)$ is a $C^2$ immersion of
$$
 g=dx^2+f(x)^2du^2,\qquad u\bmod 2\pi,\qquad f>0,\quad f\in C^2,
$$
whose full $u$-orbits are embedded and contained in planes. The planes may depend on $x$. If $f$ is constant the immersion is a straight cylinder over a planar loop. Otherwise all the orbits are coaxial circles, with a constant choice of angular origin in ambient space. In either case the orbit planes are parallel.

In particular a new closed nonambient circle action cannot be obtained by placing even a continuously turning family of planar ovals on a sphere or a torus with this metric. The conclusion also holds on the meridional cover with a shifted angular period. It concerns a single physical immersion. No temporal analyticity, trigonometric parametrization of the ovals or prior cylindrical band is needed.

The [registered cylinder argument](R940-a-noncircular-cylindrical-circle-action-cannot-close-through-regular-planar-orbits-even-when-their-planes-tilt.md) uses a strictly one-signed plane speed near the given cylinder. Here the unresolved case of a sign change along the orbit is essential. The closure equation alone will actually allow a nonround oval there.

## All possible planar sections at a moving plane

Work locally in $x$. The unit plane normal $B$ is $C^2$, by choosing three noncollinear fixed labels. In arclength $s$ on the loop write $T=X_u/f$, choose the outward plane normal $n$ to the loop and put $T_s=-\kappa n$. Then
$$
 X_x=a n+bB,\quad a^2+b^2=1,\qquad a\kappa=f'/f,\qquad
 b=d'-B'\cdot X,\qquad d=B\cdot X.
$$
Indeed $(X_x)_u\cdot T=f'$ by the metric. If $f'=0$ at this $x$, on any arc with nonvanishing $\kappa$ one has $a=0$ and $b=\pm1$. Such an arc exists and is noncollinear, forcing $B'=0$. Thus $b$ is constant and $a=0$ on the entire loop.

Suppose then that $c=|f'|/f>0$. The curvature never vanishes, and the embedded plane loop has strictly positive curvature by the turning theorem. If $B'\ne0$ we have a whole interval on which $\beta=|B'|>0$. Use $e_1=-B'/\beta$ and $e_2$ completing an oriented plane frame. With outward normal angle $\varphi$ we have
$$
 n=(\cos\varphi,\sin\varphi),\quad X_\varphi=\rho(-\sin\varphi,\cos\varphi),
 \quad \rho=\kappa^{-1}=\frac{\sqrt{1-b^2}}c.
$$
In particular $|b|<1$. Differentiating $b$ at fixed $x$ now gives
$$
 \arcsin b=\delta+\lambda\cos\varphi,\qquad
 \lambda=\beta/c>0,\qquad |\delta|+\lambda<\pi/2 .
$$
Closure requires $\int_0^{2\pi}\rho\cos\varphi\,d\varphi=0$. The integral of $\cos\varphi\cos(\lambda\cos\varphi)$ vanishes by symmetry and that of $\cos\varphi\sin(\lambda\cos\varphi)$ is positive. Consequently $\delta=0$ and
$$
 \rho=\cos(\lambda\cos\varphi)/c,\qquad
 a=\epsilon\cos(\lambda\cos\varphi),\qquad
 \epsilon=\operatorname{sign}(f').
$$

## The section cannot move through its neighbors

Use the support function $h=X\cdot n$ in this plane frame and $\omega=e_1'\cdot e_2$. Differentiating at fixed angle gives
$$
 h+h_{\varphi\varphi}=\rho,\qquad
 h_x=a+\omega h_\varphi-d B'\cdot n .
$$
A change of material label only adds a tangential velocity to $X$. The term involving $d$ is a first harmonic. Applying $1+\partial_\varphi^2$ therefore gives
$$
 \rho_x-\omega\rho_\varphi=a+a_{\varphi\varphi}.
$$
The normal-angle chart is $C^1$ by positive curvature, the moving plane frame is $C^1$, and the displayed explicit formulas for $\rho,a$ are $C^1$ in $x$ and smooth in angle. One can commute the derivatives of $h$ distributionally, obtaining this identity pointwise without a third derivative of the immersion.

The odd part forces $\omega=0$. Put $v=\cos\varphi$. After division by $\cos(\lambda v)>0$ the even part becomes
$$
 -c'/c^2-(\lambda'/c)v\tan(\lambda v)
 =\epsilon\left[1-\lambda^2+\lambda^2 v^2+\lambda v\tan(\lambda v)\right].
$$
The functions $1,v^2,v\tan(\lambda v)$ are linearly independent for $\lambda>0$, by the nonzero fourth-order coefficient of the last function. This contradicts the coefficient $\epsilon\lambda^2$. Thus $B'=0$ also wherever $f'\ne0$.

The planes now have a common normal. At $f'\ne0$, the constant $b$ and nonzero continuous $a$ make $\kappa$ constant, so the section is a circle of radius $f$. On the interior of the zero set of $f'$ the sections just translate in direction $B$ as shown above. By continuity, if one section has $f'\ne0$ then every section is circular. In a fixed plane frame write them as $C(x)+f(x)(\cos(\pm u+\gamma(x)),\sin(\pm u+\gamma(x)))$. The identity $X_x\cdot T=0$ kills separately the first and zeroth harmonics, giving $C'\parallel B$ and $\gamma'=0$. This proves the claim.

For an exact closed motion driven by this single intrinsic angular shift, every shift in the nonconstant case is therefore an ambient rotation. Further constructions of that kind need spatial, nonplanar orbits already on each genuinely noncoaxial band.
