# R1927 — One infinite sequence with every even reference moment primitive and arbitrary Selmer rows

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-infinite-sequence-with-every-even-reference-moment-primitive-and-arbitrary-selmer-rows.md)。以下保留全部证明正文。

# One infinite sequence with every even reference moment primitive and arbitrary Selmer rows

Take $E:y^2=x^3+225$, $R:y^2=x^3-1800$, $K=\mathbf Q(\sqrt{-3})$ and any sufficiently large inert study prime $p$. Fix an arbitrary sequence $H_i\ge1$ of required depths. We construct an infinite sequence of distinct rational primes $q_i$ inert in $K$ with $p^{H_i}\mid q_i+1$ such that

* For **every nonempty finite even subset** $S$ of the sequence, the full diagonal reference moment
$$
             M_R(S)=\sum_{(u_t)_{t\in S}}
                     f_R\left(\prod_{t\in S}t_{u_t}\right)
                                        \prod_{t\in S}\ell_t(u_t)             \tag{1}
$$
is nonzero modulo $p$. The $f_R$ in this formula is the cleared rational $R,R$ row of [the two-prime calibration](../notes/2026-12-08-the-two-diagonal-tables-and-the-mordell-weil-calibration-of-the-mixed-symbol-at-inert-primes.md). All first lines enter at every letter and each log is nonzero modulo $p$.
* The unramified evaluation on the **whole** $\operatorname{Sel}_p(E/\mathbf Q)$ can be prescribed at each new prime independently, allowing dependence on all previous choices. Use a marked generator of the rational fixed line of $E[p]$ there for its scalar coordinate. In particular the row may be zero.

At each step the choices contain a Chebotarev set of positive density. The conclusion for a given $S$ is at its actual common depth $h_S=\min_{t\in S}v_p(t+1)$, so the reference coordinate is a unit modulo $p^{h_S}$. There is no bound on $|S|$ in terms of $p$. The construction uses a fixed skew matrix with all upper entries equal to $-1$ in a suitable ordering, avoiding any finite-field estimate for a union of exponentially many exceptional subspaces.

## 1. A canonical generator and individually normalized singular classes

Use the residual CM module $V=R[p]$ over $K$, with scalars $k=\mathbf F_{p^2}$. Let canonical mean the full local condition at $p$ and the usual conditions elsewhere. Recall the initial facts proved in the two-prime calibration. The reference usual group is zero and the canonical group is a line, with generator the empty Robert class. Its study functional $p\exp^*/(p+1)$ modulo $p$ is nonzero and has the finite condition as its local kernel. At any admitted prime $t$ where that class has nonzero unramified evaluation, the actual one-letter class is nonzero, lies in the transverse line locally and is finite at $p$. For the last assertion the one-letter Robert array is a multiple of the norm by the negative primitive sign. Its full derivative has zero study functional, and the transverse value is nonzero by the finite–singular relation. We use precisely the maximal ray $p$-quotient at each letter, so the transverse lines are fixed independently of which other letters occur.

Complex conjugation is semilinear on $V$ and on these cohomology spaces. Choose a fixed generator $z$ of the empty canonical line invariant under conjugation, rescaling by a nonzero element of $k$. At a selected $t_i=q_i$ write $e_i=\operatorname{loc}_{t_i}z$. It is a nonzero invariant generator of the unramified line. Take the local Tate pairing on $H^1(K_{t_i},R[p])$ using the ordinary Weil pairing to $\mu_p$ and the invariant in $\mathbf F_p$. It is symmetric, by the two alternating signs, and Galois invariant. The unramified and transverse lines are isotropic and perfectly paired. Indeed on the trivial local representation the latter is given by a single tame quotient, and each line pairs trivially with itself by the alternating cup product on scalar characters. The pairing remains perfect on the two invariant $\mathbf F_p$-lines since opposite eigenspaces are orthogonal and $p$ is odd.

Choose a conjugation-invariant representative $x_i$ spanning the one-letter modified canonical line, normalized by
$$
                \langle \operatorname{loc}_{t_i}x_i,e_i\rangle_{t_i}=1.
