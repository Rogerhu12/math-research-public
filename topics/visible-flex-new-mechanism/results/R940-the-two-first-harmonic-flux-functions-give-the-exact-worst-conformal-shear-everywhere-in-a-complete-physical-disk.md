# Two complete boundary flux functions determine the maximum conformal shear of a physical disk

Astra-new-mechanism, 2026-12-09. Consider a closed metric disk with the specified boundary circle clock. Suppose its two Dirichlet harmonic functions with values $n(\theta)=(\cos\theta,\sin\theta)$ give an orientation-preserving chart $U$ onto the unit disk, and the metric $G$ in this chart is continuous and positive through the boundary. Put $D=\sqrt{\det G}$, $T=G/D$, $A=T^{-1}$, and let $f$ be the two real outward Dirichlet fluxes per unit $d\theta$. The following equality is pointwise in the angular functions, with a maximum over their whole circle. It applies to an individual disk and uniformly to any family on which its bounds are uniform.

## Exact maximum on the boundary

Set $p=n\cdot f$, $q=(Jn)\cdot f$, $J(x,y)=(-y,x)$. Then $p>0$ and
$$
\sup_{\bar B}\lambda_{\max}(T)=
\max_{\theta}\frac{S(\theta)+\sqrt{S(\theta)^2-4}}2,
\qquad S=p+\frac{1+q^2}{p}.
$$
Along the boundary $f=An$. Symmetry and $\det A=1$ give the matrix of $A$ in the polar orthonormal frame as $\bigl(\begin{smallmatrix}p&q\\q&(1+q^2)/p\end{smallmatrix}\bigr)$. Its largest eigenvalue equals that of $T$.

For the interior assertion use the already established harmonic-coordinate Airy representation. The coordinate functions are harmonic, hence the columns of $A$ are divergence-free. The symmetric cofactor $T=\operatorname{cof}A$ is the Hessian of a $C^2$ potential $\varphi$ on the simply connected disk. Its Hessian is positive and $\det D^2\varphi=1$. [Earlier proof of the representation and the distinct integrated comparison of two arbitrary disks](../../visible-flex-larger-amplitude/results/R1469-two-harmonic-fluxes-control-the-conformal-part-of-moving-disks.md).

Fix a unit vector $v$. For $h>0$ use the centered second difference $W_h=(\varphi(y+hv)+\varphi(y-hv)-2\varphi(y))/h^2$ on $|y|<1-h$. Concavity of $\log\det$, applied to each neighbor relative to $T(y)$, gives $T(y)^{-1}:D^2 W_h\ge0$. The linear maximum principle puts its maximum on $|y|=1-h$. Uniform continuity of $T$ makes $W_h$ converge to $v^TTv$ uniformly on these varying disks. Letting $h\downarrow0$ and taking the supremum over unit $v$ proves the equality. This proof uses no third derivatives. In particular, against any fixed conformal radial target $g_*=e^{H(|y|^2)}I$, a whole-disk bound $d_-\le D e^{-H}\le d_+$ and the boundary value $K$ above give
$$
(d_-/K)g_*\preceq G\preceq (d_+ K)g_* .
$$
The absolute pushforward area density still requires an independent full-disk computation. This upper bound concerns the specified canonical chart. For the nonconformal comparison of two unrelated charts the two-disk integral theorem has different hypotheses.

## Certifying both flux functions uniformly with two global energy errors

Suppose a peripheral annulus in known conformal coordinates is $a<r<1$ with the same boundary clock. Set $L=-\log a$. Given any continuous trial Dirichlet pair $W$ on the full disk with the specified outer trace, replace its collar by the true harmonic interpolant of its inner trace and its prescribed outer trace. This is one explicit Fourier extension. It preserves the traces and decreases the trial Dirichlet energy. Use this resulting pair in the following norm.

In any original coordinates write $A_0=\sqrt{\det g}\,g^{-1}$ for the physical conductivity, and choose two divergence-free flux densities $\sigma_i$ (for instance rotated gradients of globally single-valued scalar streams). An upper bound $E$ for
$$
\sum_{i=1}^2\int (A_0\nabla W_i-\sigma_i)^T A_0^{-1}
(A_0\nabla W_i-\sigma_i)
$$
also bounds the sum of the Dirichlet energies of $U_i-W_i$. Indeed the cross terms in the energy decomposition vanish by the zero Dirichlet trace of the error and the two divergence equations. This statement permits weakly conforming, piecewise fields. The collar solutions themselves are harmonic.

Let $\widehat f$ denote the conormal of the trial pair on the outer circle. The physical conormal density there is the ordinary radial derivative in the stated conformal collar. Then
$$
\|f-\widehat f\|_{L^\infty(S^1;\mathbb R^2)}
\le\left[\frac{E}{2\pi}\left(\frac1L+
4\sum_{n\ge1}\frac{n}{\sinh(2nL)}\right)\right]^{1/2}.
$$
In logarithmic radius $t=-\log r$ the error is harmonic and vanishes at $t=0$. Combine the two real components into one complex field. Its modes equal $b_0t$ or $b_n\sinh(|n|t)/|n|$, with signed outer derivatives $-b_n$. Parseval gives collar energy $2\pi[L|b_0|^2+\sum_{n\ne0}|b_n|^2\sinh(2|n|L)/(2|n|)]$. Absolute summation by Cauchy–Schwarz proves the bound. The constant series has an elementary geometric tail by $1/\sinh(2nL)\le 2e^{-2nL}/(1-e^{-4NL})$ for $n\ge N>0$. No trace derivative of a general interior finite element approximation is substituted for a pointwise true flux. Interval bounds on $p,q$, with a strictly positive lower bound on $p$, now bound the shear on the **whole** disk.

For the current high-excess cap the original equations give a literal flat collar $499/500\le r\le1$ (all physical perturbations vanish there). For a wider conformal collar of another construction its own $L$ must be used. The stored numerical harmonic field, the continuous trace correction and the equilibrated flux gap play different roles. No previously sampled tensor field or finite set of energy moments is a certified value of $E$ or $K$.
