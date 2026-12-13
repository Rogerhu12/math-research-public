# R2925 — The exact weight-one quotient without mutual splitting and a simultaneous sign average at every squarefree level

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-weight-one-quotient-without-mutual-splitting-and-a-simultaneous-sign-average-at-every-squarefree-level.md)。以下保留全部证明正文。

# The exact weight-one quotient without mutual splitting and a simultaneous sign average at every squarefree level

Keep the level, character, primes $q_i$, depth $p^a$, coefficient ring $R=O/p^a$, oriented generators $\pi_i$, one-sided labels $l_i$ and ratios $h_i$ of [the squarefree calculation](../notes/2026-12-13-exact-squarefree-weight-one-hecke-algebras-and-the-least-moving-level-carrying-a-nonzero-horizontal-principal-part.md). In particular $q_i\equiv1\bmod p^a$ and $\Omega(\mathfrak q_i)=1$. **Drop all mutual splitting assumptions**. Use exactly the same simultaneous kernel $L_S$ at moving level $\prod_{i\in S}q_i$, with all $U_{q_i}=1$. Put
$$
 c_{ij}=h_j(\pi_i)\quad (i\ne j),\qquad
 W_i=\prod_{j\ne i}(1+c_{ij}z_j),\quad w_i=W_i-1.
$$
The algebra on the good primes away from $p$ is precisely
$$
             \mathcal A=
     R[z_i:i\in S]/(z_i^2,\ z_iw_i,\ w_i^2:i\in S),                      \tag{1}
$$
and the cusp space $L_S$ is its full $R$-linear dual. This includes arbitrary sizes of $S$, with no factorial inversions or hypothesis of flatness.

At indices prime to the moving level the universal section has the ideal expansion
$$
       \mathcal F=\sum_{\mathfrak a}\Omega(\mathfrak a)
                      \prod_i(1+z_i h_i(\mathfrak a))\, Q^{N\mathfrak a}. \tag{2}
$$
Omit the old conductor. At each remaining index remove all factors from $S$ before taking the coefficient. In particular these two rules suffice to evaluate the specified original CM principal part on the entire kernel.

For two letters write $d=\min(a,v_p(c_{12}),v_p(c_{21}))$. The algebra has scalar and two linear summands of length $a$ and **exactly** length $d$ on the mixed monomial. Thus even a single nonsplit direction with unit label eliminates the whole mixed summand at first-power level. On the other hand the two linear summands survive at full depth.

## Necessity of both relations

Use the [trace construction by higher-weight doubling](../notes/2026-12-13-killing-the-inert-hecke-operators-leaves-exactly-one-cyclic-torsion-summand-of-order-the-full-p-part-of-q-minus-one.md) on the same simultaneous kernel. It gives, over the actual away algebra, the induction of $\Omega\lambda$ for a $p$-power anticyclotomic character $\lambda$ through the residue ratio groups. At each inertia generator its value $1+x_i$ satisfies $x_i^2=0$. Normalize by the characters $h_i$ so that on ideals prime to the level it has expansion $\prod_i(1+x_i h_i)$. This is possible since the individual cyclic orders are multiples of $p^a$ and only exponents modulo $p^a$ matter on $1+x_i$. The traces generate the algebra, and each $x_i$ occurs as a normalized good Hecke difference using the isolated split primes from the squarefree calculation. No mutual conditions are used for those primes.

At $q_i$ choose any arithmetic Frobenius lift $\Phi_i$ and let $\tau_i$ denote inertia. We claim that in the weight-one representation
$$
 \operatorname{tr}(\rho(\Phi_i))=2,\qquad
             (\rho(\Phi_i)-1)(\rho(\tau_i)-1)=0.                         \tag{3}
$$
Indeed pass first to the characteristic-zero high weight $k$ in the doubling argument. The operator $U_{q_i}$ acts by one on both reduced copies, as $q_i\ne p$. Work on the part with invertible $U_{q_i}$, which contains them. For each high-weight system with chosen $U_{q_i}$ root $u$, the trace at $\Phi_i$ is $u+q_i^{k-1}/u$. This holds on the unramified old space by its Hecke polynomial and on the special space by the unramified twist of Steinberg, where $u^2=q_i^{k-2}$ and the two diagonal values are $u,q_i u$. The central tame character is trivial at $q_i$.

For the second identity, in high weight the image of inertia minus one is zero on the old systems and on the special systems lies on the line with one fixed choice of those two diagonal values, in the same reciprocity convention throughout. Multiply on the left by any global group element and take traces, as in the doubling argument. The scalar on the right is $U_{q_i}$ or $q_i U_{q_i}$ according to the convention. Both trace identities hold as operator identities: on the old part even a repeated root causes no issue by the quadratic operator relation and zero inertia difference. On the new part $U_{q_i}$ is scalar on each local new line. Hence the identities on the characteristic-zero space descend on the integral lattice and then on the doubled space, all Galois traces being in the completed away algebra. Now $q_i=U_{q_i}=1$ in this action. Nondegeneracy of the trace pairing with the global images gives (3).

