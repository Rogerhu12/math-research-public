# The original common-800 marking at three in the antidiagonal Shimizu kernel

**Status: proved intermediate local calculation.** All markings are the original ones. No nonvanishing of the complete projected trace is asserted.

This is a calculation at the original inert place $3$. It fixes a genuinely marked factor of the antidiagonal full trace. The fixed dominant Petersson projector and the entire wide sum are separate steps.

Let $F=\mathbf Q_3,\ O=\mathbf Z_3,\ L=F(i),\ E=\mathbf F_9,\ k=\mathbf F_3$. Identify $M_2(O)=\operatorname{End}_O(O_L)$ using the original square, and write its elements as $T_{\alpha,\beta}:t\mapsto\alpha t+\beta\bar t$. Here $M_2(O)=O_L\oplus O_Lj$ because $2$ and $i$ are units and $j$ is conjugation. Its determinant is $N\alpha-N\beta$. An alternative common integral basis conjugates all statements, including the named torus and the neighbors. The conventions for the two marked $I$-tori and the $(r,s)$-characters are those of R28.

## From the original two vectors to a signed lattice

In the *single* untwisted principal series $\pi_{A,3}$, the original 137-vector is spherical up to its fixed nonzero scale. The original 219-vector has the nontrivial torus character $\vartheta(t)=(N(t)\mid3)$ on $O_L^\times/O^\times$, where $(\cdot\mid3)$ is the nontrivial character of $k^\times$. This follows directly from the two $\xi_{d,0}$ in R67; the determinant-twist description in R25 gives the same signs in the untwisted model. The Satake trace is zero. If $H_l O^2\subset O^2$ is the index-three sublattice with residue line $l\in\mathbf P^1(k)$, take $\det H_l=3$. The four first-neighbor translates of a spherical vector span the three-dimensional sum-zero part of the permutation module, since their sum is zero and that part is irreducible. The equivariant image of $\sum_l\vartheta(l)[l]$ is consequently nonzero and spans the *prescribed* 219-line. For $l=k t\subset E$ the coefficient is $\vartheta(l)=(N(t)\mid3)$; it is independent of the generator. The four signs are two plus and two minus. All comparisons below have only the fixed nonzero scale of that original vector and the initial spherical Shimizu normalization.

Use the spherical extended Schwartz input at this good place, $ {\bf1}_{M_2(O)}(X){\bf1}_{O^\times}(u)$, with spherical cusp input $v^\circ$. The ordinary spherical Shimizu normalization is nonzero (BDP, §4.4). For the second $\mathrm{GL}_2$ of $\mathrm{GSO}(M_2)$ replace $H_l$ by $\beta_l=H_l/3$; this central replacement leaves its translate of the original vector unchanged. Its action is $X\mapsto X\beta_l^{-1}$ and its similitude multiplier is $3$. The action on the extended Schwartz function takes $(X,u)$ to $(X\beta_l,3u)$ inside that function. Thus its support conditions are $XH_l\in3M_2(O)$, $v_3(u)=-1$. Because $3O^2\subset H_lO^2$, the first condition is equivalent to $X\in M_2(O)$ and $\bar X l=0$. This computation uses all four of the marked neighbors including the term for the fourth projective line.

By diagonal equivariance in the cusp and Weil inputs one can now act by $g=\operatorname{diag}(1,3)$ on *both*. The extended action on an input $\Phi$ is $r(g)\Phi(X,u)=3\Phi(X,u/3)$ in the CFJ convention of Lemma 2.3; the two group actions commute. Thus the shared similitude shell is back to $O^\times$. In the cusp input the change is exactly $\pi_A(a(3^{-1}))v^\circ$, $a(t)=\operatorname{diag}(t,1)$, since the central character is trivial. In its Fourier expansion this replaces the spherical local Whittaker index $A$ by $A/3$; it is the old $f_A(3z)$ direction up to a fixed scalar. The old $r,s$ inputs are kept on the same determinant-parity component. Moving only one of these two binary newvectors by an odd distance instead would put their local Whittaker supports on opposite parities. In particular a naive $s(3z)$ with the dominant primitive vector at this place is a different test.

## The two residue characters

On the integral matrix component the resulting signed kernel is

$$
       \sum_{l\in\mathbf P^1(k)}(N(l)\mid3)\,\mathbf1_{\bar X l=0}.       \tag{1}
$$

