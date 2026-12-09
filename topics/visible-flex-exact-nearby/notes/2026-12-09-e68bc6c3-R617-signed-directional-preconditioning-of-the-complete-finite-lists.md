# A signed finite preconditioner and a definite block of the true directional return

At R607, the smallest [complete-cap shooting system](2026-12-09-e68bc6c3-R617-whole-physical-cap-graphs-in-the-finite-matrix.md) has 91316 coordinates. On its exact trace list there is now an applicable real sparse preconditioner with all of its own exterior feedback. Its inverse norm is below **6.342804**. Independently, in the *actual* paired same-direction first symbol the signed finite Schur block on 14433 of those trace indices has real part above **.1047359** after the specified diagonal sign change. This second assertion includes the true two characteristic symbols and all exterior feedback **of that directional row**. The remaining transfer terms, both physical cap errors and their interface feedback are required to infer any gap for the full physical finite matrix.

| Full finite dimension | Positive slow coordinates | Exact near-resonant finite coordinates above the cut | Lower signed real part for the true directional Schur block |
|---:|---:|---:|---:|
|91316|91312|14433|.1047359|
|92010|92006|14633|.1053972|
|96858|96854|18708|.1047359|

## One order-64 band in the actual label

Use the reflection-even threefold sector, the positive Hardy coefficient convention of [R518](../results/R518-the-complete-negative-band-return-at-angular-order-minus-one.md), and \(u=3x\). At the true lock \(\alpha=(-1114+3\sqrt3)/1693,\ \omega=2\pi\alpha\), write \(R_j=e^{ij\omega}\), \(D_j=j\) for \(j>0\). For a real circle symbol \(f\), \(T_f\) denotes its compression on the positive orders. The physical paired directional part of the raw row, with its two exterior halfweights restored, is
\[
 D(I+R)+\frac i3[-T_q+T_pR],\qquad p(u)=q(-u-\omega).
\]
These are the two directions from the full physical first insertion which [the halfweight Cayley identity](2026-12-07-e68bc6c3-amplitude-locked-halfweight-cayley.md) identifies. Waveform corrections to this plane-direction expression and the other parts of the physical return are separate. If \(k=m-n\), then \(p_k=e^{ik\omega}\overline{q_k}\). Multiply row \(m\) by \(e^{-im\omega/2}\), without changing any norm. Its entries are real. Insert the literal signed 64-harmonic polynomial \(q_b\) from [the true-label density comparison](2026-12-09-e68bc6c3-R617-complete-true-directional-gauge.md), retaining sine as well as cosine coefficients. The resulting template is
\[
 A_{mn}=2m\cos(\pi m\alpha)\,\mathbf1_{m=n}
       +\frac23\Im\!\left(e^{-i\pi m\alpha}(q_b)_{m-n}\right).       \tag{1}
\]
The order is important for the transpose: the row phase sits **after** each Laurent convolution in the forward operation and **before** its transpose. All positive coordinates use their original optical magnitudes, including sparse ones. The preconditioner is the identity on the constant slow datum and the three controls. Their physical equations, observations and mixed entries remain in the original system. Eliminating or replacing those four equations is not part of this construction.

Write \(A=\Delta+E\), with \(c_0=6.598974152000002\) the signed polynomial mean and \(\Delta_j=2j\cos(\pi j\alpha)-(2c_0/3)\sin(\pi j\alpha)\). The two-sided convolution majorant of its strictly off-diagonal part has \(\ell^1\) mass
\[
 e\le (2/3)\sum_{k=1}^{64}\sqrt{c_k^2+s_k^2}<.370341.             \tag{2}
\]
This estimate holds for the forward and transpose and after arbitrary angular projections. Put \(B=c_0/3<2.20\). For the actual \(b\), [R612](../results/R612-the-signed-phase-and-both-turning-symbols-at-the-explicit-rotation-lock.md) gives \(j|1+e^{2\pi i(j\alpha+b/j)}|>.5714555\), while the true-label comparison gives \(|2B-2\pi b|<.035771462202\). The phase in \(\Delta_j\) is \(\pi j\alpha+\arctan(B/j)\) with amplitude \(2j\sqrt{1+(B/j)^2}\). Comparing cosines and using \(0\le t-\arctan t\le t^3/3\) proves for \(j\ge32\)
\[
 |\Delta_j|>.5714555-.035771462202-2B^3/(3\cdot32^2)>.528.
\]
For \(1\le j\le31\), direct rational reduced-angle Taylor evaluation gives the stronger lower bound .57034268. Thus the full positive template and **every** principal compression have inverse norm \(<1/(.528-.370341)<6.342804\), starting on the maximal diagonal graph domain. This argument does not require \(\Delta\) to have a common sign.

