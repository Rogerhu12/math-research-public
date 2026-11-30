# First joint physical-lag reception of the finite terminal Ai defect

Use the original selected physical space and the natural low range $J=97{:}1023$ of [ASQ28](../results/R149-supplement-natural-frequency-reception-before-the-waist-readout.md). [R177](../results/R177-complete-unit-disk-natural-reception-and-still-false-local-gate.md) received an actual non-small finite first fee $7.2773057546$ before the final physical normalization. Its complex disk radius is negligible. This different finite target retains orthogonality of the physical output indices belonging to each fixed signed Laurent lag before applying the true negative response. Throughout the left map is the single selected target-angle $P_{97}$ of the physical WPL. The full terminal source is the measured one from the 112 admissible GLW inputs, including its analytic remainder. Every projection onto low physical modes is before the full $J$.

## The original input and a small additional primitive term

Let $G$ be the original primitive signed model diagonal with norm $g_k=|\gamma_k|/(4k)$ on each original real coordinate. On $97\le k\le2^{20}$ its norm is bounded by $.573$, and its whole $k\ge97$ norm by $1.28$. Include both signs throughout. Write $\widehat R_s$ for same-sign composition with the complete trial inverse angle $\widehat p$. ASQ28 gives the original joint error $d_J$ for replacing $P_J ZB G$ by $P_J\widehat R_s P_{1:2240}(Id-I\mathcal T_{\widehat\alpha})G$. The exact error and extremal $G_L$ are evaluated from the whole same OT2240 model. The original coefficient $\widehat\alpha$ has degree 2048 and Wiener norm below $.491$, and the complete $\widehat p$ has $\sup\widehat p'<1.026$ and $\inf\widehat p'>.9749$. For the primitive summand alone one has
\[
 \|P_J\widehat R_sP_{1:2240}I\mathcal T_{\widehat\alpha}G\|
 \le \sqrt{1.026}\ .491\ .573/388.
\]
Indeed, after taking the derivative of the composition, change variables and use the square root of $\sup\widehat p'$. The signed projections and the finite intermediate projection commute with the derivative. Integrate once on the actual outputs $j\ge97$. Only $k\le4288$ can feed this term because all the signed shifts have size at most 2048. The old $d_J$ and this new explicit upper include the whole infinite original input and both error signs. The residual directly computed below consequently uses only $97\le k\le2240$.

For each $d\in\{256,128,64,32,16\}$ put in the exceptional input set $H_d$ every original $k$ whose actual OT upper is greater than $1/d$. The complementary direct input costs at most $1.013/d$ in natural unweighted $L^2$, since $\|\widehat R_s\|\le1/\sqrt{.9749}<1.013$. On $H_d$ the same positive sign entry is
\[
 K_{jk}=\langle\exp(4i(k\widehat p(y)-jy))\rangle .
\]
Take its directed DFT from the genuine 8192 complete nodes at each necessary original $k$ separately. The full alias disk has radius $2\exp[(-8192+1.026 k+j)/64]/(1-\exp(-8192/64))$. Direct evaluation of a single exponential at every node avoids recurrent powers. Define $v_j=\sum_{k\in H_d}g_k^2 |K_{jk}|_{\rm up}^2$. The negative sign block is the exact conjugate; the operator on the direct sum of the two blocks has the same norm as one block. No full old matrix or old norm target is computed.

## Orthogonality at the actual physical insertion

For an original GLW shell and radial slab, $a_{\epsilon,j,h}(r)$ denotes the whole complex terminal Ai Laurent coefficient at the signed physical shift $p=\epsilon j+h$, $-128\le h\le128$. The removed angular mean phase has modulus one on the real slice and depends on the input. At a *fixed* lag, the signed mapping $\epsilon j\mapsto\epsilon j+h$ is injective on both sign sectors together. Hence all of these physical output rows are orthogonal before applying the full negative evolution. The common sign multiplier $D_+$ is isometric. If the auxiliary reflected projection is needed, it is orthogonal on each two-sign pair. Taking the larger coefficient norm over the two row signs for each $j$ gives a scalar pair weight commuting with that projection. Thus the squared Hilbert--Schmidt upper of the resulting positive sign block controls its complete operator norm. There is no extra factor from the reflected sign pair.

