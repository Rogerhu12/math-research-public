# R222. Coupled higher natural bands on nine orthogonal original input sectors

For the same original ASQ28 local terminal Ai source, the higher natural bands and the separately charged infinite-natural tail together cost **less than \(0.610102478818\)** on the projected physical WPL. This replaces the \(1.151452957\) high-band upper in R211. With R209's finite term it gives \(7.996596074562>5.5\). This remains an upper-budget comparison. No independent physical forcing or infinite Schur feedback has been added here.

## Genuine high-action transfer through the normalizer

Use the original notation of [ASQ28](R149-supplement-natural-frequency-reception-before-the-waist-readout.md) and [R211](R211-three-original-input-windows-for-the-high-natural-bands.md). Let \(f=I\bar G u\) on the original input, \(Q=P_{\ge1024}\), and let \(R_s\) be true same-sign composition by \(p=\psi^{-1}\). The exact incoming primitive is \(ZB f=I C^{-1}A\bar G u\). ASQ28.2 and the derivative change of variable in ASQ28.5 imply on the whole input
\[
 \|Q(ZB-R_s)f\|\le e\|f\|,\qquad
 e=.000053(1+1.43/4)+1.013(1.43)/4096 .
\]
Indeed \((Z-R_s)B\) uses the complete wrong-sign bound after the genuine \(Q\subset P_{\ge97}\), whereas \(QR_s I\mathcal T_\alpha\) gains the output primitive \(1/4096\) and pays \(\sqrt{\sup p'}<1.013\). Also \(\|R_s\|_{L^2\to L^2}\le1/\sqrt{\inf p'}<1.013=c\) on the inherited two-sign space, by [GSW](R149-supplement-first-genuine-source-through-the-physical-waist-and-common-input.md).

Put \(\mathcal T=IT_F I^{-1}\) on the nonmean carrier and \(E=\mathcal T-Id=QI M_{F_*}Q\). The actual normalizer has \(\deg F_*\le192\) and \(\|F_*\|_{A^0}<185\), so \(q=185/4096\) bounds \(\|E\|\), and \(E\) connects only Fourier indices at signed distance at most 192. This distance statement remains true across the sign split; a difference in absolute quarter-indices greater than 192 forces the signed distance to be greater still. The full inverse norm is \(t=1.048\). If two spectral sets within \(Q\) have distance at least 193 then the identity and first-order terms of the inverse series vanish between them. Its complete crossing is bounded by \(v=q^2/(1-q)\). No individual output projection commutes through \(\mathcal T^{-1}\). The projections and series apply only in the precise original normalized natural angular carrier prior to the physical source.

Let \(D_1=[1024,4096]\), \(D_2=[4097,2^{20}]\). For \(D_1\) first retain intermediate \(Q\cap\{|j|\le4288\}\), paying \(t\) on it and at most \(v\) on the rest, since \(4289-4096=193\). For \(D_2\) the part \(Q\cap\{|j|\le3904\}\) crosses with cost \(v\), since \(4097-3904=193\); the remaining intermediate range costs \(t\). One may instead use \(t\) on the entire \(Q\) when this is better suited to the given original input.

