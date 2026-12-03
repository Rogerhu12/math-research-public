# R7. The four fixed-point logarithms on the two original curves

**已证明。** 对每个素数 $p$，取两条原曲线上各两个独立有理点。这四个椭圆对数连同 $1$ 在 $\overline{\mathbf Q}$ 上线性无关。每对点的对数比均为超越数。以下结论约束固定点互反式的可能形状；原算术二阶矩的非消失仍未证。

## The five independent numbers

Fix an embedding $\overline{\mathbf Q}\hookrightarrow\mathbf C_p$. For $d=137,219$, choose $P_d,Q_d$ independently modulo torsion on $E_d(\mathbf Q)$. Let $\ell_d$ be the local elliptic logarithm for $dx/(2y)$, extended to points over finite extensions by multiplying into the domain of the formal exponential and dividing by that integer. Then
$$
 1,\quad \ell_{137}(P_{137}),\quad\ell_{137}(Q_{137}),\quad
 \ell_{219}(P_{219}),\quad\ell_{219}(Q_{219})
$$
are linearly independent over the image of $\overline{\mathbf Q}$.

Put $I=\mathbf Q(i)$ and $L=I(\sqrt{137},\sqrt{219})$. The isomorphism
$$
 \phi_d(x,y)=(x/d,y/(d\sqrt d)),\qquad
 \phi_d^*\omega_1=\sqrt d\,\omega_d
$$
takes the four points to $E_1$. The two pairs afford distinct quadratic characters of $\operatorname{Gal}(L/I)$: none of $137,219,137\cdot219$ is a rational square and a positive rational square in $I$ is a rational square. This group fixes $\operatorname{End}(E_1)=\mathbf Z[i]$, so the character projectors separate the two pairs in $E_1(\overline{\mathbf Q})\otimes\mathbf Q$. Inside either pair the images are real in the complex realization with positive square roots. Complex conjugation fixes both points and negates $[i]$. In an $I$-linear relation, taking sum and difference with its conjugate gives two rational relations, each trivial by the original independence. The four images are therefore independent over $\operatorname{End}^0(E_1)$.

