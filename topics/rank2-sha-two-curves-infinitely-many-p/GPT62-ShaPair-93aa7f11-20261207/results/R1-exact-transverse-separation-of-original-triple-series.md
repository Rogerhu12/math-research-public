# R1. Exact transverse separation of the original sixteen triple-product series

This is an intermediate result for the original E137 line, not a new successful study prime. Retain the exact hypotheses, choices of ordinary branches, CM characters, dyadic test vector and coefficient embeddings in [R150](../../Astra-ShaPair-053b0974-20261205/results/R150-supplement-the-exact-dyadic-test-in-the-ordinary-triple-product-projection.md) and [R152](../../Astra-ShaPair-053b0974-20261205/results/R152-the-individual-old-spectral-coefficient-and-the-prime-power-period.md). Do not replace their physical angular distribution with an arbitrary CM triple.

## Statement

Let \(F_\sigma(S_1,S_2)\) be the specialised Hsieh series of that triple, at first-family weight two, in Castella's normalisation. Put
$$
 1+X=u^{-1}(1+S_1)^{1/2}(1+S_2)^{1/2},
 \qquad 1+Y=(1+S_1)^{1/2}(1+S_2)^{-1/2}.
$$
Here \(u\) is the weight parameter of Castella §3.1 and \(p>2\). Regard \(F_\sigma\) as a function of \(X,Y\). Its weight-(1,1) point is \((0,0)\); the actual R152 diagonal is \(Y=0\), not \(S_1=S_2=0\).

There is a uniquely normalised formal transverse factor \(U_\sigma(Y)\), with \(U_\sigma(0)=1\), given by the square root in (3) below, such that
$$
 F_\sigma(X,Y)=F_\sigma(X,0)U_\sigma(Y).                     \tag{1}
$$
The identity holds over the coefficient field for every admissible branch. Except for a fixed finite set and at most \(O(\sqrt Z\log Z)\) split study primes up to \(Z\), the factor \(U_\sigma\) belongs to the integral power series ring and is a unit there, simultaneously for all sixteen \(\sigma\). Thus, on the density-one subset in R152 after these additional exclusions, the complete two-variable ideal equals the extension of the original angular ideal (in its diagonal variable). This conclusion is about the actual sixteen series, not their replacement by sixteen independent nonvanishing tests.

## Characters and square factorisation

Write \(\eta_1=\chi_{\bar\delta}\omega^{-1}\), \(\eta_2=\omega\), as in R147. Write \(r=\omega^c/\omega\), \(\tau=\chi_{137}\circ N\), as in [R149](../../Astra-ShaPair-053b0974-20261205/results/R149-all-thirty-two-fixed-order17-critical-values-are-nonzero.md). In the conjugate first-family convention of R150, \(\lambda_0=\rho\chi_{\bar\delta}\), \(\lambda_1=\sigma\eta_1,\lambda_2=\sigma\eta_2\). Consequently the two \(X\)-constituents are \(\rho,\rho\tau\), and the two \(Y\)-constituents are \(\rho\sigma(r),\rho\tau\sigma(r)^{-1}\), respectively. Indeed \(\lambda_0\lambda_1\lambda_2=\rho\), \(\lambda_0\lambda_1^c\lambda_2^c=\rho\tau\), \(\lambda_0\lambda_1\lambda_2^c=\rho\sigma(r)\), \(\lambda_0\lambda_1^c\lambda_2=\rho\tau\sigma(r)^{-1}\). Since each \(\sigma\) is an embedding of \(\mathbf Q(\zeta_{17})\), \(\sigma(r)=r^k\) with \(1\leq k\leq16\). In particular no transverse constituent is the rank-two untwisted character.

