# One reference metric from a continuous time interval

Let \(A_s(x)\), \(0\leq s\leq1\), be positive material Gram tensors on a compact surface. Assume joint continuity, spatial \(C^k\) with jointly continuous spatial derivatives through order \(k\), and time Lipschitz continuity locally uniformly in material coordinates. Let \(d\nu=w(s)\,ds\) be a probability measure with \(w\geq c>0\). Fix \(\mu>0\). The following definition uses the entire prescribed time interval, independently of numerical time nodes. At each material point minimize
\[
 {\cal F}(Y,t)=t-\mu\int\bigl[\log\det(Y-A_s)+\log\det(tA_s-Y)\bigr]\,d\nu(s),
 \qquad A_s\prec Y\prec t A_s\quad(0\leq s\leq1).
\]
Then \(Y,t\) exist uniquely in the strict domain. They define \(g_\mu=(1+t)Y/(2t)\), a \(C^k\) tensor with all relative eigenvalues between \(2/(1+t)\) and \(2t/(1+t)\).

**Why a minimum cannot occur at an isolated contact.** For a continuous time interval a single logarithmic singularity can have a finite integral. Extend \(-\log\det\) to the positive semidefinite cone with value \(+\infty\) at singular matrices. On bounded sets it is bounded below. Fatou's lemma gives lower semicontinuity of the integral on the closed feasible domain. The linear term bounds any minimizing sequence in \(t\), since the determinants have at most polynomial growth with \(t\). The same bounds control \(Y\). A strict feasible comparison exists, so a finite minimum exists in the closure.

If its lower or upper slack \(M(s)\) is singular at \(s_0\), join the putative minimizer to a strictly feasible pair, whose corresponding slacks \(M_1\) have a uniform positive lower eigenvalue \(a\). Let \(M_\delta=(1-\delta)M+\delta M_1\). The derivative of each log determinant in the inward direction equals
\[
 \frac{\operatorname{tr}(M_\delta^{-1}M_1)-2}{1-\delta}.
\]
All these terms are bounded below, and the singular slack has smallest eigenvalue at most \(L|s-s_0|+C\delta\), by testing on a null vector at \(s_0\). Its contribution to the positive logarithm derivative therefore diverges as \(\delta\downarrow0\), since even a one-sided integral of \(1/(L|s-s_0|+C\delta)\) diverges. For a finite boundary value, convexity on the segment then gives a strictly smaller interior value, a contradiction. The same proof applies to a uniform modulus \(\omega\) when \(\int_0^\eta du/\omega(u)=\infty\). Mere continuity in time does not imply this hypothesis.

**Field regularity and accuracy.** The lower-slack terms detect every nonzero \(\delta Y\) in the Hessian, and the upper-slack terms detect \(\delta t\) when \(\delta Y=0\). The Hessian is positive definite. Continuity in time and the strict minimum give a uniform slack in \(s\) at each fixed material point. Differentiating the stationarity conditions locally is therefore legitimate; the implicit function theorem gives \(C^k\) regularity. Uniqueness and congruence covariance glue the result across charts. Compactness yields uniform interior margins on any finite collection of compact regular material charts.

Let
\[
 P(s)=\mu(Y-A_s)^{-1},\qquad Q(s)=\mu(tA_s-Y)^{-1}.
\]
Stationarity gives \(\int(P-Q)\,d\nu=0\) and \(\int Q:A_s\,d\nu=1\).
Consequently \(l=\int P:A_s\,d\nu\) is a dual lower bound on the least feasible ratio \(t_*\) for the whole interval. The trace of the two complementary products gives \(t-l=4\mu\). Thus \(0\leq t-t_*\leq4\mu\), independently of the time discretization.

**A normalization preserving an exactly isometric motion.** When all prescribed forms at a point equal \(A\), uniqueness gives \(t_c=1+4\mu\), \(Y=(1+t_c)A/2\), hence \(g_\mu=(1+t_c)^2 A/(4t_c)\). One may fix the scalar \(\gamma=4t_c/(1+t_c)^2\) in advance and use \(\widehat g_\mu=\gamma g_\mu\) throughout. This gives exactly \(A\) on every common region. The explicit upper bound for the relative error of \(\widehat g_\mu\) is \((1+\epsilon_\mu)/\gamma-1\), where \(\epsilon_\mu=(t-1)/(t+1)\). The additional cost is of order \(\mu^2\).

**Refining a numerical evaluation of one fixed definition.** Let positive quadratures of total weight one converge weakly to \(\nu\). In a fixed small ball around the strict continuum minimizer, all slacks stay uniformly positive. The discrete gradient and Hessian converge uniformly to their continuous counterparts on that ball, by compactness and uniform continuity of the integrands. The positive lower Hessian bound persists. Minimizing on a sufficiently small closed ball gives an interior critical point for all sufficiently fine rules, and strict convexity makes it the global discrete minimizer. The finite-cover argument gives uniform convergence in the material point. With a uniform Lipschitz modulus in time, the gradient error is bounded by a constant times the Wasserstein-1 quadrature error; strong convexity gives the same order for the minimizing variables. These quadratures evaluate a fixed prescribed functional of a fixed motion. A motion changed in a subsequent search is a different input, and the completion criterion still requires a reference held fixed while improving the approximation to an isometry. The positive lower time density and temporal modulus are hypotheses of this reference-selection method.