At the selected prime of $K$ the first diagonal value of $\Phi_i$ has the form $W_i(x)^{\pm1}(1+d_i x_i)$: local reciprocity at the other letters contributes exactly the residue of the generator $\pi_i$, with simultaneous inversion allowed by convention. The choice of Frobenius at its own prime only changes $d_i$. The second diagonal value is the inverse. The inertia generator gives $1+x_i$ there after normalization. Hence (3) first gives $x_i(W_i(x)-1)=0$ by its matrix identity, and then $(W_i(x)-1)^2=0$ by the trace identity. This proves the required surjection from (1) onto the away algebra.

## A single average, including the ramified Fourier indices

Let $\epsilon_i=\pm1$ independently. In the one-sided series choose the marked prime for $+$ and its conjugate for $-$. Write $l_i^+(\alpha)=l_i(\alpha)$ and $l_i^-(\alpha)=l_i(\bar\alpha)$. Replace the factor at $i$ by
$$
                         1+2\epsilon_i z_i l_i^{\epsilon_i} .
$$
This is a group character by (1), defined on ideals prime to the chosen side. The one-sided integral forms exist on the common level with generators of the cyclic subgroups, by base change from the integral series used in the squarefree proof. Average these $2^{|S|}$ sections with equal coefficients $2^{-|S|}$. Their diamond characters now differ, so we verify descent explicitly.

For $m=m_0\prod q_i^{b_i}$, $m_0$ prime to the moving level, factor each term of its Fourier coefficient into an ideal of norm $m_0$ with generator $\alpha$ and the retained primes to the powers $b_i$. On $\alpha$ the factor at $j$ is
$$
                    1+z_j h_j(\alpha)+\epsilon_j z_j l_j(m_0).
$$
The retained prime at $i$ has its own factor $1+2\epsilon_i z_i l_i(\bar\pi_i)$. At $j\ne i$ it has factor
$$
               (1-\epsilon_i z_j c_{ij})(1+\epsilon_j z_j l_j(q_i)).
$$
This follows by taking the retained generator $\bar\pi_i$ for positive sign and $\pi_i$ for negative sign. The cubic value of either is one. Collecting factors, the full expression for this term is
$$
  \Omega((\alpha))\prod_i(1+z_i h_i(\alpha))\,
                \prod_i W_i^{-\epsilon_i b_i}(1+\epsilon_i z_i B_i),
 \quad B_i=l_i(m_0)+2b_i l_i(\bar\pi_i)
                           +\sum_{j\ne i} b_j l_i(q_j).
$$
By (1) each factor in the last product equals
$1+\epsilon_i(z_i B_i-b_i w_i)$. Its mean is one. Moreover an arbitrary diamond change only adds a constant to each $B_i$, since the rational label of a unit is independent of orientation. Thus every diamond translate has precisely the same average expansion (2) with the stated deletion rule at $m$. By the expansion principle and descent through the odd diamond torsor this average gives a genuine section at the required level. For nonfree coefficients one can apply every $R$-linear map $\mathcal A\to R$ in this argument; they separate elements since $R$ is self-injective and a cogenerator.

## Sharpness and the original CM class

Each of these linear images lies in $L_S$ by the coefficient rule. The Hecke recursion at good primes is that of the induced character in (2), whose determinant remains $\chi_K$. The split operators isolating a single angle act on $\mathcal F$ by $a_r(g)+(\Omega(\mathfrak r)-\Omega^{-1}(\mathfrak r))z_i$. Products of the corresponding normalized differences followed by the first Fourier coefficient recover the value of every linear map on every squarefree monomial. This gives an injection $\mathcal A^\vee\to L_S$. Conversely the first-coefficient pairing embeds $L_S$ in the dual of its actual away algebra by the two $U$ rules and weight-one theta injectivity, as in the squarefree proof. Comparing lengths with the surjection already proved gives equality throughout.

Now require regularity for $A,B,C$. Send each angular generator in the bare identity to $1+z_i$. This defines a homomorphism into (1), and its image is the entire algebra. The specialization of the bare theta series is exactly $\prod_i(1-V_{q_i})\mathcal F$ by (2) and the coefficient rule. Every norm element on a missing letter maps to $p^a+\binom{p^a}2 z_i=0$. By [the linear bare comparison](../notes/2026-12-13-a-linear-identity-in-characteristic-zero-between-the-bare-horizontal-artin-theta-values-and-the-downward-brandt-table.md) and the horizontal deletion of the squarefree calculation, the element of $\mathcal A$ representing the single CM principal part under (1) is the image of the actual translated bounded table $T'_S$ times a scalar unit. This uses double duality for finite $R$-modules, and can equally be checked on all the linear images separately. In particular its generated ideal is independent of the origin.

For two letters $w_1=c_{12}z_2$, $w_2=c_{21}z_1$. Thus (1) has precisely the asserted lengths, and the CM class is determined by the two full first terms with their deletion factors, and the mixed term reduced to depth $d$ in the chosen translated coordinates. This explains the exact loss in reading the mixed term at first-power level. It does not prove nonvanishing of the original first term at infinitely many study primes.
