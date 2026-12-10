# An integral original j from every odd Cartan character at a full quartic own prime

Date: 2026-12-10. Status: proved; the central-value hypotheses below are retained.

Let $E/\mathbb Q$ have full nonsplit-normalizer image at $p>37$, quotient field $K$, and additive potentially supersingular own reduction of defect four with full inertia $C=\mathbb F_{p^2}^{\times}$. Thus $p\equiv3\bmod4$, as the special fiber with $j=1728$ is supersingular. Write $T=C/\mathbb F_p^\times,\ n=p+1,\ D=|\operatorname{disc} K|$. Fix a generator $\xi$ of the complex character group of $T$, and let $\delta=\xi^{n/2}$, the quadratic character. For each odd $s\bmod n$, let $\phi_s=\xi^s$, $\Xi_s=\phi_s\circ \rho|_{G_K}$, and $a_s$ its exact prime-to-$p$ ring conductor.

**Theorem.** Suppose each $s$ with $\operatorname{ord}(\phi_s)>4$ satisfies at least one of the following two inequalities (the choice can depend on $a=a_s$). Put $M=Da^2,\ a_D=\prod_{l\mid D}l^{v_l(a)},\ a_0=a/a_D,\ h=h(\mathcal O_a),\ u_a=|\mathcal O_a^\times|/2,\ L_a=\prod_{l\mid a}(1-\chi_K(l)/l)^{-1},\ T_0(M)=\max_{1\le m<M}\tau(m)$. The inequalities are

$$
 p\ge M,\qquad\text{or}\qquad
 p>\frac{u_a a_D^2\,4^{\omega(D)}16^{\omega(a_0)}T_0(M)^2 M}{h L_a^2}.                 \tag{1}

$$
Then $j(E)\in\mathbb Z$.

For $p\equiv7\bmod12$ all $a_s$ are identical. This is just the matching order-two prime-to-$p$ conductor. For $p\equiv11\bmod12$ there are at most two conductors: the order-two conductor $a_2$, and $a_2a_3$, where the coprime factor $a_3$ records all nontrivial projective order-three inertia over $K$ outside $p$, with its actual ring-conductor exponents. In particular $p\ge D(a_2a_3)^2$ suffices in all cases, with $a_3=1$ when there are no such places. The proof also applies whenever the nonzero rank-zero quotients of §1 are available for all these characters by another argument. It concerns the original rational elliptic curve. It gives no exclusion for integral $j$ by itself.

## 1. The complete family of actual quotients and its integral differentials

Full own inertia gives the actual fundamental-character exponent $B=1+n/2\bmod n$ at defect four, in the orientation with leading sign $+1$ (R1743 §7). The other embedding exchanges inverse characters. The matched local finite cuspidal parameter is thus

$$
 \theta_s=\phi_s^B=\phi_s\delta .

$$
Every odd character index has order divisible by four. For order greater than four, neither $\phi_s$ nor $\phi_s^{-1}$ is $\theta_s^{\pm1}$: an equality in the second case would give $\phi_s^2=\delta$. The character of $R_{\theta_s}|_T$ is the regular character minus $\theta_s,\theta_s^{-1}$; hence it contains the actual conjugate pair of $\phi_s$-lines. For order exactly four, $\phi_s^{-1}=\theta_s$, so the projector onto the $\phi_s$-line inside the finite representation $R_{\theta_s}$ is identically zero. Both the ordinary character identity and its reduction at every $q\nmid p(p^2-1)$ give that zero row without a rank-zero quotient. When $8\mid n$ no such small order occurs. Multiplying by $\delta$ permutes the odd-index characters, so the list of $\theta_s$ is exactly all of them.

For clarity, the full-inertia rank-zero argument applies without primitivity: $\Omega_s=\Xi_s^{-1}$ is trivial on rational idèles by the transfer $c\mapsto c^{1+p}$, with the same central norm on the square of an outside element. Its full component at inert $p$ has unit restriction $\theta_s$ and value one on $p$. Away from $p$ the projective inertia over $K$ is cyclic of order $1,2,3$. Raising a faithful character to any odd $s$ preserves the order-two restriction; an order-three restriction is preserved exactly when $3\nmid s$, with its conductor unchanged there. For $3\nmid n$ the latter type is absent. These statements include ramified and split quadratic primes. The norm conductor is $p^2a_s^2$ by the even conductor-exponent calculation at ramified primes. Thus the matched Pi stable identity, or the positive main term and explicitly bounded R213 (213.8,14) regular contribution in (1), gives a nonzero central value for some level-$p^2$ newform with local finite type $R_{\theta_s}$. For each actual quotient used, its order exceeding four excludes the CM boundary. The Artin image of $\operatorname{Ind}\Xi_s$ is dihedral, with a rotation of order greater than two and a reflection already over the index-at-most-two inner-twist kernel (the latter field is unramified away from $p$ and differs from $K$). The actual Hecke/normalizer quotient on every branch is nonzero and has finite rational points by the full-inertia proof and R172 §§2–7. These inputs are applied separately for each $s$; a common newform for distinct $s$ is unnecessary.

