# Eliminating the nonlinear spherical polar disk by its holomorphic boundary data near the round state

Fix the **entire** marked stereographic disk $|\zeta|\le\rho=\tan(.55/2)$ with its unit spherical metric $\lambda^2|d\zeta|^2$, $\lambda=2/(1+|\zeta|^2)$. In a neighborhood of the round disk the free polar field of the [cap compatibility criterion](R938-a-free-regular-polar-field-and-the-global-cap-compatibility-criterion.md) has an exact parameter consisting of one holomorphic function. In particular a continuous small path of those functions supplies exact nonlinear spherical disks, with their entire position, frame and second-form traces available on the **fixed** circle. Coupling still requires solving the annular Gauss and its actual boundary conditions.

Choose $0<\alpha<1$, and work in the real Banach space $E=C^{m+1,\alpha}(\overline{D_\rho};\mathbb C)$ for a fixed $m\ge1$. Its holomorphic subspace is closed. If $T$ denotes the area Cauchy–Green transform on this disk, it is bounded from $C^{m,\alpha}$ to $E$, $\partial_{\bar\zeta}Tf=f$, and $Tf$ extends holomorphically outside the disk and decays at infinity. The closed-disk Hölder estimate and right-inverse identity are stated in [A. Sukhov, *Pluripolar sets, real submanifolds and pseudoholomorphic discs*, §2, formula (7) and properties (i)–(iii)](https://arxiv.org/pdf/1807.09763#page=6); changing the disk radius is a linear dilation. Its boundary trace has only negative Fourier modes, by the exterior holomorphic extension and decay.

For a complex $q\in E$ set
$$
 H(q)=\sqrt{1+|q|^2/\lambda^4},\qquad
 \Phi(q)=q-T\bigl(\lambda^2\partial_\zeta H(q)\bigr).
$$
Pointwise multiplication, smooth composition near zero, the derivative, and $T$ make this a smooth real map $E\to E$. In fact it is real analytic near zero by the convergent Banach-algebra square-root series. Its derivative at zero is the identity, since $DH(0)=0$. The inverse function theorem gives neighborhoods on which $\Phi$ has a unique analytic inverse. For every sufficiently small holomorphic $h\in E$, $q=\Phi^{-1}(h)$ obeys
$$
 q_{\bar\zeta}=\lambda^2H_\zeta .
$$
Conversely, a sufficiently small solution gives this holomorphic $h$ by the same formula. On the boundary $h$ is exactly the nonnegative Fourier part of $q$. This prescribes the analytic part at the circle and determines all remaining disk coefficients by the nonlinear equation. Since $D\Phi^{-1}(0)=I$, every holomorphic first variation, in particular the constant corresponding to the regular global $k=2$ mode, has an actual exact nonlinear polar continuation.

The second form $\lambda^2 H|d\zeta|^2+\operatorname{Re}(q\,d\zeta^2)$ has the actual spherical Gauss determinant by algebra and now both Codazzi identities as well. Integration on the simply connected disk, with one common base frame, gives an actual isometric polar immersion depending continuously in $C^2$ on $h$. For all $h$ sufficiently small it is embedded and its complete signed disk normal map on $[-.235,.235]$ is injective. At zero this map is the embedding $(\zeta,b)\mapsto(1+b)X_0(\zeta)$ about the unit sphere center. A sufficiently small $C^1$ perturbation of this map on the compact parameter product is again an embedding: on small coordinate neighborhoods the derivative stays close to one fixed injective linear map, giving local injectivity by projection and integration along segments, and the remaining compact set of separated pairs has positive image separation. This proves the signed-normal assertion including offset points above the disk boundary. The reach of a resulting closed cap still involves normals based on *other* pieces.

This parameter fixes the otherwise arbitrary holomorphic summand in each polar correction. Explicitly,
$$
 T(\zeta^i\bar\zeta^j)=\frac{1}{j+1}
 \begin{cases}
 \zeta^i\bar\zeta^{j+1}-\rho^{2j+2}\zeta^{i-j-1},&i\ge j+1,\\
 \zeta^i\bar\zeta^{j+1},&i<j+1 .
 \end{cases}
$$
The right side has the required $\bar\partial$ derivative and purely negative boundary trace. Their difference is a holomorphic function with vanishing holomorphic boundary part and therefore zero. For $h=sc$ with constant $c$ the actual analytic solution begins with
$$
 q=sc+s^2|c|^2(\bar\zeta^2/4+\zeta\bar\zeta^3/6)+O(s^3)
$$
in $E$. The trace lift for the annulus uses $q(h)$ on its real circle, so in this neighborhood the full fixed-metric cap equations can be written with one real annular meridian curvature field and one holomorphic polar input. No quantitative radius of the Banach inverse or finite-amplitude annular existence follows from this local polar construction.
