# R403. A certified full circular curvature row on a finite-amplitude strict positive cut

Take the fixed positive-cap metric of [R395](R395-spherical-pole-positive-cap-with-complete-finite-budget.md) and the 48 exact signed decimal mixed coefficients $b_{2j}$ in [the pinned generator](../notes/2026-12-05-a95a6ced-positive-cap/design.mjs). In the inward physical arclength $y$, take the strict cut $\epsilon$ defined by the second skipped shooting interval in that generator ($\epsilon\simeq .01649258$). The boundary primitive is $Q=a_*^2\sum_{j=1}^{48} b_{2j}\cos(2j\theta)/(2j)$, where $a_*$ is the radius at the zero of $K$. Prescribe this entire $Q$ on the strict cut. The actual positive disk from [R399](R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md) then has a circular normal curvature $C_\epsilon(\theta)$ satisfying
$$
 \left\| C_\epsilon-\frac{K_\epsilon+B_\epsilon^2}{\widehat A_\epsilon}\right\|_\infty<.0036,\qquad
 B_\epsilon=Q_\theta/a_\epsilon^2,\qquad \widehat A=\widehat q_y/a.
$$
Here $\widehat q$ is the fixed physical trial defined in the proof. The two symmetry axes satisfy
$$
 .59425642243685528<C_\epsilon(0)<.59654407583719844,\qquad
 .79925051008295085<C_\epsilon(\pi/2)<.80339418244935035 .
$$

## Proof

Use the complete trial $\widehat q$ and the radial correction $f$, with $f(\epsilon)=0$ and $f_y=aW$, in the [comparison proof, checker specification and individual receipts](../notes/2026-12-05-a95a6ced-positive-cap/proof.md). For the exact metric, the verified pole condition puts its Gaussian amplitude in $(3.366704016,3.366704017)$. The signed residual of $\widehat q+f$ is strictly positive and that of $\widehat q-f$ strictly negative on all 977 closed annular cells, counting the 31 adaptive bisections of 946 base cells. These bounds cover all angles by reflection. On two complete circles the upper and lower comparisons cross an explicit smooth nonumbilic spherical-cap solution, with strict margins respectively greater than $.00004900$ and less than $-.00004881$. The minimum of the two upper branches and maximum of the lower branches extend the comparisons to the regular pole. The maximum principle traps the true disk between them. Its boundary primitive agrees with both trials, so the inward derivative comparison and Gauss give
$$
 \frac{K_\epsilon+B_\epsilon^2}{\widehat A_\epsilon+W_\epsilon}
 \ \le C_\epsilon \le\
 \frac{K_\epsilon+B_\epsilon^2}{\widehat A_\epsilon-W_\epsilon}.
$$
The full-circle interval tests give $\widehat A_\epsilon-W_\epsilon>.11968545$ and
$$
 .0036\widehat A_\epsilon(\widehat A_\epsilon-W_\epsilon)-W_\epsilon(K_\epsilon+B_\epsilon^2)>.00000559363 .
$$
These prove the asserted sup bound. At the axes $B_\epsilon=0$, and direct outward-rounded evaluation gives the displayed endpoint intervals.

The reference and all six residue classes completed successfully in [run 47464655392](https://github.com/Rogerhu12/math-research-public/actions/runs/47464655392) at source commit `a3be7c395429f25c8caf8a49c7acb08af6b948c5`. Each regenerated the same exact trial bytes, SHA256 `7ea2f27e7605b028157959ae4af681cb9d3bd441ca9d82204880fe4f673c6ccf`. The proof records the seven output digests and the positive signed margins for every shard. The 48-term boundary input is one explicitly prescribed Fourier polynomial. Extending the pointwise estimate to the zero-curvature rim, prescribing the true negative waist trace there, and proving equality of the complete two circular curvature rows remain open.
