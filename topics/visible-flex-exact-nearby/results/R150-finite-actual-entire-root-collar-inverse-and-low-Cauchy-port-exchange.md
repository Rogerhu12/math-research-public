# R150 finite. The true entire root-collar inverse with raw sources and a quantitative physical Cauchy port exchange

Let $a=r_*$ and let $b_*=r_b$ be the original body cut, $0<b_*-a\le h=9\,10^{-6}$. Use the [complete signed collar form](R150-finite-actual-all-modes-and-independent-mean-root-energy.md) on **all** original nonmean frequencies and the independent even mean $z$. It has $Q_j=\left(\begin{smallmatrix}0&1\\1&b(t)\end{smallmatrix}\right)$, $Q_{00}=32t$, $t=r-a$. At the cut, define the two raw angular coordinates on all $j\ge1$ by
$$
 I=u+(1+b(t)/2)v,\qquad O=u+(-1+b(t)/2)v,\qquad m_b=z(b_*). \tag{1}
$$
Here $b(t)$ is evaluated at $b_*$ in both expressions. This is a fixed invertible change of the cut traces: $v=(I-O)/2$, $u=(I+O)/2-b(t)(I-O)/4$. There is no condition imposed on the physical body side, where these identities enforce equality of its original traces.

The complete actual collar has a bounded mixed inverse for prescribed $I\in L^2_\phi$, $m_b$, the original physical root-even vector $g=(v_j(a))_{1\le j\le96}$, the original high stable data $s_j$ on $j\ge97$, and a raw ordinary source $f\in L^2_{r,\phi}$ including its independent mean. With all other inputs zero the nonmean reflection satisfies $\|O\|\le\|I\|$. Furthermore the map
$$
 (I_{1:96},m_b)\longmapsto(u_{1:96}(a),z(a))
 \quad\text{with all other inputs fixed} \tag{2}
$$
has linear part within $.06025$ of the identity in the ordinary Euclidean norm. Its inverse norm is below $1.0642$. The same conclusions hold for the 65-coordinate principal map $(I_{1:64},m_b)\mapsto(u_{1:64}(a),z(a))$ with all remaining inputs fixed. This uses the **same full solution** on both sides of the cut and in the mean receiver.

## Complete ordinary-source energy and existence

Put $M_j=4j$, $q=1+8h$. Denote by $E(X)^2$ the integral of the full right-hand quadratic form in the earlier collar result:
$$
 \sum_{j\ge1}\left(.2075M_j|u_j|^2+(2.315+45.5M_j t)|v_j|^2\right)+5.4|z|^2 .
$$
Then $E(X)^2\ge.83\|X\|^2$ in raw body units. At the cut the exact flux is
$$ X(b_*)^*QX(b_*)=(\|I\|^2-\|O\|^2)/2+32(b_*-a)|m_b|^2 . $$
At the root $Q_{00}=0$. For homogeneous prescribed low even data the entire $j\le96$ root flux vanishes. On the independent high modes the original Airy root frame gives
$$ X(a)^*QX(a)\ge\|M^{-1/6}v_{\ge97}(a)\|^2-S^2,\qquad
 S^2=\sum_{j\ge97}\min(4,67M_j^{-1/3})|s_j|^2 $$
by the [actual root square](R150-finite-actual-physical-Robin-and-root-signed-flux.md). The true root independent mean is free here.

For nonzero $g$ subtract its physical raw even lift $W_v(t)=(1-t/\ell)_+g$, $\ell=89/10^7$, on precisely $1\le j\le96$, with all other components zero. The original collar contains this whole lift. The original bounds $\|A_{LL}\|<500,\ \|A_{HL}\|<11.5$ imply $\|AW\|\le501\|W\|$ and $\|W'-AW\|<337\|g\|$ by the [finite lift calculation](../notes/2026-11-29-R150-finite-true-Hankel-positive-energy-contract.md). The estimate controls the full $A W$, including its independent mean output. For $Y=X-W$ the cut, root odd and independent mean traces are unaltered. Integration of the complete signed identity, followed by Young's inequality only on its raw source term, gives
$$
 \tfrac12 E(Y)^2+\tfrac12\|O\|^2+\|M^{-1/6}v_{\ge97}(a)\|^2
 \le 2.411(\|f\|+337\|g\|)^2+\tfrac12\|I\|^2+32h|m_b|^2+S^2 . \tag{3}
$$
Indeed $2q^2/.83<2.411$. If $f=g=0$ no source Young is needed, so that the left coefficient of $E(Y)^2$ improves from $1/2$ to $1$. In particular $\|O\|\le\|I\|$ with $s=m_b=0$.

