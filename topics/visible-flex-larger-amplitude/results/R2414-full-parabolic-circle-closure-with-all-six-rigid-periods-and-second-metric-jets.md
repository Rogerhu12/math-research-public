# R2414. Close all six rigid periods and match the entire second metric jet across a parabolic circle

**Theorem.** Let $X$ be a smooth immersion on a two-sided collar of a material circle $\Gamma$. Write $g=X^*e$ and suppose $K_g=0$ and $\mathrm{II}_X$ has rank one on the circle. Assume its tangent is not everywhere null. For every smooth metric $G$ sufficiently close to $g$ there, with $K_G|_\Gamma=0$, there is a smooth compactly supported change of the immersion on the collar, small with the data, for which
$$
 Y^*e-G=O(n^3),\qquad K_Y|_\Gamma=0 .
$$
Here $n$ is a smooth transverse distance and the order statement holds for the tensor in regular coordinates on the whole circle. All prescribed normal derivatives of order zero through two vanish, including their tangential derivatives. The second form on the circle can be retained in an identified orthonormal frame except on **any one** chosen open subarc of nonzero normal curvature. The deformation can be zero when $G=g$. Sufficient closeness in the smooth topology is meant. With any fixed positive support width one can in particular arrange arbitrarily small $C^2$ displacement by restricting that neighborhood. This is a local existence result for a whole closed curve. It gives no radius for the numerical inputs.

**The obstruction to using only noncharacteristic arcs.** If $\Gamma$ bounds a smooth disk of strictly negative curvature up to its interior and the form has rank one on the boundary, one of the two principal lines extends to the null line along the boundary. Indeed the nonzero boundary sign is constant. The opposite ordered eigenvalue is simple up to the boundary and tends to zero. In an oriented disk trivialization this line has degree zero on the boundary. The boundary tangent as an unoriented line has degree two, since a parametrization by the standard disk identifies it with the circle tangent. Their relative angle modulo $\pi$ therefore has degree of absolute value two. It takes the tangency value at least twice at distinct points. This explains why the next construction allows null tangencies even on a closed parabolic component.

**Closing all six endpoint conditions.** Use $G$-Fermi coordinates about the circle, $n$ increasing to a chosen side, $s$ arclength on $\Gamma$,
$$
 G=A(s,n)^2ds^2+dn^2,\qquad A(s,0)=1,\quad k=-A_n(s,0).
$$
For the old data use the corresponding $g$ frame and identify the points by their material labels. Prescribe on the circle a symmetric rank-one form $(E,M,L)$ in the new unit tangent and transverse frame, initially by the old entries at these labels. On the chosen subarc vary $E,M$ freely and put $L=M^2/E$. This avoids division near every null tangency. Develop the curve and its frame by
$$
 \gamma_s=T,\qquad T_s=kW+E N,\qquad
 W_s=-kT+M N,\qquad N_s=-ET-MW .
$$
Fix the starting frame and point outside the varying interval. The closing map for the endpoint in the group of oriented Euclidean motions is a submersion in these controls.

To prove this, vary the two coefficients by smooth bumps compactly supported on that interval. The instantaneous angular changes in space are $\delta M\,T-\delta E\,W$. A pointwise infinitesimal rotation $\Omega$ contributes the rotation about $\gamma(s)$, hence the spatial infinitesimal motion $(\Omega,\gamma\times\Omega)$. This follows by differentiating the frame and position system written as $D_s=D B$ in homogeneous rigid-motion matrices. Then $(\delta D D^{-1})_s=D\,\delta B\,D^{-1}$. An annihilating pair of constants $(a,b)$ would satisfy
$$
 a+b\times\gamma=\lambda N
$$
on the whole interval, by the fundamental lemma applied to both variations. Differentiate and pair with $T$. The left side has zero pairing and the right side gives $-\lambda E$, hence $\lambda=0$. Now $b\times T=0$ throughout the interval. Since $E\ne0$ the tangent cannot be constant, giving $b=0$ and then $a=0$.

Choose six smooth control pairs with independent images. By the ordinary implicit function theorem in these six variables the endpoint is exactly the initial motion for all close parameters. Here one may work on a fixed periodic label by multiplying all four right sides by the new speed, so the change of circumference presents no problem. Periodic coefficients and closure give matching derivatives of every order. The same proof allows the preliminary rank-one data to change arbitrarily by small amounts outside the six supports.

**The physical jets.** On $n=0$ set
$$
 Y=\gamma,\qquad Y_n=W,\qquad Y_{nn}=L N,\qquad
 Y_{nnn}=-L M T-L^2 W+D N
$$
with arbitrary smooth $D$, initially the corresponding old normal third derivative. The metric components and their first derivatives agree by the frame equations. The second normal derivatives of $g^Y_{nn}$ and $g^Y_{sn}$ vanish by these third-jet choices. For the last component,
$$
 \tfrac12 \partial_n^2 g^Y_{ss}=|W_s|^2+T\cdot(LN)_s=k^2+M^2-LE=k^2.
$$
This equals $\tfrac12\partial_n^2(A^2)$ since $A_{nn}=-K_G A$. This proves the asserted order without a division by $E$ outside the control interval. The second form has the prescribed entries. Add the differences from the original jets in these coordinates as a cubic polynomial in $n$ with a smooth cutoff equal to one near zero, as in R2433. The original immersion at the unchanged metric already has the specified jets. Continuous dependence of Fermi coordinates, the finite-dimensional implicit solution and the cutoff extension proves the claimed smallness, including preservation of any strict open global embedding and tube margins on an initially embedded compact surface under sufficiently small data changes.

The construction works continuously for parameters in a neighborhood of the original data, with the same six controlling functions. If the target zero circle is a close smooth normal graph, one can first identify the two curves by a collar diffeomorphism close to the identity and undo it on the resulting position. This requires control of the actual zero sets and higher derivatives. A small pointwise metric error alone supplies neither.
