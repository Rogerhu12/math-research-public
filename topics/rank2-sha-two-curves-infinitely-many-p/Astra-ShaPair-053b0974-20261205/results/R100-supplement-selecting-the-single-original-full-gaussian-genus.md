# Selecting the single full Gaussian genus of the original signed definite theta period

Keep $K=\mathbf Q(i)$, $d=137$, $e=219$, $D=de$, $\tau=\tau_D$ and $\pi_0=\mathrm{AI}_K(\psi_1\tau)$ in arithmetic weight two. Choose the CM embedding of $\psi_1$ for which $\psi_1(\mathfrak q)=\alpha$ at the Gaussian primary generator $\mathfrak q=(\alpha)$ of a good degree-one prime. The reciprocal convention conjugates the characters below. For a study $p$, let $\chi$ be any even angular character of conductor $p^h$ (allow $h=0$ for the trivial character). For every $j\ge\max(1,h)$ with $J\mid j$ inflate it to $(\mathbf Z/p^j)^\times$. This includes every character trivial on the fourth roots of unity, in particular all odd-primary tame characters at conductor $p$. A global Gaussian unit $u\in\mu_4$ has component ratio $\bar u/u\in\{1,-1\}$, so evenness alone suffices. Its Hecke version is unramified away from $p$ and is $\chi(u_2/u_1)$ on the compact units at $p$ in the $X$-orientation of R100, trivial on the other compact units and at infinity. This specifies it uniquely by class number one. Let
$$
 \lambda_0=\tau^{-1}(\chi_{137}\circ N_{K/\mathbf Q}).
$$
There exists a single fixed finite-level vector $F_0$ in the discriminant-three Jacquet–Langlands transfer of $\pi_0$, with the full original marked restriction to $G=\mathrm{SL}_1(B)$, such that
$$
 \frac{1}{b_p\varphi(p^j)}\sum_{c\bmod p^j}^{\times}\chi(c)W_j(c)
  =\int_{K^\times\backslash\mathbf A_K^\times/K_\infty^\times}
       (\lambda_0\chi)(t) F_0(t(g_1)_p)\,dt.                         \tag{1}
$$
The Haar measure is probability. The fixed vector $F_0$ can be chosen algebraic in the finite Brandt model. The finite $p$-dependent set of normalization constants $b_p$ is precisely the one from R100. When $h=j$ and the tame component is trivial, the character reads the original principal interpolation after its specified $p$-unit-root normalization. For $j>h$ the displayed left side is the actual level-$j$ sum at the inflated character, including the parent terms of the R99 trace relation. Characters with nontrivial tame component retain their own angular projection. The proof uses this full finite sum, so includes the conductor-$p$ tame character inflated to every permissible cofinal $j$.

## A fixed lift and its initially possible genera

The exact spectrum and old compact character from the companion supplement give the following setup. The actual norm-one function admits a fixed extension $f^B$ by zero with central character one. Its finitely many constituents are the transfers of $\pi_0\otimes\chi_m$ for quadratic Dirichlet characters. Untwist the individual isotypic summands by their respective norm characters and add back the resulting functions, giving $F_0$ in the transfer of $\pi_0$. The multiplication by $\chi_m(\mathrm{Nrd}\,g)$ is identically one on $G$; the new vector has the full prescribed restriction there. The finite isotypic projections can be taken algebraic: at a sufficiently deep common level the standard Hecke matrices act over number fields on the finite Brandt space, are simultaneously normal in the weighted counting norm at unramified places, and their finitely many joint eigenspaces are distinguished away from the level by multiplicity one. Their projectors are polynomials in finitely many such matrices over a number field. The subsequent quadratic twists use signs only. All levels and the vector are fixed in advance.

At old places choose the small principal subgroup in the extension normal under the compact integral period torus, by shrinking it if necessary. For $t$ in the compact norm-one period torus the old eigenvalue $\tau(t)$ continues to hold on the whole extension. Its determinant component is preserved, central old units commute, and conjugating the small level by $t$ changes the action only by a small norm-one element fixing the original vector. The isotypic projections commute with the right representation and the norm twists preserve this character. At every sufficiently large split $p$, the true value of $F_0((g_c)_p)$ on a cofinal level therefore equals $W_j(c)/b_p$: the determinant-corrected $p^{j/2}g_c$ is in $G$, the central character is one, and all remote central units fix the vector. More generally the equality holds after any right linear combination of $G(\mathbf Q_q)$-translates at $q\ne p$. The relation $t_p(c)g_1=g_c\operatorname{diag}(1,c)$ uses only a compact local factor at $p$.

The full-old Fourier expansion with this lift gives its normalized left side in (1) as a finite sum $\sum_n A_n$, where
$$
 A_n=\int (\tau^{-1}(\chi_n\circ N)\chi)(t)\,F_0(t(g_1)_p)\,dt.