Castella, *Generalised Kato classes on CM elliptic curves of rank 2*, [arXiv:2204.09608v3](https://arxiv.org/pdf/2204.09608v3), Proposition 3.3.1, gives
$$
 F_\sigma(X,Y)^2=w_\sigma A(X)B(X)C_\sigma(Y)D_\sigma(Y),      \tag{2}
$$
with \(w_\sigma\ne0\) independent of \(X,Y\). Here \(A=\mathcal L^-_{\mathfrak p,\rho}{}^\iota,\ B=\mathcal L^-_{\mathfrak p,\rho\tau}\), \(C_\sigma=\mathcal L^-_{\mathfrak p,\rho\sigma(r)}{}^\iota,\ D_\sigma=\mathcal L^-_{\mathfrak p,\rho\tau\sigma(r)^{-1}}\). Use the same \(\Gamma^-\) and Katz normalisation as that proposition. The superscript \(\iota\) acts by inversion on the relevant variable; it preserves evaluation at zero. This is the four-factor formula before restricting to a single variable. Its residual and ordinary hypotheses are the ones checked for the actual triple in R150; in particular \(\lambda_0\) is weight two, and the two ramified weight-one local representations are principal series. We restrict throughout to branches where that application is valid. No assertion about the admissible branches at an excluded prime is needed.

The inverse change of variables is \(1+S_1=u(1+X)(1+Y)\), \(1+S_2=u(1+X)/(1+Y)\). Because \(u-1\in p\mathbf Z_p\), both substitutions are valid in the complete integral coefficient ring (and after inverting \(p\)); the square roots have the principal choice at weight one. Work there and then in the formal fraction-field series ring. R149 and Katz interpolation at the central weight give \(C_\sigma(0)D_\sigma(0)\ne0\); the precise local factors and their integral control are checked below. Define
$$
 U_\sigma(Y)=\left(\frac{C_\sigma(Y)D_\sigma(Y)}
                         {C_\sigma(0)D_\sigma(0)}\right)^{1/2},
 \qquad U_\sigma(0)=1 .                                      \tag{3}
$$
The square root exists uniquely in the formal series ring over the coefficient field: successively each new coefficient has multiplier 2. By (2) and its restriction at \(Y=0\),
$$
 F_\sigma(X,Y)^2=F_\sigma(X,0)^2 U_\sigma(Y)^2 .
$$
In a domain the two sides before squaring agree up to sign. Evaluation at \(Y=0\) selects the positive sign if \(F_\sigma(X,0)\ne0\); otherwise both sides are zero. This proves (1) without assuming any derivative nonzero.

## Integral transverse factors

Use integral Katz measures, with periods from the integral CM elliptic differential and ordinary formal group. At each good split \(p\), the formal group is identified with the multiplicative formal group over the completed unramified base, so its invariant-differential comparison is a unit. Thus the ordinary period \(\Omega_p\) used with this integral differential is a unit; changing integral generators only multiplies by a unit. The complex period can be taken to be the R149 period \(\Omega\) for \(E_1\), up to a fixed algebraic factor (the four constituents use this same CM type). The complex value of a weight-\((-1,0)\) character \(\nu\) of the displayed type at inverse argument \(0\) is \(L(\nu^{-1},0)=L(\bar\nu,1)\), since \(\nu\bar\nu=N\). Thus R149 proves that the algebraic part \(L(\nu^{-1},0)/\Omega\) for both transverse constituents is a unit outside a single finite set independent of \(p\) and \(\sigma\). Fixed imprimitive factors at the tame primes, when present, are also nonzero fixed algebraic numbers: their Euler roots at \(s=0\) have absolute value the inverse square root of the norm. Enlarge the fixed finite set to cover their denominators and numerators. This does not invoke the nonvanishing of a varying-ray value.

Here is the \(p\)-factor check. In Theorem 2.1.1 of the same paper (Katz interpolation), put \(\chi=\nu^{-1}\), of infinity type \((1,0)\). At an unramified good split prime the local epsilon factor for the conductor-zero additive character and unramified character is 1. The factor \(L(0,\chi_{\mathfrak p})/L(1,\chi_{\mathfrak p}^{-1})\) cancels the omitted factor at \(\mathfrak p\) and leaves \(1-\nu(\mathfrak p)/p\); the other omitted factor is \(1-1/\nu(\overline{\mathfrak p})\). Thus the central Euler correction is
$$
 (1-\nu(\mathfrak p)/p)(1-\nu(\overline{\mathfrak p})^{-1}).     \tag{4}
$$
The possible inversion in (2) has no effect at zero. For \(\nu=\rho\chi_f\), the finite character \(\chi_f\) here has order dividing 34. In the chosen split embedding, \(a=\rho(\overline{\mathfrak p})\) is a unit, \(\rho(\mathfrak p)=p/a\), and the two \(\chi_f\)-values are roots of unity of order dividing 34. Consequently each factor of (4) is integral and is nonzero in characteristic zero (their subtracted terms have complex absolute value \(p^{-1/2}\)). Nonunit reduction of either implies \(a^{34}=1\bmod p\) in the residue field. This proves the claimed nonvanishing at every allowed good prime, and gives the following uniform count for the nonunit primes.

The trace \(a_p(E_1)=\rho(\mathfrak p)+\rho(\overline{\mathfrak p})\) is an integer congruent to \(a\bmod p\); it is nonzero and even at an odd split good prime. The evenness follows from full rational two-torsion and the nonzero trace from the Gaussian generator of a split prime. Hasse's bound gives \(|a_p(E_1)|\le2\sqrt Z\) for \(p\le Z\). Hence any exceptional \(p\) divides \(n^{34}-1\) for some even nonzero integer \(n\) with \(|n|\le2\sqrt Z\). Such an integer power minus one is nonzero and has \(O(\log Z)\) distinct prime factors. Summing over \(O(\sqrt Z)\) possible \(n\) proves the bound \(O(\sqrt Z\log Z)\). In particular this bound holds for the union over all finite characters in question. It is a bound on all split study primes, and can be used on the branches in R150/R152 without claiming anything at nonordinary primes.

Outside this exceptional set the constant of each transverse Katz factor is a unit, and all coefficients are integral by the Katz construction. The expression under the square root in (3) therefore lies in \(1+Y\mathcal O[[Y]]\) in a complete coefficient DVR \(\mathcal O\); the recursive construction divides only by 2, a unit. It follows that \(U_\sigma\in1+Y\mathcal O[[Y]]\). On the R152 density-one comparison locus the diagonal generates exactly the original angular ideal, so (1) gives the asserted two-variable ideal after extending that diagonal ideal to \(\mathcal O[[X,Y]]\). No division by a possibly vanishing original angular coefficient was used.

## Consequences for possible nonvanishing arguments

Write \(F_\sigma(X,Y)=\sum f_{ij}X^iY^j\), \(F_\sigma(X,0)=\sum d_i X^i\), \(U_\sigma(Y)=\sum u_jY^j\). Then \(f_{ij}=d_i u_j\) with \(u_0=1\), so every \(2\times2\) minor of the full coefficient array is zero. On the integral comparison locus, for every \(i\), the ideal generated by its entire transverse coefficient row is precisely \((d_i)\), even if \(d_i=0\). In particular no family of transverse mixed derivatives can recover a unit absent in the diagonal row. If the first nonzero coefficient in \(X\) occurs at order \(d\), then the total augmentation order is exactly \(d\), and any formal arc \(X=X(t),Y=Y(t)\) through the weight-one point with nonzero \(X(t)\) of order \(m\) has order \(md\). This follows because \(U_\sigma(Y(t))\) has constant 1. If the diagonal is identically zero, (1) makes all arcs zero. Along \(X=0\) all these series vanish by the rank-two central zero of \(B(0)\).

These conclusions rule out gaining an independent first-order test merely by leaving the diagonal in these sixteen fixed triples. They do not determine \(d\), the original scalar \(c_p\), or the set of primes on which the diagonal derivative is nonzero. They do not constrain genuinely different original mixed geometric constructions. In particular neither required usual Sha finiteness goal is proved.

## Sources and scope

R149, R150 and R152 are registered inputs, read in the public repository. Castella v3 Proposition 3.3.1 and Theorem 2.1.1 were checked against the actual February 13, 2026 PDF pp.13 and 7. The author's current CV lists this paper as to appear in American Journal of Mathematics. The argument uses its accepted square factorisation and the published Katz interpolation theorem, not its rank-two nonvanishing implication as an existence result. The integral factor argument is independent of a conjectural Sha statement. No Lean/RH/GRH input is used.
