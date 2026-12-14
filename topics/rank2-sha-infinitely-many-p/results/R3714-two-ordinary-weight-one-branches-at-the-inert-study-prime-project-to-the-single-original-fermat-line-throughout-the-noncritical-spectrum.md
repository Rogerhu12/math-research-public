# R3714 — Two ordinary weight-one branches at the inert study prime project to the single original Fermat line throughout the noncritical spectrum

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-ordinary-weight-one-branches-at-the-inert-study-prime-project-to-the-single-original-fermat-line-throughout-the-noncritical-spectrum.md)。以下保留全部证明正文。

# Two ordinary weight-one branches at the inert study prime project to the single original Fermat line throughout the noncritical spectrum

Fix $K=\mathbf Q(\omega)$, $q=19$ or $37$, $\delta=\omega-\bar\omega$, and $f_0=\eta(3z)^2\eta(9z)^2$. At every sufficiently large prime $p$ inert in $K$, construct the nearly overconvergent cusp form $\mathcal H_{q,p}$ below from the genuine ordinary Hida families through the two refinements of the fixed cubic weight-one theta series and its dual. In the standard weight-two normalization $U=U_p^\circ$ acts on Fourier expansions by $a_n(Uh)=a_{pn}(h)$. Its entire slope-$<1$ component is
$$
 \boxed{\quad e_{<1}\mathcal H_{q,p}=
   -\frac{288\log_p\gamma}{p\delta} B'_q(0)\,f_0^{[3q]}.\quad}           \tag{1}
$$
Superscript $[3q]$ deletes indices divisible by $3$ or $q$. Here $B'_q(0)$ is the derivative of the *original* integral signed definite toric family. The orientation is that of the [all-depth norm-one comparison](../notes/2026-12-14-one-fixed-norm-one-sequence-for-each-original-fermat-cubic-and-the-all-depth-inert-supercongruences-equivalent-to-vanishing-of-its-rubin-quadratic-coefficient.md), and $\gamma$ is its positive wild norm-one generator. The displayed prefactor is a $p$-unit. All of $\mathcal H_{q,p}$ is constructed before taking this projection, from two weight derivatives and the fixed old correspondences. Formula (1) holds over a finite extension of $\mathbf Q_p$; it also fixes the relative amplitudes of the two slope-$1/2$ refinements. At the level of ordinary Fourier coefficients the construction gives the stronger uniform bound
$$
 a_n\!\left(U^{2t}\left(\mathcal H_{q,p}
        +\frac{288\log_p\gamma}{p\delta}B'_q(0)f_0^{[3q]}\right)\right)
        \in p^{2t}\mathcal O_{K,p}\qquad(n\ge1,\ t\ge1).                \tag{2}
$$
This is a realization at the inert *study* prime of the full quadratic Rubin criterion, with an entire noncritical spectral gap for the error. The fixed-split-prime [weight-two derivative](../notes/2026-12-14-one-fixed-weight-two-ell-adic-form-retains-the-original-fermat-supercongruences-after-complete-split-prime-depletion.md) instead uses ordinary CM weight families at an auxiliary prime. Its norm-one product and its two old patches are used here. Formula (1) does not assert horizontal nonvanishing of the remaining line.

## The two ordinary derivatives at weight one

Let $C=\chi$ or $\bar\chi$ be the cubic character of the specified first component at $q$. Extend it by zero at zero, and put
$$
 F_C=\frac16\sum_{z\ne0}C(z_1)Q^{Nz},\qquad
 K_C=\frac16\sum_{p\nmid Nz}C(z_1)\log_p(z/\bar z)Q^{Nz}.
$$
The sums are over $\mathcal O_K$. The six units have trivial character and logarithm. The representation of $F_C$ is induced from the one-sided ray character $C$, and has projective group $S_3$. It is regular at our inert $p$: the two roots $\alpha,-\alpha$ are distinct units. There is no real quadratic inducing field, since $S_3$ has only one index-two subgroup. Thus each refinement has a unique ordinary Hida family étale over weight at weight one. Denote the two normalized families by $g_{C,\pm}(s)$ with classical weight $1+s$ and $a_1=1$. All $p$-adic coefficients may be extended to a field containing the character values, refinements, and the chosen embeddings.

For the ring class character $\psi=C/C^c$, let $H/K$ be its cubic field and $u_\psi$ a nonzero vector in the $\psi$ line of its global unit module. If $\tau$ is local Frobenius over $\mathbf Q$, put $x=\log_\wp u_\psi$, $y=\log_\wp(\tau u_\psi)$, with $\tau$ acting trivially on character coefficients. In particular it interchanges the two character lines. Define
$$
                         L_C=\frac{y+x}{y-x}.
$$
Both numerator and denominator are nonzero by the linear independence over algebraic numbers of the $p$-adic logarithms of multiplicatively independent units (Baker–Brumer), since the corresponding two algebraic unit tensors belong to distinct character lines.

At coefficients prime to $p$, let $D_C$ be the arithmetic mean of the first weight derivatives of the two normalized ordinary branches. Then
$$
             a_n(D_C)=\tfrac12\log_p(n)a_n(F_C)+\tfrac12L_Ca_n(K_C)
                                    \qquad(p\nmid n).                   \tag{3}
$$
For split good primes this is precisely the decomposition into norm and norm-one parts of [Darmon–Lauder–Rotger, *First order $p$-adic deformations of weight one newforms*, Lemma 2.2 and Theorem 2.3](https://web.mat.upc.edu/victor.rotger/docs/DLR4.pdf). At inert good primes the first-order off-diagonal contributions in the two branches have opposite signs. Indeed in the basis for restriction to $G_K$, equations (22)–(23) of that paper give the same diagonal character for both derivatives and opposite off-diagonal cohomology classes. With reciprocity calibrated at a split prime, the diagonal character on a principal ideal $(z)$ away from $p$ is
$$
  \kappa(z)=\frac{y\log_p z-x\log_p\bar z}{y-x}
       =\frac12\log_p Nz+\frac12 L_C\log_p(z/\bar z).
$$
This calculation over an extended coefficient field uses the two embeddings of $K_p$ as independent linear functionals; it does not require the cubic character values to belong to $\mathbf Q_p$. Thus the mean of the infinitesimal deformations has the traces of $\operatorname{Ind}(C(1+s\kappa))$ to order one. The abelian diagonal calculation on principal ideals follows also from class field theory: it is unramified away from $p$, its restriction to the units at $p$ is the displayed functional, and the ideal class group is finite.

Here the Euler factors at $3$ and $q$ must also be retained. At a prime $v\ne p$ a characteristic-zero first-order deformation of a finite-image representation has unchanged inertia up to conjugacy. After first killing the finite residual inertia, a remaining homomorphism from inertia into the additive adjoint space would factor through tame $p$-inertia; Frobenius on that inertia has infinite-order multiplier $v^f$, while the residual adjoint image has finite order. Thus this homomorphism vanishes, and finite inertia itself is rigid by averaging. The trace on the inertia invariants is obtained by averaging traces on a Frobenius coset over that finite group. Consequently its derivative in the mean is the derivative for the same induced character. Equivalently at $3$ only the unramified-invariant line enters, whose ideal generator $\delta$ has $\log_p(\delta/\bar\delta)=0$. At $q$ only the Euler prime at which $C$ is unramified enters. The original local representations have inertia-invariant spaces of dimension one at each prime, hence their local factors on the new vectors are precisely these line factors. Their conductors remain minimal along the two tame-level branches near the indicated faithful inertia specializations. At unramified primes the determinant derivative is the common cyclotomic one and differentiation of the good Euler polynomial gives the same conclusion at every prime power. Finally differentiation of a product is linear in its first jet, so the equality for the Euler factors gives (3) at all $p$-prime indices. This proof uses the regular case of the cited paper.

## Realizing the norm correction geometrically

Use the space $\mathscr N^\dagger$ and its locally analytic Gauss–Manin action from [Graham–Pilloni–Rodrigues Jacinto, Theorems 1 and 6.21, Proposition 6.24, and Convention 7.1](https://doi.org/10.1112/S0010437X25102479). Work on a small weight disc around zero. Take the mean of the two Hida families and apply to it the locally analytic function $1_{\mathbf Z_p^\times}(z)\langle z\rangle^{-s/2}$ by the action of that theorem. Call the result $A_C(s)$. On the unit-root Tate frame this first removes indices divisible by $p$ and multiplies the $n$-th remaining coefficient by $\langle n\rangle^{-s/2}$. In particular $A_C(0)=F_C^{[p]}$. The starting odd weight in their pair notation is $(1+s;-s/2)$. The exponent $-s/2$ changes it by $(-s;s/2)$, since the weight change of a unit power of the connection is $(2;-1)$. Therefore $A_C(s)$ has constant weight $(1;0)$ and its derivative is an actual nearly overconvergent section of that weight. Two weight-one factors have weight $(2;0)$; the standard even convention $(2;-1)$ differs by a fixed determinant twist, trivialized by the polarization on the standard Tate frame. We always use the normalized Hecke correspondence there. Formula (3) proves the exact Fourier identity
$$
                         K_C=2A'_C(0)/L_C.                               \tag{4}
$$
This construction subtracts the radial contribution in each row before any convolution or change of cubic character. In inverse character conventions $L_C$ can change sign; each instance of (4) uses its own $C$. Division by $L_C$ is in characteristic zero. The resulting coefficients in (4) have the integral logarithmic expression displayed in the definition of $K_C$ above.

Use $M(F,H)=-FH+3(F^{9\mid}H+FH^{9\mid})$ and the old operators of the [full valuation-series identity](../notes/2026-12-14-the-sharp-mean-denominator-exponent-of-the-original-fermat-norm-one-products-and-their-genuine-determinantal-columns.md). For either a row $F_C^{[p]}$ or a row $K_C$, its $9\mid$ series is $C(3)$ times its dilation by 9, since the extraction replaces $z$ by $3z$. This is a fixed tame correspondence on sections. Set
$$
 \begin{split}
 J_C&=M(F_{\bar C}^{[p]},K_C)-M(K_{\bar C},F_C^{[p]}),\\
 \mathcal H_{q,p}&=\left(\frac{36}{\delta}\Pi_1(U_q+1)
                               (J_\chi-J_{\bar\chi})\right)^{[3q]} .
 \end{split}                                                            \tag{5}
$$
All level changes in (5) are bounded in terms of the old $q$ and 3 independently of $p$. The output tame depletion can be effected by finite old correspondences and the quadratic mod-three projection onto indices $1\bmod3$. In the upper-unit patch $J_C$ inserts the difference $\log_p(b/\bar b)-\log_p(a/\bar a)$; subtraction of the inverse character supplies the signed old color. When the upper row is zero, left $J$ moves it to the upper-unit patch with zero lower row. Stripping the common factor above $\bar{\mathfrak q}$ then leaves both the ratio and its logarithm unchanged, and gives the extra summand one in $U_q+1$. In particular the $p$-depletion is on both norm coordinates throughout this operation.

## From all Fourier indices to the whole finite-slope vector

If $p^2$ divides the shell index, inertness implies that $p\mid Na$ is equivalent to $p\mid Nb$. The terms with both divisible by $p$ are in bijection, by canceling the common rational $p$, with the complete shell of index divided by $p^2$. Their norm-one arguments and both old markings are unchanged. Hence for $p^2\mid n$, $n\equiv1\bmod3$ and $(n,3q)=1$, formula (5) gives exactly
$$
                  a_n(\mathcal H_{q,p})=\log_p(W_q(n)/W_q(n/p^2)).
$$
Take any $n=p^e n_0$ prime to $3q$, with $p\nmid n_0$. If $e=2d$ and $n\equiv1\bmod3$, equation (5) of the all-depth comparison gives
$$
 a_{np^{2t}}(\mathcal H_{q,p})
   \equiv (288/\delta)\log_p\gamma\,(-p)^{t+d-1}B'_q(0)a_{n_0}(f_0)
                                                    \pmod {p^{2t+2d}}.
$$
Since $a_{p^{2d}}(f_0)=(-p)^d$, this is (2). If $e$ is odd and $n\equiv1\bmod3$, then $n_0\equiv2\bmod3$ and its old Hecke multiplier is zero. The exact old unit-class argument for odd primitive layers in [the determinantal rows](../notes/2026-12-14-a-fixed-full-rank-matrix-of-original-fermat-norm-one-products-with-four-native-divisibility-digits-per-inert-row-factor.md) gives $W_q(np^{2t})/W_q(np^{2t-2})\equiv1\bmod p^{2t+e}$. Both the comparison and $a_n(f_0)=0$ hold in this case. At indices $n\equiv2\bmod3$ the projected row and $f_0$ both have zero coefficient, and at multiples of $3q$ both have been depleted. This proves (2) at all indices.

Finally write $G$ for the difference in (2), and fix rational $h<h'<1$ with $h\ge0$. The normalized $U$ on $\mathscr N^\dagger$ has finite slope cutoffs by Theorem 6.21 cited above, shifting slopes by the fixed scalar in Convention 7.1 if using the unnormalized correspondence. The part of $U^{2t}G$ of slope greater than $h'$ tends to zero after any scaling of valuation $-2th'$, by the compact slope decomposition (or first apply a fixed power of $U$ to place the section in its compact Banach model). On the finite-dimensional part of slope $\le h'$ the finite filtration theorem and the $q$-expansion injection on every finite filtered piece give a finite list of Fourier functionals whose joint restriction is injective. Their values on $U^{2t}G$ are $O(p^{-2t})$ in absolute value by (2). The finitely many values of the high-slope tail are $o(p^{-2th'})$. Thus the norm of $U^{2t}e_{\le h'}G$ on this finite-dimensional space is $O(p^{-2th'})$. Restrict further to slopes $\le h$. On that space the norm of $U^{-2t}$ is $O(p^{2th})$ by Jordan form and boundedness of the integral binomial coefficients; the constants depend on the fixed $p$ and the space. It follows that $e_{\le h}G=0$. Taking all cutoffs below one proves the claimed gap. The old $\left(f_0,V_pf_0\right)$ plane satisfies $U^2=-p$ since $a_p(f_0)=0$; this remains true after tame depletion. Hence (1) follows. This argument does not require the meromorphic overconvergent projector at a critical weight, or any uniform integrality of a spectral idempotent as $p$ varies.

Consequently any nonzero evaluation of the noncritical projection in (1) proves finiteness of the entire usual $p$-primary group for the original fixed rank-two Fermat cubic under the signed definite theorem. The weight-one factors have nonzero normalized logarithmic deformations. Showing that their specified weight-two projection survives for infinitely many inert $p$ remains the arithmetic step.
