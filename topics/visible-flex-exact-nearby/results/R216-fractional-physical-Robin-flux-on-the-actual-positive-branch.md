# Fractional Sobolev flux of the genuine nonlinear Robin graph at the physical endpoint

2026-11-30, Astra-exact-e4c2051d-20261130. On the actual unbridged [R195 branch](R195-actual-selected-positive-continuation-to-a-single-body-exit.md) put \(D=B_T-B_b,\ Y=P_\perp(C_T-C_b)\) at \(R=25/8\), using the **same physical angle**. For \(k=1,2,3,\ s=k-1/2\), set \(A_s=3.1\,10^{-14}144^s\). Then the differentiated physical flux obeys
\[
 P_k(R)=-2\langle I_\theta\partial_\theta^kD,\partial_\theta^kY\rangle
 \ \le\ -1.96\|Y\|_{\dot H^s}^2+2A_s\|Y\|_{\dot H^s}
 \ \le\ A_s^2/1.96 .                                             \tag{1}
\]
In particular \(A_{1/2}<3.73\,10^{-13}, A_{3/2}<5.36\,10^{-11}, A_{5/2}<7.72\,10^{-9}\). The result uses the state's own selected height, the actual unscaled right Robin residual and the unchanged independent mean equation. There is no assumption of an analytic unknown angular trace in this estimate.

## Full nonlinear fractional values of the carried exterior graph

Write \(b=|D_\theta|^2 f_B\), and \(J_\theta B+Q_\theta Z=d(Z,b)\) for the true exterior map with its real finite radial length, both holonomy means and the original regular multipliers. The functional form on the right uses normalized \(b\); \(d(0,0)=0\). For \(\|Z\|_{A^0}\le5.70\,10^{-10}\), the actual \(\|b\|_{A^0}<10^{-100}\), and \(1/2\le s\le5/2\), we prove the value bound
\[
 \|d(Z,b)\|_{\dot H^s}
 \le .01\|Z\|_{\dot H^s}+.0011\|b\|_{\dot H^s}.                     \tag{2}
\]
These are genuine values at a variable background. The argument uses the individual-mode radial kernels in [R119 D.14–22](R119-supplement-actual-long-radial-nonlinear-dirichlet-problem.md), the quadratic curvature terms, full implicit mean equation and C-to-Dirichlet contraction in [the actual matching](R133-supplement-actual-positive-cap-and-periodic-long-tail-matching.md), and the square-zero module estimates [L.1–11](R133-supplement-final-regular-full-L2-and-Hilbert-Robin.md) and [S.10–14](R133-supplement-final-regular-Hs-and-Riccati-outer-graph.md). The proof requires more than a norm bound on the ordinary \(L^2\) derivative.

Index formal labels by \(\nu=(i,j)\), where \(i\in\{Z,b\}\) is the input and \(j\in4\mathbb Z\setminus\{0\}\) its signed physical frequency. A multi-index \(\alpha\) is finitely supported with nonnegative integer entries; let \(n=|\alpha|\) and \(g(\alpha)=\sum_\nu j\alpha_\nu\). Work initially with finitely many nonzero input Fourier coefficients. In the background coefficient algebra take \(\sum_\alpha\|a_\alpha\|_{C^0_t}\), with convolution in \(\alpha\). Multiplication, taking a physical mean (\(g(\alpha)=0\)), projecting to the nonmean, and radial integrals obey the original norms. All actual radial Green kernels, derivatives and inverse multipliers use the **total** \(g(\alpha)\). Use the original mode weights on this total in each radial height space. Its zero sector can contain many labels, and the full nonlinear mean, including its nonconstant formal series, remains there.

