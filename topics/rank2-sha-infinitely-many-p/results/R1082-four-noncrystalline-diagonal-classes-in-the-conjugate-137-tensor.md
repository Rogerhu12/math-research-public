# Four noncrystalline diagonal classes in the conjugate 137 tensor at the same tame angle

**已证明。** 对固定曲线 $F:y^2=x^3+35x$、共轭的 $137$ 标记，以及同一个双惰辅助素上的每个非平凡角，两个权一因子的四组普通化给出四个独立的实际广义 Kato 类。每个类都在相应的一个诱导分量中有非零的 Bloch–Kato 对偶指数。这里使用同一个权二普通根。结论在系数域上成立。原 $E_{137}$ 标记的相应局部读数仍为零。

## The arithmetic point

Use the primes, local point conditions, periods and primitive eigenforms of [the fixed rational quartic-twist construction](R1082-a-fixed-rational-quartic-twist-of-analytic-rank-one-and-its-two-gaussian-triples-at-137.md). Thus $I=\mathbf Q(i)$, $p$ splits in $I$ and $\mathbf Q(\sqrt{-7})$, $\chi_{137}(p)=-1$, $\chi_5(p)=1$, and the fixed exceptional primes of that construction have been omitted. The auxiliary $q$ is inert in both fields, $p^a\parallel q+1$, and $\eta$ is any character of order $p^b$ on the specified Gaussian circle, $1\le b\le a$. Fix a coefficient field $\Phi/\mathbf Q_p$ containing these character values. Use the same $\overline{\mathbf Q}$ embeddings into $\mathbf C$ and $\overline{\mathbf Q}_p$ throughout. Write $\mathfrak p$ for the prime of the $p$-adic embedding and $\bar{\mathfrak p}$ for its conjugate; choose the Gaussian character $\psi$ so $\psi(\bar{\mathfrak p})$ is a unit. The weight-two form is the ordinary refinement of $F$ at that unit-root orientation.

In the notation of the linked construction set
$$
 \lambda_0=\psi uw,\qquad \lambda_1=uv\eta,\qquad
 \lambda_2=wv\eta^{-1}.
$$
Here $u,w$ are the two Gaussian quartic twists with squares $\chi_{-7}\circ N$ and $\chi_5\circ N$, while $v$ is the quadratic character supported on the designated prime over $137$. This is the $h'$ tensor. For $i,j\in\{1,c\}$ put $\nu_{ij}=\lambda_0\lambda_1^i\lambda_2^j$. The four actual characters are
$$
 (\nu_{11},\nu_{cc},\nu_{1c},\nu_{c1})
 =(\psi_{35},\,\psi_1,\,\psi_{959}\eta^2,\,\psi_{685}\eta^{-2}).
$$
All four $L(\nu_{ij},1)$ are nonzero, and their induced representations have zero usual rational $p$-Selmer group. The fixed curves $E_1,E_{35}$ use the rank-zero results. The two moving factors use the actual connected trace kernels with the two independent reductions at $q$ in the linked argument. These inputs cover every $b$ on this same circle.

Write $g=\theta(\lambda_1)$ and $h'=\theta(\lambda_2)$. Their pairs of roots reduce to pairs with ratio $-1$, as follows from the two quadratic conditions on $p$ above and $\eta\equiv1$ modulo the maximal ideal of $\Phi$. Each of $\lambda_i,\lambda_i^c$ therefore defines a distinguished ordinary branch at the same unrefined weight-one form. Passing back from the refined form to its primitive Galois representation uses the ordinary eigenprojector with denominator the difference of the two roots, which is a unit. At weight two the unit root and nonunit root are distinct. The induction of $\lambda_0$ is residually irreducible since the two inducing characters differ on inertia at the split study prime, and complex conjugation interchanges the lines. The product of the three nebentypes is trivial and $h_I=1$.

## The four critical Katz values

We use Castella's geometric reciprocity normalisation: for a Hecke character $\xi$, its $p$-adic avatar has value $\iota_p(\xi(\mathfrak l))$ on the inverse Artin symbol at every prime $\mathfrak l$ away from the conductors and $p$. For each $\nu=\nu_{ij}$ its idelic infinity type is $(-1,0)$ and that of $\xi=\nu^{-1}$ is $(1,0)$. Thus $\xi$ lies in the interpolation range $k=1,j=0$ of Theorem 2.1.1. With the ordinary CM period $\Omega_p$ and its matched complex period $\Omega_\infty$, that theorem gives
$$
 \mathcal L_{p,C}(\nu^{-1})
 ={\Omega_p\over\Omega_\infty}
 \left(1-{\nu(\mathfrak p)\over p}\right)
 \left(1-{1\over \nu(\bar{\mathfrak p})}\right)
 L^{(C)}(\nu^{-1},0).
