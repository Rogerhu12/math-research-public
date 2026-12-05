# R1179 — Analytic interpolation of the original coefficient ratio on a fixed binary congruence class

Let $S,H_3$ be the actual [R307](../results/R307-jzero-three-original-sources-exact-reference-values-and-full-first-companion.md) sections on $E_{17}$. There is an integer $a$ and a convergent binary analytic function $A(s)$ on $s\in2^a\mathbf Z_2$, with $A(0)=0$, such that
$$
                 h_m(S)=A(m)\,h_m(H_3)
       \qquad(m>0,\quad 6\mid m,\quad 2^a\mid m).              \tag{1}
$$
In particular $v_2(r_m)\ge v_2(m)-C$ there for one fixed constant $C$, whenever the reference is nonzero. The functions and estimates can be constructed in a finite extension of $\mathbf Q_2$; the ratios in (1) are the original rational ones.

## The disk representation and its axis values

Use the actual critical binary disk and its strict algebraic normal form from the [companion primitive proof](R1179-supplement-binary-logarithmic-primitive.md). With $r=\sqrt{17}$ one can write $z=x+\ell x^4$, $Y^2=1+C_0x^3$, $v_2(\ell)=0$, $v_2(C_0)=2$. A physical section on its chosen branch is $Y$ times a strictly overconvergent function of $x$. Equivalently in this character space one writes $\exp(d x^3)b(x)$, with $d=-34r$, $v_2(d)=1$ and $b$ strictly overconvergent. This last symbol is a frame: its ratio to $Y$ is a strictly overconvergent unit, even though the power series of $\exp(d x^3)$ itself need not converge on the closed $x$-disk. In the original coordinate $u=-x_E/(y_E+r)$, the base disk is $|u|\le1$. Scaling by a cube root $c$ of $2r$ identifies $cu$ with a good formal parameter of $Y_g^2+Y_g=X_g^3$. All four $E[2]$ are in the disk, are precisely its zeros of $z$, and preserve $z$ under translation.

We give the theta-group compatibility explicitly. On the cover let $g=\sigma(z)^{34}$, continued as $u^{34}$ times $Y$ times a strict unit. For $P\in E[2]$, choose $h_P$ with divisor $34(-P)-34(O)$. From the classical sigma translation identity,
$$
 D_z^2\log h_P=34(x_E(R)-x_E(R+P)).
$$
The single-valued meromorphic continuation of $\zeta(z)$ in $u$ on the disk follows directly from the overconvergent primitive in R1159, Section 2. Thus $34(\zeta(R+P)-\zeta(R))-D_z\log h_P$ is constant. Summing on the $P$-orbit makes it zero, since $\prod_jh_P(R+jP)$ has zero divisor. Hence $g^2(R+P)/(h_P(R)^2g^2(R))$ is constant. Rescale $h_P$ to absorb it. Translation lifts by $g\mapsto h_Pg$ and the two choices differ by the central sign. This gives the ordinary theta-group action on $g f$, with $f$ rational representing a global section. The lift is regular at all apparent zeros of $g$: $g/u^{34}$ is a strict unit times $Y$, and the zeros and poles of $h_P$ are exactly those required to cancel the change of $u^{34}$. The eight resulting deck transformations act simply transitively on the eight points above $z=0$. Their commutator is nontrivial by the theta-group pairing on $E[2]$ for the charge $34$ (the exponent $34/2$ is odd). The geometric order-three rotation $(x,Y)\mapsto(\omega x,Y)$ fixes the chosen origin and cycles the three nonzero translation cosets. These facts identify the deck group $G$ as $Q_8$: the nonabelian dihedral group of order eight admits no such permutation, as one of its three nonidentity cosets is singled out by the presence of elements of order four.

