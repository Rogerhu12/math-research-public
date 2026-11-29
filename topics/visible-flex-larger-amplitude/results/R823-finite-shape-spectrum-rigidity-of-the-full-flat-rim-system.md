# R823. A flat full rim forces every finite-Fourier Gauss–Codazzi shape field to be rotational

Use the actual normalized frame and one fixed material of [R821](R821-full-angular-Codazzi-elimination-and-finite-tilt-cap-closure.md). On \(0\le x\le L\), let \(e=\sqrt E\ge1\) be \(C^1\), and let the real shape coefficients obey
\[
 b_x=a+e y_\phi,\qquad y_x=e a_\phi-y,\qquad ab-y^2=H(x).
 \tag{1}
\]
The full horizontal outer rim has \(a,b,y\to0\) as \(x\to L\). For the conclusion it suffices that every nonzero angular coefficient of \(b,y\) has zero outer trace. Assume a common finite physical Fourier degree for the three fields, and continuous coefficients with the radial Codazzi identities. The latter give \(C^1\) radial coefficients of \(b,y\) when \(a\) is continuous. The argument therefore also applies to the original piecewise-smooth material with matching jets, interpreted by these radial integral identities.

**Theorem.** Every such exact field has no nonzero angular coefficient. For the R821 reference, \(H=w w_x\), \(w>0\) in the open interval and \(w=0\) at both rims, the branch continuing its original oriented shape is exactly
\[
 b=w,\qquad a=w_x,\qquad y=0.
 \tag{2}
\]
In particular it has no nonzero relative inner-cap tilt. This theorem concerns the physical second form. A finite second-form representation need not have a finite Fourier height after its nonlinear Cartesian development, so this is a separate obstruction from the height theorem in [R817](R817-finite-angular-spectrum-rigidity-and-tilt-transfer-bound.md).

## Highest-mode equations and a nonsingular Volterra variable

Suppose the common maximum positive Fourier index is \(n\). Denote its complex coefficients by \(A=a_n,\ B=b_n,\ Y=y_n\). Reality is imposed only by the negative coefficients being their conjugates. The coefficient of physical angular index \(2n\) in the last equation of (1) gives
\[
 A B=Y^2,
 \tag{3}
\]
since its only ordered pair is \((n,n)\), and \(H\) is radial. The complete two linear equations at index \(n\) are
\[
 B'=A+in eY,\qquad Y'=in eA-Y ,
 \tag{4}
\]
where the prime means \(d/dx\). The values \(B(L)=Y(L)=0\) are true full-rim traces.

Do not divide by \(B\), \(Y\), or a rapidly vanishing cap slope. Set
\[
 \lambda=n^2e^2-1,\qquad Z=Y-in eB.
\]
Eliminating \(A\) from (4) yields the regular scalar equation
\[
 Z'=\lambda Z+in(\lambda e-e')B,\qquad Z(L)=0,
