# A simultaneous signed block on 11377 original physical matching traces

At the R607 rotation lock, the finite shooting operator on the 91313 original slow traces and three controls has a principal physical block on **11377 traces** with a definite real part after an explicit diagonal row phase and sign. All cap and wave feedback in this assertion is the feedback of the original physical finite Schur operator. The 1575 traces of [R634](../results/R634-a-signed-block-of-the-physical-finite-matching-matrix.md) are included; 9802 additional traces are treated simultaneously. The free signs on the joint block consist of **5693 positive and 5684 negative** signs. The proof yields a signed quadratic lower bound in the true diagonal amplitude, as well as an unweighted lower bound \(1.41\). The earlier sharper estimate on its smaller principal block remains available.

The equivalent remaining problem has **79939 coordinates**, comprising 79936 slow traces including the mean and the same three original controls. The raw weak inverse on the complete eliminated exterior costs less than **14.286**, and its four-derivative graph estimate is below **51.091535** in the R619 weight specified below. This gives a quantitative physical inverse and a new remaining finite matrix. Its inverse and a verified nonlinear zero remain to be found.

## A signed diagonal before the fractional row

Write \(u=3x,\ \omega=2\pi\alpha,\ R_j=e^{ij\omega}\), and on the positive Hardy representation \(D_j=j\). Use the original R518 standardizations and the complete raw row \(A=d(-C_N,I)T(I,C_S)^t d\), \(d=D^{1/2}\), with its fixed outside factors. Neither cap has an internal cutoff, and both temporal signs and all angular orders are propagated between them. The [original signed two-leg row](2026-12-07-e68bc6c3-amplitude-locked-halfweight-cayley.md) has raw directional part
\[
 D(I+R)+(i/3)(-T_q+T_p R),\qquad \overline p=\overline q=3\beta,\quad\beta=\pi b .
\]
Here bars denote angular means and \(T\) multiplies by its symbol in Hardy coordinates. The bound on each mean-zero symbol divided by 3 is \(s=17.1\). After row dephasing by \(U_{jj}=e^{-i\pi j\alpha}\), keep the **exact** free-plus-mean diagonal
\[
 \Delta_j=2j\cos(\pi j\alpha)-2\beta\sin(\pi j\alpha)
 =2j\sqrt{1+(\beta/j)^2}\cos(\pi j\alpha+\arctan(\beta/j)).
\]
If \(d(j)=j\operatorname{dist}(j\alpha+b/j,\mathbb Z+1/2)>t\) and \(j\ge L\), then
\[
 |\Delta_j|\ \ge\ 2L\sin(\pi t/L)-2|\beta|^3/(3L^2).
 \tag{1}
\]
Indeed \(j\sin(\pi t/j)\) increases for \(0\le t/j\le1/2\), and \(0\le z-\arctan z\le z^3/3\) for \(z\ge0\). At the actual lock \(|\beta|<2.23\), hence the subtracted quantity is below \(10^{-8}\) on all retained exterior groups. On the exceptional set the same argument and the R612 arithmetic gap give \(|\Delta_j|>.57145549\). Thus the phase correction can remain in the diagonal with **no** geometric left multiplication on any group. In particular a very far physical rectangle remains a very far raw rectangle.

The first five exterior groups are specified by the following lower edges and ordinary thresholds. Below \(2^{48}\) every index that could fail the ordinary test for any \(b\) in the original R612 interval is left in the finite matrix. Above that edge keep the entire original exceptional set \(E\), whose unshifted angular distance to a half turn is at most \((65+.708)/j\). All other orders there belong to the last ordinary group. These sets are disjoint.

| Group | Angular range | Required threshold in (1) | Finite magnitudes retained in this interval below \(2^{48}\) |
|---|---|---:|---:|
|0|68500 to 74999|6300|1144|
|1|75000 to \(2^{19}-1\)|850|3312|
|2|\(2^{19}\) to \(2^{28}-1\)|425|5286|
|3|\(2^{28}\) to \(2^{34}-1\)|100|827|
|4|\(2^{34}\) and above, excluding \(E\)|45|867|

