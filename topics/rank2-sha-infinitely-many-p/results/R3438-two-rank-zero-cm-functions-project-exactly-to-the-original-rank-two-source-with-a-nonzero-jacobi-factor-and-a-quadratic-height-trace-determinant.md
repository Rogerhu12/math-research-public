# R3438 — Two rank-zero CM functions project exactly to the original rank-two source with a nonzero Jacobi factor and a quadratic-height trace determinant

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-rank-zero-cm-functions-project-exactly-to-the-original-rank-two-source-with-a-nonzero-jacobi-factor-and-a-quadratic-height-trace-determinant.md)。以下保留全部证明正文。

# Two rank-zero CM functions project exactly to the original rank-two source with a nonzero Jacobi factor and a quadratic-height trace determinant

Use the Eisenstein ring $\mathcal O$, $K=\mathbf Q(\sqrt{-3})$ and $\delta=\sqrt{-3}$. On the fixed hexagonal elliptic curve with invariant differential use its complex lattice and the completed zeta function $Z$. It has residue one and constant Laurent term zero at the origin. Changing to the common period-one lattice changes the normalization in the identities below by the corresponding fixed period powers. Put $f=90$, $f_0=45$, and $U_f=(\mathcal O/f)^\times$. Denote the torsion label of $t/f$ by $T_t$. For a finite CM residue weight $\eta$ form the actual old function
$$
            G_\eta^{[f]}(z)=\sum_{t\in U_f}\eta(t)Z(z-T_t).
$$
We use the residue weights $\eta=\overline{\epsilon_D}$ for $E_D:y^2=x^3+D$, with $\psi_D((a))=\epsilon_D(a)a$. Every such weight sums to zero on the full old units, since its restriction to the six CM units is the tautological character. Thus each displayed sum is meromorphic and elliptic. The convention with $z+T_t$ in the original function changes the common sign by $\eta(-1)=-1$. In particular the simple pole line for $\chi=\overline{\epsilon_{225}}$ is the original $G_{225}$ in either convention.

Take the three rank-zero curves
$$
   D_1=5625,\qquad D_2=32400,\qquad D_3=810000.
$$
Write $\eta_i=\overline{\epsilon_{D_i}}$ and $\rho=\eta_3$. Their primitive CM conductors are $f,f_0,f_0$, respectively; lift all three characters to $U_f$ in the product construction. Put $A=G_{\eta_1}^{[f]}$ and $B=G_{\eta_2}^{[f]}$. In particular the second source uses its actual two-depleted old sum. The [central-value certificates for the fixed 54 curves](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md) supply strictly positive central values and the conductors $24300,6075,6075$ for these curves, the rows $24300z1,6075o2,6075n2$ in Cremona notation. The CM conductor formula is $N(E_D)=3N(\mathfrak f_D)$. The [cubic-twist character comparison](../notes/2026-12-10-twenty-seven-rational-cubic-twist-rows-for-the-original-derivative-with-its-physical-reference.md) identifies the ratios with the corresponding cubic Kummer characters, with consistent orientation. Since $D_1D_2/225=D_3$,
$$
                           \rho=\eta_1\eta_2\chi^{-1}.
$$

**Theorem.** On the functions with at most double poles on the primitive old orbit there is a fixed linear operator $\Pi_{\chi,1}$ given by genuine CM isogeny traces and algebraic scalars. It satisfies
$$
                  \Pi_{\chi,1}(AB)=C\,G_\chi^{[f]},\qquad C\ne0.       \tag{1}
$$
The scalar is an explicit nonzero multiple of the genuine rank-zero central value for $D_3$, given below. All three source curves, and the operator, are independent of the study prime. For two arbitrary integral CM multipliers coprime to $f$, the full isogeny trace of their two pullbacks reduces exactly to their coprime quotients. This yields integral rational matrices of unbounded size and determinant of logarithmic height $O(m^2)$, while every sufficiently large prime preserves the full rank of the *scalar coefficient matrix*. A bad study-prime linear functional on the original function kills its multiple in (1); one must distinguish that functional from fixed characteristic-zero evaluations on which the determinant is nonzero.

## A trace projector on the actual space of products

For $a\in\mathcal O$ put $T_a h(z)=\sum_{[a]W=z}h(W)$. Translation by all points of the kernel in the completed zeta distribution gives
$$
            T_a Z(z-T)=a Z(z-[a]T).
$$
In the hexagonal lattice this follows from equality of principal parts and of the antiholomorphic linear terms; the constant at zero for the unshifted formula is zero by sign pairing. It follows that for $(a,f)=1$,
$$
              T_aG_\eta^{[f]}=a\eta(a)^{-1}G_\eta^{[f]}.             \tag{2}
