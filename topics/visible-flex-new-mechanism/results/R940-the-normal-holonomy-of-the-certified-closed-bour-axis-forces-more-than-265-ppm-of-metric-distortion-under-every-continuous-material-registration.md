# Normal holonomy forces a common-metric error above 265 parts per million for the certified circular family

The closed unoffset circular Bour tori in [the global geometry certificate](R940-the-new-unoffset-equal-speed-bour-torus-has-strict-global-thickness-and-two-certified-marked-branches-and-survives-a-fixed-nonround-equal-area-perturbation.md) satisfy the strict thickness and movement inequalities. Two of their actual phases require a common relative metric error of at least **0.0002652284430487** under every material registration continuous from the original identity. This obstruction persists for all sufficiently small perturbations of that family in the uniform spatial \(C^1\) topology.

## A calibration with a measurable longitudinal period

Let \(u,\theta\) be periodic coordinates of period \(2\pi\) for a closed circular tube. Let \(R\) be its section radius, \(L=|C_u|\), \(N,B\) a continuous oriented periodic normal frame, \(k=T_u\cdot(N\cos\theta+B\sin\theta)\), \(\omega=B\cdot N_u\) and \(\Omega=\int\omega\,du\). The metric is
\[
g=Q^2du^2+R^2(d\theta+\omega\,du)^2,\qquad Q=L-R k>0.
\]
The closed one-form \(\alpha=R(d\theta+\omega\,du)\) has unit norm, meridian period \(2\pi R\), and marked longitudinal period \(R\Omega\). A different periodic frame changes the longitudinal marking by an integral meridian. A single continuous choice of material marking makes the holonomy difference below independent of this choice.

Suppose a \(K\)-Lipschitz registration from phase 0 to phase 1 induces the identity in this marking. Pull back the unit form of phase 1 and write it as \(\beta=b_1 Q_0du+b_2R(d\theta+\omega_0du)\). For each fixed \(u\), integrating over the meridian gives \(\langle b_2\rangle_\theta=1\). Its norm bound implies
\[
\langle b_1^2+(b_2-1)^2\rangle_\theta\le K^2-1 .
\]
Every fixed-\(\theta\) longitude represents the same marked class. Average their periods. The \(\omega_0(b_2-1)\) term integrates to zero at each \(u\). Cauchy–Schwarz gives
\[
R|\Omega_1-\Omega_0|
\le \sqrt{K^2-1}\int_0^{2\pi}\sqrt{\langle Q_0^2\rangle_\theta}\,du
=\sqrt{K^2-1}\int_0^{2\pi} L\sqrt{1+(R\kappa)^2/2}\,du.
\]
Any continuous family of registrations has the same induced action on integral homology at all times, so the transition between phases has the required identity after one common marking. This argument requires no prior match of meridian leaves by the registration.

If the two material metrics both lie in \([(1-\epsilon)g_*,(1+\epsilon)g_*]\), the transition map has \(K^2\le(1+\epsilon)/(1-\epsilon)\). With a lower bound \(b\) for \(R|\Omega_1-\Omega_0|/\int L\sqrt{1+(R\kappa)^2/2}\), this forces
\[
\epsilon\ge b^2/(2+b^2).
\]

## Directed integration on the actual two phases

At each selected rational time the existing finite Laurent identity for the signed radical and its derivative was used with the original physical normal. In cylindrical coordinates let \(\varphi'\) be the angular speed, \(D\) the exact physical center velocity, and \(n=(n_r,n_\theta,n_z)\) the original oriented normal. The integrand was
\[
[(D/|D|)\times n]\cdot(n_r'-\varphi'n_\theta,\ n_\theta'+\varphi'n_r,\ n_z').
\]
This expression is invariant under the common world rotation of the cylindrical frame. Every interval in each of two complete circles was covered by 16,384 directed cells. The number of cells is new integration of the twist. The previously completed global two-foot products were not repeated. The original curve has \(\kappa<1/0.586\) and the enclosed source arclength was less than 7.43410221. The two enclosures for \(\Omega/(2\pi)\) were \([0.88880332646,0.90157902166]\) and \([0.99323917929,1.00551974509]\), with displayed endpoints rounded outwards. Inserting the full intervals gives the stated lower bound.

For a nonround family converging to these circles in spatial \(C^1\) in the original coordinates, let \(K_\delta\) be a uniform two-sided Lipschitz factor from each nearby actual metric to its original circular metric. Then \(K_\delta\to1\). A hypothetical 1 ppm common registration for the perturbed family would induce, by composition, a circular transition of distortion at most \(K_\delta^2\sqrt{(1+10^{-6})/(1-10^{-6})}\). This contradicts the strict circular bound for all sufficiently small \(\delta\). The existence proof for small nonround families still supplies their stated geometry and equal area form. Those properties do not furnish a common full metric.

## A constraint for physically changing the axis and the sections

For an infinitesimal spatial change of the center curve, with a continuous periodic frame,
\[
\delta\Omega=\int (T\times T_u)\cdot\delta T\,du
=\int (T\times T_u)\cdot\delta C_u/L\,du .
\]
Indeed write \(\delta T=aN+bB\), \(\delta N=-aT+cB\), \(\delta B=-bT-cN\). Differentiation gives \(\delta\omega=c_u+(T_u\cdot N)b-(T_u\cdot B)a\); the derivative term integrates to zero. This derivative lets a new spatial axis enforce holonomy while its arclength is independently normalized.

There is also a direct finite bound on a nonround tube given in true meridian arclength coordinates by \(g=A^2du^2+(R\,dx+B\,du)^2\). Let \(\bar B(u)=\langle B(u,x)\rangle_x\). A closed one-form of meridian period \(2\pi R\), longitudinal period \(P\) and norm at most \(K\) obeys
\[
|P-\textstyle\int\bar B\,du|\le \sqrt{K^2-1}\int\sqrt{\langle A^2+(B-\bar B)^2\rangle_x}\,du.
\]
This follows from the same per-fiber mean and Cauchy–Schwarz inequality on the two components. A trial form \(R\,dx+s(u)du\) has norm at most \(\sqrt{1+c^2}\) whenever
\(\max_x(B-cA)\le s(u)\le\min_x(B+cA)\). Its period is the actual integral of \(s\). These formulas allow a quantitative check on new nonround physical candidates. For the numerical threshold above only the two certified circular phases were used.

Source `babef5b5ec2c6c6ed1b3d452869bcb6190a34b14`. [Run 48036737888](https://github.com/Rogerhu12/math-research-public/actions/runs/48036737888), job 147375320589, artifact 16155734641, 1,104 bytes, SHA256 `18193deb8430958ec7bd351abe28cdc33c67b9061077279c21d3bad8b0c60b90`. The artifact includes both exact phase numerators on the denominator 40, both twist intervals, the arclength and the outward-rounded common-metric bound.
