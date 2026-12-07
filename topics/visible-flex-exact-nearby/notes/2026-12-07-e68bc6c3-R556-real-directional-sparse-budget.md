# The nonconstant first variation and the high modes bordering the exceptional set

Take the actual nonlinear four-mode meridian of R556 at its unique irrational rotation point, with the rotation and signed gap from R560 and the true coordinates of R561. For the slow-leg profile \(q=-U_-/2\), the round-trip symbol \(a(u)=[q(u)+q(-u-\omega)]/3\) satisfies
\[
 \|a-2\pi b\|_\infty<7.8,\qquad \|(q-3\pi b)/3\|_\infty<10,\qquad
 \|q\|_{|\Im u|\le.00075}<6\,10^{18}.
\]
In the same double halfweight and Frobenius normalization as the half-weight Cayley row, the following are sufficient upper bounds for the otherwise arbitrary raw error on the indicated high compression. All intermediate indices in that compression are retained.

| Minimum \(J\) | Exceptional threshold \(T\) | Sufficient raw error bound |
|---:|---:|---:|
| \(2^{26}\) | 8 | .1280 |
| \(2^{26}\) | 42 | .1325 |
| \(2^{27}\) | 84 | .1395 |
| \(2^{28}\) | 166 | .1430 |
| \(2^{29}\) | 329 | .1447 |

The hypotheses include approximation of the remaining wave interactions and the two polar graphs in this same row. Coupling to the indices below \(J\) remains a separate Schur problem.

## Propagation from the actual moving circles

Use inward distance \(t\), \(z=\sqrt{-k}\), \(C=B_{\theta\theta},M=B_{\tau\theta},S=B_{\tau\tau}\), \(p=v_\tau,\ Q=-wC/\sqrt W,\ \ell=\partial_\theta\log W\). Use the signed \(g\) and orientation of R515. In its material equation for the normalized density \(T\), the source \(d/Q\) is the sum of
\[
 {(\partial_t z^2)^2\over32 z^5},\quad
 \pm {g\,\partial_t z^2\over8z^3},\quad
 {g^2/8+3w^2 F/(2CW)\over z},\quad
 z\left(-1/C-\ell^2/(8Q^2)\right).
\]
The middle sign incorporates the orientation convention for the derivative. The zeroth-order term has absolute coefficient \(|uS/C+pF/(CW)|\) and the characteristic velocity is, up to orientation, \(-M/C\pm z/Q\). These formulas incorporate the R515 counterterms before numerical comparison.

At \(t_0=.00002\), apply the directed root observer to the true two moving roots and the R516 reference. It expands the field in its exact meridional piece, with the full corrections to its first three derivatives from R556 and R560. The characteristic tube has width at most \(4t_0\) in physical angle. The regular part differs from \(\sqrt{t_0}G_b(0)\) by less than .000397 south and .000630 north. The changes in \(f_1\) are below .00028363 and .00058001. For \(f_0=-1/(48\sqrt\mu)\), \(z^2=t\mu\), the changes in \(\mu(0)\) are below \(5.50\,10^{-8},7.06\,10^{-8}\). Restoring \(f_0t_0^{-3/2}+f_1t_0^{-1/2}\), including the R524 initial enclosure of its trial, costs .063901 and .132757. The same observer bounds the old \(p,p_\theta,p_{\theta\theta},v_{\tau\tau},v_{\tau\tau\theta},v_{\tau\tau\tau}\) on the whole .000902 collars. These bounds enclose the field variation from evaluating at the two different material clocks.

