# Independent physical controls for all meridian lengths and the total area

Let a closed spine of length \(L\) carry a periodic normal frame \(e(w)=n\cos w+B\sin w\). Use spine arclength \(s\) and write \(k_w=T_s\cdot e(w)\), where \(k_w\) here denotes the normal curvature component in direction \(e(w)\). Take one positive radius \(R\) through the whole time interval. The raw tube is regular when \(1-Rk_w>0\). The preceding [meridian calibration](R940-three-equal-area-bour-return-families-have-disjoint-length-windows-for-one-fixed-meridian-homology-class.md) gives its exact meridian-class length \(2\pi R\). Its total area is \(2\pi R L\).

Choose one nonnegative \(C^2\) angular cutoff \(\chi\) which vanishes on a neighborhood of the hard circle and is positive on an open interval. Vary the radial field in actual three-space by
\[
 h(s,w)=\chi(w)\,[\sigma k_w(s)+b(s)] .
\]
The single number \(\sigma\) and the periodic function \(b\) can be chosen independently. For the resulting graph radius \(A=R+h\), every fixed-\(s\) circle has exact length
\[
 L_m(s)=\int_0^{2\pi}\sqrt{A^2+A_w^2}\,dw .
\]
At the raw tube, differentiating with respect to \(b(s)\) gives \(\int\chi>0\). For every sufficiently small \(\sigma\), the one-variable implicit function theorem at each \(s\) yields the unique small \(b=b(s,\sigma)\) giving exactly \(L_m(s)=2\pi R\) at all longitudes. The solutions are jointly smooth to the regularity of the data and periodic by uniqueness. Their initial derivative is \(-\bar k_\chi=-\int\chi k_w/\int\chi\).

The actual area element of a radial graph in the normal bundle is
\[
 \sqrt{(1-Ak_w)^2(A^2+A_w^2)+A^2(A_s-\tau A_w)^2}\,ds\,dw .
\]
At \(A=R\) its first variation in a radial displacement \(\dot h\) is \((1-2Rk_w)\dot h\,ds\,dw\). Substitute \(\dot h=\chi(k_w-\bar k_\chi)\), which preserves every circumference to first order. The resulting area derivative is
\[
 \frac{d\mathcal A}{d\sigma}
 =-2R\int \int\chi(w)(k_w-\bar k_\chi)^2\,dw\,ds<0 .
\]
In particular the second scalar response survives all of the pointwise meridian constraints. For a quantitative bound let \(\xi=(\cos w,\sin w)^T\), \(\bar\xi=\int\chi\xi/\int\chi\), and
\[
 C_\chi=\int\chi(\xi-\bar\xi)(\xi-\bar\xi)^T\,dw .
\]
Its least eigenvalue is positive, since a nonconstant linear trigonometric function cannot be constant on the open support interval. The inner integral is the quadratic form of \(C_\chi\) on the two normal curvature components. By the total curvature bound for a closed regular spatial curve and Cauchy–Schwarz, \(\int |T_s|^2 ds\ge4\pi^2/L\). Hence \(-\mathcal A_\sigma\ge 8\pi^2 R\lambda_{\min}(C_\chi)/L\), uniformly on compact families with bounded spine length.

Adding the exact positive-width hard insert of the [balanced construction](R940-the-hard-bour-shape-operator-and-both-balanced-shoulders-pass-through-the-full-pitch-interval-and-a-fixed-positive-collar-gives-a-thick-closed-torus.md) changes \(A-R,A_w,A_s,A_{sw}\) uniformly by \(O(a)\) as its fixed physical half-width is selected small. This follows on the inner strip from \(h_H-cw^2/2=O(w^3)\) and the scaled primitives, and on the shoulders from the two moment equations. The first scalar derivative and its implicit longitude derivative therefore vary continuously. Solving the circumference equations first still leaves a nonzero continuous derivative of whole area with respect to \(\sigma\). Both controls vanish identically on the original hard strip, and the resulting two derivatives there are unchanged. The circle equations and the whole area can be solved together for every common target lying in the intersection of the resulting scalar ranges. The derivative estimate alone does not bound that intersection over a prescribed macroscopic interval, or ensure curvature and rolling-ball clearance at the solutions.

There is a useful additional check on the true marked meridian class after adjusting a section. In actual section arclength angle \(\Theta=2\pi\int_0^w |Y_w|\,dw/L_m(s)\), put \(B=L_m/(2\pi)\). Write
\[
 G=E_\perp ds^2+B^2(d\Theta+\lambda\,ds)^2 .
\]
For any longitudinal function \(\lambda_0(s)\), the one-form \(d\Theta+\lambda_0 ds\) is closed and has meridian period \(2\pi\). Its co-norm squared is \(B^{-2}+(\lambda-\lambda_0)^2/E_\perp\). Thus the common-length case has lower bound
\[
 \frac{2\pi R}{\sqrt{1+\sup R^2(\lambda-\lambda_0)^2/E_\perp}}
\]
and upper bound \(2\pi R\). This prices the remaining transverse shear; equal lengths of the selected coordinate circles alone are not a proof that the marked infimum or the full metric agrees.

The direct nonlinear implementation is commit 88ff5082bff81a499f85b4364acea461998677aa, blob ca381953d0f2befd7ff8bcbc833c742cac7c0b87. It solves a separate physical circumference root at every sampled longitude, differentiates the resulting material function in the full six Cartesian jets, solves the resulting complete-area scalar and evaluates both tests independently on another mesh.

## Seventeen complete corrected surfaces

The same physical model was evaluated from pitch +0.29922188278 to −0.48202518636. Independent quadratures kept all circumference errors below 4.98e−10 and all area errors below 1.57e−9. The area control ranged from −0.00483636509 to +0.00625690760. The initial marked meridian infimum lies in the numerical interval [1.71242561,1.71300101] from the normalized arclength calibration and actual coordinate curves. Its upper and lower estimates at the final phase are 1.71300101 and 1.71246226.

The two signed movement witnesses give 0.31884984669 times the initial diameter. Half the measured diameter change is 0.17369376190. The worst actual pairwise log Gram distortion is 2.00180471504. At the terminal phase the maximum absolute principal curvature times one tenth of the initial diameter is 1.12602182904 and the signed rolling test reaches −0.01556158980. Thus this finite double-conservation realization misses the thickness requirement despite its two accurate integral equalities. Its initial and terminal full Cartesian fields, selected controls and independent checks are recorded in [run 48024785335](https://github.com/Rogerhu12/math-research-public/actions/runs/48024785335), job 147334620483, artifact 16150449376, 6470947 bytes, SHA256 `6f443b3d61567b69ca8720065dfa9e23c59f66af4388dcfc80ecd522729dc6ba`.
