# The sharp global curvature budget for the Gauss equation on one fixed sphere

Let $g$ be a positive $C^2$ metric on the smooth material $S^2$, let $K=K_g$ be its continuous intrinsic Gaussian curvature, and use $r$ for the ordinary round material metric. All curvatures of covariant second forms below are measured using $g$. Then
\[
 \inf_{\substack{b\ \mathrm{continuous,\ symmetric}\\
          \det(g^{-1}b)=K}}\quad
        \max_{S^2}\|g^{-1}b\|_{\rm op}
       =\sqrt{\|K\|_\infty}.
\]
Every budget strictly above the right side admits a global Gauss form $b$ with strictly positive mean curvature and $\min |b|_g>0$, including on every parabolic curve. The construction gives an explicit alternative when the previous [near-reference cofactor correction](R935-fixed-metric-Gauss-calibration-and-a-finite-right-inverse-for-weak-Codazzi-moments.md) has no verified positive discriminant. It can change the initial second form substantially. The metric stays fixed. The Codazzi equations, which are required even at the initial time to develop an immersion, are additional equations.

## A global second form with a quantitative curvature bound

Identify the *material* sphere with the unit sphere in $\mathbb R^3$. Gauss–Bonnet gives $\int K\,d\mu_g=4\pi$, so a closed round disk centered at some $p$ lies in $\{K>0\}$. Choose a smooth $0\le\chi\le1$ equal to zero on a smaller disk about $p$ and equal to one off the interior of the first disk. Its region of transition has a strictly positive intrinsic curvature lower bound. For a constant unit $a\perp p$ put
\[
 V(n)=(1-p\cdot n)a+(a\cdot n)(p-n).
\]
One checks $n\cdot V=0$ and $|V|_r=1-p\cdot n$. Thus outside the smaller disk $e=V/|V|_g$ is a well-defined $g$-unit tangent vector. Put $S=\chi(2 e^\flat\otimes e^\flat-g)$ there and $S=0$ on the zero neighborhood of $p$. This is a globally defined tensor. For an actual directed computation the disk must be verified on this $g$; if $g\ge m^2r$, then $g(V,V)\ge m^2(1-\cos r_0)^2$ outside a round disk of radius $r_0$.

For $\delta>0$ define
\[
 a_\delta^2=\frac{\sqrt{K^2+\delta^4}-K}{2},\qquad
 H_\delta=\sqrt{K+\chi^2a_\delta^2},\qquad
 b_\delta=H_\delta g+a_\delta S .
\]
Use the positive square root for $a_\delta$. Where $\chi=1$, $H_\delta^2=(\sqrt{K^2+\delta^4}+K)/2>0$. Where $\chi<1$, $K>0$. These formulas therefore give $H_\delta>0$ everywhere. The two principal values are $H_\delta\pm\chi a_\delta$, with product exactly $K$. In particular at $K=0$ the nonzero principal value stays nonzero. On any other prescribed closed polar patches with $K>0$ one may also arrange $\chi=0$ with transitions wholly in $\{K>0\}$. There the returned shape is $\sqrt K\,g$, which agrees with the positive second form on a genuine round disk whenever the **chosen** fixed metric actually has that disk.

The larger absolute principal value is $H_\delta+\chi a_\delta$. It increases with $\chi$ wherever $\chi<1$, and at $\chi=1$ it has square $\sqrt{K^2+\delta^4}+\delta^2$. Consequently
\[
 \|g^{-1}b_\delta\|_{\rm op}
 \le \sqrt{\sqrt{\|K\|_\infty^2+\delta^4}+\delta^2}.
\]
On the other hand $|k_1k_2|\le\max(|k_1|,|k_2|)^2$ at every point of every admissible form. Sending $\delta\downarrow0$ proves the sharp infimum. In the class of all continuous forms it is even attained: $\sqrt{K_+}\,g+\sqrt{(-K)_+}\,S$ has principal-curvature peak $\sqrt{|K|}$ pointwise, since $\chi=1$ wherever $K\le0$. This continuous minimizer vanishes on the parabolic locus, where the positive-$\delta$ calibration remains nonzero. A strictly positive bound for $H_\delta$ can use the smaller of $\sqrt{\min_{\overline{\{\chi<1\}}}K}$ and $\sqrt{(\sqrt{\|K\|_\infty^2+\delta^4}-\|K\|_\infty)/2}$. The construction has the regularity of the displayed tensor and curvature data: it is continuous for $C^2$ metrics, Lipschitz for Lipschitz $K$ and $C^2$ metrics, and smooth for smooth metrics. Approaching the infimum need not preserve a uniform derivative bound as $\delta\downarrow0$. This infimum is for Gauss forms. It gives no corresponding upper bound for the least curvature of an *immersion*, nor any injectivity or reach lower bound.

