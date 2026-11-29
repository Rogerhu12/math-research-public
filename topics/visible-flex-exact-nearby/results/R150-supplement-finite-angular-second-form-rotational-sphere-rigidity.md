# R150 supplement: finite angular spectrum of the second form forces a rotational immersion of a rotational metric sphere

**Status.** Proved. This concerns the angular Fourier series of the full second fundamental form of one immersion. It imposes no Fourier condition on the immersion coordinates and no Laurent condition in a family parameter.

Let \(g=ds^2+a(s)^2d\theta^2\), \(0<s<S,\ \theta\in\mathbb R/(2\pi\mathbb Z)\), extend smoothly over two poles to a Riemannian metric on the sphere. In particular \(a>0\) in the interior and \(a(0)=a(S)=0\). Suppose \(F:(S^2,g)\to\mathbb R^3\) is a smooth isometric immersion. If all three components of its oriented second form in the orthonormal frame \(e_1=\partial_s,\ e_2=a^{-1}\partial_\theta\) have one common finite upper bound for their angular Fourier degrees, then \(F\) is equivariant for an ambient group of rotations. No held patch, sign of \(K\), or embeddedness is needed.

**Proof.** Write the components as \(L,M,N\), with \(M=h(e_1,e_2)\), and put \(f=a'/a\). Codazzi in this frame gives
\[
 M_s=a^{-1}L_\theta-2fM,\qquad N_s=a^{-1}M_\theta+f(L-N).
\]
All components, hence their Fourier coefficients, are bounded towards each pole because \(F\) is smooth and the displayed frame is orthonormal.

If some positive mode is present, let \(m\) be the largest positive mode with at least one coefficient nonzero somewhere. Write \(\ell,b,c\) for the complex coefficients of \(e^{im\theta}\) in \(L,M,N\). Since \(LN-M^2=K_g(s)\), its coefficient at \(2m\) gives \(\ell c=b^2\). Fourier transformation of Codazzi gives
\[
 b'=im\ell/a-2fb,\qquad c'=imb/a+f(\ell-c).
\]
On any connected component \(J\) of \(b\ne0\) both \(\ell,c\ne0\). With \(q=b/c=\ell/b\), differentiation gives
\[
 q'=-f q(1+q^2),\qquad (\log|a^2b|)'=-m\,\operatorname{Im}q/a .
\]
The first equation has real coefficients and a locally Lipschitz right side in the real and imaginary parts. If \(q\) is real at one point of \(J\), uniqueness makes it real throughout \(J\). Otherwise its imaginary part has one strict sign. Thus the positive function \(|a^2b|\) is monotone on \(J\). Its limit at either endpoint is zero. At an interior endpoint this follows from continuity and \(b=0\). At a pole it follows from \(a\to0\) and bounded \(b\). This contradiction gives \(b\equiv0\). The first Codazzi equation now gives \(\ell\equiv0\), and the second gives \((ac)'=0\); boundedness at a pole gives \(c\equiv0\). This contradicts the choice of \(m\).

Consequently \(g\) and the full oriented second form are invariant under every circle shift. For each shift the fundamental theorem of surfaces supplies an orientation-preserving Euclidean isometry relating the two parametrized immersions. It is unique because one normalized point and its oriented tangent-normal frame determine it. These isometries form a continuous homomorphism from the circle to \(SE(3)\), by uniqueness and the explicit normalized frame. The image fixes the Euclidean average of the orbit of any point, and is a nontrivial circle of rotations about a line. Triviality would make \(F_\theta=0\) on the open annulus. In fact the action is effective because the derivative of the material action at a smooth pole is an effective rotation of its tangent plane and \(dF\) there is injective. \(\square\)

On a finite positive-radius radial interval the same proof eliminates the leading mode if its mixed coefficient vanishes at both ends and its angular-angular coefficient vanishes at one end. The sphere argument obtains both endpoint conditions from boundedness at the poles.
