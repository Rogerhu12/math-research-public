# Causal two-foot Fourier kernels for the R607 matching evolution

At a true material cut, a first insertion between the two different characteristic feet is a Fourier matrix on two circles. For a potential error \(F\) in \(L^2(ds\,dx/(2\pi))\), its plane matrix has Hilbert–Schmidt norm at most \(\sqrt{\pi/3}\|F\|_2\), before the two Wronskian factors. The same estimate holds at **every material cutoff**. The true frequency-dependent Jost factors admit the explicit interval multiplier price (3) below. Thus a single two-variable enclosure tests arbitrary input and output combinations, including disjoint long frequency lists. This construction does not require the potential to be analytic in the angular variable at fixed optical time.

The registered 61,386-dimensional finite Schur problem retains 61,383 trace coordinates and three physical controls. The formulas here give causal blocks for its wave component. They preserve the direction of multiplication, the two independent temporal channels at the mean, the endcap graphs and the separate exterior inverse. An evaluation of the interior first insertion alone gives no inverse bound for that finite Schur operator.

## The joint coordinates and their Fourier matrix

Use the original period \(2\pi\) in \(x\) and material orientation from south to north. The two normalized labels satisfy
\[
 u=x+3s,\qquad v=x-3s,\qquad
 0<s<S=(1114-3\sqrt3)\pi/(3\cdot1693),\quad 0<6S<2\pi .
\]
The physical area identity is \(ds\,dx=z Qr_+r_-\,d\tau\,dX\), where \(X=3\theta\); at fixed flat \(x\), \(s_\tau=\ell=2zr_+r_-/(r_++r_-)>0\). Denote by \(\chi_t\) the indicator that the original material coordinate at this point is at most \(t\). On the product of the two labeled circles take the unique representative \(d=u-v\bmod 2\pi\) in \([0,2\pi)\). On \(d<6S\) set \(s=d/6,\ x=u-d/2\bmod 2\pi\). Restrict to either ordered pair of feet, and put
\[
 K_t(u,v)=\frac{\pi}{3}\,{\bf1}_{d<6S}\chi_t\,F(s,x).
 \tag{1}
\]
On the positive-length strip the exact Jacobian is 6. Consequently the matrix coefficient of (1) with normalized product measure \(du\,dv/(2\pi)^2\) and phase \(e^{-imu+inv}\) is precisely the original integral against \(ds\,dx/(2\pi)\). Its complete plane Hilbert–Schmidt norm satisfies
\[
 \sum_{m,n\in\mathbb Z}|(K_t)_{mn}|^2
   =\frac{\pi}{3}\int\chi_t |F|^2\,ds\,dx/(2\pi).
 \tag{2}
\]
Arbitrary angular projections can only decrease this sum. The reverse foot uses \(v\) as its output angle, now with \(u=v+6s\). Each formula is a genuine integral transform between different feet. Multipliers associated with the two identical feet remain the original one-label signed ray primitives. [Physical area and material observation](2026-12-09-e68bc6c3-R617-the-turning-cores-and-the-two-state-wave-primitive.md) · [Original equal-foot dictionary](2026-12-09-e68bc6c3-R617-equal-foot-jost-dictionary.md)