The first 68500 finite indices are \(0,\ldots,68499\). The [integer enumeration and physical comparison](2026-12-09-e68bc6c3-R634-simultaneous-physical-signed-block.mjs) explicitly checks inclusion of the resulting list in the original one. It emits either the remaining actual list or the 11377 removed indices with signs. For \(|2j\cos(\pi j\alpha)|\ge100000\) at \(72000\le j<75000\), \(d(j)\ge100000/(2\pi)-.708>6300\), proving inclusion of all R634 directions. For every newly eliminated index (1) gives \(|\Delta_j|>282\), so the free cosine has the same sign. The rational enclosures decide \(\lfloor j\alpha+1/2\rfloor\) without ambiguity at every removed index.

## Costs on the first three ordinary groups

Let \(N\) be the disjoint union of groups 0, 1 and 2. On the **single space** \(N\), after the free-plus-mean diagonal, the whole first variation of the wave without a cap insertion has norm bounded by
\[
 (2/3)1.000003\,X+2|\beta|<2126,\qquad X=1.21582^2(2150).
 \tag{2}
\]
This is the absolute true first-insertion estimate from [the original signed action and shells](2026-12-08-e68bc6c3-R617-signed-action-and-shells.md). It includes the actual Jost tests before separating their directions. The added scalar pays the removed mean. Applied as a quadratic-form bound in normalized coordinates, (2) costs \(2126\sum_{i=0}^2 w_i^2\|z_i\|^2\), where \(w_i\) is the reciprocal square root of the lower bound (1). It is unnecessary to spend the same operator norm in the nine distinct rectangles.

For the remaining repeated wave and cap terms on each rectangle use (1)–(2) of [the complete physical cap proof](2026-12-09-e68bc6c3-R617-whole-physical-cap-graphs-in-the-finite-matrix.md). The shell at the mean keeps the factor 100 on either interface, and the entire retarded propagator is between the outer insertions. On an edge at \(j\), each of the three bounds \(u_j,v_j,w_j^{\rm ret}\) can use its own *upper* bound for that same quantity. For example in a cutoff \(k\) with shell endpoints \(1,4,16,64,256,1024,2048,3072,\ldots,k\), omit endpoints outside its range and set
\[
 x=e(1)+\sum_{i>0}e(n_i)/(3n_{i-1}),\qquad
 y=96.086e(1)+\sum_{i>0} e(n_i)\min(96.086,g(n_{i-1})/n_{i-1}).
\]
Here \(e(n)\) is the minimum of the three [full signed/flat Jost leakage bounds](2026-12-09-e68bc6c3-R617-wide-physical-jost-rectangles.md), \(g(n)=\min(19.349,6.922+54000/n)\). In the same three slots the bounds are \(X^2/(6k)+Xx,\ X/(3k)+x,\ Yy+g(k)P_y/(2k)\), with \(Y=1.21582(8827)\), \(Y_S=1.21582(1902)\), \(Y_N=Y-Y_S\) and \(P_y=Y_S^2+.658Y_SY_N+.104Y_N^2\). Intersect these bounds with \(X^2/2,X,96.086Y^2/2\) separately. Every chosen cutoff is explicit in the reader; no single angular cutoff is imposed on the actual unknown.

On an individual cap shell \([m,M]\), use the smaller of the [translated two-way physical bound](2026-12-09-e68bc6c3-R617-separated-physical-cap-bands.md) and the [untranslated complete graph bound](../results/R616-complete-physical-caps-at-the-explicit-rotation-lock.md) for the largest tabulated cutoff \(\le\min(j,m)\), when available. That latter bound follows directly by compressing both sides of the R616 square. The final shell \([m,\infty)\) uses its single complete untranslated bound. The finite shell width is 1024. In each directed pair \(i,j<3\) the last infinite shell starts at the corresponding entry of
\[
 \begin{pmatrix}45056&49152&61440\\49152&49152&53248\\61440&57344&65536\end{pmatrix}.
\]
Both interfaces in a given rectangle use the same partition, so the free double-cap sum retains all coincident shells. The nonfree double-cap sum includes every ordered pair, and each single-cap term keeps the original .817. The two leading single caps use \(1.155\) times the actual R616 north/south sum for the common minimum endpoint; all first-group endpoints are at least 68500. This yields the following directed error prices on \(N\), besides its one common term (2):
\[
 \begin{pmatrix}11410.311&5468.807&822.643\\
 2607.893&1204.253&231.390\\388.839&210.971&62.203\end{pmatrix}.      \tag{3}
\]

