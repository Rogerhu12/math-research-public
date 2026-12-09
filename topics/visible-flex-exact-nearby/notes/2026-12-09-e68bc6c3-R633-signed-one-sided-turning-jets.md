# Signed one-sided jets at the two physical turning brackets

At the R607 lock, the native P7 and normalized literal P4 fields have the same four physical turning heights. Their one-sided derivatives differ. With increasing physical latitude on both sides, the table gives upper bounds on the normalized angular \(L^2\) norm of the signed difference, negative P7 minus positive P4. Each Fourier line includes the physical mean followed by \(\sqrt2\cos(3j\theta)\). The comparison uses the indicated numerical face on each side of the true bracket.

| turn and R633 column | first derivative | second derivative |
|---|---:|---:|
| south, forward | \(8.934818\,10^{-7}\) | .000454222 |
| south, reverse | .2495560110 | 222.871828 |
| north, forward | .6774044151 | 348.852834 |
| north, reverse | .000003530498 | .000809990 |

The south reverse slope coefficient at \(j=217\) is \(-.04098491386151111\) with radius \(2.12\,10^{-14}\). Its curvature coefficient at \(j=410\) is \(+19.260326479683705\) with radius \(5.12\,10^{-9}\). On the north forward wave the corresponding maximum slope and curvature occur at \(j=580,579\). They are \(+.1454173463220521\) with radius \(1.77\,10^{-14}\) and \(+88.66849900556402\) with radius \(1.52\,10^{-9}\). The two incident slopes at \(j=355\) are small but resolved: south forward \(-4.8004685754\,10^{-10}\) with radius \(2.12\,10^{-14}\), north reverse \(-9.695085874\,10^{-8}\) with radius \(2.95\,10^{-14}\). The signed table here compares the original polynomials. Separate arrays contain the actual endpoint jets of the coalesced negative trial used below.

The end reader reopens each of the four original signed first or last P7 blocks, checks both the archive and block SHA and compares its height with the original physical root. It evaluates the common angular basis with increasing latitude, undoing the north-to-south travel sign for the first derivative. For Bernstein endpoint controls \(z_0,z_1,z_2\) looking inward on a cell of width \(h\), the first and second derivatives are \(\pm7(z_1-z_0)/h\) and \(42(z_2-2z_1+z_0)/h^2\). Absolute arithmetic radii are propagated before reporting the signs. On the conforming P4 side, the source uses the original two endpoint shapes and three integrated Legendre shapes. It preserves the old incident normalization and verifies both original physical heights exactly.

Change only the turning-end derivative and curvature on the previous positive quintic: use the binary64 one-sided P4 jets there, retain the signed common interior jets and preserve the entire zero Cauchy jet on the regular polar disk. The \(H^1\) distances from the original literal P4, computed directly from the Bernstein difference on all 208 material elements in each wing, satisfy

| wing | forward | reverse |
|---|---:|---:|
| south | \(2.000593\,10^{-7}\) | \(1.997092\,10^{-7}\) |
| north | \(4.477594\,10^{-7}\) | \(1.030935\,10^{-7}\) |

This table covers the fixed positive mesh. The small true turning gap is treated by the common quadratic below.

## A common physical jet and the cross-element shoulders

For each true turning latitude \(t_e\), retain its exact prescribed height \(b(\theta)\) and use
\[
 b(\theta)+(t-t_e)d(\theta)+\tfrac12(t-t_e)^2 a(\theta)
\]
across the full interval of uncertainty. The coefficients \(d,a\) are common to both sides, including the angular mean. At a numerical face \(t_i\) the value is allowed to change by \((t_i-t_e)d+(t_i-t_e)^2a/2\). The comparison charges this whole change. It uses the southern bracket \([4.67141821484553,4.67141821484573]\) and northern bracket \([6.23092033107630,6.23092033107966]\), enclosing the true roots on either choice of original face.

