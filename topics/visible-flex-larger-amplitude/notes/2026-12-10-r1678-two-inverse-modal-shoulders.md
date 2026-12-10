# Two low angular modes obtained by inverse meridian design

The following [body constructions](../results/R1678-a-thick-high-mode-sphere-and-a-macroscopic-four-frequency-motion.md) are separate physical inputs from the high-order existence theorem. Their two native computations concern the particular order $m=6$. All finite parameter words have completed. The high-order theorem uses geometric openness and spectral counting, and does not take curvature or diameter bounds from these two finite searches.

Write $r=1/G$, $G''+QG=0$, $G(0)=1$, $G'(0)=0$, $z'=Lr^2$ and $Q=P'/2-P^2$ as on R1600. For every angular order $m$, a longitudinally even field on the rotational sphere $X=(r e_r,z)$ has components
$$
 Y_m=r h_m\cos(mq)e_r-\frac{r h_m}{m}\sin(mq)e_q+
 \frac{u h_m-h_m'/m^2}{L}\cos(mq)e_z,\qquad u=G'/G.
$$
The angular and mixed strains vanish by direct differentiation. The remaining longitudinal strain is zero precisely when $h_m''+m^2Qh_m=0$. In particular $h_2=\exp(-2\int_0^x P)$ is exact for every odd $P$.

For $m=6$ write $h_6=h_2^3 W$ with $W(0)=1,\ W'(0)=0$. The exact equation becomes
$$
 W''-12P W'+12P'W=0,\qquad (P/W)'=-W''/(12W^2)
$$
on every interval with $W\ne0$. Retain the actual R1600 input $P$ on an entire small fixed axial interval. There $P$ starts with a positive cubic and $W'= -12P+O(x^7)<0$ for small positive $x$. Continue $P$ monotonically into a short positive plateau $P_0$ with a smooth cutoff of $P'$. The integrating factor in $W''-12PW'=-12P'W$ shows $W'<0$ while $W$ stays positive, which it does during a sufficiently short transition. On the plateau $W=A+D\exp(12P_0 x)$ with $D<0$; it crosses zero at a finite point and is strictly negative thereafter. This traverses the only required zero with an actual smooth coefficient.

Starting at $x_0$ with $W_0<0$ and $W'_0<0$, smoothly taper the known plateau derivative $W'_0\exp(12P_0(x-x_0))$ to zero over a short positive length $d$, using a nonnegative smooth cutoff equal to one near zero and identically zero near $d$. Integration gives a smooth $W$ ending in a negative constant $W_e$. Recover $P$ on this nonzero interval by the exact first-order inverse formula with its input value $P_0$. It agrees to all orders with the plateau near the start and is constant $P_e$ on the tail. Integration by parts gives
$$
 P_e/W_e=P_0/W_0+W_0'/(12W_0^2)-\tfrac16\int_{x_0}^{x_0+d} W'^2/W^3\,dx .
$$
The integral tends to zero as $d\downarrow0$, while the first two terms are negative. Thus $P_e>0$ for some fixed $d>0$. Both $h_2$ and $h_6$ decay with the correct pure polar powers $\exp(-2P_e x)$ and $\exp(-6P_e x)$, respectively. The exterior $G$ has the exact form $c_+\exp(P_e x)+c_-\exp(-P_e x)$ with $c_+>0$: the full-line operator $-\partial^2-4Q$ is nonnegative by its positive null solution $h_2$, and $-\partial^2-Q$ is its convex combination with $-\partial^2$ with strictly positive coefficient on the latter. Positivity on every finite Dirichlet interval rules out any zero of even $G$, by reflection. If $c_+=0$ it would be a decaying zero eigenfunction of the latter operator, impossible by that same quadratic inequality. Thus the rotational sphere closes at two genuine polar points. Since $r$ is a smooth odd analytic function of $\exp(-P_e x)$ on the tail, the horizontal and vertical bending pieces have regular polar expansions (the leading harmonic of order $m+1$ carries at least the same radial order). The two first fields are exact on one complete closed reference, not just at a finite truncation. The normalizations at the waist give $h_2=h_6=1$ there. The reflected endpoint immersions $X\pm(c_2Y_2+c_6Y_6)$ have identical full first forms, because the combined field has zero linear strain; both angular orders change sign under the same quarter turn. Immersion and a positive tube follow for sufficiently small amplitudes by $C^2$ stability of $X$. Macroscopic thickness and a connecting isometric path have to be established separately.

At a prescribed net waist amplitude $A=c_2+c_6>0$, the marked diameter difference gives a registered material lower bound $2A$. The waist derivative is $e_q-H e_r$ with $H=(3c_2/2)\sin2q+(35c_6/6)\sin6q$. Set $x=\cos2q$. The signed curvature numerator is $1+H^2+P_A(x)$, where
$$
 P_A(x)=3 A x+c_6(140x^3-108x).
$$
At $x=\sqrt{27/35}$ the control term vanishes. The choice $c_6=-A/72$, $c_2=73A/72$ gives a cubic whose global maximum on $[-1,1]$ is exactly $3A\sqrt{27/35}$ there, and whose minimum is its negative. This follows by differentiation and checking both endpoints. Thus this choice minimizes the uniform size of the angular curvature perturbation at fixed material stroke. For $A=.336$, the lower bound $1-3A\sqrt{27/35}>.11$ on the numerator is substantially positive. Actual curvatures include the denominator $(1+H^2)^{3/2}$. The result concerns the waist and does not certify the complete meridian at that amplitude.


## Matching a prescribed polar slope by one quadratic equation

There is a second choice of shoulder with no artificial constant plateau. Continue the unaltered R1600 data, including the order-six even waist solution, to $x=a$ with $W_a\ne0$. Normalize $U=(W_a/W)^{1/2}>0$ on a sign-preserving shoulder of length $d$. The inverse identity above is exactly
$$
 [P U^2-UU'/6]'=-2(U')^2/3 .
$$
Thus $W=W_a/U^2$ recovers the order-six field, while
$$
 P=\frac{P(a)-U'(a)/6+UU'/6-(2/3)\int_a^x(U')^2}{U^2}.
$$
If $U$ reaches a positive constant $v$ with zero first and second derivatives at the outer edge, and remains constant there, a prescribed exterior $P=B_e$ is obtained exactly when
$$
 B_e v^2+\tfrac23\int_a^{a+d}(U')^2=P(a)+W'(a)/(12W_a).
$$
For any interpolation $U=U_0+vU_1$ with the prescribed endpoint two-jets this is a single real quadratic in $v$. All positive roots must also pass the positive-$U$ guard on the entire interpolation. The concrete construction uses a quintic Hermite interpolant matching $U,U',U''$ from the original core, with two polynomial bubbles having zero endpoint two-jets. The resulting $P,P'$ match across both seams. This suffices for $C^2$ spatial embeddings: $G,h$ and their first two derivatives match and the vertical component has first derivative $(u h'-u^2h)/L$, so its second derivative is continuous as well. The short constant tail solves both modal equations exactly in polar powers. The tests evaluate both endpoint Gram tensors in the same physical coordinates.

## Complete physical budgets

The [first source](../scripts/r1678/plateau_inverse.py) is 9452 bytes, Git blob 595293ddda07a88731f16302e1f2993a9e649fd0. [Original workflow and parameters](https://github.com/Rogerhu12/math-research-public/blob/4d835c2e0745877c16e8996247f419f367f18db2/.github/workflows/larger-6b811939-two-exact-fields-through-a-preserved-waist.yml). [Run 48664370219](https://github.com/Rogerhu12/math-research-public/actions/runs/48664370219) contains two complete 54-profile words. For each accepted profile the tests use six fixed axial scales and three fixed net amplitudes, and independently refine its two best parameter choices. In the core word, 18 positive-mode entrance profiles passed the prescribed node and end-slope guards; all 324 of their initial parameter triples were tested. The shoulder word had zero accepted profiles under the same positive entrance or outgoing guards. An already crossed node is outside this first interpolation and gives no general exclusion. The best independent core audit had $(c,d,k,j,\ell)=(.68,.30,1,1.75,2.10)$, $L=.365$, $A=.355$, $D=4.96767$, material lower bound $.142924D$, $1/(CD)=.073922$, and weighted support quotient $.129839D$. The two endpoint Grams differed by $1.12\,10^{-15}$ on this grid.

| job | dual_profile.json SHA-256 | dual_meridians.npz SHA-256 |
|---|---|---|
|149573418424|eba71e4021cc9cd805a3f8972e03f47a7177d7e76314f57b4614f7e068964c77|d29f1fa9ea912172bfba5a1e3b8b142e37993c41d244b4a5330a5d60c13c1f51|
|149573418832|0a2f528f0bd019870050b6c096cfdea7562394da84cc73884516c8ed6fa33e04|8739c76e681f900923b900c9df0ef75cf421d39cabb54650c4b9ad19b6a76d85|

The [natural attachment source](../scripts/r1678/natural_node_inverse.py) is 10099 bytes, Git blob b162e3cc279639468fc429b5dce64bccf4ad1a0a. [Original workflow and parameters](https://github.com/Rogerhu12/math-research-public/blob/d92b96e414a8f8957a37383398f0dff6e9babec5/.github/workflows/larger-6b811939-inverse-square-root-shoulders-on-the-natural-core.yml). [Run 48665163099](https://github.com/Rogerhu12/math-research-public/actions/runs/48665163099) used both signs of the inherited sixth-mode coefficient. Each word tested 245 different shoulder quadratics, including both real positive roots when both passed the guards. The inner word completed 124 accepted root profiles and had 172 guarded input or root records. The outer word completed 353 root profiles and had 26 guarded records. Each accepted root was tested at five axial scales, three amplitudes and two unequal ratios, followed by an independent fine audit of the two best triples. Both words returned all records. In the inner word the best joint ratio for material, focal and support constraints had $a=1.47,d=1.50$, skew $-.08$, $B_e=.5704$, $L=.37$, $A=.32$, $c_6/A=-.0035$. It gave $D=3.51759$, material lower bound $.181943D$, $1/(CD)=.072320$, and weighted support quotient $.193314D$. The sampled worst absolute principal curvature $3.93092$ occurred at $x=2.22,q=\pi/2$. The best outer word had material lower bound $.175576D$, $1/(CD)=.065234$, and weighted support $.186549D$. These are observed joint optima within the returned table and finite grids. The numerical words do not produce a certified low-mode macro movie.

| job | natural_dual.json SHA-256 | natural_dual.npz SHA-256 |
|---|---|---|
|149576244997|e593825f300bcd7f5b2c947fda2e8fbb428ecf9883712fa2203b524191575a04|e32ab4930ce343c369036a4d2ad40b2d3dd8f5786408cccf7916dfa4aded18ca|
|149576240578|7b80d3354b915d42c77d9483c63b99a49b20556eb186d2e38826baf5ac5bcf57|a0f3b1ccac4d2d6e6b6ea1652e2d88a0dae2b71fc61f7e9b1a773434391669b5|