## The determinant tangent plane has a genuine right inverse

Work in $g$-orthonormal coordinates, identifying symmetric tensors with self-adjoint endomorphisms. For $b\ne0$, symmetric $P$, and $w=\operatorname{tr}(b^2)$, put
\[
 {\cal R}_b(P)=\frac{bP-\frac12\operatorname{tr}(bP)I}{w}.
\]
This is a globally intrinsic trace-free endomorphism with $\|{\cal R}_b(P)\|_{\rm F}\le\|P\|_{\rm F}/\|b\|_{\rm F}$. With $J_b=(\operatorname{tr}b)I-b$ the two-dimensional cofactor,
\[
 {\cal R}_b(P)^Tb+b{\cal R}_b(P)
       =P-\frac{J_b:P}{w}\,J_b.
\]
Indeed in a diagonal basis with eigenvalues $\lambda,\mu$, the off-diagonal entry on the left is $P_{12}$. Its pair of diagonal entries is the projection of $(P_{11},P_{22})$ onto $(\lambda,-\mu)$, the orthogonal complement of $(\mu,\lambda)$. The norm bound follows by the orthogonal trace-free projection of $bP$ and submultiplicativity. Thus arbitrary pointwise variations tangent to the Gauss equation are obtained by infinitesimal determinant-one congruences, including when one principal curvature is zero. The size of this algebraic inverse is controlled by the genuine nonvanishing norm of the chosen $b$.

Pointwise surjectivity has a specific limitation for the weak Codazzi Gram. On any smooth open negative-curvature patch choose a local characteristic phase $\psi$ with $d\psi\ne0$ and $J_b(d\psi,d\psi)=0$, using $g$ to raise indices of the cofactor. Such phases are local first integrals of a nonsingular one-dimensional field, since the two null covector directions of this indefinite form vary smoothly. Let $z^b=\epsilon_g^{ab}\partial_a\psi$; it is a nonzero vector annihilated by $d\psi$. The symmetric contravariant tensors $A$ with $A(d\psi,d\psi)=0$ form exactly $\{\mathrm{sym}(z\otimes v):v\in TM\}$ in two dimensions. Choose the smooth nonzero $v$ giving the cofactor. For compactly supported smooth $\omega$ in the patch, use tests $v_N=\omega v\sin(N\psi)$. Their first-order test tensors $-\mathrm{sym}(\epsilon_g^{ab}\nabla_a v_N^c)$ have leading part $-N\omega\cos(N\psi)J_b$. This part pairs to zero with every Gauss-tangent shear $U^Tb+bU$. The remaining pairings are uniformly bounded in $L^2$, whereas $\|v_N\|_{H^1}\ge cN$ for large $N$ by integration in local phase coordinates if $\omega$ is nonzero. The corresponding Gram quotient divided by $\|v_N\|_{H^1}^2$ is therefore $O(N^{-2})$. The same construction can be localized in an open time interval of smooth fields, choosing the phase smoothly in the time parameter; the operator differentiates the tests only in space.

Finite independent tests can still give a positive Gram and an actual finite correction on this fixed $g$. Passing from such tests to *all* Codazzi equations requires estimates accommodating the characteristic loss or another solution method. Neither the sharp curvature budget nor the pointwise algebraic inverse supplies that step.