Let \(P\) be the infinite exterior of the selected physical mask and \(Q=I-P\) on the positive indices. Form the actual Schur operation of (1):
\[
 S_b=A_{QQ}-A_{QP}A_{PP}^{-1}A_{PQ},\qquad
 S_b^{-1}=Q A^{-1}Q.                                           \tag{3}
\]
All paths through the infinite \(P\) set in this formula are part of the signed preconditioner. It follows at once that \(\|S_b^{-1}\|<6.342804\). The computed action does not silently replace \(S_b\) by \(A_{QQ}\).

## A true physical block after all directional exterior returns

Define the arc \(\mathcal R=\{j:\ |1+R_j|\le r\}\) with \(r=.010\). If different \(m,n\in\mathcal R\), then \(|1-e^{i(m-n)\omega}|\le2r\). Exact reduced-angle arithmetic gives
\[
 \min_{1\le |k|\le64}|1-e^{ik\omega}|>.0433755>2r .
\]
Consequently the nonconstant part of (1) vanishes on the joint resonant square, including entries between the finite and infinite resonant sets. This statement is about its exact Fourier support. Let \(L\) be the first exterior order of the chosen mask. Work first on \(\mathcal R_f=Q\mathcal R\mathbf1_{j\ge L}\) together with the entire \(P\). This computes the corresponding principal block of the finite directional Schur matrix by setting the other finite input coordinates to zero, while all of \(P\) remains free.

The price of replacing \(q_b\) by the true \(q\) on this square can be calculated without an upper bound on any derivative of the true correction. In the R607 convention \(q=P_e+[C_N(u-3S)-C_S(u)]/2\). Put \(t=q-q_b,\ t^r(u)=t(-u-\omega)\) and \(s_1=.348909128983+(15.547262+8.161577)/2\), so \(\|t\|_\infty<s_1\). The true north face cancels **in the paired sum**, and the true south face contributes the coboundary \((C_S\circ R-C_S)/6\) there. In original complex row units the correction is
\[
 -iT_t(I+R)/3+iT_{(t+t^r)/3}R .
\]
Since \(RT_{C_S}R^{-1}=T_{C_S\circ R}\), the face contribution to its second term is a scalar multiple of \([R,T_{C_S}]\). Between two resonant projections the identity can be added to \(R\) on both sides of this commutator before estimating it. Its norm there is at most \(2r\|C_S\|_\infty\). The paired density difference costs at most \(2(.348909128983)/3\), by the whole true comparison. It follows that the whole resonant square of the actual dephased directional row differs from its signed diagonal by at most
\[
 b_r=(2/3)(.348909128983)+r(s_1+15.547262)/3.                \tag{4}
\]
The northern face in the single-leg term is still charged. For arbitrary rectangles the entire exact directional coupling off \(\Delta\) costs at most
\[
 b_*=(2/3)(.555510643386+s_1)<8.51.                        \tag{5}
\]
In particular (4) is not imposed on either resonant-to-ordinary rectangle.

First eliminate \(P_o=P\setminus\mathcal R\) in this true row. On it \(|\Delta_j|\ge jr-2B\ge Lr-4.40\); (5) therefore gives \(\|A_{\rm true,oo}^{-1}\|\le (Lr-4.40-b_*)^{-1}\). The two off-diagonal terms can cost \(b_*\) each, with their actual order and transpose preserved. On the remaining resonant sum \(P\mathcal R\oplus\mathcal R_f\), multiply the dephased rows by \(\operatorname{sgn}\Delta_j\). The exact directional Schur row is strictly accretive there, with lower real part at least
\[
                     m_L=.528-b_r-\frac{b_*^2}{Lr-4.40-b_*}.       \tag{6}
\]
On every compressed infinite subspace this yields an inverse bound \(1/m_L\): the diagonal has its maximal graph domain and the bounded perturbation in (6) has norm smaller than the diagonal lower bound, allowing a direct diagonal inverse and Neumann series. To eliminate \(P\mathcal R\), extend a finite trace \(x\) by the unique exterior \(y\) for which that exterior output is zero. Its quadratic pairing before this elimination equals the finite pairing after it and is at least \(m_L(\|x\|^2+\|y\|^2)\) in real part. The two left diagonal changes commute with all the projections and restrict to the same changes on the final finite output. This proves the table for the true paired directional finite block **after eliminating all its exterior orders**. It makes no assumption on the signs of the finite-to-exterior reactions. For membership in \(\mathcal R_f\) the reader brackets \(2\arcsin(.005)/\pi\) by rational Taylor bounds and compares with the 200-bit reduced distance of \(2j\alpha\) to an odd integer, including the error in \(\alpha\).

