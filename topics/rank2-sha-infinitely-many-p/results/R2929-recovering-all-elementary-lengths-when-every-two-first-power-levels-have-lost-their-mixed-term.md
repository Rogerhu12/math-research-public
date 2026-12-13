# R2929 — Recovering all elementary lengths when every two first-power levels have lost their mixed term

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-recovering-all-elementary-lengths-when-every-two-first-power-levels-have-lost-their-mixed-term.md)。以下保留全部证明正文。

# Recovering all elementary lengths when every two first-power levels have lost their mixed term

Fix a sufficiently large study prime $p$ of either type, $a\ge1$ and $R=O/p^a$. In the [general squarefree weight-one quotient](../notes/2026-12-13-the-exact-weight-one-quotient-without-mutual-splitting-and-a-simultaneous-sign-average-at-every-squarefree-level.md), require all auxiliary primes to be regular and impose the opposite of mutual splitting:
$$
                    c_{ij}=h_j(\pi_i)=1\pmod{p^a}
                                  \qquad(i\ne j).                         \tag{1}
$$
Here $\pi_i$ generates the chosen prime over $q_i$ and the labels are compatible with the split orientations. Keep scalar cubic Frobenius and the conditions defining $L_S$. At every two-letter sublevel the entire mixed term in this weight-one space has disappeared, even modulo $p$.

Write $2k=\dim\operatorname{Sel}_p(A/\mathbf Q)$, $A:y^2=x^3+225$. Let $e_1\le\cdots\le e_k$ be the finite reduced elementary lengths of the usual primary counted once per alternating pair, followed by $1+\operatorname{corank}\Sha(A/\mathbf Q)[p^\infty]/2$ infinities, and $E_j=\sum_{i\le j}e_i$, $E_0=0$. For a list $S$ write $C(S)$ for the minimum truncated valuation of the **single fixed horizontal CM functional** on $L_S$.

For $2\le m\le k$, $m<p$, the following minima hold:
$$
 \begin{split}
      \min_{|S|=2m} C(S)&=\min(a,E_{k-m}),\\
      \min_{|S|=2m-1} C(S)&=\min(a,E_{k-m+1}).                           \tag{2}
 \end{split}
$$
For one and two letters both minima are $\min(a,E_{k-1})$, including when $k=1$. One list can attain all these minima on its prefixes. Without the restriction $m<p$ the first equality still holds **after pairing** the letters as below, using only the corresponding subspace of $L_S$. Thus there is no restriction on residual dimension for recovering all lengths by the paired tests. For $2\le k<p$ the first level giving a unit on the entire kernel has exactly $2k$ letters.

## The algebra and the upper bound on degree

In the ring with $z_i^2=0$ let $w=\prod_i(1+z_i)-1$. The extra relations of the general quotient reduce to $z_i w=0$ for every $i$. Indeed $z_iw_i=z_iw$, which also implies $w^2=0$ and $w_i=w-z_i$ in the quotient. Make the invertible triangular change
$$
                 y_i=z_i\prod_{j<i}(1+z_j).
$$
It preserves the square-zero relations, and the additional ideal becomes $y_i\sum_j y_j=0$ for all $i$, since the sum telescopes to $w$. In degrees $d\ge2$ the quotient is consequently the cokernel of multiplication by $\sum y_i$ from degree $d-1$ to $d$ in the square-zero polynomial algebra on $s=|S|$ letters.