For a marked direction take entries \(u_{\alpha,j}\) with norm
\(\sum_\alpha(\sum_j\|u_{\alpha,j}\|_{C^0_t}^2)^{1/2}\). Each is at physical frequency \(g(\alpha)+j\). Background times direction acts by convolution in the background labels, with constant one; apply Minkowski within each \(\ell^2_j\) fibre. The marked space with its square set equal to zero therefore gives exactly the Banach algebra used in L.5. For height and sources use again the individual physical-frequency weights before the \(\ell^2_j\) sum. D.15–19 and L.3–4 are individual-frequency bounds, uniform also when a frequency has many labelled representatives. All projections and the scalar holonomy small-root equation hold in this algebra: the zero-frequency projection has norm one onto its full zero-frequency subalgebra, the mean variable and its implicit contraction live in that subalgebra, and the linear scalar coefficient at the origin is the original invertible scalar times the identity there. The remaining actual long equations use only products, convergent inverse/root series, the individual radial multipliers/integrals, the two projections and those contractions. Applying the original norm proofs in these algebras therefore gives the original L.10–11 constants, now **with the sum of absolute label-fibre norms before collapsing Fourier coefficients**. This property does not follow from an arbitrary rotation-equivariant holomorphic operator.

Evaluate the background at the labelled singletons carrying \(2Z_j,2b_j\). For the \(Z\) column mark the input \(v_{0,j}=|j|^sZ_j\); for the \(b\) column mark \(|j|^s b_j\). Write \(x^\alpha=\prod_\nu x_\nu^{\alpha_\nu}\), \(x=(Z,b)\). Each scalar output label of the actual holomorphic contraction at \(x\) is exactly \(c_\alpha x^\alpha\) at frequency \(g(\alpha)\). One can see this on every algebraic iterate by homogeneity in each independent label, then pass to the uniformly convergent contractions. In the marked output fibre indexed by \((\alpha-e_\nu,j)\) of column \(i\) the coefficient is exactly
\[
 2^{n-1}\alpha_\nu |j|^s c_\alpha x^\alpha .
\]
Indeed a differentiation marks one of the \(\alpha_\nu\) equal factors; its background has been doubled and the marked input has not. All orderings contributing to the original coefficient \(c_\alpha\) have the same marked multiplicity. At fixed \(\alpha-e_\nu,j,i\) the original \(\alpha\) is unique. This also follows by taking the derivative in that independent input coordinate, including the true implicit mean. No sign cancellation between different \(\alpha\) is used when upper bounding.

For \(n\ge1\), \(|g(\alpha)|^s\le n^{\max(0,s-1)}\sum_\nu\alpha_\nu|j|^s\) and \(n^{\max(0,s-1)}2^{1-n}\le\sqrt2\) on this range of \(s\). For \(n\ge2\) the worst-case sequence \(n^{3/2}2^{1-n}\) decreases after \(n=2\). Collapse the absolute marked entries to physical frequencies: for each fixed background label this only shifts \(j\), hence its \(\ell^2\) norm is exactly the fibre norm. Minkowski over labels and the two columns yields
\[
 \|d(Z,b)\|_{\dot H^s}\le\sqrt2\,[T(\bar z,\bar b)\|Z\|_{\dot H^s}
                                           +U(\bar z,\bar b)\|b\|_{\dot H^s}].
\]
Take \(\bar z=1.14\,10^{-9},\bar b=2^{-60}, F=10\bar z+11\bar b,\kappa=36(4096)F\). The original wider complex-background tests \(2F<2^{-25},6F<2^{-20}\) and \(9\bar z+2^{-512}\bar b+9(4096)F^2<10(\bar z+\bar b)\) all hold; \(\kappa<.00169\). The original module constants are
\[
 T=2^{-512}+4(16384)F\,9/(1-\kappa),\quad
 U=2^{-512}+4(16384)F[1+(2^{-512}+\kappa)/(1-\kappa)].
\]
Their \(\sqrt2\) multiples are less than .01 and .0011. This proves (2). Passing from trigonometric data to the full inputs uses convergence in the original \(A^0\) graph, each physical coefficient, and Fatou in the homogeneous Hilbert norm. The original solution already has the finite Sobolev regularity used below. The extension uses the full complex fourfold space, then restricts to the original reflection class.

## Fixed selected trace and the true affine Robin data