## Evaluating both actions and inverses

For (3) on \(P\), apply the Neumann series on the right-hand-side side using \(E_{PP}\Delta_P^{-1}\). A nonzero step changes \(j\) by at most 64. Among any two adjacent contributing indices, at most one belongs to \(\mathcal R\). For any ten-step path beginning at \(j\ge L\), all visited positive orders are above \(L-12\cdot64\) whenever the mask is removed, and above \(L-1\) if it stays in \(P\). One of every two adjacent diagonal reciprocals thus costs at most \(1/(.010(L-12\cdot64)-4.40)\); the other costs at most \(1/.528\). Apply the full two-step absolute convolution majorant from (2), including all possible neighbors. For the powers acting on such sources the resulting factor per two steps is
\[
 t=e^2/[.528(.010(L-12\cdot64)-4.40)]<.000354.
\]
For the ten-term approximate inverse the final residual consists of exactly ten steps. Use the global inverse bound for this residual, so that no small two-step bound is required *after* those ten steps. Consequently the analytic Schur-action truncation in (3) is below \(e^2(6.342804)t^5<4.71\,10^{-18}\). When applying \(Q A^{-1}Q\) split the finite source at \(L\): for the lower part the unrestricted 112-term series has residual at most \((e/.528)^{112}\) times the input norm. For the higher part use the ten-term residual above. The combined inverse-action error is below \(6.342804[(e/.528)^{112}+t^5]<7.0\,10^{-17}\). The transposed convolution uses precisely the same absolute majorant. Disjoint angular intervals can be processed independently after padding for the full propagation distance of these finite series. Neither an array of length \(2^{48}\) nor a dense 91316-square matrix is used.

[The signed operator, transpose, solves and exact scalar tests](r508_physical_material_integral/r617_finite_directional_preconditioner.py) are in source commit 2e6d40afd66813484e791b91fbc65a4f8e22a77e, blob d192edf6ca742fb6ccc60e1289338084aaed18a7. The rational tests reduce the angle to \([-\pi/4,\pi/4]\), keep sixteen sine and cosine terms, and reserve \(10^{-30}\) on those small test orders for the omitted tail and the input enclosures. The rational denominator and both reduced argument bounds use \(\lfloor2^{200}\sqrt3\rfloor\) and the recorded decimal enclosure of \(\pi\). The signed polynomial coefficients are the exact input binary64 dyadics; each pair's Euclidean amplitude is majorized by a directed dyadic square root. The three finite lists and the 64 signed harmonics are loaded by member SHA, and both inputs are copied to the output artifacts.

With the Python source, give the polynomial JSON, finite-index text, selection 0/1/2 and output directory. Add \(\texttt{--vector input.npy --operation apply}\) for the forward application on an arbitrary finite vector; the other operations are \(\texttt{transpose}\), \(\texttt{inverse}\) and \(\texttt{inverse-transpose}\). The optional input has the positive-frequency convention of (1), with the initial mean and final three border slots as specified above.

[All three physical-list measurements](https://github.com/Rogerhu12/math-research-public/actions/runs/48328062568) succeeded. The scalar and operator estimates above are distinguished from the binary64 probe checks. On the three deterministic probe pairs the largest adjoint pairing discrepancy was \(2.35\,10^{-13}\); both inverse-application discrepancies were below \(9.84\,10^{-17}\) in Euclidean norm. The latter are observed diagnostics, not operator upper bounds on floating-point roundoff. Each output retains the separate signed forward, transpose and recovered arrays in addition to the JSON receipt.

| Selection | Job | Artifact | Actual pull UTC on 2026-12-09 |
|---:|---:|---:|---|
|0|148388528591|16295439559|14:47:03.615451080|
|1|148388528701|16295268864|14:47:07.935727805|
|2|148388528058|16296593417|14:47:03.421159250|

All three pulled main at 29d8346ccead60231312604e24bfcbee98eda573 and checked root b9484a599d60e395cafa7258690df32bca330fc2 and topic 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12, with unchanged rule texts. The finite physical Schur matrix still differs from the directional Schur row because changes in the wave and caps affect its direct term, its exterior inverse and both feedback columns. A bound on just the direct finite difference cannot price that combined change.

ZIP SHA-256 in selection order: `f4d4073d5466090ffbe479b6ac81180f6be042d73b96a9bd21f73ef493b88747`, `d5863b6d840831e418cfd9c1b6176bfce64f6234250c2c478003c3393955db36`, `b3060ebf2a0adfff290b965b6d0e3c5937255216d5ac275be492922fe07501dc`.