Suppose $q$ is a true pole. The nonsplit-normalizer Tate condition yields $q\ne p,\ q\equiv\pm1\bmod p,\ q>p+1$. The same original branch, neighboring cusp, and residue embedding are retained throughout. Over an adequate unramified residue coefficient extension fix its primitive additive character $\lambda$ of $\mathbb F_p$ and fixed nonzero frequency $a\in\mathbb F_p^\times$ (after this paragraph $a$ denotes the frequency). In particular $q\nmid 2p(p^2-1)$. A scalar quadratic twist at the pole is invisible on the signed modular curve; in the full marking field the ramification index at $q$ is at most two, also $<q-1$. Cusp torsion and the finite rational image force the original point and the cusp to have equal images in the rank-zero quotient by torsion-freeness of the good formal group. Consequently their distinction at a finite $j$ requires the vanishing of every selected first-order row in the residue field (R72 §§7–9, R169 §§5–7). The integral differentials used here are the finite projectors $e_{\phi_s}P_b\Omega_f$ formed from genuine modular pullbacks of the normalized $f$, with $p(p+1)$ invertible. The normalized vector has first coefficient one; R169 (169.8–18), or R181 (181.10), places these sections in the cotangent lattice of the actual optimal quotient using saturation. This argument makes no integrality assumption on a rational Hecke idempotent at $q$.

## 2. Vanishing of all physical odd-character rows

Write $k=\mathbb F_{p^2}=\mathbb F_p(\tau)$, $\tau^2=z$ nonsquare. Use $c_t=[t+\tau]\in T$ for $t\in\mathbb F_p$ and $c_\infty=1$. Define

$$
 S(y)=\sum_{t\in\mathbb F_p}\delta(c_t)\lambda(ty),\qquad
 H=\{\eta\in k^\times:N\eta=1\}.

$$
All subsequent scalar identities may be read in an algebraic closure of the same residue field. Roots of order $n$ and $p$ keep their orders. R174 (174.9–12) gives the exact row in the integral Kirillov basis for any multiplicative ratio $\theta/\phi$; here the ratio is $\delta=\delta^{-1}$. Explicitly, for every $b\in\mathbb F_p^\times$ the row vanishing is

$$
 \sum_{Nw=ab}\theta_s(w)\lambda(-\operatorname{Tr}(\tau w))
          S\!\left(N(w-a)/a\right)=p\,{\bf1}_{a=b}.                            \tag{2}

$$
For order four the left side minus the right side is zero by the absent Cartan line in §1. The finite Kirillov formula for that zero matrix is still valid: every nontrivial unipotent character has multiplicity one in the full $\mathrm{PGL}_2$ representation irrespective of its restriction to $\mathrm{PSL}_2$, and the Weyl kernel follows from its character table. Indeed the Weyl coefficient at indices $r,b$ is
$-p^{-1}\sum_{N\beta=rb}\theta_s(\beta)\lambda(-\operatorname{Tr}\beta)$.
In $c_t=u_t d_{t^2-z}w_0u_t$, substitute $\beta=(t+\tau)w$.
The torus weights leave $\delta(c_t)\theta_s(w)$ and the remaining coefficient of $t$ is $a+b-\operatorname{Tr}w=N(w-a)/a$. The identity torus element supplies the displayed diagonal term. This argument uses the whole fixed row, including all $b$, and never changes $a$.

Define on $k$

$$
 F(w)={\bf1}_{w=a}-p^{-1}\lambda(-\operatorname{Tr}(\tau w))S(N(w-a)/a).

$$
Thus on each nonzero norm shell every Fourier sum $\sum_{Nw=ab}\theta_s(w) F(w)$ vanishes. Here $\theta_s(a)=1$, since it is trivial on rational scalars. The restriction of a character of $T$ of index $u$ to $H$ has index $-2u\bmod n$ with compatible generators: for a generator $g$ of $k^\times$, the generator $g^{p-1}$ of $H$ maps to $[g]^{-2}$. As $u$ ranges over all odd indices, these are precisely the characters of $H$ having index $2\bmod4$. A choice of origin on the norm shell just multiplies its Fourier sum by a unit. Let $i\in H$ have order four, so $i^2=-1$. The rotation operator $1+[-1]-[i]-[-i]$ has eigenvalue four on precisely those indices and zero on every other. Fourier inversion on $H$ gives

