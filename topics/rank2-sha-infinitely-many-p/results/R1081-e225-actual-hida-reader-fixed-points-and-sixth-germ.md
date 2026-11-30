# R1081：原三次单位的真实Hida读出、两固定点与严格六次首项

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**真实非CM Hida首阶、两预先固定点评价非零、原O盘严格六次项及原双根Euler二阶已证明；通常Selmer到这些读出的全局比较未完成。** 所有非零先在特征零，未给modp单位界，也未独取中央Rankin乘积中的rank0分量。

Let $K=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$, $a=\sqrt[3]{5}>0$, $F=\mathbf Q(a)$, and $H=K(a)$. Write $\sigma a=\omega a$ and let $c$ be complex conjugation. Thus $c\sigma c=\sigma^{-1}$. We use the complete smaller unit from the same-conductor $E_{225}$ calculation, whose normalization is $B_5(O)=1$ and whose Galois character over $K$ is $\chi^{-1}$, $\chi(\sigma)=\omega$. Its divisor contains all 144 primitive points on $E_1[15]$. Multiplicative tensor products and $p$-adic logarithms of such tensors are always linear in the coefficients. Galois acts on arguments separately from this coefficient action.

## L1. The two actual directions in the original and rank-zero representations

Take a good inert research prime $p>5$. Choose the prime of $H$ for which the Frobenius in $H/\mathbf Q$ is $c$. There is exactly one such prime among the three above $p$. Its completion is $K_p$, and $a\in\mathbf Q_p$ in this embedding. The Artin form $g=\theta(\chi)$ has projective image $S_3$, its only quadratic inducing field is $K$, and its two ordinary roots are $+1,-1$. Bellaïche–Dimitrov's étaleness theorem supplies both Hida branches with the weight as a characteristic-zero parameter. Work over a coefficient field containing the two embeddings of $K$. Physical Frobenius on $K_p$ fixes external coefficients.

Take $f$ attached to $E_9$. Its CM character over $K$ is $\psi_3$. On the physical CM axis the two summands of $\rho_f\otimes\rho_g$ are
$$
 W_R=\psi_3\chi,\qquad W_T=\psi_3\chi^{-1}.
