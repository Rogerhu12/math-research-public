# R218. The exact spatial rim extends over the whole planar-development part of the shoulder

For the analytic spatial Cauchy data of R208 there is an explicit periodic embedded isometry of the original keep shoulder metric on its **entire constant-slope end**. In physical radial and azimuthal coordinates this is
$$
 R\le r\le r_c,\qquad g=E\,dr^2+r^2d\phi^2,\qquad E=1+W^2 .
$$
Here $R=5314247560297185/18014398509481984$, $W=2304076008151647/36028797018963968$. The unmodified physical profile gives $.6190173221336064<r_c<.6190173221336066$. Its physical meridian arclength runs from a value in $[1.5915310688212692,1.5915310688212696]$ at $r_c$ to a value in $[1.9162102857354486,1.916210285735449]$ at $R$. The surface has zero Gaussian curvature, maximum absolute principal curvature below .772, positive support greater than 1.23494 and origin radius below 1.371. Its position, tangent fields and entire second jet at $R$ agree with R208 and hence with the inward R210/R215 spatial solution. The part of the shoulder beyond $r_c$ still requires connection to this new boundary.

## A straight-line construction in the developed plane

Write $X(\theta)$ for the arclength-corrected R208 rim, $T=X_\theta/R$, $V=X_r$, and let $n$ be its oriented R208 normal. These have $|T|=1, |V|=\sqrt E,T\cdot V=0$. Put $C=X_{\theta\theta}\cdot n<0$, $M=V_\theta\cdot n$, $A=V/\sqrt E$, and $b=-RM/(\sqrt E C)$. At the rim write $e_r,e_\beta$ for the polar frame of the plane at $\beta=\theta/\sqrt E$, and let $Q$ be the linear isometry of that plane into the tangent plane sending $(e_r,e_\beta)$ to $(A,T)$. Define
$$
 y_0=\sqrt E R e_r,\quad d_0=\sqrt E(e_r+b e_\beta),\quad
 d=\sqrt E(A+bT),\quad y=y_0+t d_0,\quad Y=X+t d .
$$
The Christoffel terms at the physical rim and its paid mixed jet give
$$
 A'=T/\sqrt E+(M/\sqrt E)n,\qquad T'=-A/\sqrt E+(C/R)n.
$$
The normal term in $A'+bT'$ is exactly zero. Since $e_r'=e_\beta/\sqrt E$, $e_\beta'=-e_r/\sqrt E$, it follows that $d'=Qd_0'$. Also $X'=Qy_0'$, hence $Y_\theta=Qy_\theta$, $Y_t=Qy_t$. This proves the full metric equality everywhere the developed coordinates are nonsingular. The rotating development of the cone has its usual monodromy. The spatial $X,A,T,b$ are periodic in $\theta$ with period $2\pi$, so $Y$ is genuinely single-valued on the annulus.

At prescribed physical radius $r$ the outward solution and the physical azimuth are
$$
 t=\frac{r^2-R^2}{R+\sqrt{R^2+(1+b^2)(r^2-R^2)}},\quad
 \phi=\theta+\sqrt E\left[\arctan b-\arcsin\left(\frac{R}{r}\frac b{\sqrt{1+b^2}}\right)\right].
$$
In particular $0\le t\le r-R$. Put $a=R/r$. Direct differentiation gives
$$
 J=\partial_\theta\phi=1+\sqrt E\,b_\theta
 \frac{1-a/\sqrt{1+(1-a^2)b^2}}{1+b^2}.
$$
The multiplier after $b_\theta$ apart from $\sqrt E$ lies in $[0,1]$ for every $r\ge R$. The full-frequency R210 return has $v=RM/C$, $b=-v/\sqrt E$, $\partial_\theta=c\partial_\psi$. It gives $J\ge.39649227698144085$ on **every** outward radius. As $\phi(\theta+2\pi)=\phi(\theta)+2\pi$, this is a global smooth angular parameterization and defines a spatial immersion over the specified true original cone. Its second form has rank at most one because the normal is constant along each generator. At the rim its angular and mixed entries are $C,M$, so its radial entry is $M^2/C$ by the Gauss equation. The known Christoffel terms determine the full three Cartesian second derivatives there. This gives equality of full Cartesian two-jets with the inward analytic surface. The exact radial second derivative uses $E'=0$ on both sides at the seam.

