# R7 — The complete 219 product at a fixed characteristic-zero Gaussian CM point

**状态：已证明，中间结果。** 使用 [R3](R3-the-four-colours-and-original-219-brandt-product.md)、[R4](R4-avoiding-cm-heegner-corrections-and-borcherds-lift.md) 和 [R5](R5-full-ordinary-hecke-norm-of-the-original-product.md)。原完整乘积跨研究素数的非消失仍未证明。

Keep the generic auxiliary conditions in R3 and impose $Q=1\bmod8$, in particular $(3/Q)=1$ and $(219/Q)=-1$. The curve and its source point $P_*=(E_i,\text{fixed prime-to-}Q\text{ marking})$ are independent of $Q$. We prove the stronger formula
$$
 \overline{\left[\left.(N_Q\Psi)/\Psi^{\,Q+Q^2}\right|_{C}\right](P_*)}
  =
 \frac{\bar c_{y_0}\bar c_{y_2}^{\,Q^3}\prod_\beta\bar c_{y_\beta}^{\,Q}}
      {\bar c_{y_*}^{\,Q+Q^2}}\ \mathcal B_Q^{\,m},                     \tag{1}
$$
where brackets mean restrict the rational function to the fixed modular curve and take its regular value there. The characteristic-zero value exists, is nonzero, is a unit at the designated place over $Q$, and lies in a **fixed number field**. Each assertion holds for all permitted $Q=1\bmod8$ outside a fixed finite set. In particular the residue is determined by one characteristic-zero CM value at one fixed distinguished point. A factor of the original $\Psi$ evaluated at an individual Hecke target on its divisor need not have a nonzero point value: the regular rational function on the left is the complete restricted norm ratio.

Recall the hypotheses on $\Psi$. It is one fixed rational function on the marked fine Siegel threefold, whose divisor near the finitely many possible special targets of the ordinary correspondence equals $mD$ with $m>0$. A local equation has rank-one initial $c_yR_h^m$ in the physically marked target coordinates. These *actual* fixed constants occur in (1); there is no freedom to set them to one for a separately chosen global Borcherds product. Write $y_0,y_2$ for the connected and étale scalar targets respectively and $y_*$ for the source. The family $C$ comes from the fixed isogeny $E_i^2\to A$ with rational matrix $\operatorname{diag}(8+3i,1)$. Its integral formal tangent on the genus-two space is, up to scale, $S_C=\operatorname{diag}((8-3i)/(8+3i),1)$, an anisotropic binary form at every allowed auxiliary $Q$. On this tangent all 48 $\ell_J(S_C)$ are nonzero outside a fixed finite set.

## A fixed elliptic family in the Siegel space

Put $K=\mathbf Q(i)$ and $\gamma=8+3i$, of norm 73. Use the right rational basis $1,j$ of the Hamilton algebra, in which the Hermitian form of the Siegel note is $2I$. Take the isogeny from the square of the Gaussian elliptic curve with the same conjugate complex structure,
$$
 E_i^2\longrightarrow A,\qquad P=\operatorname{diag}(\gamma,1)
$$
in these rational bases. Its lattice image is $\gamma\mathbf Z[i]+j\mathbf Z[i]\subset O$, of index $2\cdot73=146$, and its pulled-back polarization is the product form $2\operatorname{diag}(73,1)$. On an elliptic modular curve of sufficiently divisible fixed full level, vary $E_i^2$ as the square of the universal elliptic curve, equipped with this fixed product polarization. Transport the indicated finite kernel through the prime-to-$Q$ level and quotient by it. The kernel is isotropic for the pulled-back polarization, as at $E_i^2$, and the descended polarization has type $(1,2)$ fibrewise. Choose sufficient level, for instance divisible by $8\cdot146$, to transport the marked level eight on the quotient via preimages in the torsion of the square. This gives a fixed map $C\to S$, taking its Gaussian point to the source $y_*$. Work over a fixed number field of definition and remove the finitely many primes of bad reduction of the data.

In the source basis the elliptic-square deformation at this point has tangent matrix proportional to $\operatorname{diag}(73,1)$, by the product polarization. Transport to the target rational Hodge basis $1,j$ gives, up to a common scalar,
$$
 S_C=(P^{-1})^\top \operatorname{diag}(73,1)P^{-1}
         =\operatorname{diag}(\bar\gamma/\gamma,1).
