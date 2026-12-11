# The inert binary disc on a split toric quotient and an explicit two-adic direction test

Let $p>67$ be an actual exceptional prime and assume $v_2 J=8$. Write
$$
 X=X_{\rm ns}^+(p),\qquad Y=X\times_{X(1)} X_0(2),\qquad
                 \pi:Y\longrightarrow X
$$
with normalization understood. Put $t=\lambda(1-\lambda)$, with $\lambda$ the ordered Legendre parameter in the branch distinguishing one binary point. By the cubic equation
$$
                  t^3+(J/256-3)t^2+3t-1=0
$$
its completion is the unramified cubic $F_2$ over $\mathbf Q_2$. Let $\alpha$ be its residue, $\alpha^3+\alpha+1=0$.

Use a nonzero quotient map $\varphi:\operatorname{Jac}(Y)\to A_f$ for a simple $2$-new factor with $a_2=1$, trivial character and coefficient field $K_f$. We use a quotient with an integral cocharacter lattice and allow saturation by $\mathcal O_{K_f}$ as in [the split Steinberg calculation](R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds.md). Write
$$
     B(P)=\varphi([3P-\pi^*\pi(P)]),\qquad P\in Y .
$$
On our three conjugate branches this has trace zero. For a prime $\lambda_2\mid2$ of $K_f$ let $K'=K_{f,\lambda_2}$, $R$ its integers and $\kappa$ its residue field. Use a basis of the saturated rank-one local torus cocharacter lattice. The trace-zero logarithm is a vector in
$$
             \mathcal V=\ker(\operatorname{Tr}_{F_2/\mathbf Q_2})
                                       \otimes_{\mathbf Q_2} K'.
$$
We use the integral normalization of this logarithm in §2. Fix any line $D\subset\mathcal V$.

**Theorem.** The condition that the logarithm of $B(P)$ belong to $D$ cuts out finitely many parameters in this disc. For each of the three residue branches an unconditional bound is $2M+4$, where $M=2(p-1)(p-3)$. If the slope $m$ of the toric lift of $B$ in the explicit annulus below is a unit at $\lambda_2$, then there are at most **three** parameters across all three branches together, and at most **one** if the reduced ratio $\bar A/\bar m$ of the first two Laurent data is outside $\mathbf F_4$ in an algebraic closure.

In fact the slope and one further coefficient give a necessary congruence for the direction of a primitive generator of $D$, without assuming any integral primitivity of the point defining $D$. For example if the number field $F$ of the actual binary point has signature $(1,1)$, $p$ is unramified in its normal closure and $p\nmid h_F$, take $f$ and a nonzero standard CM component from [the fundamental-unit CM construction](R2119-a-cm-divisor-detected-by-the-fundamental-unit-of-a-variable-cubic-field.md). The standard multiplicity is one, so the line of this fixed CM component is a required direction for the actual $B(P)$, including if the latter vanishes. The bound is for fixed direction and quotient; it is not a bound on the number of possible cubic fields.

## 1. An annulus with a fixed rational three-line

The occurrence of the rational three-line and the necessary congruence $J/256=3\bmod4$ were already proved in [the original dyadic three-line theorem](R2119-the-original-dyadic-three-line-and-a-complete-single-prime-class-test.md), §§I–II. We explain compatibility with the $p$-mark here. The good special fiber is supersingular in characteristic two. The discriminant valuation is nonzero modulo three by $J=c_4^3/\Delta$, so inertia in a good reduction field has order divisible by three by the unit-discriminant scaling. Its projective order-three automorphism acts on the good prime-to-two labels, and lies in the actual nonsplit Cartan, hence $p=-1\bmod3$. Here the special projective automorphism group is $A_4$, acting on the four three-lines, with the subgroups of order three precisely the point stabilizers. For example the action on $E[3]$ is faithful modulo signs by the full level, and its order is $12$ by the automorphisms of the supersingular cubic. A projective order-three element on $p$-torsion fixes a unique nonsplit-normalizer marking since it must be a rotation there and its centralizer is the unique Cartan containing it. Thus the distinguished three-line in the good special fiber specifies the actual $p$-mark. Both correspondences are equivariant for descent. The three-line is unique since the order-three element has just one fixed line on the four letters.

In the Tate normal form $y^2+a xy+y=x^3$ put $s=a^3$, with $(0,0)$ the specified three-point. Then
$$
                       J=s(s-24)^3/(s-27).
$$
The rational three-line gives $s\in\mathbf Q_2$ by the parameter calculation of the cited theorem, and $v_2 s=2$. Indeed $s-27$ must be odd for integral $J$ and the valuation eight forces $v_2(s-24)=2$. Write $s=4r$ and $r=1+2x$ with $x\in\mathbf Z_2$.

For the selected two-torsion abscissa $x_C$ let $b=a x_C$, $u=2/(1+b)$. Completion of the square gives $4b^3+s(b+1)^2=0$. The binary invariant distinguishing this root is the negative product of its two root differences divided by the square of the opposite difference. Substitution gives
$$
       s=(u-2)^3/u,\qquad
       t=\frac{(b+3)(b+1)^3}{4b+3}
         =-16u^{-4}\frac{1+u}{1-8/u}.                             \tag{1}
