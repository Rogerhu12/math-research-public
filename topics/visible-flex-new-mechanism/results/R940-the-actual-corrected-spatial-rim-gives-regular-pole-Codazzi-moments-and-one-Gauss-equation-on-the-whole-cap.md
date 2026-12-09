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


## Moment trial on the actual twelve-step comparison field

Native 48383325024/J148586968902, artifact 16324473880 SHA-256 7fe1da2fb7cbc8317b1a7edaf2f8467b290196009cd8b59fdb8953c0913c2eae, solved for 35 real free mean coefficients. On the independent $191\times256$ table the Gauss peak was 1.576286 and the RMS 0.324927. The true boundary mean and deviator suffered truncation errors 0.042552 and 0.049307. The reconstructed pole enclosed radius was 1.485317, and angular differentiation of the actual reconstructed positions differed from the requested circular tangent by 4.099643. Thus this field fails the Gauss, focal and single-pole tests.

For the next complete boundary problem use $Q=e^{2i\theta}q$ and $L=\log(C/t)$. In the regular Cartesian disk with $z=x+iy$, the Codazzi pair is the one complex equation
$$
 (\partial_x-i\partial_y)Q+2(\partial_x-i\partial_y)L\,Q
 =(\partial_x+i\partial_y)H .
$$
All three Cartesian real fields are smooth at the pole. Extend each measured rim component by its harmonic disk extension, then add smooth Cartesian cubic splines multiplied by $1-x^2-y^2$. Add $(1-t^2)^3P_j(2t^2-1)$ to $L$; these corrections release the entire interior conformal metric while preserving the fixed value and first two derivatives at the rim. The actual Gauss equation is $H^2-|Q|^2=-e^{-2L}\Delta L$. The sparse differential includes derivatives with respect to each of the three shape functions and the free radial metric. Boundary truncation, actual radial-frame reconstruction, independent Gauss/Codazzi residuals and the common-pole defect are checked separately.
