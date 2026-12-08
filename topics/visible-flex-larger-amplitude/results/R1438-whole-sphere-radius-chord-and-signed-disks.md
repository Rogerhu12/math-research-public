# R1438 — A whole-sphere squared-radius chord, actual signed disk inputs, and a five-point endpoint test

Let two sufficiently smooth oriented embeddings F0,F1 of the sphere induce the same material metric g. Choose arbitrary, independently placed centers o0,o1. Set wi=|Fi−oi|²/2 and hi=(Fi−oi)·Ni>0 with outward normals. Write Si=dNi in the material tangent frame. For both ends Bi=g−Hess wi=hi IIi, det_g Si=K, hi²=2wi−|dwi|². For a real constant c consider the scalar chord
$$
u=w_1-w_0,\qquad w_t=w_0+t u-\tfrac12 c t(1-t).
$$
The scalar Gauss equation of R1412 is E(w)=det_g(g−Hess w)−K(2w−|dw|²)=0. Polarization of its two quadratics gives precisely
$$
\mathcal E(w_t)=t(1-t)\big[cK-\det_g\nabla^2u-K|\nabla u|^2\big].
$$
This statement includes every point with K=0. A more general additive temporal constant satisfying both endpoint constraints is forced to be this quadratic by evaluating E at one K≠0 point. On the sphere such a point exists.

If this one spatial equation holds, and the explicit
$$
h_t^2=(1-t)h_0^2+t h_1^2+t(1-t)(|\nabla u|^2-c)
$$
is positive everywhere, then H=2w_t is positive. Put ρ=√H and γ=(g−dρ²)/ρ². The R1412 curvature identity gives Kγ=1. The complete, simply connected γ-sphere develops isometrically onto the round unit sphere; the developing map Ω is unique after specifying one oriented frame. The map ρΩ is then a star-shaped embedded sphere with first form g at every t. Smooth dependence follows by developing with one continuously normalized initial frame and smooth coefficients. The two endpoints develop to their prescribed material maps up to independent rigid motions. For this sufficiency assertion one may assume the data and metric smooth, with no passage to a borderline regularity implicit. The necessary algebra and the five-point test below use only regular local classical patches.

The actual positive-support reconstruction has shape operator
$$
S_t=((1-t)h_0 S_0+t h_1 S_1)/h_t.
$$
For K≠0,
$$
h_t^2-[(1-t)h_0+t h_1]^2=-t(1-t)h_0h_1\det_g(S_1-S_0)/K.
$$
This follows by expanding det(h1 S1−h0 S0). In particular the sign is nonnegative on positive-curvature components on which the endpoint shapes have the same sign. If it is nonnegative everywhere (using the first formula for h_t on parabolic regions), the supports are no smaller than their linear interpolants, and the curvature operator norm is bounded by the larger endpoint bound. Together with the R1182 ordinary support test these are sufficient full-time tube conditions. The enclosed volume is ∫h_t dA_g/3 by the divergence theorem. Strict increase of this integral over equal endpoint volumes gives positive unmarked image displacement. The initial diameter and material witness are those of the original endpoint embeddings. Without these additional hypotheses the exact chord alone asserts none of the numerical thickness or amplitude targets.

Two inexpensive intrinsic tests follow. Bochner integration on a smooth closed surface gives ∫det Hess u=½∫K|du|². Thus c=3∫K|du|²/(8π). For g_t=g+t du⊗du, positive whenever 1+t|du|²>0, the graph curvature identity is K_t=[K(1+t|du|²)+t det Hess u]/(1+t|du|²)². Under the chord equation it gives (1+tc)∫K(1+t|du|²)^(−3/2)dA_g=4π. A negative c is impossible by t=−1/c. If c>0 then max|du|²≥c. Expansion at zero gives all moments ∫K|du|^(2j) dA_g=4π c^j (2j)!!/(2j+1)!!. Equivalently the finite signed pushforward of K dA_g by |du|² equals the distribution of c(1−z²) with spherical area measure on −1≤z≤1. This follows from compact support and polynomial approximation.

