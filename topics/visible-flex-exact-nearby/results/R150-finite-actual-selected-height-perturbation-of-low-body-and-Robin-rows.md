# R150 finite. The selected far height is a quantitatively small operator on the remaining physical low Schur rows

Take the original selected $Q_b$, cut $c=9/10$, outer $R=25/8$, physical angle and independently evolving even mean as in the [actual selected far-height inverse](R150-finite-actual-selected-far-height-high65-and-mean-coupled-inverse.md). Vary the remaining physical radial field $x_F=(u_j,v_j)_{1\le j\le64}$ on its original piecewise trace domain, and put
$$ U=\|x_F\|_{L^2_{r,\phi}}+\|v_F(c^-)\|_{2}+\|v_F(R)\|_2. $$
Hold the other independent inputs and the direct selected-height source fixed in this operator difference. After solving the entire true high65/mean/height block, the additional far-height feedback on the complementary **ordinary body residual** has norm $<2^{-31223166}U$. On the complementary **physical Robin residual** its raw norm is $<2^{-31223186}U$. These are perturbations of the actual remaining operator relative to the same coupled positive high/mean solve with independent far-height variation held zero. They are not the sizes of its other finite/high feedback terms.

## Varying the whole remaining head and its physical cut

Write $\sigma=3008355313/1099511627776$, $C=57293909047889/1099511627776$, $e=2.522949\,10^{-6}$, $l=1.083805\,10^{-6}$, $q=9/8$. First use zero far-height variation. In the [coupled physical high/mean solve](R150-finite-actual-coupled-high65-and-independent-mean-inverse.md), the body forcing before the mean return is bounded by $C\|x_F\|$, and the high Robin datum by $e\|v_F(R)\|$. Normalize $U=1$. The previous signed bulk, raw high and outer trace estimates give
$$ E_0\le 2q C/\sqrt{\sigma}+\sqrt{24.9}\,e<2242,\qquad
 Y_0\le 2qC/\sigma+\sqrt{24.9/\sigma}\,e<42852,\qquad
 V_0\le\sqrt{2q^2/(.080345\sigma)}C+\sqrt{12.45/.080345}\,e<5592 . $$
Here $Y_0$ and $V_0$ denote the norms of the original high bulk and even outer trace before the scalar return. As $v_F(R)$ also enters the **independent** terminal mean,
$$ Z=\|z\|\le1.00401[.164142+5.642\,10^{-8}Y_0+.258970\,l(1+V_0)]<.169 .
$$
The recovered high65 field $Y$ obeys $E(Y)\le E_0+2qCZ/\sqrt\sigma<2622$, $\|Y\|\le Y_0+42852Z<50100$. On $I=[c-1/40000,c]$ the earlier actual calculation yields
$$ B=\|Y\|_{L^2(I;H^{1/2})}<24E(Y),\qquad
 \|Y'\|_{L^2(I;H^{-1/2})}\le243 B+C(1+Z). $$
The term $C(1+Z)$ is the complete high forcing from both the varying low field and the recovered mean; no finite projection of the high unknown is made. The left cut trace bounds give
$$
 \|Y(c)\|^2\le40000\|Y\|^2+2B[243 B+C(1+Z)],\qquad
 |z(c)|\le200 Z+.005(70000)(1+Z+\|Y\|).
$$
The angular support of the physical mean row is contained in $j\le96$, so the same original $70000$ low generator bound applies. Adding the directly supplied $\|v_F(c)\|$ shows that $\|h^{(0)}_2(c)\|<3\,10^7 U$ for the same solution with independent height zero. In particular the selected feedback is now bounded as an operator on the full remaining radial field, not only on its normalized far input.

The true fixed physical-angle map costs $.11$, $\omega=10^9 2^{-31223222}$ in the selected far graph, and the norm of the height inverse is at most $1+2^{-31223189}$. Hence the height induced by this varying head satisfies
$$ \|\dot f_{B,{\rm ind}}\|_{\dot H^{2,1/6}}
 <(1+2^{-31223189})(.11)\,\omega(3\,10^7)\,U
 <2^{-31223170}U . \tag{1} $$
An independent far-height source, if present, still has its own separate response in the original units.

## Actual feedback into both low rows and the root receivers

For clarity first give the following bounds per **unit** independent normalized far height, with all other independent inputs zero. The preceding actual positive solution has $\|Y\|<.047$, $\|z\|<1.067\,10^{-6}$. On original body cells $C$ dominates $256\|d\|_{A^0}$ plus the complete nonmean reaction and ordered primitive. In a low output $1\le j\le64$, the true drift only reads input $j\le256$. The full nonmean high-to-low block thus has norm at most $4C$, including the unchanged root collar where $4(256)(11/500)+1.232276+.359852<4C$. The scalar principal cannot cross; the mean-input rank is handled on the next column. The [whole-interval NPG §3 generator inequality](R149-supplement-nonlinear-neighbourhood-physical-inverse-and-received-columns.md), obtained from the actual complete global $A_t,D_t,b_K,g_K$, gives $\|A_{F0}\|\le70000$ with its independent mean rank. Therefore
$$ \|A_{FH}Y+A_{F0}z\|<4C(.047)+70000(1.067\,10^{-6})<9.88 . \tag{2} $$
The coupled outer even trace has norm below $\sqrt{12.45/.080345}(9.44231\,10^{-6})+5592(1.067\,10^{-6})<.00609$. In the original raw low Robin row, the high projection contributes $\mathcal E_{FH}v_H(R)$ and the independent far column contributes $P_F\rho_f$. Their sum in norm is below
$$ 9.44231\,10^{-6}+e(.00609)<9.46\,10^{-6}. \tag{3} $$
This includes the physical-frequency-four row exactly once and uses the full chart's mean/angle shift. Multiplying (2)–(3) by (1) proves both announced operator bounds.

The same unit column yields root information without assuming stronger high-frequency point regularity. Its actual Airy free trace is bounded by
$$ \|M^{-1/6}v_{\ge97}(a)\|\le
 \sqrt{12.45}(9.44231\,10^{-6})+\sqrt{2q^2/\sigma}\,C(1.067\,10^{-6})<.00173 . $$
The independent root mean is below $3.77\,10^{-9}$ by the [scalar root receiver](R150-finite-actual-coupled-high65-and-independent-mean-inverse.md), using $8.062\,10^{-8}$ times the unreturned $Y_0$ of the **unit far column**, $6.367\,10^{-12}$ times its independent terminal datum including $l V_0$, and $.003455\|z\|$ for the true return. At $65\le j\le96$ the free odd root trace has norm $<16$: on the entire actual supported length $\ell=89\,10^{-7}$ the completed low193 output norm on the full input is bounded by $\sqrt{500^2+27^2}<501$, and
$$ \|P_{65:96}u(a)\|\le .047/\sqrt\ell+\sqrt\ell\,501(.047+1.067\,10^{-6})<16 . $$
Thus the **induced** corrections in these original three respective observations are below $2^{-31223179}U$, $2^{-31223197}U$ and $2^{-31223166}U$. The precise weighted high root norm is displayed; no natural negative-waist point norm is inferred from it. All other ordinary sources, independent jumps, density and world terms remain in the original actual residuals, and the still-unpaid part of the low/negative Schur operator is not estimated by the tiny selected-height contribution.
