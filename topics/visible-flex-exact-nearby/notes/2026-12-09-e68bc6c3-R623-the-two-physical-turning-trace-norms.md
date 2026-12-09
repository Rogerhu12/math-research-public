# Evaluation of both moving material conormal rows in their installed trace norm

Use the two R623 physical fields in south-to-north and north-to-south order. The projected pressure is in the orthonormal material basis \(e_0=1,\ e_j=\sqrt2\cos(3j\theta)\) for circle measure \(d\theta/(2\pi)\). This calculation concerns the two traces at the *interior turning times*. Both original polar cuts, their mean and their own functional errors are included separately in the positive material defect proof, e76a1def7de5aa0f851a12b61ce05ded4264282f. The signed center of each turning impulse already cancels in the assembled retained row. Its true conormal uncertainty and the displacement of a centered discrete evaluation are the terms below.

Take \(w_+=(33/64,1)\), \(w_-=(1,-5/8)\). All squared prices in the table are divided by \(|w|^2\). Use the same two floors, \(R=2.1\,10^{-6}\), and profiles 4 and 9, respectively, as in the signed witness corner proof 5f812646466ab028e3e8ac879e307b1be6dfb612. In the original three slots the lower weight is principal divided by \(2(1+1/.90)\) plus the floor. Add one quarter of the installed extra principal profile on the radial and angular slots only. The reader rounds these lower weights down.

| floor | ray | retained | derivative complement | full \(H^1\) complement |
|---|---|---:|---:|---:|
| \(4.79154174\,10^{-10}\) | \(w_+\) | 12.804676 | \(5.944727\,10^{-10}\) | \(5.944733\,10^{-10}\) |
| \(4.79154174\,10^{-10}\) | \(w_-\) | 9.364168 | \(4.458530\,10^{-10}\) | \(4.458534\,10^{-10}\) |
| \(2.43\,10^{-10}\) | \(w_+\) | 13.988668 | \(5.944727\,10^{-10}\) | \(5.944733\,10^{-10}\) |
| \(2.43\,10^{-10}\) | \(w_-\) | 10.276865 | \(4.458530\,10^{-10}\) | \(4.458534\,10^{-10}\) |

These are upper bounds for the normalized squared dual price of both uncertainties and both centered displacements together. Each row uses the actual physical trace weight and remains valid for the continuous radial argument.

## Material trace energy