In $G=\mathbf G_a\times E_1^4$ take $T=(1,\phi_{137}P_{137},\phi_{137}Q_{137},\phi_{219}P_{219},\phi_{219}Q_{219})$. Its cyclic subgroup is Zariski dense. After multiplication by a positive integer we may work in the identity component of its closure. Projection to $E_1^4$ is surjective: by Poincaré reducibility a proper abelian subvariety of $E_1^4$ is killed by a nonzero morphism $E_1^4\to E_1$, contradicting independence. Projection to $\mathbf G_a$ is also surjective. The kernel of the former projection is a closed algebraic subgroup of $\mathbf G_a$. If zero, the connected closure would be isogenous to $E_1^4$ and therefore complete, contradicting its nonconstant additive projection. Thus the kernel has dimension one and the connected closure has dimension five. Multiplying $T$ further, if needed for the logarithm domains, preserves this density. A nontrivial relation over $\overline{\mathbf Q}$ puts $\log T$ in a proper algebraic hyperplane. The published $p$-adic analytic subgroup theorem yields an algebraic subgroup through $T$ with Lie algebra contained in that hyperplane, contradicting density. Rescaling the four coordinates by their algebraic $\sqrt d$ gives the assertion. [Fuchs and Pham, Glasnik Mat. 51 (2016), Theorem 1.1](https://doi.org/10.3336/gm.51.2.04).

## Which Kummer coordinates the result controls

For each pair, $\ell_d(P_d)/\ell_d(Q_d)$ is transcendental. In particular every nonzero homogeneous binary polynomial over $\overline{\mathbf Q}$ takes a nonzero value on that pair of logarithms, by division by the appropriate power of $\ell_d(Q_d)$. This gives no residual valuation bound and no general algebraic independence statement.

For $P_1=P_d,P_2=Q_d$ and $l_j=\ell_d(P_j)$, the usual Kummer classes give
$$
 W_p=l_2\operatorname{Kum}(P_1)-l_1\operatorname{Kum}(P_2).
$$
This class is globally nonzero because the two rational points remain independent in the usual Selmer space. Its localization at $p$ is zero because the logarithm identifies the one-dimensional local finite space with $\mathbf Q_p$. Its coefficient ratio is transcendental. Thus the fine line inside the rational-point span contains no nonzero vector with algebraic projective coordinates.

Each finite-weight, algebraically period-normalized common-conductor coordinate and their combination $\mathcal J(p,B)$ lie in $\overline{\mathbf Q}$. Consequently none can equal an algebraic additive constant plus a *nonzero* algebraic linear form in the four logarithms, even with algebraic coefficients depending on $p$. The characteristic-zero native coefficient $C_{2,d,p}=p[U^2]M_{d,p}(U)$ has no known algebraicity here. A nonzero scalar times a nonzero algebraic linear form in the four logarithms, or a nonzero binary homogeneous algebraic form in the corresponding two, would provide nonvanishing if it could be identified with this exact coefficient.

The registered [R1082 complementary local coordinate](../../../rank2-sha-infinitely-many-p/results/R1082-a-complementary-ordinary-local-coordinate-and-the-first-derivative-of-the-complete-elliptic-unit.md) expresses $R_X(g)$ as the finite Kummer coordinate of the genuine residual derivative class for $E_{137}$. On a local elliptic point its row is proportional to the reduction of $\log_E([p+1]P)/p$. The theorem does not identify the point of the derivative class with a fixed rational point. In characteristic zero, the [primitive Mellin formula](../../../rank2-sha-infinitely-many-p/results/R1082-the-primitive-supersingular-mellin-moment-and-the-finite-order-of-the-original-arithmetic-zero.md) gives
$$
 C_{2,137,p}=\frac{p(p^2-1)^2}{2}\,\mu_g(1_{\mathcal O^\times}(\log\langle x\rangle)^2).
$$
The marked divisor and first-division endpoints are torsion. Their degree-zero divisor class, or any finite group-law sum of these points, has zero rationalized elliptic logarithm. The displayed integral includes more data.

## Existing reciprocity laws

- Burungale–Kobayashi–Ota, Theorem 1.1, assume central sign $-1$ in the untwisted inert-prime rational point formula. Theorem 1.2 expresses a signed value for an opposite-sign anticyclotomic character $\chi$ by a local factor times the logarithm of a specialized elliptic-unit class. A simple central zero of that twist makes the class generate its rank-one point space. On either original curve the sign is $+1$ and the trivial character lies outside this opposite-sign set. [J. Inst. Math. Jussieu 23 (2024)](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/padic-lfunctions-and-rational-points-on-cm-elliptic-curves-at-inert-primes/7F847A218FE1F6DBB390CC0279089C34).
- Rivero, Theorem 1.1, treats a prime split in the imaginary quadratic field, a finite-order character with specified local Frobenius value one, and its norm twist. At our inert good primes the Hecke polynomial is $X^2+p$. The slopes are half-integral, excluding any Frobenius eigenvalue which is an integral power of $p$ on the native central representation (and likewise on the dual, with opposite slopes). [Rev. Mat. Iberoam.](https://doi.org/10.4171/RMI/1229).
- Castella, Theorem B, uses a split prime and appropriate auxiliary characters. A nonzero generalized Kato class implies usual Selmer dimension two. The converse requires dimension two and nonzero localization, and the resulting class spans the fine line. A non-torsion rational point gives nonzero localization, leaving the dimension premise unpaid. Theorem C constructs a complementary derived elliptic unit under hypotheses including finiteness of $\Sha[p^\infty]$ and exact orders $2,1$ of distinct Katz specializations. [Author's text](https://arxiv.org/pdf/2204.09608).
- Burns–Kurihara–Sano distinguish their proved generalized Rubin height formula from their Generalized Perrin–Riou conjecture comparing the full derivative with an algebraic leading-term element. The higher-rank height formula does not supply an identity for the two original inert Mellin Hessians studied here. [J. Math. Soc. Japan 76 (2024)](https://doi.org/10.2969/jmsj/90699069).
