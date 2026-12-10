# Displacement residuals on the entire retained R607 frequency list

The signed plane comparison of the [causal body reader](2026-12-10-e68bc6c3-R634-causal-opposite-foot-kernels.md) has a rank-at-most-128 displacement on a finite integer-frequency rectangle. This gives an a posteriori test of an explicitly assembled finite preconditioner by a diagonal readout and two sets of generator residuals. The test includes all interactions internal to the chosen lists. It makes no low-rank assumption about the original full physical return.

## The actual signed center

Let the angle cells have faces \(2\pi a/K\), \(K=128\), and let \(c_{\ell a}\) be the real binary center on optical time interval \(I_\ell\). At one fixed material cutoff these data are the stored cumulative center. In the original Fourier convention the opposite-foot matrix, before the two Wronskian factors, is
\[
 B_{mn}=\sum_{\ell,a}c_{\ell a}\,h_\ell(n)
     \int_{2\pi a/K}^{2\pi(a+1)/K}e^{i(n-m)u}\frac{du}{2\pi},
 \qquad h_\ell(n)=\int_{I_\ell}e^{\eta 6ins}\,ds .
\]
The sign \(\eta\) is fixed by the output foot; for a same-foot center take \(h_\ell=|I_\ell|\). For \(n\ne m\) this is \(\xi_r(n)/(n-m)\) with \(r=(n-m)\bmod K\) and
\[
 \xi_r(n)=\frac{e^{2\pi i r/K}-1}{2\pi i}
    \sum_\ell h_\ell(n)\sum_a c_{\ell a}e^{2\pi i r a/K}.
 \tag{1}
\]
At \(m=n\) use the angular mean, including \(n=0\). At different congruent indices the entry is exactly zero. Let \(N=\operatorname{diag}(j)\) on the signed orders. The \(m\)-th row of \([N,B]\) belongs to the row indexed by \(m\bmod K\), with entries \(-\xi_{(n-m)\bmod K}(n)\). Hence this displacement has rank at most \(K\) on every finite pair of frequency lists. Multiplication on either side by a true frequency diagonal preserves the generator rule with that diagonal on its original side. A reflected spatial sign uses its actual signed node on each side. Multiple temporal variables at a common node are one block.

For example, \(\|\xi_\bullet(n)\|_2=K\|\sum_\ell h_\ell(n)(c_\ell(\cdot-1)-c_\ell)\|_{\ell^2_{\rm av}}/(2\pi)\) by the finite Fourier isometry. Thus these row norms can also be enclosed without a sum over target orders. True Jost errors, the change from the angular bins to the actual density, and the other physical terms remain in the independent operator residual.

If \([N,A]=U_AV_A^*\) and \([N,B]=U_BV_B^*\), then \([N,AB]=U_A(V_A^*B)+(AU_B)V_B^*\). A product of finite-step factors accordingly has at most the *sum* of their displacement ranks. A polynomial of degree \(d\) in one factor has a generator in the span of \(U,AU,\ldots,A^{d-1}U\). Finite angular projections commuting with \(N\) preserve these statements. For a finite Schur block \(S=B_{22}-B_{21}B_{11}^{-1}B_{12}\), grouping by complete frequency nodes gives
\[
 [N_2,S]=(U_2-B_{21}B_{11}^{-1}U_1)
                (V_2^*-V_1^*B_{11}^{-1}B_{12}).
 \tag{2}
\]
This is direct block elimination of \([N,B]=UV^*\). A full ordered evolution can have infinite displacement rank. A computation using (2) must first define its actual finite model, retain its entire factor chain or price generator compression, and charge the difference between that model and the full physical evolution.

## A complete finite inverse test