For \(n=3j\) write the three installed coefficients on an original radial element as \(T,A,V_0>0\), set \(V=V_0+n^2A\), and retain \(\int T|y'|^2+V|y|^2\). At the original interface 2032 split the two halves with a free endpoint on each side. Allow the original exterior endpoints to be free as well. This relaxation is valid for every original continuous test and lets the two traces be estimated by independent half energies. For one piece of width \(d\), whose opposite boundary already has stiffness \(k\), exact minimization at fixed height on the new face gives
\[
 k_{\rm next}=s\frac{k+s b}{s+k b},\qquad s=\sqrt{TV},\qquad b=\tanh(d\sqrt{V/T}).
\]
It follows by solving \(-Ty''+Vy=0\) or completing the one-dimensional quadratic form. It increases in \(k\), and its derivative with respect to \(b\) has the sign of \(s^2-k^2\). Use both endpoints of the envelope \(x/(1+x)\le\tanh x\le\min(1,x)\), \(x=d\sqrt{V/T}\). Start each free boundary at \(k=0\). On the element containing the turning interval both partial widths are allowed to vary through their actual bracket, further expanded by \(2\,10^{-16}\) in the implementation. Add the two positive lower endpoint stiffnesses on that half. The reciprocal \(K_j\) bounds the squared evaluation norm at every true turning time in the bracket. The computation uses extended precision, inflates the two endpoints of the tanh envelope by \(3\,10^{-15}\) in the adverse direction, lowers every update by \(4\,10^{-15}\), and finally lowers each sum and raises its reciprocal again. At most 4119 original cells occur, and every internal sum and product in the update is nonnegative. The larger trace kernel also bounds its restriction to the retained test space.

For a zero-node radial derivative orthogonal to local degrees 0 through 5, the squared norm of evaluation is the \(L^2\) error of a step after its projection to those six Legendre polynomials. With \(x=(t-l)/(r-l)\) at the bracket midpoint and \(L_i=P_i(2x-1)\), it is
\[
 (r-l)\left[x(1-x)-\sum_{i=1}^5\frac{(L_{i+1}-L_{i-1})^2}{4(2i+1)}\right].
\]
Add \(\sqrt{\text{bracket width}+10^{-16}}\) in norm and round upward. For the complete \(H^1\) test a zero-end function extended by zero also has the whole-line evaluation upper bound \(1/(2\sqrt{1+n^2})\) in squared norm. Use the smaller admissible bound only in that column. Thus the derivative and full \(H^1\) denominators stay distinct.

## Prices of the actual incident and remote rows

At its own incident end the true pressure witness error for unit \(e_{355}\) is less than .100210711 south and .438650217 north in \(H^{-1/3}\). Multiply by the actual launch height \(1/\sqrt{1134226}\) and by \(\sqrt{\max_j K_j(1+9j^2)^{1/3}}\). The zero-mode factor is one. At the remote end the prescribed height is checked coefficient by coefficient against the negative P7 endpoint. For each installed candidate of the *same* signed root stress, the full positive-wing row proof gives
\[
 |\delta p(g)|\le E\Big(\sum U_j|g_j|^2\Big)^{1/2}+b\|g\|_2 .
\]
The stored energy grid gives \(E\). Its registered trace grid preserves the corresponding numerical \(b\) after multiplying by \(\sqrt{.501}\) and adding the old admissible extension cost. Subtract only a lower bound on that old extension cost from the numerical upper bound, as implemented in actual_remote. The per-frequency extensions use the full natural polar graph and physical mean. One may take the minimum of this price \(E\sqrt{\max K_jU_j}+b\sqrt{\max K_j}\) and the original full certified row price times \(\sqrt{\max K_j/G_j}\), \(G_j=.501/\sqrt{1+9j^2}\). The allowed stress choices stay attached to their registered centers. The reader pays the change of arithmetic representation independently.

For movement of the *center*, take the stored positive pressure minus the corresponding signed canonical negative conormal, with outward sign \(-,+\) at the southern and northern turn. A degree-five derivative on the original element has point norm at most \(6/\sqrt{r-l}\); ordinary integration also costs at most the square root of the bracket width. Take the smaller retained price, using the local radial weight, and use the latter price in the unrestricted derivative complement. On the smaller floor the two movement prices alone are below \(6.009\,10^{-13}\) and \(1.779\,10^{-12}\) squared. At each end add the two columns against the absolute ray coefficients, add the movement in norm, square, then sum the two disjoint halves. This gives the table.

At the smaller floor the isolated north incident and remote retained prices in norm are below 3.314378 and 1.662001 on the first ray's installed weight. The isolated incident mean price is below 3.314378, and the separate 193..257 band price is below 1.939660. These individual diagnostics use the same whole uncertainty bound on separate restricted test spaces. They are not additive contributions. Refining the root bracket alone affects the small movement price. A signed full material pressure with a directional error estimate is still needed to reach the Schur scale with these inputs.

## Reproduction

Source r508_physical_material_integral/r623_two_physical_turn_trace_prices.py at b576051910b5830686e7a7c5a9fa6023e0cb7de3 and workflow .github/workflows/exact-nearby-e68-r623-two-physical-turn-traces.yml at cfd5e64fd5f46cecec827131a0b7dccb94aa5a17. Run 48272946166, job 148195220610, artifact 16268227661. ZIP SHA256 d7a5213ca89641b09917fe820b48f6371f6588204f6ec86a25ceb0441390ecc0. Member two-actual-turning-pressure-trace-prices.json SHA256 526b82f0f29bdcb1d2f076850fc2ef6035961e7c158d05a10bcd38d79bc65ed6. The actual pull at 2026-12-09T09:39:22.415093149Z returned 332110f0aa3d134496eb177afc71c4b9ad5ddb5d with root and topic rule blobs b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12. All input member identities and the per-end, per-band prices are checked in the source and preserved in the JSON.
