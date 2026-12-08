# The exterior radial Schur correction on the complete material sector

At the actual R580 rotation-locked \(P_{24}\) solution take all material angles \(0\le j\le354\). On each graded radial interval of length \(h\), or any subdivision thereof, let \(P\) comprise the polynomials of degree six with arbitrary values at both ends. Split each material field \(v+z\) by projecting its radial derivative on degrees zero through five and retaining its left endpoint. Then \(z\) vanishes at both endpoints, \(\int z' q=0\) for every angular-vector polynomial of degree at most five, and \(\|z\|\le h\|z'\|/11\) by the integrated Legendre estimate. Extension by zero on a subinterval preserves these moment conditions on its original graded panel. The published 2795 full-panel complement tests consequently give \(B(z,z)>.0998\|z'\|^2\) also on every subdivision. The norms use physical \(d\theta/(2\pi)\).

Write \(s=(t-t_0)/h\), \(\omega_j=3j\), \(N=1062\), \(T=h/11\), and \(Q\) for the complement of the radial \(L^2(0,1)\) projection through degree five. For any one of the seven trial basis functions \(b(s)\), the reference radial and tangential form has signed coefficients \(D,S,G,V\). Approximate each by \(C_0+(2s-1)C_1\) in time with its full retained angular polynomial. The code chooses the two endpoint centers as arbitrary dyadic approximants. On every original cubic cell it subtracts this affine polynomial, encloses the four cubic Bernstein coefficients, and sums their absolute angular coefficients with both signs. Add the actual signed bank errors and the R580 six-jet coefficient differences. This gives closed form multiplier errors \(e_D,e_S,e_G,e_V\). Multiplication between two material fields uses only angular moments through 708.

For \(k=0,1\), put \(t_0(s)=1,t_1(s)=2s-1\), and define four scalars
\[
 d_k=\|Q(t_k b')\|,\quad s_k=\|Q(t_k b)\|,\quad
 u_k=\left\|Q\int_0^s t_k b'\right\|,\quad
 v_k=\left\|Q\int_0^s t_k b\right\|.
\]
All squares are exact rational numbers, computed by polynomial integration and subtraction of the orthogonal Legendre coefficients. With \(|\cdot|\) denoting a uniform angular bound for each coefficient and its displayed angular derivatives, define
\[
\begin{split}
 A_0&=\sum_k[d_k|D_k|/h+u_k|\partial_\theta S_k|+h v_k|V_k|]
       +\|b'\|(e_D+T N e_S)/h+T\|b\| e_V,\\
 A_1&=\sum_k[(s_k+u_k)|S_k|+h v_k|\partial_\theta G_k|]
       +\|b\|(e_S+T N e_G),\\
 A_2&=\sum_k h v_k|G_k|.
\end{split}
\]
For any angular coefficient vector \(c\), its coupling to the omitted radial space is bounded by \(\sqrt{h}\|z'\|\sum_{i=0}^2 A_i\||\partial_\theta|^i c\|\). Indeed, in a weak pairing \(\int(P z'+H z)\), only \(Q(P-\int H)\) acts on \(z'\). The compressed angular product \(\partial_\theta(G\,\partial_\theta c)\) costs \(|G|\||\partial_\theta|^2c\|+|\partial_\theta G|\|\partial_\theta c\|\); the corresponding transpose mixed term has just one derivative. For the uncertain remainders use \(\|z_\theta\|\le TN\|z'\|\), with no angular derivative of a remainder. This proof applies to every radial correction and every coupled angular superposition.

Choose arbitrary positive dyadic weights \(w_{bi}\). For the seven complete coefficient vectors \(c_b\) the zero-end Schur loss is at most
\[
 \sum_{b,i}\frac{h\,(\sum_{a,k}w_{ak})\,A_{bi}^2}
 {.0998\,w_{bi}}\;\||\partial_\theta|^i c_b\|^2 .
\]
The checker returns the 21 diagonal multipliers with an outward roundoff allowance. The basis functions are the two linear endpoint shapes and \((L_b-L_{b-2})/(2b-1)\) for integrated Legendre orders \(2\le b\le6\), with shifted Legendre polynomials \(L_b(s)\). The low degrees of the primitive vanish exactly under \(Q\). Consequently the leading price for an affine or constant reference is confined to the last few radial coefficients, whose effects are subsequently eliminated by the full angular matrix. The optional mesh splitting uses a diagonal ratio only to select a grid. The inequality on the returned grid follows from the displayed formula for every accepted cell.

For the complete bordered weak equation, the two gauges vanish on \(z\). If \(L\) denotes the finite-to-complement field coupling and \(f\) the complement component of a parameter load, eliminating the complement replaces \(B_P\) by \(B_P-L^*B_Z^{-1}L\) and \(F_P\) by \(F_P-L^*B_Z^{-1}f\). In the symmetric dilation the two signed corrections can be written as the difference of two squared norms \(\|B_Z^{-1/2}(L u+ f a/\sqrt2)\|^2\) with opposite signs, for the two transformed field copies. The identical \(\|B_Z^{-1/2}fa/\sqrt2\|^2\) cancels. A final enclosure of the four scalar border entries must also include these load terms, the physical cap form and metric column, and the numerical factorization rounding.

[Angular and radial coefficient checker](r508_physical_material_integral/material_terminal_radial_complement.py) · [Graded complement coercivity and five wing forms](2026-12-08-e68bc6c3-R581-refined-positive-wing-comparison.md)
