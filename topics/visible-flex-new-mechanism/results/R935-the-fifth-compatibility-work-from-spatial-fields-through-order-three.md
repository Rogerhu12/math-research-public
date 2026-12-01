# A fifth compatibility work from spatial fields through order three

Consider a closed oriented smooth material sphere, an immersion $X$ and a two-dimensional space of first bendings $V(u)$, linear in the real parameter $u$. Suppose that $U_2(u),U_3(u)$ are homogeneous regular spatial fields of degrees two and three for which the metric of $X+V+U_2+U_3$ agrees with the fixed metric through degree three as an identity in $u$. Fix a unit parameter $w$ and put $V=V(w)$, $W=U_2(w)$, $U=U_3(w)$. Let $Z$ be any regular fourth-order field along this ray solving its fourth equation. Define
$$
{\cal L}_A B=dA^\top dB+dB^\top dA .
$$
The fifth Gram source, prior to solving the fifth position, is $\mathcal L_V Z+\mathcal L_W U$. The following procedure gives its pairing with the equilibrium stress of **each** first bending $V(e)$ using only $V,U_2,U_3$ and the corresponding parameter derivatives. The exact elliptic threefold sphere supplies the required polynomial families by the [all-phase fourth-order construction](R935-eight-regular-meridian-inverses-and-a-fourth-order-bending-of-one-exact-elliptic-sphere.md). The statement also applies to any single ray when only the self-pairing $e=w$ is needed.

## 1. The rotation field and its equilibrated stress

Put $F(t)=X+tV+t^2W+t^3U$ and
$$
 H_e(t)=V(e)+t\,D_eU_2(w)+t^2\,D_eU_3(w).
$$
Differentiating the three homogeneous metric identities with respect to the load gives $\mathcal L_{F(t)}H_e(t)=O(t^3)$. For $e=w$ the two factors in the last terms are $2W$ and $3U$. At each regular point there is a unique rotation vector $Y(t)$, modulo $t^3$, such that
$$
 dH_e(t)=Y(t)\mathbin{\times}dF(t)\pmod{t^3}.
$$
Indeed, for two independent tangents the map $y\mapsto(y\times F_1,y\times F_2)$ has rank three and maps onto the three-dimensional kernel of the symmetric tangential strain. One can obtain the coefficients through degree two by least squares. In any local orthonormal frame of a fixed auxiliary metric, invert the positive matrix $\sum_i(|F_i|^2I-F_iF_i^\top)$ against $\sum_i F_i\times (H_e)_i$. The polynomial jets agree in overlapping charts by uniqueness. The mixed spatial derivative of the displayed equation gives
$$
Y_1\times F_2-Y_2\times F_1=0\pmod{t^3}.
$$
Resolving in the two tangents and the normal proves that $Y_1,Y_2$ are tangential and the endomorphism $dY$ relative to $dF$ has trace zero, modulo $t^3$. All uses of formal differentiation here concern smooth spatial coefficients.

In positively oriented coordinates $(z,p)$ define the contravariant tensor density $\Sigma(t)$ by
$$
 Y_p=\Sigma^{zj} F_j,\qquad -Y_z=\Sigma^{pj}F_j\pmod{t^3}.
$$
The trace condition gives $\Sigma^{zp}=\Sigma^{pz}$. Equality of the mixed derivatives of $Y$ gives $\partial_i(\Sigma^{ij}F_j)=0$ coefficient by coefficient. This representation uses the oriented area symbol, so the density and its integral against a covariant tensor transform correctly across oriented coordinate changes. With $\Sigma(t)=S_0+t S_1+t^2 S_2$ and $\langle\cdot,\cdot\rangle$ denoting the integrated contraction, closure of the sphere gives, for every smooth $B$,
$$
\begin{aligned}
 \langle S_0,\mathcal L_X B\rangle&=0,\\
 \langle S_1,\mathcal L_X B\rangle+\langle S_0,\mathcal L_V B\rangle&=0,\\
 \langle S_2,\mathcal L_X B\rangle+\langle S_1,\mathcal L_V B\rangle+
 \langle S_0,\mathcal L_W B\rangle&=0.
\end{aligned}
$$
These identities use no actual time-dependent exact isometric immersion.

## 2. Elimination of the fourth spatial field

