# Half a unit of embedded positive meridian with the prescribed thickness flow

Place the registered nonrotational positive disk at pole $H_p e_z$, $H_p=1.41$, with outward normal $N(0)=e_z$. Write $a$ for physical arclength from the pole, $u$ for polar angle, $Z=X\cdot e_z$, and $A=\operatorname{diag}(1,1,.23)$. Use the pole IVP and physical scale of *A quarter unit of positive meridian beyond the returned nonrotational disk*. Its $W,c$ are the two dyadics in the registered polar field of run 47141500731, SHA-256 3502963f9a78950ff8b9d167bb15ef02ad7dc8a57cf448179af48d45bc9d5a05. The bounds $.1941<W<.1942$, $.5865<c<.5866$, $.36999<P<.37001$ suffice.

**Proposition.** The exact registered disk on $0\le a\le 1/2$ is embedded. Its horizontal projection is a diffeomorphism onto a convex disk. Its two positive principal curvatures are less than $3.172$, its entire origin radius is less than $1.497$, and, for every signed distance $|s|\le .306$,
$$
 N\cdot A(X+sN)\ \ge\
 .0005+.0178\,N_z+.23562\,N_z^2> .0005 .
$$
The same estimates hold after upper-to-lower reflection, with $N_z$ in the displayed lower bound replaced by the normal component toward the reflected pole. The registered original rim satisfies $a_b<.377$, so the conclusion includes more than $.123$ of meridian beyond that entire rim.

## The normal speed at a fixed material angle

Put $H=c/P<1.586$, $d=e^{-w(q)}$ and $y=\cos 2u$. In the conformal radius $q$, the regular radial solution satisfies
$$
 a_q=e^{w/2}/(2H),\qquad
 W-\tfrac14q^2\sinh W\le w(q)\le W .
$$
The cited pole-series result establishes positivity through $q=1.90$ and existence beyond $a=.5$. On the present disk $q\le2Ha<1.586$, so $w>.1941-.1955(1.586)^2/4>.071$. Consequently $.823\le d\le .934$. For the lower exponential bound one can use $1-x+x^2/2-x^3/6$ at $x=.1942$. For the upper bound use $e^{.071}\ge1+.071$.

The physical meridian has acceleration $X_{aa}=-nN$ with $n=H(1-dy)$. The mixed entry of the shape has square $H^2d^2(1-y^2)$, hence
$$
 |N_a|^2=H^2(1-2dy+d^2).
$$
Fix a meridian angle and set $k=\max_{[0,1/2]}|N_a|$ on this meridian. With $\beta=.3065$ one has $n(a)\ge\beta k^2$ for every $a$ on it. Indeed the minimum of $1-d_1y$ over $d_1\in[.823,.934]$ is affine on each of $[-1,0]$ and $[0,1]$. Comparing with $\beta H(1-2d_2y+d_2^2)$, for any independently chosen $d_2$ in the same interval, only the three endpoints need checking. Sufficient rational inequalities at $-1,0,1$ are
$$
 1.823>.3065(1.586)(1.934)^2,\qquad
 1>.3065(1.586)(1+.934^2),\qquad
 .066>.3065(1.586)(1-.823)^2 .
$$
Also $k\le H(1+.934)<3.068$ and $ka\le1.534<\pi/2$. Thus $N_z(a)\ge\cos(ka)>0$, and $Z''=-nN_z\le0$, $Z'(0)=0$. In particular $H_p-a\le Z\le H_p$. Since $|X_h|\le a$, this gives $|X|\le\sqrt{1.41^2+.5^2}<1.497$. Positivity of $w$ gives the two curvature bounds directly from $H(1\pm d)$.

## Transversality on both sides

Let $S=(X(a)-H_p e_z)\cdot N(a)$. Integrating $X_{aa}=-nN$ backwards from the terminal tangent, and using $X_a(a)\cdot N(a)=0$, gives
$$
 S=\int_0^a t n(t)\,N(t)\cdot N(a)\,dt
 \ \ge\ \beta k^2\int_0^a t\cos(k(a-t))\,dt
 =\beta(1-\cos ka)\ge\beta(1-N_z(a)).
$$
Here the normal path has length at most $k(a-t)$ from $t$ to $a$, and the cosine is positive on the whole interval. With $\lambda=.23$, $r=.306$, the smallest signed-offset support is at $s=-r$, since $N\cdot AN>0$. Its exact value and lower bound are
$$
 \begin{aligned}
 N\cdot A(X-rN)
 &=S+[H_p-(1-\lambda)Z]N_z-r+r(1-\lambda)N_z^2\\
 &\ge(\beta-r)+(\lambda H_p-\beta)N_z+r(1-\lambda)N_z^2 .
 \end{aligned}
$$
This proves the stated margin at every meridian and all offsets. The reflection commutes with $A$ and preserves each dot product.

## The projected disk

The metric is $da^2+p(a)^2du^2$ with $p=q e^{w/2}/(2H)$. Its radial derivative satisfies
$$
 p_a=1+q w_q/2\ge 1-q^2\sinh W/4>0 .
$$
Orient $u$ so the projected small circles run counterclockwise, and let $e=X_u/p$. Then $X_a\times e=N$. With $\ell=H(1+d\cos 2u)>0$, the frame equation gives
$$
 e_u=-p_a X_a-p\ell N,\qquad
 (e\times e_u)_z=p_a N_z-p\ell Z_a>0 .
$$
The projection is a local diffeomorphism everywhere, including in the original Cartesian pole chart, by $N_z>0$. Each projected $a$-circle has positive signed curvature, and its regular tangent has winding number one, by deforming it to a small pole circle. Such a plane curve is a simple strictly convex oval. Indeed the tangent angle increases exactly through $2\pi$ and each fixed normal projection has a single maximum, giving a unique support point for every normal. For the outermost circle, positive orientation and the degree formula for a local diffeomorphism give exactly one preimage at each point in the bounded component and none outside the oval. An interior preimage of a boundary point would, by openness, also cover exterior points. Hence the entire projection, and consequently $X$, is injective.

The whole closed-surface transverse-flow theorem additionally needs a single closed regular surface and the curvature and transversality bounds on its remaining material. Here the disk is in the registered pose and its origin radius is below the prescribed clipping threshold $1.515$. Any finite Fourier/Hermite realization or matching bridge has its own position and two-jet error.