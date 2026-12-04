# Two trial energies test both angular markings against every rotational annular metric

**Proved.** Let $I$ be the induced metric on a compact oriented annulus. Retain a degree-one angular label $v$ on each of its two boundary circles. The constants used to mark the two circles may be chosen independently. For an original parameter rectangle $[0,1]\times\mathbb S^1$, use increasing $x$ from the first circle to the second and the orientation $dx\wedge dv$. Write
$$
 A=\sqrt{\det I}\,I^{-1},\qquad E_I(b)=\int (db)^T A\,db\,dx\,dv .
$$
A trial angle $a$ has degree one, so its lift is $v$ plus a periodic function. A real trial function $h$ may vary on each boundary and must satisfy
$$
 (2\pi)^{-1}\int_0^{2\pi}\big[h(1,v)-h(0,v)\big]dv=1.
$$
If a material diffeomorphism carries a rotational metric $g$ to the same annulus, respects the indicated two boundary labels up to constant phases, and satisfies $(1-\varepsilon)g\le I\le(1+\varepsilon)g$ at every point for $0\le\varepsilon<1$, then **every** pair of trials satisfies
$$
 E_I(h) E_I(a)\ \ge\ 4\pi^2(1-\varepsilon^2).
 \tag{1}
$$
In particular, two explicit trials with rigorous energy upper bounds $e_h,e_a$ and $e_he_a<4\pi^2$ force $\varepsilon\ge\sqrt{1-e_he_a/(4\pi^2)}$. The same two trials test every positive radial lapse, every positive circumferential radius and every conformal length, including limits of registrations satisfying these boundary conditions.

## Proof

Pull $g$ back to the original coordinates, and put $A_0=\sqrt{\det g}\,g^{-1}$. Its canonical angular coordinate $U$ equals $v$ plus a constant on each physical boundary. The form $dU$ minimizes the $A_0$ energy amongst all degree-one angles, with free boundary values. In rotational coordinates this follows by integrating the angular derivative of any periodic variation around each circle. In particular
$$
 \langle dU,da\rangle_0=\|dU\|_0^2 ,
$$
where the subscript denotes the energy inner product given by $A_0$. The positive multiplication operator $B=A_0^{-1}A$ is self-adjoint in this Hilbert space. Its spectrum lies in $[1/k,k]$, $k=\sqrt{(1+\varepsilon)/(1-\varepsilon)}$. This uses the two eigenvalues of $I$ relative to $g$ and the square root of their determinant.

Cauchy–Schwarz gives $\|dU\|_0^4\le E_I(a)\langle dU,B^{-1}dU\rangle_0$. For a unit vector $p$ the spectral bound gives $B+B^{-1}\le(k+1/k)\,\mathrm{Id}$: the scalar inequality holds on the entire spectral interval. By the arithmetic-geometric mean inequality
$$
 \langle p,Bp\rangle_0\langle p,B^{-1}p\rangle_0\le (k+1/k)^2/4=1/(1-\varepsilon^2).
$$
With $p=dU/\|dU\|_0$ this proves $E_I(U)\le E_I(a)/(1-\varepsilon^2)$. Stokes' theorem gives $\int dh\wedge dU=2\pi$, since the restriction of $dU$ to each boundary is $dv$. In oriented coordinates $\det A=1$, so $|dh\wedge dU|$ is bounded by the product of the two pointwise $A$ norms times $dx\,dv$. Integration proves (1). The test extends to finite-energy angles and trial functions with the stated traces by approximation.

## Computing and bounding the two trials

One energy solve uses periodic variations of $a$, including free values at both ends. A different solve minimizes the energy of $h$ while retaining each boundary mean and permitting all nonconstant boundary Fourier modes to move. Fixing both means to zero and one removes one harmless constant. Each finite trial is admissible on the continuous annulus. Its actual energy needs a separate upper bound. For a smooth family of surfaces and fixed trial functions its derivative is $\int(db)^T\dot A\,db$. At a stationary Galerkin trial, the coefficient derivative pairs to zero when quadrature is held fixed. These formulas permit the marked discrepancy to guide a physical displacement.

For an integration cell let $D$ be the $3\times2$ true position derivative, $D_0$ its chosen constant approximation, $I_0=D_0^TD_0>0$ and $A_*=\sqrt{\det I_0}I_0^{-1}$. If the entire cell satisfies $\|(D-D_0)I_0^{-1/2}\|_{\rm op}\le d<1$, the induced singular values relative to $I_0$ lie in $[1-d,1+d]$. Thus $A\le[(1+d)/(1-d)]A_*$. If $db$ differs from a constant covector $w$ by at most $e$ in the $A_*$ norm everywhere on the cell, its energy there is bounded by
$$
 |\mathrm{cell}|\,\frac{1+d}{1-d}\big(\|w\|_{A_*}+e\big)^2.
$$
Summing such upper bounds for each of the two trials permits a directed application of (1). Two sampled energies alone provide a numerical test. Equation (1) uses the marked boundary circles of a rotational target; it imposes no such condition on a general metric without that symmetry.

[Three-mark conformal transport on a closed sphere](R938-conformal-transport-of-the-common-labelled-signed-curvature-measure.md).

## An integral of a small squared residual

For any scalar $\lambda>0$, put $J(p_x,p_v)=(-p_v,p_x)$. The identity $AJA=J$ gives
$$
 \lambda^2 E_I(h)+\lambda^{-2}E_I(a)
 =2\int_{\partial M}h\, da+\int_M\|\lambda^{-1}da-\lambda JA\,dh\|_A^2\,dx\,dv.
$$
The boundary form uses the upper rim with positive angular orientation and the lower with negative angular orientation. A trial with boundary coefficients $h=H_0+\sum(H_c\cos kv+H_s\sin kv)$, $a=v+A_0+\sum(A_c\cos kv+A_s\sin kv)$ gives each circular integral divided by $2\pi$ as $H_0+\tfrac12\sum k(H_c A_s-H_s A_c)$. For rational finite coefficients this boundary term is exact in units of $2\pi$.

On an integration cell use $D_0,A_*,d$ from the preceding section; write $c=(1+d)/(1-d)$. Let $p,q$ be constant approximations to $dh,da$, with cellwide errors bounded by $e_h,e_a$ in the $A_*$ norm. Then the residual integral on this cell is at most
$$
 |\mathrm{cell}|\,c\left(\|\lambda^{-1}q-\lambda JA_*p\|_{A_*}
       +e_a/\lambda+\lambda e_h+\lambda(c-1)(\|p\|_{A_*}+e_h)\right)^2 .
$$
Indeed $A_*^{1/2}J A_*^{1/2}=J$, and $A_*^{-1/2}AA_*^{-1/2}$ has spectrum in $[1/c,c]$. The first identity makes $JA_*$ an isometry in the $A_*$ norm. The second bounds the norm of $J(A-A_*)$ by $c-1$. Thus relatively large real energies need only be integrated separately when that is advantageous. If the exact boundary contribution and all squared residual upper bounds give a sum $S<4\pi$, inequality (1) implies $\varepsilon\ge\sqrt{1-(S/(4\pi))^2}$ by arithmetic-geometric mean.
