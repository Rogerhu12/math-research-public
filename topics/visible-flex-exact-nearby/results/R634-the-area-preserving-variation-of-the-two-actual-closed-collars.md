# An exact variation and the missing boundary condition on the two physical Gauss disks

Work up to a strictly positive cut within each [complete actual parallel filling](R634-the-true-normal-and-parallel-tangent-frames-fill-both-entire-caps.md). The normal map $G$ is a diffeomorphism onto a unit-spherical region $\Omega$ with the actual data unchanged on an outer collar. Use $Jv=n\times v$, $L$ the parallel tangent isometry, $T=-L^{-1}dG$, $\alpha=L$, $d\alpha=\tau G\,dA$. Put in spherical coordinates
$$
 R=LTL^{-1},\quad W=R^{-1},\quad C=\operatorname{cof}W,\quad w=W_{12}-W_{21}=\tau/K .
$$
Here $w$ denotes the skew scalar only, $C$ is the determinant derivative for Frobenius pairing, $C^\top=\operatorname{adj}W$. The first two calculations require no positivity of the symmetric part of $T$.

## Exact variations fixing an entire collar

Postcompose $G$ with the flow of $X_h=J\nabla h$ for an odd dihedral compactly supported Hamiltonian $h$ on the spherical disk. These are area-preserving equivariant changes fixing a whole collar. Conversely such infinitesimal changes are all obtained this way since the contraction of the area form is closed on a disk and the primitive can be taken zero on the collar. Put $B_h=\nabla^2 h+hI$. The derivatives at fixed material points are
$$
 \dot G=\omega\times G,\qquad \dot L=\omega\times L,\qquad
 \omega=-(\nabla h+hn)\circ G,\qquad
 \dot T=J_M L^{-1}B_h L T,\qquad \dot\tau=\operatorname{tr}(B_h R),
 \tag{1}
$$
where $J_M=L^{-1}JL$. Indeed the ambient derivative of $\nabla h+hn$ is $B_h$ by cancellation of its two normal components. Thus $d\omega=-B_h dG$ has zero normal component. This preserves the parallel connection to first order, gives the prescribed normal velocity and vanishes on the collar, proving the frame formula by uniqueness. Differentiate $dG=-LT$ and use $(J_M A)_{21}-(J_M A)_{12}=\operatorname{tr} A$ to get the last two formulas.

Consequently $\dot\tau\,dA=(C:B_h)\,d\Omega$. In normal coordinates $\alpha=-W\,dn$. Its zero tangential curl means $\nabla_i W_{aj}=\nabla_j W_{ai}$. This gives zero row divergence of $C$ even without symmetry. Thus
$$
 \mathcal Lh=C:B_h=\operatorname{div}(C^\top\nabla h)+(\operatorname{tr} C)h .
 \tag{2}
$$

## A primitive on the space of fillings

Set
$$
 \mathcal A=-\int_M\operatorname{tr}T\,dA=-\int_\Omega\operatorname{tr}W\,d\Omega ,
$$
where $M$ here denotes the disk. The second equality follows by $\det R=K$. Then
$$
 D_h\mathcal A=\int_\Omega h w\,d\Omega=\int_M h(G)\tau\,dA .
 \tag{3}
$$
By (1) the variation of the positive trace integral is
$$
 \int_\Omega\operatorname{tr}(\operatorname{adj} W\,J B_h)\,d\Omega
 =-\int_\Omega\operatorname{tr}(WJ B_h)\,d\Omega
$$
because $\operatorname{adj} W\,J=JW^\top=-(WJ)^\top$. For $W$ with rows $(a,b),(c,d)$ the rows of $WJ$ are $(b,-a),(d,-c)$, divergence free by column differentiation. The Hessian integrates to zero and $\operatorname{tr}(WJ)=w$. This proves (3).

The scalar $w$ is smooth, compactly supported and odd. Hence $h=w$ yields derivative $\int w^2\,d\Omega$. Every stationary point gives an exact immersion by closure of the vector one-form and conversely. This variation is admissible at the particular filling being tested and can be summed over the two disks with the whole measured body fixed.

## Infinitesimal solvability on a reflection sector

Suppose the symmetric part of $T$ is positive definite throughout the fixed strictly positive compact disk. This is an extra assumption at a general filling, automatic at an exact solution with the actual collar sign. Then $C_s$ is positive definite since $C^\top=R/K$. The odd dihedral Dirichlet problem for (2) is an isomorphism from $C^{r+2,\beta}$ with zero trace to $C^{r,\beta}$ for integers $r\ge0$ and $0<\beta<1$.

Indeed each reflection sector lies in a longitude interval of width $\pi/3$ from its own pole, avoiding the antipode by a positive angle. A linear spherical harmonic $\phi=b\cdot n$ is strictly positive on its closure. Use the horizontal bisector plus a sufficiently small positive component towards the selected pole. On the region where the vertical component can hurt the horizontal term has a strictly positive lower bound. Since $B_\phi=0$, division by $\phi$ removes the zeroth order coefficient. The maximum principle gives zero kernel by the zero boundary values on both mirrors and the rim. For surjectivity homotope $C$ linearly to $I$ preserving equivariance, ellipticity and this kernel proof. At $I$ use the same test on $\Delta+2s$ for $0\le s\le1$, for which $\phi$ is a positive supersolution. Fredholm theory on the full smooth disk with the symmetry projection gives index zero as for the Dirichlet Laplacian. No corner regularity estimate is required.

For a smooth compact interior odd source $f$, let $h$ solve $\mathcal L h=f$ with zero trace. The following are equivalent.

1. A variation preserving an entire collar produces $K(f\circ G)$ as the variation of $\tau$.
2. $\partial_\nu h=0$ on the rim.
3. $\int_\Omega f v\,d\Omega=0$ for every smooth odd solution of $\mathcal L^* v=\operatorname{div}(C\nabla v)+\operatorname{tr}(C)v=0$ with unrestricted boundary value.

Indeed the first means $h$ is compactly supported by Dirichlet uniqueness. The second implies this by extension by zero and elliptic unique continuation on a collar. The odd adjoint Dirichlet problem has the same invertibility by index zero and duality. Thus arbitrary smooth odd rim values occur for $v$. The Green pairing is $\int_{\partial\Omega}v(\nu^\top C\nu)\partial_\nu h\,ds$ with strictly positive even weight, proving the equivalence. In particular $f=-w$ requests cancellation of the entire current skew part to first order. Even cancellation of the [individual sector vector integrals](R634-common-spatial-poles-for-all-reflection-meridians-of-the-two-true-fillings.md) supplies only selected tests.

At a stationary point $C=C_s$ and the second variation is strictly negative on nonzero compactly supported odd generators. The differentiated weight in (3) drops out against zero skew and the sector identity is
$$
 \int h\mathcal Lh\,d\Omega
 =-\int\phi^2\langle C\nabla(h/\phi),\nabla(h/\phi)\rangle\,d\Omega
$$
by testing $\mathcal L\phi=0$ against $h^2/\phi$. Neither attainment of a maximum among smooth fixed-collar fillings nor full adjoint compatibility at a nonstationary filling follows.