Over a sufficiently large finite extension of $\mathbf Q_2$, let $V_2$ be the irreducible two-dimensional representation of $G$ on which its center is $-1$. The original sources have the *same fixed factor* $v_2$ in this module; the $17$-part varies with the source. This is the degree-$34$ descent of the common local vector, recorded in [R292, Sections 1, 3–4](../results/R292-jzero-actual-minimal-theta-degree-and-cubic-source-module.md) and [R306, (15)–(17)](../results/R306-jzero-three-sextic-original-local-data-and-full-weight-squares.md). A sign convention for the lifts can at most change the common identification of $V_2$. Conjugation by the order-three geometric rotation on the $G$ factor is the usual symplectic action on the three nonzero translation cosets. It is also the action of the actual elliptic automorphism on global sections, so $v_2$ is an eigenvector of an implementing linear map $J$ on $V_2$: the actual sources are rotation invariant and pure tensors, and the global action factors across $2,17$ up to a scalar by the Heisenberg covariance. Scale $J$ so $J^3=1$. It has two distinct eigenvalues, since otherwise it would be scalar and could not permute the projectively distinct translations. Let $e$ be the group algebra idempotent projecting onto the $v_2$ eigenline inside $V_2$, and zero on all other irreducibles. It exists because the central-sign block is the full $2$-by-$2$ matrix algebra. The idempotent is fixed by conjugation by the rotation.

Fix a real radius $R>1$ sufficiently close to one, and work on the central-sign analytic functions $Y b(x)$ with $b$ in the complete Gauss Banach algebra for $|x|\le R$. All the finitely many translations and the rotation act boundedly on this same disk. Here are radius details. In the good formal parameter $cu$ the translation law is integral, the added torsion parameter has absolute value at most $|c|$, and $|c|R<1$. It therefore preserves $|u|\le R$, as does its inverse. The near-identity normal form change between $u$ and $x$ and its inverse differ from the identity by norm strictly below one on such a fixed disk after decreasing $R$. For the lifted action, the multiplier on $Y$ is a product of the strict gauge units and the rational $h_P$ times the ratio of the two $34$th parameter powers. The latter is regular and a unit on the closed disk by its divisor. The coordinate formulas extend strictly beyond radius one; the finitely many numerator and denominator functions after removing their known factors remain units on some larger disk by their Gauss norms at one. Decrease $R$ once for all these maps. These observations also apply to the equivalent exponential frame. The Euler derivative $\mathcal D=z\partial_z$ commutes with the deck symmetries, which fix $z$, and with multiplication of $z$ by $\omega$.

Let $\mathcal M_R$ be the image of $e$ in the rotation-invariant central-sign functions. It is a closed Banach subspace and contains the two actual sections. Evaluation at all eight points over $z=0$ maps equivariantly into functions on the simply transitive $G$ fiber. Its central-sign part is the matrix block $V_2\otimes V_2^*$ of the regular representation. The rotation, fixing the chosen identity sheet, acts on that block by $J\otimes J^{-*}$. After $e$ selects $v_2$ on the first factor, rotation invariance allows only the dual matching eigenline on the second. Thus the image on the fiber has dimension at most one. It has dimension one and evaluation at the chosen origin detects it because $H_3(0)=1$. In particular every $F\in\mathcal M_R$ with $F(0)=0$ vanishes on the entire fiber. This use of the regular representation applies to arbitrary analytic functions in the projected Banach space. It is independent of how many copies of $V_2$ occur away from the fiber.

## A bounded inverse on one fixed radius

In the exponential frame and variable $x$ one has
$$
 \mathcal D(\exp(d x^3)b(x))
 =\exp(d x^3) M(x)\nabla b,\quad
 M=\frac{1+\ell x^3}{1+4\ell x^3},\quad
 \nabla b=x b'+3d x^3 b.                                    \tag{2}
$$
The denominator of $M$ is a unit on the chosen radius. Multiplication by $M$ is injective with closed image and bounded inverse on its image by multiplicativity of the Gauss norm.

For $f=\nabla b$, the equations in degrees $j+3,j+6,\ldots$ give for every $j\ge0$
$$
  b_j=\sum_{k\ge1}(-1)^{k-1}(3d)^{-k}
                \prod_{l=1}^{k-1}(j+3l)\, f_{j+3k}.           \tag{3}
