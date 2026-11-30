# A stable elimination of five genuine negative root Cauchy columns

**Proved on the original selected family.** Let $N:\mathbb R^5\to\mathcal Y$ send the five independent unrestricted physical root inputs $(u_1,v_1,u_2,v_2,\Pi v)$ to the full ordinary raw negative waist; all other root coordinates and independent volume/jump inputs are zero. Let $P$ extract the same five normalized coordinates at the waist and let $Q$ extract the entire orthogonal complement, including the frequencies above the trial band. Then
$$
 \sigma_{\min}(PN)>.6707159,\quad \inf_{\|t\|=1}\|Nt\|>.6708411,\quad
 \det(PN)>0,\quad \|QN(PN)^{-1}\|<.072028 .
$$
For $K=QN(PN)^{-1}$, other-source waist $w$ and prescribed five-row datum $p$, elimination of these five free columns leaves $Qw+K(p-Pw)$. The remaining-source map satisfies $\|Q-KP\|<1.002591$. Any positive-selected constraints on these root coordinates still enter a joint solution.

## Receipt of the original negative solve

[Run 46272639401/1, job 141376746709](https://github.com/Rogerhu12/math-research-public/actions/runs/46272639401/job/141376746709), event 4f0e06dd777e62e3e0f6b8945562553cd0aa4c48, completed the [original contract](../notes/2026-11-29-R150-finite-five-physical-negative-root-columns.md). The 35156047-byte provider log has SHA-256 7d124b14104cd3b53e99cdc375eef57bf9741679175e3b97647bf8896678059d. The producer source SHA-256 is bd7caf54ae1b6ed219fa5e6dba6b5629005ae64ece1e3e4ca7b39e0394819e8a. The 269 root and 2804 strict cells cover the negative interval, with ordered chain 91192c34c79fc99b0b733ea18270dfd071572bbc64acb23059195c27bcb21cf4. The canonical terminal SHA-256 is 6ce5c1c081e77bafc89fcb0b15c7400818fe77902b17a70c560ceb39dc153118.

The [read-only receiver](../scripts/fourfold_codazzi_r150_five_waist_receipt.py) takes the full original job log as its single argument. It checks every compressed/raw packet, canonical chained row, exact adjacent radial endpoints, prescribed root on the uncertain bracket, both outward cumulative windows, the last signed $193\times5$ state, the original two signed old-circle primitive-and-mean centres in their combined packet, and the five certified error conversions. The original terminal's sufficient test passed with $\rho<.000004862$ and $\sigma_{\min}(PN)>.3948791$. The receiver makes zero original scientific calls.

## Full-space bounds

Let $W$ be the archived signed waist centre, padded with zeros on the omitted frequencies. For the original whole-column radii $e_k$ the contract gives $\|N-W\|\le(\sum_k e_k^2)^{1/2}<1.92\,10^{-6}$. The [rational checker](../scripts/fourfold_codazzi_waist_receipt_arithmetic.py) gives $\sigma_{\min}(M)>.67071783$ for $M=PW$, and $\sigma_{\min}(W)>.67084310$. For each threshold $s$ it forms the exact rational Gram difference $G=T^*T-s^2I$, chooses a dyadic approximate inverse Cholesky factor $U$, and verifies by integer arithmetic that $UGU^*$ is symmetric, strictly row diagonally dominant, with positive diagonals. Such a congruence forces $U$ nonsingular and $G>0$. With $s^2I-T^*T$ the same argument certifies an upper bound. Triangle inequalities give the two lower bounds on the true maps. The central determinant, computed exactly by its dimension-five Leibniz formula, lies in $(.77903518,.77903520)$. On $P(W+t(N-W))$, $0\le t\le1$, the same positive singular bound holds, so the true determinant has positive sign.

Let $B$ be the archived dyadic inverse proposal for $M$, and $L=QWB$. Exact rational tests give $\|L\|<.072025$ and $\|QW-LM\|_F<10^{-14}$. Orthogonality of the input coordinates gives $\|Q-LP\|=\sqrt{1+\|L\|^2}<1.002591$. Therefore
$$
 \|K-L\|\le\frac{10^{-14}+1.002591(1.92\,10^{-6})}{.6707159}<.000002871 .
$$
This proves both claimed graph/elimination bounds.

The same terminal encloses the old-circle waist factors $q=\sqrt{-K(0)}$ and $n_g=a_0^2/m(0)^2$. Exact dyadic endpoint comparisons give $2q_{\rm hi}(.73524916)^2<n_{\rm lo}^2$ and $n_{\rm hi}^2<2q_{\rm lo}(.73524954)^2$. Thus $.73524916<b_{\rm waist}=n_g/\sqrt{2q}<.73524954$. This is the physical factor for the signed primitive readout, uniform over the admitted root uncertainty. Positive graph and other root columns, selected height, independent mean rows, and the original high-waist matching remain in the full system.
