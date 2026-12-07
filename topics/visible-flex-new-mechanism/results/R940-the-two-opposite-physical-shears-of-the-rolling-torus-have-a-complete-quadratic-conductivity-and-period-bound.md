# A quadratic bound for the physical period change on the complete rolling torus

**Proved.** Use the rolling radius $R=.994$, the true meridian of the [registered rolling torus](R940-two-normalized-periods-reduce-the-marked-metric-on-the-symmetric-rolling-torus-to-one-physical-modulus-and-one-scalar-density.md), a signed core shift $|a|\le.015$ and shear angle $|\beta|\le.05625$. Write $q=\sin\beta$. If $E_{ii}$ are the energies of the two period-normalized harmonic forms, then at fixed $a$
$$
(1+2.65q^2)^{-1}E_{ii}(0,a)\ \le\ E_{ii}(\beta,a)\
\le (1+2.65q^2)E_{ii}(0,a),\qquad i=1,2 .
$$
The same bounds hold after any uniform scaling of the physical surface. This result bounds the conformal period. The pointwise scale in conformal coordinates remains to be matched.

At zero shear choose the orthonormal tangent basis $T,e$, with $T$ horizontal along the spine and $e=-\sin\theta\,A+\cos\theta\,e_z$, $A$ the horizontal normal to the spine. Put $v=\cos\theta$, $\rho=1.012+A_0v^{768}$ and $x=1.012v+A_0v^{769}/769$, where $A_0=2.023\,4^{384}/{768\choose384}$. If $k$ is the signed spine curvature, the two relative contributions to the tangent from the rolling normal are
$$
h=\frac{Rkv}{1+k(a+x)},\qquad b=\frac{R}{\rho}.
$$
These follow by differentiating the meridian core and its rolling offset before applying the shear. The actual shifted normal and its derivative after rolling are those used by the [native period solver](../scripts/r940_equalize_the_physical_period_modulus_of_the_complete_rolling_tori_and_measure_the_remaining_density_in_harmonic_coordinates.py).

Let $L(x,y,z)=(x+qz,y,\cos\beta\,z)$. Write $D=(LT,Le)$, $G=D^TD$ and $H=\operatorname{diag}(h,b)$. For the unit normal $n$ before the shear put $N=L^{-T}n/|L^{-T}n|$. On a tangent vector the projection of $L^{-T}$ onto the new tangent plane is $DG^{-1}$ in the chosen bases. Also $|L^{-T}n|=\sqrt{\det G}/\cos\beta$. It follows that the actual tangent matrix after shearing the core and then rolling is
$$
D\Lambda,\qquad
\Lambda=I-H+\frac{\cos\beta}{\sqrt{\det G}}G^{-1}H.
$$
The relative conductivity is $C(q)=\sqrt{\det B}\,B^{-1}$, $B=\Lambda^T G\Lambda$. It equals $I$ at $q=0$.

For azimuth $\gamma$ of $T$ the entries of $G$ are $1$, $q\cos\gamma\,v$, and $1+2q\sin\theta\sin\gamma\,v$. Changing a sign of $\cos\gamma$ conjugates by a diagonal sign matrix. Changing the sign of $\sin\theta\sin\gamma$ amounts to interchanging $q$ and $-q$ and such a conjugation. Therefore both signs of $v$ together with $\sin\theta\ge0$ and $0\le\gamma\le\pi/2$ suffice for the eigenvalues of the paired matrix.

The [integer enclosure](../scripts/r940_bound_the_even_part_of_the_actual_rolling_torus_conductivity_on_every_tangent_plane.cpp) proves, simultaneously for all $v\in[-1,1]$, $|\sin\gamma|\in[0,1]$, $-1/40\le k\le1/2.148$, and $|a|\le.015$,
$$
\frac{C(q)+C(-q)}2\preceq (1+2.65q^2) I.
$$
In particular the proof covers the actual smooth curvature ramps and the nonconvex sides. The lower bound $k\ge-1/40$ follows directly from differentiating the height $.00003\sin^6(\pi s/.36)$ of each side. The dimensionless argument of the calculation is $0\le q^2\le .05625^2$, so it includes $q=0$.

Each scalar in the exact matrix formula is represented at $\pm q$ as $b_0\pm q o+q^2 e$. Products, reciprocals and square roots carry these three divided differences by algebraic identities. For the square root the code first computes the product of the two roots and their mean, rationalizing all even differences. The resulting $e$ matrix is the coefficient to be bounded and does not require division by $q$. All arithmetic uses outward dyadics with denominator $2^{36}$. Every square root estimate is checked on both sides by integer squaring. Floating angular widths choose a bisection coordinate only. The initial closed box is covered by both closed children at every split. A box is accepted only when the upper endpoint of the exact quadratic eigenvalue formula is at most $2.65$.

For the passage to the period energy, reflection in the horizontal plane of the unsheared spine interchanges the two shears and multiplies the second period by $-1$. Each diagonal energy is the same for $q$ and $-q$. Test their Dirichlet minima with the same zero-shear harmonic form in its raw material coordinates, average the two energies and use the paired matrix inequality above. This gives the upper bound for both diagonal entries. The separate vertical reflection of the spine makes the true period energy matrix diagonal for each shear. Its determinant is one by the Hodge star and the unit periods. Taking reciprocals therefore gives the lower bound. No finite-element approximation enters this argument.

Native run 47904160003, job 146924416300, visited 644721 boxes, accepted 322361 leaves, and left zero unresolved. Maximum depth was 31. The largest accepted numerator was 182106578494 over 68719476736. Source commit b2f5c7333c83a34f9972f3897f42163134285432, blob 0dbfed05e18b59fe266ef237fdcb52efb1d33584. Trigger 1fc773aec333701689faba5406494cda9a45c877. Artifact 16099020132, 312 bytes, SHA-256 6607b4f4fb311dd24dc75624eccbdd88c0aa205bbc15c7c798df7534fba72ec6.