When $d>s/2$ this map is onto if $p>s-d+1$. Indeed by complement it suffices that the inclusion matrix sending $t$-sets to all containing $(t+1)$-sets is injective modulo $p$ for $t=s-d$, $s\ge2t+1$, $p>t+1$. This is a special case of [Wilson's diagonal form, Theorem 2](https://www.sciencedirect.com/science/article/pii/S0195669813800467). Directly, if sums of coefficients on every $(t+1)$-set vanish, subtract two equations differing by one letter. The differences of coefficients under this exchange on $(t-1)$-sets satisfy the same hypothesis on $s-2$ letters. Induction from $t=0$ shows all coefficients equal, then $t+1$ times the common value is zero. Reduction and Nakayama prove surjectivity over $R$. Thus for $s=2m$ or $2m-1$ in (2) every degree above $\lfloor s/2\rfloor$ vanishes. This applies to the original augmentation filtration since the variable change is triangular at the origin. At $s=1$ the surviving top degree is one.

For $2m$ letters, without a size restriction, there is always a quotient
$$
     z_{2i-1}\mapsto t_i,\qquad z_{2i}\mapsto-t_i,\qquad
           R[t_1,\ldots,t_m]/(t_1^2,\ldots,t_m^2).                       \tag{3}
$$
Indeed $w$ maps to zero. On an odd list use this on the even prefix and send the last variable to zero. By duality (3) gives the paired subspace in the assertion. Its mixed coefficient is the alternating sum over the $2^m$ choices of one letter from each pair at the **common full level**, before discarding any Euler factors.

## Simultaneous prescription with all cross labels nonzero

We explain why (1) can be combined with arbitrary residual alternating first-obstruction matrices on the rational Selmer space. Use the original [commutator construction](../notes/2026-12-13-a-single-scalar-for-all-initial-cubic-brandt-moments-and-their-genuine-cm-poincare-pfaffians-at-arbitrary-tame-depth.md), with the controlled extension unramified outside $2,3,5,p$, fixing the cubic field, acting by $-1$ on elliptic torsion, and fixing $\mu_{p^a}$. This is the prescription of the residual algebraic first obstructions; no auxiliary geometric representatives need to be added. One can first prescribe the cyclotomic depth and lift the order-two baseline, then use commutators over the abelian base to specify the alternating matrix.

Add letters successively. Over $K(\mu_{p^a})$, the required splitting data for the next letter are the previous degree-$p^a$ angular fields and the radicals
$$
                          (\pi_i/\bar\pi_i)^{1/p^a}.
$$
The first family fixes the labels of the new generator in all previous quotients by ideal reciprocity. The second fixes the labels of the previous generators in the new quotient by the power residue character at the new marked prime, normalized by the chosen root of unity. Each individual angular or radical extension is totally ramified of full indicated degree at the corresponding marked prime above $q_i$, by local ring class reciprocity or valuation one respectively. These assertions persist over the cyclotomic base since it is split there.

For completeness, in the compositum the restriction image of inertia at the marked old $q_i$ surjects separately to both of its cyclic factors, fixes all other factors and fixes the original control field at this step. To get independent translations, take also conjugates by lifts of $\operatorname{Gal}(K(\mu_{p^a})/K)$. This acts trivially on the ring class translations and by the cyclotomic scalar on the radical translations. A scalar not one modulo $p$ separates the two by subtraction. The conjugates still fix the old control field by normality, so both translations can be prescribed independently, even jointly for all previous $i$. The place and power-residue orientation can be fixed in applying Chebotarev. If rescaling the new log coordinate rescales the resulting matrix, the same normalization is used for the original prescription (only a unit on a specified plane will be needed below). This proves successive positive-density existence, with no independence assumption on unknown Selmer lengths.

## Leading coefficients with the physical CM test

The class of the original principal part in the Hecke algebra is a unit times the image of the native table by the general quotient theorem. Its content, defined by all $R$-linear functionals, is unchanged by a unit. By the original alternating presentation this table can in turn be replaced for content by the Pfaffian of the actual minimal Selmer matrix. The projection to any displayed quotient preserves the equality of principal ideals. Write its constant matrix in alternating elementary planes as in [the integral elementary-length calculation](../notes/2026-12-13-all-elementary-lengths-from-squarefree-mixed-moments-with-every-single-axis-obstruction-zero.md). Order the planes starting with the largest lengths when prescribing the moving entries.

In any expansion term of degree at most $m$ at most $m$ pairs can be nonconstant, so at least $k-m$ constant planes are needed, of total length at least $E_{k-m}$. This argument uses ordinary linear entries here, with no clearing of the first matrices. By the degree bound it applies to all terms on the indicated $2m$-letter levels for $m<p$, and to the paired quotient at arbitrary $m$. On $2m-1$ letters the analogous bound is $E_{k-m+1}$ in the stated range. These divisibilities imply the bounds on all linear readings.

Now prescribe the first letter of each successive pair to give just the unit alternating plane in the ordered residual basis and the second to have zero first matrix. After (3) the linear differential on the $i$th variable is their difference modulo $p$, hence exactly the chosen plane up to a unit. Here we use the common identification at augmentation of the integral presentation with the original paired obstructions, as in the linked elementary-length proof. The alternating elementary basis can be taken in the rational study lattice with the common CM scalar separated, using the original rational duality on the augmentation complex. Equivalently the leading polynomial in the prescribed rational alternating entries is nonzero after scalar extension by evaluating at the elementary planes. For simultaneous attainment in a basis over an extension one can also use the following rational flag argument: the residual radicals of the successive length pairings are defined over the rational residue field by the original ordinary Selmer complex and its alternating duality. Successively split the nonsingular quotients in symplectic pairs over that field and lift the pairs; this is the ordinary alternating elementary reduction.

If $E_{k-m}<a$, the coefficient of $t_1\cdots t_m$ after division by $p^{E_{k-m}}$ is nonzero modulo $p$. Indeed fewer than $m$ moving pairs force strictly higher constant content, and the surviving linear terms specify the $m$ distinct removed planes. In particular no $m!$ occurs, including at $m\ge p$. Every smaller degree has higher content, and all changes of origin and other unit factors retain this coefficient up to their constant units at the stated precision. The same argument applies on odd prefixes with the last variable set to zero; on the first letter itself use its prescribed first plane. This proves the assertions. One could alternatively obtain the minimum at each size separately by multilinearity of the nonzero leading polynomial in independent alternating matrices over $\mathbf F_p$.

Thus the loss of the two-letter mixed terms at first-power level does not prevent reading the entire elementary list. The original missing infinitude requires controlling the values on the specified CM principal part, beyond the possible sizes of the Hecke algebras.