$$
Consider the annulus $0<v_2u<3$. On it $v_2s>0$, and the family with $a^3=s$ has good reduction. The indicated $p$-mark extends over this good disc: the finite étale prime-to-two labels are constant over the strictly henselian deformation disc, and we choose the unique nonsplit marking fixed by the special order-three stabilizer of the three-line. It is defined over the ground disc by the same uniqueness. The change $a\mapsto\omega a$ with the corresponding rescaling of abscissae preserves this marking and the distinguished binary label. Consequently the family gives a $\mathbf Q_2$-analytic map to $Y$ on the annulus. Explicitly near $u=2$ one can take $a=(u-2)/\sqrt[3]u$ on the étale cube-root cover of the annulus, with $x_C=b/a$ extending as the nonvanishing analytic function $-u^{-2/3}$ there. This also verifies extension through the CM center. Away from special invariants the labels specify the normalization directly and across them use the smooth marked family. At the original point the special automorphism argument identifies the transported marking with the original one.

For $s=4r$ the three branches have $u=2w$ with
$$
                            (w-1)^3=rw,\qquad
                            \bar w=\alpha^5 .                     \tag{2}
$$
In fact $w$ is a unit and (1) gives $\alpha=\bar w^{-4}$. The cubic in (2) has three simple roots on reduction over $\mathbf F_8$. Each $w(1+2x)$ is therefore analytic for $|x|_2<2$ with integral series in $2x$ over the unramified cubic. Its conjugates are the other two branches.

## 2. The normalized logarithm

