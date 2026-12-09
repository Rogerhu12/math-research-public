# The spherical trace of the genuine weight-two norm-one theta product and its conductor-dependent denominator

Use the original weight-two $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ definite table $W$ of [the three norm-one shells](2026-12-09-recovering-the-complete-native-ordinary-measure-from-three-norm-one-shells.md). Write $g=\sum a_N Q^N$ for the normalized newform of $E$. Take a sufficiently large split ordinary study prime $p$ on the fixed full old ray, shrinking that ray if necessary so that the rational $p$ is one on the fixed tame congruence group and all its old diamond characters. Put $\beta=p/\alpha$ for the nonunit root of $X^2-a_pX+p$. Let $\chi$ be nontrivial and purely wild of exact conductor $p^a$, so $a\ge2$. It is extended trivially across the tame units. Its square root $\xi$ is taken in its odd-order character group. In the true split marking form the series
$$
 F_\chi(Q)=\sum_{\substack{x,y\in\mathcal O_K\\p\nmid NxNy}}
  W(x,y)\,\xi(x/\bar x)\xi(y/\bar y)^{-1} Q^{Nx+Ny},
 \qquad
 P_a(\chi)=\sum_{u\in(\mathbf Z/p^a)^\times}\chi(u)f(v_{a,u}).
$$
This is a genuine weight-two cusp form. The old residue table expresses it as a sum of products of two binary weight-one theta series of finite ray characters: separate the old congruence classes, remove their fixed ideal content at old primes or partition into finitely many ideal-divisibility terms there, and take the finite Fourier decomposition on the resulting residue-unit groups. More explicitly, for a fixed class $x\bmod D$ use the ideal $(x,D)$, which is fixed by that class. Divide by its generator, thereby obtaining a primitive residue modulo $D/(x,D)$, with the corresponding fixed norm scaling and fixed character at $p$. The two prime ideals over $p$ are excluded from the norms of the residual ideals. Unit rotations in the fixed finite residue tables can be handled by summing the associates, giving precisely the finite ray characters of infinity type zero. At the split primes above $p$ the two local characters of each binary theta series are opposite primitive characters of odd order. They differ, so each inducing Hecke character differs from its conjugate, and its weight-one theta series is cuspidal. The level outside $p$ is fixed. At $p$ the level divides $p^{2a}$, its central unit character is trivial, and the Fricke operation at this full depth acts as $+1$ on the whole product.

Write $P_K$ for probability projection onto $\mathrm{GL}_2(\mathbf Z_p)$ on the modular-form side. With the tame normalization of $g$ one has
$$
 P_K F_\chi=\lambda_\chi\,g,\qquad
 \lambda_\chi=\frac{12P_a(\chi)}{(p+1)p^{2a}}\,
        \frac{\beta\alpha^a(\alpha-1)^2-\alpha\beta^a(\beta-1)^2}
             {\alpha-\beta}.                                        \tag{1}
$$
In particular, if $P_a(\chi)\ne0$, then
$$
            v_p(\lambda_\chi)=v_p(P_a(\chi))-(2a-1).                 \tag{2}
$$
The unnormalized coset trace restores exactly the factor $(p+1)p^{2a-1}$. Thus the coefficient of $g$ in that integral trace is a $p$-unit times the primitive toric sum $P_a(\chi)=\alpha^a\Theta_f(\chi)$. This does not identify the untraced coefficient at any prime-to-$p$ index with the traced one.

## Full mixed coefficients and the two good Frobenius roots

For $p\nmid M$ prime to $30$, consider the coefficient $c_{M,j}=[Q^{Mp^j}]F_\chi$. The comparison of the true two quaternion columns used in the three-shell calculation gives, for $j\ge a+1$,
$$
 c_{M,j+1}+(1-\beta)c_{M,j}-\beta c_{M,j-1}
      =12a_M\alpha^{j-a}(\alpha-1)P_a(\chi).                        \tag{3}
