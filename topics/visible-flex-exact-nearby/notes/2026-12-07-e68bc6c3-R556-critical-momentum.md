# Complete critical impulse propagation at the nonlinear four-mode rotation lock

At the R556 physical solution with $|x|<3.25\,10^{-6}$, $y=0$ and $|\delta\eta|<1.335\,10^{-10}$, prescribe zero southern height and arbitrary southern material conormal $p_S\in L^2(d\theta/(2\pi))$. For the type-fixed scalar Hamiltonian of the negative band, the northern height satisfies
$$
\|T_{12}p_S\|_2<111.477129\,\|p_S\|_2\quad(p_S\ne0).
$$
If both ends are compressed to material indices $j\ge8$ in frequency $3j$, the constant is $25.266797$. Interior propagation uses every angular mode. These estimates enter the two-flux contribution to a matching matrix. The remaining single-flux and material wave entries depend on the same physical solution.

Use the R558 matched strong/primitive proof, including the mean, with the R556 metric and scalar $v_b+q_3+xd_1A+z$. The common section is the displayed binary64 material time $5.45176731631273$. The output densities at the two actual roots obey $0.67116<Q_S<2.57780$, $0.72563<Q_N<1.33921$ and $|\partial_\theta\log Q|<12.084,9.001$ respectively. In particular the choice of primitive includes the constant mode. At the common section the coefficient of momentum is below $3.098946$ and $-k<.156073$.

Inside the two moving-root collars put $t=|\tau-R|$, $-k=t\mu$. The aligned metric enclosure checks $\mu+t\mu'>\sup\mu/2$ on every cell. Outside the collars the signed logarithmic-rate integral can be bounded by the reference positive variation plus the complete variation of the relative logarithm. The directed latter costs are below $.000079433$ and $.004400856$. Relative curvature changes are below $.000021385$ and $.001521384$. This avoids division by a curvature interval meeting zero. [Metric variation](2026-12-07-e68bc6c3-R556-critical-log-curvature-receipt.json)

The complete material-time panel intersections number $1642$ from the south and $2198$ from the north. On each, $512$ closed angular cells enclose the true jets. Intersect the original physical scalar coefficients with the R556 tube. For $z$, the first directional table is scaled by $2.24$. Across these panels it gives $|z|<1.339\,10^{-8}$, $|z_\tau|<3.857\,10^{-7}$, $|z_\theta|<2.205\,10^{-8}$, with the last two costs obtained by multiplying each cell's normalized derivative by its own maximum radius. The fixed quintic and shell are then added. The difference of the scalar functions at fixed actual metric has physical angular degree nine. Each normalized Hessian difference is bounded by $.000032$, so its physical angular derivative is bounded by $.00032$ by Bernstein's inequality. This derivative applies to the finite difference, while the degree-96 Möbius scalar is differentiated in its true material coordinate. The unprojected $|F|<.0006$ is retained in the two transport equations. The resulting half-prices include the angular derivative of the drift and the physical density at the true initial roots.

Match each normalized dyadic input pair at the common section, taking the smaller of the two directed strong/primitive Wronskian bounds. The rows are the mean, $29$ individual dyadic bands and one unbounded tail. The tail against the finite rows is summed by a geometric square sum. The doubly infinite corner uses the smaller ratio estimate on each of the two frequency orderings. A positive weighted Schur test of this $31\times31$ matrix gives the constants above, with no truncation of intermediate frequencies. [Physical moving-root observer](r508_physical_material_integral/projected_critical_momentum.py) · [Dyadic matching](r508_physical_material_integral/matched_critical_comparison.py) · [Short receipt and remaining input cutoffs](2026-12-07-e68bc6c3-R556-critical-momentum-receipt.json)

## Arbitrary interior impulse times

For any two material times \(s,t\) in the open negative band of this same R556 solution, put \(z_s=\sqrt{-k(s)}\). The physical conormal-to-height block satisfies
\[
 z_s z_t\,\|T_{12}(t,s)\|_{H^{-1}_\theta\to L^2_\theta}<573 .
\]
This uses the full physical threefold circle and includes its constant mode. The four bounds for source/test half pairs \(SS,SN,NS,NN\) are respectively \(573,181,188,60\). Reversing the sign convention of inward momentum on the northern half preserves these absolute values.

Prescribe \((0,p)\) at \(s\) and \((0,q)\) at \(t\). Their conserved Wronskian equals the absolute pairing of \(T_{12}(t,s)p\) against \(q\), up to orientation. Evolve both homogeneous states toward the common middle section. If their times lie in one half, both evolutions use that same inward clock, even when the middle section lies outside the interval between \(s\) and \(t\). The existing observer integrates nonnegative upper rates, so every suffix is bounded by the full inward gain. With the squared energies in R558, the gains for \(E_0(\mu=1)\) are \(6.646966,2.180194\), and for \(E_1(\omega=4)\) are \(6.088851,1.923981\), in south/north order (run 47777342691, original two half receipts). At the input choose the zero-mean primitive of \(p-\langle p\rangle\). All its angular frequencies satisfy \(|n|\ge3\). Thus
\[
 z_s E_0(s)\le \max(1,\sqrt{10\sup_\theta(1/D(s))/9})\|p\|_{H^{-1}},
 \qquad z_t E_1(t)\le\sqrt{\sup_\theta a(t)}\|q\|_2 .
\]
Here \(a=W^{3/2}/(-C)\), \(1/D=w^2(-C)\sqrt W\). The R556 whole-cell bounds \(-C\in[.386,7.61]\), \(W\le4.426\) give \(a<24.123\) and \(1/D<16.012w^2\). The R500/R506 physical radius bound \(1.722\) with the R556 scale perturbation permits \(w<1.724\), including the aligned root collars. The middle Wronskian factor is at most \(\sqrt{.156073}\max(1,\sqrt{3.098946/4})\). Multiplying the four possible pairs of gains proves the result, first on smooth impulses and then by density. The root-to-root price in the first section remains the separate unweighted estimate.
