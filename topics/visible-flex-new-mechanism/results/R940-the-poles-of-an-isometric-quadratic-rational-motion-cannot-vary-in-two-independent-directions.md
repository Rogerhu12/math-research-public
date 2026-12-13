# The poles of an isometric quadratic rational motion cannot vary in two independent directions

**Proved.** Locally on a material surface put
$$
 F_t=C+\sin\alpha\, A-\cos\alpha\, B,\qquad
           \tan(\alpha/2)=(t-a)/b,\qquad b>0.                            \tag{1}
$$
The three maps to Euclidean three-space and the two scalar functions are $C^2$. Thus (1) accommodates arbitrary real quadratic numerators with a real monic quadratic denominator having distinct nonreal roots $a\pm ib$. Suppose $F_t$ is immersive with metric independent of time on some open time interval. Then at every moving point ($|A|+|B|>0$),
$$
                              da\wedge db=0 .
$$
This is a local restriction, with no compactness or embeddedness assumption.

## Angular equations

Suppose to the contrary that $V=-db/b$ and $U=-da/b$ are independent on a moving patch. Set $\Xi=V\wedge U$. We have $dV=0$, $dU=\Xi$, and $G=V^2+U^2$ has curvature $-1$ by the half-plane formula. Use $s=\sin\alpha$, $c=\cos\alpha$. At fixed $t$,
$$
                           d\alpha=U+cU+sV .
$$
At any material point all time identities hold as trigonometric polynomials. As in the [unshifted calculation](./R940-exact-variable-speed-rational-motions-are-ruled-at-every-moving-regular-level.md), the fourth harmonic comes solely from $(cU+sV)^2|cA+sB|^2$. In particular $|A|=|B|=l>0$ and $A\cdot B=0$. Put $E_1=A/l$, $E_2=B/l$, $n=E_1\times E_2$, and write
$$
 dE_1=\omega E_2+p n,\qquad dE_2=-\omega E_1+q n,\qquad
 dC=M E_1+N E_2+P n,\qquad W=\omega+U .
$$
Then
$$
 dF=dC+(sE_1-cE_2)dl+l(cE_1+sE_2)(W+cU+sV)+l(sp-cq)n .
$$
In the following angular identities products of forms are symmetric. The first harmonics give
$$
 M\,dl+l(N+lV)W+lPp=0,\qquad -N\,dl+l(M+lU)W-lPq=0 .                  \tag{2}
$$
The second harmonics combine into one complex quadratic identity,
$$
          (p-iq)^2+(V+iU)^2+2(N+iM)(V+iU)/l=0.                         \tag{3}
$$
Here the real and imaginary parts are the $s^2-c^2$ and $sc$ tests with their respective normalizations. As the linear factor $V+iU$ divides the square, for some real coefficients $u,v$ we have
$$
 \begin{aligned}
 p&=uV+vU,\qquad q=vV-uU,\\
 M&=l(mV+jU),\qquad N=l(jV-mU),\qquad
             m=uv,\quad j=(v^2-u^2-1)/2 .
 \end{aligned}                                                        \tag{4}
$$
Equation (2) is now $V D_1+U D_2=0$, $-V D_2+U D_1=0$ with
$$
 D_1=m\,dl+l(j+1)W+uP,\qquad D_2=j\,dl-lmW+vP .
$$
Consequently $D_1=D_2=0$, by evaluating on every real vector. If $r=\sqrt{u^2+v^2}$ vanished on an open set, these equations would imply $W=0$ there, inconsistent with $dW=-p\wedge q+dU=\Xi$. Work on a patch with $r>0$.

## A frame determined by the pole coordinates

Write $e=(uE_1+vE_2)/r$, $f=n\times e$,
$A=x e+y f$, $B=-y e+x f$. Then $x=l u/r$, $y=-l v/r$. Put
$$
 H=\log r,\quad \lambda=(r^2+1)/2,\quad\gamma=(r^2-1)/2,\quad
 de=w f+rV n,\quad df=-w e-r U n,\quad T=w+U .
$$
In particular $dn=-rV e+r U f$. Since $n$ is a conformal local diffeomorphism in the half-plane metric, $n$ is smooth in the coordinates $a,b$. Indeed in stereographic coordinates the equations for $dn$ give the ordinary Cauchy–Riemann equations up to orientation. The frame $e,f$ and $r$ are smooth as well, from $dn$.

Writing $dH=H_1 V+H_2 U$, the exterior frame equations yield
$$
 T=H_2 V-H_1 U,\qquad dT=2\lambda\Xi .
$$
For example the two normal equations are $dr\wedge V+r w\wedge U=0$ and $r w\wedge V-d(rU)=0$. Combining $D_1=D_2=0$ with (4) now gives
$$
 \begin{aligned}
 dx&=y T,\qquad D=dy+xT,\qquad P=(\gamma/r)D,\\
 dC&=(-\gamma y V-\lambda x U)e+(-\lambda x V+\gamma y U)f+P n.          \tag{5}
 \end{aligned}