\]
and consequently the actual backwards integral
\[
 Z(x)=-in\int_x^L
    \exp\!\left(-\int_x^s\lambda(t)\,dt\right)
    (\lambda e-e')(s)B(s)\,ds .                                   \tag{5}
\]
This expression is valid at every zero of \(B\) or \(Y\), including intervals on which they vanish.

Write
\[
 q_n=\begin{cases}
 L,& n=1,\\
 \min\{L,(n^2-1)^{-1}\},&n\ge2,
 \end{cases}\quad
 C_Y=n\|e\|_\infty+nq_n\|\lambda e-e'\|_\infty .
\]
Because \(e\ge1\), the exponential integral in (5) is at most \(q_n\). If
\[
 U(x)=\max_{x\le s\le L}|B(s)|^2,
\]
then for every \(x\)
\[
 |Y(x)|\le C_Y\sqrt{U(x)} .
 \tag{6}
\]
All constants are finite for the single fixed metric and mode. No claim of a uniform inverse for the nonlinear Gauss equation follows from them.

## An energy bound which includes all singular zeros

By (4) and (3),
\[
 \left|(|B|^2)'\right|
 \le 2|A B|+2n\|e\|_\infty |B Y|
 \le 2\big(C_Y^2+n\|e\|_\infty C_Y\big)U(x)=:C_0U(x).
 \tag{7}
\]
The first inequality uses complex absolute values, so it does not require a reflection symmetry or real amplitudes. It also holds at a zero of either coefficient.

Integrate from any \(s\in[x,L]\) to the true zero trace at \(L\). Taking the supremum over these \(s\) gives
\[
 U(x)\le C_0\int_x^L U(t)\,dt .
\]
The continuous nonnegative running maximum \(U\) must vanish identically by the elementary backwards integral Grönwall inequality. For completeness, iterating the last inequality gives
\(U(x)\le \|U\|_\infty C_0^k(L-x)^k/k!\) for every integer \(k\), whose right side tends to zero. Thus \(B=0\); (5) then gives \(Y=0\), and (4) gives \(A=0\). Reality removes the negative index. Descend through the common finite maximum until all nonzero coefficients have vanished.

For the remaining means, \(y_x=-y\) and \(y(L)=0\) give \(y=0\). Then \(b_x=a\) and \(b b_x=w w_x\). Hence \(b^2-w^2\) is constant and its outer value is zero. Since \(w>0\) on the connected open interval, a continuous branch has \(b=w\) or \(b=-w\) throughout. The prescribed initial orientation selects the former. The inner tilt in R821 is
\[
 \int_0^L ea\,dx=\int_0^L\frac{w_x}{\sqrt{1-w^2}}\,dx
 =[\arcsin w]_0^L=0.
\]
The same equality, with the opposite sign, holds on the other radial branch. Along each spoke \(T_x=eyN=0\), so the true inner azimuthal frame is also the original one. The complete exact field is rotational and cannot supply a finite tilted inner cap.

## An actual residual estimate, and what it does not exclude

Suppose the two Codazzi equations are still exact and the three coefficient fields have common finite degree \(n\), but their true Gauss residual is
\(G=ab-y^2-H\). At index \(2n\), equation (3) becomes
\(A B=Y^2+G_{2n}\). No change is needed in (5) or (6). The energy estimate instead gives
\[
 U(x)\le\int_x^L\big(C_0U(t)+2|G_{2n}(t)|\big)\,dt ,
\]
and therefore
\[
 \max_{x\le s\le L}|b_n(s)|^2
 \le 2\int_x^L e^{C_0(t-x)}|G_{2n}(t)|\,dt .                     \tag{8}
\]
In particular an actually nonzero highest mode cannot have identically zero \(G_{2n}\). Constants depend on that same metric and mode, and the exponential can be large. This inequality does **not** reject a positive-tolerance candidate without inserting its real amplitude and costs. Nor is \(G_{2n}\) a relative Cartesian Gram error. Conversion requires the actual full development or the quantitative same-field estimates in R821.

After R821's linear elimination, a finite-Fourier \(V\), with its radial square-root mean \(m\), still gives finite-Fourier \(a,b,y\). Enforcing all cap moments and the exact nonlinear mean closure does not remove this highest-mode obstruction to an exact tilted solution. A general exact solution must have an unbounded physical angular spectrum in its shape coefficients, with the actual nonlinear transfers retained.

A fixed analytic field with an explicit nonzero angular tail may instead be evaluated to successively higher angular accuracy without changing that field or its initial metric. Such a representation is a legitimate way to pursue the original positive Cartesian tolerance and fixed-input refinement. It is not an existence theorem; any smaller finite algebra in that representation can have its own additional restrictions. Run 74 and subsequent solvers must therefore charge the actual full \(G\), the necessary angular derivatives, both rim jets, the actual initial \(g_0\), and the whole physical geometry. Finite-dimensional residual minimization, exact Codazzi alone, or a source formula containing infinitely many formal harmonics does not by itself pay those conditions.