$$
 F(w)+F(-w)-F(iw)-F(-iw)=0 \quad(w\in k).                                    \tag{3}

$$
At $w=0$ the equality is automatic; no Steinberg or missing scalar-frequency condition was added.

## 3. Weil normalization and the four displacements

We give the normalization to fix the missing character of the nonsplit Weil torus. Use the $p$-dimensional module with basis $e_j,\ j\in\mathbb F_p$, and the R177 operators

$$
 X_0e_j=e_{j+1},\quad Y_0e_j=\lambda(-4zj/a)e_j,\quad
 D_{x+y\tau}=\lambda(-2zxy/a)X_0^xY_0^y,\quad R e_j=e_{-j}.

$$
These are a basis of the matrix algebra, with $D_uD_v=\lambda(-\operatorname{Tr}(\tau u\bar v)/a)D_{u+v}$. Set $K_\infty=1$,

$$
 K_t=-p^{-1}\sum_{v\in k}\lambda(tNv/a)D_v .

$$
The anisotropic quadratic Gauss sum is $-p$, so $K_tK_s=K_{(ts+z)/(t+s)}$ for $t+s\ne0$ and $K_tK_{-t}=1$, as checked in R177 (177.8–9). Thus these matrices form a genuine representation of $T$, without a projective multiplier. They have trace $-1$ at every finite $t$ and trace $p$ at $1$. In this normalization the representation of $T$ is regular minus **trivial**. Each nontrivial eigenspace is one-dimensional after reduction as well: its integral idempotent splits the lattice over an unramified extension with the requisite roots, preserving the characteristic-zero rank. The eigenspace for the trivial character is zero. Also $K_0=-R$. Direct coefficient comparison in the product of two Weyl operators gives

$$
 K_tD_vK_t^{-1}=D_{\nu_t v},\qquad \nu_t=(t-\tau)/(t+\tau).

$$
Indeed the linear terms in the $D_w$ coefficients in $K_tD_v$ and $D_{\nu_t v}K_t$ agree because
$(t+\tau)\bar v=(t-\tau)\overline{\nu_t v}$.
The map $T\to H,\ c\mapsto\bar c/c$, is an isomorphism.

Let $\Pi=n^{-1}\sum_{c\in T}\delta(c)K_c$, a rank-one projector, and $c_i\in T$ characterized by $\bar c_i/c_i=i$. The coefficient of $D_w$ in $\Pi D_a$ is $F(w)/n$ by the displayed multiplication rule. Since $\Pi$ commutes with every $K_c$, rotating the coefficient index of this entire product replaces $D_a$ by $D_{\nu_c a}$. Equation (3) now gives the actual matrix identity

$$
 \Pi Q=0,\qquad Q=D_a+D_{-a}-D_{ia}-D_{-ia}.                                  \tag{4}

$$

## 4. The four-displacement operator has no torus eigenvector in its left kernel

The argument works over the chosen residue field, without complex positivity. Suppose that a nonzero row $r$ of $\Pi$ satisfies $rQ=0$. For every $c\in T$ it satisfies $rK_c=\delta(c)r$. Set $v=a,\ u=ia,\ v_1=(v+u)/2,\ v_2=(v-u)/2$ in $k$, and $A=D_{v_1}, B=D_{v_2}$. These have order $p$, with $AB=\omega BA$ for a primitive $p$-th root $\omega$, since $v_1,v_2$ are linearly independent and the alternating pairing is nondegenerate. For $h,j\in\mathbb F_p$,

$$
 D_{h v_1+j v_2}=\omega^{-hj/2}A^h B^j.

$$
Choose a nonzero $A$-fixed vector $f_0$ and $f_j=B^j f_0$. Such a vector exists: $A$ is diagonalizable and $B$ cycles the eigenvalues by $\omega$. The $p$ vectors are a basis, $Af_j=\omega^jf_j,\ Bf_j=f_{j+1}$. Use the notation $[x]=\omega^x-\omega^{-x}$ for $x\in\mathbb F_p$.

Since $v=v_1+v_2,\ u=v_1-v_2$, the preceding Weyl multipliers give, with no scalar ambiguity,

$$
 Q f_j=[j+1/2]\,f_{j+1}-[j-1/2]\,f_{j-1}.