$$
This line is conjugation stable and is entirely finite at $p$. The normalization is legitimate by semilinear descent and the nonzero transverse value. The classes $z,x_1,\ldots,x_j$ are independent over $k$ by their distinct singular positions. In the canonical group relaxed at $t_1,\ldots,t_j$ they form a basis. The singular projections have target dimension $j$ and their common kernel is the original line.

For $i\ne j$ write $\operatorname{loc}_{t_i}x_j=a_{ij} e_i$. The coefficients belong to $\mathbf F_p$ by invariance. By global duality applied to $x_i,x_j$, which are finite at the study prime, we have
$$
                             a_{ij}+a_{ji}=0 .                      \tag{2}
$$
There is no diagonal entry because the class at its own prime is transverse. We set $a_{ii}=0$.

## 2. Appending as many primes as desired

At the next letter $t_i$ require that $z$ have nonzero value and
$$
              \operatorname{loc}_{t_i}x_j
                          =\operatorname{loc}_{t_i}z\qquad(j<i).   \tag{3}
$$
Simultaneously prescribe the values of a rational basis of the usual residual Selmer group of $E$.

Here is the full independence justification. Restrict to the absolute group of $K(E[p^{H_i}],R[p^{H_i}],\mu_{p^{H_i}})$. Evaluation becomes a homomorphism on this group. Its restriction on cohomology is injective for each module by the central-scalar lemma, since the torsion extension is abelian over $K$ and contains an element acting by a nonidentity scalar on the corresponding residual module. The invariant rational Selmer basis remains $k$-independent over $K$: restriction at the quadratic extension is injective and the invariant space has scalar extension to the full semilinear space. The two residual modules are nonisomorphic simple $\mathbf F_p$-modules of the prime-to-$p$ residual image, with endomorphism fields $k$. Indeed the inert study inertia has the full residue scalars on both and $R$ differs by the nontrivial quadratic $\chi_{-8}$ unramified there. Thus they are neither equal nor related by coefficient conjugation. The joint evaluation image is a submodule under this residual action. In each isotypic part a proper submodule would yield a nonzero $k$-linear relation among the restrictions by semisimplicity. Hence the full product is attained.

Take rational Frobenius represented by $cg$ with $c$ complex conjugation and $g$ in this torsion kernel. The evaluation at the prime of $K$ is the evaluation on $(cg)^2$, giving $1+c$ on each prescribed value as all the classes were chosen invariant. This surjects onto the fixed lines. Chebotarev on the finite extensions cut out by the cocycles therefore enforces (3), the independent original Selmer row and $t_i\equiv-1\bmod p^{H_i}$. We exclude the finitely many primes used so far and the fixed exceptional places. The rows can be read with a chosen Frobenius representative, or up to a common nonzero scalar on changing the local generator.

Consequently $a_{ij}=1$ for $i>j$ and $-1$ for $i<j$, by (2). Only one simultaneous prescription on an independent basis is used at each step.

## 3. The actual Kolyvagin generator on every subset

For an arbitrary finite subset $S$ use only the $x_i$ for $i\in S$ and order them by the construction. The canonical group with transverse conditions on $S$ consists of the combinations $a z+\sum_{i\in S} b_i x_i$ with
$$
                             a{\bf1}+A_S b=0,\quad A_S=(a_{ij})_{i,j\in S}.
$$
Subtracting consecutive equations shows $b_{j+1}=-b_j$ in the ordered list. With $b_1$ the first coefficient, for even positive size the first equation gives $a=-b_1$ and $\sum b_i=0$. For odd size it gives $a=0$ and $\sum b_i=b_1$. In both cases this is a line. Every nonzero element evaluates nontrivially at any later selected prime, by (3), since $a+\sum b_i$ is nonzero. The same holds for the empty line. At even size the study functional of every generator is nonzero because it reads only the coefficient of $z$.