For existence project the equation onto $1\le j\le N$ and the independent mean, $N\ge97$. The orthogonal projection commutes with $Q$; hence its compressed symmetric derivative is exactly the compression of the full form (including every physical low/high/mean cross term retained inside this Galerkin system). Each finite linear ODE has $2N+1$ unknown initial values and $2N+1$ linear conditions: $N$ incoming root conditions, $N$ cut conditions and the independent cut mean. The homogeneous estimate (3) proves linear injectivity, hence the inhomogeneous finite problem is onto. The projected root and cut data and ordinary sources have uniform bounds in (3); bounded weak limits give a body field, outgoing cut trace and weighted free root trace. Each fixed angular coordinate has bounded radial $H^1$: the true derivative has bandwidth at most192, and the physical mean row reads only through 96. Testing the projected equations in each such coordinate identifies the limit and its actual endpoints. The explicit root relation and both cut identities pass to the limit. This constructs a distributional finite-energy solution also for ordinary $L^2$ sources. The independent root mean and all 96 finite root odd coordinates are genuine ordinary traces.

Uniqueness and (3) for the full solution follow by applying a slow, even Fourier cutoff, equal to one up to $N$ and zero above $2N$, to a finite-energy solution with these traces. The angular principal commutes. The drift commutator has entry factor $4j(\chi_N(k)-\chi_N(j))$ with $|k-j|\le192$ and hence is uniformly bounded on raw $L^2$, vanishes on each fixed trigonometric polynomial for all large $N$, and converges strongly to zero. The bounded lower-order commutators converge strongly as well. The cut flux converges from the specified $L^2$ cut traces and the root flux from its paired weighted traces. Indeed $u_j(a)=M_j^{-1/3}v_j(a)-M_j^{-1/6}W_j^{1/2}s_j$ with $W_j\le\min(4,67M_j^{-1/3})$. The finite mean and low root coordinates present no limiting issue. Lower semicontinuity gives (3) and uniqueness for the physical equation, independently of the Galerkin subsequence. This argument uses the continuous original collar; separate physical body jumps away from it retain their original coordinates.

## The actual near-identity low Cauchy transmission

Take differences of two solutions with the same source, $g$, $s$ and $I_{\ge97}$. Set $T=(I_{1:96},m_b)$, $X_a=(u_{1:96}(a),z(a))$ for these differences. Let $L=(u_{1:96},v_{1:96},z)$ and let $H$ contain the complete $j\ge97$ pairs. Then $v_{1:96}(a)=0$ and $\|L(a)\|=\|X_a\|$. The source-free form retains the full $E^2$ in (3), so
$$ \|H\|_{L^2_{r,\phi}}\le \sqrt{.5/2.315}\,\|T\|. \tag{4} $$
Here the very small $32h<.5$ is used on the true scalar cut mean, and the original signed diagonal on $j\ge97$ has minimum at least $2.315$.

All constants in the finite ODE $L'=A_{LL}L+A_{LH}H$ can be bounded from the true root budget. The complete $\|A_{LL}\|<500$ is the original collar block including the mean. For $A_{LH}$ the angular principal has zero cross term. Its mean-input rank is absent on high input and the physical mean output has no input above 96. In the drift a nonzero output with $j_{\rm out}\le96$ requires an input $j_{\rm in}\le96+192=288$ by the exact degree192 coefficient support. Multiplication has norm at most $11/500$ here. Thus the full lower, primitive and signed drift bounds give
$$ \|A_{LH}\|\le1.232276+.359852+4(288)(11/500)<27. \tag{5} $$
This is only a projection bound on a cross term; the unknown high field itself remains unbounded in angular frequency.

Variation of constants on the complete uncut collar, using (4)–(5), gives
$$
 \|L(b_*)-L(a)\|
 \le(e^{500h}-1)\|X_a\|+e^{500h}\sqrt h\,27\,\sqrt{.5/2.315}\,\|T\| . \tag{6}
$$
The map $D:(u,v,z)\mapsto(u+(1+b(b_*-a)/2)v,z)$ has norm at most $\sqrt{1+(1+4h)^2}<1.41424$. At the cut $D L(b_*)=T$ and at the root $D L(a)=X_a$. Since $e^{500h}<1.004511$ (for instance the positive Taylor series and its geometric tail), (6) gives
$$
 \|X_a-T\|\le .006380\,\|X_a\|+.053479\,\|T\|
 \le .06025\,\|T\|
$$
where the last inequality follows after substituting $\|X_a\|\le\|X_a-T\|+\|T\|$ in the first. This proves the stated norm bound on (2); $1/(1-.06025)<1.0642$. A compression to any common subset of its input and output coordinates preserves the same identity-difference bound. The rest of the cut data are kept fixed as affine inputs; every output on the omitted coordinates still comes from this same actual solution.

For the [positive high65 plus mean elimination](R150-finite-actual-coupled-high65-and-independent-mean-inverse.md), take the subset $1\le j\le64$ together with the independent mean in (2). The negative-side true Cauchy solution can supply its even root coordinates in $g$ and its odd/mean root coordinates in $X_a$. Subtract the affine contribution of all other prescribed data from this specified $X_a$, and invert the actual 65-coordinate transmission to determine $(I_{1:64},m_b)$. The reversal preserves the output on $65\le j\le96$, the unbounded high root trace, and the complete cut Robin/mean data of the unaltered positive body. If the root mean comes from the holonomy equation, it is this very same $z(a)$ coordinate that must be supplied. The operation eliminates the 65 corresponding collar cut inputs exactly given those root Cauchy data; the downstream body exterior, the remaining actual matching equations, and the full nonlinear construction still require their own solution.