On an interior optical interval \(I=[a,b]\), let \(B_L\) bound \(\sup_{|j|\ge L}|a_j(a)|+\int_I\sup_{|j|\ge L}|a'_j|\), and let \(E_L\) bound the same expression with the initial term \(|a_j(a)-1|\). Keep the appropriate temporal carrier for each signed spatial group. The incidence of the zero angular order can be assigned once per temporal channel, with its original nonzero Wronskian. Specifically, at zero the two true amplitudes are the conjugate Euler expectations with beta law \(\mathrm{Beta}(1/6,5/6)\), both carriers equal one, and \(W_0=1/S>.63\). The reader's zero/zero entry is one unnormalized kernel pairing with the true-amplitude error around its plane center. Restoring the Frobenius port still uses both original temporal columns and the original Wronskian. [Actual two-column mean](2026-12-09-e68bc6c3-R624-all-nonzero-northern-relative-increment.md) A true Jost factor is its left-end frequency diagonal plus the integral of the derivative diagonal multiplied by \({\bf1}_{s\ge y}\). In a pairing, expanding both factors puts each diagonal on its own side of (1). The product of the two cutoffs and \(\chi_t\) only restricts the integration region in (2). The triangle inequality for Hilbert–Schmidt operators therefore gives, for a named plane center \(C\),
\[
 \|{\cal I}_t(F)-{\cal I}^{\rm plane}(C)\|_{\rm HS}
 \le \sqrt{\pi/3}\big\{
 B_M B_N\|\chi_t F-C\|_2
 +\min(E_M B_N+E_N,E_N B_M+E_M)\|C\|_2
 \big\}.
 \tag{3}
\]
Here \(F\) is the original coefficient, \(C\) approximates its already cut value on this interval and norms use \(ds\,dx/(2\pi)\). First compare the two true-amplitude forms, then telescope the two amplitudes on the center. The same argument prices an arbitrary signed center with known Jost amplitudes without the second charge. On interior dyads the uniform Euler bounds \(|a_j|\le1+(5/36)/(1+\kappa)\), \(|a_j-1|\le.157/[(1+\kappa)\sin\Omega s]\) and \(|a'_j|\le.34\Omega/[(1+\kappa)\sin^2\Omega s]\), \(\kappa=3|j|/\Omega\), suffice. Near a root use also \(|a'_j|\le (\Omega/6)\sup|a_j|/\sin\Omega s\), which has bounded integral on each inward dyad. [True Euler amplitudes on material slices](2026-12-09-e68bc6c3-R617-temporal-reflection-on-material-slices.md)

The root power \(C_i(u_i)s^{-2/3}\) requires a separate coefficient. For an entire optical collar its plane kernel is multiplication by \(C_i\) on the appropriate side of the one-variable convolution with \(d^{-2/3}{\bf1}_{d<6s_0}\), including the scale in (1). A material prefix through this collar must keep its actual indicator. At the north, after removing the true leading term in its actual translated incident label, the bare residual satisfies \(|F_{\rm bare}|<.962s^{-1/3}+5650.007\); the label-pole and sine term adds at most \(6540.1\). Here \(s\) in these bounds is inward distance from the northern root. By (2) the contribution of a dyad of scale \(h\) to the residual Hilbert–Schmidt estimate is \(O(h^{1/6}+h^{1/2})\), summable even with the two Jost factors in (3). This is an operator-class statement and does not assert a new small norm for the entire northern correction. The pilot below stays inside the original central body. [Complete northern bare remainder](2026-12-09-e68bc6c3-R624-complete-physical-northern-first-insertion.md) · [Label-pole and sine bounds](2026-12-09-e68bc6c3-R624-true-northern-label-and-sine-charge.md)

## A readout for every intermediate time

The reader uses the 18,545 closed material slabs by 256 actual angular sectors in run 48202072911 and the correlated regular density in run 48212975793. The input helper checks all sixteen sector hashes against the fixed joined receipt and the correlated member against SHA-256 86a8c9ac77b53188241f4352894b5ff45b8eb77baab462220e4c2877e7374fff. On \(1/16\le s\le5/8\) the rays are strictly inside the measured material band \([4.67218,6.23017]\): both excluded pieces are shorter than .001 and throughout them the inward action is below \((2/3)1.216867\sqrt{30}(.001)^{3/2}<.001\). This leaves more than .06 of optical separation on either side of the selected interval. Positive \(\ell\) and the degree-one angular change ensure full coverage. The code independently requires a hit on every closed optical rectangle.

Use 128 equal bins in the receiving label, 144 equal bins of optical length \(1/256\), and eight consecutive groups in the original material order. For each true cell intersect its \(u_\pm\) and \(s=(u_+-u_-)/6\) enclosure with these rectangles; the material density divided by the outward interval for \(\ell\) encloses \(U_{\rm reg}\). At a group endpoint the allowed values on the rectangle comprise the hull over all contributing earlier cells and zero whenever a later cell can contribute. The binary midpoint gives the named signed plane center, with a radius enclosing all physical values. Between two such cuts a cell in the current group can be included or excluded. The reader also takes the hull with zero on that group and compares with the full segment between the two center values. Thus each bridge radius works for every intermediate material time, including interpolation in material time with no optical synchronization assumption.

For this specific rectangle center, at output foot \(u\), each spectral entry is the finite sum of \(C_{ij}\) times the integrals of \(e^{i(n-m)u}\) and \(e^{-6ins}\) on the corresponding bins, with angular measure \(du/(2\pi)\). At foot \(v\) change the latter sign. The artifact stores each center and all radii so arbitrary such entries can be recovered. The reader reports six signed entries in both directions and interval errors for their entire Jost readout. It also reports the four collective plane-center and Jost-defect prices using the split \(|j|<75000,\ |j|\ge75000\), leaving the second band unbounded. To see its extra center bound for high input, sum the squared entries over *all* output rows at fixed \(n\), then use Plancherel in \(u\). Integration by parts in \(s\) costs the sum of the \(L^2_u\) norms of the jumps of the center, including both ends, divided by \(6|n|\). For high output against lower input one may instead integrate each angular step function by parts at difference \(m-n\); the angular total variation divided by \(2\pi|m-n|\) is multiplied by the cell-length bound \(\min(\Delta s,1/(3|n|))\). At \(n=0\) take \(\Delta s\). Both resulting series include the entire high tail.

## Use in an ordered evolution

Write the compressed generator on any one high Galerkin mask \(|j|\ge L>0\) on every original material leaf as \(G=\mathfrak J W^{-1/2}M W^{-1/2}\), with the fixed diagonal unitary \(\mathfrak J\), \(D=|j|\) and \(W\ge6D\). Products can contain every temporal sign and every retained angular mode. If \(\int\|M\|\le B\), both \(\int\|D^{1/2}GD^{-1/2}\|\) and \(\int\|D^{-1/2}GD^{1/2}\|\) are at most \(c=B/(6L)\). For \(L\ge355\) the complete four-group height bound and the original mass, including all pure sleeves, give \(B<4(1.260)^2(2761.377)<17536\). [Full physical mass](2026-12-08-e68bc6c3-R617-real-potential-mass.md) · [True material-time leaf Hamiltonian](2026-12-09-e68bc6c3-R617-material-slice-jost-shear.md)

For a computed generator \(\widehat G\) on that *same* space let \(\widehat c\) bound both corresponding similarity integrals. With normalized evolutions \(V,\widehat V\), set
\[
 A(t)=\int_0^t(G-\widehat G),\qquad d(t)=\|D^{1/2}A(t)D^{1/2}\|.
\]
For the same time orientation, Duhamel and integration by parts give
\[
 V(T)-\widehat V(T)=A(T)\widehat V(T)+
 \int_0^T V(T,t)\,[G(t)A(t)-A(t)\widehat G(t)]\,\widehat V(t,0)\,dt .
\]
Using the two different similarities at the two ends gives
\[
 \|D^{1/2}(V(T)-\widehat V(T))D^{1/2}\|
 \le e^{c+\widehat c}\big[d(T)+(c+\widehat c)\sup_t d(t)\big].
 \tag{4}
\]
For the companion four-block readout retaining the mean, the endpoint weight is instead $\bar D_j=\max(1,|j|)$. Thus $\|\bar D^{1/2}W^{-1/2}\|\le1/\sqrt{.63}$ on its low group by the unchanged $W_0=1/S>.63$, and is at most $1/\sqrt6$ on each strictly positive-order group. The two mean components are retained. The high-only exponent $17536/(6L)$ is not used at zero. The companion reader combines both equal-foot primitives and both opposite-foot kernels into the same four-by-four positive majorant, at all eight endpoints and throughout each bridge.

Time-dependent frequency evaluations in (3) have already been paid; no commutation of a diagonal frequency multiplier through a variable coordinate is required. One may prove (4) first with bounded spectral cutoffs and then take the strong limit against finite vectors. If approximating the complete exact block-ordered series directly, split time into \(p\) cells each of mass at most \(B/p\), and retain local ordered products through degree \(d\). Every omitted word contains at least \(d+1\) letters in some common cell. The full two-end \(D^{1/2}\) cost is bounded by \(L e^c p(c/p)^{d+1}/(d+1)!\), by summing the exponential series in the other cells and using the usual exponential tail in that cell. Masses need only have the stipulated bound; a fixed uniform mesh is not assumed.

The data above measure the central regular opposite-foot part of \(A(t)\), without its endpoint Wronskian factors. A full application of (4) must also include both equal-foot primitives, the complementary material bands and pure sleeves, all physical ports, and the error in evaluating the surrogate evolution. The omitted modes below \(L\) can return through the physical wave; they retain their separate two-sided response and remainder. In particular this collection of kernel estimates does not contract the effective 61,386-dimensional Schur matrix by itself. [Two physical coordinates through the entire exterior](2026-12-10-e68bc6c3-R634-two-physical-coordinates-through-all-exterior-histories.md) · [Causal opposite-foot reader](r508_physical_material_integral/r634_causal_opposite_body.py)

## Actual central body and the full four-block readout

Run 48451325714, job 148827994089, pulled 2201a1a9875df03e44704e90457964e8ba354570 at 2026-12-10 01:48:01.873489854 UTC. Its artifact list omitted the existing piece 09, so the input identity check stopped before measurement. The corrected list includes original artifact 16235419217. Run 48452192207, job 148830963657, pulled c273487e8fa08894e3ae02bb61ce4808f7378feb at 01:54:33.777578492 UTC. At both pulls the unchanged root and topic rule blobs were b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12. The successful run checked all sixteen original signed tapes and the separate correlated density before evaluating the two feet, all eight material cutoffs, and all four current blocks. [Successful computation](https://github.com/Rogerhu12/math-research-public/actions/runs/48452192207)

The outward costs below are for the central regular first insertion in the stated temporal height coordinates. At the two comparisons the full four-block terminal and intermediate bounds, respectively, are \(2114545214,\ 2414940359\) including the mean and \(40560375,\ 47637376\) from order 355. These prices do not meet the inverse test. On both feet the largest stored terminal pointwise radius exceeds \(3.3916\,10^9\) on \(159/256\le s\le160/256\), with a midpoint of absolute magnitude above \(6.4069\,10^8\); at \(16/256\le s\le17/256\) the radius reaches \(3.4576\,10^8\). A large radius on a closed optical box does not establish a large signed physical matrix element. The preserved centers and separate radii allow closed material-clock and two-sided row-integral refinements without reconstructing the field.

Artifact 16358030579 has ZIP SHA-256 e13abe1292459b1b3c0bea8116ecdb3d118c6e148585e71d74c0bcda06e7c837. The complete center/radius NPZ is 6d6023c17d2fa2aa06bf755f9353c31927fba05e92bd6ceaa770715f8b8db042, the signed opposite-foot report d2d3add082e6986f4a06393b4f9ec754511bde9ff7735e0f353f307a6d0fd603, the four-block report 864afe1e2294469560abdb170fe6510eb96fbdb736bd478b2251234b59832296, and the successful pull receipt b0bb8c06571b2c6c547e9b2fb7c8ae07cef052e83e327cb33918def5e8fa8c5e.