Place a degree-seven Hermite shoulder of physical length \(L\) outward from each numerical face. Let \(\epsilon_i=\pm1\) be its direction with respect to increasing \(t\), and write \(v,s,c\) for the required changes in face height, first derivative and second derivative. In Bernstein order the first three controls are \(v,\ v+\epsilon_i Ls/7,\ v+2\epsilon_i Ls/7+L^2c/42\); the other five vanish. These controls preserve all three joins exactly in the mathematical construction. They also allow \(L\) to run through several of the preceding radial cells. The implementation retains the whole true-root interval when enclosing the controls, along with the difference between the exact coalesced P7 endpoint jet and its numerical evaluation.

The trial called \(\mathrm{gram}\) chooses the shared two derivatives from the two one-sided modal \(H^1\) Gram matrices, then makes those chosen derivatives literal dyadics. The price evaluates this actual dyadic choice rather than assuming an exactly attained continuous minimum. Bernstein positivity bounds the integrated value, angular derivative and radial derivative changes on each entire shoulder. The upper bounds below are square roots of the sum of the two disjoint shoulder energies at that turn. They exclude the pre-existing fields and the independent physical root bridge.

| \(L\) | south forward | south reverse | north forward | north reverse |
|---|---:|---:|---:|---:|
| \(10^{-5}\) | \(1.634\,10^{-9}\) | .000453588 | .001231244 | \(6.654\,10^{-9}\) |
| \(3\,10^{-5}\) | \(2.815\,10^{-9}\) | .000785647 | .002132593 | \(1.119\,10^{-8}\) |
| \(10^{-4}\) | \(5.137\,10^{-9}\) | .001434612 | .003894111 | \(2.033\,10^{-8}\) |

All five lengths, four choices of common jets and the separate sidewise physical strong prices are retained in the two JSONs. The full Fourier choices, signed native and coalesced jets, and their error radii are retained in the NPZs. The first material-form measurement uses \(L=3\,10^{-5}\) and the same dyadic Gram choice in both wings. The actual Gauss actions, pressure rows, parameter and phase borders, and resulting Schur matrix require their own measurement for this changed pair. The necessary curvature bounds from the four fixed angular heights still apply. [Positive forms and fixed angular curvature](2026-12-09-e68bc6c3-R633-positive-forms-and-fixed-angular-curvature.md)

## Inputs and actual pulls

Source r633_physical_turn_jet_choices.py is at 1f53e69d27bd223d14beb88c341de3a7e168cbba. Workflow b98508817f3e87e14b3224acc0e4896f55c26dbb completed as run 48338339831. The southern job 148425493156 pulled at 2026-12-09T15:36:06.670154637Z, HEAD 40f9d02b6ec6644bb78de152fc1d791f4992fa14. The northern job 148425493961 pulled at 2026-12-09T15:36:10.909389289Z, HEAD dadb21f010c70728ec9fd34289c6d97794cfe422. Both actual checks read root b9484a599d60e395cafa7258690df32bca330fc2 and topic 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12, without a rule change.

| wing | artifact | SHA256 of ZIP | SHA256 of NPZ | SHA256 of JSON |
|---|---:|---|---|---|
| south | 16302114188 | 43549630982a7e49c053f4d070ae206a8750e9597252151649710f0120e3b853 | 67c7e6d5f22d8d8b6bfe54a719f764084b0865bac4363b4ccbae0cb776a8633d | 5d724907c6ecbd80840a3583181668a1b81a32e965109b9b5f03353f2d56f2c5 |
| north | 16301868864 | 9826185c0891a13d0d1917f02de7fbe2bb217bc4a22432b6c0c47626ceb65196 | 32939170a0972e854c350f0bfb73582522c3cbbb495d89d3f0d76e6e2d2ffe79 | 556aea5b7d79ce65c3ca0d4a5d26896e20eb58fed0362f3dfa2d5976e8bf7c7d |
