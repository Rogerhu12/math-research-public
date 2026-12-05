# The inclination and planar curvature of each horizontal section give the admissible interval for the next normal turn

Consider a $C^2$ spatial annulus whose horizontal slices are regular closed curves. In a horizontal polar chart write its position as $(R(z,\phi)e_r(\phi),z)$ with $R>0$. The conclusion on the curvature matrix also applies in any smooth local chart by horizontal curves. The curves may have inflections. Choose the horizontal unit tangent $E$ and the outward horizontal normal $n$ so that $n_\ell=\kappa_h E$ at fixed height, where $\ell$ is horizontal arclength. Put
$$
 g_\phi=R^2+R_\phi^2,\qquad
 a=RR_z/\sqrt{g_\phi},\qquad b=R_\phi R_z/\sqrt{g_\phi},\qquad
 \beta=\arctan a,\qquad D_z^\perp=\partial_z-b\partial_\ell.
$$
Here $a$ and $b$ are the horizontal normal and tangential velocities at fixed bearing. Define $N=\cos\beta\, n-\sin\beta\,e_z$ and $V=\sin\beta\, n+\cos\beta\,e_z$. The two true principal curvature bounds $|\kappa_i|\le B$ hold exactly when the following two tests hold:
$$
 k^2+m^2\le B^2,\qquad
 -B+\frac{m^2}{B+k}\le -\cos\beta\,D_z^\perp\beta
                 \le B-\frac{m^2}{B-k},\quad
 k=\kappa_h\cos\beta,\quad m=-\partial_\ell\beta. \tag{1}
$$
At $|k|=B$ take $m=0$ and the closed interval $[-B,B]$ for the middle quantity. Thus the first test alone decides whether any radial second derivative could meet the curvature bound with the transverse jets fixed. Integration of the interval subject to the two true rims and all angular derivatives remains a separate compatibility problem.

At fixed height the curve tangent is $E$ and $N_\ell=kE+mV$. At fixed bearing $X_z=bE+\sec\beta\,V$. Subtracting the tangential term yields $dN(V)=\cos\beta D_z^\perp N$. The derivative of the horizontal normal is parallel to $E$, giving $\langle dN(V),V\rangle=-\cos\beta D_z^\perp\beta$. Symmetry of the second form then gives its full matrix in the orthonormal frame $(E,V)$. Positivity of $B\operatorname{Id}\pm dN$ gives the two Schur bounds in (1). For $|k|<B$ the interval width is $2B[1-m^2/(B^2-k^2)]$. At an endpoint $|k|=B$, the zero diagonal minor forces $m=0$. The expression for the first form in this chart,
$$
 I=(\sqrt{g_\phi}\,d\phi+b\,dz)^2+\sec^2\beta\,dz^2,
$$
keeps its tangential shear when the annulus is pulled back to the two original material coordinates.

All terms can be read from an existing Cartesian two-jet, including one given in arbitrary registered coordinates. Take $E$ tangent to the horizontal level and $V$ along the tangent projection of $e_z$. Use the actual normalized two-column frame to evaluate the second form on $E,E$, $E,V$ and $V,V$. This avoids numerical differentiation of an angle lift. For an ordered polar graph one also has
$$
 X_h\cdot N_h>r|N_h|^2
 \quad\Longleftrightarrow\quad
 \frac{R^2}{\sqrt{R^2+R_\phi^2}}>r\cos\beta.
$$
Together with (1) at $B<1/r$ and a smooth closed sphere with the two proper height extrema and degree-one horizontal sections, this recovers the whole signed normal-coordinate criterion. In particular the single-bearing meridian test $|\partial_z(R_z/\sqrt{1+R_z^2})|\le B$ checks only the turning of a plane curve. The mixed term $m$ and the available interval in (1) supply independently measurable checks of the full surface. [Continuously embedded moving hard regions](R939-interpolating-two-continued-real-sections-at-a-common-world-bearing-gives-an-embedded-five-phase-seed-and-a-continuous-family-with-its-original-hard-two-jets.md)
