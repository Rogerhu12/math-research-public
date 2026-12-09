# Two original material adjoints on compact intervals of the negative band

For the actual R607 coefficient field, the weak actions of the two original R608 tests on material element 3035 have purely radial derivative dual norms below \(5.094171\,10^{-9}\) and \(5.510972\,10^{-9}\) for the typed operator. The corresponding bounds after restoring the raw angular coefficient are \(2.246093\,10^{-8}\) and \(2.423600\,10^{-8}\). Element 3080 gives raw bounds \(8.399751\,10^{-9}\) and \(7.359460\,10^{-9}\). The adjoining elements and their conormal jumps enter the two independent nine-element certificates below.

## The tests and the two norms

The original columns are the unscaled columns 1 and 3 (zero-based) of the signed meridian trial bank. Each has its actual 355 cosine modes, both endpoint coordinates and all five original radial bubbles on every element. The radial coordinate is the original material clock. The angular mass is \(m_0=1,\ m_j=1/2\) for \(1\le j\le354\), with physical frequencies \(3j\). Each interval in the table is a half-open range of element indices. The scalar test \(z\) varies over the full continuous radial \(H^1\) space in these angular modes, with zero height at the two *outer nodes* of the indicated interval. In particular the internal nodal values of \(z\) are free. Both compact intervals are strictly inside the negative domain and away from the held pulse. They miss the two polar cuts, the physical moving roots and the internal amplitude mark. This computes the field component of the full adjoint on this space of tests with zero parameter coordinates.

Write \(H\) for the flat material \(H^1\) norm, and \(T=\|\partial_\tau z\|_{L^2}\). The columns headed \(H^*\) bound the action by the displayed number times \(H\). Those headed \(T^*\) give the separate estimate by the displayed number times \(T\). In particular the latter can be used with the radial derivative estimate for the projected whole weak test. Within each table entry the two numbers are in the order \(q_1,q_3\).

| Material elements | Typed \(H^*\) | Typed \(T^*\) | Raw \(H^*\) | Raw \(T^*\) |
|---|---:|---:|---:|---:|
| 3031 through 3039 | \((1.290348,1.378168)10^{-7}\) | \((1.292587,1.380520)10^{-7}\) | \((2.140900,2.294374)10^{-7}\) | \((3.555382,3.817980)10^{-7}\) |
| 3035 | \((5.094171,5.510972)10^{-9}\) | \((5.094171,5.510972)10^{-9}\) | \((2.246093,2.423600)10^{-8}\) | \((2.246093,2.423600)10^{-8}\) |
| 3076 through 3084 | \((1.386713,1.240252)10^{-7}\) | \((1.386763,1.240296)10^{-7}\) | \((2.760519,2.521524)10^{-7}\) | \((5.041616,4.648973)10^{-7}\) |
| 3080 | \((5.095879,4.465334)10^{-9}\) | \((5.096040,4.465479)10^{-9}\) | \((8.399590,7.359315)10^{-9}\) | \((8.399751,7.359460)10^{-9}\) |

## Signed local load with the original interfaces

The native calculation reads the original 24 signed \(709\)-coefficient physical bank pieces, the original nodal trace and all eight pieces containing the interior coefficients. It forms the material seven-shape load for each of the two columns. On the common radial refinement it uses the complete native time cubic, the physical angular synthesis on 2048 points, and the original 12-point Legendre moment and primitive integration. The products of a native angular coefficient and a test have degree at most \(708+354=1062\). Frequencies aliasing into the retained 355 moments start beyond that degree. The original cell reader supplies the numerical and coefficient-model radii separately. It also returns the derivative-complement energy on the *whole* radial element.