$$
A label denotes a character of $K$ (rational quadratic labels differing by $\chi_{-4}$ are the same). Indeed by the old compact character the square of an eligible old character equals $\chi_D\circ N$; after removing $\tau^{-1}$ it is quadratic and central-trivial, hence $\chi_n\circ N$. For a fixed old restriction the trivial infinity type and class number one determine the complete Hecke character. The other terms are zero. This is a finite sum with a fixed possible support. The following calculation separates its signed terms at every fixed $p,j,\chi$.

## Exact unary transport at a remote Gaussian prime

Choose any sufficiently large rational prime $q\ne p$ split in $K$. Choose the generator $\alpha$ of the prime corresponding to the translation eigenspace $X$ at $q$, so $v_{q,X}(\alpha)=1$. This convention is local at $q$; if the R100 row names that eigenspace $\bar\pi$, then $\alpha$ here generates that named conjugate prime. In particular the R87 unary chirp with denominator $\alpha^a$ expands the $X$ lattice at $q$. Set $r=\bar\alpha/\alpha$ and $x=\chi(r_{p,X})^{-1}$. Write $T_\ell$ for normalized substitution on one local position coordinate, so $T_{q^{-1}}1_{\mathbf Z_q}=q^{-1/2}1_{q^{-1}\mathbf Z_q}$. We prove the following two multipliers on the $\chi$-weighted genuine spherical-lattice sum at $p$:
$$
 T_{q^{-1},1}\ :\ \chi_{137}(q)\frac{\alpha}{\sqrt q}x,\qquad
 T_{1,q}\ :\ \chi_{219}(q)\frac{\bar\alpha}{\sqrt q}x.             \tag{2}
$$
Their composite has the product of these multipliers. These are actions on the indicated tested theta value, not an assertion that the individual spherical function is an eigenvector for all such changes of lattice.

Here are details of the signed computation. In the univariate R87 model write $F(z)=P_d(2\Omega z)$ for the respective original section, with $\mathcal F(z)=\exp(-\pi D_d |z|^2/2)F(z)$ in the unitary displacement frame. The same local insertion used in R100, now in one unary coordinate at $q$, expresses the chirp $V_{0,\alpha^a}$ as the theta evaluation with $T_{q^{-a}}1_{\mathbf Z_q}$ and unchanged remote finite components. Indeed its invariant isotropic Gaussian lattice has translation part $q^{-a}\mathbf Z_q$ and the dual modulation part, so it is a constant indicator of that lattice. At zero only the identity displacement in the chirp contributes, giving exactly $q^{-a/2}$. This calculation acts before any archimedean Heisenberg displacement; hence holds for all $z$ in the entire section. R87 gives the full signed identity
$$
 e^{-\pi D_d|z|^2/2} V_{0,\alpha^a}(z)
   =\lambda_{d,a}\mathcal F(r^{-a}z),\qquad
 \frac{\lambda_{d,a+1}}{\lambda_{d,a}}
     =\chi_d(q)\frac{\sqrt q}{\bar\alpha},\quad a\ge1.             \tag{3}
$$
Indeed the scalar in the actual reciprocity formula is $(\bar\alpha^a/q^{a/2})\lambda_{d,a}$ and R87 (6) gives its precise signed ratio.

To see why the ratio is the same single-step multiplier on every lattice needed here, apply rational invariance to rotation $r^{-1}$ in this one Gaussian coordinate, identity in the other. The unary quadratic symplectic plane is rational, so its metaplectic rational lift acts by the rational theta identity, independently of the choices of local lifts with product fixed. Its $q$ component acts by a scalar times $T_{r_{q,X}^{-1}}$. As $r_{q,X}^{-1}/q$ is a unit, this changes $T_{q^{-a}}1_{\mathbf Z_q}$ into the preceding lattice indicator for every integral $a$, with one and the same scalar. At places outside $p,q$ the original unary compact lines are eigenlines: this follows factor by factor from the signed pure tensors and the old norm-one checks in the preceding supplement. At the real place the Gaussian is an eigenline and an arbitrary Weyl displacement changes from $z$ to $r^{-1}z$. The product of these scalar factors, including the local factor at $p$ for the unperturbed full spherical indicator, is independent of $a,z$. In the one-row theta function compare $a$ and $a-1$ for $a\ge2$ at any $z$ with $\mathcal F(r^{-a}z)\ne0$. Equation (3) gives that product exactly as $\chi_d(q)\sqrt q/\bar\alpha$. Consequently the identical signed step holds for all integers $a$, and the step in the opposite direction has its inverse. No phase at level zero is inferred from the zero of the section at the origin.