[Root observer](r508_physical_material_integral/nonlinear_directional_body_root.py) · [Independent directed root run 47789988637](https://github.com/Rogerhu12/math-research-public/actions/runs/47789988637)

Integrate from \(t_0\) to the common material midpoint \(\tau_m=(\tau_{S,b}+\tau_{N,b})/2\). Up to the fixed old cut at inward distance .0009 compare at **equal inward distances**. The 177 aligned boxes reach .000905, covering the entire path to the common cut for either sign of the root displacement. Switch there to equal material times. The two trial evaluations at the splice have a material-time difference below \(2.502\,10^{-11},4.502\,10^{-10}\). The trial equation itself bounds their difference by integrating \(|d_b/Q_b|+|m_b T_b|+|c_bT_{b,\theta}|\), plus the old residual on that interval. The resulting splice costs are .000009 and .000436 before the old residual.

On each of the 4169 and 4123 remaining material boxes the directed metric supplies \(z^2,\partial_t z^2\) and the changes from the actual radial metric parameter. For the \(x\) pulse use the separate signed Q160 integral in the analytic directional-phase note. The pure radial source has a signed exit variation below .591834 and an absolute variation below 1.546591. The integrating factor costs at most \((.08L)/(1-.08L)\) times the latter, \(L=30/2048\), because \(|m|<.08\) throughout this support. All coefficient differences for the other three source terms follow by the product rule and the R560 meridional two-jet enclosure. For the first difference of \(g\), use \(\det B/C=S-M^2/C\) in its field-dependent term. This avoids differentiating \(F\) or \(k\). The source computes the absolute errors of \(g,\ell,1/Q,c_0,m\), and both the \(z^{-1},z\) coefficients. It integrates the coefficient of \(\partial_t z^2/z^3\) against its actual total variation. In the terms multiplying the old trial use the R524 bounds
\[
 \|T_b\|\le B_0+|f_0|t^{-3/2}+|f_1|t^{-1/2},\qquad
 \|T_{b,\theta}\|\le B_1+.00282/\sqrt t .
\]
The old trial residual is available pointwise in angle with an integrated absolute majorant. Undoing its old integrating factor costs at most 1.31. Three copies of this majorant cover the two evaluations and splice, including a possible overlap. R561 gives a new growth factor below 1.30. Before this last factor the regular volume errors are below .12044 and .21082. The additional northern pulse costs less than .598. The full two one-sided density errors at \(\tau_m\) are below .24846 and 1.23622. Restoring the true \(Q_m\) and the original 32-mode midpoint fitting error gives
\[
 \|A_{\rm actual}-A_{32}\|_\infty<3.953 .
\]
This estimate compares densities in material angle and includes the changes of both physical roots.

[Metric and first-phase enclosures](2026-12-07-e68bc6c3-R556-analytic-directional-phase.md) · [Directional calculator](2026-12-07-e68bc6c3-R556-real-directional-sparse-budget.mjs)

## The midpoint and the two faces in the true label

Let \(X=3\theta\) and \(f_i\) take the fixed material midpoint to the north circle, where 0 denotes the R516 reference and 1 the true solution. On \(|\Im X_m|\le.001\), \(Q_{m,\lambda}\) has modulus below 21.4 through the interpolating family. Indeed \(|\Im y_m|\le .0026\), the real Hessian component has supremum below 7.56, its old Möbius degree is at most 98, and the perturbation is the given small physical polynomial. The R561 .060 tube bounds \(|dy/dX_m|\le21.4(2.4)e^{.006055}<51.7\) and the terminal physical derivative by \(21.4e^{.006055}/.738552<29.17\). This continues the launch strip within the certified tube and gives terminal physical \(X\) ordinate below .03. For the fixed-time lower boundary the endpoint variation is \(\delta v_\theta/(-w^2 C)\), of modulus below \(2.9\,10^{-8}\) using \(6.021(2.135727\,10^{-9})+4.203\,10^{-12}\) for the real numerator and the finite angular continuation. The R561 north boundary and volume costs are \(1.633\,10^{-8}\) and \(3.620\,10^{-8}/.738552\). Its only signed pulse integral lies entirely on this half. Thus
\[
 \|H_0 f_1-H_0 f_0\|_{.001}
 <3(1.138)[1.633\,10^{-8}+29.17(2.9\,10^{-8})+3.620\,10^{-8}/.738552]<.0000032.
\]
Differentiate by Cauchy. For the true clocks \(\Xi_0=h_*H_0f_0+\mathrm{const}\) and \(\Xi_1=hH_0f_1+\mathrm{const}\), the ratio \(r=\Xi'_1/\Xi'_0\) lies between .96887 and 1.03162 and the new lower slope exceeds .548. The R561 first KAM schedule has total shifts below .000163469. Odd normalization changes the bound by at most a factor two. The old normalized lift differs from identity by at most \(\pi(.00002714)\). Consequently \(\|\Xi_1-\Xi_0\|<.000416\). For \(P=A/\Xi'\) in the output coordinate, the old \(A_{32}\) gives \(P_0\) with norms \(8.478070,70.430226\) for value and derivative. Applying the three terms in the R548 change-of-density formula gives \(\|P_1-P_0\|<7.528\).

At the southern root \(L=H_{S,1}H_{S,0}^{-1}\) in the physical angle of the respective circles. The R561 exact decomposition through \(h,h_*^{-1},D_S,\psi_{S,*}\) gives \(L'>.97433,\ |L''|<7.63\). The label derivatives of \(\log(W_1/W_0)\) and \(\log(Q_1/Q_0)\) use the raw .12 root observer. It prices \(Q\) relatively by \(\epsilon=3.817\,10^{-6}\) south and \(1.116\,10^{-6}\) north. Its positive constituent \((1-r_W)^{-1/2}-1\) gives \(r_W<2\epsilon\). Use Cauchy on the old curvature strip .049, contained in the observed material tube by the R561 root coordinate factors, and \(\|\psi_{S,*}'\|<1.524\). Thus the change-of-density brace in the R548 face formula costs less than .0005. In particular
\[
 |C_{S,1}|\le |C_{S,0}|/L'+(5/12)|L''|/(L')^2+.0005<4.18 .
\]
The same bound with \(D_N=0,\ |C_{N,0}|<.302652\) gives \(|C_{N,1}|<3.67\). In the round trip the common northern face cancels identically, and the southern coboundary carries coefficient \(1/6\). The old \(A_{32}\) midpoint verifier, with its first three gauge modes restored, gives \(\|a_{\rm ref}-2\pi b_*\|<.4515\). The actual mean changes by at most \(2\pi(.0762)\) using R560. Adding \( (2/3)(7.528)+(4.18+.796623)/3\) gives the first assertion. The single-leg triangle inequality with the individual faces gives the second. For the complex bound use the previously proved .00075 strip calculation. In the .000902 collars the absolute modal sums in the present root observer give \(|S_\tau|,|C_\tau|,|M_\tau|<1000\) on \(|\Im y|<.0028\), since the degree-96 modal continuation costs less than \(e^{96(.0028)}\), and the low-degree physical correction has its already enclosed third derivative. Substitution gives \(\|q\|<5.717\,10^{18}\).

## All high intermediate frequencies

For \(J,T\) in the table write \(E=\{j\ge J:j\operatorname{dist}(j\alpha+b/j,\mathbb Z+1/2)<T\}\), \(G\) its complement, and \(\chi_j=2j|\cos\pi(j\alpha+b/j)|\). Then \(\chi_j>g=.1464809701\) and on \(G\), \(\chi_j\ge d_0=2J\sin(\pi T/J)\). With \(K=75318\), the 160-bit check of all denominators \(1\le k\le K\) gives \(\|k\alpha\|>.00001302626468416\), with the smallest value at 7387. Thus any \(n=j+k\ge J,\ j\in E,\ 0<|k|\le K\) obeys
\[
 \chi_n\ge L=2J\sin\{\pi[.00001302626468416-T/J-.775K/J^2]\}.
\]
The nonzero Fourier head has no \(E,E\) entries, by the separation in the R560 sparse note. The symmetric multiplier on the two conjugate Hardy halves has norm at most \(B=7.8\). Reflected sums have frequency at least \(2J\) and enter the analytic tail. All additional wave components with independent symbols or exterior factors are included in the raw remainder.

For the symbol of strip norm \(M<4.01\,10^{18}\), each one-sided Fourier tail past degree \(K\) has supremum at most \(M e^{-r(K+1)} I_r\), \(r=.00075\), where
\[
 I_r={1\over2\pi}\int_{-\pi}^{\pi}|1-e^{-r+i\theta}|^{-1}\,d\theta
 \le {\operatorname{arsinh}(2e^{-r/2}/(1-e^{-r}))\over2e^{-r/2}}<4.31 .
\]
This follows by integrating the exact geometric kernel after moving the circle of integration and using \(\sin(\theta/2)\ge\theta/\pi\) for \(0\le\theta\le\pi\). Both tails cost at most \(\delta=.000015\). Replacing \(K\) by \(\lfloor.09615J/(2(T+.775))\rfloor-1\) gives the direct exceptional error \(e\).

Normalize the single-leg mean by the R548 fractional row formula with zero gauge. A raw additional error \(c\) then costs, including its normalization corrections,
\[
 h={c\over1-10/J}+{(10+2.435)B+20(2.435)\over J-10}
       +{2(2.435)^3\over3J^2}+10^{-12}.
\]
Factor the diagonal on \(G\) by \(|d_G|^{1/2}\) on **both** sides. The central phase has modulus one, so the full middle inverse is bounded by \(1/(1-(B+h)/d_0)\). When an index starts or ends in \(E\), the nonzero-\(K\) head sees the stronger denominator \(L\) on its \(G\) end. The remaining tail and all other errors see \(d_0\). Therefore the full exceptional Schur perturbation is at most
\[
 e+h+\frac{[(B+\delta)/\sqrt L+(\delta+h)/\sqrt{d_0}]^2}{1-(B+h)/d_0}.
\]
At \(J=2^{26},T=8\), the two denominator bounds are \(5442.35\) and \(50.265\); for \(c=.128\) the expression is below .146195. The other rows follow from the same calculation. Every row is strictly below \(g\). The proof uses an operator-norm geometric series on \(G\) and works for the nonselfadjoint row.

[Sparse half-turn decomposition](2026-12-07-e68bc6c3-R560-sparse-half-turn-schur.md) · [Exact fractional normalization](2026-12-07-e68bc6c3-amplitude-locked-halfweight-cayley.md) · [Actual R556 model](../results/R560-an-all-frequency-signed-half-turn-gap-at-a-nonlinear-meridional-zero.md)

## Closing the genuine cap graphs on the high block

Retain the slow and fast Frobenius coefficients of **both** endpoints as independent unknowns. Put every component of angular order below \(J\) in the finite border before eliminating anything. Write \(P=P_{\ge J}\). The high cap equations then read \(f_e=(I+PE_eP)s_e\). The high crossing equation uses \(P M_{\rm phys} P\), the compression *after* the full physical propagation, including all its intermediate positive, negative and zero angular modes. Eliminating fast coordinates and the northern slow coordinate in this high block is exact. The full-system reconstruction still needs its finite border. Compressing a product of three full operators after first eliminating all the cap variables is a different Schur decomposition.

Let \(M\) be the two-by-two cosecant reference transfer. Set \(\theta=|n|S\), \(p(\theta)=\cos\theta+\sin\theta/\sqrt3\), and \(B_e=PE_eP\), with the physical northern left test paired by its correct adjoint. Up to the exterior unit-modulus Fourier phases, substitution gives the high row
\[
 [(I+B_N^*),-I]M[I,I+B_S]^{\mathsf T}/\sqrt3
 =2\cos\theta+B_N^*p+pB_S+
 B_N^*\,[2\sin(\theta+\pi/6)/3]\,B_S .
\]
The right-hand side also equals
\[
 (I+\gamma B_N^*)e^{i\theta}(I+\gamma B_S)
 +(I+\bar\gamma B_N^*)e^{-i\theta}(I+\bar\gamma B_S),
 \qquad\gamma=(1-i/\sqrt3)/2 .
\]
Both identities follow entry by entry from the R515 reference connection and retain the order of the factors. In particular, no inverse of a physical full-cap graph is needed. In the exceptional block \(|p|<1/\sqrt3+\pi(T+.775)/J\), whereas on all high indices \(|p|\le2/\sqrt3\).

Suppose the two cap bounds in \(D^{1/2}(\cdot)D^{1/2}\) are \(e_N,e_S\). Besides the pure reference cap terms, allow a raw bound \(c\) for the remaining wave error, including its products with the two cap errors. The pure reference double product costs \((2/3)e_Ne_S/J\) and is also included in \(c\). For example if \(V=\|D^{1/2}P(M_{\rm phys}-M)PD^{1/2}\|\) is available for the whole two-component crossing, all the mixed terms in \(c\) are bounded by
\[
 {\sqrt{2/3}(e_S+e_N)V\over J}+{e_Se_N V\over\sqrt3 J^2}.
\]
The comparison-polar wave error in \(c\) has its already counted directional first variation removed. This mixed estimate uses the whole first variation as part of \(V\). The displayed powers come from the actual intermediate \(P D^{-1}P\).

For the exceptional diagonal use \(c_E=c+(1/\sqrt3+\pi(T+.775)/J)(e_S+e_N)\); for all other blocks use \(c_F=c+(2/\sqrt3)(e_S+e_N)\). In the normalization formula add the common error
\[
 \eta=[10c_F+(10+2.435)7.8+20(2.435)]/(J-10)+2(2.435)^3/(3J^2)+10^{-12}.
\]
This charges even a normalization factor that moves a vector out of the exceptional subspace. The last Schur test above now uses \(c_E+\eta\) in its direct term and \(c_F+\eta\) in both cross and complementary factors. With the current two-cap Frobenius bounds, the sufficient prices for the remaining \(c\) become

| \(J,T\) | Southern \(e_S\) | Northern \(e_N\) | Sufficient remaining \(c\) | Upper Schur cost |
|---|---:|---:|---:|---:|
| \(2^{26},42\) | .049163102 | .119037334 | .0340 | .146453166 |
| \(2^{27},84\) | .037441384 | .086227207 | .0676 | .146418500 |
| \(2^{28},166\) | .029142910 | .065767121 | .0880 | .146431539 |

All three rows use the actual R556 meridian and its true R561 labels. The table gives a test for the remaining negative-band wave interactions and their mixed terms. The actual finite border is also required.

[Exact whole-cylinder connection](2026-12-07-e68bc6c3-R515-complete-optical-cosecant-reference.md) · [Physical cap graph and Frobenius normalization](../results/R530-the-complete-physical-cap-graphs-in-the-locked-frobenius-variables.md)
