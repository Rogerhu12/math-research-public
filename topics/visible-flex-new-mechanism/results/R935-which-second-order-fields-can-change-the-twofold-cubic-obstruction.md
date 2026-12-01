# Which second-order velocities can change the twofold cubic obstruction on a closed meridian?

Let $X(z,p)=\rho(z)e_r+ze_z$ be the entire regular revolution sphere, with $\rho=(1-z^2)^{1/2}\sqrt{U(z^2)}$ and $U$ positive. Fix a positive even ground solution $a$ of $\rho a''+3\rho''a=0$ satisfying the regular polar conditions. Use the twofold Cartesian velocity $V$ and the two real stress functionals $S_2$ of [the quadratic compatibility condition](R935-a-global-quadratic-compatibility-condition-on-the-calibrated-quartic.md). The deformation parameter differentiations below are in the spatial $C^1$ norm. No regularity in that parameter is imposed on unrelated candidate paths.

If $LW=-dV^\top dV$, the order-three necessary conditions are $S_2(dV^\top dW+dW^\top dV)=0$ with both origins. Any two choices of $W$ differ by a free infinitesimal isometry $Z$. Fourier orthogonality in the moving cylindrical frame implies that only the frequency zero and four components of $Z$ can enter these equations. Orthogonality is used on scalars after taking the Euclidean dot products; differentiation of the cylindrical frame preserves its frequency bookkeeping. At frequency zero $LZ=0$ forces the radial component to vanish, the vertical component to be constant, and the azimuthal component divided by $\rho$ to be constant. These are an axial translation and rotation. For any rigid $Z=KX+c$ with $K^\top=-K$, one has $dV^\top dZ+dZ^\top dV=-L(KV)$. Both exact stresses annihilate it. Consequently modes zero and all rigid additions cannot alter either cubic value.

Average a second-order solution over the reflections in the horizontal equator and in the initial $xz$ plane. Both preserve $X$ and $V$ equivariantly, hence preserve $-dV^\top dV$. This average leaves the cosine stress unchanged, since its weights and the original velocity transform by the trivial character under these two reflections. The sine companion vanishes on the averaged class by azimuthal reflection. Conversely, if any second-order choice allows both third-order stresses to vanish, then its reflection average has both equal to zero as well. Thus the existence of a compatible second-order choice is decided in this symmetric class. The only free part which can change the surviving scalar is a regular even radial solution $v$ of $\rho v''+15\rho''v=0$, corresponding to frequency four. If the even frequency-four kernel is absent, the cosine cubic value is independent of the second-order choice. If a regular fourth-mode kernel does exist, the second-order forcing must first satisfy its own null-space compatibility. An available homogeneous amplitude can change the cubic value exactly when its polarizing stress with $V$ is nonzero. A large residual in a truncated least-squares basis by itself proves none of these exact exclusions.

## A direct meridian solution for the particular zero and fourth harmonics

Put $c=-(\rho a'+3\rho'a)/4$. For the twofold field $V$ set
$$
 E_c=a'^2+c'^2,\quad E_s=a'^2/4,\quad H=9a^2/4+4c^2 .
$$
Writing the source as $-dV^\top dV$, its zero azimuthal $pp$ row demands $f_0=-H/(4\rho)$ and its $zz$ row gives $h'_0=-(E_c+E_s)/4-\rho'f'_0$. The zero azimuthal tangential component can be set to zero. At frequency four use
$$
 A=H/(4\rho),\qquad B=-(E_c-E_s)/4,\qquad D=(3aa'/2+2cc')/2 .
$$
Writing $f,q,h$ for the radial cosine, azimuthal sine and vertical cosine coefficients of this part of $W$, the three rows are $f+4q=A$, $\rho q'-\rho'(4f+q)-4h=D$, and $\rho'f'+h'=B$. At each regular pole the horizontal positive fifth Fourier power requires $f+q=O((1-z^2)^{5/2})$. Since $A=O((1-z^2)^{3/2})$, set $f=-A/3+w$, with $w$ in the ordinary regular fifth-order space. The remaining problem is
$$
 w''+15\frac{\rho''}{\rho}w
 =\frac43 A''+4\frac{\rho''}{\rho}A-\frac4\rho D'-\frac{16}\rho B .
$$
For a regular test $v$ the signed solution's weak equation is
$$
 \int(w'v'-15(\rho''/\rho)wv)
 =\tfrac43\int v'A'-4\int v(\rho''/\rho) A-4\int (v/\rho)'D+16\int vB/\rho .
$$
Then $q=(A-f)/4$ and $h=(\rho A'-\rho'A-4D-\rho f'-15\rho'f)/16$. Evaluating $h'$ from this formula on the actual stored particular field independently checks its last Gram row. Using $h'=B-\rho'f'$ as an inserted datum at this point would mask errors in the radial solve.

## Choosing a new fixed material from the one remaining scalar

For $v=z^2$, choose $U(v)$ as a cubic in the Bernstein basis with controls $b,b+(1-b)c_1,b+(1-b)c_2,1$ and $1/16\le b<1,\ 0\le c_1,c_2\le1$. The whole surface lies in the unit ball because $\rho^2+z^2\le1$; both poles belong to it, hence $D_0=2$ for every such profile. The derivative at the poles remains $P'(\pm1)=\mp2$ for $P=(1-z^2)U$. The linear quartic studied earlier is exactly $c_1=1/3,c_2=2/3$. Static design may change $b,c_1,c_2$ before freezing a new complete metric. Once frozen, neither the coefficients nor the actual first form may vary with physical time.

For each different trial $(c_1,c_2)$ the public numerical design brackets the lowest even frequency-two eigenvalue when a sign change exists, solves the frequency-four particular problem and resolves the surviving cubic stress on independent meridian rules. A sign change in the cubic is compared only across samples on a common resolved spectral branch: an intervening fourth-mode eigenvalue crossing zero can produce a pole of the inverse and thereby reverse its sign without a cubic root. A finite numerical residual or a finite lower bound on an observed Ritz gap is a design observation. They do not certify a continuum cubic zero. The chosen new tensor must still be held through real finite-position and reach tests. The quartic's already paid calibration, geometry and accepted controls remain attributed to their original material.
