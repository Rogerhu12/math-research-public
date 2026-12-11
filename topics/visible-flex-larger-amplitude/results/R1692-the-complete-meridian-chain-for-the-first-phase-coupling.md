# R1692. One chain of entire meridian solves gives the first nonlinear phase coupling

**Status: proved.** On an equal-parity, positively supported two-mode rotational sphere of [R1680](R1680-two-shared-meridian-controls-for-independent-phases.md) with $m=2k$, the first possible relative-phase coefficient is computable by $k-2$ *linear* meridional solves and one scalar integral. These solves propagate the full Cartesian Gram equations on the whole physical meridian. They need neither numerical radial differentiation of lower-order solved fields nor a choice of a nonrotational static metric. Sectors $4,6,\ldots,m-2$ in the parity under consideration must be nonresonant, as can be arranged simultaneously on the reference of [R1690](R1690-a-single-thick-sphere-with-a-global-complementary-strain-inverse.md). If an additional one is resonant, its range condition occurs earlier and is retained. A numerical value obtained by this procedure pertains only to its particular material input.

Use the cylindrical frame and whole-meridian coordinates of R1680. For a complex angular coefficient $Y=(a,v,d)e^{ijq}$ define world-frame angular differentiation in components by $D_jY=(ij\,a-v,ij\,v+a,ij\,d)$. All dot products in the following complex coefficient equations are **bilinear**, as prescribed by multiplying the real Cartesian Gram expressions before extracting their Fourier coefficients.

Expand formally in the complex amplitude $z$ of the order-two field and its conjugate. At degree $n$, only $z^n$ contributes to angular weight $2n$ in the calculation of the high-row monomial $z^k$. Terms carrying $\bar z$, the independent high amplitude, or positive-degree rotational static corrections do not enter this top monomial when all other amplitudes are formally set to zero. The degree-one cylindrical coefficient is the genuine order-two bending. Give all higher subresonant sectors their unique regular even radial solution. Denote the coefficients by $Y_n$, $U_n=Y_n'$, $V_n=D_{2n}Y_n$. The right hand side for $Y_n$ is
$$
 e_n=-\sum_{p=1}^{n-1}U_p\cdot U_{n-p},\qquad
 f_n=-\sum_{p=1}^{n-1}U_p\cdot V_{n-p},\qquad
 \ell_n=-\sum_{p=1}^{n-1}V_p\cdot V_{n-p}.
$$
Thus $\ell_n'$ is directly available using $V_p'=D_{2p}U_p$, including the derivative of the moving Cartesian frame. With $j=2n$, put $a=r h$, $k_n=h-\ell_n/(2r^2)$ and $b_n=k_n'+ij f_n/r^2$. The actual three linear rows of R1690 give
$$
 k_n'=b_n-ij f_n/r^2,\qquad
 b_n'=-j^2Q k_n-A_n,\qquad A_n={j^2(e_n+Q\ell_n)\over 2r^2},
$$
and reconstruct $v=-r k_n/(ij)$ and $Ld=uh-b_n/j^2$. The ordinary differentiated transverse and longitudinal rows now give $U_n$: use $h'=b_n-ij f_n/r^2+(\ell_n/r^2)'/2$, differentiate $a,v$ once, and use $d'=(e_n/2-r'a')/z'$. In a reflected real normalized sector $f_n=i r^2 s_n$ with $s_n$ real, while $e_n,\ell_n$ are real.

For this parity the two scalar boundary conditions are the Neumann waist and polar regularity. Let $l,r_*$ solve the homogeneous $j$ equation with the left Neumann condition and right decaying polar condition, respectively, and let $W=l r_*'-l' r_*$. For $W\ne0$ write
$$
 I_L(x)=\int_0^x (l A_n+j l's_n)\,dy,\qquad
 I_R(x)=\int_x^\infty (r_* A_n+j r_*'s_n)\,dy .
$$
Then
$$
 k_n=-{r_*I_L+l I_R\over W},\qquad
 b_n=-{r_*' I_L+l'I_R\over W}.
$$
Indeed the Green kernel of $-\partial_x^2-j^2Q$ is $-l(x_<)r_*(x_>)/W$. Integration by parts on the source $A_n-js_n'$ gives the displayed integrals. The boundary term at zero vanishes by meridian reflection and the decaying solution kills the far boundary term. Differentiation of the formulas gives exactly the preceding first-order system. The growing left solution need only be integrated up to finite $x$ in $I_L$. Regularity follows alternatively by solving the whole smooth forced Cartesian equation on the subresonant sector, as in R1690. For constant tails the prescribed regular fields give the convergence of $I_R$ and termwise integration by parts; equivalently use the exact local polar subtraction before passing to infinity.

At $j=m$ the necessary and sufficient range condition for this monomial is
$$
 \Gamma=\int_0^\infty \left(h_m A_k+m h_m's_k\right)\,dx=0 .
$$
A common nonzero choice of normalization for the low field, the high eigenfunction and its test functional can rescale this coefficient but cannot change its vanishing. This is the high equation component of the first phase term in R1680. With the orthonormal scalar-action normalization of that result, the low partner is the other derivative of the same reduced-action monomial. Computing $\Gamma$ suffices for that *first* phase condition. Even an exactly vanishing $\Gamma$ leaves higher resonances and finite convergence to be proved.