On the true ASQ28 strip \(|\operatorname{Im}\phi|\le1/256\), one has \(.9\le\operatorname{Re}p'\le1.1\). Shifting the Fourier integral in its two allowed directions gives
\[
 |(R_s)_{jk}|\le\min\{\exp[-(j-1.1k)/64],\ \exp[-(.9k-j)/64]\}
 \quad(j,k>0).
\]
The conjugate sign block has the same norm. Write \(b_s=(1-e^{-s/32})^{-1/2}\). A single original input at \(k\) has norm into \(j\ge n\) at most \(b_1 e^{-(n-1.1k)/64}\), and into \(j\le n\) at most \(b_1e^{-(.9k-n)/64}\). These sum the signed same-block square coefficients directly. On the entire original \(k\ge K\) and output \(j\le n\) the Hilbert--Schmidt bound is \(b_1 b_{.9}e^{-(.9K-n)/64}\), while for \(k\le K,\ j\ge n\) it is \(b_1 b_{1.1} e^{-(n-1.1K)/64}\). Every infinite original is included by these nonnegative geometric sums; they require no band-limited assertion about \(p\). On the direct sum of the two original signs the maximum of the corresponding sign norms suffices.

## Original sectors and each pair of complete right fees

In the order shown in the table below, the original signed \(g\) suprema on the nine sectors are
\[
 (.262,.573,.198,.222,.182,.068,.099,.317,1.28) .
\]
The first seven are a complete direct integer screening of \(97\le k<8192\) with the displayed singletons removed from their containing intervals. The [checker](../scripts/fourfold_codazzi_coupled_high_natural_original_windows.py) uses the full R211 original rotation and signed-\(\mu\) balls and its rational angle residue \(t_0\) with true error \(\epsilon=3(k+1)/10^{30}\). For each group's candidate \(g\), the far check \((2.5 k(|t_0|-\epsilon)-37)g>1\) suffices by R211's nearest-pole chord. In the remaining \(1,1,1,1,34,6,4\) cases, respectively, put
\[
 m=\big|-4k(t_0-t_0^3/6)+(\mu_0/2)(1-t_0^2/2)\big|,\qquad
 d=(4k+37)\epsilon+4k|t_0|^5/120+37|t_0|^4/24+.00002 .
\]
The sine and cosine Taylor remainders and their Lipschitz bound give a true absolute denominator times \(4k\) at least \(m-d\). The integer/rational test verifies \((m-d)g>1\) in every case. The last two groups use the full R211 screen and the ASQ16 all-frequency bound. On the last group the unused singular weight \(\|\bar G\|_{H^{-4/3}}<.001505\) is also available from R211.

For each group upper \(g\), the following \(\dot H^{-1}\) fees are for the entire \(\mathcal T^{-1}QZB\) followed by the indicated natural-band projection on that original group.
On \(D_1\), use
\[
 \begin{cases}
 gt(e+b_1 e^{-(1024-1.1k)/64}),& k=99,190,692,\\
 g[t(e+b_1 e^{-(.9k-4288)/64})+vc],& k=5166,\\
 gt(e+c),& \text{remaining }97{:}3000,\ 3001{:}5199,\\
 g[t(e+b_1b_{.9}e^{-(.9K-4288)/64})+vc],&K=5200,\ 8192,\ 8192
 \end{cases}
\]
in the final three sectors. For the last sector \(K=8192\) is simply a wider valid domain containing it. The homogeneous-to-\(H^{-4/3}\) factor is \(4096^{-1/3}=1/16\) only after the actual output projection. On \(D_2\) the first three singletons and remaining \(97{:}3000\) use
\[
 g[t(e+b_1b_{1.1} e^{-(3905-1.1\cdot3000)/64})+vc] .
\]
For the other groups through \(2^{20}\) use \(gt(e+c)\), followed in all these cases by \((4\cdot4097)^{-1/3}\). For \(k>2^{20}\) take the R211 full \(H^{-4/3}\) fee \(1.061(5/2)(1.001)(.001505)\) directly. The distinct choices on \(D_1,D_2\) concern the same original input, and each uses the complete \(P C^{-1}A\bar G\) in its proper order.

Multiply the first and second fees by
\[
 f_1=10.611(.85397203137024)[4.028426+.178(.080612)],\qquad
 f_2=10.611(.42812090371085)[4.028027+8.553825(2.79\,10^{-10})],
\]
respectively. [R188](R188-actual-physical-leakage-of-both-GLW-natural-bands.md) supplies the *actual* original pre-\(J\) source integrals on each whole band, with the second physical gain, and [R206](R206-projected-strong-low-tail-of-the-high-natural-bands.md) the first same-projection physical gain. These multiply the complete right normalization, with the scalar \(10.611\) once. In particular the physical Fourier leakage from the genuine unbounded Laurent remainder is already paid on both bands.

| Original quarter-indices | First natural band | Second natural band |
|---|---:|---:|
| 99 | 0.000269794408 | 0.000982068522 |
| 190 | 0.000608459235 | 0.002147806346 |
| 692 | 0.045154756479 | 0.000742173921 |
| 5166 | 0.012125124110 | 0.169855364287 |
| remaining 97–3000 | 0.442572156899 | 0.000682200271 |
| remaining 3001–5199 | 0.165356630050 | 0.052027769241 |
| 5200–8191 | 0.018652918751 | 0.075746311101 |
| 8192–$2^{20}$ | 0.001894545566 | 0.242541218374 |
| $>2^{20}$ | 0.007649900076 | 0.073120826430 |

On each original sector add the two entries by the triangle inequality for their common projected waist output. On the original Hilbert direct sum apply Cauchy--Schwarz to these nine sums. Adding the independent infinite-natural fee gives
\[
 \left(\sum_{i=1}^9 (a_i+b_i)^2\right)^{1/2}+.015<.610102478818 .
\]
The checker bounds the \(b_s\) by \(5.745,6.05,5.49\) at \(s=1,.9,1.1\) using \(e^{-s/32}\le(1+s/32)^{-1}\), and bounds every negative exponential by the reciprocal degree-120 positive Taylor sum. Directed rational square and cube roots and upward twelve-decimal table entries give the final comparison. The improvement comes from the true right Fourier bandwidth and the orthogonality of original inputs, with both high bands signed and passed through their complete physical source. It changes no completed finite scientific target.
