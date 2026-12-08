# R604. A continuous inverse on 355 material meridians at the prescribed R580 rotation

**Theorem.** Take the actual R580 solution of the first 25 material Gauss equations at its physical rotation lock. On this same field take the complete augmented meridional derivative of R581, retaining physical orders \(0\le j\le354\). It is a bounded isomorphism. Its inverse, from the material field dual and the two gauge values to the field and the two parameters, has norm at most
\[
 \frac{62\,500\,000\,000\,000}{29\,243}<2\,137\,263\,619 .
\]
The field consists of arbitrary \(H^1\) meridians in the real basis \(\cos(3j\theta)\). Its squared norm integrates \(u^2+u_\tau^2+u_\theta^2\) against \(d\tau\,d\theta/(2\pi)\). The additional domain coordinates have Euclidean norm in \((16\,\delta\eta,\delta\kappa)\). The two scalar outputs are the polar centering difference and the original amplitude anchor. Both complete polar response maps act at their actual Dirichlet data and keep their constant channels. The rotation lock specifies the field at which this operator is evaluated. A further variable rotation equation would require its own linear response.

The already invertible compression onto orders \(0,\ldots,46\) on this same field includes both parameter variables and both gauge tests. Eliminating it gives an isomorphism on the full radial spaces of orders \(47,\ldots,354\), with the same upper bound on its inverse. Indeed the inverse of that Schur complement is the corresponding orthogonal block of the inverse above.

## Shifted comparison

Apply the self-adjoint dilation to the material Riesz operator and its actual adjoint. The ordered scalar comparisons of R581 include all physical coefficient and border changes from the signed reference cubics. Their subdivision has 4,119 elements and degree-six retained meridians. The orthogonal zero-trace complementary functions are retained through their complete Schur bounds. Their derivative coercivity exceeds .09990270. The two special polynomials \(q_1,q_3\) sharpen the lower comparison on their full span, including its mixed entry, and sharpen the positive radial loss. The signed volume entry radii are \((6.973075,6.232999,6.520909)10^{-7}\).

Both scalar congruences use directed reconstruction defects in the original coordinates. Endpoint weights are \((h_L+h_R)m_j(1+9j^2)/56\), where \(m_0=1,\ m_{j>0}=1/2\), and the five interior weights are the exact derivative masses. The two comparisons have field charges below \(1.512639\,10^{-11}\) and \(1.416601\,10^{-9}\). Each individual port charge is below \(2.389\,10^{-14}\). Their scalar negative counts are 50,588 and 50,585.

The lower scalar matrix already includes the absolute field allowance \(1.3\,10^{-9}\), and the upper matrix includes \(1.003\,10^{-7}\). Reserve \(3\,10^{-11}\) per field for the initial coefficient, basis and border evaluation errors estimated in the directed arithmetic note. The independent volume error of the scaled metric column costs at most \(1.2\,10^{-6}\) in the field dual. Give that column Young field prices \(\mu_-=3\,10^{-10}\) and \(\mu_+=9\,10^{-8}\). Changing only this allocation replaces the earlier complete metric port bound by
\[
 b_\eta(\mu)=.00010872881+
  2(1.2\,10^{-6})^2[\mu^{-1}-(10^{-7})^{-1}](1+10^{-11}).
\]
This costs below .009679929 and .000111929, respectively, within .011 on each port. The curvature port and the two gauge ports have allowances .000002 and .00000002 each for the gauges. The original column prices leave room for the same Riesz shift on each of these four coordinates. Allocating the field and port errors in this way leaves both previously computed comparison matrices unchanged.

Let \(e_-,e_+\) be the full field charges. Set
\[
 \sigma=
 10^{-15}\left\lfloor
  .49\,10^{15}
  \bigl(\min(1.3\,10^{-9}-\mu_- -e_-,
               1.003\,10^{-7}-\mu_+ -e_+)-3\,10^{-11}\bigr)
 \right\rfloor
 =\frac{29243}{62500000000000}.
\]
The square material norm of the sum of a retained field and a complementary field is bounded by twice the retained norm squared plus
\(2[1+(1+1062^2)(h/11)^2]\|z_\tau\|^2\). The largest element has \(h<.011980\). At both shifts the adverse complementary square therefore still has coefficient greater than .0998, the value used in the radial loss estimates.

## Complete inertia and the two special tests

The final physical four-port matrix has one negative direction after the ordinary parameter budgets. Taking its Schur complement in the strengthened lower bound gives a two-dimensional matrix whose first diagonal entry exceeds \(4.9890150\,10^{-8}\) and whose determinant exceeds \(9.6030024\,10^{-14}\) throughout the signed interval box. Thus both signed directions are accounted for. The inverse of this two-dimensional matrix has entrywise absolute upper bound
\[
 \begin{pmatrix}20947219&517336\\517336&934461\end{pmatrix}.
\]
These coordinates are the two extra comparison sources \(Kq_1,Kq_3\). An arbitrary physical forcing also has components in the remaining meridional and border coordinates.

On each endpoint the full retained dilation has negative count
\(8773825+50588-50585-2+1=8773827\), exactly half its dimension. On the complementary derivative spaces the pair of opposite signs is fixed by coercivity. Congruence and the Schur formula therefore continue the gap through both signs of the Riesz shift for the full radial material problem. The gap of the dilation is at least \(\sigma\), which gives the displayed inverse. The computation checks the Schur inequalities on the final dyadic entries using rational arithmetic. The lower and upper families of certified segment witnesses have digest prefixes <code>298bd0dc6d61f63c</code> and <code>fd4b77084186d6d9</code>. Run 47998180140, job 147280834462, records the complete values and reproduces all last joins from the stored segment witnesses.

For an actual source \(g\), ordered inverses give the additional estimate
\[
 \|T^{-1}g\|^2\le
 \langle g,(T_-^{-1}-T_+^{-1})g\rangle/(2\sigma).
\]
Its evaluation needs both physical source Schur forms, including the inhomogeneous radial component. At the different R596 solution the material coefficient, source and polar prices are those of its own matched endpoint analysis. The present theorem concerns the R580 field and stops at material order 354.

[Complete directed receipt](../notes/2026-12-08-e68bc6c3-R604-complete-material-inertia-receipt.json) · [Directed arithmetic and source inequality](../notes/2026-12-08-e68bc6c3-R581-directed-continuous-arithmetic.md) · [Both signed radial tests](../notes/2026-12-08-e68bc6c3-R581-two-critical-radial-schur-tests.md) · [Terminal composition checker](../notes/r508_physical_material_integral/material_terminal_merge_backward.py) · [Separate R596 comparison](../notes/2026-12-08-e68bc6c3-R596-matched-radial-and-polar-schur-prices.md)