For a given mode, assemble the force \(F_l\) at each interior node by adding the signed endpoint moments from its two incident elements. Put \(A_i=\sum_{l>i}F_l\), with the sum over interior nodes, and take its width-weighted mean \(\overline A\). Write \(f_{ik}\) for the five integrated bubble moments, \(k=2,\ldots,6\). The continuous derivative primitive has a remainder \(z_{ij}^{\perp}\) orthogonal to the radial polynomials through degree five. In the convention of angular weak moments, the square of the pure radial dual before numerical and physical interval widening is
\[
 \sum_j {1\over m_j}\left[
 \sum_i h_i |A_{ij}-\overline A_j|^2+
 \sum_{i,k}{h_i(2k-1)\over4}|f_{ikj}|^2+
 \sum_i\int_i |z^{\perp}_{ij}|^2\,d\tau\right].
\]
Subtracting a common rounded vector in place of the exact minimizer still gives an upper bound. The source adds the endpoint moment radii at every affected interface and pays for the floating summation before the angular norm. The nominal nodal-and-bubble squares on the first nine elements are below \(4.928\,10^{-27}\) and \(8.821\,10^{-28}\). Their continuous-complement squares are below \(9.302\,10^{-20}\) and \(9.248\,10^{-20}\). On the second nine elements these pairs are bounded by \((1.141\,10^{-27},6.498\,10^{-28})\) and \((7.393\,10^{-22},5.717\,10^{-22})\). Including the native model and arithmetic, the corresponding two patch prices for \(H^*\) are below \((4.356280,4.403769)10^{-10}\) and \((4.115416,3.673841)10^{-11}\).

For the typed material correction use the actual four local coefficient differences \((d,s,g,v)\) in the two fluxes and value term. With the computed per-element norms \(u_t,u_a,u_v\) of the original test, the respective slot bounds are \(du_t+su_a,\ su_t+gu_a,\ vu_v\). Sum their squares with their actual element support. For a patch of length \(L\), the angular and value slots have pure radial conversion factors \(1062L/\pi\) and \(L/\pi\). These follow from the exact physical angular band and the two zero outer traces. The true-operator comparison on the two nine-element patches costs at most \((1.285990,1.373763)10^{-7}\) and \((1.386300,1.239883)10^{-7}\) in the \(H^*\) calculation. The compact adjoint consumer records the ordinary and purely radial estimates on each of the four supports. [Compact load source](r508_physical_material_integral/r633_compact_material_adjoint_sources.py)

## Price the raw angular coefficient on the real clock

Here \(\chi=1\). The raw angular flux difference has absolute coefficient \(|F_A|J/|C|\) with \(-C>.242\). The source already stores the square of the resulting angular slot in each element with its coarse \(F_i\) bound and all geometric factors. For each of the 12877 real clock leaves the stored number is a bound on \(|F_A-F_b|\). Add the real reference bound \(1.885\,10^{-9}\) and intersect with \(F_i\). The code verifies exact coverage of each of the 18 elements at the original binary endpoints.

Let \(x\) map the element onto \([0,1]\) and \(b(x)=\min(1,(|F_A-F_b|_{\mathrm{leaf}}+1.885\,10^{-9})/F_i)\). For \(0\le k,l\le6\) form the two exact rational matrices
\[
 H_{kl}={1\over k+l+1},\qquad M_{kl}=\int_0^1 b(x)^2x^{k+l}\,dx .
\]
The integral is a finite signed-endpoint evaluation on the original Gauss clock. The code certifies \(\lambda H-M\succ0\) by exact rational elimination or uses the elementary pointwise bound \(\lambda=1\). Its floating eigensolve only proposes a rational trial. Every radial component of \(\partial_\theta q\) belongs to \(P_6\), so the bound applies simultaneously to every actual angular mode and preserves the physical masses. The original \(J/|C|\) price is a constant majorant on the whole element. Thus its previous squared slot may be multiplied by \(\lambda\), with arithmetic widening on export. The \(H^*\) price uses the smaller of the new angular-slot norm and its radial conversion. The \(T^*\) price uses the radial conversion. At 3035 and 3080 the certified squared ratios are at most \(5.357501\,10^{-8}\) and \(5.895901\,10^{-8}\).

