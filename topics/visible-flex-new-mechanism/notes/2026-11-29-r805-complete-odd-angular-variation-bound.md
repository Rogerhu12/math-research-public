# R805 supplementary bound for a general moving transverse centre

Use the fixed material angle \(\sigma\in\mathbb R/P\mathbb Z\) of R743/R750, and centre the physical transverse coordinates at the marked phase centre. For any actual \(C^1\) position \(F\) on that full circle, define
$$
 G(\ell,\sigma)=\tfrac12\{F(\ell,\sigma)+JF(\ell,\sigma+P/2)\},\qquad
 D(\ell,\sigma)=\tfrac12\{F(\ell,\sigma)-JF(\ell,\sigma+P/2)\},\qquad J=\operatorname{diag}(1,-1,-1).
$$
These definitions work whether or not the deformed circle has this symmetry. The fixed-material average \(d(\ell)=P^{-1}\int_0^P D(\ell,\sigma)\,d\sigma\) is transverse since the axial component of \(D\) is half-antiperiodic. Its transverse coordinates are precisely the displacement of the material-average circle centre from the marked centre. Differentiate this average in the original material parameter. The separate arclength-weighted integrals below use the actual source \(h\).

On the R805 slice \(\ell_*=.150\), put \(A=G_\ell\), \(B=G_\sigma\), \(H=\int h\,d\sigma\). If the continuous normalized Gram defect is at most \(\eta\), each pulled-back material half has radial and angular speeds at most \(\sqrt{1+\eta}\) and \(h\sqrt{1+\eta}\). Averaging or subtracting the two physical halves gives
$$
 |A|,\ |D_\ell|,\ |d'|\le\sqrt{1+\eta},\qquad |B|\le h\sqrt{1+\eta},\qquad
 |A\cdot D_\sigma+B\cdot D_\ell|\le\eta h .
$$
The last inequality uses half the difference of the two actual mixed Gram entries in the source-orthogonal chart. The full actual \(F=G+D\) satisfies at each original angle
$$
 d'\cdot F_\sigma
 =(A\cdot D_\sigma+B\cdot D_\ell)
 +B\cdot(d'-D_\ell)+(d'-A)\cdot D_\sigma .
$$
When \(d'\ne0\), the projected circle in direction \(a=d'/|d'|\) has total variation at least twice its width \(W_a\), by integrating on the two arcs between its extrema. For
$$
 R=H^{-1}\int h\,|D_\ell-d'|\,d\sigma,\qquad S=H^{-1}\int |D_\sigma|\,d\sigma
$$
the triangle inequality and \(|d'-A|\le2\sqrt{1+\eta}\) give
$$
 R+2S\ \ge\ \frac{2W_a|d'|/H-\eta}{\sqrt{1+\eta}} .
$$
Using the four original hard square points and their actual radial paths in R805, \(W_a>.19999,\ H<6.92\) for \(0\le\eta\le10^{-6}\). Thus \(R+2S>.0577|d'|-\eta\) when \(|d'|>0\); for \(d'=0\) the nonnegative left side suffices. For instance if \(|d'|\ge.20\), then \(R+2S>.0115\). All terms concern the actual deformation, and both effects, angular variation and radial velocity depending on angle, can pay this necessary cost. Sampling an angular average on the numerical field measures the corresponding finite quantity and does not certify a continuous bound. This consequence does not change the R805 position, signed quadratic selection or full physical operator.