$$
The equation uses the usual embedded algebraic ratio to the complex period. Indeed all four characters are unramified at $p$. In the modified factor $L(0,\xi_{\mathfrak p})/(\varepsilon(0,\xi_{\mathfrak p})L(1,\xi_{\mathfrak p}^{-1}))$, the unramified epsilon is one for the conductor-zero additive character. The numerator puts back the $\mathfrak p$ Euler factor deleted in $L^{(pC)}$, leaving the displayed $\bar{\mathfrak p}$ deletion and $\mathfrak p$ numerator. Each $\nu(\mathfrak p)\nu(\bar{\mathfrak p})=p$. The two displayed factors coincide and are nonzero: the complex absolute value of either Frobenius root of $\nu$ is $\sqrt p$. For the complex comparison $\nu^{-1}=\nu^c/N$ on unramified ideals, hence $L(\nu^{-1},0)=L(\nu^c,1)=L(\nu,1)$ on conjugating the ideal sum. Additional removed tame factors have the form $1-\nu(\mathfrak l)^{-1}$ up to conjugation and are nonzero by the same absolute-value calculation. Thus every one of the four Katz evaluations at this particular point is nonzero. [Castella, §2.1 and Theorem 2.1.1](https://arxiv.org/pdf/2204.09608)

For the two weight-one branches chosen as $\lambda_1,\lambda_2$, take $S_1=S_2=u_p-1$, $u_p=1+p$. Both $W_1=u_p^{-1}(1+S_1)^{1/2}(1+S_2)^{1/2}-1$ and $W_2=(1+S_1)^{1/2}(1+S_2)^{-1/2}-1$ vanish. In the order above the four factors of Proposition 3.3.1 are
$$
 \mathcal L_{p,\nu_{11}}^-(W_1)^\iota,\quad
 \mathcal L_{p,\nu_{cc}}^-(W_1),\quad
 \mathcal L_{p,\nu_{1c}}^-(W_2)^\iota,\quad
 \mathcal L_{p,\nu_{c1}}^-(W_2).
$$
The involution $\iota$ is group inversion and fixes augmentation. The definition before that proposition twists the Katz measure by $\nu^{-1}$ before projecting, so at $W=0$ every factor is exactly the critical evaluation just computed, with the indicated tame modulus. Their product is the square of the $F$-dominant triple product function up to a nonzero scalar over the coefficient field. Changing a tame test by a fixed normalisation of nonzero local trilinear value at the point merely contributes its nonzero comparison there. No uniform valuation bound for this comparison is needed. [Castella, Proposition 3.3.1, equations (3.8)–(3.12)](https://arxiv.org/pdf/2204.09608)

## The tame test at two

The squarefree common-level hypothesis of the general interpolation formula requires care at $2$. At $q$ the weight-two representation is spherical, at $137$ it is also spherical, at $5$ the $g$ factor is spherical and at $7$ the $h'$ factor is spherical. These places have common conductor exponent zero and the ordinary local tests of Hsieh apply. In particular the possible exceptional factor at $q$ is a nonzero rational number even when $p\mid q+1$.

At $2$, $u$ is unramified on $I_2$ by the dyadic calculation in the fixed quartic-twist construction, as are $v,\eta$. Thus the $g$ factor is the principal series $\chi\boxplus\upsilon$ with $\chi$ unramified and $\upsilon$ an unramified twist of $\chi_{-4,2}$ of conductor exponent two. The $h'$ factor is irreducible dihedral locally: $w^c/w=w^{-2}$ is the nontrivial unramified quadratic on $I_2$, taking value $-1$ on $1+i$. The elliptic factor $F$ is also supercuspidal. It has potentially good reduction, no monodromy and trivial central character in unitary normalisation, with odd conductor exponent five. A principal series with that central character has even conductor. The local tensor $F\otimes h'$ splits as induction of two nontrivial characters on inertia: over $I_2$ the two inducing products are unramified twists of $\psi$ because $u,w^2$ are unramified there. Their inductive standard factors are one, so $L(s,F_2\times h'_2)=1$.

Here is the local test also for principal conductor exponent two. Put $n=\max(c(F_2),c(h'_2))$, write $a(t)=\operatorname{diag}(t,1)$ and let $e(1)=1$ be the standard induced new section supported in $BK_0(4)$. Use $e^\star=\rho(a(2^{2-n}))e$. The lower-row ratio of $k a(2^{2-n})$ is the lower-row ratio of $k$ multiplied by $2^{2-n}$. Consequently the section on the maximal compact is supported exactly on $K_0(2^n)$; the other projective chart cannot enter this support. Its value at identity is $(\chi|\cdot|^{1/2})(2^{2-n})$. Write the other two normalized new Whittaker functions with opposite additive characters. On the diagonal they are both $\mathbf1_{\mathbf Z_2^\times}$ by the supercuspidal newform formula. The lower unipotents $\bar n(x)$ for $x\in2^n\mathbf Z_2$ fix both. Hsieh's unfolded integral therefore gives
$$
 \Psi={\zeta_2(2)\over\zeta_2(1)}\,2^{-n}
                 (\chi|\cdot|^{1/2})(2^{2-n})\ne0.
$$
Here the additive measure of $\mathbf Z_2$ and the multiplicative measure of $\mathbf Z_2^\times$ are one. The right characters on the compact diagonal cancel by the central-character condition. The dual integral is the local functional equation applied to this one. Its gamma factor at $1/2$ is nonzero, since the two supercuspidal Rankin factors against the unramified $\chi$ and its dual are one. Hsieh's Corollary 5.2 and Lemma 6.4(1) then give a nonzero normalized trilinear integral. This direct computation uses the proof of Proposition 6.10, whose printed small-conductor hypothesis is $c(\upsilon)\le1$. The single translate here is its $c(\upsilon)-n$ translate for the actual higher conductor. In the interpolation proof, at finite $p$-power weight characters the smooth local families at this ramified quadratic prime are unramified twists of these same types: an unramified character on $I_2$ extends to an unramified one on $\mathbf Q_2$ as the residue degree is one. Translation, unramified Frobenius factors, and the epsilon factors of fixed inertia type change the normalisation only by powers of the corresponding nonzero Frobenius parameters. These are group-like units on the weight branches. The direct tame translate is a degeneracy map at fixed level and can be used in both the family of diagonal classes and its reciprocity functional. This pays the only common non-squarefree place without treating the two dihedral factors as principal series. [Hsieh, Corollaries 3.13 and 5.2, Lemma 6.4 and §6.5](https://arxiv.org/pdf/1705.02717)

## The four actual classes

Use the specialized diagonal class with these tame tests. Theorem 5.1.1 identifies the Perrin–Riou functional of its localization with the $F$-dominant function itself. At weights $(1,1)$ its interpolation formula is a nonzero scalar $c_{1,1}$ times the Bloch–Kato dual exponential on the exceptional local summand. This specialization is evaluation of an actual class. It involves no division by $W_1,W_2$ or any vanishing interpolation factor. Formula (5.2) is an isomorphism on the indicated local line in characteristic zero. Thus the specialized diagonal class has nonzero dual exponential. [Castella, Proposition 4.3.2 and Lemma 4.3.3, Theorem 5.1.1, equation (5.2) and the argument of Lemma 6.1.2](https://arxiv.org/pdf/2204.09608)

For clarity one can retain all four ordinary refinements in the same primitive tensor. Write $(r_1,r_2)\in\{1,c\}^2$ for the inducing characters $\lambda_1^{r_1},\lambda_2^{r_2}$ of the two distinguished branches. The four Katz evaluations are permuted. The exceptional, reversed Selmer summand at the specialized point has character $\lambda_0\lambda_1^{r_1c}\lambda_2^{r_2c}$ in the notation $T_\nu$ of Castella. The three other summands satisfy ordinary Bloch–Kato conditions. This last assertion can also be read directly from the two local induced lines at each of the split places in the decomposition (4.4) and Proposition 4.3.2 and Lemma 4.3.3: only the $cc$ choice reverses the two conditions. Unramified at $p$, the weight-two unit-root quotient has no invariant vectors by its complex absolute value; the ordinary condition agrees with the finite one over $\Phi$. Thus all three unselected components vanish globally by their zero usual groups. With the primitive Galois representations identified by the two ordinary degeneracy maps, the surviving characters are
$$
\begin{array}{c|cccc}
 (r_1,r_2)&(1,1)&(c,1)&(1,c)&(c,c)\\ \hline
 \text{noncrystalline component}&
 \psi_1&\psi_{959}\eta^2&\psi_{685}\eta^{-2}&\psi_{35}.
\end{array}
$$
The characters define four different induced representations (the fixed two already differ on tame inertia, as do the moving two, and their conductor at $q$ separates moving from fixed). Their direct decomposition proves linear independence of the four true classes over $\Phi$.

Replacing $v$ by $v^c$ in $\lambda_2$ is the global $\chi_{137}$ twist of the tensor. It replaces the fixed $\psi_1$ by $\psi_{137}$ in the initial reversed slot. The latter contributes its zero central value to the product for every refinement. Hence the same four local dual exponential readings there vanish. A global comparison producing a nonzero class with the original $\psi_{137}$ strict local condition remains open.

The sources used here are F. Castella, *Generalised Kato classes on CM elliptic curves of rank 2*, 2026 author version, and M.-L. Hsieh, *Hida families and p-adic triple product L-functions*, 2021 version. The displayed conductor-two local unfolding is proved above; it is not claimed to be included in the printed conductor-at-most-one statement of Hsieh's Proposition 6.10.
