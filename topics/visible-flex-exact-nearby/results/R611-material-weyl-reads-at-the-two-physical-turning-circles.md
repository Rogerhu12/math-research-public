# R611. Reading the material inverse at both physical turning circles

Let \(U\) consist of the reflection-even physical modes \(0,\ldots,354\), with every radial \(H^1\) profile on the original cut-to-cut annulus and the two real variables \(z=(16\delta\eta,\delta\kappa)\). The two extra equation rows are the polar centering difference and the original Möbius amplitude gauge. Write \(P\) for the material Fourier projector, use the orthonormal physical cosine basis (including one), and write \(y_S,y_N\) for the heights at the two **true** turning circles. At each of the two distinct fields R596 and R607 use its own operator \(J:U\to U^*\), clock, coefficients, pole responses, gauges, and metric columns. [R606](R606-a-continuous-355-mode-inverse-at-the-cauchy-matched-material-lock.md) and [R608](R608-the-complete-355-mode-meridional-inverse-at-the-explicit-cauchy-matched-rotation-lock.md) give \(\|J^{-1}\|\le L\), with \(L=10^{15}/469571\) and \(10^{16}/2442279\), respectively.

For the physical read and load
\[
 T(y,z)=(y_S,z),\qquad B(f,g)=((\operatorname{tr}_N)^* f,g),
 \qquad C=TJ^{-1}B,
\]
the exact 357 by 357 matrix \(C\) can be obtained from one finite shooting matrix, computed along the full physical meridian. The turning circles may lie strictly inside radial mesh cells. At R596 \(C\) is invertible, and its inverse is the meridional shooting map that starts at the actual southern turn. The formula for \(C\) at R607 also works in the absence of a separate estimate on the entire positive wing at that field. Here \(\|C\|\le1.041^2 L\), by the disjoint-unit-interval trace bound in [R610](R610-a-mixed-material-and-optical-inverse-with-complete-polar-data.md). The remaining finite optical modes and the rotation row are outside this matrix.

## Exact propagation for the full material compression

