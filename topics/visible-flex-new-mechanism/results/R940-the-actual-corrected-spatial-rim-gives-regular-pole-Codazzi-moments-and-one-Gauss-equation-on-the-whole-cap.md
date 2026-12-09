# The corrected spatial rim as boundary data for all polar Codazzi modes

Use meridian arclength $\ell$ directed from pole to rim, the actual registered circle angle $\theta$, and warped metric $d\ell^2+C^2 d\theta^2$. Let $e,T$ be its meridional and circular unit vectors and write the shape matrix as $(H+u,v;v,H-u)$. Keep the previous choice of physical normal at the rim. Reversing the meridional direction from inward to outward changes the sign of the mixed entry. Thus the input mean and deviator are $(a+c)/2$ and $(a-c)/2-i b$ from the actual corrected circle. The entire target warp includes the exact arclength replacement collar.

Take conformal radius $t$ with $dt/d\ell=t/C$ and $t=1$ at the rim. For $q=u+iv$ the two Codazzi equations give
$$
 (t^n C^2 q_n)'=t^n C^2(H_n'-nH_n/t)
$$
in complex angular Fourier mode $n$. In the regular Cartesian chart $H_n=O(t^{|n|})$ and $q_n=O(t^{|n+2|})$ for smooth fields. Thus modes $n\ge-1$ have one regular-pole boundary moment each. Modes $n\le-2$ are integrated from their actual rim values toward the pole. The constant polar limit at $n=-2$ allows a nonumbilic pole. For $n=1$ both signs have regular-pole moments coupled by the reality of $H$. The finite test retains even modes and reports the odd and imaginary boundary residuals, together with the full physical rim error after truncation.

For even $n\ge0$ the particular mean term $H_n(1)t^n$ satisfies $H_n'-nH_n/t=0$. Adding $d_n t^n(1-t^2)$ changes the plus-mode rim deviator by
$$
 -\frac{2d_n}{C(1)^2}\int_0^1 t^{2n+1} C(t)^2\,dt ,
$$
a strictly nonzero response. Other radial mean directions can consequently be corrected by this explicit scalar projection while preserving both their required rim mean and plus-mode Codazzi moment. Negative modes have their given rim values throughout the computation. This is a boundary-value representation on the whole disk, with remaining pointwise Gauss equation $H^2-|q|^2=K$. It supplies explicit tests of focal cost and of whether meridional integration returns one pole. The reconstructed world's angular derivative is checked against $CT$. Quadrature, shape truncation and radial reconstruction all carry their own numerical errors.