$$
Choose a nonreal integral $\gamma\equiv1\bmod f$ with $\gamma,\gamma^2,N\gamma$ pairwise distinct. Every product in the theorem decomposes into a constant, a sum of shifted $Z$ with its residues summing to zero, and shifted $\wp$'s. On these three subspaces $T_\gamma$ acts by $N\gamma,\gamma,\gamma^2$ respectively, by the distribution formula and its derivative. Its Lagrange polynomial at $\gamma$ selects just the simple-pole term. On that term $T_a/a$ permutes the old poles by multiplication by $a$. For each $u\in U_f$ fix one lift $a_u$. Averaging $T_{a_u}/a_u$ with weight $\chi(u)/|U_f|$ selects the simple-pole line with residues $\chi(t)$. These two operations compose to give $\Pi_{\chi,1}$. This is a trace identity on elliptic functions; no application of a Galois action to residue labels while holding their algebraic coefficients artificially fixed is required.

## The exact finite-part coefficient

At $T_t$ the constant Laurent term of $G_\eta^{[f]}$ equals $\sum_{s\in U_f,\ s\ne t}\eta(s)Z(T_{t-s})$. Thus the coefficient in (1) satisfies
$$
  |U_f|\,C=\sum_{x\in U_f,\ x\ne1}(\eta_1(x)+\eta_2(x))
                       \sum_{t\in U_f}\rho(t)Z(T_{t(1-x)}).          \tag{3}
$$
This uses the substitutions $s=tx$ in the two cross terms of the Laurent product. Equivalently assign the value zero to the missing constant term at the zero argument. If $\rho$ had full primitive conductor $f$, the inner sum would vanish at every nonunit $1-x$ by translation of the summation labels by a unit fixing that argument with nontrivial $\rho$-value. At the remaining $x$ it would be $\overline{\rho}(1-x)C_\rho$, where $C_\rho=\sum_{t\in U_f}\rho(t)Z(T_t)$. Here we retain the actual factor at two.