The split torus uniformizing $A_f$ has constant period lattice. The map $B$ on the annulus lifts analytically to the torus over $\mathbf Q_2$: after base change to a completed algebraic closure the analytic annulus retracts to an interval and is simply connected, and the uniformization is a topological covering with analytic local inverses. The lift descends since Galois changes it by a constant period, giving a continuous homomorphism from a compact group to a discrete free abelian group, hence zero. See Baker–Rabinoff, [The skeleton of the Jacobian, the Jacobian of the skeleton, and lifting meromorphic functions from tropical to algebraic curves](https://arxiv.org/abs/1308.3864), §4 for the universal covering description. Write $U(u)$ for this lift, in multiplicative coordinates.

Each coordinate on the entire open annulus has the form
$$
        c u^m\left(1+\sum_{j>0} a_j u^j+
                                  \sum_{j>0} b_j(8/u)^j\right),
                 \qquad c\in\mathbf Q_2^\times,\quad a_j,b_j\in\mathbf Z_2 .
$$
Indeed an invertible analytic Laurent series has one strictly dominant monomial on the skeleton: a tie gives a geometric zero by the Newton polygon. The maximizing degree is constant by connectedness. Dividing by that monomial and taking limits at the two ends gives the integral bounds. The vector $m$ of slopes and $A$ of coefficients $a_1$ are independent of the lift since another lift differs by a constant. Project these vectors to the saturated lattice at $\lambda_2$, denoting the results by the same letters in $R$.

Use the trace-zero toric unit
$$
                  U(2w)^3\Big/\!\prod_{\sigma\in
                         \operatorname{Gal}(F_2/\mathbf Q_2)} U(2w^\sigma).
$$
Its valuation is zero on each torus coordinate and the product of the three conjugates is one. It represents $3B(P)$ and is independent of the lift. Let $C(x)$ be its coordinatewise logarithm divided by two, projected to the local cocharacter basis. This is our normalization. For general trace-zero points use the same procedure with any torus lift over $F_2$, which exists by the constant period lattice. The construction is additive and commutes with endomorphisms, and kills only torsion on trace-zero points in the full torus, since a unit with zero logarithm is torsion. On a rank-one $K_f$-space the resulting logarithms are therefore proportional after projection to each coefficient place where the comparison vector is nonzero. At least one place detects any nontorsion comparison point. For the CM application choose such a place.

The series $C(x)$ has integral coefficients and converges on $|x|_2<2$. This follows from (2) by writing the unit as a constant unit times an analytic function equal to one at zero, with integral coefficients in $2x$; the logarithm divided by two is integral on the closed unit disc. Factor out the Teichmüller part on the constant. Reduction **as a power series** in the basis $(\alpha,\alpha^2)$ of the residue trace-zero space gives
$$
           \boxed{\quad \overline{C(x)}
             =\bar m(\alpha+\alpha^4 x+\alpha x^2)+\bar A\alpha^2 .
                   \quad}                                          \tag{3}
$$
Here the powers of $\alpha$ denote vectors in $\mathbf F_8^0\otimes_{\mathbf F_2}\kappa$, and $\alpha^4=\alpha+\alpha^2$. Indeed $w(1)^7=1+2(w(1)+w(1)^2)\bmod4$ by (2). Hence $(w(1)^7-1)/2$ reduces to $\alpha^2$. Also $d\log w/dr$ at $r=1$ reduces to $\bar w^{-2}=\alpha^4$. Use
$\log(1+2h)/2\equiv h+h^2\bmod2$ coefficientwise, first on $w(1)^7$ and then on $w(r)/w(1)$. The resulting slope terms are exactly those in (3). On the Laurent unit only $a_1u$ survives modulo four, yielding $a_1(\bar w+\bar w^2)=a_1\alpha^2$ after the logarithm. This calculation precedes projection of the integral vectors, so there is no squaring of their $\kappa$-coordinates. All terms have trace zero, and the trace subtraction and multiplication by three therefore leave them unchanged on reduction.

## 3. Testing a direction

Choose an integral basis lifting $(\alpha,\alpha^2)$, a primitive generator $d$ of $D$ and put $f_D(x)=\det(C(x),d)$. Suppose first that $m$ is a unit. Formula (3) after taking this determinant gives a nonzero polynomial of degree at most two, since the linear and quadratic coefficients before taking the determinant are independent. All higher coefficients have positive valuation. Thus the number of zeros with $x\in\mathbf Z_2$ on the branch is at most two by Strassmann. Unless $\bar D$ is spanned by $\alpha^4$, each allowed parity gives at most one zero since its derivative is a unit. This last assertion follows also by taking a divided difference between two arguments of the same parity.

Set $a=\bar A/\bar m$. At $x=0,1$ respectively the two projective reductions in the ordered basis are
$$
                              a,\quad a+1
$$
with slope meaning second coordinate divided by first. The other two branches apply the powers of the rotation $z\mapsto1+1/z$ to this pair, by residue Frobenius on the first tensor factor. The derivative direction has slope $1$ on the first branch and rotates in the same way.

If $a\notin\mathbf F_4$, the two orbits have size three and are disjoint. Indeed the fixed slopes solve $z^2+z+1=0$, and $a+1=1+1/a$ or $a+1=1/(1+a)$ forces $a=1$ or $0$. No slope is a derivative direction, giving the bound one. If $a\in\mathbf F_4\setminus\mathbf F_2$ the two slopes are distinct fixed points, hence at most one simple candidate on each branch. If $a\in\mathbf F_2$ the six possibilities cover the three rational slopes twice each. For any one of these slopes just one branch has that derivative direction. Thus among the two possible branch-parity pairs at most one can give more than one zero. This proves the asserted bound three.

## 4. A bound without the slope hypothesis

Let $Z$ be the normalized fiber product of $X$ with the ordered level-two curve. It is geometrically connected by independence of the two levels (surjectivity of the simultaneous reduction of $\mathrm{SL}_2(\mathbf Z)$). The degree over the invariant line is $3p(p-1)$, the elliptic stabilizers are trivial on the ordered level and all cusps have width $2p$, since a nontrivial unipotent of order $p$ is outside the normalizer. Hence
$$
                  g(Z)=1+(p-1)(p-3)/4.
$$

After scalar extension to a completed algebraic closure the derivative $df_D$ is the pullback of a **nonzero** holomorphic differential on $Z$. Indeed selecting a coefficient coordinate of the logarithm gives a nonzero invariant one-form on $A_f$ by toric uniformization. Its pullback by $B$ is nonzero: $\varphi$ is surjective and kills the old image from $X$, so on the Jacobian this map induces $3\varphi$. The three pullbacks along the three forgetful maps $Z\to Y$ sum to zero. By irreducibility of the standard representation of $S_3$ in characteristic zero, the sum-zero plane of coefficients injects into the space of forms under this triple. The determinant functional is nonzero on the trace-zero plane, and taking the trace subtraction realizes it by nonzero sum-zero coefficients in the three embeddings. This proves the assertion. More explicitly, one uses the ordered labels corresponding to the three series $w,w^\sigma,w^{\sigma^2}$ of (2) on the same analytic disc, with $\sigma$ a generator. Differentiating the torus logarithms gives the three indicated pullbacks up to the common nonzero scalar. No analytic continuation of a primitive around the full curve is needed.

Throughout $|x|_2<2$ one has $v_2J=8$, so $J$ avoids $0,1728,\infty$ and the maps to the invariant line are étale there, including the map from the three-line parameter $s$. Our disc thus maps étale to $Z$, and at most four parameters can map to the same geometric point since $s\mapsto J$ has degree four. Hence the derivative has at most $M=4(2g(Z)-2)$ geometric zeros with multiplicities on this disc.

Write $f_D=\sum a_i x^i$. For any value-group radius $1<R_0<2$, let $j-1$ be the last index maximizing $|j a_j|_2 R_0^{j-1}$ for the derivative. The closed-disc Newton polygon gives $j-1\le M$. If $i$ is the last index maximizing $|a_i|_2$ and $i>M+1$, then
$$
             R_0^{i-M-1}\le R_0^{i-j}
                  \le |j|_2/|i|_2\le i .
$$
Taking $R_0$ up to two gives $i\le 2M+4$. This also holds if $i\le M+1$, and Strassmann finishes the proof.

In particular the comparison with the CM direction is finite even if the first Laurent data vanish in the residue field. A uniform exclusion would need more, for example a restriction on the direction as the CM field varies or a way of eliminating the remaining lifts simultaneously.