## Global graph and extrinsic bounds

Let $\delta=(\phi-\theta)/\sqrt E$, so $|\delta|\le|b|$, $b\sin\delta\ge0$. At fixed $r$,
$$
 Y_\phi=r(\cos\delta\,T-\sin\delta\,A),\qquad
 Y_r=\sqrt E(\cos\delta\,A+\sin\delta\,T).
$$
The verifier evaluates $X,T,A,n$ from the signed, exact c434b384 Fourier curve and R208 Frenet formulas on 768 closed raw angular boxes in each quadrant. Reflection symmetries cover the full circle. It first rotates each planar vector by $-\psi$, and leaves its vertical component unchanged. For $A$ it uses the true negative binormal branch. The interval for $\mu$ comes from the R210 signed full-frequency return. The true fixed physical meridian class reconstructs all six turning pieces and their remaining constant-slope segment with outward integration.

The verifier encloses $Y=X+t\sqrt E(A+bT)$ using the whole radial interval and $|b|\le.20343955215699158$. It gives positive horizontal radial projection on the rotating raw axis greater than .2948436797822706. Hence the planar polar angle of $Y$ has degree one at every $r$. The vertical component of $Y\times(\cos\delta\,T-\sin\delta\,A)$ is at least .2752713703919167. Thus at each radius that angle is strictly increasing. The normal has vertical component at least .9968763579711216, so the planar projection has positive Jacobian in oriented $(r,\phi)$ coordinates. In projected polar coordinates $(\rho,\eta)$,
$$
 (\partial_r\rho)|_\eta = \det\partial_{r,\phi}(Y_x,Y_y)/(\rho\,\partial_\phi\eta)>0.
$$
The projected circles are therefore nested single-valued polar graphs, and the spatial annulus is embedded. Along each ruling the support is exactly $Y\cdot n=X\cdot n$, with enclosure $[1.234941357512165,1.2358655621498968]$.

Finally $n_\theta=-(C/R)(T-bA)$ on the rim and at fixed ruling parameter. At fixed $r$ we have $n_\phi=n_\theta/J$. The oriented unit principal direction perpendicular to the ruling is $(T-bA)/\sqrt{1+b^2}$. Its principal curvature in absolute value is therefore
$$
 \frac{|C|}{R}\frac{1+b^2}{rJ(\cos\delta+b\sin\delta)}
 \le .7716141605531738.
$$
This uses $r\ge R$, $b\sin\delta\ge0$ and $\cos\delta\ge1-\|v\|^2/2$. The other principal curvature is zero.

## Input and reproducibility

Run `certify_conical_rulings.py --raw RAW --domain DOMAIN --wiener WIENER --shoulder C434 --fixed TARGET --out OUTPUT` in the existing resume_980f70e5 and true-profile import environment. RAW, DOMAIN, WIENER, C434 and TARGET have SHA-256 prefixes ddd20b9f, 71955e01, 6bd677fb, c434b384 and 8653df55. The source SHA is 46b1a20c5dde05da1946efa65ddfb1b894f3e83a98a013e260c9e45d570dad17. The verifier checks each link to the original binary curve and fixed profile. The exact analytic ring differs from the finite 175/176 mode ring of R211/R213/R217. Those finite fields keep their own common endpoint. This theorem supplies the outgoing analytic endpoint for a new matching problem; it does not identify either existing finite shoulder with the extension beyond the physical seam.

The generated full-domain receipt has SHA-256 `0c87cefcd759bbadfa8b77a59a7096899a8daf3f0fe7b62149e17c13ace46fbe`; only its constructor and identity are stored in the repository.
