# R1490 — 第二CM域的两条分支具有相同原普通投影

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-two-ordinary-branches-from-the-second-cm-field-give-the-same-projected-petersson-family.md)。以下保留全部证明正文。

# The two ordinary branches from the second CM field give the same projected Petersson family

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, $J=\mathbf Q(\sqrt{-15})$, and $M=KJ$. Put $\epsilon=\epsilon_{-3}$, $\tau=\epsilon_5\circ N_{K/\mathbf Q}$, and write $\Omega=\varphi_{225}/\varphi_{300}$. Fix a good prime $p>5$ splitting completely in $M$. Use the selected nonzero Fourier term on the old stratum $d_X=\delta,\ d_Y=\delta^2$ in [the doubly CM calculation](../notes/2026-12-09-a-doubly-cm-weight-one-factor-in-the-hamilton-table-and-its-four-ordinary-branches.md). Its two ideal characters in the original coordinate order satisfy
$$
 \chi_0\psi_0^c=\Omega^{-1},\qquad
 \chi_0\psi_0=\Omega^{-1}\tau,\qquad
 \psi_0/\psi_0^c=\tau .
$$
The second Artin representation is induced from both $K$ and $J$. Keep the normalized weight-one $K$-unary form $H_X$ of $\chi_0$. Let $h_{J,+}(s),h_{J,-}(s)$ be the two $J$-ordinary theta families of weight $1+s$ through the marked second factor. Their inducing characters are $\chi_J\nu_J^s$ and $\chi_J^c\nu_J^s$, with $\chi_J^c/\chi_J=\epsilon\circ N_{J/\mathbf Q}$. We make the same Euler omissions as in the marked term, at $2,3,5$ and at both primes over $p$. After the norm extraction at three, the two products are
$$
 B_\pm(s)=\operatorname{dep}_{30}\big(H_X(z)\,h_{J,\pm}(s)(6z)\big),
 \qquad N=n_X+6n_Y .                                             \tag{1}
$$
Write $f_s$ for the ordinary $K$-CM family through $f_{300}$ at weight $2+s$, with the common weight and nebentype conventions of [the two-unary comparison](../notes/2026-12-09-the-ordinary-hamilton-logarithm-in-products-of-two-unary-cm-families-and-a-geometric-class-on-a-fixed-ray.md). Write $\mathscr P_\pm(s)$ for the two Petersson families projected to this same ordinary system. Then on the marked weight disk
$$
                  \mathscr P_+(s)=\mathscr P_-(s).                \tag{2}
$$
In particular their derivatives at zero are each half the derivative of the surviving $K$-branch on this marked term. The two $K$ derivatives sum to the two $J$ derivatives by the equality of the doubly $p$-depleted tangent sums, and the other $K$ family vanishes by its fixed weight-two central factor. At the same time
$$
   [q^{103}](B'_+(0)-B'_-(0))=\Delta_J[17]\ne0 .
$$
Thus the specified nonzero coefficient occurs in the kernel of the ordinary $f_{300}$-isotypic projection. We prove the equality for the classical Petersson functionals themselves, retaining the relative sign.

## The two global twists and their local operators

Work first at positive classical weights $s$ divisible by $2(p-1)$ and by all fixed finite character orders, a sequence accumulating at zero on the selected disk. In unitary normalization write the three local representations as $V_{f,v}^{\vee},V_{X,v},V_{Y,v}^+$. The holomorphic product has the weight of the output. Its Petersson pairing is the integral of the three automorphic vectors, with the contragredient vector in the first slot. Use the same Petersson denominator and the same ordinary adjoint test at $p$ for both pairings. The three central characters multiply to one.

The global representation of $f_s$ is fixed by twisting by $\epsilon$, and the minus representation in the $Y$ slot is the plus representation twisted by $\epsilon$. On global automorphic forms the twist is multiplication by $\epsilon(\det g)$. Applying it to both the $f^\vee$ and $Y$ slots preserves the integrand pointwise. In the Whittaker models the operator is
$$
         M_v W(g)=\epsilon_v(\det g)W(g),\qquad M_v^2=1.          \tag{3}
$$
Take opposite additive characters in the dual slot and in the $Y$ slot. Equation (3) follows by taking the Whittaker integral, since all its unipotents have determinant one. In particular the global operator has these local components with multiplicative constant one. We use Whittaker newforms normalized by $W(1)=1$ before taking the Euler omissions and the marked dilation.

