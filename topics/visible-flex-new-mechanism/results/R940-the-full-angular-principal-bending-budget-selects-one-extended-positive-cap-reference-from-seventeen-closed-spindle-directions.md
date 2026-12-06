# Principal-curvature and marked-displacement budgets of the actual first closed mode

**Analytic statement.** Take the fixed surface of revolution $X(z,\phi)=(R(z)e_r,z)$ with $R>0$ away from its poles. Write $p=R'$, $w=\sqrt{1+p^2}$, and choose the outward normal $(e_r-p e_z)/w$ with second form $N\cdot D^2X$. The source unit meridional and circular principal directions have signed curvatures $R''/w^3$ and $-1/(Rw)$.

For the real infinitesimal material mode $n=2$ use
\[
 V=u(z)\cos(n\phi)e_r+v(z)\sin(n\phi)e_\phi+h(z)\cos(n\phi)e_z .
\]
The linearized common metric gives $v=-u/n$, $h'=-pu'$, $Ru'=(1-n^2)pu-n^2h$, and hence $Ru''=(1-n^2)R''u$. In the fixed material orthonormal frame the complete first variation of the signed shape form is
\[
 \dot S=\begin{pmatrix}
 a\cos(n\phi)&b\sin(n\phi)\\ b\sin(n\phi)&c\cos(n\phi)
 \end{pmatrix},\quad
 a=\frac{(1-n^2)R''u}{Rw},\quad
 b=(n-1/n)\left(-\frac{u'}R+\frac{pu}{R^2}\right),\quad
 c=\frac{(1-n^2)wu}{R^2}.
\]
Indeed, $\dot N\cdot X_i=-N\cdot V_i$. Using this identity in $\dot N\cdot X_{ij}+N\cdot V_{ij}$ cancels the derivative of the initial normal in each slot. The three displayed infinitesimal metric identities give the stated coefficients. The material orthonormalizer has zero variation of its Gram to first order, so a multiplicity of the principal curvatures causes no division by their gap.

For a prescribed curvature limit $B$ with both $BI\pm S$ positive definite, scale the three coefficients of $\dot S$ by these two positive diagonal matrices, separately using their inverse square roots in the two slots. Write $a,b,c$ temporarily for one such scaled triple. The squared worst absolute eigenvalue over all azimuths is
\[
 \max_{0\le s\le1}\left\{[as+c(1-s)]^2+4b^2s(1-s)\right\}.
\]
For a tangent unit vector with squared first component $s$, maximize its Rayleigh quotient first over $n\phi$; the cosine and sine terms give the displayed Euclidean norm. The endpoint values and a possible interior maximum of one quadratic supply the exact angular maximum. Reciprocal of the larger of the two signed budgets, minimized over radial stations, is the allowed amplitude for the *linearized* curvature matrix at those stations and all physical azimuths. The term of order two and beyond in a finite bending has not been constrained by this calculation.

The exact angular maximum of the speed is $\sqrt{u^2+h^2}$, since $|v|\le|u|$. The signed radial support has first variation $[(u-ph)-(Rp+z)u']\cos(n\phi)/w$, obtained by differentiating $N\cdot X$. Applying its lower limit $r$ gives one more scalar linearized budget. At the axisymmetric waist $u=1,h=0,R'=0$, the meridional rate alone is $(1-n^2)R''(0)/R(0)$.

| Family | Aspect | Waist perturbation or cap bulge, skew | Linearized focal amplitude | Linearized support amplitude | Maximum material speed | Predicted fraction of required displacement |
|---|---:|---|---:|---:|---:|---:|
| Waist | 0.68 | 0 | 0.028142 | 0.441837 | 1.000000 | 0.018079 |
| Waist | 0.72 | 0 | 0.020961 | 0.458167 | 1.000000 | 0.013225 |
| Waist | 0.76 | 0 | 0.008882 | 0.471438 | 1.000000 | 0.005461 |
| Waist | 0.62 | -0.08 | 0.038381 | 0.412200 | 1.000000 | 0.025237 |
| Waist | 0.62 | -0.22 | 0.000000 | 0.409792 | 1.000000 | 0.000000 |
| Waist | 0.62 | -0.5 | 0.000000 | 0.402083 | 1.000000 | 0.000000 |
| Waist | 0.62 | -0.7 | 0.000000 | 0.393920 | 1.002015 | 0.000000 |
| Waist | 0.62 | 0.06 | 0.000000 | 0.413904 | 1.000000 | 0.000000 |
| Waist | 0.53 | 0 | 0.025777 | 0.364033 | 1.000000 | 0.016976 |
| Waist | 0.48 | -0.22 | 0.000000 | 0.332342 | 1.000000 | 0.000000 |
| Waist | 0.54 | -0.5 | 0.000000 | 0.361236 | 1.000000 | 0.000000 |
| Intermediate cap | 0.68 | 0.18, 0 | 0.000000 | 0.512661 | 1.000000 | 0.000000 |
| Intermediate cap | 0.68 | -0.18, 0 | 0.094250 | 0.402509 | 1.000000 | 0.063107 |
| Intermediate cap | 0.68 | -0.45, 0 | 0.152219 | 0.365916 | 1.000000 | 0.105510 |
| Intermediate cap | 0.72 | 0.33, 1 | 0.000000 | 0.712985 | 1.000000 | 0.000000 |
| Intermediate cap | 0.72 | -0.33, -1 | 0.167648 | 0.369055 | 1.000000 | 0.115994 |
| Intermediate cap | 0.62 | -0.52, 1 | 0.066737 | 0.367819 | 1.000000 | 0.045665 |

Each of the 9 nonzero rows uses a maximum material speed of one at the waist. The largest fraction is .115994 for aspect .72, cap bulge −.33 and skew −1. Its linear amplitude is .16764845; the active ray at the waist is meridional. In the negative-waist reference at −.08 the active radial station moves to q=.05992328 and the budget falls to .03838096. The nonzero .62 cap row is instead limited near q=.35467385 by the other sign of the bending window. A zero entry records failure of a baseline curvature check on at least one actual sampled latitude. The reference B in this comparison was computed from the sampled original diameter. Subsequent finite designs take their target radius from an independent whole-surface diameter enclosure.

Run 47588688840, job 145889696884, archive 15961509098 of 1996 bytes, SHA-256 `00f132a92284aff260c09de43476cd3661b9474795be92d279759eccb96e4cb1`. The verifier read the seventeen previously saved complete first variations (eleven waist designs and six intermediate-cap designs) from archives 15960810801 and 15960416839. No shooting, kernel fitting or higher Taylor equations were repeated.

[Source and exact angular maximization](../scripts/r940_rank_archived_closed_spindle_bending_directions_by_the_complete_angular_principal_curvature_and_rigid_invariant_displacement_before_continuation.py) · [Pinned geometry and fields](../computations/angular-bending-and-material-budgets-for-seventeen-closed-spindle-fields-20261206.json)

The table is numerical in the radial variable using the archived physical stations plus the exact equatorial values. It compares moments, signed local shape, and pointwise marked speed of the actual saved initial direction. The last column only measures how much of the desired displacement is predicted before this *first-order* test saturates. It gives neither a bound on arbitrary finite embeddings nor a proof of reach or metric accuracy along any finite family.
