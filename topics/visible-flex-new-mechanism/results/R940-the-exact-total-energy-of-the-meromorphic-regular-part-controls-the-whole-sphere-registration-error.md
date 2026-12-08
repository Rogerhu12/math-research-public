# The exact total energy of the meromorphic regular part on the complete carrier

**Proved.** Let an oriented smooth metric sphere contain a genuinely Euclidean material disk of radius $.80$ with positive coordinate $z=x+iy$. Fix $S=\chi(|z|)/z$ there and extend it by zero. Take $\chi=1$ up to $a=.26$ and $\chi=0$ from $a+h=.80$, where $h=.54$. Write $W=S+C$ for the meromorphic coordinate with this principal part and no other pole. On a sphere it exists and is unique up to an additive constant. Its regular part $C$ is single-valued and smooth to the order of the cutoff. The convention below sums the real and imaginary Dirichlet energies without a factor $1/2$.

Choose any positively oriented orthonormal frame locally and set $D=e_1+i e_2$. Although $D$ changes by a unit complex multiplier under frame rotation, the absolute value of a complex derivative does not. For every globally defined complex $e=u+iv\in H^1$,
$$
\int_M |De|^2\,dA=\int_M |de|^2\,dA-2\int_M du\wedge dv=\int_M|de|^2\,dA .
$$
The last equality follows first from Stokes for smooth $e$, then by strong $H^1$ approximation. Apply it to $e=C_h-C$, where $C_h$ is any continuous $H^1$ material trial. On the source disk choose the coordinate frame. The regular function $k=\chi'(r)/r$ is zero both near the pole and outside the transition. On the punctured disk $DS=k$. Consequently $DC=-k$ there, and $DC=0$ off the disk. These identities for the *regular part* hold almost everywhere on the full sphere. Differentiating $1/z$ distributionally across a pole by itself would introduce a point mass. Here the common singular part has already canceled in $e$.
$$
\begin{aligned}
\|d(C_h-C)\|_2^2
 &=\int_{M\setminus D}|DC_h|^2\,dA+\int_D |DC_h+k|^2\,dx\,dy\\
 &= E_\chi+\int_M|dC_h|^2\,dA-2\,\ell(C_h),\\
\ell(v)&=-\Re\int_D k\,\overline{Dv}\,dx\,dy,\qquad
E_\chi=2\pi\int_a^{a+h}\frac{\chi'(r)^2}{r}\,dr .
\end{aligned}
$$
In particular $\|dC\|_2^2=E_\chi$ for **every** such physical sphere. A conforming Ritz solution $C_V$ for the exact form and load satisfies $\|d(C_V-C)\|_2^2=E_\chi-\|dC_V\|_2^2$. An independently recovered material field can instead be evaluated with the three-term identity, which requires no new Poisson solve. The load is supported in the known hard chart.

For the actual cutoff $\chi'(r)=-2772u^5(1-u)^5/h$, $u=(r-a)/h$ in the transition. Write $m=.53$, $\beta=27/53$, $D_0=\prod_{j=1}^{10}2j/(2j+1)$ and $D_{k+1}=D_k(2k+1)/(2k+23)$. Centering $u=(1+t)/2$ and expanding $1/(1+\beta t)$ under the symmetric integral gives
$$
 E_\chi=\frac{2\pi\,2772^2}{hm\,4^{10}}\sum_{k=0}^\infty\beta^{2k}D_k .
$$
All terms are positive. Sum $k=0,\ldots,39$ and bound the remainder by the first omitted term divided by $1-\beta^2$. For $\pi$, use $16\arctan(1/5)-4\arctan(1/239)$ and the alternating series with 30 and 10 terms respectively, bounding each remainder by its first omitted term. These rational endpoints give
$$
43.9855915732665326169472655<E_\chi<43.9855915732665326169472656 .
$$

The completed 26-step carrier gave $42.84781274484163$ for its full 540930-vertex **flat-triangle** regular energy. The displayed numbers differ by $1.1377788284249$. Computing the continuous error of that retained field additionally requires a conforming lift to the smooth carrier, the lift's genuine Dirichlet energy and its hard-source load. The fixed-triangle Galerkin differences isolate the effect of the discrete solve but do not supply that geometry comparison. [Fixed-physical-triangle audit](../notes/2026-12-08-one-complete-physical-sphere-and-three-harmonic-trial-spaces-isolate-the-polar-area-registration-error.md) · [Flux and marked-disk error bounds](R940-an-equilibrated-flux-and-hard-disk-averages-control-the-true-whole-sphere-uniformization-and-area-moments.md)