$$
The comparison uses the Hodge kernel with the fixed embedding $\iota(i)=i$; using the opposite convention consistently gives the conjugated formula. At every allowed $Q$, $(3/Q)=1$, $(219/Q)=-1$, and $Q=1\bmod 8$; hence $(73/Q)=-1$. Since $\bar\gamma/\gamma=73/\gamma^2$, this binary tangent form is **anisotropic** over $\mathbf F_Q$. In particular the first diagonal entry in every mixed source Smith basis is nonzero modulo $Q$. The integral unit relating the elliptic Serre–Tate coordinate to the polarized tangent does not affect this statement.

For $J=A_1i+B_1j+C_1k$ the linear branch equation on arbitrary tangent matrices is proportional to
$$
 \ell_J(S)=-(B_1+C_1i)S_{11}-2A_1iS_{12}-(B_1-C_1i)S_{22}.
$$
In particular $\gamma\ell_J(S_C)=-(16B_1+6C_1)$ is nonzero, since $B_1,C_1$ are both odd for norm 219. This also holds after excluding finitely many $Q$. Thus $C$ cuts all original branch germs properly and transversally at the source and both scalar targets. On $C$ the reduction of the two scalar norm factors is the ordinary scalar $R_0$ formula with the three-variable linear forms $\ell_J$ evaluated at $S_C$ in place of $F_J$ evaluated at a Veronese point. There is no change in the actual scalar $c_y$: the homogeneous initial forms are products of these linear factors with the same fixed overall scalar, determined by their restriction to the rank-one conic. Their coefficients reduce over $\mathbf F_Q$. The mixed norm computation uses only that the first source entry is nonzero; by anisotropy it gives precisely $R_{h(\beta)}(x_\beta)^m$ for every $\beta$ simultaneously. Therefore on reduction, the leading coefficient of the one-variable ratio $(N_Q\Psi)/\Psi^{Q+Q^2}$ at the ordinary Gaussian source is the right side of (1).


## Exact equations instead of exchanging base change and an initial

Work over the completion of the maximal unramified extension at $Q$. Each indicated target $A$ in characteristic zero is the canonical lift of its ordinary reduction: at a split Gaussian prime its CM action separates the connected and étale summands. Choose paired Tate bases for the polarized Serre–Tate parameters. At the canonical target any one of its 48 integral Rosati-selfadjoint endomorphisms $T_J$ has étale matrix $T$. Its polarized lifting criterion is the single equality between the two off-diagonal entries of the bilinear pairings $q'(Tu,v)$ and $q'(u,Tv)$; the swapped equality is its inverse, and diagonal equalities follow from symmetry. Explicitly a local equation for the corresponding marked branch is
$$
          L_J(q')=\chi_{\lambda_J}(q')-1,\qquad
    \chi_{\lambda}(q')=(q'_{11})^{\lambda_{11}}
                       (q'_{12})^{\lambda_{12}}(q'_{22})^{\lambda_{22}}.