$$
Put $r_j=r(f_j)$, $m=(p-1)/2$. The recurrence is

$$
 [j+1/2]r_{j+1}=[j-1/2]r_{j-1}.                                              \tag{5}

$$
The bracket vanishes precisely at zero. At $j=1/2$ and $-1/2$ this forces $r_{3/2}=r_{-3/2}=0$. In the cyclic progression with step two all other edges have two nonzero coefficients. Thus the support of a nonzero solution is exactly

$$
 I=\{1/2+2h:0\le h\le m\},\qquad
 I^c=\{3/2+2h:0\le h<m\}.

$$
Indeed the allowed chain starts at $1/2$ and ends at $-1/2$; the complementary chain starts at $3/2$ and ends at $-3/2$, where the forced zeros propagate. Along the first chain the ratio of its second coordinate to its first, by $j=3/2$ in (5), is

$$
 r_{5/2}/r_{1/2}=1/(\omega+\omega^{-1}).                                      \tag{6}

$$

The torus eigenvector property makes the support just obtained hold in every rotated basis $K_cf_j$, with the very same set $I$ of eigenvalue labels $j$. We compare two rotations. As $v_2=-iv_1$, for any $\alpha,\beta\in\mathbb F_p$ with $\alpha^2+\beta^2=1$, rotation by $\alpha-i\beta\in H$ transforms $A$ to

$$
 A' =D_{\alpha v_1+\beta v_2}
     =\omega^{-\alpha\beta/2}A^\alpha B^\beta .

$$
Choose $\alpha\beta\ne0$; there are such choices since $H$ has $p+1>4$ elements. For $\beta\ne0$, its eigenvector for eigenvalue $\omega^k$ can be written

$$
 f'_k=\sum_{j\in\mathbb F_p}\omega^{\,\alpha j^2/(2\beta)-kj/\beta} f_j.

$$
Substitution using $Af_j=\omega^j f_j,\ Bf_j=f_{j+1}$ gives $A'f'_k=\omega^k f'_k$. This eigenspace is one-dimensional and generated equally by the corresponding $K_cf_k$. In particular $r(f'_k)=0$ at each $k\in I^c$.

For $j(h)=1/2+2h$, form

$$
 P_{\alpha,\beta}(T)=\sum_{h=0}^m r_{j(h)}\,\omega^{\alpha j(h)^2/(2\beta)}T^h .

$$
It has nonzero constant and leading coefficients. The vanishing at $k\in I^c$ says that its roots include all $m$ distinct values $\omega^{-2k/\beta}$. These are its complete roots because its degree is $m$. Thus its linear-to-constant coefficient ratio equals minus the sum of their inverses. In the indicated consecutive set one obtains exactly

$$
 -\sum_{k\in I^c}\omega^{2k/\beta}
 =-\omega^{3/\beta}\frac{1-\omega^{4m/\beta}}{1-\omega^{4/\beta}}
 =\frac1{\omega^{1/\beta}+\omega^{-1/\beta}}.

$$
Here $4m\equiv-2\bmod p$; all denominators are nonzero. On the other hand (6) and $j(1)^2-j(0)^2=6$ give this same ratio as

$$
 \frac{\omega^{3\alpha/\beta}}{\omega+\omega^{-1}}.

$$
The two torus rotations $(\alpha,\beta)$ and $(-\alpha,\beta)$ therefore give $\omega^{6\alpha/\beta}=1$, impossible for $p>3$ and $\alpha\beta\ne0$. This proves that no torus eigenvector can belong to the left kernel of $Q$. In particular it contradicts (4) for the nonzero row space of $\Pi$. Thus the true pole is excluded for both quartic congruence classes modulo eight.

The local finite-type calculation uses [R169](R169-cuspidal-whittaker-lattices-and-the-specified-cusp-row.md), [R174](R174-cuspidal-norm-kernel-and-cubic-fourier-functions.md), [R177](R177-weil-parity-obstruction-and-complete-cuspidal-row-ideals.md), and [R181](R181-all-cuspidal-orders-integral-rows-and-the-order-four-cm-boundary.md). The matched central values use Qinghua Pi, *Central values of twisted base change L-functions associated to Hilbert modular forms*, Theorem 1.1 ([journal DOI](https://doi.org/10.1016/j.jnt.2018.03.005)), together with [R213](R213-actual-depth-zero-uniform-central-nonvanishing.md) and [the full-inertia argument](R2119-a-rank-zero-quotient-on-the-full-cartan-inertia-twist-using-only-the-matching-additive-primes.md).
