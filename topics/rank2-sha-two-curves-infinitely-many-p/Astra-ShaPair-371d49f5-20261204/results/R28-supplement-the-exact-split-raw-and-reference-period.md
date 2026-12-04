# R28 supplement — The exact split raw and one-sided reference period

**Status: proved, intermediate result.** The identities below retain the original marked inputs. They do not establish the required low-degree nonvanishing or the original usual-Selmer upper bound.


Work at a strong prime $Q$, with $F=\mathbf Q_Q$, $O=\mathbf Z_Q$, $K=\mathrm{GL}_2(O)$, $v(Q)=1$ and $|Q|=Q^{-1}$. Give $O^\times$ and $K$ volume one. Both marked numerator vectors are translated by $h=\left(\begin{smallmatrix}Q&1\\0&1\end{smallmatrix}\right)$. Their Shimizu Schwartz kernel is the characteristic function of $hM_2(O)h^{-1}$, with the unramified similitude indicator $1_{O^\times}$ in the extended Weil model. Keep the actual tests at all other places.

Write $\pi_{A,Q}=\operatorname{Ind}(\mu,\mu^{-1})$ in normalized unitary induction, fixing this ordering. Its spherical section $f^\circ$ has value 1 on $K$. Put $H=\mu(Q)Q^{-1/2}$. For $a(y)=\operatorname{diag}(y,1)$,
$f^\circ(a(y))=\mu(y)|y|^{1/2}=H^{v(y)}$.
In algebraic normalization $H=\alpha_{A,Q}/Q$ for the corresponding weight-two root. Thus $H^2\equiv-1\bmod p$: the Gaussian factor at either chosen prime is $-1\bmod p$, the square of its quartic factor equals $\chi_5(Q)=-1$, and $Q\equiv1\bmod p$.

Use opposite additive characters for the two binary Whittaker models. A local trilinear functional is the $ZN\backslash\mathrm{GL}_2(F)$ quotient integral

$$
 Z(f,W_1,W_2)=\int_K\int_{F^\times}f(a(y)k)W_1(a(y)k)W_2(a(y)k)|y|^{-1}\,d^\times y\,dk .
$$

It spans the local Hom by multiplicity one once (3) below shows it is nonzero. For a coupled test sum its values over any binary tensor decomposition.

**Actual kernel.** The spherical matrix lattice is diagonal-$K$-invariant in the split unramified Weil representation. For $\mathrm{SL}_2(O)$ this follows from integrality of the determinant form, self-duality of the lattice and unit scaling. For $\operatorname{diag}(u,1)$ with $u\in O^\times$, the extended model scales the matrix and the similitude coordinate by units (CFJ, proof of Lemma 2.3). Alternatively decompose $K=a(O^\times)\operatorname{SL}_2(O)$ in the quotient integral and absorb $a(u)$ into $a(y)$ by $y\mapsto yu$. This leaves the normalized integral over $\operatorname{SL}_2(O)$ alone and needs only the fixed-similitude invariance. The orthogonal translate $(h,h)$ commutes with this action. CFJ Lemma 2.1 identifies the diagonal action with the binary action on the whole coupled tensor. Its sum of products of Whittaker functions can therefore be evaluated at $k=1$. Inverse determinant twists in the two legs cancel pointwise.

BDP Proposition 4.24 (4.5.2) gives a binary Whittaker integral over the norm-one torus, with unit volume for its units. In coordinates $q_1=u_1u_2,\ q_2=-v_1v_2$, choose $(1,1)$ for each split plane. Its norm is $1$ for the positive additive convention and $-1$ for the negative one. Thus at $a(y)$ one has $u_1u_2=v_1v_2=y$. Both Whittakers supply $|y|^{1/2}$, cancelling the measure factor. The involution on the Schwartz argument can invert both split characters in a conjugate convention. Using left $a(-1)$ instead for the second additive sign introduces at most its character on $-1$. The fixed characters are unramified here and the horizontal characters have odd order, hence this value is 1.

The matrix is rank one. Substitute

$$
 x=\begin{pmatrix}u_1&v_1\\v_2&u_2\end{pmatrix}
       = t \binom{1}{z^{-1}}(1,w^{-1}),\qquad y=t^2/(wz).
$$