## Far blocks in their actual coordinates

For the raw physical block from a bounded interval of upper magnitude \(K\) to a higher interval of lower magnitude \(J\) with \(J\ge2^{28},K\le J/64\), and in the reverse orientation, use the [full cap-to-cap off-cone estimate](2026-12-08-e68bc6c3-R607-optical-boundary-off-cone.md). In particular this applies to the pairs \(03,04,13,14,24\), and from all groups except group 4 to \(E\). In each pair the lower end of the high interval and the upper end of the low interval are fixed finite numbers not exceeding \(2^{48}\). Its exponential decay exponent there is at least \(2^{28}(.000060-.000795/64)>10000\), and its prefactor is below \(2^{380}\) including up to 16 on each outside normalization. As a function of the high cutoff the exponential dominates \(1+J\) thereafter. The price is below \(10^{-8}\) per ordered pair. These rectangles use the actual raw transfer in both directions, with all angular orders in each cap and both temporal signs in the wave. No estimate on individual entries of a fractional row multiplier is required.

For \(23,32,33,34,43,44\), use the corresponding *raw* \(c_{ij}\) of the original 75000 complete-cap calculation. The change of angular threshold only changes the subset of the rectangle; its endpoint estimates used full angular half-lines. Group 2 has minimum \(2^{19}\ge75000\), while the other two begin at the original \(2^{28}\) and \(2^{34}\). The residual is measured against the signed single-leg terms. Put their nonconstant part back with its full norm \(2s=34.2\). The resulting respective prices are below \(297.745,\ 332.066,\ 96.138,\ 62.173,\ 62.201,\ 59.399\). The diagonal phase on the physical row has norm one.

On \(E,E\) keep the original raw price \(c_{EE}<.362944\). A nonconstant Fourier shift of either individual plane symbol through \(K_*=150000000\) misses the exceptional square. On the pair \(4,E\), in either direction, its reached ordinary prime divisor has squared reciprocal factor at most \(1/d_*\), with
\[
 d_*=4\left[(2^{48}-K_*)\left(\frac1{6\sqrt3K_*+846.5}
             -\frac{65+.708}{2^{48}}\right)-.708\right]-10^{-8}>835^2.
\]
This is the original quadratic lock separation, with the \(10^{-8}\) allowance of (1) for the exact raw amplitude. It requires only the unchanged exceptional criterion and the lower ordinary angular cutoff reached by a nonzero shift; group 4's new threshold does not enter. Indeed \(|\sin\pi x|\ge2\operatorname{dist}(x,\mathbb Z)\) for distance at most \(1/2\). Beyond the fixed Fourier degree the analytic tails of the individual signed symbols cost less than \(10^{-8}\) by the .00042 strip, geometric summation and the \(10^{12}\) coefficient bound in [the complete four-derivative estimate](2026-12-08-e68bc6c3-R619-shifted-four-derivative-matching.md). Thus the two group-4 arms cost \(w_4c_{E4}+34.2/\sqrt{d_*}+10^{-8}\) and \(w_4c_{4E}+34.2/\sqrt{d_*}+10^{-8}\). The other four exceptional arms cost at most \(10^{-8}w_i\) apiece. The exceptional diagonal has signed real part greater than \(.57145549-c_{EE}-10^{-8}\).

## Coercivity on the original finite coordinates