Consider any finite square model \(B\) with \([N,B]=UV^*\), grouping all copies of each integer \(j\) into one possibly matrix-valued node. Write \(U_j,V_j,X_j,Y_j\) for the block rows of the corresponding tall generators. An exact inverse would have \([N,B^{-1}]=-(B^{-1}U)((B^{-1})^*V)^*\). Motivated by this identity, choose approximate solves \(X,Y\), set
\[
 C_{ij}=-X_iY_j^*/(i-j)\quad(i\ne j),
\]
and supply the entire \(C_{ii}\) separately. Then \([N,C]=-XY^*+Z,\ Z=\operatorname{diag}_j(X_jY_j^*)\); approximate solves need not have zero same-node product. Consequently
\[
 [N,BC]=(U-BX)Y^*+U(C^*V-Y)^*+BZ.                         \tag{3}
\]
For \(i\ne j\), division by \(i-j\) in the last term gives \(U_iV_j^*Z_j/(i-j)^2\), since \(B_{ij}=U_iV_j^*/(i-j)\). Treating this incompatibility as zero without measuring it would leave out an actual residual. A convenient diagonal choice when \(B_{ii}\) is invertible is
\[
 C_{ii}=B_{ii}^{-1}\left[I-
         \sum_{k\ne i}\frac{U_i(V_k^*X_k)Y_i^*}{(i-k)^2}\right].
\]
With rounded data, use the measured \(\|I-(BC)_{ii}\|\). One may supply \(C_{ii}\) by any other method. If off-diagonal entries are changed within a cluster of distinct nodes, include their actual additional displacement in (3).

On \(\ell^2(\mathbb Z)\) the operator with entries \(1/(i-j)\) off the diagonal is bounded by \(\pi\): its Fourier multiplier is the periodic sawtooth \(i(\pi-\theta)\), up to the Fourier sign. The absolute square kernel has norm at most \(\sum_{k\ne0}1/k^2=\pi^2/3\). Both statements persist after restriction to arbitrary signed sets and tensoring with a finite-dimensional identity. In particular if \(A_{ij}=P_iQ_j^*/(i-j)\), its rectangle norm is at most \(h_{ab}\max_{i\in a}\|P_i\|\max_{j\in b}\|Q_j\|\), where \(h_{ab}\) bounds that integer Hilbert rectangle. This follows by applying a block-row multiplier, the vector-valued Hilbert operator, and the other block-row multiplier. The estimate has no rank or frequency-count factor.

Put \(u_a=\max_a\|U_i\|\), \(w_a=\max_a\|(U-BX)_i\|\), \(y_a=\max_a\|Y_i\|\), \(r_a=\max_a\|(C^*V-Y)_i\|\), \(z_a=\max_a\|V_i^*Z_i\|\), \(d_a=\max_a\|I-(BC)_{ii}\|\). Equations (2)–(3) yield the complete rectangle estimate
\[
 b_{ab}=\delta_{ab}d_a+h_{ab}(w_a y_b+u_a r_b)+h^{(2)}_{ab}u_a z_b.
 \tag{4}
\]
If the actual finite Schur matrix is \(S\), add separately an upper rectangle matrix for \((S-B)C\) in this same norm. This includes the infinite exterior feedback, both ordered legs, the cap graphs and all boundary transformations. If the resulting nonnegative matrix has operator norm below one, or spectral radius below one with a stated weighted norm, the finite square \(S\) has inverse \(C(SC)^{-1}\). The same Hilbert estimate gives \(\|C\|\le\sup_i\|C_{ii}\|+\pi\sup_i\|X_i\|\sup_j\|Y_j\|\). Neither symmetry nor positivity of \(B\) or \(S\) is required.

The data may be evaluated on all 61,385 original ambient trace magnitudes before the known two-coordinate change. Represent the three controls as exact borders with their own distinct integer nodes, disjoint from the spectral nodes, and include their full rows and columns. Each added scalar border can add two to the displacement rank. When using the physical two-coordinate basis change first, explicitly transform the displacement, or carry the corresponding finite-rank corrections; the two cap vectors cannot be dropped as if they were single Fourier modes. The physical Schrödinger and cap inverses on the genuinely infinite exterior must be paid independently of any formula derived for a finite surrogate. [Actual finite lists](2026-12-10-e68bc6c3-R634-the-frequency-weighted-sleeve-and-the-sparse-physical-exterior.md) · [Two actual physical coordinates](2026-12-10-e68bc6c3-R634-two-physical-coordinates-through-all-exterior-histories.md)

## Integer norms on the retained lists

