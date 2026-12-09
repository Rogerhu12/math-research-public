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


The 2048-sample full-rim Cartesian solve returned an independent rim mean discrepancy $4.322\cdot10^{-7}$ and deviator discrepancy $4.679\cdot10^{-7}$. The three shape fields and eleven free radial metric coefficients together had a tested Jacobian error $9.31\cdot10^{-10}$. On the independent $103\times212$ mesh the Gauss RMS fell to $0.216600$ and the Codazzi RMS was $0.080226$. Their peaks were still $0.858661$ and $2.644669$, and the focal price was 1.035140. Near $t=0.003$ the radius needed to enclose the physical reconstructed circle was 1.479180. Native 48384405274/J148590819821, artifact 16324784846, SHA-256 bb1497b78b3e52dae536142b9acde42b44f1426914dcfe115d8b6b5d97ab3fa6. The endpoint satisfies neither the physical pole condition nor exact Gauss–Codazzi.

A subsequent physical variation includes all world positions at the pole. In each meridian step use the finite frame rotation $\exp[\omega]_\times$ with $\omega=\Delta\ell\,(v,-H-u,0)$ and midpoint position increment $\Delta\ell\,E_{\rm mid}$. The spatial axial response to a body increment is $\det(R)R\,J_l(\omega)\,\delta\omega$, where the orientation sign accommodates the prescribed normal. The weak angular equations at each retained latitude are $\int (\psi' X+C\psi T)\,d\theta=0$. Their derivatives include the physical frame, position and free warp. These conditions and the variance of all initial-phase pole positions constrain whole meridians through their actual finite spatial returns.

## Coupled global return on the released radial metric

Native 48385071777/J148593207948, artifact 16323643873 (1,098,993 B, SHA-256 924f46221358da71c6554e70c015b46466145085d3968a17d8262d9c4cb54ffd), differentiated every radial position and frame return from the unchanged true rim. The directional error of the complete global return derivative was $5.627\cdot10^{-9}$. On the working mesh successive closure weights $7,21,52$ reduced the pole radius from $1.483826$ to $0.109834,0.055811,0.043219$. The independent $91\times160$ reconstruction gave pole radius $0.098255$, maximum weak angular return $0.120038$, Gauss RMS $0.178694$, Codazzi RMS $0.081642$ and focal price $0.979035$. Its Gauss and Codazzi peaks were $0.760819$ and $2.767934$. The largest conformal log factor change was $1.037574$. This substantial change of the comparison metric and shape fields still leaves open the actual common-pole and pointwise compatibility requirements.

The full saved meridians and frames now supply independent Cartesian world-position and tangent fitting directions. Native entry ad4ee661 reconstructs them on the actual wider-band cap through a clamped Cartesian disk, with the world value and first two derivatives frozen throughout the open negative collar. Each resulting cap has a single regular pole by its spatial definition. The new physical pullback Gram, actual target curvature, diameter and both signs of normal-ball contact are separately priced.