At a finite place where $\epsilon_v$ is unramified, (3) sends the normalized primitive newvector to that of the twisted representation: its newvector invariance and its value at one determine it. This applies regardless of ramification of the representation being twisted. Euler omissions commute with (3) when written as unit cutoffs in the Kirillov model. Equivalently on a vector with integral Fourier support the cutoff is one minus the average over the determinant-one upper unipotents $n(b/\ell)$, $b\bmod\ell$. In commuting (3) past a dilation $V_{\ell^j}$ the factor is $\epsilon_v(\ell)^j$, with either determinant convention because $\epsilon$ is quadratic. At 2 the $Y$ dilation in (1) has exponent one and $\epsilon_2(2)=-1$. This contributes exactly $-1$, including for nonconstant unramified $J$-branch parameters at 2. At 5 and all the other unramified places there is no such factor. At $p$, $\epsilon_p=1$, so the adjoint ordinary tests and both omissions introduce no comparison factor. At infinity the holomorphic vector for the positive-frequency Whittaker character and the antiholomorphic dual vector for the opposite character are both supported on positive determinant in their respective models. Their product contributes $+1$. Choosing the opposite global additive character reverses the two archimedean factors together.

It remains to compare the three-adic Whittaker models. Both quadratic fields $K$ and $J$ ramify at 3. Their weight variation at 3 is unramified and factors through the determinant after induction: on the local inducing field it is a norm power times an unramified character whose value on the uniformizer is fixed by its square. On the chosen progression of classical weights the finite sign is fixed. More explicitly a ramified prime ideal squares to $(3)$, giving the unramified variation $3^{s/2}$ in each of the two $J$ orientations. The unitary local representations of $f_s$ and of the $Y$ branches therefore agree with their central-weight local types up to determinant characters. In particular the two $Y$ models at 3 are the same normalized Whittaker representation: $\epsilon_3\circ N_{J_3/\mathbf Q_3}$ is unramified and its twist exchanges the two constituents at the central weight, while the normalized varying characters are the same in both constituents. The primitive newvectors have the same value one at the identity. The actual $3$-depletion and dilation of these equal vectors are identical; $\epsilon_3(3)=1$ because $3=N_{K_3/\mathbf Q_3}(\delta)$.