The inverse is $t=u_1,\ w=t/v_1,\ z=tv_1/y$. The exponent matrix has determinant of absolute value 1, so this preserves the product multiplicative Haar measure including its unit factors. Write the binary characters on the split axes as $(r_1,r_1^{-1})$ and $(s_1,s_1^{-1})$, before reciprocal determinant twists. On $x$ they give $(r_1/s_1)(w)(r_1s_1)(z)$. Their unit restrictions are from the two *original* characters, namely $\xi_b^{-1}$ and $\xi_a^{-1}$ under $r^{-1}s=\xi_b,\ rs=\xi_a^{-1}$.

The column of $h^{-1}xh$ is proportional to $((1-z^{-1})/Q,z^{-1})^t$, and its row is $(Q,1+w^{-1})$. Thus the only condition is $v(t)+L(z)+R(w)\ge0$, where

$$
 L(z)=\min\{v(1-z^{-1})-1,-v(z)\},\qquad R(w)=\min\{1,v(1+w^{-1})\}.
$$

Summing $H^{2v(t)-v(w)-v(z)}$ on the $t$-annuli gives

$$
 \frac{1}{1-H^2}\int_{F^\times}(r_1/s_1)(w)H^{-v(w)-2R(w)}d^\times w
       \int_{F^\times}(r_1s_1)(z)H^{-v(z)-2L(z)}d^\times z.       \tag{1}
$$

Every annulus has mass one. Absolute convergence follows from $|H|=Q^{-1/2}<1$; off the units the two displayed exponents are $|v(w)|$ and $|v(z)|+2$. For nontrivial $\gamma_a,\gamma_b$ all nonunit annuli in both integrals vanish by their respective unit characters. On units, $R=1$ at $-1+QO$ and zero elsewhere; $L=0$ at $1+QO$ and $-1$ elsewhere. Each distinguished residue class has mass $1/(Q-1)$. The two unit integrals are $(H^{-2}-1)/(Q-1)$ and $(1-H^2)/(Q-1)$. Consequently

$$
                (Q-1)^2 Z_{\rm orig}=H^{-2}-1.                    \tag{2}
$$

This is an unsquared $p$-adic unit, including its sign in the stated coordinates.

**Reference.** Make the inverse determinant twists on the two binary factors as in the relative projector supplement. The dominant form has local inertia $(\nu^2,1)$. Use its normalized newvector, or its $U_Q$-stabilization on the same unramified axis at $\nu=1$. Its Whittaker function equals 1 on $a(O^\times)$. For the second form use complete $Q$-depletion, omitting all Gaussian ideals divisible by either prime over $Q$: its Whittaker section on $a(y)$ is $1_{O^\times}(y)$. If both inducing characters are unramified this is the two-root depletion; with one ramified it is the single-root depletion to level $Q^2$; with two ramified it is the newvector itself. At $K_0(Q^2)$ the two vectors transform by inverse nebentypes on the lower-right corner. The Fourier series of both choices are integral throughout the finite character family; in the first only one Gaussian prime is omitted.

For the $A$-leg choose the section of the same induced representation supported on $B K_0(Q^2)$, of value 1 on $K_0(Q^2)$. Set $g_j=\operatorname{diag}(Q^{-j},1)$, $v_j=(\mu(Q)^{-j}Q^{j/2})^{-1}\pi(g_j)f^\circ$, and $D=Q\mu(Q)^{-2}=H^{-2}$. Using the minimum of the valuations of the lower row in Iwasawa decomposition gives $v_j(k)=D^{-\max(0,j-v(k_{21}))}$. Hence the exact required oldvector is

$$
                      f^{\rm ref}=(v_2-D^{-1}v_1)/(1-D^{-1}).
$$

The denominator is a $p$-unit. In $Z$ the $K$-support and the cancelling nebentypes leave $K_0(Q^2)$; the second Whittaker leaves $y\in O^\times$, where both Whittakers are 1. Thus for every character pair,

$$
                 Z_{\rm ref}=1/[Q(Q+1)].                           \tag{3}
$$

The normalized trace on the correct nebentype from $\Gamma_0(Q^2)$ to the one-sided $\Gamma_0(Q)$ has index $Q$, a $p$-unit. Equations (2) and (3) use the *same* local Rankin functional, so their ratio requires no local choice of square root of an Ichino value.

