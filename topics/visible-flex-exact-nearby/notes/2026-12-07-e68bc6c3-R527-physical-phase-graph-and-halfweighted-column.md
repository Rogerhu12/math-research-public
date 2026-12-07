# Eliminating the physical phase with a small column in the halfweighted boundary row

Fix the field and metric of R527 and its northern negative-side shell $d_\delta=\delta^2\psi((\tau_N-\tau)/\delta)$. Let $L_\delta$ denote the annular Gauss forcing from the *full* metric derivative at fixed field. The sign and fixed positive normalization of the output can be chosen as in R517. The actual physical density multiplying a material test $z$ is bounded on this shell, uniformly for small $\delta$, by the off-shell formula in [R527](../results/R527-radial-controls-separate-the-physical-phase-and-the-last-regular-axial-obstruction.md). There are no endpoint forcing terms. The actual scalar phase derivative on this column is $c_\delta=c_0\sqrt\delta+o(\sqrt\delta)$ with $c_0\ne0$.

Make the same optical and Liouville change as in [the dual reconstruction](2026-12-07-e68bc6c3-R527-phase-source-and-dual-reconstruction.md). The corresponding forcing $f_\delta$ in the wave equation is defined weakly by integrating the material forcing against $z=e^{-P}Y$. It therefore contains **one** factor $e^{-P}$ and the inverse time-angle Jacobian. On the support,
\[
 \|f_\delta\|_\infty\le C\delta^{-3/4},\qquad
 c_1\delta^{3/2}\le S-s\le c_2\delta^{3/2}.
\]
The constants in these bounds depend on the actual smooth root germ, both label Jacobians and $\psi$. The angular argument of the source is allowed to vary across that time interval. Hence
\[
                          \|f_\delta\|_{L^1_sL^2_x}\le C'\delta^{3/4}.
\]
This is an estimate in the full physical frequency space. No projection of the column onto a low material angle is used.

For clarity, let $G$ be the whole cosecant retarded Green family, and $E$ the two Wronskian-normalized homogeneous reference columns. Let $D=1+|D_x|$. With zero incoming Cauchy data, the true solution is $Y=G*(f_\delta-UY)$. R523 bounds $\|G(s,t)\|_{2\to2}$ and R518 gives $\sup_s\|D^{1/2}E(s)^*\|_{2\to2}<\infty$. Duhamel's formula bounds the terminal pair of inhomogeneous Frobenius coefficients $b_\delta$ by
\[
 \|D^{1/2}b_\delta\|_2
 \le C_E\!\int(\|f_\delta(s)\|_2+\|U(s)\|_\infty\|Y(s)\|_2)\,ds
 \le C_E e^{C_G\int_{\mathcal I_\delta}\|U\|_\infty ds}
              \|f_\delta\|_{L^1_sL^2_x}.
\]
Here $\mathcal I_\delta=[S-c_2\delta^{3/2},S]$. The bounded diagonal reference connection can be absorbed in $C_E$. Only this end interval enters the exponential: the retarded solution is zero before its forcing starts. Since $U\in L^1_s C_x$, the exponential tends to one. Each component of the complete weighted shooting row receives $O(\delta^{3/4})$, including passage through all intermediate modes on this end interval. The same estimate holds after a bounded terminal graph or row operation on $H^{1/2}$. Applying it to the physical cap requires this boundedness in the actual Wronskian coordinates.

Normalize the physical metric parameter to change the phase by one unit. The norm of its resulting weighted Gauss boundary column is $O(\delta^{1/4})$. In particular, eliminating this physical parameter from the phase equation adds a rank-one term of norm at most $C\delta^{1/4}\|D\rho\|$ to the field-to-boundary map, whenever the field realization supplies a bounded differential $D\rho$. This quantitative *power* is independent of a high-mode cutoff. The constants, the available nonlinear metric parameter interval, and the inverse price of the field-to-boundary map are separate. In particular the permitted metric perturbation tends to zero with the shell width.

## A smooth local phase equation for the coupled problem

To form a nonlinear target off the lock, use the existing translated-rotation construction of R119 in the true labels of R516. The following normalization relates its differential exactly to the phase row above. Normalize the angle to period one and put $f=H_*P(v,g)H_*^{-1}$, where $P$ denotes the return and $H_*$ is the **fixed** normalized true label. At the reference $f(x)=x+\alpha$. Locally write
\[
                f(x)=\beta+(h\circ R_\alpha\circ h^{-1})(x).
\]
The translating term is a constant in the fixed output angle, outside the conjugation. Thus $\beta=0$ says that the actual return is conjugate to the prescribed rotation. Fix the additive phase of the parametrization of $h$ by $h(0)=0$. This local smooth chart for smooth orientation-preserving circle diffeomorphisms is classical. Its application here concerns only the clock of the physical return. [Yoccoz, *Small divisors for interval exchange maps*, circle linearization theorem](https://www.ceremade.dauphine.fr/~fejoz/Colloques/Ad2015/Talks/Yoccoz_2015.pdf#page=11) · [Earlier physical metric counterterm in R119](../results/R119-supplement-finite-Sobolev-principal-KAM-and-true-first-metric-counterterm.md)

In detail, differentiating $f\circ h=h\circ R_\alpha+\beta$ at any such factorization and writing $\dot h=h'v$ gives
\[
 v(x+\alpha)-v(x)=\frac{\dot f(h(x))-\dot\beta}{h'(x+\alpha)},\qquad
 \dot\beta=
 \frac{\langle\dot f(h)/[h'\circ R_\alpha]\rangle}
      {\langle1/[h'\circ R_\alpha]\rangle}.
\]
The mean-zero equation for $v$ has a unique solution after subtracting its value at zero. The existing all-integer certificate gives $j\|j\alpha\|>.0790$. Therefore division by $e^{2\pi ij\alpha}-1$ costs at most $|j|/.316$ on each nonzero Fourier coefficient. This gives the one-angular-derivative Sobolev loss for the mean-zero inverse before the additive phase normalization. Point evaluation of that smooth solution has the usual separate low-norm cost. At $h=\operatorname{Id}$ one has $\dot\beta=\langle\dot f\rangle$, exactly the phase differential in turns used by R527. [Arithmetic certificate](2026-12-06-e68bc6c3-amplitude-nearby-quadratic-angular-targets.md)

For a fixed small $\delta$ the true shell has $\partial_\sigma\beta=c_\delta\ne0$ at the base. For sufficiently smooth angular perturbations in a neighborhood where the return depends smoothly on the trial and this chart applies, the scalar implicit equation $\beta(P(v,g_\sigma))=0$ selects the physical parameter locally. Its differential is the Schur elimination described above. The metric remains unchanged on both turning germs for every allowed parameter. This avoids differentiating the ordinary rotation number throughout an open set. No neighborhood size, mixed-equation tame inverse, cap identification or closed solution follows from the angular chart alone.