Let \(b_T,b_b\) be respectively the actual returned heights of \(T,Q_b\); both normalized inputs by [R195](R195-actual-selected-positive-continuation-to-a-single-body-exit.md) have \(H^{2961}<10^{-100}\), including the available Fourier-to-Wiener margin. At zero height denote the fixed residual \(r_0=J_\theta B_b+Q_\theta Z_b-d(Z_b,0)\); this convention takes the geometric residual, the opposite of the signed Newton source in OA.2. The actual [OHR](R149-supplement-strong-physical-outer-residuals-and-complete-independent-right-hand-sides.md)/[OA](R141-supplement-actual-selected-physical-outer-residual-values.md) give \(\|r_0\|_2<1.01\,10^{-14},\ \|Z_b\|_{A^0}<10^{-12}\).

Here is an explicit bound on their high baseline tails. OHR supplies \(|m_b|>5.84,\ \|u_b\|_{A_{1/8}}<1.646\,10^{-9},\ \|v_b-m_b\|_{A_{1/8}}<9.616\,10^{-9}\). In \(\theta=\phi+\psi(\phi)\), the zero-mean primitive has \(A_{1/8}\) norm at most \(9.616\,10^{-9}/(4\cdot5.84)\), and \(\|\psi'\|_{A_{1/8}}\le9.616\,10^{-9}/5.84\). On the \(A_{1/10}\) ball of radius \(1/100\) the inverse displacement equation \(\lambda=-\psi(\theta+\lambda)\) is thus a contraction into itself, since \(1/10+1/100<1/8\). Hence for the full physical profiles \(\|B_b\|_{A_{1/10}}\le.172(1.646\,10^{-9})\) and \(\|Z_b\|_{A_{1/10}}\le(.172/5.84)9.616\,10^{-9}<3\,10^{-10}\); the latter follows by subtracting \(1/m_b\) before removing the nonmean's complement. Weighted \(A_{1/10}\) is the original same-width long algebra. The same Dirichlet contraction at \(Z_b,0\) bounds \(\|d(Z_b,0)\|_{A_{1/10}}<.006(3\,10^{-10})\) by integration of the ordinary \(A^0\) algebra derivative with this submultiplicative weight and radial mode kernels. Equivalently, use the original value bound \(\epsilon_q z+2^{14}(10z)^2\), \(\epsilon_q<2^{-512}\), \(z=3\,10^{-10}\). With \(\|Q_\theta\|<1.501\) we get \(\|r_0\|_{A_{1/10}}<8\,10^{-10}\).

Split each baseline field at physical \(|j|=144\). Above it \(x^s e^{-x/10}\) decreases for \(x\ge144,\ s\le5/2\), so \(\|f\|_{\dot H^s}\le144^s[\|f\|_2+e^{-14.4}\|f\|_{A_{1/10}}]\). The true equality at \(T\) is \(J_\theta D=-Q_\theta Y+\xi\), where
\[
 \xi=d(Z_T,b_T)-(1-t)d(Z_b,b_b)-t[d(Z_b,0)+r_0].
\]
This identity keeps the original physical residual at \(b_b\) with its proper coefficient and uses the genuine selected \(b_T\) in the solution graph. Applying (2), \(\|Z_T\|_{\dot H^s}\le\|Y\|_{\dot H^s}+\|Z_b\|_{\dot H^s}\), convexity in the two fixed graph terms, and the preceding split gives
\[
 \|\xi\|_{\dot H^s}\le .01\|Y\|_{\dot H^s}+3.1\,10^{-14}144^s .
\]
Indeed \(e^{-14.4}<6\,10^{-7}\) and \(1.01\,10^{-14}+.02\,10^{-12}
 +6\,10^{-7}(8\,10^{-10}+.02\cdot3\,10^{-10})<3.06\,10^{-14}\), leaving room for both independent height terms. The true mean need not be constrained anew since differentiating an angular flux removes its constant harmonic; its actual equation still governs both graphs and the full branch. Finally \(I_\theta=-|D_\theta|^{-1}J_\theta\) and the true positive fourfold multiplier is \(q_j>.99\) by [the actual regular endpoint](R133-supplement-final-regular-full-L2-and-Hilbert-Robin.md). Pairing the full Robin equation with \(Y\) in \(\dot H^s\) gives (1) with the stated endpoint sign. Thus genuinely nonvanishing radial cutoffs at \(R\) can be used in the three physical energy estimates; their only external flux cost is (1).