$$
The corresponding elliptic curves are $E_{5625}$ and $E_{225}$. The conjugate axis is obtained by induction. In the ordered frame $(W_R,W_T)$ the upper-right Hida one-cocycle has coefficients $\chi^2=\chi^{-1}$, and the lower-left one has coefficients $\chi^{-2}=\chi$. These are actual first derivatives of global representations. Darmon–Lauder–Rotger, §2.2 (18)–(25), computes their restrictions to local units. We call the one with coefficients $\phi=\chi^{-1}$ the upper-right reader. On a single chosen $p$-adic place, in their weight coordinate, it is up to the sign distinguishing the two refinements
$$
 {\mathcal W}_\phi(z)=
 \frac{(\log U')\log z-(\log U)\log z'}{\log U'-\log U}.                 \tag{L1}
$$
Here primes on arguments mean $c$ on the physical algebraic numbers, extended linearly to multiplicative tensors. The unit $U$ spans the $\phi$-eigenspace in $H$-units with the coefficient field extended. For the branch whose inertia-fixed lift is $e_1+e_2$, the upper-right entry on inertia is $-\mathcal W_\phi$; for the lift of $e_1-e_2$ it is $+\mathcal W_\phi$. This follows from DLR Lemma 2.2 and their (24)–(25). The lower-left reader is the conjugate one on the $\chi$-eigenspace. For $z\in\mathbf Z_p^\times$, the normalized unsigned (L1) is $\log_p z$. Using the Iwasawa weight coordinate divides the weight derivative by $\log_p(1+p)$ if that coordinate has first differential $\log_p\langle z\rangle/\log_p(1+p)$. This is a characteristic-zero normalization.

Use the concrete unit $u=41+24a+14a^2$. Its norm is $41^3+5\cdot24^3+25\cdot14^3-15\cdot41\cdot24\cdot14=1$. It exceeds one in the real embedding. Its orbit generates the two-dimensional rational $C_3$-module of units modulo torsion: this module has dimension two by Dirichlet, contains no invariants since the fixed field is $K$, and the rational nontrivial $C_3$-representation is irreducible. In particular
$$
 A_0=u^2/(\sigma u\,\sigma^2u)=u^3,\qquad C_0=\sigma u/\sigma^2u
$$
are multiplicatively independent. Indeed $|C_0|=1$ under the complex embedding and $C_0$ is nontorsion by the orbit assertion. Set $U=u(\sigma u)^\omega(\sigma^2u)^{\omega^2}$. Its character is $\phi$. We have
$$
 \log U+\log U'=\log A_0,\qquad
 \log U-\log U'=(\omega-\omega^2)\log C_0.
$$
Both logarithms on the right are nonzero at all research primes, as their arguments are units and nontorsion.

## L2. Two fixed physical multiples, chosen before the research prime

On the original lattice let $S_s=\Omega s/15$ and let $b_s=\chi((s))$ as a finite principal-ideal character, evaluated on those primitive labels. With $X=x^3$ on $E_1$ define
$$
 F_i(X)=\prod_{s/\mu_6:\,b_s=\omega^i}\bigl(X-x(S_s)^3\bigr),\quad
 B_5=F_0F_1^\omega F_2^{\omega^2}.
$$
Each monic polynomial has degree eight. The factors have disjoint simple roots. The cubic Galois action sends $F_0,F_1,F_2$ to $F_1,F_2,F_0$, respectively, by the physical CM action on the labels; $c$ fixes $F_0$ and interchanges the other two since the conjugate lattice marking differs by a sixth root of unity and $b_s$ is unit-invariant. Thus $F_0\in F[X]$. Write
$$
 A(X)=F_0(X)^2/(F_1(X)F_2(X)),\qquad C(X)=F_1(X)/F_2(X).
$$
For $X\in\mathbf Q$ avoiding the zeros, put $Y=F_0(X)$ and $\sigma Y=F_1(X)$, $\sigma^2Y=F_2(X)$. Evaluation in (L1), at points where these are $p$-adic units or in the tensor of units, gives the exact unaveraged formula
$$
 {\mathcal W}_\phi(B_5(X))
 =\frac12\left(\log A(X)-\frac{\log A_0}{\log C_0}\log C(X)\right).      \tag{L2}
$$
The semi-local sum over the three places, if used with the normalized $\phi$-projector and matching character in the reader, returns the same value with the projector average. With raw unnormalized equivariant summation it gives three times the value. Applying $c$ to the physical labels gives the lower-left reader on the conjugate tensor.

Use the fixed point $P=(-2a^2,5)$ on $E_{225}$, transported from $P_9=(-2,1)\in E_9(\mathbf Q)$. It is nontorsion. Every $nP$ has
$$
 X_n=x(nP)^3/225=x(nP_9)^3/9\in\mathbf Q.
$$
The rational function $A(x^3/9)$ on $E_9/F$ has nonempty polar divisor. For any fixed finite set of places $S$, the values $A(X_n)$ can be $S$-integers for only finitely many distinct $nP_9$. Indeed the nonconstant function gives a finite morphism of projective curves, and after enlarging $S$ the inverse image of the affine line is integral over the corresponding ring of polynomials. Integrality of the function at an $F$-point thus makes it $S$-integral on the complement of the polar divisor. Siegel's theorem on that affine genus-one curve applies. Choose $n_1$ with a prime in the divisor of $A(X_{n_1})$ outside the initial exceptional set. Choose $n_2$ with a prime outside this set and the complete support of $A(X_{n_1})$. Omit the finitely many undefined values. Then $A_0,A(X_{n_1}),A(X_{n_2})$ are multiplicatively independent modulo roots of unity.

For each sufficiently large good inert $p$, all six arguments below are units. Form the actual logarithm matrix with columns
$$
 \binom{\log A_0}{\log C_0},\qquad
 \binom{\log A(X_{n_1})}{\log C(X_{n_1})},\qquad
 \binom{\log A(X_{n_2})}{\log C(X_{n_2})}.
$$
Its columns are linearly independent over $\mathbf Q$ by their first coordinates. Its rows are linearly independent over $\mathbf Q$ by their first entries. The $p$-adic six-exponentials theorem gives rank two over $\mathbf C_p$. Equation (L2) implies that at least one of these two fixed physical values of the upper-right reader is nonzero. One fixed index therefore works for infinitely many $p$. This uses only a $2$-by-$3$ logarithm theorem; it makes no claim about the rank of a prescribed $2$-by-$2$ submatrix.

## L3. The same reader on the formal disc, with its exact first order

Put $U_X=X^{-1}$. Viewed at $U_X=0$, $\log A$ and $\log C$ are convergent power series of functions with constant value one, over the appropriate local field. Both have algebraic nonzero linear coefficients. To prove this last point directly, put $r_i=\sum_{b_s=\omega^i,\ s/\mu_6}x(S_s)^3$ and let $\mathcal L=\Omega\mathcal O$ be the physical period lattice. The identities $\wp^{(4)}=120\wp^3+48$ and $\wp^{(4)}(z)=120\sum_{\gamma\in\mathcal L}(z+\gamma)^{-6}$ give
$$
 r_0+\omega r_1+\omega^2r_2
 =(15/\Omega)^6
 \sum_{\substack{\mathfrak a=(t)\\(\mathfrak a,15)=1}}
    \frac{\chi((t))\, (t/|t|)^{-6}}{N(\mathfrak a)^3}\ne0 .             \tag{L3}
$$
The sum is over ideals, each counted once. The factor $1/6$ passing from labels to unit orbits is cancelled by the six generators of each ideal. The constant $48$ contributes zero. The last series is an absolutely convergent Hecke Euler product with nonvanishing factors. The $r_i$ are conjugate; they are not all equal by (L3). Thus $A_1=-2r_0+r_1+r_2$ and $C_1=r_2-r_1$ are each nonzero: a vanishing relation and its two cyclic rotations would force equality of all three. These are the first coefficients of $\log A$ and $\log C$. Baker–Brumer and the multiplicative independence of $A_0,C_0$ give
$$
 C_1\log A_0-A_1\log C_0\ne0.                                         \tag{L4}
$$
Hence (L2), restricted to the rational local points, has a nonzero term of order exactly one in $U_X$. Since $U_X=9/x(nP_9)^3$ has exact order six at $O$ of the physical $E_9$, the reader has order six on the elliptic formal disc. This assertion is about the rational one-dimensional disc, with physical conjugation applied to coefficients and fixing its rational parameter. It does not require an analytic continuation of $z\mapsto z'$ as a one-variable $K_p$-analytic map. Here $a_p(E_9)=0$, so $[p+1]P_9$ belongs to the formal group. The nontorsion points $[p^m(p+1)]P_9$ enter arbitrarily deep discs. At every sufficiently large $m$, the value in (L2) is nonzero. These multiples may depend on $p$; L2 is the separate assertion about two globally fixed multiples. No lower bound modulo $p$ on the normalized value of (L4) is asserted.

## L4. Actual horizontal Hecke coefficients for the same deformation

At this same $p$, take any two distinct auxiliary rational primes $\ell_1,\ell_2\nmid 30p$ inert in $K$. Each may obey $\ell_i\equiv-1\bmod p^b$ for a prescribed $b$, by the progression theorem. For each $\ell_i$, the real cubic field $F$ has exactly one degree-one prime over $\ell_i$. It extends to the unique prime of $H$ above $\ell_i$ fixed by $c$, with ramification index one. Choose an element $y_i\in F$ generating a positive power $h_i$ of the degree-one prime. The three conjugate principal divisors in $H$ have disjoint supports. Use the three columns from L2 with $u,y_1,y_2$ in place of $u,Y_{n_1},Y_{n_2}$; here $A(y)=y^2/(\sigma y\,\sigma^2y)$ and $C(y)=\sigma y/\sigma^2y$. Their first entries are independent by the two new primes, and the first column still gives independence of the rows. DLR Theorem 2.3(b), formulas (27)–(29), identify the two minors based at $u$ with the actual derivatives $a'_{\ell_i}(g_\pm)$, up to $h_i$ and the nonzero Frobenius phase and the common logarithm denominator. Their chosen prime and conjugated root-of-unity phase must be moved together. Both normalizations have the same nonvanishing test. Thus at least one of these two actual inert-prime coefficients is nonzero. This assertion is in characteristic zero, with no uniform valuation estimate.

In the actual $K$-ray coefficient $\psi_3\,\rho_{g_k}|_{G_K}$ of the Rankin family for $f=E_9$, arithmetic Frobenius at $(\ell)$ on the fixed CM factor is $-\ell$. The prime-to-$p$ local roots of $g_k$ have sum $a_\ell(g_k)$ and product $-\ell^{k-1}$ at inert $\ell$; weights are on the fixed tame weight component. After dividing the squared Frobenius on the $g$ factor by $\ell^{k-1}$, the full Euler polynomial is
$$
 P_\ell(X,k)=(1+\ell X)^2+\ell^{2-k}X\,a_\ell(g_k)^2.                  \tag{L5}
$$
Here $\ell^{k-1}$ is its weight-adic unit character on this component, normalized to one at $k=1$. The identity follows by multiplying the two factors $1+\ell^{2-k}\alpha_\ell^2X$ and $1+\ell^{2-k}\beta_\ell^2X$. At $X=-1/\ell$ the coefficient of $(k-1)^2$ is exactly $-a'_\ell(g)^2$. For the prime just detected this is nonzero. If $\ell\equiv-1\bmod p^b$, this value of $X$ is congruent to one modulo $p^b$. This computation keeps the two Frobenius eigenvalues together; it does not identify this local substitution with a specified global auxiliary Galois character.

At the undeformed central specialization the full complex Rankin value is $L(E_{225},1)L(E_{5625},1)=0$. The finite-slope Beilinson–Flach construction exists for either slope-$1/2$ refinement of $E_9$ paired with either regular weight-one branch. Its central explicit reciprocity law reads this full product, so the formulas above do not provide a Beilinson–Flach lift of the nonzero rank-zero relaxed class on its own. A comparison from the usual Selmer groups to the local evaluations in L2 or L3, or an independent detection of the corresponding global second-order obstruction, is still needed.

Sources: Siegel's theorem in its number-field $S$-integral form, Silverman, *The Arithmetic of Elliptic Curves*, Ch. IX, https://doi.org/10.1007/978-0-387-09494-6_IX . Darmon–Lauder–Rotger, *First order p-adic deformations of weight one newforms*, §2.2 (18), (21)–(29), https://web.mat.upc.edu/victor.rotger/docs/DLR4.pdf . Bellaïche–Dimitrov, *On the eigencurve at classical weight one points*, https://arxiv.org/abs/1301.0712 . Dasgupta, *Ranks of matrices of logarithms of algebraic numbers I*, Theorems 4.2, 4.3, 5.1 and §5.1 for the $p$-adic six-exponentials consequence, https://arxiv.org/abs/2303.02037 . Loeffler–Zerbes, *Rankin–Eisenstein classes in Coleman families*, Theorems 4.7.2 and 9.3.2 and the weight-one formulation of the geometric reciprocity law, https://arxiv.org/abs/1506.06703 .


## Primary-source check for the logarithm arguments

For the \(p\)-adic six-exponentials step in L2 and L4, one can use Serre's original [*Dépendance d'exponentielles p-adiques*](https://www.numdam.org/item/SDPP_1965-1966__7_2_A4_0.pdf), §1, Théorème 1, with two exponential directions and a rank-three additive group. To pass from the displayed logarithm matrix to that statement, first take a common positive power of its finitely many algebraic unit arguments so their logarithms lie in the exponential convergence domain. This does not change either rational independence or matrix rank. If the matrix had rank one, write its entries as \(s_i t_j\); the three \(t_j\) are rationally independent and the two \(s_i\) are rationally independent by the two stated independence checks. Every \(\exp(s_i\sum_jn_jt_j)\) is algebraic. Serre's theorem contradicts this. This invokes the proved \(2\times3\) result, with no four-exponentials conjecture.

The formal coefficient in L3 instead uses the linear Baker--Brumer theorem, stated as Theorem 4.3 of Dasgupta's cited paper. The two unit logarithms are rationally independent because a vanishing rational logarithm relation between units is a root-of-unity relation. The coefficients \(A_1,C_1\) are algebraic and nonzero, so that theorem applies directly to (L4).

The physical argument conjugation in DLR (21)--(25) fixes the separately extended coefficient field. Applying conjugation also to the external \(\omega\) would alter both the eigenspace and (L2); that operation is not used. DLR's actual first-order Galois matrix is (18), with the inertia-fixed eigenvector signs established in Lemma 2.2. These are why the upper-right and lower-left directions in L1 are kept separately.
