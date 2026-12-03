# R34 — The signed weight-one period is a unit in the local ring of the weight curve

**Proved intermediate result.** This result concerns the same ordinary cuspidal symbol and its Katz comparison; the original two-curve infinite-prime claim is not proved here.

Let $\ell=73,137,\ I=\mathbf Q(i),\ J=\mathbf Q(\sqrt{-\ell})$, $d=|D_J|$, $N=4\ell^2$. Use the weight-one newform and its irreducible image $D_4$ of order eight from [R23](https://github.com/Rogerhu12/math-research-public/commit/60c47f64f85292a9122212888a009a92c5aecff4) and [R28](https://github.com/Rogerhu12/math-research-public/commit/29d1ce738f6f3946fcb3e6b127e0e5c79afcabd1). Take any sufficiently large odd $p\nmid N$ inert in $I$ with $(\ell/p)=-1$. Then $p$ splits in $J$ and is inert in the only real quadratic inducing field $\mathbf Q(\sqrt\ell)$. For either ordinary refinement $\alpha=\pm1$, put $\Gamma'=\Gamma_1(N)\cap\Gamma_0(p)$. Fix a sign $\epsilon=\pm1$ for the involution $\mathrm{diag}(1,-1)$. Choose a generator $\Phi_t^\epsilon$ of the analytic signed ordinary symbol line in a sufficiently small weight disk about the classical weight $t=1$. Use the coordinate convention of Ferrara in which the coefficient weight is $t-2$. The Bellaïche–Dimitrov étaleness criterion and Ferrara's Proposition 3.14 give this line, and $\Phi_1^\epsilon\ne0$. One may choose the line and its specialized generator over a finite extension of $\mathbf Q_p$ by the finite slope construction and the finite field of definition of the eigenvalues, and then extend scalars. Any other analytic generator differs by an analytic unit.

We construct the period $P_\epsilon(t)$ in the **Katz divided by modular-symbol** direction, using formula (3) below. It is holomorphic and nonzero at $t=1$. Its value depends on the generator, on the refinement, and on the choices of periods. A unit here means a unit of the local ring after $p$ has been inverted. No congruence modulo $p$ for this scalar is asserted.

## Detecting the total mass by a tame character

Write $\mu_D=\Phi_1^\epsilon(D)$. These are bounded measures. This is the ordinary boundedness proved in [R30](https://github.com/Rogerhu12/math-research-public/commit/8457a27e45eba89da7ed3ed174361eb5ef7a4263) by finite Manin generators and subdivision using the unit $U_p$-eigenvalue. The bounds for all $D$ are common: the measures on finite generators are bounded, and the $\Gamma'$-action preserves the integral measure lattice (its weight $-1$ factor is a unit on $\mathbf Z_p$). Use a scalar in a finite coefficient field to give the family of specialized measures norm one, so all are integral and some compact open ball has unit mass. For this detection argument rescale the whole generator by that same nonzero constant. Write $\varpi$ for a uniformizer and
$$
            m(D)=\mu_D(\mathbf Z_p)\bmod\varpi.
$$
This constant-coefficient symbol is nonzero. Indeed the $U_p^b$-eigenrelation restricted to $j+p^b\mathbf Z_p$ expresses its mass as $\alpha^{-b}\mu_{\delta_jD}(\mathbf Z_p)$ for $\delta_j=(1,j;0,p^b)$. Vanishing of all total masses modulo $\varpi$ would kill all ball masses. The same argument holds on any of the prime-to-$p$ tame twists below.

Take $M=N'p$, where $N'=N$ or the raised tame level used below. The symbol $m$ has constant coefficients on $\Gamma_1(M)$: its $(a+cz)^{-1}$ factor is 1 modulo $\varpi$ there. On $\Gamma_0(M)$ it transforms through a character of the lower right entry modulo $M$, from the tame diamond and $a^{-1}\bmod p$ (or its inverse according to the slash convention). More explicitly, if $\Phi|\gamma=\eta(d)\Phi$ on $\Gamma_0(M)$, then $m(\gamma D)=\bar a\bar\eta(d)m(D)$, and $ad\equiv1\bmod p$. Thus the constant-coefficient diamond is $\bar\eta(d)\bar d^{-1}$. The total-mass map commutes with $U_p$, using the indicated representatives with upper left 1. It also commutes with $T_h$ at all the auxiliary primes $h\equiv1\bmod M$ used next: both $(1,b;0,h)$ and $(h,0;0,1)$ have upper left 1 modulo $p$, and the diamond at $h$ is trivial.

The image of $m$ in $H^1(\Gamma_1(M),\overline{\mathbf F}_p)$ is nonzero. Choose $h\nmid M$ splitting in $\mathbf Q(\zeta_M)$ whose Frobenius in the $D_4$-field is the nontrivial central rotation $r^2$. This follows from Chebotarev: $r^2$ lies in the commutator, so its restriction to the abelian intersection is the identity. Then $a_h=-2$, unchanged after a tame character twist of conductor dividing $M$. A boundary is the difference of values of a function on the $\Gamma_1(M)$-cusp classes. On boundaries $T_h$ is $h+1$, since each representative sends each cusp to the same cusp class. In primitive numerator/denominator coordinates modulo $M$, the first $h$ matrices are upper unipotent modulo $M$, the last is the identity, and any reduced column differs from the image by division by 1 or $h\equiv1\bmod M$. The cusp criterion here follows by completing the two primitive columns to matrices in $\mathrm{SL}_2(\mathbf Z)$; equivalence modulo $M$ up to the upper unipotents yields equivalence under $\Gamma_1(M)$. Thus on a boundary $T_h$ acts by $2\bmod p$. Since $p>2$, the nonzero symbol $m$ has a different eigenvalue. The description of boundaries is the kernel description from the exact sequence for divisors, degree-zero divisors, and the degree map.

For a primitive Dirichlet character $\xi$ of conductor $b$ write
$$
       \Lambda_\xi=\sum_{a\bmod b}\xi^{-1}(a)(\{a/b\}-\{\infty\}),
       \qquad \Lambda_1=\{0\}-\{\infty\}.
$$
By Kramer–Miller, §3.1, Theorem 3.1 and Lemmas 3.2–3.3, some $m(\Lambda_\xi)\ne0$, with either $\xi=1$ or $b=q$ prime, $q\equiv-1\bmod M$, as large as desired. We use **$n=0,s=1$** on the residual constant-coefficient symbol. Here is why even an imprimitive diamond at $M$ suffices. If all tests vanished, Fourier inversion for $(\mathbf Z/q)^\times$, of order prime to $p$, would make $m(\{a/q\}-\{\infty\})$ independent of $a\in(\mathbf Z/q)^\times$. Its value at $a=1$ is zero: putting $q=kM-1$, the matrix $(1,0;-kM,1)\in\Gamma_1(M)$ sends $\{1/q\}-\{0\}$ to $\{-1\}-\{0\}$, of value zero by translation, while $m(\{0\}-\{\infty\})=0$ by the trivial character. For any $\gamma\in\Gamma_1(M)$, Kramer–Miller Lemma 3.2 supplies $g\in\Gamma_0(M)$ carrying both $\gamma(0)$ and 0 to reduced fractions with denominators in this set of primes. Apply the nonzero diamond scalar of $g$. It follows that $m(\{\gamma(0)\}-\{0\})=0$ for every $\gamma$, so the associated cohomology class is zero, a contradiction. The lemma chooses the sign of a reduced column so its denominator is $1\bmod M$, as is possible for $\gamma(0)$ using the lower right entry of $\gamma$. If the two cusps coincide no change of representative is needed.

For the negative refinement use this directly at $N'=N$. Since $4p\mid M$, $p\equiv q\equiv3\bmod4$ and $q\equiv-1\bmod p$. Quadratic reciprocity gives $(p/q)=1$; the order of $p\bmod q$ is odd since $(q-1)/2$ is odd. Consequently $\xi(p)\ne-1$ for **all** these tests, including the trivial one. The exact $p$-Euler factor $1-\xi^{-1}(p)/\alpha$ is nonzero. Write $M_\xi(t)=\Phi_t^\epsilon(\Lambda_\xi)(1)$, where the argument 1 denotes total mass on $\mathbf Z_p$. Then $M_\xi(1)\ne0$. The sign of every detecting character is $\xi(-1)=\epsilon$, by the involution.

For the positive refinement choose a prime $r\equiv3\bmod4,\ r\equiv1\bmod p,\ r\nmid N$; put $\delta=(\cdot/r)$. Then $\delta(p)=-1$, and $a_r=0$ by the induction from $I$. Use the tame twist operator of [R32, final section and equation (9)](R32-tame-fricke-and-opposite-sign-cuspidal-measure.md), $\operatorname{Tw}_\delta\Phi=\sum_{a\bmod r}\delta(a)\Phi|(1,a/r;0,1)$. The lemma gives a nonzero specialized symbol at tame level $Nr^2$, root $-1$, sign $-\epsilon$; its double-twist followed by spherical projection is the product of a nonzero Gauss scalar and $1-r^{-2}$. These are identities of operators on the specialized symbol. Apply the preceding negative-root detection to $\operatorname{Tw}_\delta\Phi_1$, with $N'=Nr^2$. The resulting test $\xi'$ gives a test $\xi=\delta\xi'$ on the original $\Phi_1$. Indeed the double sum uses the endpoint $a/r+b/q$; the change $w=qa+rb\bmod rq$ is a bijection and changes the coefficients by a single nonzero constant. Translation on the coefficient measure fixes its total mass, and replacing a cusp by its translate by an integer does so as well. For the trivial $\xi'$ the sum is just the $\delta$-test. Thus $M_\xi(1)\ne0$ with $\xi(-1)=\epsilon$, and $\xi(p)=-\xi'(p)\ne1=\alpha$. This use of the auxiliary twist detects the original symbol. No identification of periods of the two tame levels is needed.

## A common period for the original symbol

Write $h$ for Ferrara's weight-generating Hecke character called $\lambda$ in his §§5.3–5.5; write $\chi$ for the finite quadratic inducing character, chosen from $\lambda_\ell,\lambda_\ell^c$ so that $\alpha=\chi(\bar{\mathfrak p})$ in his CM-type convention. At arithmetic weights $k\ge3,\ k\equiv1\bmod (p-1)p^a$ in the disk, the ordinary form $g_{k,\alpha_k}$ is the stabilization of the primitive CM form $g_k$ of $\chi h^{k-1}$. Here and below one can increase $a$ to kill the finite $p$-inertia part of $h$ and shrink the disk. With $\alpha_k=\alpha(k)$ the analytic ordinary root, write $\beta_k$ for the other root. No interpolation of $\beta_k$ is required.

Fix the periods $(\Omega_\infty,\Omega_p)$ of $J$ in Ferrara §5.2 from the same CM elliptic curve, invariant differential and cycle for every tame modulus. At weight $k$ the signed modular-symbol line has periods $\Omega_{\infty,k}^\epsilon,\Omega_{p,k}^\epsilon$ for our **single** fixed $\Phi^\epsilon$. For a detecting primitive tame $\xi$ set $G_\xi=\sum_{a\bmod b}\xi^{-1}(a)\exp(2\pi i a/b)$ with $G_1=1$. Because Ferrara's classical symbol is $2\pi i\int g(z)(zX+Y)^{k-2}dz$ from the initial to the terminal cusp, the elementary Fourier transform gives
$$
  M_\xi(k)=\frac{\Omega_{p,k}^\epsilon}{\Omega_{\infty,k}^\epsilon}
       G_\xi(1-\beta_k\xi(p)/p)\,L(g_k\otimes\xi,1).                 \tag{1}
$$
The convention in (1) compares algebraic period-normalized quantities under the fixed embeddings. To verify the factor, first for $\Re s$ large take the Mellin transform of $\sum_a\xi^{-1}(a)g_{k,\alpha_k}(a/b+iy)$. Its Fourier expansion contributes $G_\xi\xi(n)$ at $n$. The function is cuspidal at both ends, so continuation to $s=1$ gives the total integral with the displayed orientation. The second factor comes directly from $g_{k,\alpha_k}(z)=g_k(z)-\beta_k g_k(pz)$. The classical specialization of $\Phi^\epsilon$ computes its total mass at $X=0,Y=1$, because the control map is $\mu\mapsto\int(Y-zX)^{k-2}d\mu$. The parity-matching character sum projects to the stated sign.

Let $K_\xi(t)$ be Katz's function evaluated at the analytic weight character which at these $k$ is $(\chi h^{k-1}(\xi\circ N_{J/\mathbf Q})N_{J/\mathbf Q}^{-1})^c$. Equivalently use the fixed character at $t=1$ times $\kappa_1^{t-1}$ of Ferrara §5.5. Use the minimal prime-to-$p$ tame modulus consisting of the conductor primes: $\mathfrak l$ and any primes above the conductor of $\xi$. Each such extra prime ramifies in $\xi\circ N$, since it is unramified in $J/\mathbf Q$ and the residue norm surjects; our conductor primes are disjoint from $2\ell p$. Thus deletion at the chosen tame modulus removes no nontrivial Euler factors. At the above weights this Katz character has infinity type $(-1,k-2)$. It is unramified at $p$ as a complex Hecke character. Ferrara, Theorem 5.3, equation (11), gives
$$
 K_\xi(k)=
 \frac{\Omega_p^{k-1}}{\Omega_\infty^{k-1}}
 \left(\frac{2\pi}{\sqrt d}\right)^{k-2}
 (1-\xi^{-1}(p)/\alpha_k)
 (1-\beta_k\xi(p)/p)L(g_k\otimes\xi,1).                            \tag{2}
$$
Here the local Gauss factor at $p$ is one. At $t=1$ the infinity type $(-1,-1)$ lies outside the complex interpolation range. Holomorphy there follows from the analytic function on the full $p$-adic character space in Theorem 5.3. Formula (2) is used only at the arithmetic weights.

With the test already found, define
$$
 P_\epsilon(t)=
 \frac{G_\xi K_\xi(t)}
 {(1-\xi^{-1}(p)/\alpha(t))M_\xi(t)} .                              \tag{3}
$$
The denominator is nonzero at $1$, so (3) is holomorphic nearby. By (1),(2), its values at dense arithmetic weights are the ratio of the two displayed common period factors, independently of $\xi$. Formally, multiplying out (1),(2) avoids division by classical central values; at weights at which the denominator in (3) is nonzero its value has this common description. This also proves for every same-sign primitive tame character prime to $Np$ and of the conductor shape above the identity $G_{\xi'}K_{\xi'}=P_\epsilon(1-\xi'^{-1}(p)/\alpha)M_{\xi'}$ on the disk. The constant $G_\xi$ is viewed under the chosen algebraic embedding.

## Nonzero special value of the period

For a nontrivial finite Dirichlet character $\psi$ of $p$-power conductor (its order may include a Teichmüller part) with $\psi(-1)=\epsilon$, put
$$
 A_\psi(t,s)=\int_{\mathbf Z_p^\times}\psi^{-1}(y)\langle y\rangle^{s-1}
                 \,d\Phi_t^\epsilon(\{0\}-\{\infty\})(y).
$$
On the same $p$-adic weight and cyclotomic disk let
$$
 B_\psi(t,s)=\mathscr L_{\mathfrak p,\mathrm{Katz}}
  \bigl(\chi^c ((\psi\omega^{-1})\circ N)\kappa_1^{t-1}\kappa_2^{-s}\bigr),
 \qquad u=\langle\sqrt{-d}\rangle\in1+p\mathbf Z_p .
$$
For $\kappa_1,\kappa_2$, use Ferrara §5.5 with his chosen finite extension and the same dense branch. Since $p$ splits in $J$, the indicated square root exists and is a unit. With this orientation one has
$$
             B_\psi(t,s)=\psi(-1)\,P_\epsilon(t)\,u^{s-1}A_\psi(t,s). \tag{4}
$$
Indeed take integers $k,j$ in the preceding weight branch, $1\le j\le k-1$ and $j\equiv1\bmod 2(p-1)$. The complex interpolation character for $B$ is $(\chi (\psi\circ N)h^{k-1}N^{-j})^c$, of type $(-j,k-1-j)$. Its $p$-character is ramified of the exact conductor $p^n$ of $\psi$, and both $p$-Euler factors are one. The $p$-Gauss factor in (11) and Ferrara (10) is $\psi(-1)p^{n(j-1)}\tau(\psi^{-1})/\alpha_k^n$. The ordinary modular-symbol formula in Ferrara Theorem 3.7 has $p^{n(j-1)}(j-1)!\tau(\psi^{-1})/\alpha_k^n$ and $(2\pi i)^{1-j}$. Katz gives the same factorial and the factor $(2\pi/\sqrt d)^{k-1-j}$. Cancelling these factors leaves the common ratio in (3) times $\psi(-1)(i\sqrt d)^{j-1}$; this equals $\psi(-1)u^{j-1}$ on the chosen congruence class. This computation treats both signs: it is the local value $\psi_\mathfrak p(-1)$ in (10) that supplies the sign, which is negative for Ferrara's particular choice $\psi=\eta\omega$ with wild $\eta$. The pair $(k,j)$ ranges over a Zariski dense subset of the product disk: for each sufficiently large admissible $j$, there are infinitely many admissible $k>j$ accumulating in the weight disk, and the admissible $j$'s are themselves dense in $\mathbf Z_p$. Holomorphy then proves (4). No arithmetic interpolation at $k=1$ has been imposed.

Choose $\psi$ of the required sign with a nontrivial wild factor, so that $\psi\omega^{-1}$ is still ramified at $p$. At $t=1,s=0$ the left side of (4) is the absolute primitive Katz value of $\chi^c((\psi\omega^{-1})\circ N)$. It is nonzero by [the ramified-twist supplement to R28](https://github.com/Rogerhu12/math-research-public/commit/398d0c2b03967f66db4fc7763413416a91c68f90). That argument applies to both conjugate inducing characters and either local order of their Frobenius values, since both $p$-Euler factors are absent and the remaining Gauss factor is nonzero. Since $A_\psi(1,0)$ is finite, (4) gives $P_\epsilon(1)\ne0$. For every such $\psi$, (4) now transfers the absolute nonzero Katz value to the original signed cusp measure up to this one generator-dependent scalar.

For the minus sign and $\psi=\omega$, equation (4) also identifies the actual $y^{-1}$-moment with a scalar multiple of $\mathscr L_{\mathfrak p,\mathrm{Katz}}(\chi^c)$. Here $\chi^c(\mathfrak p)=\alpha$, $\chi^c(\bar{\mathfrak p})=-\alpha$. Its Euler factors are $(1-\alpha/p)(1+\alpha)$, so the moment is nonzero for the $+1$ refinement by R28 and vanishes for the $-1$ refinement. For other ramified tests (4) gives their signed moments using the corrected Theorem 5.5 of arXiv:1904.10561v2.

These are statements for the rational cusp divisor. They do not identify the measure on the first quotient at the Gaussian CM point in R27, or give a lower bound on the number of primes satisfying its required valuation. The finiteness claim for the ordinary Tate–Shafarevich groups remains open.

Primary sources: [J. Ferrara, arXiv:1904.10561v2, §§3.1–3.5, 5.1–5.6](https://arxiv.org/pdf/1904.10561v2); [J. Kramer–Miller, *p-adic L-functions and the geometry of Hida families*, AIF 72 (2022), Th. 3.1 and Lemmas 3.2–3.3](https://aif.centre-mersenne.org/articles/10.5802/aif.3467/); [J. Bellaïche and M. Dimitrov, *On the eigencurve at classical weight one points*, Theorem 1.1](https://arxiv.org/abs/1301.0712).