Dephase and left multiply each row by \(\operatorname{sgn}\Delta_j\). For ordinary group \(i\), divide both sides by the positive square root of the **exact** \(|\Delta_j|\); leave the exceptional block unscaled. For the five ordinary groups let \(p_{ij}\) be the raw prices above (exclusive of (2)). A lower quadratic comparison matrix has ordinary entries
\[
 F_{ij}=\delta_{ij}-w_iw_j[\max(p_{ij},p_{ji})+
                      2126\,\mathbf1_{i=j<3}].
\]
For its exceptional column and row use the negative half-sum of the two corresponding oriented arms, by the real-part triangle inequality; use the preceding exceptional square on the diagonal. No symmetry of the true generator, either cap perturbation, or the shooting matrix is assumed. The same quadratic inequality applies to adjoints. Put \(D_w=\operatorname{diag}(w_0,\ldots,w_4,1)\). Directed elimination gives the two inequalities
\[
 F>.070 D_w^2,\qquad F>.005I.                             \tag{4}
\]
In order, the six pivots for the first bound exceed \(.65320,.15661,.09610,.16305,.65611,.00894\). For the second they exceed \(.64821,.14993,.08721,.08846,.53874,.04572\). Thus the full raw exterior on the graph domain of its principal diagonal has inverse below \(1/.070<14.286\). More explicitly, the signed normalized form is a bounded operator with positive real part on the six-group Hilbert sum; its adjoint has the same lower bound and it is onto. Undoing the two exterior weights gives the weak inverse estimate from the first inequality. The bounded lower-order perturbation of the closed raw diagonal gives the corresponding original graph-domain solution.

Let \(P_o\) be the first exterior of R634 and \(Z\) the 11377 formerly finite coordinates now added to it. For \(z\) supported on \(Z\), solve the original \(P_o\) equation with zero residual there. Dropping its old invertible left compensation gives exactly the same \(P_o\) equation. The second inequality in (4), applied to the joint vector \((x_{P_o},z)\), then gives the following directly for the **old finite physical Schur matrix**:
\[
 \Re\langle (\operatorname{sgn}\Delta)\,U\, S_{ZZ}z,z\rangle
         >.005\sum_{j\in Z}|\Delta_j|\,|z_j|^2 .
\]
The old zero-residual rows contribute exactly zero, including the exceptional rows. In particular the right side is \(>1.41\|z\|^2\), and division on both sides by \(|\Delta|^{1/2}\) gives an inverse bound 200 in the diagonally preconditioned norm. The bound is positive or negative on each of the two free-sign subspaces before applying the sign, and remains valid jointly with the displayed left sign. The new finite matrix is the exact Schur complement \(S_{YY}-S_{YZ}S_{ZZ}^{-1}S_{ZY}\), with its affine right-hand side and both back substitutions as in R634. Here \(Y\) still contains the mean, all three physical controls, the corresponding conormal rows, both original gauges and the phase. All 11377 columns are removed through their joint physical inverse.

Finally the finite complement of the enlarged raw exterior is still contained below \(2^{48}\). Apply the finite-ended two-cap arm proof (1)–(3) and inverse transfer of [R619](2026-12-09-e68bc6c3-R619-four-derivatives-after-both-full-cap-eliminations.md) with this new raw mask and its new weak inverse bound. That argument depends on the upper support of the finite complement and the weak bound, not its size or angular lower edge. It compares to the original 170000 exterior on its original independent cap ports and therefore retains the two cap-interface difference terms. With \(\theta=2^{-440}, W=(1+2^{-120}D)^4,\ g=\sqrt{1+\theta^2 W^2}\), the raw \(g\)-inverse norm is at most \(\max(51.091534,1/.070)+2^{-36}(51.091534)/.070<51.091535\). Its norm in the single weight \((1+2^{-230}D)^4\) is below 817.465; ordinary \(D^4\) costs an additional factor at most \((1+2^{230}/68500)^4\). These are estimates at the fixed actual lock, not quantitative continuation along a proposed family.
