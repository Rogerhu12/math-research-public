# The two fixed Dirichlet polar sources in the complete R628 response

For the selected physical R607 field, the two free-cut parts of the retained source cost less than **\(2.678853\,10^{-14}\)** and **\(3.464540\,10^{-14}\)** in the two installed material weights. These figures include the signed differences from the original three encoded sources, the true cap differential on the field, and the independent northern homothety. For the same R618 response this gives \(\|u\|_{H^1}<7.21004\,10^{-9}\) and \(|\delta\xi|<9.18102\,10^{-9}\). The angular and radial complements, both gauges, and the original phase and material parameters enter the estimates below. [Original physical source](2026-12-08-e68bc6c3-R618-common-weights-and-polar-source.md) · [Complete domain of this response](../results/R628-the-complete-material-domain-of-the-actual-phase-bordered-response.md)

## Comparison at the original scalar boundary data

Write \(V_b,P_b\) for the R497 boundary height and outward slope and \(\mathcal P\) for the genuine R484 Dirichlet-to-normal map of that cap. The observed reference term is the original conormal \(D_b(P_b-\mathcal P(V_b))\) with its slope-primitive remainder. The 194 physical input coefficients at each end, the metric and the scalar trace are fixed. A trial curvature trace \(A_1,\ldots,A_{12}\) and auxiliary central scalar \(d\) produce a comparison pair \(V_*,P_*\). The radial polynomials have degree 44. All their residuals on the entire polar half-line are checked by the original R570 verifier. Its bound \(e_T\) propagates through the support correction \(D_s\), the scalar support function \(h\), and the angular derivative \(\phi'\). The term \(w/d\) in \(h_0\) is evaluated anew on every pass. [Physical verification on the complete caps](2026-12-07-e68bc6c3-R570-verified-polar-meridian.md)

Let \(m_*=d^2\langle(1+D_s)^2+h^2+\rho^2(\phi')^2\rangle/2\). The next auxiliary center is the Q128 midpoint of \(d+d(V_{b,0}-m_*)/(2m_*)\). With \(n=3j\) use the signed angular discrepancies \(s_j=n(n-u)V_{b,j}+2w\rho d\,nL_{*,j}/(n+u)\) to choose the next binary64 curvature coefficients \(A_j-s_j/(w\rho d)\), \(1\le j\le12\). These updates only choose trial coefficients. Each candidate is verified individually. Its scalar comparison uses \(q_\mu=|V_{b,0}-m_*|+e_{m_*}\) and the sum of \(1.01^j|s_j|\) through 560 together with the angular tail and the propagated \(L_*\) error. On the entire segment back to \(V_b\) the verifier checks the original scalar-mean and angular chart bounds. It then applies both R484 differential rows, including the mean coefficient \(1.001/u\) and its angular cross term. This compares \(P_*\) to \(\mathcal P(V_b)\) at precisely the prescribed height. The trial scalar, selected rotation, two gauges and physical metric are the same as in the original source.

| End | Chosen pass, numbered from zero | Physical mean discrepancy | Weighted angular discrepancy | Weak mean radius | Shared weak oscillatory radius |
|---|---:|---:|---:|---:|---:|
| South | 4 | \(6.238\,10^{-22}\) | \(9.4610\,10^{-17}\) | \(3.621685\,10^{-19}\) | \(3.678206\,10^{-19}\) |
| North | 3 | \(2.81474\,10^{-20}\) | \(7.82887\,10^{-18}\) | \(1.586094\,10^{-20}\) | \(1.615995\,10^{-20}\) |

The last two columns give one mean radius and one oscillator Wiener radius at weight 1.01. The southern and northern slope-primitive remainders are respectively below \(2.187571\,10^{-30}\) and \(2.946907\,10^{-34}\). Each nonconstant weak moment carries half its physical cosine coefficient. Every signed center is returned through order 354.

## Original three sources and both free traces

The five exact input vectors give the actual cut values \(t_{e,j}\) and scaled metric parameter \(16\eta\) directly. Restrict the three original Bernstein controls from their binary64 span to \(|\xi|\le1.699864\,10^{-7}\) by the three exact blossom pairs \((a,a),(a,b),(b,b)\). For each control add the modeled field rows \(s_e(3j)m_jt_{e,j}\) at \(j>0\) and \(c_e t_{e,0}\) at zero to the newly measured base moments. Here \(s_e=.225620999,.143429934\), \(c_e=-.000035918233789,-.000004099098897\), and the northern mean also contains \(-1.1896288443220617(.00000904277924989749)\eta\). The program reads these literals with the original binary64 convention. Subtract the correspondingly restricted original free-cut targets, member SHA-256 **78d4a5b984a7ddfe68bd3ad0487a10b5e7579b45f0d849c76167a4d6a802ef26**. All subtraction and control operations on the model centers use rational arithmetic. The resulting two signed \(355\times3\) arrays and their radii can also be used as separate right-hand sides. The frozen multiplier and the two gauges continue to use their original rows. [Three physical Bernstein sources](r508_physical_material_integral/r596_joined_physical_load.py)

For the genuine trace constants \(T_{e,j}\) of the installed weight, define \(k_{e,j}=T_{e,j}/\sqrt{m_j\sqrt{1+9j^2}}\). A deterministic endpoint row \(v\) costs at most \(\|k_e v\|_2\), with the original two endpoints summed. The remaining mean and oscillator costs at a cut are bounded in quadrature by \(T_{e,0}r_{\rm mean}\) and \(r_{\rm osc}\max_{j\ge1} k_{e,j}/(2\,1.01^j)\). Add the signed center interval radii and \(\max_j T_{e,j}\) times the primitive remainder. The true cap differential on \(t_e\) costs the original \(.000088312\) or \(.000016163\) times its nonconstant \(H^{1/2}\) norm, plus \(8.147\,10^{-8}|t_{S,0}|\) or \(1.235\,10^{-9}|t_{N,0}|\). Also retain \(1.71713\,10^{-8}|\eta|\) on the north, the original assembly enlargement \(1.000008\), and positive arithmetic padding. These are estimates on free radial traces.

| Reserve | Complete left / middle / right control upper bounds, in \(10^{-14}\) | Maximum after retaining the signed increment as input, in \(10^{-14}\) |
|---|---|---:|
| \(4.79154174\,10^{-10}\) | 2.557158 / 2.618005 / 2.678853 | 2.610417 |
| \(2.43\,10^{-10}\) | 3.306670 / 3.385605 / 3.464540 | 3.375751 |

Using the complete column, form the original positive retained sum with the corrected comparison trial. At each reserve \(r\) add the newly measured two-cut amount, the force and joint-model columns \(3.532610,1.975542\) or \(4.486447,2.255631\) in units \(10^{-14}\), the original regular \(7.129300\,10^{-15}\sqrt{\mu/r}\), the ordinary \(.540785\,10^{-18}/\sqrt r\), and the measured sleeve \(3.143477\,10^{-18}\) or \(4.107954\,10^{-18}\). The two sums are below \(1.137077\,10^{-13},1.467728\,10^{-13}\). Combine with the unchanged \(Z<5.498117\,10^{-16}\) in quadrature at multiplier \(\sqrt{306/.0998}\). The complete diagonal roots are below \(1.177128\,10^{-13},1.498971\,10^{-13}\). The existing second-reserve inverse including both gauge errors gives \(\|B^{-1}f\|<1.349062\,10^{-8}\). The four-arc original-control numerator includes \(600\|P L\|\) with \(\|P L\|<3.917\,10^{-17}\), the additional direct sleeve fee \(2.993548\,10^{-16}\), the two scalar-port terms, and the calibrated \(345.951078\) factor on the first root. It is below \(4.328045\,10^{-11}\). The Schur denominator exceeds .0047141229. Thus the full original-control root \(G_r\) is below \(1.496550\,10^{-13}\); the unit field observation gives the stated \(H^1\) estimate. This sharpens one prescribed linear response. The uniform nonlinear inverse and the exterior matching problem require separate estimates. [Complete trial and scalar terms](2026-12-09-e68bc6c3-R628-corrected-comparison-trial-on-the-original-collars.md) · [Calibrated phase comparison](2026-12-08-e68bc6c3-R618-resolved-real-phase-and-locked-response.md)

Run 48288526509, job 148249534874, pulled commit **b58bdaff2efced3f1b9713e41be194da4bd9fe45** at 11:09:44.417898506 UTC on 9 December 2026 and verified both rule files. Artifact 16274093478 has ZIP SHA-256 **57a0c40f9c7e564566fbdff91a1a82d5f57e770cb39cbff49b71f419735f1577**. Its signed update NPZ SHA-256 is **f37a77f07adcb94fb9082e093d30eb9526dd389cea9558010ef196759d59dba4**. [Calibrated cap verifier](2026-12-09-e68bc6c3-R628-recalibrated-physical-cuts.mjs) · [Free-trace reader](r508_physical_material_integral/r628_recalibrated_cut_prices.py) · [Run and machine output](https://github.com/Rogerhu12/math-research-public/actions/runs/48288526509)

## Resolving the physical conormal multiplier

For the same selected three controls and the same two genuine Dirichlet caps, the complete free-cut costs are below \(2.430166\,10^{-14}\) and \(3.141865\,10^{-14}\). The corresponding prescribed original-control response satisfies
\[
 \|u\|_{H^1}<7.07237\,10^{-9},\qquad
 |\delta\xi|<9.00485\,10^{-9},\qquad
 \|u+\delta\xi d_1A_3\|_{H^1}<7.10479\,10^{-9}.
\]

Use the actual R497 trace \(V_b\), outward slope \(P_b\), and the same verified pass 4 south and pass 3 north from the preceding calculation. The trace mismatch and the slope-primitive radius reproduce their original interval endpoints exactly. In the \(1.01^j\) Wiener algebra truncate \(V_b,P_b\) at material order 24, writing the truncations as \(V_L,P_L\). Let \(C_L=(V_{L,\theta\theta}+uP_L)/w^2-1\), \(W_L=2V_L-(P_L^2+V_{L,\theta}^2)/w^2\) and \(t=(W_L-W_0)/W_0\), with \(W_0\) the positive reference value computed from the physical constant terms. Use the finite Laurent polynomial
\[
 D_L=W_0^{-3/2} C_L \sum_{i=0}^4 {-3/2\choose i}t^i .
\]
Its degree is at most 216. If \(t_v,t_a,t_{aa},t_p\) bound the discarded height, first and second angular derivatives, and slope, take
\[
 e_C=(t_{aa}+|u|t_p)/w^2,\qquad
 e_W=2t_v+\{(2\|P_L\|+t_p)t_p+(2\|V_{L,\theta}\|+t_a)t_a\}/w^2 .
\]
These sums contain every omitted physical coefficient, including the analytic tails. With \(q=\|t\|\) and \(m>4\) the verified common Wiener denominator margin, the coefficient error in \(D_b\) is at most \(m^{-3/2}(e_C+3\|C_L\|e_W/(2m))\). Add the binomial tail \(W_0^{-3/2}\|C_L\||{-3/2\choose 5}|q^5/(1-1.5q)\).

| Quantity | South | North |
|---|---:|---:|
| \(q\) | \(2.694038\,10^{-7}\) | \(2.662494\,10^{-9}\) |
| Coefficient error | \(2.923153\,10^{-14}\) | \(8.542195\,10^{-15}\) |
| Additional binomial tail | \(9.678\,10^{-34}\) | \(1.001\,10^{-34}\) |
| Combined error times the computed normal discrepancy | \(3.267596\,10^{-30}\) | \(4.1490\,10^{-33}\) |

Multiply \(D_L\) by the entire degree-560 signed slope-discrepancy center before reading its \(0,\ldots,354\) Fourier coefficients. The multiplication uses Q128 interval Laurent convolution. The uncertain slope has independent mean budget \(b_m\), one shared oscillatory budget \(b_o\), and the full omitted normal tail \(t_N<1.001\,10^{-34}\). Write \(a=|A_0|\), \(d=\|D_b-A_0\|\) for the R570 constant comparison, and \(e\) for the last line of the table. The resulting mean radius is bounded by \((a+d)b_m+d(b_o+t_N)+e\), and the oscillatory radius by \(d b_m+(a+d)(b_o+t_N)+e\). This includes transfer between the constant mode and nonconstant modes. The signed center intervals and exact original primitive are added separately.

For the field-differential term on a nonconstant input \(f\), the flat polar Poisson extension obeys \(\|J f(\tau)\|_2\le 10^{-1/4} e^{3\tau}\|f\|_{H^{1/2}}\) for \(\tau\le0\). An arbitrary output test \(g\), including its mean, satisfies \(\|Jg(\tau)\|_2\le\|g\|_{H^{1/2}}\). Thus the direct Poisson potential term of the complete R487 Schur estimate improves from \(a_*P_0/(2c_0)\) to \(a_*P_0\,10^{-1/4}/(2c_0+3)\), where \(c_0=.9997\) and \(P_0=2H_0 w_{\rm cut}^2/(|d_0|(1-d_{\rm geom})^3)\). All zero-trace and mixed terms retain their full estimates. A rational lower bound for the improvement is
\[
 a\,2H w^2(1/2-.563/4.99)/2.12 ,
\]
taking \((a,H,w)=(.225,.998,.01831)\) south and \((.143,.63449,.00973)\) north. Here \(.563^4\,10>1\) and \(4.99<2c_0+3\). The two gains exceed .000027400 and .000003110. Use .000060912 and .000013053 on the nonconstant input; the original complete \(T1\) errors apply to the constant input. The independent northern metric column, both natural endpoints and all Fourier tails remain included. [Complete Poisson potential and Schur formula](2026-12-06-e68bc6c3-R487-low-schur-poisson-polar-harmonics.md)

| Reserve | Complete left / middle / right, in \(10^{-14}\) | Maximum with signed increment supplied separately, in \(10^{-14}\) |
|---|---|---:|
| \(4.79154174\,10^{-10}\) | 2.308468 / 2.369317 / 2.430166 | 2.346864 |
| \(2.43\,10^{-10}\) | 2.983991 / 3.062928 / 3.141865 | 3.035311 |

The complete column and the previously measured body give retained sums \(N_\mu<1.112208\,10^{-13}\), \(N_\rho<1.435461\,10^{-13}\). With the identical continuous \(Z\), full diagonal roots are below \(1.153124\,10^{-13},1.467391\,10^{-13}\). The second-reserve field inverse is below \(1.320833\,10^{-8}\), and the four-arc phase numerator below \(4.244996\,10^{-11}\). Keeping both gauge errors, both scalar ports, the auxiliary removal and the positive sleeve fee in the preceding reduction gives \(G_r<1.466416\,10^{-13}\). The held field term costs \(.0036|\delta\xi|\), using the original \(d_1,A_3\) bounds and the compact support of length less than .2. This yields the three response bounds above. The unaugmented nonlinear residual and the remaining matching spectrum have their own estimates.

Run 48290726169, successful job 148261594931, pulled **dac2442cd42d179b3481feecee5ae984636a6af5** at 11:30:15.782824146 UTC on 9 December 2026 and verified the two rule blobs. Artifact 16277541760 has ZIP SHA-256 **70e23565604705e26579e15a920eb0e1c8c7dfc8aea219cecbbd034fe20c6872**. Its signed update has SHA-256 **548171722c4f0ff40c43dd7da4da31d0024d9d539a557ed52a1c9e4aef89152f**. [Interval convolution](2026-12-09-e68bc6c3-R628-physical-conormal-product.mjs) · [Verified price reader](r508_physical_material_integral/r628_recalibrated_cut_prices.py) · [Scientific output](https://github.com/Rogerhu12/math-research-public/actions/runs/48290726169)

## The natural problem along the full physical height segment

The complete polar costs at the two reserves are now below \(1.431944\,10^{-14}\) and \(1.856196\,10^{-14}\). The signed cut coefficients and trace weights are those above.

Let \(z_s=(1-s)V_*+sV_b\), \(f=V_b-V_*\), where \(V_*\) now denotes the **exact** trace of the verified comparison chart. For each \(s\in[0,1]\) use the genuine R484 cap with data \(z_s\) and the original metric. Write \(A_s>0,E_s\) for the two natural boundary-gradient coefficients in the outward clock and \(\Lambda_s\) for its natural conormal. Green’s identity gives the conormal \(A_sD\mathcal P_s f+E_s f_\theta\). Put \(A_b=-D_b\), \(R_s=A_b/A_s\) and \(a_s=H_0/d_s^2\). Then
\[
 A_b(D\mathcal P_s-|D_\theta|)f
 =R_s(\Lambda_s-a_s|D_\theta|)f-R_s E_s f_\theta
    +R_s(a_s-A_s)|D_\theta|f .
\]
The integral over \(s\) bounds exactly the difference left by the signed angular principal part at these boundary heights. 

The verifier of the comparison trace checked the admissible mean and angular input along this whole segment. In the notation of R484, its two data errors satisfy \(|f_0|\le q_\mu\), \(\sum_{j>0}1.01^j n(n-u)|f_j|\le q_v\), \(n=3j\). With nonzero cosine mass \(1/2\) these give
\[
 \|f\|_{H^{1/2}}\le q_\mu+.210q_v,\qquad
 \|f_\theta\|_2=\||D_\theta|f\|_2\le .354 q_v .
\]
Indeed the ratios of \((1+n^2)^{1/4}\) and \(n\) to \(n(n-u)\) decrease for \(n\ge3\). The two positive rounded factors are checked at \(n=3,u=1\).

For the entire cap use the R478 curvature ball of radius .007 and at the cut use \(\|A\|<.003,\ \|B\|<.003(1.0315),\ \|D_{\rm cut}\|<.0000012\). The signed support parameter has magnitude between 2.09 and 2.12 on the negative branch. With \(c_0=.9997,\ T=H_0(1+e)/(1-.007),\ x=Tw_{\rm cut}/c_0\), the outward meridian equations give
\[
 d_{\rm hist}\le .0000012\cosh x+(.040044+.02\cdot.00152)\sinh x+
 [1+1/(2.09H_0)](\cosh x-1).
\]
Both rational power-series upper bounds in the checker use \(x<.019\). R487's whole-history \(E_A,P_0\) now give \(e_{YY}=E_A+P_0/(4c_0^2)\), \(e_{JJ}=E_A+P_0/(2c_0)\), \(e_{JY}\le E_A+P_0/(2 c_0\cdot1.413)\). The complete zero-trace elimination gives \(\|\Lambda_s-a_s|D_\theta|\|\le a_s[e_{JJ}+e_{JY}^2/(1-e_{YY})]\). [Polar history comparison and complete Schur formula](2026-12-06-e68bc6c3-R487-low-schur-final-analytic-cap.md)

At the cut \(A_s/a_s=t(1+a)/(1+D)^2,\ |E_s|/a_s=|t b/(1+D)^2|\), where \(|t-1|<.00005\). Thus the Wiener radius of \(A_s/a_s-1\) is below .00310. To multiply in \(H^{-1/2}\), split \(R_s\) into the constant \(|A_0|/a_s\) and its remainder. The constant has its exact scalar price; the remainder costs at most eight times its \(1.01\) Wiener norm. The other two summands of the exact identity are bounded first in physical \(L^2\), using \(\|R_s\|_\infty\) and the measured derivative bound.

| Full-segment upper bound | South | North |
|---|---:|---:|
| Physical \(H^{1/2}\) input | \(1.986868\,10^{-17}\) | \(1.672208\,10^{-18}\) |
| Natural operator distance | .002151249 | .001137906 |
| Multiplication by \(R_s\) on \(L^2\) / \(H^{-1/2}\) | 1.021623 / 1.060533 | 1.019408 / 1.043453 |
| Integrated discrepancy in \(H^{-1/2}\) | \(9.369049\,10^{-20}\) | \(4.524213\,10^{-21}\) |
| Including the finite chart, normal tail and convolution arithmetic | \(9.382997\,10^{-20}\) | \(4.524215\,10^{-21}\) |

The last line adds \(\|A_b\|_\infty[|wd|(e_h+\rho e_{\phi'})+t_N]\) for the original verified finite reconstruction, and the measured product arithmetic. It is charged with the maximum **actual** endpoint trace factor. The independent primitive, dyadic row radii, original three model centers, both field columns and northern homothety are added separately as positive terms. The new complete left, middle and right costs in \(10^{-14}\) are respectively \(1.310246,1.371095,1.431944\) at the first reserve and \(1.698322,1.777259,1.856196\) at the second. With the same body, \(Z\), gauges, direct phase and control-column terms this gives \(G_r<1.345965\,10^{-13}\), \(|\delta\xi|<8.30068\,10^{-9}\), \(\|u\|_{H^1}<6.52210\,10^{-9}\) and \(\|u+\delta\xi d_1A_3\|_{H^1}<6.55199\,10^{-9}\).

Run 48295941269, job 148275230878, pulled **7bada762f34fd553e3cd71cbfd94cb7080af336c** at 11:53:30.797371314 UTC on 9 December 2026 and verified the two rule blobs. Artifact 16280875303 has ZIP SHA-256 **cf8b036aec45bd2cd217238f1bc785a58b00fb92823242d46aebcfc75097ea14**. [Rational and trace calculation](r508_physical_material_integral/r628_cap_height_segment.py) · [Run and output](https://github.com/Rogerhu12/math-research-public/actions/runs/48295941269)