## Two genuine flexible disks with one chord coefficient

These are actual Euclidean patches, obtained by centering each of the exact families R1421 and R1430. Set e=det E=±1, E=diag(a,b), ab=e, a>0, σ=a+b>0 and λ=(a−b)/σ. Write d=x²+y², T=E(x,y), h=(x,y)·T, k=1−ed, W=k−|T|²=1−σh. On W>0 the common original forms are 4k²(dx²+dy²) with K=e/k⁴. The horizontal and vertical coordinates are H=2(1−ed/3)(x,y)−4hT/3 and Z=4(W^(3/2)−1)/(3σ). The two endpoint ranges have |λ|<1 for e=1 and λ>1 for e=−1.

First put the vertical center at oz=−4/(3σ). Its squared distance divided by two simplifies to

$
 2(1-ed/3)^2 d-4d/3+2(1-λ^2)/(9e)-(4/3)λ(x^2-y^2).
$

Indeed |T|²=σh−ed, h/σ=[d+λ(x²−y²)]/2 and σ²(1−λ²)=4e. Expanding |H|²/2 plus 8W³/(9σ²) cancels both the h² and h³ terms. Now also take ox=P(1−λ), oy=Q(1+λ), with P,Q real constants. Because a²=e(1+λ)/(1−λ) and b²=e(1−λ)/(1+λ), both ox Hx and oy Hy are affine in λ. The only further quadratic coefficient comes from (ox²+oy²)/2. Thus the actual placed disks F−o(λ), all measured from the same Euclidean origin 0, have a common scalar quadratic law with

$
 c_λ=P^2+Q^2-4/(9e).
$

For e=+1 take (P,Q)=(2√2/3,0); for e=−1 take (P,Q)=(0,0). Let τ∈[0,1], λplus=−1/4+τ/2, λminus=2−1/4+τ/2. Both have c_λ=4/9 and exactly c_τ=1/9 in the finite endpoint chord. The center translations here are part of the two actual local placement laws. No single closed extension of them has been supplied.

Both caps can be fixed on the complete disk x²+y²≤10^(−4), uniformly through the whole time interval. There ||E||<2, 0.9<σ<2.1, k≥.9999, W>.9995, |T|≤.02. The upward unit normal equals (2√W T/k,1−2|T|²/k); positivity of W and k and differentiation of H,Z verify it directly. Its vertical component exceeds .9991 and its horizontal norm is below .041. The placed vertical coordinate exceeds .63 and the horizontal norm is smaller than 1.21, since |P|(1−λplus)≤5√2/6 and the unshifted horizontal norm is below .021. Therefore their support relative to 0 exceeds .57, on the full disk at every time. The horizontal differential 2kI−4TTᵀ is positive definite there; along any chord its positive quadratic form proves injectivity of the horizontal projection. The embeddings and time dependence are smooth.

There is an explicit geometric identity for the necessary bridge charge. Put

$
 A=2x+(2e/3)(x^3-3xy^2),\quad B=2y+(2e/3)(y^3-3x^2y),\quad D=2(x^2-y^2).
$

Then dA²+dB²−e dD²=4(1−ed)²(dx²+dy²), by multiplication of the Cartesian derivatives. Up to a spatial constant the coefficient of λ in the squared radius is P A−Q B−2D/3. This is a linear height on a Riemannian Enneper patch if e=−1 and on a spacelike Lorentzian patch if e=+1. The constant ambient dual vector to this height has squared norm c_λ. Orthogonal projection onto the tangent planes consequently gives |∇u_λ|²−c_λ=e times the square of its normal component. At the center of the positive disk |∇u_λ|²=P²+Q²>c_λ, while on the entire supplied negative disk |∇u_λ|²≤c_λ. The affine normalization to τ multiplies both sides by 1/4. The exact global moment law proved above requires zero signed K-area on {|∇u_τ|²>c_τ}. The positive donor contributes strictly positive mass to that set; the supplied negative donor contributes none. Any smooth full common-g scalar chord retaining both must therefore include negative curvature with |∇u_τ|²>c_τ outside the displayed disks. This is a design requirement on the connecting surface, not evidence that this connection exists.