In this place there is still a possible sign. The first and third representations are each self-twisted by $\epsilon_3$. The operator $M_f\otimes1\otimes M_Y$ preserves the space of invariant trilinear forms by (3) because the two determinant characters cancel. This space has dimension at most one by [Prasad, Theorem 1.1](https://www.numdam.org/item/CM_1990__75_1_1_0/). We next exhibit a nonzero invariant form and compute the action on it. The resulting scalar applies to every choice of local test vectors, including the depleted and dilated ones in (1).

## The three-adic sign

Put $F=\mathbf Q_3$, $G=\mathrm{GL}_2(F)$ and fix the matrix model
$$
 \delta=\begin{pmatrix}0&-3\\1&0\end{pmatrix},\qquad
 b=\operatorname{diag}(u,-u),\quad u^2=-2,\quad u\equiv1\bmod3 .
$$
Let $\mathfrak A=\bigl(\begin{smallmatrix}\mathbf Z_3&3\mathbf Z_3\\ \mathbf Z_3&\mathbf Z_3\end{smallmatrix}\bigr)=\mathcal O_{K,3}+b\mathcal O_{K,3}$, and put $C=K_3^\times(1+3\mathfrak A)$. We may remove a Dirichlet determinant twist from $Y$ and put its inverse twist back in $X$ without changing the sign of the trilinear functional. Indeed the two twists cancel on the diagonal group and commute with (3). This reduces the finite character in the $Y$ slot at 3 to the sign on $\mathbf F_3^\times$ from the explicit representative of conductor $5\delta$. The $X$ slot is then fixed by $\chi_0\psi_0^c=\Omega^{-1}$. Shared unramified determinants are harmless for the same reason when redistributed between the slots.

The ramified level-three types of $V_f$ and $V_X$ are compact inductions of characters $\xi_f,\xi_X$ of $C$. Here the superscript $\vee$ takes $\xi_f$ to $\xi_f^{-1}$. For either type its restriction to principal $K_3$-units equals the inducing Hecke character and its character on $1+3\mathfrak A$ has the simple trace parameter in $K_3$. These are the odd ramified type and its tame rectifier in [Bushnell–Henniart, §§19–20](https://doi.org/10.1007/3-540-31511-X) and [their essentially tame correspondence](https://doi.org/10.1112/S0010437X05001363). The $X$ character has conductor $\delta^4$ since its last wild unit character is that of $\Omega^{-1}$ and the reduced $Y$ character is tame. Take $A_0=1+3\delta$ and $X_0=1-\delta=-2\omega$. The physical orientation in the doubly CM calculation gives
$$
 \xi_f(A_0)=\omega^2,\quad \xi_f(X_0)=1,\quad
 \Omega_3(A_0)=\Omega_3(X_0)=\omega^2 .
$$
On these principal units conjugation is inversion modulo rational principal units. Conjugating the reduced $X$ character therefore gives
$$
        \xi_X^c(A_0)=\omega^2,\qquad \xi_X^c(X_0)=\omega^2.       \tag{4}
$$

The two characters $\xi_f,\xi_X^c$ agree on $1+3\mathfrak A$. On $1+3\mathcal O_{K,3}$ their agreement follows from (4): modulo $1+\delta^4\mathcal O_{K,3}$ and rational units this subgroup is generated by $A_0$. On $1+3\mathbf Z_3$ their quotient is one since the $Y$ central character is trivial there; in fact all three reduced central characters are trivial on rational principal units. On $1+3b\mathcal O_{K,3}$ their trace characters are trivial because $\mathrm{tr}(K_3 b K_3)=0$. Every element $1+3(a+b d)$ factors into an element of $1+3\mathcal O_{K,3}$ and one of $1+3b\mathcal O_{K,3}$. The same diagonal and off-diagonal descriptions hold after conjugation by $b$.

For the $Y$ type at 3, the character $\psi_0$ of $K_3^\times$ is tame of conductor $\delta$, nontrivial on $-1$; its conjugate quotient is the nontrivial unramified quadratic character on $K_3^\times$. The induced parameter is irreducible of conductor two. It is also induced from the unramified quadratic extension of $F$ by its unramified self-twist. Thus the representation is depth-zero supercuspidal, compactly induced from $F^\times\mathrm{GL}_2(\mathbf Z_3)$ and its inflated cuspidal representation of $\mathrm{GL}_2(\mathbf F_3)$. Its central character on $-1$ is trivial, since the ramified quadratic character of $F^\times$ and $\psi_0|_{F^\times}$ are both $-1$ there. The resulting finite representation is the two-dimensional irreducible of $\mathrm{PGL}_2(\mathbf F_3)=S_4$ inflated from $S_3$. On $\mathrm{PSL}_2(\mathbf F_3)=A_4$ it has the two one-dimensional nontrivial characters of $A_4/V_4$. Write $n(t)=\bigl(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\bigr)$. The reduction of $X_0$ is the lower unipotent with entry $-1$, conjugate to $n(1)$ by the determinant-one Weyl matrix. Consequently the line on which $X_0$ acts by $\omega$ also has $n(1)$ acting by $\omega$. This is the required $Y$-character on $X_0$, by (4) and the dual first slot. Choose $v$ in this line inside the original maximal compact coset.

This vector is fixed by $1+3\mathfrak A$ and so is $R(\delta)v$, since $\delta$ normalizes $\mathfrak A$. The $X_0$ eigenvalue is unchanged under $R(\delta)$. The two vectors have disjoint supports in the depth-zero compact induction: $\delta$ has odd determinant valuation, outside $F^\times\mathrm{GL}_2(\mathbf Z_3)$. Their span contains a nonzero eigenvector $v_*$ for either square root of the central action of $\delta^2=-3$. Choose the root giving the inverse of $(\xi_f^{-1}\xi_X^c)(\delta)$. It is available because the product of the central characters of the three slots is trivial. The character of $v_*$ on $C$ is now exactly $(\xi_f^{-1}\xi_X^c)^{-1}$: the two characters already agree on the principal lattice group and on $X_0$, and the other generators of $K_3^\times$ are rational units and $\delta$. This retains the full ramified uniformizer.

To obtain a genuine $G$-invariant functional, take the $f^\vee$ basis vector supported on $C$ and the $X$ vector supported on $C b$. The latter is a $C$-line with character $\xi_X^c$ since $b$ normalizes $C$; projection by support onto that coset is $C$-equivariant. Project $Y$ to the required $C$-character with nonzero value at $v_*$, using compactness modulo the center. These projections give a $C$-functional on $\xi_f^{-1}\otimes V_X\otimes V_Y$ nonzero on the stated vectors. Compact-induction reciprocity extends it to the full $G$-trilinear functional. Equivalently sum the $C$ pairing over the translates of the compactly supported $f^\vee$ vector in $C\backslash G$. For its chosen basis vector only the identity coset remains. Thus the invariant line is nonzero.

It remains to determine (3) on these test vectors. Choose an additive character $\Psi$ of conductor $\mathbf Z_3$ with $\Psi(1/3)=\omega$. The action of $n(t)$ in the Kirillov model at argument $x$ is $\Psi(xt)$, with the opposite character for $f^\vee$. For $Y$ the eigenvalue $\omega$ of $n(1)$ forces $3x\equiv1\bmod3$ on the support of $v$. On $F^\times$, $\epsilon_3$ reads the residue quadratic character of the unit part and has $\epsilon_3(3)=1$; hence $M_Y v=v$. It also fixes $R(\delta)v$ and therefore $v_*$.

For $f$ the trace parameter on $1+3\mathfrak A$ is of the form $r+c\delta/27$ with $r\in F$, $c\in\mathbf Z_3^\times$. To see the scale, the off-scalar part is $d\delta$, and its trace on $3\delta$ is $-18d$. The value $\omega^2$ at $A_0$ gives $27d\equiv-1\bmod3$. Thus $c\equiv-1\bmod3$. On $n(9)$ the trace is $c/3$, since $\mathrm{tr}(\delta E_{12})=1$. The vector of the dual type supported on $C$ has eigenvalue $\omega^{-c}$ on $n(9)$. In its opposite Whittaker model this requires $\Psi(-9x)=\omega^{-c}$, or $27x\equiv c\bmod3$. Thus $M_f$ acts by $-1$ there. Evaluating the product operator on the nonzero functional above now proves
$$
           \ell_3(M_f u_f,u_X,M_Y u_Y)
                       =-\ell_3(u_f,u_X,u_Y)                       \tag{5}
$$
for arbitrary vectors. Rescaling $\Psi$ by a unit whose residue is $-1$ reverses the two separate signs but leaves (5) unchanged.

## The complete output projection

At 3 the normalized $Y$-newvector in the minus representation before twisting is the same local Whittaker function as the plus newvector, by the equality of the local representations. Thus after carrying the minus integral into the plus representation by the two global twists, (5) evaluates its comparison at 3. At 2 the factor is $-1$ from the physical $Y$ dilation and at all remaining places it is $+1$. This proves (2) for the primitive $f_s$ functional at the indicated classical weights. The argument transports the global integrand and uses multiplicity one locally; it is valid even if the global integral vanishes. It involves no choice of a square root of an absolute central-value formula.

For completeness, the cutoff on the output in (1) can be placed on the dual $f_s$ newvector in the comparison: the additive unipotent average is self-adjoint on the integral Fourier lattice (the classes $b$ and $-b$ occur together) and commutes with (3). Alternatively it can be kept on the product. There is no extra old projection hidden in the second choice. Each of $V_{f,2},V_{f,3},V_{f,5}$ is supercuspidal. At 2 and 5 this follows from the ramified tame cubic on the nonsplit inducing field, unchanged by an unramified determinant twist on the classical progression; at 3 it is the ramified type just computed. For the family at 2 and 5, the nonsplit local prime ideal is rational, so weight variation, after unitary normalization, does not change this assertion. Their primitive Kirillov vectors are the characteristic functions of the units, by the local newform theorem; see [Schmidt, §§1.2, 2.4](https://math.ou.edu/~rschmidt/papers/gl2.pdf). The theta series of the two finite ideal characters have Dirichlet nebentypes at their classical specializations. The dilation by six and the finite Euler omissions raise their levels inside standard $\Gamma_1$ spaces, so the marked product and its dual test have a common $K_1$ level. At any greater tame level the translates $V_{\ell^j}$ of the newvector, $0\le j\le r-a(V_{f,\ell})$, give the standard old basis of $K_1(\ell^r)$ invariants. Their supports are the disjoint annuli of valuations $j$. The output cutoff to unit arguments therefore leaves just the primitive line in the original isotypic component. At $p$ the ordinary eigenspace of the unramified $f_s$ system is one-dimensional: its two roots have distinct slopes, and higher old translates supply only additional generalized zero eigenvalues. Equivalently at $p$ one may carry the whole common ordinary local test through the comparison, since the local twisting character is trivial. Consequently the equality holds for the complete ordinary projection on the marked output at these arithmetic weights.

The two products have finite tame level independent of $s$ and give the analytic ordinary Petersson families on the disk specified above. The classical weights used in the argument accumulate at its center. This proves (2) as an analytic equality. At $s=0$ the two products in (1) are literally the same $q$-series, including all the Euler omissions and the dilation. The contribution from differentiating the moving $f$ functional on their difference is zero. We obtain
$$
     e_{f_{300}}^{\rm ord}
        \operatorname{dep}_{30}(H_X(z)\,\Delta_J(6z))=0,\qquad
     2\mathscr P_+'(0)=2\mathscr P_-'(0)
       =\mathscr P_{K,+}'(0)+\mathscr P_{K,-}'(0).                 \tag{6}
$$
All equalities concern this single selected marked pair. In particular (6) identifies the projection of each $J$ tangent with a specified scalar on that pair; it supplies no nonvanishing assertion for their common scalar, for the sum over the other Hamilton pairs, or for the usual primary group.
