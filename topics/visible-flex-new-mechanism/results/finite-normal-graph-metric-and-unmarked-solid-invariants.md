# A normal-graph corrector for finite material motion and exact solid-moment tests

Let \(F:T^2\to\mathbb R^3\) be a smooth embedded baseline, \(C=F_x\times F_y/c_0\) for a fixed nonzero normalization, and \(H_a=F+aC\), where \(a\) is scalar. Let \(\psi(q)=q+d(q)\) with periodic \(d:T^2\to\mathbb R^2\), and \(Y=H_a\circ\psi\). All coordinates here are the same fixed unit-period material parameter. Writing \(h=a|C|\) with the corresponding continuous unit normal, the exact metric is
\[
 Y^*e=(D\psi)^T\big[(I-hS)^*g(I-hS)+dh\otimes dh\big]_{\psi(q)}D\psi ,
\]
where \(S=-dN\) in the tangent bundle. This follows by differentiating \(H=F+hN\) in its two tangent directions and using \(N\perp dF\). Positive \(\det D\psi\) on the whole torus makes \(\psi\) a degree-one local diffeomorphism and hence a diffeomorphism. A uniform physical height \(|h|<\operatorname{reach}(F(T^2))\) puts \(H\) on the specified tubular fibers with distinct basepoints. A positive differential rank then gives an embedded smooth material surface. For a bounded smooth normal graph in the open tube one also has \(\|hS\|<1\), which ensures the required rank directly.

For unrestricted material motions, a large \(d\) can coexist with small physical \(h\). To continue a known physical initial velocity \(U\), its first normal coefficient is \(a_1=(U\cdot C)/|C|^2\) and its chart coefficient is \(d_1=(DF^TDF)^{-1}DF^TU\). For \(\dot a,\dot d\) about any finite current state \(H=F+aC,\ s=\psi(q)\),
\[
 \dot Y=(C\dot a)(s)+H_{,i}(s)\dot d^i(q),
\]
\[
 \partial_j\dot Y=[(C\dot a)_{,m}+H_{,mi}\dot d^i](s)\partial_j\psi^m
                       +H_{,i}(s)\partial_j\dot d^i .
\]
In the second formula \(\dot d\) in the bracket is evaluated at \(q\). Thus all three fixed-label metric derivatives and the derivative of each material chord follow directly. The fit need not interpret a jump of a piecewise-affine atlas as physical bending. For two successive periodic displacements, linear interpolation gives \(D\psi(t)=(1-t)J_0+tJ_1\). The determinant is a quadratic in \(t\) with its three Bernstein coefficients \(\det J_0\), \(\frac12[\det(J_0+J_1)-\det J_0-\det J_1]\), and \(\det J_1\). Positivity of all three on the spatial torus suffices for injective material coordinates over the entire interval.

For any embedded closed parametrized shape \(H\) bounding a solid, its oriented raw moment in multi-index notation is
\[
 M_\alpha=\frac{1}{3+|\alpha|}\int_{T^2} H^\alpha H\cdot(H_x\times H_y)\,dx\,dy .
\]
This is the divergence theorem for the field \(z^\alpha z/(3+|\alpha|)\). Its consistent global sign cancels in normalized central moments. The absolute volume and the eigenvalues of the centered solid covariance are invariant under all Euclidean motions, reflections included. Disjoint enclosures for any such invariant establish \(\delta_E>0\) between embedded endpoints: a zero unmarked Hausdorff infimum of compact sets would give congruent images, since the bounded near-minimizing translations and the orthogonal factors have convergent subsequences. Without certified embeddedness the same numerical integrals are signed algebraic quantities.

If \(F,a\) have finite Fourier support then \(H=F+aC\) has finite Fourier support even after allowing large material translations in \(\psi\). If its largest coordinate frequency is \(K\), the moment integrand of order \(|\alpha|\le2\) has coordinate frequencies at most \(5K\). A uniform periodic grid with more than \(5K\) samples in each variable computes its zero mode without truncation. Rounding and coefficient errors still need enclosures. The composite \(H\circ\psi\) is usually not a finite Fourier polynomial. Hence this exact quadrature statement applies to the unmarked solid through its geometric chart \(H\), and does not provide a spatial metric error certificate for the composite material map.