Use the sign convention \({\cal L}=\operatorname{div}(G\nabla)+V\) and positive forward momentum. If the weak form uses \(-{\cal L}\), change the sign of its field loads and jumps when reading into that form; leave the two stated gauges in their original orientation. In the orthonormal physical basis \(e_i\) put
\[
 A_{ij}=\langle G^{tt}e_i e_j\rangle,\quad
 B_{ij}=\langle G^{t\theta}e_i\partial_\theta e_j\rangle,\quad
 D_{ij}=\langle G^{\theta\theta}\partial_\theta e_i\partial_\theta e_j - V e_i e_j\rangle .
\]
Averages use \(d\theta/(2\pi)\). The frozen exterior column, metric response and any weak field force, with the prescribed signs, have distribution \(\ell_0-\partial_t\ell_t-\partial_\theta\ell_\theta\). Absorb \(\langle e_i\ell_t\rangle\) into the conormal \(p=A y'+B y+\ell_t^P\). Away from inserted point forces the exact finite-angle equations are
\[
 y'=A^{-1}(p-B y-\ell_t^P),\qquad
 p'=B^* y'+D y+\ell_0^P+\langle(\partial_\theta e_i)\ell_\theta\rangle_i . \tag{1}
\]
In particular a unit test-height load at an interior time is a jump of \(p\) by the corresponding unit vector for \({\cal L}\). Formula (1) follows by angular integration by parts and permits \(L^2\) weak loads, without any time derivative of the data. Independent physical polar cut loads remain in the boundary conditions.

To see \(s_{\min}(A(t))\ge1/L\), localize the unit-\(H^1\) normalization of \(\varphi(t)\sin(nt)v/n\) near \(t_0\) for a unit angular vector \(v\). Only the leading derivative pair survives in dual norm: the derivative against undifferentiated finite-angle tests tends to zero by compactness \(H^1_t\hookrightarrow L^2_t\); height, gauges and cut terms vanish in the limit. The material gap gives \(1/L\le\sup_{\rm supp\,\varphi}\|A(t)v\|\). Shrink the support and use continuity, also one-sided at the cuts. Positive inertia follows from \(G^{tt}=-C_{\rm phys}/W^{3/2}>0\) in the negative band. Thus (1) is a regular meridional ODE through both turns.

Write \(d=355\). At the original southern polar cut prescribe its \(d\) physical height values and the two parameters. Its full original Dirichlet response determines the forward conormal against all \(d\) tests. In particular project the entire boundary graph *after* applying it. Evolve (1) across the annulus with both parameter loads and the original cut contribution. Define \(M_{\rm cut}\) to be the \(d+2\) output consisting of the mismatch at the original northern cut with its own complete polar graph (including scaled northern homothety) and both actual gauge readings. In this formula the inputs are the southern cut heights and \(z\), not any of the cap eigenmode coordinates. Use these readouts:

* \(R_S\) reads the \(d\) heights at the true southern turn and the two parameters during this homogeneous-in-the-exterior right-hand-side shoot.
* In a second linear propagate with zero southern height and zero parameters, insert \(f\) as a conormal jump at the **true northern turn**. Let \(E_N f\) be the resulting vector of \(d+2\) end and gauge readings, with the signs of \(M_{\rm cut}\). This propagation includes the change in the northern original-cut gauge value.
* Put \(K_N(f,g)=(0,g)-E_N f\). No right-hand side is inserted at an earlier cutoff, the central section, or the amplitude gauge circle.

Weak integration by parts gives \(\ker M_{\rm cut}\simeq\ker J=0\). Thus the square \(M_{\rm cut}\) is invertible. The northern-source particular has zero southern read, whence
\[
                         C=R_S M_{\rm cut}^{-1}K_N. \tag{2}
\]
For other loads add the forced readings.

At R596 both complete positive wings have coercive zero-turn Dirichlet problems, including their original polar terms; see the [whole positive weak test](../notes/2026-12-08-e68bc6c3-R596-positive-material-weak-crossing.md) and the [two true polar prices](../notes/2026-12-08-e68bc6c3-R596-matched-radial-and-polar-schur-prices.md). Use the natural polar maps of R606; bounds majorizing the additional designed grip can be specialized to zero change. Restrict the actual wing forms to the same physical \(d\) modes; the positivity constants persist on this subspace. At finite \(d\) the zero-turn natural norm controls the radial \(H^1\) norm: the radial square controls the drift derivative and the zero-turn height, while \(\|y_\theta\|\le1062\|y\|\). Boundary trace and volume loads are consequently bounded. Starting with prescribed southern turn heights and \(z\), solve the southern Dirichlet problem, propagate (1) with its forward conormal through the complete negative band, then solve the northern Dirichlet problem with the arrived height. Read the northern conormal jump and both gauges. The resulting field solves \(J(y,z)=B(f,g)\) at precisely these readings. Hence \(C(f,g)=(y_S,z)\). This proves surjectivity, thus invertibility, of the square \(C\), and computes \(C^{-1}\). All three solves use the parameter loads, including the true polar metric response. At R607, (2) is unconditional; the same direct **inverse** representation would follow from separate projected whole-wing coercivity or an independent true-turn shooting check.

## A two-sided numerical enclosure of the readout

On the self-adjoint dilation \(H=\bigl(\begin{smallmatrix}0&J^*\\J&0\end{smallmatrix}\bigr)\) put \(V=\operatorname{diag}(T^*,B)\). The off-diagonal block of \(V^*H^{-1}V\) is \(C\). For ordered continuous comparisons \(H_-\preceq H\preceq H_+\) whose entire ordered segments stay invertible, set \(K_l=V^*H_+^{-1}V,\ K_u=V^*H_-^{-1}V\). The ordering reverses: along an invertible ordered line the derivative of the inverse is \(-H_t^{-1}\dot H_tH_t^{-1}\preceq0\). Thus with \(\Delta=K_u-K_l\), the true \(C\) differs from the off-diagonal block of \((K_u+K_l)/2\) by norm at most
\[
                      \tfrac12\sqrt{\|\Delta_{SS}\|\ \|\Delta_{NN}\|}.
\]
Indeed the full centered error factors as one half \(\Delta^{1/2}D\Delta^{1/2}\) with a self-adjoint contraction \(D\), including a singular \(\Delta\) by restriction to its range. The [turn-load reader](../notes/r508_physical_material_integral/material_true_turn_ports.py) prices all seven P6 shapes and the unresolved point trace. The 714 additional coordinates are passive loads and reads. They need not affect any original pivot or any existing inertia count. To use the R606 or R608 comparisons one must evaluate these new columns in both comparison forms, including their radial-complement Schur terms. The archived counts alone do not determine the endpoint matrices \(K_l,K_u\).

## The forcing space left by material projection

For arbitrary angular fields put \(y=u+v,\ u=Py,\ v=Qy,\ Q=I-P\) at every material time. This splitting is orthogonal in \(H^1\) and commutes with meridional traces. Split the tests independently. A positive wing for \(v\) uses the restriction to \(Q\) of the complete wing form, subtracting the low field and both parameter loads from its source. Its height is \(Qy_e\); at the polar cut apply the full original polar operator before projection. Projecting an unrestricted Dirichlet solution generally changes the interior equation.

On the negative band put \(a=1/G^{tt}\), \(c=G^{t\theta}/G^{tt}\), \(d=c^2G^{tt}-G^{\theta\theta}\), and use the shifted weak conormal \(p=G^{tt}y_t+G^{t\theta}y_\theta+\ell_t\). The equation on \(Q\)-tests is exactly
\[
 v_t=Q[a(p-\ell_t)-c y_\theta],\quad
 (Qp)_t=Q[\ell_0-Vy-\partial_\theta(c(p-\ell_t)-d y_\theta+\ell_\theta)].
\]
The missing low momentum is **algebraic**, even when \(u\) is not zero:
\[
  Pp=(P a P)^{-1}\{u_t+P(c y_\theta+a\ell_t)-P(a\,Qp)\}. \tag{3}
\]
On the physical negative band \(a>0\), so the finite mass \(PaP\) is positive through both endpoints and includes the constant. No \(1/\sqrt{-K}\) enters (3). Given both parts, summing their independent field-test equations recovers exactly the original weak bulk with its cut traces. For \(H^1\) fields these identities hold distributionally; high-frequency causal smoothing or a no-loss bound on the inverse is not assumed. Taking \(u=0\) in (3) gives the constrained interior equation needed for genuine high material tests. Its propagation and high terminal return still need their own estimates.

In contrast, subtracting the unrestricted Green response to **all** the interior residual of an added material trial leaves only its homogeneous wave with that southern height. It would remove a zero-southern-height trial entirely. A constraint on one turning trace cannot replace (3) in that construction. The two original weak cuts, the northern adjoint trace, and the two-sided return still enter the full Schur complement.

## A direct summand in the physical angular complement at R596

For the R610 incident submask \(|j|\ge245760\), let \(X\) be the whole south-launched trial family and \(Y\) the whole north-launched adjoint family in its normalization. On the entire original annulus, with real material projection \(P\),
\[
                   \|P X\|_{\ell^2\to H^1}<.000035,\qquad
                   \|P Y\|_{\ell^2\to H^1}<6.1\,10^{-10}.       \tag{4}
\]
The negative interval follows from the complete cap shell sum for the amplitude gauge in R610, which is below \(1.226\,10^{-22}\). Its common factor for the sum over physical orders was 20000. Replace this by \(2(355)^4\exp(.0206\cdot354)\) for any of the three low slots height, time derivative and physical angular derivative, by the pointwise entry bound in that proof. Integration and the three-slot norm cost \(\sqrt{1.56}\sqrt3\). The result is below \(6.19\,10^{-13}\) before the final normalization factor two. This comparison is between two positive majorants, without dividing any true wave value by an amplitude gauge moment.

On the opposite positive wing pair the actual solution with an arbitrary unit low physical \(H^1\)-dual test. In the R610 opposite-cap estimate its positive-body prices at 20480 are \(.521433,1069.792\) in place of the respective height prices \(.000859410,.090162\). For \(k\ge1024\) the backward lift bound \(D(l_k)\le D(l)\) costs a factor at most 1.01 on the bracket (in each case \(1+c_{\rm pos}/(\beta_U K_0)<1.01\)). On the original low head the test price is bounded by
\[
 2.4\,10^6[.572\,10^6+6.601(1.956)
           \sqrt{(4.57\,10^6)^2+(.572\,10^6)^2}/.0819]<1.75\,10^{15}.
\]
This uses the real low lift and both collar and exterior source norms from the [complete positive weak test](../notes/2026-12-08-e68bc6c3-R596-positive-material-weak-crossing.md). Thus multiples \(620,12100\) of the full original positive majorants dominate all shells, including the \(10^{13}\) head. At the launching end use the direct high price as in R610; it costs \(<10^{-35}\). The opposite prices are respectively \(12100(1.441772\,10^{-9})\) for \(X\) and \(620(4.875420\,10^{-13})\) for \(Y\), before the factor two. These and the negative part imply (4) by the physical \(H^1\) dual characterization.

In the cut-to-cut annulus replace the trial by \(\widehat X=X-PX\) and the test by \(\widehat Y=Y-PY\). Each subtracted material function extends beyond the original cuts by its own complete polar Dirichlet extension (the adjoint extension on the test side). Only its annular field is angularly projected. In the entire mixed weak matrix this is an exact right and left unitriangular basis change by bounded maps into \(U\), with both extra scalar entries zero. Its inverse costs less than \(2\,129\,770\,000(1+.000035)(1+6.1\,10^{-10})<2\,129\,845\,000\) in the same product norms. Indeed if \(J\) is the material block and the other three blocks are \(A,B,D\), their replacements are \(A-JPX,\ B-(PY)^*J,\ D-BPX-(PY)^*A+(PY)^*JPX\). The high Schur complement is exactly \(D-BJ^{-1}A\), including its inverse bound 2.138933. The new high fields are physically orthogonal to all material orders through 354 at every latitude, in both trial and test. These assertions first hold on smooth incident data and extend by completion in the specified norms.

There is also a quantified interior discrepancy from a solution of the constrained equation (3). The complete field-to-field form on the annulus costs \(<134\) in material \(H^1\) norm. Indeed the symmetric gradient matrix has row sums below \((8.153+.000879112/.2431+1.142)/.5688^{3/2}<22\) and the potential costs at most \(1.723^2(2\cdot9.583+3\cdot.000879112/.5688)/.5688^{3/2}<132.669\) by the [same-anchor strip inclusions](../notes/2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md) into the [R595 physical boxes](R595-the-complete-nonlinear-output-flow-at-the-forty-seven-mode-root.md). Use the compact support of the type change for its \(C_{\rm phys}^{-1}\) term. The complete two natural polar forms cost at most \(.226\coth(1)<.297\), by their full \(H^{1/2}\) bounds and the disjoint one-sided unit intervals at the cuts (frequency-weighted scalar trace inequality). For any unit field test with zero northern turning height the original \(X\) gives zero by the complete Green identity. Thus \(\widehat X\) has weak residual at most \(.00469\) on such tests, including those in \(Q\). Transposing and setting the southern height to zero gives \(8.174\,10^{-8}\) for \(\widehat Y\). The independent conormal jump at the arriving turn is retained. These are actual interior defects; using them to replace the trial families by exact solutions of (3) requires the constrained Green operator in the relevant spaces.