The reader checks the retained file of artifact 16351097741 against SHA-256 58a70c8c1fb9c919c1af4ddc12451c615f10f332db021cff91823e43f5c45f2b. It uses every positive and negative copy and the single zero frequency. In increasing absolute order the intervals are divided at \(75000,2^{19},2^{28},2^{34},2^{41},2^{48}\); their counts of nonnegative magnitudes are \(51808,3312,5286,706,254,19\). In each sparse diagonal rectangle compute every absolute row using upward-rounded multiples of \(2^{-44}\). In two disjoint magnitude bands the largest exact row sum occurs at the closest edge: \(1/(n-m)+1/(n+m)\) increases with the positive target \(m<n\) and decreases for \(m>n\). The mean source contributes its own \(1/m\) in the latter case. The square root of the product of the row and column maxima and the uniform Hilbert bound give the minimum valid price. For the square denominator use the absolute row and column bound divided by the smallest nonzero spacing or the independent \(\pi^2/3\) bound. No difference of two very large squares is computed.

The diagonal block constants \(h_{aa}\) are below \(3.141601,.327198,.030652,.000009797,.000000027060,.00000000006009\). The five rectangles connecting the lowest band to the successive sparse bands are below \(.636850,.025385,.000021789,.000000193224,.00000000068662\); the reverse rectangles have the same prices. The checker retains all 36 directed upper bounds and all actual spacings. The root independently checked the original input SHA and every listed order. The complete [36-price record](r508_physical_material_integral/R634-all-retained-integer-kernel-prices.json) has SHA-256 `b518b22a92f2880c0cefb79b2783e62b0718e86f291e1d458108aea04f33f6a3`. These constants price the full finite residual (4) once its generators have been computed. They are not a bound on the unknown \(w,r,z,d\). [Integer residual checker](r508_physical_material_integral/r634_cauchy_residual_gates.py)


## The actual reflection-even trace and the square frequency nodes

The signed lists in (4) can price operator rectangles without any assumption about a solution in the odd sector. For a finite inverse certificate use the actual reflection-even threefold space of R530, R615 and R617. At an endpoint let \(E_e\) be the isometric embedding of its independent even degrees of freedom into the signed Fourier representation. In a centered scalar angle it sends the normalized cosine at \(j>0\) to the pair \((e_j+e_{-j})/\sqrt2\), and the constant to the single zero mode. A translated origin supplies its true two phases. Reflection on multiple wave components can simultaneously exchange the temporal or foot components. Its fixed subspace is formed using that actual involution. No interior signed line is projected away when forming the ordered model. The endpoint embeddings may differ. Their property used here is \(N_e^2 E_e=E_e\Lambda\), with \(\Lambda_{jj}=j^2 I\) on the independent endpoint block of each magnitude. Fixed coordinate changes mixing different absolute orders are kept outside this identity through the original transformations and their finite-rank corrections.

For those endpoints write \(B_e=E_{\rm out}^*BE_{\rm in}\). From \(N_{\rm out}B-BN_{\rm in}=UV^*\) one obtains
\[
 [\Lambda,B_e]=E_{\rm out}^*[(N_{\rm out}U)V^*+U(N_{\rm in}V)^*]E_{\rm in}.
\]
Thus the rank is at most \(2r\). Use this generator for (2)–(4), with the frequency differences \(i^2-j^2\); perform the small generator solves for the actual even matrix. No inverse on any added odd sector is needed. In code \(i^2-j^2=(i-j)(i+j)\) must be formed without overflowing fixed-width integer multiplication. Handle the actual mean and all three scalar borders directly by their entire rows and columns, or assign distinct auxiliary displacement nodes and explicitly include every induced finite-rank generator before eliminating them.

For positive indices the matrix \(G_{mn}=\sqrt{mn}/(m+n)\) has the Gram representation \(G_{mn}=\int_0^\infty \sqrt m\, e^{-mt}\sqrt n\,e^{-nt}\,dt\). Its diagonal is \(1/2\). Tensoring the diagonal embedding \(e_m\mapsto e_m\otimes(\sqrt m e^{-m t})\) on the two sides of any rectangle bounds the Schur multiplier by \(1/2\). The entrywise square has bound \(1/4\) using tensor squares. Therefore (4) uses \(h_{ab}/2\) on the row maxima for the two first-order generator products with each side divided by \(\sqrt{j}\). It uses \(h^{(2)}_{ab}/4\) for the second-order term with each side divided by \(j\). The already computed signed-list Hilbert constants bound their positive-frequency subrectangles. These statements require the entire equal-node block in the diagonal check. Each direct mean/control arm and the entire block on those four rows/columns is checked independently along with all other physical residuals in the final comparison. Inclusion of the two previously solved physical directions uses the actual physical basis change or its equivalent larger system before their elimination.