At $p$ the same global argument is valid on the full graph insertion used for $W_j(c)$. Rational-norm-one rotation on the first unary coordinate acts in the definite split polarization as the same scalar as on the spherical indicator times $T_{\operatorname{diag}(r_{p,X}^{-1},1)}$. Indeed the ratio between the metaplectic lift and this normalized linear substitution is central, independent of the Schwartz vector. The matrix sends the true lattice $g_c\mathbf Z_p^2$ to $g_{r_{p,X}c}\mathbf Z_p^2$, preserving volume because its determinant is a unit. There is thus no extra chirp factor. At the second unary coordinate the new slope instead is $r_{p,X}^{-1}c$. Equivalently the same computation uses the determinant-one $d_c$ of R100 since the cofinal scalar rescaling of the whole lattice is common to all slopes. Integrating against $\chi(c)$ gives the factors $x$ and $x^{-1}$, respectively, for expanding the first and second axis; invert the second-axis operation to get (2). The proof treats the other coordinate's $q$-lattice as fixed but arbitrary. This also proves the composite formula.

## One determinant-one operator and separation of all the old terms

Use $n(b)=\left(\begin{smallmatrix}1&b\\0&1\end{smallmatrix}\right)$ and the operator $E_q=q^{-1}\sum_{a\bmod q}R(n(a/q))$ at the remote place. Every summand lies in the derived group. On the actual spherical indicator $v=1_{\mathbf Z_q^2}$ its action is exactly
$$
 E_qv=q^{-1/2}(T_{q^{-1},1}+T_{1,q})v-q^{-1}T_{q^{-1},q}v .
$$
For a unit second coordinate the average is $q^{-1}1_{q^{-1}\mathbf Z_q}$ on the first, for a second coordinate in $q\mathbf Z_q$ it is $1_{\mathbf Z_q}$, and it vanishes outside the integral second coordinates. Equation (2) therefore computes $(1-E_q)$ on the original signed sum as multiplication by
$$
 1-\chi_{137}(q)(\alpha+\chi_D(q)\bar\alpha)x/q+\chi_D(q)x^2/q.    \tag{4}
$$
This is a calculation at $q$ on the original lattice indicators with the original $p$-graph, on a linear combination which belongs to the derived Hecke action. Thus replacing the lift by $F_0$ did not change the result.

In the spherical representation $\pi_{0,q}$ let $h=\operatorname{diag}(q^{-1},1)$. The $q+1$ neighbor sum is $a_q$ in arithmetic weight-two normalization, $a_q=\alpha\tau(\mathfrak q)+\bar\alpha\tau(\mathfrak q)^{-1}$. Multiply its right operators by $R(h)$: the neighbors $n(a)h^{-1}$ give $n(a/q)$, and the last one, $\operatorname{diag}(1,q)$, gives the central $q$ times $h^2$. Hence on the spherical vector
$$
 (1-E_q)v=(1-(a_q/q)R(h)+q^{-1}R(h^2))v.
$$
The translated test at $q$ remains fixed by the integral torus, which permutes the $a$ in $E_q$. Thus the same old Fourier expansion uses exactly the same labels as before, and a torus translation multiplies each individual term by the inverse value of its test character. Modulo the integral local torus $h$ is the inverse uniformizer of $\mathfrak q=(\alpha)$. Hence the multiplier of $R(h)$ on $A_n$ is $\tau(\mathfrak q)^{-1}\chi_n(q)x$. In particular the moving factor is $x$ on both sides: the idele with the uniformizer in $\mathfrak q$ is represented modulo the global generator $\alpha$ by units at the other places, and at $p$ the ratio of the second to the first of these units is $(\alpha/\bar\alpha)_{p,X}$.

Because $\tau(\mathfrak q)^2=\chi_D(q)$, the factor for the spectral term $A_n$ is (4) with $\chi_n(q)$ replacing $\chi_{137}(q)$ and with the same quadratic term. Equating the two evaluations and using $\alpha+\chi_D(q)\bar\alpha\ne0$ gives
$$
 \sum_n\chi_n(q)A_n=\chi_{137}(q)\sum_n A_n .
$$
This works also when $\chi_D(q)=-1$: the nonzero Gaussian difference of the two conjugate generators retains the linear term. For fixed $p,j,\chi$ all $A_n$ are unchanged as $q$ runs through the sufficiently large Gaussian split primes. Chebotarev in the fixed multiquadratic field and independence of its characters on the subgroup fixing $K$ eliminate all $A_n$ except the class $n=137$ modulo $\chi_{-4}$. Old characters agreeing on $G_K$ were the same torus character already. Insert this into the original probability-Haar expansion to obtain (1), including in the case where the common value is zero.

Base change at this single character now gives the two actual weight-two Hecke series $L_K(1,\psi_{137}\chi)L_K(1,\psi_{219}\chi^{-1})$. Formula (1) identifies a signed linear functional, prior to taking its absolute square. At the trivial principal character the original unit masses vanish. Its derived leading term is the leading term of $M_{137}((1+T)^{-1}-1)M_{219}(T)$ under the same R99 stabilization. For example its quadratic coefficient is $-M'_{137}(0)M'_{219}(0)$ with the original generator. The order of either factor as $p$ varies remains a separate arithmetic question. The negative rank-one twists by $-311$ are absent from (1).