**Global normalization and the exceptional axes.** In the finite sum of marked Shimizu data keep all archimedean and all other finite vectors and replace only the vector at $Q$ by (3). The global trilinear period with any fixed outside data is zero or a scalar multiple of this same local $Z$ on the $Q$-test space, by its one-dimensional Hom. No division by a global period is needed. For both original $\gamma_a,\gamma_b$ nontrivial the unsquared identity yields

$$
 \overline{\Theta_{F_a,m}(\gamma_a)}\Theta_{F_b,m}(\gamma_b)
     =C_{p,m}\,Q(Q+1)(H^{-2}-1)\,
                       {\rm Per}^{\rm ref}_Q(\gamma_a,\gamma_b).   \tag{4}
$$

The reference is the *unnormalized* global triple period with the same finite sum of tests outside $Q$. Use CFJ's global mutually compatible Haar measures. The scalar $C_{p,m}$ only records the conversion from the global toric-period convention to the original R14 jet coordinates and the chosen fixed Shimizu preimage; it is independent of $Q,\gamma_a,\gamma_b$. R14's two raw sums are exactly $Q-1$ times their respective normalized toric integrals. The source square and both fixed archimedean tangents are unchanged. Shimizu sends the two translates of a fixed tensor through a fixed preimage, spherical at every good auxiliary before translation. BDP's binary Whittaker normalization contains the fixed class number $h_I=1$; the norm-one unit volumes are the ones used above. With a translated choice of either origin one must also translate the corresponding group-ring variable.

The outside functional depends on $r,s$. In particular at a fixed old split prime it can contain the unramified value of either horizontal character. For each fixed pair and each outside tensor, the same scalar $c(r,s,\Phi^Q)$, possibly zero, multiplies $Z_{\rm orig}$ and $Z_{\rm ref}$. Cross-multiplying (2) and (3) retains this scalar on both sides, so all such varying old-place values remain inside ${\rm Per}_Q^{\rm ref}$. They never enter the character-independent conversion $C_{p,m}$.

For two elements independently known to lie in $\mathcal O[P^2]$, agreement where both original characters are nontrivial puts the difference in $(N_1,N_2)$, with $N_i$ the two coordinate norms. If $D(u,v)$ is its coefficient matrix, Fourier support on the two axes implies $D(u,v)=D(u,0)+D(0,v)-D(0,0)$; the right side is an integral decomposition. In characteristic $p$ each norm has degree $|P|-1$ in its own augmentation variable, so neither contributes to $(2,2)$ for $p\ge7$. More generally for $|P|=p^M$ its coefficients through degree $p-2$ are divisible by $p^M$. In characteristic zero multiplying by $(s_a-1)(s_b-1)$ also kills both exceptional axes exactly.

On the nontrivial one-sided component the diamond-compatible holomorphic reference test allows the relative projector to read the normalized scalar by the $q^1$-coefficient of the selected primitive form, with the contragredient character on the dual vector. At $\nu=1$ the selected old $U_Q$-line need not be Petersson-orthogonal to the other old line. In a comparison via $q^1$, exclude this third axis $\gamma_a\gamma_b=1$ together with the two original axes. The absolute-norm supplement gives the common-level primitive theta norm at every character and proves its three-axis annihilator lemma for independently integral expressions, protecting bidegree $(2,2)$ when $p\ge11$. Identifying an independently constructed BSV regulator or proving this bidegree nonzero requires additional input.

Primary sources include [BDP, Proposition 4.24 (4.5.2)](https://www.math.mcgill.ca/darmon/pub/Articles/Research/51.BDP1/paper.pdf) and [Cai–Fan–Jiang, Lemmas 2.1 and 2.3, Theorem 3.2](https://arxiv.org/pdf/2310.02801). R14 proves the precise comparison with the two original raw counts.

## Related proofs in this result

- [R28 — The two original marked periods in one Shimizu pullback](R28-the-two-original-marked-periods-in-one-shimizu-pullback.md).
- [R28 supplement — Ordinary factor and integral one-sided CM projector](R28-supplement-ordinary-factor-and-integral-one-sided-projector.md).
- [R28 supplement — The exact split raw and one-sided reference period](R28-supplement-the-exact-split-raw-and-reference-period.md).
- [R28 supplement — The dominant Petersson norm on the full finite ray](R28-supplement-the-dominant-petersson-norm-on-the-full-finite-ray.md).
- [R29: original coordinates and their fixed conjugate phase](R29-the-undepleted-central-robert-grid-and-the-true-point-coordinate.md).