The potential in the native load retains its sign. In the full weak-test identity there is also the explicit term \(\varepsilon\int Vq\,C_a\psi\). The original bounds for its action on \(H\) at the two individual elements are respectively \((7.634767,9.940184)10^{-9}\) and \((1.030682\,10^{-8},9.177425\,10^{-9})\). If \(a>0\) requires negating the native principal matrix then \(\varepsilon=-1\). The projected return, the separate coefficient terms, the other equation term with its broken test, and the cutoff transitions still enter the complete Darboux formula. [Whole weak test and its radial dual](2026-12-09-e68bc6c3-R633-the-whole-weak-test-and-its-local-radial-dual.md)

## Weighted angular projection on these two patches

On the first patch the stored real bounds are \(a_-\ge .28373648626917,\ a_+\le .66680082898127\), and on the second \(a_-\ge .26782152530759,\ a_+\le .61488992993815\). They give the respective relative half-ranges \(\delta<.402998,.393185\), above the sufficient threshold \(1/4.86\). There is still a finite bound using both norms. Put \(a=a_0(1+e)\) with \(a_0=(a_++a_-)/2\), let \(\Pi\) be the physical 354-mode projection, \(Q=I-\Pi\), and write \(C_a=(\Pi a|_E)^{-1}\Pi a\). On \(E\), \(\|\Pi e\|_{2\to2}\le\delta<1\). Consequently
\[
 (I-C_a)r=Qr-\sum_{k\ge0}(-\Pi e)^k\,\Pi(e Qr).
\]
For term \(n=k+1\), use the smaller of \((4.86\delta)^n\|Qr\|_\infty\) and \(\sqrt{709}\delta^n\|Qr\|_\infty\). The second bound uses the full angular band, its point-evaluation norm and \(L^2\) contraction. The envelope formed with the supremum bound through \(n=2\) gives
\[
 \|(I-C_a)r\|_\infty
 \le\left[1+4.86\delta+(4.86\delta)^2+
          {\sqrt{709}\delta^3\over1-\delta}\right]\|Qr\|_\infty .
\]
It yields constants \(9.713716\) and \(9.229551\) on the two patches. For an unknown coefficient error measured solely in supremum norm the additional \(Q\) costs at most \(5.86\). The projected return still needs the actual price for \(r=R_A(q)/a\).

## Reproduction

The original load was produced at commit `5609c45d360c6bea2bda9e590a55e214527b84fe`. Run `48379272680`, job `148572491433`, actually pulled `7208c410bf2d7fd0b6d8fc4fbde84c3ad2607454` at 18:53:32.599368558 UTC on 9 December 2026. The root and topic rule blobs were `b9484a599d60e395cafa7258690df32bca330fc2` and `7e2b93d66ee7dc61b0962cd6f2545dceb01daf12`. Artifact `16321243683` has ZIP SHA-256 `fd804195224a6650d381ec030400e6379f19f1fad8b36cf2f62d2bb62d3593fc`. The mesh SHA-256 is `83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff`. The signed nodal trace SHA-256 is `7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad`. The accompanying checked JSON gives all eight signed five-bubble members and all 24 native bank members.

The clock-weighted calculation reads the following three artifacts in order. The source checks the members before computing the signed-moment and scalar results.

| Artifact | Required member | SHA-256 |
|---|---|---|
| 16225684784 | `full-material-coefficient-budgets.json.gz` | `fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec` |
| 16170227061 | `negative-gauss-time-budgets.npz` | `2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a` |
| 16321243683 | `signed-original-adjoint-local-rows.npz` | `432ea424618de3ee72054905900f3773cafea7935b8b9640220d4f9864315451` |
| 16321243683 | `local-adjoint-source-prices.json` | `e0b1da138df1bc3baef7f0e5ec09d9e78733a6a877cb2f83c18a5acc82e94791` |

Run `python r633_clock_weighted_adjoint_sources.py geometry.zip negative.zip signed.zip`. The four JSON rows include every per-element squared ratio, each true coefficient half-range and both raw and typed-to-raw action prices. The complete weak source, including the other polar, parameter, gauge and phase equations, retains its previous global estimate. [Clock-weighted consumer](r508_physical_material_integral/r633_clock_weighted_adjoint_sources.py)