The corrected residual Robert class at $S$ generates this line. Induct through the selected indices of $S$, starting with the primitive empty class. At the next prime the finite value of the preceding generator is nonzero by the calculation just made. The finite–singular relation gives a nonzero singular value for the next class. We use [Burns–Sakamoto–Sano II, §6.3 and Theorem 6.12](https://arxiv.org/pdf/1805.08448) with exactly the canonical data of [the full derivative calculation](../notes/2026-12-11-both-study-prime-types-on-one-bounded-integer-brandt-table-and-the-absolute-factor-twenty-four.md). The same hypotheses hold for $R$ by its nontrivial residual CM character, the cyclotomic direction and the good Frobenius absolute values. All rational inert letters are admissible at precision $p$, and every cross Frobenius at a different letter is trivial on its ray $p$-group, since the rational generator has trivial class in that circle. In the determinant correction every nonidentity permutation uses such an off-diagonal first augmentation coefficient. Thus the raw product of the full cyclic derivative operators gives the same class, up to choices of generators. No factorial depending on $|S|$ occurs.

It follows at every even $S$ that the mixed coefficient of the full Robert array $Z_R(S)$ is a unit modulo $p$. Here we mean the coefficient of $\prod_{i\in S} X_i$, $X_i=\sigma_i-1$, in the group algebra reduced modulo $p$. The identification follows by applying the integral study functional to all translates, exactly as for two letters. The study prime is inert with rational generator and splits completely in the auxiliary ray product. Reducing one coordinate of the array by forgetting any letter gives zero modulo $p$, by the deleted inert Euler factor $1+1/t$ at that letter.

## 4. From the full array to the diagonal table

For clarity, write $e_i^0=p^{-k_i} \sum_{g\in G_i}g$ with $k_i=v_p(t_i+1)$ and $G_i$ the full cyclic ray $p$-quotient. The characteristic-zero primitive part
$$
                       Z_R^\circ=\prod_{i\in S}(1-e_i^0)\,Z_R(S)
$$
is integral. Indeed every pushforward omitting a subset $J$ is the lower array times the deleted factors $\prod_{i\in J}(1+1/t_i)$, since the omitted primes split at the other letters. Use the compatible smoothed system with the same choices throughout. This cancels the exact denominator $\prod_{i\in J}p^{k_i}$ in the corresponding summand. Each nonempty correction contains a norm polynomial reducing to $X_i^{p^{k_i}-1}$ in a variable in $J$, so the full first mixed coefficient is unchanged. This deals also with corrections in which the lower character is nontrivial.

The diagonal array $\Theta_R(S)$ has exactly zero marginals since $a_{t_i}(R)=0$. At characters nontrivial on every letter multiply the same local comparison as in the two-prime calibration. Each new probability factor is $t_i/(t_i+1)^2$, and its unaveraged sum restores $(t_i+1)^2$. The old torus and period constants are unchanged: the twists have odd order and are trivial on rational scalars and on the class of the ramified old uniformizer. The right side uses the two opposite primitive CM values, given by the full Robert array there. At any character trivial in a coordinate both sides vanish after the indicated projection. Thus
$$
        \Theta_R(S)\Theta_R(S)^\iota
                =\mathcal U\left(\prod_{i\in S} t_i\right)
                                      Z_R^\circ (Z_R^\circ)^\iota ,
$$
where the fixed normalizations and the smoothing and Artin units have invertible augmentation, and $\iota$ inverts group labels. This identity uses no division by a central value. At a fully ramified character the primitive projection is the identity.

Take the coefficient of $\prod X_i^2$ modulo $p$. Each factor has zero marginals, so each must supply one power of each variable. The cyclic relations modulo $p$ are $X_i^{p^{k_i}}=0$, and the simultaneous inversion sign is $+1$ for even $S$. Hence the square of (1) is a unit by Section 3. This proves the assertion for the entire infinite sequence.

For pairs in this sequence one can therefore use the full-depth test of [the common sign comparison](../notes/2026-12-11-one-sign-on-the-whole-inert-auxiliary-product-and-the-full-depth-diagonal-comparison.md) on **every edge**, with arbitrary prescribed original residual rows at the vertices. Nonvanishing of the original $E$ moment for infinitely many study primes remains the required arithmetic step.
