# A frequency-weighted reflected sleeve and an inverse on the enlarged physical exterior

At the R607 lock, **582 additional slow traces** can be eliminated jointly from the 61970-coordinate physical shooting equation. There are **61385 remaining trace coordinates, including zero, and three original controls**. The largest remaining optical magnitude is **29985342918350**. The entire enlarged exterior has weak inverse norm below 50 and R619 shifted graph inverse norm below 51.091535. This is an inverse on the enlarged raw physical block and gives an exact reduction of the finite Schur equation. Invertibility of the remaining 61388-dimensional matrix is open.

Use the smaller selection of the [eight-group exterior](2026-12-09-e68bc6c3-R634-complete-eight-group-midpoint-exterior.md). The raw row is the original R518 cap-to-cap Wronskian, with both exterior halfweights restored. The mean is a separate retained trace. On the positive orders of the reflection-even representation write \(D_j=j,\ U_j=e^{-i\pi j\alpha}\). Multiplying the physical row by \(U\) gives the free-plus-true-mean diagonal
\[
 \Delta_j=2j\cos(\pi j\alpha)-2\pi b\sin(\pi j\alpha),\qquad
 \alpha=(-1114+3\sqrt3)/1693,\quad .69447969872\le b\le .70523388664 .
\]
The only exterior row multiplier after dephasing is the diagonal sign of \(\Delta_j\). Both temporal signs, both physical feet and all intermediate angular orders propagate between the unrestricted southern and northern caps. The original \(16\delta\eta,\delta\kappa,\delta\xi\), the two gauges and the phase output keep their original rows, columns and units.

## The new sets and their divisors

Put \(H=2^{41}\), \(H_0=2^{48}\). Keep seven ordinary ranges with lower ends \(45000,64000,68500,75000,2^{19},2^{28},2^{34}\). The first five use their original thresholds \(7190,6887,4464,850,425\). In the last two lower the thresholds from \(100,38\) to \(85,26\). Below \(H_0\), add to the ordinary exterior only an old retained \(j\) for which
\[
 \inf_b j\,{\rm dist}(j\alpha+b/j,\mathbb Z+1/2)>T_i .
\]
There are 342 such indices. Above \(H_0\) keep the full old partition, including the unbounded last ordinary set and the exceptional set \(E_\infty\). From the indices still retained, take \(j\ge H\) with the certified lower value of \(j|\Delta_j|\) above \(1.5\,10^{14}\). This adds 240 further indices to \(E_\infty\), forming \(E\). These two additions are disjoint.

For reproduction, bound \(\sqrt3\) by consecutive 180-bit dyadics. For each old retained \(j\ge2^{28}\) the checker verifies that both endpoints of \(j\alpha\) have the same floor \(k\). A lower bound for the reduced distance times \(j\) is
\[
 d=\max(0,j(j\alpha_l-k-1/2)+b_l,-j(j\alpha_h-k-1/2)-b_h).
\]
Here the old retained distance is at most \(100.011/j\), so the comparison with \(2j\sin(\pi d/j)\) and the change from \(\pi b/j\) to \(\arctan(\pi b/j)\) together lose less than \(10^{-8}\) in \(|\Delta_j|\). The checker takes \(2\pi_l d-10^{-8}\) as its individual lower bound. Every new exceptional index has \(|\Delta_j|>1.16143\); the old infinite exceptional bound is \(>.57145549\). Throughout \(E\), put \(d_E=.57145548\). The following bounds include the entire infinite continuation by \(H_0d_E\) and \(H_0\sqrt{d_E}\), respectively:
\[
 A_E:=\inf_E j|\Delta_j|>1.57026212480121\,10^{14},\qquad
 B_E:=\inf_E j\sqrt{|\Delta_j|}>1.9781655693146\,10^{13}.
 \tag{1}
\]
The ordinary floors are \(d_i=2l_i\sin(\pi T_i/l_i)-10^{-8}\) with the sine evaluated from below, as in the [physical signed-block proof](2026-12-09-e68bc6c3-R634-simultaneous-physical-signed-block.md). Write \(w_i=d_i^{-1/2}, w_E=d_E^{-1/2}\) for the upper bounds used in the comparison. On every component the actual conjugation of the form uses \(|\Delta|^{-1/2}\), including on \(E\).

