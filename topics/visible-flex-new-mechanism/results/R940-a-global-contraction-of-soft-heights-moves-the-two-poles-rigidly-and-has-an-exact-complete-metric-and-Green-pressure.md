# A complete soft-height variation with a fixed circular seat and moving rigid pole regions

Let \(F\) be an oriented \(C^2\) reflective sphere with waist \(|Y|\le H\). Choose a nonnegative \(C^2\) function \(B\) supported in \((H,Y_*)\) and let
\[
\Psi_t(y)=y-t\,\mathrm{sign}(y)\int_0^{|y|}B(u)\,du,\qquad T_t(x,y,z)=(x,\Psi_t(y),z).
\]
For \(0\le t\|B\|_\infty<1\), \(T_t\) is a global diffeomorphism, 1-Lipschitz in world distance. Thus the diameter of the whole occupied solid cannot increase. Every point in either pole region \(|Y|\ge Y_*\) undergoes one rigid translation on its side, so the entire metric and principal curvatures there are identical. All material derivatives on the waist agree exactly at all these times. The intermediate material changes by the actual diffeomorphism and needs its own reach and metric evaluation.

Write \(s=\Psi'_t,\ s'=\Psi''_t,\ v_i=\partial_iY\), let \(\sigma=\sqrt{\det G}\), \(A=\sigma G^{-1}\), \(m=v^TG^{-1}v\), and \(c=s^2-1\). Then
\[
G'=G+c\,vv^T,\qquad
\sigma'=\sigma\sqrt{1+cm},\qquad
A'=\sqrt{1+cm}\left(A-\frac{c}{\sigma(1+cm)}(Av)(Av)^T\right).
\]
These are exact for the whole finite step, in every chart. With \(l=|(N_x,N_y/s,N_z)|\), the oriented normal is \(N'=(N_x,N_y/s,N_z)/l\) and for the convention \(b_{ij}=N\cdot F_{ij}\) the second fundamental form is
\[
 b'_{ij}=\big(b_{ij}+N_y s'v_i v_j/s\big)/l .
\]
In particular any geometric criterion that uses both focal pencils and a whole-world support condition can be recomputed without changing or refitting the underlying analytic chart. For a price with physical world shape load \(M\) (pairing with an ambient velocity gradient) the first derivative is exactly \(-\int M_{yy} B(|Y|)\). A common combination of several such nonnegative \(B\)'s therefore comes from the true whole pressure and can be tested at a finite scale on the fully changed tensor.

A boundary-to-interior condition follows for an embedded, centrally symmetric compact sphere. Suppose \(D=2\max|F|\), \(r=D/10>0\), \(|\kappa_i|\le1/r\), and there is one diagonal positive \(A_0\) with strict whole support \(N\cdot A_0(F-rN)>0\). Suppose all diameter maximizers are in \(|Y|>Y_*>0\), the total integral of \(B\) is positive, and all points where some \(|\kappa_i|=1/r\) are outside the **closed** taper support \(\{|Y|\in\mathrm{supp}\,B\}\). For all sufficiently small positive \(t\), the transformed diameter decreases strictly. Indeed on a common neighborhood of the maximal set the decrease of \(|F|^2\) has a uniform positive first-order coefficient \(2|Y|\int B\); on the compact complement there is a gap. On a common neighborhood of the initial focal contacts both the metric and shape operator are unchanged by a rigid height translation. The strictly decreased radius \(r_t=D_t/10\) thus leaves strict focal reserve there, and compactness controls the remainder under this \(C^2\) variation. The signed support stays strictly positive by compactness. The [single linear-flow theorem](R940-one-positive-linear-ray-field-and-the-focal-bound-can-certify-all-nonlocal-offsets-of-a-closed-sphere.md) gives a tube of radius strictly greater than \(r_t\). This is a condition on all contacts of a genuine continuous sphere. The currently isolated finite high and side contacts do not verify its hypotheses.

The numerical implementation uses seven cubic bump densities in the physical height variable. Each unit coefficient is normalized to one total translation above its support. Current fitted trials preserve a strict core down to height 1.12, and have reached the constant upper translation above 3.02. Their matrices and trial evaluation use the exact finite formulas above. [Complete physical implementation](../scripts/r940_reprice_a_global_vertical_contraction_by_the_exact_rank_one_change_of_the_complete_surface_metric.py)