The independent cold reader evaluates 32 radial subdivisions, 64 material angles and 9 times including both ends. For e=±1 the largest Gram error was at most 1.78e−15, the directly measured squared-radius chord error at most 1.23e−15, and the minima of the sampled actual supports were .6272834 and .9571080. The uniform lower bound in the preceding proof holds without these samples.

## All-center obstruction for the two actual polarized north caps

Use the north patches of the two-fold endpoint words in notes/2026-12-08-twofold-polarized-complete-returns.md. The first has (C,b)=(.11796778448374959,.1411991228864682), the second (.4880175040558143,.15645582866843583). Either word could have an arbitrary exterior for this test. Write F+ and F− for the two local polarized endpoint maps, u0=(|F+|²−|F−|²)/2 in one physical frame. For the bilinear form
$$
B(f,v)=\operatorname{cof}_g(\nabla^2 f):\nabla^2 v+2K\langle df,dv\rangle_g,\qquad Q(f)=B(f,f)/2,
$$
all ambient linear heights f=v·F± satisfy Q(f)=K|v|². Arbitrary centers replace u0 by u0+o−·F−−o+·F+ plus a spatial constant. The pure squares of each center therefore only change the coefficient of K. The two material mirror symmetries at q=0 and q=π/2 transform both embeddings by the same two coordinate reflections. Averaging the candidate equation Q(u)−cK=0 over those isometries removes every single horizontal coordinate and every off-diagonal mixed product. The six remaining coefficient functions are B(u0,z−), B(u0,z+), B(x−,x+), B(y−,y+), B(z−,z+), K. Quarter-turning the north material angle applies the same ambient quarter turn and interchanges the two endpoints. Thus u0 changes sign while the mixed x and y products interchange. Averaging once more shows the fifth function in the list
$$
\left[\frac{B(u_0,z_-)-B(u_0,z_+)}2,\ \frac{B(x_-,x_+)+B(y_-,y_+)}2,\ B(z_-,z_+),\ K,\ Q(u_0)\right]
$$
must belong to the real linear span of the first four on the cap. This relaxation allows the four coefficients to vary independently, which includes every actual choice of the two centers and c. No global material symmetry of the unknown exterior is used. The local north patch contains every reflected or rotated evaluation point.

The checker uses tan(θ/2)=i/20 in the meridian angle of the rotational mother and tan(q/2)=j/20 in material azimuth. The five (i,j) are (25,8),(16,0),(25,0),(2,0),(22,0) for the first word, and (25,8),(18,0),(25,0),(2,0),(15,8) for the second. All are smooth interior cap points: tan(.9)>1.25 follows already from sin(.9)≥.9−.9³/6 and cos(.9)≤1−.9²/2+.9⁴/24, so θ<1.8 below each positive north cap boundary. j/20≤.4<√2−1 gives q<π/4.

For reproducibility let U,W be the proper radial and angular coordinate derivatives, D=|U×W|², J=(U×W)·(Fss,Fsq,Fqq) componentwise. A linear height v·F has Hessian (v·(U×W))J/D. The Hessian of |F|²/2 is g+(F·(U×W))J/D, whose g term cancels in u0. Contract both with the common inverse first form; interpret cof:Hess in the g frame. This computes the five columns using only rational arithmetic and the positive square root in the explicitly known polar(C,θ). It avoids solving the rest of the sphere. Both input (C,b) decimals are widened by 1400000000000000000000·2^(−120), exceeding 1.05e−15 in each direction. The 120-bit outward checker yields determinants inside [0.00009534538834,0.00009534541231] and [−0.00017552201298,−0.00017552199856]. Neither cap admits an all-center scalar chord of the stated form. The same particular obstruction persists upon any reattachment that keeps those two corresponding north caps. The general endpoint-to-endpoint isometric path problem remains open for these words.