Let $C_\rho^0=\sum_{t_0\in U_{f_0}}\rho(t_0)Z(T^{0}_{t_0})$ with the labels $T^0_t=t/f_0$ on the common lattice. It is nonzero. Indeed decomposing the weight-one Hecke series into residue classes of generators modulo $f_0$ gives the Eisenstein--Kronecker special value, proportional to $C_\rho^0$ by nonzero period and conductor factors. One may first perform the decomposition in the convergent half-plane and then use the regular value of the completed series at the center. In the normalization with $\psi((a))=a\epsilon(a)$, the summand at the center for $L(\bar\psi,1)$ is $\overline{\epsilon(a)}/a$. The six choices of generator give the same term. The curve $D_3$ has real nonzero central value. See also [Kezuka, the Eisenstein--Kronecker and CM $L$-value formulas](https://api.repository.cam.ac.uk/server/api/core/bitstreams/d3d613e1-6d73-4177-b724-9148d9d83073/content).

Write $x=(x_0,x_2)$ using the Chinese remainder theorem and $\mathcal O/2=\mathbf F_4$. The $f_0$-component of $T_{t(1-x)}$ has label $t_0(1-x_0)/2\bmod f_0$. If $x_2=1$, summing the three nonzero $t_2$ gives $3\rho(2)\overline\rho(1-x_0)C_\rho^0$. If $x_2\ne1$, the three translates are precisely the nonzero points of $E[2]$. Their zeta sum at $V$ equals $2Z(2V)-Z(V)$. It gives $(2-\rho(2))\overline\rho(1-x_0)C_\rho^0$. When $1-x_0$ is a nonunit the contribution is zero by the full primitivity at $f_0$. This argument includes the zero-argument case if the removed pole is read by its constant Laurent term, or directly by summing the nontrivial character over the stabilizer.

Extend every finite character by zero off the units in the following Jacobi sums. On $\mathcal O/f_0$ put $J(a,b)=\sum_x a(x)b(1-x)$. Formula (3) becomes
$$
 \frac{|U_f|\, C}{C_\rho^0}=
   (4\rho(2)-2)J(\eta_{1,0},\bar\rho)
    +(\rho(2)+4)J(\eta_{2,0},\bar\rho),                              \tag{4}
$$
where $\eta_{i,0}$ is the component at $f_0$. The two coefficients differ because $\eta_{1,2}$ is nontrivial on $\mathbf F_4^\times$ while $\eta_{2,2}$ is trivial. Both are nonzero since $|\rho(2)|=1$. The same two-division distribution at the origin gives the center of $B=G_{\eta_2}^{[90]}$ as $2-\eta_2(2)$ times its nonzero primitive $45$-center. Thus both inputs have nonzero actual central values in the common orbit used here.

At $\delta\mid3$ the ring in $f_0$ has length four. All of $\eta_{1,0},\eta_{2,0},\rho$ are primitive there. The quotient $\eta_1/\rho=\chi/\eta_2$ is, up to inverse, the cubic Kummer character of $12$, whose $\delta$-valuation is two. After squaring the Kummer parameter and multiplying by a local cube, obtain a uniformizer times a unit. The resulting root generates a totally ramified cyclic cubic extension with Eisenstein uniformizer polynomial $X^3-\delta u$. Its different has valuation eight in the extension because $v(3)=6$ there. The two nontrivial characters have equal conductor, so the conductor-discriminant formula gives exponent four. On the other hand $\eta_2/\rho=\chi/\eta_1$ comes from the cube root of $5$. Its polynomial discriminant $-27\cdot5^2$ has $\delta$-valuation six. The field discriminant divides this, so the character conductor is at most three.

For a finite local ring of length at least two, the Jacobi sum of two primitive characters with a primitive product is nonzero, while with imprimitive product it is zero. To see both claims, take a primitive additive character. Each of the two Gauss transforms vanishes off the units and is a nonzero Gauss sum times the inverse character there, by character orthogonality and Fourier inversion. The inverse transform at $1$ multiplies their two nonzero Gauss sums by a Gauss sum of their product character up to conjugation, sign and a nonzero normalization. The last Gauss sum is nonzero for a primitive product and vanishes for an imprimitive one, by summing over additive lifts through the smaller quotient (also for the trivial character at length at least two). Thus the first Jacobi sum in (4) has nonzero $\delta$-factor and the second has zero $\delta$-factor. At the other prime, five, the factor of the first is a Jacobi sum on $\mathbf F_{25}$ and is nonzero by the finite-field Gauss identity, including the inverse-character case. The Chinese remainder factorization proves (1). In particular the nonzero coefficient survives the old imprimitive factor and has been computed on the original pole orbit.

## Simultaneous dilations, rational restriction of scalars, and the rank issue

Choose $a=da'$, $b=db'$ in $\mathcal O$, with $(a',b')=1$ and all original multipliers prime to $f$. Put $l=da'b'$. The identity of true meromorphic functions is
$$
   T_l(A([a]Z)B([b]Z))
       =N(d)\,(T_{b'}A)(Z)\,(T_{a'}B)(Z).                           \tag{5}
$$
First pass down by $[d]$, which has $N(d)$ points per fiber; then the map $V\mapsto([a']V,[b']V)$ bijects the $[a'b']$-fiber onto the product of the indicated $[b']$ and $[a']$ fibers by coprimality. The expression is independent of evaluation at any poles by meromorphic continuation. Applying (1) and (2), the coefficient of $C G_\chi^{[f]}$ equals
$$
           M(a,b)=N(d)b'a'\eta_1(b')^{-1}\eta_2(a')^{-1}.             \tag{6}
$$
If $a,b$ are positive rational integers prime to $f$ then all residue weights restrict to $\chi_K$ on rational units, because the associated modular forms have trivial nebentype. Here $N(d)=d^2$ and $\chi_K(d)^2=1$, so this matrix is separable and has rank one.

Instead choose a nonreal $\lambda\equiv1\bmod f$ such that $\lambda\ne\bar\lambda$, and take $a=\lambda^i,b=\lambda^j$, $0\le i,j<m$. Then
$$
   M_{ij}=\lambda^{i+j}\tau^{\min(i,j)},\qquad \tau=\bar\lambda/\lambda.
$$
Its determinant is
$$
                \det M=(N\lambda)^{(m-1)(m-2)/2}
                          [\lambda(\bar\lambda-\lambda)]^{m-1}.      \tag{7}
$$
For clarity (7) follows directly by factoring the $\lambda^i$ and $\lambda^j$ from rows and columns and subtracting consecutive rows of the $\tau^{\min(i,j)}$ matrix. The determinant of that core is $(\tau-1)^{m-1}\tau^{(m-1)(m-2)/2}$. Thus all entries lie in $\mathcal O$ and (7) is nonzero. Replacing each entry by its integral multiplication matrix on $\mathcal O$ gives a rational integer $2m$ by $2m$ matrix with determinant $N_{K/\mathbf Q}\det M$. Its logarithmic height is $O_\lambda(m^2)$ and the primes dividing any of these determinants for any $m$ belong to one fixed finite set.

The functional detecting a bad original study prime vanishes on the projected entries whenever it vanishes on $G_\chi^{[f]}$. This follows from (1), (5) and linearity over a coefficient field with the normalization constants adjoined. In contrast the same fixed integral scalar matrix (7) remains nonsingular outside its fixed prime support. Passing from the vanishing of the functional to rank loss of a chosen rational coefficient matrix would require an arithmetic comparison between that functional and one fixed system of evaluations. The trace and Jacobi calculations specify both objects without identifying them. The earlier [four-reference Fay calculation](../notes/2026-12-09-an-integral-extrapolation-to-the-original-four-references-and-two-fay-modes-of-the-same-fivefold-table.md) controlled two angular modes in a five-slot transform; equations (1) and (4) concern the actual pointwise product of the two indicated rank-zero CM functions projected by old isogeny traces.
