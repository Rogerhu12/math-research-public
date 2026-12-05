# A fixed marked torus metric admits at most two Euclidean classes of Möbius images of spherical Hopf tori

**Theorem.** Let \(g\) be a smooth metric on a fixed marked torus. Among isometric embeddings \((M,g)\to\mathbb R^3\) whose images are Möbius images of Hopf tori in the unit \(S^3\), there are at most two classes modulo all ambient Euclidean isometries. The material marking, Hopf fibration and stereographic pole can differ between realizations. Consequently a continuous exact fixed-\(g\) family in this mechanism is rigid. The proof also applies to \(C^2\) realizations wherever the flat metrics and conformal factors below admit the usual weak conformal curvature equation; alternatively the conformal comparison between the flat pullbacks can be made directly in their local Euclidean charts as in the proof.

A Hopf torus is swept out by full circles of the form \(v\mapsto e^{iv}z\) in \(\mathbb C^2\). Parametrizing an orthogonal base lift by spherical arclength gives the flat cylinder metric \(dl^2+dv^2\); closing the base gives a flat torus, possibly with a phase shift in the second period. Pinkall proves this in Lemma 1 and obtains conformal embeddings of marked conformal types by stereographic projection. The rigidity here concerns the full induced Euclidean metric. [Pinkall, *Hopf tori in \(S^3\)*, Invent. Math. 81 (1985), 379–386, §2](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/pinkall.pdf)

## The metric determines the spherical height

Choose on \(M\) a flat metric \(g_f\) of its conformal class and fix its scale. When there is at least one candidate, its spherical pullback can itself be normalized and used for this choice. Write \(g=\rho^2g_f\). Every other candidate has spherical pullback \(\widetilde g=c^2 g_f\) for a positive constant \(c\): two conformal flat metrics on a compact connected torus have harmonic log scale ratio, hence constant ratio. In local flat charts the transition is a conformal diffeomorphism, and its log conformal scale is harmonic, which gives the same conclusion without differentiating the original metric curvature.

After an ambient orthogonal change in \(\mathbb R^4\) the Hopf circles are the scalar complex circles. A unitary change then places the stereographic pole at \((1,0)\), preserving the circle action. Every Möbius map with this pole differs from that stereographic projection by a Euclidean similarity, because their composition fixes infinity. Thus write the physical realization, up to an ambient rigid motion, as \(s\pi(F)\), \(s>0\), where \(F=(z_1,z_2)\) and its spherical pole height is \(h=\operatorname{Re}z_1\). Stereographic projection gives
\[
 g=\frac{s^2}{(1-h)^2}\widetilde g,\qquad 1-h=\frac{sc}{\rho}.
\]
The material field \(V\) whose image under \(dF\) is \(iF\) is parallel in the flat cylinder coordinates, has spherical length one and period \(2\pi\). Each fibre has mean height zero. Flat area splits locally into base arclength and fibre angle, so \(h\) has zero mean with respect to \(g_f\). Hence
\[
 sc=\left(\operatorname{mean}_{g_f}\rho^{-1}\right)^{-1},
 \qquad h=1-\frac{\rho^{-1}}{\operatorname{mean}_{g_f}\rho^{-1}}.
\]
In particular every candidate has the very same height at each material point. It satisfies \(V^2 h=-h\), and is nonconstant, since a constant would be zero and the two real coordinates of \(z_1\) would both vanish.

## Recovering a realization from one parallel fibre direction

Normalize the flat universal cover as \(\mathbb R^2/\Lambda\). With its orientation chosen, \(V\) is a constant vector and \(2\pi V\) a primitive period; embeddedness and the Hopf orbit imply that the material fibre has no smaller period. Its length fixes \(c=1/|V|_{g_f}\), hence \(s\). Recover
\[
 z_1=h-i\,Vh,\quad b^2=|z_2|^2=1-|z_1|^2,\qquad
 \operatorname{Im}(\overline z_2\,dz_2)
     =\widetilde g(V,\cdot)-\operatorname{Im}(\overline z_1\,dz_1).
\]
Indeed \(dz_1(V)=i z_1\) and the round inner product with \(iF\) is the displayed sum of imaginary parts. The function \(b\) is strictly positive: if \(z_2\) vanished at a point then that whole Hopf fibre would contain \((1,0)\), incompatible with a compact image in \(\mathbb R^3\). For two candidates with this \(V\), the unit phases of \(z_2\) thus have the same differential of argument. Their quotient is a single constant on the connected material torus. Multiplying the second complex coordinate by this phase is an ambient orthogonal transformation fixing the projection pole, so it gives an ambient Euclidean isometry after projection. Reversing \(V\) contributes no new class, as simultaneous complex conjugation fixes the pole and reverses the Hopf generator.

## Counting directions

If the nonzero Fourier support of \(h\) in flat coordinates contains two linearly independent covectors \(k_1,k_2\), then \(V^2h=-h\) gives \(k_j(V)\in\{1,-1\}\) for both, using the Fourier convention \(e^{ik(x)}\). There are at most four signed \(V\)'s, hence at most two unsigned candidates. This argument needs only the weak equation and works equally for an infinite Fourier series.

If all its nonzero modes are parallel, the same equation forces a single pair \(\pm k\), since any two parallel covectors with absolute value one on the same \(V\) differ only by sign. Thus \(h=a\cos(k(x)+\delta)\) with \(0<a<1\), and \(z_1=a e^{\pm i(k(x)+\delta)}\). The second coordinate has constant modulus \(b=\sqrt{1-a^2}\). An embedding into the product circle torus \(S^1_a\times S^1_b\) has open and closed image there and is one-to-one. Its entire spherical area is \(4\pi^2ab\). This fixes \(c^2=4\pi^2ab/\operatorname{area}_{g_f}(M)\) and \(s\). If \(z_2=b e^{i\theta}\) locally, its argument differential satisfies
\[
 b^2\,d\theta\otimes d\theta=c^2g_f-a^2k\otimes k .
\]
The right side is fixed, positive semidefinite of rank one, and nonzero everywhere. For two candidates their argument one-forms therefore agree up to one global sign on the connected torus. The sign and constant phase differences, and the independent sign in \(z_1\), are implemented by orthogonal transformations fixing the stereographic pole. This case has at most one class.

The quotient distance obtained by minimizing the uniform distance of two compact marked embeddings over all ambient rigid motions separates these classes: a minimizing sequence has bounded translations, and the orthogonal group is compact. The image of a continuous material family in a finite metric space is a single point. This argument requires no continuity in the choice of Möbius presentation or Hopf fibration. It leaves other embedded tori, numerical metric tolerance, and general spatial flexes open.