$$
Indeed iterate $b_j=(f_{j+3}-(j+3)b_{j+3})/(3d)$. Among any $k-1$ consecutive terms in this progression at least $\lfloor(k-1)/2^a\rfloor$ are divisible by $2^a$. Therefore the product in (3) has valuation at least $v_2((k-1)!)$. Since $v_2(3d)=1$, the absolute size of the scalar in each summand is at most $2^{1+s_2(k-1)}\le 2k$ for $k\ge1$ (with the empty product included). The weight shift costs $R^{-3k}$. Thus the formula defines a bounded operator on the *same* Gauss disk, with norm at most $\sup_{k\ge1}2k R^{-3k}$. The tail in the iteration tends to zero by the same estimate, even with one more linear factor in the product. The output has $|b_j|R^j\to0$ as $j\to\infty$. This proves injectivity of $\nabla$ and identifies its image by only the three initial coefficient equations: the backward solution automatically satisfies every equation in degrees at least three. Its image is closed. In particular there is a fixed constant $K_R$ with
$$
                      \|b\|_R\le K_R\|M\nabla b\|_R .
                                                               \tag{4}
$$

If $F\in\mathcal M_R$ vanishes at the origin, a solution of $\mathcal D B=F$ exists on every sufficiently close smaller radius $1<R'<R$. To see this, pass to the rotation quotient $v=(Y-1)/2$, $T=x^3=4(v^2+v)/C_0$, $W=z^3=T(1+\ell T)^3$. On the quotient $dW/W=3\,dz/z$. All zeros of $W$ lie in the unit disk, and $F$ vanishes at all of them by the fiber computation. The one-form $F\,dW/(3W)$ has no poles. Its primitive exists after an arbitrarily small loss of radius by termwise integration. More explicitly, for $R>1$ the relation between the $x$ radius and the $v$ radius is $|v|\le R^{3/2}$, since $4/C_0$ is a unit. Projection onto the central sign and descent back to $Yb(x)$ have no radius loss: dividing powers of $v$ by the monic equation $v^2+v=C_0 T/4$ gives degrees in $T$ at most half the original degree up to the one remaining factor $v$. The central-sign projection involves only the bounded involution $v\mapsto-1-v$ and a fixed scalar. Projecting with $e$ preserves the derivative equation on $R'$.

The same solution belongs to radius $R$. In (2) the numerator $1+\ell x^3$ of $M$ has all its roots at $|x|=1$; $F$ vanishes at them on both sheets. Hence after dividing by the exponential frame the coefficient function of $F$ can be divided by $M$ in the radius-$R$ algebra, either by division by its linear factors over the local extension or by Weierstrass division. The resulting $f$ belongs to radius $R$. Applying (3) on $R$ gives the same coefficients as the actual solution on $R'$. Thus all the equations, including the three low ones, hold, and the symmetries of that smaller-radius solution persist. This proves
$$
 \mathcal D\mathcal M_R=\{F\in\mathcal M_R:F(0)=0\},\qquad
 \mathcal D\text{ injective with bounded inverse on its image}. \tag{5}
$$

It follows that $(c,B)\mapsto cH_3+\mathcal D B$ is a bounded isomorphism from $K\oplus\mathcal M_R$ onto $\mathcal M_R$. Its inverse first takes $c=F(0)$ and then uses (4)–(5). Replacing $\mathcal D$ by $\mathcal D-s$ is a bounded perturbation of norm at most $|s|_2$. For all $s$ in a fixed sufficiently small closed disk about zero, the inverse converges as an operator-valued Neumann series, without changing $R$. Write the representation of the target as $S=A(s)H_3+(\mathcal D-s)B_s$. This proves analyticity and $A(0)=S(0)=0$. In the origin series at any integer $s=m$, the coefficient of $z^m$ in the last term is zero, giving (1). Boundedness of $A(s)/s$ on a smaller fixed disk proves the stated valuation inequality.

The comparison at $17$ involves different local torus character lines for $S$ and $H_3$, so the one-dimensional common fiber argument above is specific to the binary place.
