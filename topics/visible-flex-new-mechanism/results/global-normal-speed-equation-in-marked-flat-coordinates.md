# The closed-torus full normal equation with both conformal moduli and a material chord gauge

Let \(F\) be a smooth immersed oriented torus in its marked harmonic coordinates \(\xi\) of unit period. Let \(G\) be the constant matrix of its marked flat metric, \(L^TL=G\), \(q=L\xi\), and write the physical metric \(g=e^{2u}(dq_1^2+dq_2^2)\) on the flat lattice torus. Let \(N\) be either orientation of the unit normal, \(b_{ij}=F_{,ij}\cdot N\), and \(H=e^{-2u}(b_{11}+b_{22})/2\). A material velocity is \(U=F_{,i}X^i+vN\), with real periodic \(X^1,X^2,v\). The physical first variation of the metric vanishes exactly if its trace-free and trace equations both hold. They have the following global scalar form. Put
\[
 B=e^{-2u}(b_{11}-b_{22}+2i b_{12}),\qquad
 D=\partial_{q_1}+i\partial_{q_2}.
\]
Given a real periodic normal speed \(v\), require \(\langle vB\rangle=0\), where the mean is for the flat area (equivalently uniform \(\xi\)). Write
\[
 X^1+iX^2=\zeta+D^{-1}(vB), \qquad \zeta\in\mathbb C.
\]
The inverse is the zero-mean Fourier multiplier with symbol \(1/(ik_1-k_2)\) at nonzero reciprocal-lattice frequency \(k=2\pi L^{-T}m,\ m\in\mathbb Z^2\setminus\{0\}\). It suffices and is necessary that
\[
 \partial_{q_1}X^1+\partial_{q_2}X^2+2\,du(X)-2Hv=0
\]
on the entire torus. Here the freely varying normal speed is a function on the full surface. The two real conditions in its complex mean are the flat conformal compatibility equations, while the two real constants in \(\zeta\) describe the remaining constant tangent translations. No further harmonic condition is implicit.

Indeed \(F_{,i}\cdot N_{,j}=-b_{ij}\) gives \(\dot g=\mathcal L_Xg-2vb\). The difference of its two diagonal components divided by \(2e^{2u}\), together with its off-diagonal component divided by \(e^{2u}\), gives \(D(X^1+iX^2)=vB\). Its trace gives the scalar equation above. Fourier inversion on the entire lattice proves both directions. The sign of \(N\) cancels when it and \(v,b,H\) are reversed together. For approximations to the harmonic immersion, the smooth first fundamental form can have a nonzero trace-free part in these fixed coordinates. The actual three components \(F_{,i}\cdot U_{,j}+F_{,j}\cdot U_{,i}\) then give the direct test independent of this conformal reduction.

For a unit chord \(e=(F(a)-F(b))/|F(a)-F(b)|\), \(\ell(U)=e\cdot(U(a)-U(b))\) is the rate of its length. Translations and rotations of the ambient space annihilate \(\ell\). An enforced nonzero value therefore selects a genuine material velocity after ambient Euclidean motions are factored out. The displacement of the two labels at a finite time \(h\) obeys the independent bound
\(\delta_{\rm mat}\ge \big||F_h(a)-F_h(b)|-|F_0(a)-F_0(b)|\big|/2\). The finite bound uses the actual moved chord; a prescribed first derivative alone supplies no finite lower bound.

A second-order test uses \(F_h=F+hU+h^2W/2\) on the same material coordinates. At order two the equations are
\[
 \tfrac12(F_{,i}\cdot W_{,j}+F_{,j}\cdot W_{,i})=-U_{,i}\cdot U_{,j}.
\]
All three tensor entries are required. An actual finite-time comparison can use the exact polynomial
\[
 g_h-g_0=h\,[F'^TU'+U'^TF']
  +h^2[U'^TU'+\operatorname{sym}(F'^TW')]
  +h^3\operatorname{sym}(U'^TW')+\tfrac14 h^4W'^TW'
\]
and evaluate \((F_h')^TF_h'\) independently. Even when both derivatives vanish identically, the displayed third and fourth order terms still matter. A smooth periodic approximation to a previously measured finite skin is a new physical geometry and requires its own diameter, curvature, nonlocal reach and injectivity tests.
