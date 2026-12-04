# Distances observed on one true belt decide whether its circle action extends to a closed carrier

**Proved equivalence for smooth intrinsic metrics and a necessary quantitative test for approximations.** The input can be a single embedded closed shape with an already registered open belt. The positions or material labels of the remaining points need no proposed correspondence. All distances below are intrinsic distances of the complete surface, including paths leaving and returning to the belt. The criterion has not been verified for any new macro-amplitude carrier.

## One angular shift and a whole-surface isometry

Let \(M\) be compact, connected and without boundary, of dimension two, with smooth Riemannian metric \(I\). For the application \(I\) is induced by a \(C^2\) embedding \(X\). The smoothness assumption concerns the intrinsic metric in a smooth atlas. Take an open observed belt \(F\subset M\) carrying a prescribed smooth action \(\sigma_h\), \(h\in\mathbb R/(2\pi\mathbb Z)\), with uniformly bounded orbit speed; a relatively compact true latitude band has this property. Define the following subset of bounded continuous functions on \(F\times F\), with the supremum norm:
\[
 D_x(a,b)=d_I(x,a)-d_I(x,b),\qquad {\cal D}_I=\{D_x:x\in M\},\qquad
 (R_h f)(a,b)=f(\sigma_{-h}a,\sigma_{-h}b).
\]
The set forgets which exterior point produced each function. For any one fixed \(\alpha/(2\pi)\notin\mathbb Q\), the prescribed action extends to an isometric circle action on all of \(M\) **if and only if**
\[
                      R_\alpha{\cal D}_I={\cal D}_I.                 \tag{1}
\]

An isometric extension directly gives (1). Conversely, the map \(x\mapsto D_x\) is a homeomorphism onto its image. For comparison, take two copies of \(M\) whose open sets \(F\) are identified by \(a\mapsto \sigma_\alpha a\). Under (1) their distance-difference images are equal. Ivanov's Theorem 1.3 gives a Riemannian isometry between them. In the original coordinates it is \(\Phi_\alpha=D^{-1}R_\alpha D\). For \(x\in F\), the first variable of \(R_\alpha D_x(a,b)\), with \(b\) fixed, has its unique minimum at \(a=\sigma_\alpha x\). A function \(D_y(\cdot,b)\) can have an interior minimum at \(a\in F\) only when \(y=a\): otherwise go a short distance within \(F\) from \(a\) toward \(y\) on a minimizing geodesic. Thus \(\Phi_\alpha|_F=\sigma_\alpha\). The argument uses the topology and smooth identification of the observation set and allows ambient shortcuts between its points. [Ivanov, Theorems 1.1 and 1.3](https://arxiv.org/pdf/1806.05257) · [Published article](https://doi.org/10.1007/s10711-019-00491-9)

Every \(R_h\) is an isometry in the function norm. For orbit speed at most \(C\), \(\|R_hD_x-R_kD_x\|_\infty\le2C|h-k|\) on local lifts, uniformly in \(x\). The image \({\cal D}_I\) is compact since \(D\) is \(2\)-Lipschitz and \(M\) is compact. Positive and negative powers of (1) and density now give equality at each \(h\). The same theorem gives \(\Phi_h=D^{-1}R_hD\) for every \(h\). These isometries obey the group law and are continuous in the uniform topology by uniform continuity of \(D^{-1}\) on its compact image. The isometry group of a compact smooth Riemannian manifold is a Lie group acting smoothly. Its uniform topology is the compact-open topology, so this continuous homomorphism from the circle is smooth. In particular \(h\mapsto X\circ\Phi_h\) is continuous in \(C^2\).

For a *specified* smooth target metric \(g\) there is a different application. Identify an open observation set in the target and carrier by the required smooth registration. It may contain separate open pieces of both the true shoulder and the polar core. Then \({\cal D}_g={\cal D}_I\) is necessary and sufficient for a global isometry \((M,g)\to(M,I)\) with that registration. Apply Ivanov to the two manifolds; the same interior-minimum argument fixes every observed label. Matching the functions only for source points in the shoulder would pay for a different assertion.

## The macro and image conditions on the same carrier

In the free-metric version, (1) selects \(I\) on the one physical shape. Its unmarked phase family has exactly that common metric and a constant image. If \(F\) contains the true registered quarter-turn hairpin, the two long and short axial chords give the established lower bound on the material displacement. If \(F\) also contains the full rigid motion of one small material disk through the quarter turn, the four identifiable marks can be fixed there once. On their supports use the known ambient motion of the marked disk; elsewhere use \(X\circ\Phi_h\). The open collars agree through order two. The new common metric is the marked induced metric on these supports and \(I\) outside. With the established centered mirror geometry the forced endpoint registration differs from a symmetry of the unmarked carrier, giving a genuine image change. Uniform strict diameter, reach and macro margins on the same carrier permit this fixed perturbation. A reproducible registered construction and the numerical deliverables still have to be supplied for an actual example. [Marked-patch theorem](four-axial-witnesses-and-one-transported-waist-patch-suffice-for-the-marked-radius-sphere.md) · [True negative shoulder](R938-a-complete-thick-negative-shoulder-exhausts-the-marked-characteristic-sector-before-a-single-spindle-bridge.md)

## A finite rejection valid with arbitrary exterior labels

Suppose some invariant target \(g\) and a registration \(\Psi\) agreeing with the prescribed observation labels satisfy
\[
 (1-\varepsilon)g\preceq\Psi^*I\preceq(1+\varepsilon)g,\qquad 0\le\varepsilon<1
\]
over the whole closed material. Conjugating the target's angular isometry by \(\Psi\) gives a bijection \(T\) of the carrier which sends each observed anchor \(a\) to \(\sigma_\alpha a\). Both \(T,T^{-1}\) distort intrinsic lengths by at most \(\Lambda=\sqrt{(1+\varepsilon)/(1-\varepsilon)}\). If \(\Delta\) bounds the **intrinsic** diameter of the carrier from above, any distance and its transported distance are at most \(\Delta\) and differ by at most \(\Delta(1-\Lambda^{-1})\).

Fix just one physical source \(x\), any finite ordered pairs of observed anchors \((a_i,b_i)\), and an intrinsic \(\eta\)-net \(\{y_j\}\) of the complete carrier. Write \(v_i(x)=D_x(a_i,b_i)\), \(w_i(y)=D_y(\sigma_\alpha a_i,\sigma_\alpha b_i)\). If every individual distance used has certified error at most \(e\), set
\[
 d_*=\max\{0,\ \min_j\|\widehat v(x)-\widehat w(y_j)\|_\infty-2\eta-4e\}.
\]
Necessarily \(d_*\le2\Delta(1-\Lambda^{-1})\). Indeed \(y=Tx\) satisfies the componentwise bound by applying the previous distance estimate twice. Each \(w_i\) is \(2\)-Lipschitz as a function of \(y\), and four distance errors enter one difference of differences. Thus for \(d_*<2\Delta\), with \(b=1-d_*/(2\Delta)\),
\[
                          \varepsilon\ \ge\ \frac{1-b^2}{1+b^2}.
\]
A certified \(d_*\ge2\Delta>0\) excludes every \(\varepsilon<1\). This bound also applies to any fixed angular shift, rational or irrational. It tests the existence of an unknown image for \(x\), so a failed predetermined pairing alone gives no exclusion. A vanishing finite lower bound gives no upper bound on the Gram error. Equality in (1), or equality with the full prescribed target data, remains the existence hypothesis.