At $\bar X=0$ the signs sum to zero; invertible $\bar X$ gives no term. A nonzero singular matrix must have $\alpha,\beta\in E^\times$ and exactly one kernel line. If $t$ spans it, $\alpha/\beta=-\bar t/t=-t^2$. In particular $N\alpha=N\beta$; conversely equality of these nonzero norms gives that unique line. Its sign is $t^4=(\alpha/\beta)^2\in\{\pm1\}$ under the canonical identification of these signs in the residue field and the coefficient field.

Choose either primitive quartic character $\kappa:E^\times\to\mu_4$. On the norm-one subgroup of order four its value at $w$ is $w^2$, with the same identification of signs. If the two residue norms differ, $\kappa(\alpha/\beta)=\pm i$. Thus the whole function (1), including its zero values, is exactly

$$
 {\bf1}_{O_L^\times}(\alpha){\bf1}_{O_L^\times}(\beta)\,
 \frac{\kappa(\alpha)\kappa^{-1}(\beta)+\kappa^{-1}(\alpha)\kappa(\beta)}2 .  \tag{2}
$$

The only displayed denominator in this Fourier decomposition is 2. The window ${\bf1}_{O^\times}(u)$, the fixed scale of the original vector and the factor 3 from its re-framing go with (2).

On the units the genuine characters $r_m,s_0\gamma$ are reciprocal primitive quartics, for every supported $m$. Indeed $r_ms_0\gamma=\xi_a^{-1}$ on this antidiagonal, whose unit conductor at 3 is zero, whereas $s_0^2=\chi_{30003}\circ N$ has the nontrivial norm-quadratic unit character. The horizontal $p$-power character is trivial at this inert old place. Order the two possible $\kappa$'s by $r_m=\kappa,\ s_0\gamma=\kappa^{-1}$ on the units. For the unit-similitude component the binary orbital Whittaker formula (BDP Proposition 4.24, (4.5.2)) multiplies the two values at $\bar x,\bar y$ by $r_m(x)(s_0\gamma)(y)$ and integrates over two norm-one unit tori. Each has Haar mass one. After that multiplication, (2) on a pair of units becomes

$$
               \tfrac12\bigl(1+(Nx/Ny\mid3)\bigr).                 \tag{3}
$$

The integrals are constant on the two norm fibers. Reversing the common conjugation convention or interchanging the two quartics gives the same expression. Integrating the *shared* similitude over $O^\times$ does not introduce an independent character: any shared unit is a norm from $O_L^\times$, common multiplication does not change (2), and the product of the two inducing characters on that unit lift is trivial. This is also obtained by the common-similitude model in CFJ Lemmas 2.1 and 2.5. In the unit-norm coordinate the two unit-supported Kirillov functions in (2) become respectively the two constant functions, and the two functions carrying $(\,\cdot\,\mid3)$, with the sign of the second binary quadratic form retained.

In particular, assign the opposite signed Fourier arguments to the dominant and the lower slot as in the Petersson coefficient of a holomorphic product. Since the two quadratic forms here are $N$ and $-N$, the corresponding ratio of *unsigned* residue norms is $n/B$, for upper index $n$ and lower binary index $B$; a common unit scale cancels. For integral unit $n,B$ with $n=A+B$ and $3\mid A$, (3) equals **one**. The two original summands add on this Fourier configuration. The other components at three have already been included in (1). This is a statement on these marked Whittaker coefficients; applying the global dominant Petersson projector to the entire product is a different operation.

For instance $n=160,A=159,B=1$ passes this original local check. In the $A$-slot the local argument is $53$, a unit, so its spherical value is one. At the good Gaussian prime $53$, $\chi_{30003}(53)=(5\mid53)=-1$; the unramified central weight-one $\theta_{s_0}$ has Fourier coefficient zero there. These facts do not evaluate the other marked old components and do not imply nonvanishing of the full narrow or full trace, of its projected coefficient, or of a usual-Selmer bound.

Sources: [R67 common-800 supplement, fixed tame test lines](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md); [our R25 original vectors at three](R25-the-original-toric-whittaker-vectors-have-disjoint-support-at-three.md); [Cai–Fan–Jiang, §2.1, particularly Lemmas 2.1–2.3, 2.5 and Proof of Proposition 2.7](https://arxiv.org/pdf/2310.02801); [Bertolini–Darmon–Prasanna, §§4.4–4.5, Propositions 4.20, 4.24](https://www.math.mcgill.ca/darmon/pub/Articles/Research/51.BDP1/paper.pdf).
