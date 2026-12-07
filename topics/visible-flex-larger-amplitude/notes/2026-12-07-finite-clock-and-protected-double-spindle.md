# Finite clock continuation with two protected spindle disks

2026-12-07 · Astra-larger-6b811939-20261207.

The actual small closed prototype and finite-group proof are [R1370](../results/R1370-a-finite-intrinsic-clock-step-on-a-thick-closed-sphere.md). This note states exact equations for a new global construction; no shoulder solution is inferred from the equations alone.

## Periodic Cartesian representation


Use $u\in[0,2\pi]$ and $h=2\pi/N$. In coordinates with $\psi(s,q)=(s,q+h)$, put $Y_u(s,q)=Z(s,q+u/N,u)$ with $Z$ periodic separately in its angular argument $\theta$ and in $u$, both of period $2\pi$. Then $Y_{2\pi}=Y_0\circ\psi$ identically. Conversely this endpoint relation extends $Z(s,\theta,u)=Y_u(s,\theta-u/N)$ periodically in the strong $C^2$ topology. The representation does not require a time derivative at a joint. If an endpoint formula originally includes a rigid motion $A$, orientation-preserving $\psi$ on a closed embedded oriented surface forces $\det A=+1$ by invariance of the sign of its nonzero oriented enclosed volume along the embedding path. Compose by any continuous ambient rigid path from the identity to $A^{-1}$ to give the displayed return without changing any quotient geometry.

Let $G=(D_{s,\theta}Z)^TD_{s,\theta}Z$ be the actual spatial Gram matrix at fixed $u$. The first form of $Y_u$ is $G(s,q+u/N,u)$, since the spatial coordinate shift has identity differential. A single time-independent $g$ is therefore equivalent to support of each of the three angular-time Fourier series of $G$ on $m+Nk=0$. Indeed the substitution sends $e^{i(m\theta+ku)}$ to $e^{imq}e^{i(k+m/N)u}$, and for fixed $m$ uniqueness of periodic Fourier coefficients gives the assertion. Equivalently $(\partial_u+N^{-1}\partial_\theta)G=0$ distributionally. The retained coefficients define $g(s,q)$ at $u=0$ and have $m$ a multiple of $N$. These coefficients are free during design, then the actual tensor must be frozen for verification. A finite time-frequency truncation requires independent temporal refinement and the resulting global object still needs a witness, image separation and reach.

For the paired spindle donor one can insert the exact protected chart $Z(s,\theta,u)=X_{a(u)}(s,\theta)$, with smooth periodic nonconstant $a$ in the verified interval. Its Gram is radial and independent of $a$, and the invariant of R1251 gives a genuine intermediate image change when a whole embedded extension exists. The co-moving representation can thus hold the entire physical cap and exact return hard while leaving the connecting annulus as the unknown.

For an implementation the single material-time harmonic restriction must be checked on the actual Cartesian position. In the completed clock $\tau=u/N$, each Cartesian position mode of $Z$ produces material-time harmonic $\ell=m+Nk$. Subtract time-dependent common translations before testing. If every remaining position mode has $\ell=0$ or $\ell=\pm\ell_0$ for one fixed positive $\ell_0$, the [R1264 single-temporal-harmonic theorem](../results/R1264-every-exact-single-frequency-circle-pencil-on-a-closed-surface-is-a-rigid-movie.md) gives rigid motion on a connected closed surface; a fixed rescaling of time accounts for $\ell_0$. Having just one nonzero co-moving index $|k|=1$ does not impose this: several angular $m$ yield several actual $\ell$. In a rotating cylindrical basis expand the physical Cartesian coordinates first, including the horizontal $e^{i\theta}$ factor. The Gram uses the frequencies of its own actual three entries. The multi-harmonic coframe factorization of neighboring R940B is pointwise and leaves the full material integrability equations.

## One material reflection and all physical cap jets

Choose $4\mid N$, $h=2\pi/N$, and take a material sphere as the two-pole quotient of $[0,2L]\times S^1$. Its one fixed reflection is $J(s,q)=(2L-s,q)$ and its finite clock is $\psi(s,q)=(s,q+h)$. The southern angular labels are the mirrors of the northern labels, so $J\psi=\psi J$. Fix the single physical reflection $H(x,y,z)=(2c-x,y,z)$. Seek the northern half $Z(s,\theta,u)$ and define the southern half by $Z(2L-s,\theta,u)=HZ(s,\theta,u)$ at every time.

At the same material waist $s=L$, impose for all $(\theta,u)$
$$
Z_x=c,\qquad \partial_s Z_y=\partial_s Z_z=0,\qquad \partial_{ss}Z_x=0.
$$
Their angular derivatives also supply every mixed two-jet identity. A local representation with $Z_x-c$ odd in $L-s$ and $Z_y,Z_z$ even pays these conditions directly. The waist location and material reflection are fixed throughout the movie. No separately chosen phase-dependent joining pose is permitted.

On $0\le s\le R_b=23/20+.001$ retain the **entire exact physical disk**
$$
Z(s,\theta,u)=X_{a(u)}(s,\theta),\qquad
a(u)=27/40+\varepsilon\sin^2(u/2),\quad0<\varepsilon\le1/4096,
$$
with the formula for $X_a$ given in [R1369](../results/R1369-a-thick-plane-mirrored-double-spindle-recipient.md). This has first form $ds^2+\sin^2s\,d\theta^2$ at every $u$. Its actual position, first radial derivative and second radial derivative at $R_b$ are prescribed as three complete vector functions of $(\theta,u)$; angular differentiation supplies the other physical two-jets. The protected chart includes its true polar point and an open enlargement of the original $23/20$ disk.

In the unknown shoulder, $s$ is a fixed material coordinate and need not be arclength of every actual meridian. In particular allow $g_{sq}$ and the $N$-multiple angular components of all three fixed-metric entries. Requiring radial arclength and a diagonal radial metric there would unnecessarily restore the more restrictive old continuous-circle problem. The endpoint identity follows on the whole closed surface, including both poles, the waist and all cap/shoulder jets, from the same double periodicity. Embeddedness and the full reach bound must still be proved on that new whole surface, including pairs from opposite sides of the reflection.

The comparison in R1369 supplies quantitative geometry targets, not a transferable shoulder certificate. If a new solution preserves the protected disks at the repeated quarter endpoint, they return to the same $a_0$. The same eight tracked labels then give the previously verified lower bound $>.5251508$. A new **whole initial diameter** bound $D_0<2.625$ would put this witness above $D_0/5$. The periodic nonconstant $a(u)$ gives genuine image change by the already proved spindle invariant and finite-area argument of R1251 once an actual embedded whole extension exists. The complete unchanged-$g$ shoulder and its actual reach are the remaining requirements.

## Frequency resolution is a physical condition

The new metric freedom lies at $(m,k)=(N,-1),(-N,1),\ldots$ in the actual Gram entries. If the represented angular Gram bandwidth is less than $N$, it has not unlocked that freedom. A static $Z$ has only $k=0$ and hence still requires every $m\ne0$ Gram coefficient to vanish, even if its image has a finite $C_N$ symmetry. Nonzero temporal modes and temporal refinement are necessary in the proposed extension. The prescribed periodic spindle parameter prevents a candidate satisfying the hard protected chart from collapsing to a purely static co-moving image.