$$
Here the auxiliary norm $M$ is arbitrary; it need not be smaller than $p$. To verify this extension, fix only the primitive $p$-vertex of depth $j$ and sum the right ideals over the other local lattices of total index $M$. At each prime dividing $M$ use all lattices of the prescribed index, including the noncyclic ones. The spherical Hecke operators give $a_M f$ at that very vertex, and each ideal supplies its twelve generators. If a nonunit column in a mixed norm is removed to leave positive $p$-depth, the remaining generator once again has both columns units. If division removes the entire $p$-part, the remaining generator of norm $M$ can have an axis or a nonaxis column. Its contribution from the two lifts by $\pi^j,\bar\pi^j$ depends on that generator and on the selected unit columns, independently of $j\ge1$; the old table is fixed on the full ray. This whole depth-zero term cancels in the difference of consecutive shells, even when $M$ is large. On every remaining both-unit shell of depth at least $a$, the rational norm ratio $Nx/Ny=-1+Mp^j/Ny$ has trivial principal character modulo $p^a$. Terminal and parent can be counted at the character's exact finite level. The parent in $\Theta_f(\chi)$ at conductor $p^a$ has zero sum on each fiber, giving $\alpha^a\Theta_f(\chi)=P_a(\chi)$. These facts prove (3). If $(M,30)>1$ both sides vanish: $W$ is zero there and the curve has additive reduction at each of $2,3,5$.

The $c_{M,j}$ are totally real under the fixed embedding of the character values, by conjugating both coordinates or interchanging them in the old sum. The exact sum $P_a(\chi)$ is real as well, by the original $j$-symmetry of the terminal vertices taking $u$ to $-1/u$ with sign $+$, as in [the rotary comparison](2026-12-09-the-rotary-symmetry-and-the-single-horizontal-sphere-for-the-definite-quadratic-coefficient.md). Thus complex conjugation of (3) also gives its version with $\alpha,\beta$ exchanged. No interpolation across a nonordinary root is being assumed. Solving these two elementary recurrences gives, for $m\ge a$,
$$
 c_{M,m}=a_M(A\alpha^m+B\beta^m)+C_M(-1)^m,\qquad
 A=\frac{12P_a(\chi)\alpha^{1-a}(\alpha-1)}
           {(\alpha+1)(\alpha-\beta)},\quad
 B=\frac{12P_a(\chi)\beta^{1-a}(\beta-1)}
           {(\beta+1)(\beta-\alpha)} .                               \tag{4}
$$
For example substitution of the $\alpha^m$ term in (3) gives $(\alpha+1)(\alpha-\beta)\alpha^{j-1}$. The conjugate equation fixes the second coefficient. The remaining sequence satisfies both homogeneous recurrences and hence changes sign at every step. The roots are distinct for split $p$, of complex modulus $\sqrt p$, and neither equals $-1$.

## The actual local Fricke normalization

In the four-dimensional split norm space with quadratic form $Nx+Ny$, use self-dual local additive Haar for the unramified additive character. The associated Fourier pairing exchanges $x,\bar x$ and exchanges $y,\bar y$. On the four coordinate units the Schwartz factor has characters $\xi,\xi^{-1},\xi^{-1},\xi$ in that order. The one-dimensional transform for a primitive character $\eta$ on units is supported at the elements $p^{-a}u$, $u$ a unit, with value $p^{-a}\tau(\eta)\eta(u)^{-1}$ in one common Fourier convention. All signs of $-1$ are trivial here. The two Gauss sums of inverse characters multiply to $p^a$. Consequently the four-dimensional Fourier transform restricted to $p^{-a}$ times the original unit support is exactly $p^{-2a}$ times the original Schwartz factor at the unit argument. The two exchanges in the pairing restore the original order of the four characters. The Fourier index of the split quadratic space is one.

Compose Fourier transformation with the determinant-one Weil dilation $\operatorname{diag}(p^{-a},p^a)$, whose Schwartz multiplier has absolute-value factor $p^{2a}$ in dimension four. The resulting operation is the local Fricke matrix of level $p^{2a}$ up to the center and the sign already accounted for. Thus $F_\chi|W_{p^{2a}}=F_\chi$ in the original fixed old frame. At other places this is the local operator supported at $p$; transferring a rational central $p$-power in a classical slash description acts trivially on the specified tame ray. The upper unipotents of the maximal integral order act trivially on the integral Schwartz support, the integral diagonal unit action is trivial by the four opposite characters, and the lower unipotents with parameter in $p^{2a}\mathbf Z_p$ act trivially by the stated Fourier support. These also verify the $K_0(p^{2a})$ level in this normalization, with trivial $p$-central character.

