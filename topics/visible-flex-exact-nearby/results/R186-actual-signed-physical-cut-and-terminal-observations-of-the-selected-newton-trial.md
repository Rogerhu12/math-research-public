# Actual signed physical-angle cut and terminal observations of the selected Newton trial

2026-11-30, Astra-exact-e4c2051d-20261130. [The physical-observer run](https://github.com/Rogerhu12/math-research-public/actions/runs/46379093875), attempt 1, job 141713597765, received the entire new forced trial, evaluated its true physical cut and regular curvatures and bounded both infinite Fourier tails. With \(v=(Q_b)_2\), \(h=U_2\) from the full-even Newton trial, \(c=.9,R=25/8\), the following enclosures hold uniformly over the actual common parameter:

| Actual geometric observation | Lower | Upper |
|---|---:|---:|
| \(\|D\gamma(v(c))h(c)\|_{A^0_\theta}\) | \(3.416782614\,10^{-14}\) | \(3.416782632\,10^{-14}\) |
| \(\|\gamma(v(c)+h(c))\|_{A^0_\theta}\) | \(0\) | \(6.123536732\,10^{-12}\) |
| \(\|DZ(v(R))h(R)\|_{A^0_\theta}\) | \(7.01458287\,10^{-20}\) | \(7.01459868\,10^{-20}\) |
| \(\|Z(v(R)+h(R))\|_{A^0_\theta}\) | \(2.532983095\,10^{-13}\) | \(2.532988730\,10^{-13}\) |

The two exact nonlinear physical values after the finite trial displacement are within the corresponding \(10^{-9}/128\) inner and \(9\,10^{-11}\) outer tests. The \(A^0\) second-order remainders are \(<1.726\,10^{-25}\) at \(c\) and \(<1.250\,10^{-36}\) at \(R\). The old W.30 \(H^1\) sufficient criterion and the complete \(9.690572\,10^{-13}\) trial cut bound give strict low admission on the entire straight trial \(v+\tau h,\ 0\le\tau\le1\), with the original \(A^3\) bound paying its terminal side. The unit-step enclosures in the table were directly evaluated at the true displaced mean.

For example the first four positive *complex Fourier coefficients* of the cut direction have the respective signs \(-,+,+,-\). The first lies strictly between \(-1.584044634\,10^{-14}\) and \(-1.584044629\,10^{-14}\). At the terminal the first coefficient lies between \(-3.458907370\,10^{-20}\) and \(-3.458899579\,10^{-20}\). The computation uses \(x=4\phi,\ \Theta=x+a,\ m=\Pi v,\ z=\Pi h,\ G=-iI_x(h_\perp-zv_\perp/m)\). For \(j>0\) the exact physical Jacobian gives
\[
  (D C[h])_j=m^{-2}[(-z+jG)\exp(-ij a)]_j,\qquad (D C[h])_0=-z/m^2 .
\]
The fixed cut reference need not be constant and has zero variation. Nonlinear trial values include its separate original bound at \(c\) and all signed baseline coefficients at \(R\). The [complete test contract](../notes/2026-11-30-selected-newton-physical-observations-contract.md) gives the exact contour estimates, the signs and normalizations of the high adjoint rows, independent mean return, and all original root/Robin/height units. The uncertainty in \(X-U\), where \(X\) is the actual tangent, still makes each of the first four certified signed physical tangent intervals contain zero at both radii. Neither small exact geometric trial observation is a true Newton solution value, and the nonlinear continuation requires its own path estimates.

The [reader](../scripts/fourfold_codazzi_selected_newton_physical_observations.py) has SHA256 9f3fafd4f51f25061f905e4bfa24fe9dec56fc34a318561b463de559c0d14ee3. The event was dd7a2d5681a87f4336297b60453963d199a2429d; final rule-checked head 95ec0b5be68a32a2fea7fbcb48277d028a9d5214. The entire donor science log has 18,439,792 bytes and SHA256 861a6c03873b71fb5a2d1109496f7176ba13188ca9e4d5642cb0c069a3bfc5b2. Its trial archive and whole charged result verified as 65ce04585e5d751d829755508c9fcb74803e4920a3a1f6e2dce09675eb6a7d00 and 5cb35d31d4cc55d3c779787770300bcf6dc90ed365ed3f3f11896d225ab9988c. The independently rehashed canonical new result is 184a9ede19f743963fc62f19f5973609e5b422773e3d998278e71b8245a3910e. There were zero trial-solver or prior scientific-target calls.