## A two-sided weighted estimate for the same sleeve operator

Let \(K\) be the complete narrow-sleeve reflected **plane** contribution in the original first-insertion row. The two reflected legs carry their original R518 coefficients. In this paragraph only the added pure third time jet on the narrow Bernstein pieces is included. The omitted smooth portion, both first-order waveform corrections and the whole rest of the first insertion are priced below.

On an inward material leg hold \(u=3(x\pm s)\) fixed. The other foot \(v=3(x\mp s)\) satisfies \(|d_\tau v|=6zr_\mp\). Thus the physical measure in the reflected impulse, including \(zr_\mp\,d\tau\), is precisely the measure for integrating the other boundary factor with respect to its own angular variable. For a nonzero-mode input \(Df\), its zero-mean angular primitive has \(L^2\) norm \(\|f\|_2\), because the multiplier \(|n|/(in)\) has unit modulus. The change between the two physical feet bounds the transported primitive norm by \(\sqrt{1.685}\|f\|_2\). No columnwise triangle or frequency count occurs here.

In particular one can apply the high-frequency integration by parts *before* replacing the primitive norm by \(1/J\). For one physical section let \(v_0\) bound \(1/z\); \(t,t_\theta,n\) are the original Bernstein bounds on the variation of the acceleration, its angular derivative, and the variation of its time derivative including both jumps to zero. The multiplier in the primitive is \(p/(qWw^2r_+r_-)\). The bounds along either true foot are \(|D_up|<45,\ |D_u W|<121,\ |q'|<30,\ |D_u\log(r_+r_-)|\le50+400000z\). With the same physical derivative and the same full material angular transport, the bound used on that section for \(Df\) is
\[
 \frac{\sqrt{1.685}}6\{ {\rm rate}\,t+
 3.663752(1.370091)v_0^2(n+10t_\theta)\},
\quad
 {\rm rate}=\frac{1.370091^2\,1.112^2}{.630}\,v_0^2
 \{45+2.65(30v_0^2+121/.630+2.006+50+400000/v_0)\}.
\]
It is the old high estimate with the primitive factor \(1/J\) removed. Sum the two adjoining sections at every seam exactly as in the [physical sleeve reader](r508_physical_material_integral/r607_reflected_sleeves.py). In particular the input for \(n\) is \(3(\sum|\Delta^2 b_i|+|\Delta b_0|+|\Delta b_2|)/d\) on a section of length \(d\). Its endpoint terms were paid before joining. More explicitly, in the factor called rate the four logarithmic derivative terms \(30v_0^2,121/.630,2.006,50+400000/v_0\) bound the derivatives of \(q,W,w^2,r_+r_-\) along either foot, respectively. The 45 term prices the derivative of the numerator \(p\). Both physical transport velocities in the derivative of the third jet are covered by the term \(10t_\theta\). In foot coordinates the coefficient is the same \(p/(qWw^2r_+r_-)\) when the roles of the two boundary tests are interchanged. The absolute Jacobian and transported-primitive estimates used above therefore apply after transposition. Initially take finite trigonometric tests supported off zero and give the primitive zero mean. The same argument holding \(v\) fixed differentiates the test in the pairing of **this very same** \(K\), equivalently taking the adjoint of its original two-foot kernel; the certified rate covers both true foot derivatives. The fixed Hardy projections, angular reversals and terminal phases commute with \(D\). The original physical normalization of the two off-diagonal legs is the one in the [effective matching estimate](2026-12-08-e68bc6c3-R617-effective-matching.md). Thus on nonzero modes
\[
 \|KD\|,\ \|DK\|\le C,\qquad C=6.961\,10^{13}.
\]
The original 1943 paired seams and all 200 archived high rows verify this value. The endpoint operator claims follow from the primitive calculation, which is essential here: a table of high-cutoff norms alone need not give either endpoint claim.

Compress by a common finite frequency projection. In the strip \(0\le\Re z\le1\), the endpoint bounds for the absolute values of matrix elements of \(D^z K D^{1-z}\) follow from unitarity of \(D^{it}\). Three lines and then density on the nonzero-mode space give
\[
 \|D^{1/2}KD^{1/2}\|\le C.                                      \tag{2}
\]
The true diagonal weights commute with these projections and powers. Consequently the \((E,E)\) sleeve price in the normalized form is \(C/A_E\), and either orientation between \(E\) and the last ordinary group costs at most \(Cw_6/B_E\) when the one-sided differentiated estimate is used. The constant angular channel is excluded only at the exterior endpoints in (2); it remains present in all intermediate wave propagation and in both cap solutions.

## The remainder of the first insertion and the directional terms

For \(E,E\) use \(J=H,\ t=3\,10^{-9}\); for the near portion of \(E,O_6\) and its reverse use \(J=H/4,\ t=8\,10^{-9}\). From the complete R617 \(F(J,t)\) remove only the narrow reflected plane sleeve of (2). Each trim ends inside the certified sleeve-free root collar. The directed calculation retains the two root powers \(30.578296,21.937659\), the exact waveform error against the **full** potential, the complete transported regular variation including both boundary values, and the smooth pure third jet at cost .005. Its bounds are
\[
 q_0<.168,\qquad q_1<.275 .
\]
On \(j\le H/64\) opposite \(E\) the [off-cone raw cap-to-cap bound](2026-12-08-e68bc6c3-R607-optical-boundary-off-cone.md) is below \(10^{-8}\) in either orientation. This covers the first six ordinary groups and the low portion of the last one. For \(H/64<j\le H/4\) opposite \(E\), use the entire first-insertion bound \(5.13\,10^{20}\exp[-.000299227H+.000749447(H/4)]<10^{-8}\). The subtracted nonconstant directional head through \(150000000\) has disjoint support on that rectangle, with tails below \(10^{-8}\). This is a bound on the difference there without independently charging a differentiated narrow sleeve. All subsequent ordered and cap terms are still included on that portion.

For arbitrary projections the nonconstant physical directional symbol after subtracting the signed 64-harmonic **template diagonal** costs \(<8.51\) by equation (5) of the [signed comparison](2026-12-09-e68bc6c3-R617-signed-directional-preconditioning-of-the-complete-finite-lists.md). The change to the exact diagonal costs at most .035771462202, so \(8.56\) bounds the residual. The old physical rectangle prices with indices \(45,54,55,56,65,66\), numbered from zero, were obtained by adding \(34.2\) to the full ordered-cap and reflected residual bounds for those very rectangles. Replace this explicit summand by 8.56, decreasing each directed upper bound by 25.64. The original 49 prices were on containing frequency ranges, so the new ordinary subsets are covered. The one common first price 2126 on the sum of the first five spaces is unchanged.

Every frequency of \(E\) has \(\|j\alpha-1/2\|\le65.708/j\), using its construction for the 240 new frequencies and the old criterion for \(E_\infty\). Distinct \(E\)-indices cannot differ by \(0<|k|\le K_*=150000000\), since
\[
 2(65.708)/H < (6\sqrt3 K_*+846.5)^{-1}\le\|k\alpha\|.
\]
Hence the exact directional head after mean subtraction vanishes on \(E,E\); its two true symbol tails cost \(<10^{-8}\).

Every \(E\)-index belongs to the resonant arc \(|1+e^{2\pi i j\alpha}|\le.010\). If an ordinary index in the opposite leg also belongs to this arc, the strictly nonconstant 64-harmonic template has zero matrix element between the two sets. Its mean difference is diagonal and the two sets are disjoint. The true paired density and southern face commutator then cost
\[
 b_r\le(2/3)(.348909128983)+(.010/3)
 [.348909128983+(15.547262+8.161577)/2+15.547262]<.33 .
\]
Here the northern face cancellation occurs only in the paired term, with the unrestricted first-symbol estimate paying the other occurrence. On a nonresonant opposite order \(j>H/64\),
\[
 |\Delta_j|\ge .010 H/64-4.46 ,
\]
since \(|\pi b|<2.23\). Use 8.56 on that leg together with this actual diagonal weight. Orthogonality permits splitting the ordinary test into the two arc projections; adding their upper bounds is conservative.

## All later histories and both complete caps

For a high exterior order \(j\) split each cap output at \(j/2\), including the mean in the lower shell. From the [separated cap-band estimate](2026-12-09-e68bc6c3-R617-separated-physical-cap-bands.md), the translated low-shell cost, both ways, is bounded by \(10^{13}j e^{-.00075j/2}<10^{-80}\) at either \(j=H\) or \(2^{34}\). The harmless prefactor follows from the two explicit tent lifts (\(c_j<10000\) including \(j=0,\ r_0\le1.69,\ M_U<1034,\ m_e<1.73\)). The high-shell complete cap norms follow from ordinary nesting, using the sum of the actual two cap bounds \(<.003866\) at \(2^{40}\), \(<.025\) at \(2^{32}\). Both cap interiors, all angular signs, and the infinite high shell are covered. For the leading cap term on an \(E\)-incident rectangle split the opposite external test at \(H/2\): below use the translated cap rectangle, above use the true \(2^{40}\) square. The leading charge is at most \(1.155(.003866+2\,10^{-80})\), including both physical caps.

For higher ordered wave terms use the original [retained-edge identity](2026-12-08-e68bc6c3-R617-all-ordered-interactions.md) in both directions. With \(k=j/8,\ X=4100,\ Y=17200,\ e=10^{-80}\), bounds for its three edges are
\[
 u_j=X^2/(6k)+Xe,\quad v_j=X/(3k)+e,\quad
 w_j=96087Ye+7Y^2/(2k).
\]
Indeed the complete leakage to \(k\) is below \(e\) for \(j\ge2^{30}\). The deliberately enlarged coefficient 96087 covers 96.086. The price \(R_{ab}=(2/3)1.000003[\min(u_a,u_b)+\min(v_aw_b,v_bw_a)]\) is less than .00001 for \(a=H,\ b=2^{34}\). The central comparison satisfies \(6000+3R<6001\) whenever both edges exceed or equal \(2^{30}\). For a middle leg below the cap split the old full positive-majorant bound \(100^2[6000+3(2/3)1.000003(X^2/2+96.086XY^2/2)]<10^{20}\) pays the complete center and both mean conversions. Every such term contains at least one translated \(10^{-80}\) factor. There are at most eight shell products before the projected temporal and angular signs are summed: two single-cap terms of two shells each and one double-cap term of four shell pairs. Even allowing four independent input and four output components and both orientations gives at most 256 contributions. Using the conservative bound 4096, the total is at most \(4096\,10^{20}10^{-80}<10^{-50}\). The entire Volterra series was summed in the central bound before making this count. On the high middle legs the two single terms cost at most \(2(6001)/2^{33}\), the free double \(1/2^{33}\), and the remaining double \(6001/2^{66}\); here the two complete high cap norms are each below 1. Adding these charges, the leading cap and the bare repeated-wave term gives **less than .006** on both directed mixed rectangles and the exceptional square. This comparison includes all low returns between endpoint insertions.

## The full comparison and exact reconstruction

Put \(\varepsilon=10^{-8}\), and let \(p_{ij}\) denote the ordered ordinary upper prices after the six replacements. The scalar lower comparison for the symmetric real part on the eight spaces is
\[
 \begin{aligned}
 F_{ij}&=\delta_{ij}-w_iw_j[(p_{ij}+p_{ji})/2+
                      2126\,{\bf1}_{i=j<5}],\\
 F_{EE}&=1-(q_0+.006+\varepsilon)w_E^2-C/A_E,\\
 F_{iE}&=F_{Ei}=-\varepsilon w_iw_E\quad(0\le i<6),\\
 F_{6E}&=F_{E6}=-h,\\
 h&=(q_1+.006+.33)w_Ew_6+
       8.56w_E/\sqrt{.010 H/64-4.46}+Cw_6/B_E+5\,10^{-8}.
 \end{aligned}
\]
In particular \(1-F_{EE}<.746838,\ h<.339062\). These are bounds for both arms of the **whole raw physical operator** with the true singular weights in (1), rather than an isolated exceptional square. Here are strictly downward-rounded pivots, with each actual factorization evaluated in rational arithmetic:
 
| Comparison | Consecutive lower pivots |
|---|---|
| \(F-.020\,{\rm diag}(1/d_0,\ldots,1/d_6,1/d_E)\) | .51408180, .80658487, .80381133, .19721668, .08047932, .13894149, .68305295, .04985733 |
| \(F-.001 I\) | .51308226, .80551961, .80271524, .19579387, .07868364, .12134156, .66619451, .07959658 |

After conjugation by \(|\Delta|^{-1/2}\) the signed form and its adjoint are coercive. On the diagonal graph the weak lower floor .020 gives inverse norm \(<50\), and the relative lower floor .001 controls the original diagonal amplitude. The R619 graph transfer applies since all added finite frequencies are below \(2^{48}\) and the old tail remains present. With the unchanged two-arm cost its bound is \(\max(51.091534,50)+2^{-36}(51.091534)50<51.091535\). The conversion to ordinary four derivatives retains the large R619 weight factor.

Take \(S\) to be the *existing* 61970-dimensional Schur operator after solving its original exterior. Partition its retained traces and controls into the 582 added rows \(Z\) and their complement \(Y\). In the enlarged coercive form solve the old exterior equations with zero output there. The remaining restricted form still has its lower bound on \(Z\); hence \(S_{ZZ}\) is invertible. Equivalently its inverse is the \(Z,Z\) block of the enlarged physical exterior inverse. For any original right-hand side, after the original exterior reduction solve
\[
 (S_{YY}-S_{YZ}S_{ZZ}^{-1}S_{ZY})y=f_Y-S_{YZ}S_{ZZ}^{-1}f_Z,\qquad
 z=S_{ZZ}^{-1}(f_Z-S_{ZY}y).
\]
Reconstruct the original exterior and both cap states with these retained inputs. The oriented arms in this identity need not be transposes. The remaining equation keeps the complete unsolved 61388-dimensional Schur operator, including both gauges and the phase border. These estimates are at the fixed R607 field.

The [exact checker](r508_physical_material_integral/r634_sparse_weighted_sleeves.py) accepts the original eight-group, sleeve, and cap-table ZIPs in that order. It checks the actual eight-group JSON and smaller list from [run 48363699877](https://github.com/Rogerhu12/math-research-public/actions/runs/48363699877), the 1943-seam JSON from [run 48103735763](https://github.com/Rogerhu12/math-research-public/actions/runs/48103735763), and both complete cap tables used again in [run 48350336405](https://github.com/Rogerhu12/math-research-public/actions/runs/48350336405). The cap member SHA-256 is e1bd42aa577d9db22ac6a91e43db2d8a497f8c9e609dc254ba3dacf1102b3829. The first two artifact IDs are 16314263268 and 16188410031; the original cap bundle has ID 16305342573. Every individual upper bound and pivot is checked with integer square roots or rational arithmetic. The output text files use ascending decimal integers with one newline per magnitude. The checker verifies disjointness, exact union with the old list, and the following byte digests.

| New list | Count | SHA-256 |
|---|---:|---|
| Newly eliminated | 582 | e6664a9910e7b58105e9f1d483fdf70ce6e176ba98883f990be2fd8422c78a5e |
| Remaining slow magnitudes | 61385 | 58a70c8c1fb9c919c1af4ddc12451c615f10f332db021cff91823e43f5c45f2b |


## Independent complete replay

[Run 48440279300, job 148789825474](https://github.com/Rogerhu12/math-research-public/actions/runs/48440279300/job/148789825474) passed the source fingerprint, all three original ZIP byte hashes, sixteen rational pivots and both complete new lists. The actual partial pull at 2026-12-10T00:30:16.122693+00:00 reached d8ab1e05e21e46ce7474dd3e5acd864109ea49cf. Root and topic README blobs were b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12. The root reviewer read the complete execution log and frozen-input/output manifest.

The last weak and relative pivots were .04985733771178301 and .079596588096719; the mixed and exceptional normalized prices were .33906117867818064 and .7468374699346026. The checker reproduced 342 ordinary and 240 sparse removals, 61,385 retained slow magnitudes and the three unchanged controls. The JSON SHA-256 is `1cc5d9043eef590a766d0fcfce3387156f15d8e853a0ad38a5b23cb45f163961`.

Artifact 16351097741 contains all three input ZIPs, both full lists, the pull receipt and checker manifest. Its ZIP SHA-256 is `014c65216b029c83e6127d1ab312388212b4d21fbace913bdfa70c5c904396f9`; the source Git blob is `7da40d0e526e5af753fa660c758bb1462e251a1c` and SHA-256 is `d64a97a3d20898655e99d005b2c753f0f9de452372e508ea66d8197f52b9e032`. This verifies the complete exterior reduction. Invertibility of the retained 61,388-coordinate equation remains open.