Run node c2_chord_north_certificate.js in the directory containing c2_chord_north_rows.js. Its only input consists of the listed independent scalar words and five rational coordinates per word. The separate c2_chord_global_scan.js uses the existing physical 6-jets on the full sphere for six finite diagnostics. Those floating full-surface scans corroborate the local algebra but are not used by the rigorous determinant.

## Existing two-fold endpoint scans
On 83b4b647 both physically distinct complete words were sampled with 60×30,120×64 and 240×96 meridional subdivisions and quarter-circle angles; each function also recomputes a radially and angularly displaced audit and a full-node least-squares relaxation. Both actual coordinate-height Gauss identities have maximum discrepancy below 4e−15. The old polar word b=.1411991228864682 used center z=1.75; dense relaxed residual RMS .15208454,.15202813,.15201349 and maxima .63211,.64103,.64128. The newer genuine word b=.15645582866843583 used its published center z=1.256106348153049: RMS .14945817,.14939924,.14938399 and maxima .51007,.51263,.51372. An earlier first try applied the old center to the new body and the required positive-support reader explicitly returned 'non-star or degenerate initial metric'; the subsequent run with the correct reference completed all six planned budgets. The dense fine ∫K values were 12.56629736 and 12.56632843 and integrated base-center c estimates −.04328278 and −.02503259. These finite returns concern rounded samples. The independent five-point proof on the actual analytic cap proves the stated all-center exclusion.

The original common-metric increment and spherical reconstruction are R1412. R1415 solves a physical rim return and R1416 treats the whole positive cap in Gauss coordinates. The published twofold-polarized-complete-returns note fits spatial corrections independently to several middle phases; the finite global chord, its whole signed-metric law, and the presented all-center rank test are distinct.

## Independent verification and exact local inputs

Root independently read the complete algebra and both checker sources, and ran the original 120-bit five-point calculation and all 32×64×9 disk evaluations. The determinant numerators over 2^120 were [126735759463587536485785450571190,126735791307562294647187992385475] and [−233308773518958235927047355521125,−233308754365958771870339758013142]. These are outward integer bounds. The sampled disk results reproduced Gram maxima 8.881784197001252e−16 and 1.7763568394002505e−15, and chord discrepancies 4.440892098500626e−16 and 1.2212453270876722e−15; the support proof above is independent of those samples.

For the five-point test the actual northern mother has p=cosθ, v=sinθ, a=√(1+C v²), r=v/a, z=(1−p/a)/(1+C), θ_s=a³ and ρ=v/(a+p). Set B=brρ²/2, V=bρ²(p/v+2/r)/2 and f=B(2p/v+1/r). In the rotating cylindrical basis the two physical endpoints are (r∓2B cos2q,±B sin2q,z±f cos2q). Their first derivatives use B_s=vV and f_s=2pV. Directly, the base/deformation cross terms in the ss and qq Gram components vanish, and the sq term is 3pB−2vf+rB_s=0. Thus both induce the same g used in the checker. Their second derivatives are the derivatives of these displayed maps; the reader never imports independently assigned jets. The original cap cut angles are 1.851053597850336 and 1.9419116530543006, both greater than 1.8. The checked values C,b match the main sources c2_polarized_continuation.js (208a962e2ed66f0478dfe6666a3b6c298d328b33) and c2_polarized_joint_prices.js (ed8191326af5197a877917ad8acca2fddc92b8a5).

Pure sources are computations/reverse_6b811939/c2_chord_north_rows.js, c2_chord_north_certificate.js, c2_chord_global_scan.js, signed_chord_disks.js and radial_positive_flux.js. The first two form a standalone rigorous program; signed_chord_disks.js is standalone. The global scan uses the already published twofold physical-source closure. radial_positive_flux.js is a numerical conformal-Killing flux interface for later true positive-cap budgets; it is not used to certify this result.

This result supplies an exact finite path criterion and genuine local input families. It does not supply the required whole-sphere common-g bending, its amplitude, or a numerical tolerance shortcut. The negative-rank conclusion applies to the specified scalar chord and the two stated north endpoint pairs only.