For each physical cutoff $m=12,24,32,40,48,64$, suppress the genuine projected zero output exactly. For nonzero $p$ use the two actual weights
\[
 A^{<}_{hj}=\max_\epsilon {\bf1}_{0<|p|<m}
  |a_{\epsilon,j,h}|_{\rm up}(4j)^{7/6}\Lambda_{p}^{-2/3},\quad
 A^{\ge}_{hj}=\max_\epsilon {\bf1}_{|p|\ge m}
  |a_{\epsilon,j,h}|_{\rm up}(4j)^{7/6}\Lambda_p^{-5/3}.
\]
The exponent $7/6$ is the signed GLW factor $(4j)^{1/6}$ times the original natural primitive-inversion factor $4j$. The $H^{-4/3}$ Bessel factors cancel in their prescribed adjacent order. The full projected strong physical receiver costs $.0262$ on the low part by [R150](../results/R150-finite-actual-negative-root-signed-damping-and-physical-waist.md). On the high part take the true whole WPL fee $C_m$ from [R199](../results/R199-lower-physical-cutoffs-in-the-negative-scalar-receiver.md). The cost of the central Laurent list on the dangerous original inputs, before the common $10.611$, is bounded by the ordinary $dr$ integral over all 16 slabs of
\[
 \sum_{h=-128}^{128}\left(.0262\sqrt{\sum_{j\in J}(A^{<}_{hj})^2v_j}
                      +C_m\sqrt{\sum_{j\in J}(A^{\ge}_{hj})^2v_j}\right).
\]
Summation over different shifts only occurs after the actual finite $j$ square-sum. No orthogonality of propagated waist outputs is used. The mode sign phase, the terminal shear and the separate two-sided alias charge retain their original roles.

For the analytic Laurent tail use the original [GLW proof](../results/R149-supplement-signed-Laurent-terminal-column-and-physical-shift-reception.md) over all the original natural shells inside $J$. The [true terminal generator](../scripts/fourfold_codazzi_collar_laurent_terminal.py) returns in field zero of each signed row the whole directed Ai terminal, $\mathrm{pure}+\beta\,\mathrm{comp}$, with its original shear. Its Field.error is the independent strip remainder after all signed central coefficients. On each group use $E=\max_\epsilon \mathrm{Field.error}$, then for each of the four original splits use the maxima of $E$ times the near weight and the sum of $E^2$ times the far squared Hilbert--Schmidt weight. The original [receiver arithmetic](../scripts/fourfold_codazzi_collar_laurent_receiver.py) charges the near maximum times $(1+z)/(1-z)$, $z=e^{-4/512}$, plus the square root of the far sum, then takes the minimum over the four complete splits. The finite per-lag central term is omitted from this *tail-only* calculation. If its radial integral is $T$, [R203](../results/R203-unrestricted-projected-physical-pre-J-receiver.md) applies to that same projected physical WPL on unrestricted scalar support. Add $4.394308T\,388^{-1/3}(1.013)(.573)$ to the dangerous direct-input cost. Its support is unrestricted. On the normal inputs the original [complete 1830-byte scalar receipt](genuine_collar_laurent_ci/run-46146513475-1/whole-scientific-conclusion.json), SHA256 034c7d25da0149f16dd5270d4daf1a3a11c052976b2bc2e3427fdddf851ea260, records $2.93676460711881<2.936765$ in full_completed_slab_integral_L1[0]. It includes every one of the 656 original closed slabs/shells over $97{:}2^{20}$. Its joint norm also bounds the restricted natural input by contraction. The new tail-only charge uses the independent strip operands directly and takes no difference of reported upper bounds. This gives
\[
 C_{\rm normal}=2.936765(4.394308)388^{-1/3}(1.013)/d .
\]
The projected strong trace and the original true WPL at this low range have the same normalized physical left read. With $C_{\rm danger}$ given by the preceding two pieces, the new finite contribution, on the full original input, is
\[
 10.611\left[\sqrt{C_{\rm normal}^2+C_{\rm danger}^2}
        +2.936765(4.394308)388^{-1/3}
         \bigl(d_J+\sqrt{1.026}(.491)(.573)/388\bigr)\right].
\]
The square-sum uses orthogonality of original *input* subsets. Take the least among the valid finite $(m,d)$ tests. The previously certified high and infinite local-source sum $2.633882607$ is then charged once. The final record reports the actual comparison with $5.5$ and its scope.

The directed kernel, group Laurent coefficients, tail and all final scalars use 320-bit Arb. The positive finite reductions receive upward-neighbour conversion on every elementary nonnegative binary64 operand with a checked finite range, a relative $1+2^{-39}$ summation guard for at most 927 terms, and additive guards for discarded subnormal intermediate products/operands. Directed binary64 square-root outputs are converted to exact rationals before the radial sums. Each completed radial prefix has a full small canonical receipt. The initial, periodic and final actual pulls compare both governing README blobs and the event blobs of the complete entry, manifest, contract, workflow, frozen admission layer and its two physical receiver proofs. Only the old byte-identical IR lift and original OT model are restored; the large old R177 scientific contraction and its successful high bands are never rerun. The ordinary full nonlocal columns, independent positive return and all finite and infinite Schur feedback stay separate.