Put $L=2a$. For the weight-two normalized slash operation, applying Fricke first and then $U_p^L$ sums the slash operators for the matrices
$$
 \begin{pmatrix}0&-1\\p^L&0\end{pmatrix}
 \begin{pmatrix}1&u\\0&p^L\end{pmatrix}
       =p^L\begin{pmatrix}0&-1\\1&u\end{pmatrix},
        \qquad u\bmod p^L .
$$
The central scalar acts trivially, each matrix on the right is integral of determinant one, and there are exactly $p^L$ terms. Probability averaging on the right over the maximal compact therefore gives
$$
             P_K\bigl((F_\chi|W_{p^L})|U_p^L\bigr)=p^L P_KF_\chi.   \tag{5}
$$
This is the explicit order of operations in (5); using the other order would not give the compact matrices displayed above.

## Computing the full projection

Let $Vg=g(Q^p)$, $g_\alpha=g-\beta Vg$ and $g_\beta=g-\alpha Vg$. Their coefficients at $Mp^j$ for $p\nmid M$ are $a_M\alpha^j$ and $a_M\beta^j$, respectively. Since $L\ge a$, (4) on all indices proves
$$
 U_p^L F_\chi=A\alpha^L g_\alpha+B\beta^L g_\beta+G,\qquad U_pG=-G.
$$
The form $G$ is cuspidal. It has zero maximal-compact projection. Indeed in a representation admitting a spherical vector the spectrum of $U_p$ on a $K_0(p^L)$-fixed old space consists of its two Frobenius roots and possibly zero, by the usual two-dimensional stabilization and the shifts $V^j$. At weight two both good cuspidal roots have complex modulus $\sqrt p$, and cannot be $-1$. Decomposing the ambient finite-dimensional cusp space into its irreducible automorphic constituents proves $P_KG=0$, without requiring a global newspace at the varying prime to be empty.

For the original spherical vector the unit-normalized translate is $pVg$. Its probability compact projection is $s_p g$ with $s_p=(\alpha+\beta)/(p+1)$, by the spherical adjacency relation. Thus $P_K g_\alpha=(1-s_p/\alpha)g$ and $P_K g_\beta=(1-s_p/\beta)g$. Inserting these scalars in (5) gives
$$
 p^L\lambda_\chi=A\alpha^L(1-s_p/\alpha)+B\beta^L(1-s_p/\beta).
$$
Use $1-s_p/\alpha=\beta(\alpha-1)(\alpha+1)/((p+1)\alpha)$ and the conjugate equality to obtain (1). In the marked ordinary valuation the two numerator terms in (1) have valuations one and $a$ when $P_a$ is factored out: $\alpha-1$ is a unit by the rational three-torsion argument from the three-shell comparison, and $\beta-1,\alpha-\beta$ are units. Since $a\ge2$ this proves (2).

For instance the original untraced nineteenth coefficient is exactly
$$
 [Q^{19}]F_\chi=72W(\delta,4)
       \left(1-\tfrac12\bigl(\chi(\gamma_7)+\chi(\gamma_7)^{-1}\bigr)\right),
   \qquad \gamma_7=\langle\lambda_7/\bar\lambda_7\rangle^{1/2}.
$$
The equality uses the two complete norm partitions, simultaneous conjugation, and interchange. At the same index the probability-projected coefficient is $a_{19}\lambda_\chi=-7\lambda_\chi$. The genuine unnormalized trace multiplies it by $(p+1)p^{2a-1}$. Thus there is no uniform integral probability projection across the wild tower. The fixed untraced coefficient supplies an exact second-order norm-one reading. To infer the order of $\Theta_f$ from it one still needs control of the nonspherical contribution before averaging, or an independent evaluation of the traced coefficient; the growing power of $p$ in (2) cannot be discarded.