$$
For example if $T=\left(\begin{smallmatrix}a&b\\ c&d\end{smallmatrix}\right)$, one can take $\lambda=(-b,a-d,c)$ in these paired coordinates. The exponents lie in $\mathbf Z_Q$; they define characters of the formal torus. This is the [bilinear Serre–Tate lifting criterion of Katz, Theorem 2.1(4)](https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf). Its linear equation is precisely the branch tangent $\ell_J$ up to the convention for a common antisymmetric coordinate. Here $\lambda$ is primitive: $T$ is nonscalar modulo $Q$, because its characteristic polynomial is irreducible over $\mathbf F_Q$. Neat level identifies its branch with the lift locus of this endomorphism, locally counted modulo sign. Distinct reduced branches and their divisors spread away from fixed primes. Thus in the formal neighborhood a local rational presentation of $\Psi$ is a unit $U_y(q')$ times the product of these $L_J$'s with the fixed signed exponents $me_J,\ e_J=4\mathbf1_{c(J)=h}-1$. Its scalar times the scales of the $\lambda_J$'s is exactly $c_y$, already determined by the geometric initial.

On $C$ use the elliptic Serre–Tate parameter $1+t$. The entire map on formal tori has the form
$$
           q_{ij}=(1+t)^{M_{ij}},\qquad M=M^\top\in M_2(\mathbf Z_Q).
$$
Indeed this holds for a polarized square of the elliptic family by bilinearity, and the prime-to-$Q$ quotient defining $C$ changes the two bases by $Q$-integral invertible matrices. The reduction of $M$ is the tangent $S_C$ up to scalar in the fixed basis. In each middle source Smith basis $M_{11}$ is a unit by anisotropy. In both scalar bases $\lambda_J\cdot M$ is a unit because $\ell_J(S_C)\ne0$.

## Character norms on all full branches

To expand along $t=0$ in characteristic zero one may adjoin a $Q$th root of unity $\zeta$ and use the local $Q$th root $w=(1+t)^{1/Q}$ with $w(0)=1$. Its power series here is only used as a characteristic-zero expansion at the chosen local point. The distinct $Q$-power phase choices enumerate the entire finite étale fibre in that characteristic. Evaluations of integral target units at phase points $q'_{ij}=\zeta^{A_{ij}}$ reduce to $\bar U_y(1)$ since all those points specialize to the canonical one.

**Étale axis $r=2$.** Its $Q^3$ targets are $q'_{ij}=\zeta^{A_{ij}}w^{M_{ij}}$, with $A$ varying over the three-dimensional symmetric space over $\mathbf F_Q$. For a fixed primitive row $\lambda$, the residue $\lambda\cdot A$ takes each value exactly $Q^2$ times. Hence the exact norm of its branch equation along the curve equals
$$
 \prod_{A}(\zeta^{\lambda\cdot A}w^{\lambda\cdot M}-1)
        =\big((1+t)^{\lambda\cdot M}-1\big)^{Q^2}.
$$
There is no sign since $Q$ is odd. This combines all translated branches, including each intersection with this Humbert locus at characteristic-zero torsion targets. Its $t$-initial is $(\lambda\cdot M)^{Q^2}t^{Q^2}$. For the signed product the net $t$-order is zero. The norm of target units is a $Q$-adic unit reducing to $\bar U_{y_2}(1)^{Q^3}$. In translating this back to the geometric initials, the unit appears with exponent $Q^3$, while the linear-form scales are raised to $Q^2$. Equivalently, one may track the Frobenius twists in the Tate trivialisations as justified below.

**Mixed branch $r=1$.** In Smith bases its $Q$ targets have
$$
     q'_{11}=\zeta^a w^{M_{11}},\qquad
     q'_{12}=(1+t)^{M_{12}},\qquad
     q'_{22}=(1+t)^{QM_{22}} .
$$
The first coefficient $\lambda_{11}$ is a unit for every mark, since the corresponding quaternion has no rational eigenrow at $x_\beta$. Thus $a\lambda_{11}$ runs over all of $\mathbf F_Q$, and the exact norm is
$$
        (1+t)^{D_J}-1,\qquad
       D_J=\lambda_{11}M_{11}+Q\lambda_{12}M_{12}+Q^2\lambda_{22}M_{22}.
$$
Its $t$-initial has unit coefficient $D_J\equiv\lambda_{11}M_{11}\bmod Q$. The signed exponents again sum to zero. The target unit reduces with exponent $Q$, and the individual reduced linear coefficients are in $\mathbf F_Q$ in the chosen Tate bases. The limiting direction is exactly the annihilating row $x_\beta$, already identified in the full ordinary norm note.

**Connected axis $r=0$.** Its single equation becomes $(1+t)^{Q\lambda\cdot M}-1$. The characteristic-zero $t$-initial is $Q(\lambda\cdot M)t$. Here the $Q$-adic valuation 1 of each factor is real: one must first cancel it using $\sum_J me_J=0$. The resulting angular factor is a unit, and reduces with direction $S_C$. The target and source scalar maps act on the fixed Gaussian étale column space by scalars, so they give the same projective direction.

**Comparison with the marked constants.** In the chosen integral Tate bases the $\lambda_{ij}$ and $M_{ij}$ lie in $\mathbf Z_Q$, so all their reduced scalar evaluations lie in $\mathbf F_Q$. Each evaluation of the *whole* normalized target equation (the unit at 1 times the signed linear evaluation) equals $c_y$ times the corresponding product of $\ell_J$'s, by the ordinary Hodge comparison and the marked initial. For $r=2$ one may therefore raise the signed reduced linear evaluations from exponent $Q^2$ to $Q^3$, and for the middle branch from exponent 1 to $Q$. This puts them under the same Frobenius power as the local unit, including if the unit reduces over an extension of $\mathbf F_Q$. The physical $\ell_J$ and $S_C$ give values in $\mathbf F_Q$ in the R3 coordinates. The numerator has thus exactly the two $c_y$-powers in (1) and the $Q$-powers of the middle values; the source contributes $c_{y_*}^{Q+Q^2}$ to the denominator. The two scalar angular evaluations at $S_C$ cancel with the corresponding source evaluations since their exponent difference $1+Q^3-Q-Q^2$ is divisible by $Q-1$; the mixed angular evaluations are $\mathcal B_Q^m$. This proves (1).

The separate local norm factors and their restricted signed products all have order zero in characteristic zero, with unit value after the indicated cancellations. Consequently the restriction of the global rational function is defined and nonzero at $P_*$. Its value is algebraic in the fixed compositum of the fields of definition of $P_*, C,\Psi$ and their ambient correspondence. The spherical $Q$-correspondence adds no moving level field when $Q=1\bmod8$. Although local phases at the individual Hecke targets involve $\zeta_Q$, the full determinant norm is global over this fixed field. No average over a varying Gaussian ring class field has entered. Equation (1) does not yet control the $p$th-power residue of this fixed-field but $Q$-dependent sequence at infinitely many study primes.

## A positive rational field norm without a splitting condition on the fixed data

Let $F$ be a fixed field of definition of all the data, their marked targets and $c_y$, enlarged to contain $K=\mathbf Q(i)$. Write
$$
       A_Q=\left[\left.(N_Q\Psi)/\Psi^{Q+Q^2}\right|_C\right](P_*).
$$
Let $y_a,y_b$ be the two scalar target markings, now an **unordered** pair. Then the positive rational number
$$
     V_Q=\frac{N_{F/\mathbf Q}(A_Q)\,N_{F/\mathbf Q}(c_{y_*})^2}
      {N_{F/\mathbf Q}(c_{y_a}c_{y_b})\prod_\beta N_{F/\mathbf Q}(c_{y_\beta})}
           \quad\text{satisfies}\quad
           V_Q\bmod Q=\mathcal B_Q^{\,m[F:\mathbf Q]} .                \tag{2}
$$
The true multiplicities of the mixed target markings in this expression are retained. No residue-degree restriction on $F$ at $Q$ is needed.

To check all embeddings, first fix one Gaussian place $\pi\mid Q$. Formulas above apply at every $F$-place above $\pi$: the polarized CM surface and its actual level are defined over $F$, the sections satisfy $\eta_\beta=\beta\eta$ over that field, and one chooses over $F$ a rational Hodge frame realizing the left quaternion algebra by the fixed matrices $\rho(a)\in M_2(K)$. The choice is unique up to a common scalar as an intertwiner of the simple two-dimensional module. The algebraic equalities on the finite marked target set, linear tensors and chosen curve then spread simultaneously over all primes outside a fixed exceptional set. In particular a conjugation over $K$ carries the *entire* marked tuple and its frames to the conjugated tuple. In those transported frames the matrices, labelled exponents and target choices still obey the same integer equalities. This does not assume Galois fixes any pointwise torsion marking or the scalars $c_y$. Equivalently apply (1) at each place of $F$ above $\pi$ before embedding all conjugates.

Put $a'_Q=N_{F/K}A_Q$, $c'_y=N_{F/K}c_y$. Multiplying (1) over embeddings fixing $K$ gives its right side with the $c'_y$'s and $\mathcal B_{Q,\pi}^{\,m[F:K]}$. Every $c'_y$ is a unit in the split-prime residue field $\mathbf F_Q$, so its $Q$th, $Q^2$th and $Q^3$th powers all reduce to itself. Hence
$$
 a'_Q\frac{(c'_{y_*})^2}{c'_{y_a}c'_{y_b}\prod_\beta c'_{y_\beta}}
        \equiv\mathcal B_{Q,\pi}^{\,m[F:K]}\pmod{\pi}.
$$
At $\bar\pi$ the connected and étale scalar targets may interchange. The displayed expression is symmetric in them and the same reduction argument applies. For $u=\rho(j)=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$, the conjugate quaternionic embedding satisfies $\rho'(a)=u^{-1}\rho(a)u$ for all $a$, as one checks on $i,j$. Taking $x'_\beta=x_\beta u$, each two-row determinant for a given $J$ is multiplied by $\det u=1$. The dyadic colours are the same. Consequently $\mathcal B_{Q,\pi}=\mathcal B_{Q,\bar\pi}$ in $\mathbf F_Q$. Taking $N_{K/\mathbf Q}$ proves (2); all the norms from $F$ are positive since $F$ contains $i$.

Thus bounding $m[F:\mathbf Q]$ away from the study prime suffices for the *complete* ordinary rational norm to preserve every $p$-primary power-residue test in the original coordinate. The right side uses the full global Hecke transformation of the one chosen function. No individual Schofer normalization of a CM cycle is asserted to equal that transformation without matching its levels and scalar. Nonvanishing of the original residues for unbounded study primes remains open.