$$
For the first line one can combine $D_1$ and $-D_2$ with weights $(v,u)$ and $(u,-v)$, respectively. This gives $u\,dl+vlW=0$ and $P=(\gamma/r)(-v\,dl+ulW)/r$, where the two in-plane covariant components of $dA+U B$ are $dx-yT$ and $dy+xT$.

From $d^2x=0$ and $d^2 C=0$ projected on $n$ we obtain
$$
                 D\wedge T=-2\lambda y\Xi,\qquad
                 dH\wedge D=2\lambda x\Xi.                             \tag{6}
$$
Indeed $dD=2\lambda x\Xi$, while $0=dP-2r\lambda x\Xi$ and $d(\gamma/r)=(\lambda/r)dH$. This also verifies the factors in (6).

## Elimination down to one scalar function

Let $S=|dH|_G^2$. It cannot vanish, by (6), since $T$ would also vanish and $x=y=0$. The forms $dH,T$ are a coframe. Equations (5) and (6) give a smooth linear first-order system for $x,y$, so they too are smooth here. We can take $y\ne0$ on a smaller patch, since if $y=0$ identically, $D=xT$ and $-S x=2\lambda x$ by (6). We now have coordinates $H,x$ and
$$
 G=S^{-1}(dH^2+Y^{-1}dx^2),\quad Y=y^2,\qquad
 D=\frac{2\lambda}{S}(y\,dH-x T).
$$
Set $z=x^2+Y>0$, $R=r^2=\exp(2H)$. Since $T=dx/y$, we get
$$
                   z_H=\frac{4\lambda Y}{S},\qquad
                   z_x=-\frac{4\lambda x}{S}.
$$
In particular $R Y$ is locally a smooth function $k(z)$ alone, as follows by wedging its differential with $dz$ and using $z_H>0$. Differentiating at fixed $x$ gives
$$
 S=J q,\quad J=(1+R)/R,\quad q=k'(z)-R>0,\quad
 z_H=2k/q,\qquad z_x=-2x R/q .                                         \tag{7}
$$
The variables $R,z$ are independent on any subpatch with $x\ne0$, which we may choose since $dx=y T$.

## Curvature forces an affine function and then the wrong sign

Write $p_0=Y^{-1/2}$, $G_0=dH^2+p_0^2 dx^2$. The curvature formula in these coordinates is
$$
 -1=K_G=-S\frac{(p_0)_{HH}}{p_0}+\tfrac12\Delta_0 S
                         -\frac{|dS|_0^2}{2S},                         \tag{8}
$$
where the subscript zero denotes $G_0$ and the Laplacian has positive second derivative sign. For fixed $z$, the right side is a rational function of $R$. Indeed (7) gives the derivatives of $z$, and in differentiating we use $R_H=2R$, $R_x=0$, $Y=z-x^2$. Only logarithmic derivatives or ratios of derivatives of $p_0$ occur, and $x$ occurs to even powers, with $x^2=z-k/R$. Thus (8) is a rational identity at fixed $z$ on an interval, also valid as a formal Laurent identity at $R=k'(z)>0$. We need no real point of the original immersion there.

Here are the highest pole terms. Put $(W_H,W_x)=(2k,-2xR)$ so $z_i=W_i/q$ for $i=H,x$. At fixed $z$ the terms potentially of order three in (8) follow from
$$
 S_i=J k''W_i/q+O(1),\qquad
 S_{ij}=-J(k'')^2 W_i W_j/q^3+O(q^{-2}).
$$
The logarithmic first derivatives of $p_0$ are $O(q^{-1})$ and $(p_0)_{HH}/p_0=O(q^{-3})$ since $Y=k/R$ stays nonzero there. Thus the first term of (8) and the first-order terms of $\Delta_0 S$ have order at most two. The coefficient of $q^{-3}$ in (8) comes from the pure second derivatives and the gradient square with equal contributions. It is
$$
           -J(k'')^2(W_H^2+Y W_x^2)=-4J(k'')^2 k R z
                      \quad\text{at } R=k'(z).
$$
All the factors apart from $k''$ are strictly positive in magnitude. Therefore $k''=0$ throughout the interval of $z$.

Write $k=P_0 z+Q_0$ with $P_0>R>0$. Then $Y=(P_0 x^2+Q_0)/(R-P_0)$, so $P_0 x^2+Q_0<0$. With $d\theta=dx/\sqrt{-P_0 x^2-Q_0}$ the metric becomes
$$
 G=\frac{dR^2}{4R(1+R)(P_0-R)}+\frac{R}{1+R}\,d\theta^2 .
$$
If $\tau$ is increasing radial arclength and $B_0=\sqrt{R/(1+R)}$, we have $(B_0)_\tau=\sqrt{P_0-R}/(1+R)$. Hence
$$
                  K_G=-(B_0)_{\tau\tau}/B_0
                          =1+2(P_0-R)/(1+R)>0.
$$
This contradicts (8) and proves the rank restriction.