The third and fourth Gram equations are $\mathcal L_X U=-\mathcal L_V W$ and $\mathcal L_X Z=-\mathcal L_V U-dW^\top dW$. Use $B=Z$ in the first-order equilibrium identity and $B=U$ in the second-order one. The terms containing $\langle S_1,\mathcal L_V U\rangle$ cancel, giving
$$
\boxed{\quad\langle S_0,\mathcal L_V Z+\mathcal L_W U\rangle
=\langle S_1,dW^\top dW\rangle+\langle S_2,\mathcal L_V W\rangle.\quad}
$$
This identity concerns the same chosen lower-order fields and the same test component. In particular it proves independence from the choice of the fourth-order solution. An approximate third equation or an incompatible first phase requires its own error terms.

There is a useful strong form of the reduction on a closed surface. Write $g_t=dF^\top dF$, $\ell^j=(g_t^{-1})^{ji}F_i$ and, for a fixed symmetric covariant $M$, introduce the vector-valued one-form $C_i(t,M)=\ell^j M_{ij}$. Then
$$
 \langle\Sigma(t),M\rangle
 =\int (Y_p\cdot C_z-Y_z\cdot C_p)\,dz\,dp
 =\int Y(t)\cdot d C(t,M)\pmod{t^3}.
$$
At the compatible coefficients $g_t=g+O(t^4)$, so $\ell^j$ through order two is simply $g^{ji}(X_i+tV_i+t^2W_i)$. The inverse metric in this expression is the one fixed physical metric.

The second equality is Stokes' theorem. It can be applied on a smooth atlas, with no polar boundary term. Inserting $M=dW^\top dW$ for the degree-one coefficient and $M=\mathcal L_V W$ for the degree-two coefficient yields the boxed fifth work. Through these degrees, $dC$ uses at most the spatial second derivatives of $X,V,W$, and $Y$ uses at most the spatial first derivative of $D_eU_3(w)$. In particular a directed computation can avoid the full fourth field, the spatial second derivatives of the third field, and differentiation of a fitted fourth-order residual. It must still bound $U_3$ and its parameter derivative in the same gauges. For arbitrary $e$ these derivatives can be obtained by polarizing the specified homogeneous quadratic and cubic families.

## 3. Matching to the threefold circular work

For $X=(\rho\cos p,\rho\sin p,z)$ use the cylindrical frame $(e_r,e_p,e_z)$, and take the real first bending
$$
 V=(a\cos kp,-a\sin kp/k,c\cos kp),\qquad
 c=-[\rho a'+(k^2-1)\rho'a]/k^2,\qquad
 a''+(k^2-1)(\rho''/\rho)a=0.
$$
Solving the two cross-product equations gives
$$
 Y_r=-kc\sin(kp)/\rho,\quad Y_p^{\rm frame}=a'\cos(kp),\quad
 Y_z^{\rm frame}=(k-1/k)a\sin(kp)/\rho.
$$
Taking the spatial derivatives of this vector in its moving cylindrical frame gives
$$
 S_0^{zz}=(k^2-1)a\cos(kp)/\rho,\quad
 S_0^{zp}=-(k^2-1)(a'/\rho-a\rho'/\rho^2)\sin(kp)/k,\quad
 S_0^{pp}=(k^2-1)(\rho''/\rho)a\cos(kp)/\rho .
$$
Multiplication by $-k^2/[2(k^2-1)]$ gives the three scalar coefficients of the [existing meridian stress](R935-the-true-elliptic-threefold-cubic-and-two-fourth-order-spatial-continuations.md), counting the mixed component twice. For the physical positive-determinant image $X_L=LX$, $V_L=L^{-T}V$, the rotation is $LY/\det L$, since $(Lv)\times(Lw)=\det(L)L^{-T}(v\times w)$. Consequently the physical stress is $S_0/\det L$. Multiply the reduced physical pairing by $-k^2\det L/[2(k^2-1)]$ and use the identical angular projection normalization as the meridian work. The sine component follows by the same rotation of its first bending. This fixes both phase and sign when the reduced work is compared with earlier runs.

The reduction is exact for compatible coefficients. On a finite reconstruction the difference between the direct fourth-field projection and the reduced projection is an observable numerical defect; a rigorous fifth sign requires an interval covering the true reduced work.
