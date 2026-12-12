# R2439 — Three genuine mixed order-$r$ periods recover the original ordinary quadratic coefficient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-three-genuine-mixed-order-r-periods-recover-the-original-ordinary-quadratic-coefficient.md)。以下保留全部证明正文。

# Three genuine mixed order-$r$ periods recover the original ordinary quadratic coefficient

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $r$ be sufficiently large and split in $K$. Write $\nu$ for the first native anticyclotomic character, $s=\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)$, and $\vartheta_r(T)$ for the original ordinary trivial-tame theta element in a chosen generator. Set $\bar\lambda=\operatorname{ord}_T(\vartheta_r\bmod r)$. Fix any regular split prime $q$ with $r\mid q-1$ and a nonzero additive order-$r$ direction $w$ at $q$. Use compatible character labels with values $\zeta_r^{\,w}$ and $\zeta_r^{\,\nu}$, and set $\pi=\zeta_r-1$.

For $a=1,2,3$ let $Y_a$ be the primitive unaveraged integral toric sum at $w+a\nu$, divided by $\pi^2$ and reduced modulo $\pi$. All three have the same full conductor $qr^2$. Then
$$
                  \bar\lambda=2
               \quad\Longleftrightarrow\quad
                  Y_3-2Y_2+Y_1\ne0 \quad\text{in }\mathbf F_r .   \tag{1}
$$
The same holds on any three consecutive nonzero slopes, and for any nonzero common spacing with the corresponding quadratic interpolation. Thus every regular tame mark detects the same original condition using three characters which are all ramified at that mark and at $r$. Moreover all slopes $a\ne0$ give the values of one polynomial in $a$ of degree at most two in this normalization. For any $r$ with $s>2$ that polynomial is zero. For $s=2$ it is a scalar times the square of an affine linear function.

More generally assume $s<r-1$. In the ordinary theta element on the native group times any finite set of order-$r$ regular tame quotients, normalize the tame traces at augmentation by the units $a_q(E)-2$. The first homogeneous term in joint augmentation degree $s$, allowed to vanish on a given support, is
$$
                                H(u)=c_r\det D_u .                \tag{2}
$$
Here the native coefficient is included, $D$ is the actual two-step obstruction on the original residual Selmer group in a fixed basis, and the compatible scalar $c_r\ne0$ is independent of the support. This also recovers the entire pure native coefficient from $s+1$ fully tame-ramified mixed directions when $s+1$ such distinct nonzero slopes are available.

## A common ordinary element for the mixed evaluations

Use the genuine fixed definite quaternionic vector and take the ordinary stabilization at $r$. At fixed tame conductor its group-ring sums are compatible under projection in native depth by the ordinary Hecke relation; this is the construction in [ordinary theta interpolation, §4.1](https://arxiv.org/html/2408.13932v3#S4). Project each tame factor to the chosen cyclic order-$r$ quotient. Thus in every fixed support there is a common integral element $F$ of the corresponding completed group algebra. The spherical and the stabilized primitive evaluations at $r^b$, $b>0$, differ by a unit which, in standard fixed compatible CM points, is $\alpha_r^{-b}$: the predecessor term in the stabilization sums to zero on a primitive character. Equivalent choices of compatible toric origins can also introduce a character value, which equals one modulo $\pi$. Consequently the three raw residues in (1) differ from those for $F$ by the same nonzero scalar. In particular the nonvanishing in (1) does not require a branch chosen separately at each slope.

At a tame coordinate specializing to the trivial character, the full trace is the Hecke operator minus the two split horizontal terms, with constant $a_q(E)-2$ a unit. The class-group unit-index convention on passing to conductor one is the same as for the fixed primitive trace; alternatively relative normalization may include a fixed prime-to-$r$ scalar on the starting level. At trivial native component the ordinary stabilization contributes the two split Euler factors using $\alpha_r$, with values at augmentation both $1-\alpha_r^{-1}$. These are nonzero modulo $r$ by ordinary nonanomalous reduction, and the factors remain units at every $r$-power character. Hence on every nonzero direction, including directions missing some of the coordinates, the valuation of $F$ specializes to the primitive unaveraged valuation in [the true wild order theorem](../notes/2026-12-12-the-ordinary-wild-discriminant-exactly-cancels-the-gauss-factor-in-the-genuine-toric-order.md). In particular it is always at least $s\ge2$. The value at the completely trivial character is zero.

## Extracting the initial homogeneous polynomial

Over $\mathbf F_r$ use coordinates $T_j=\gamma_j-1$, with $T_j^r=0$ for an order-$r$ tame quotient. In total degrees less than $r$ these impose no homogeneous relations. A direction with coordinate labels $u_j$ sends $T_j$ to $(1+T)^{u_j}-1=u_jT+O(T^2)$ in the cyclic quotient; native and tame use the same convention. Reduction modulo $\pi$ of a first nonzero homogeneous coefficient of degree $d<r-1$ is therefore evaluation of its homogeneous polynomial at $u$. Terms divisible by $r$ contribute valuation at least $r-1$ throughout.

The bound at all directions eliminates degrees less than $\min(s,r-1)$: otherwise their first nonzero homogeneous polynomial would vanish at every vector of a finite affine space over $\mathbf F_r$, impossible for degree less than $r$. In particular the common degree-two coefficient in one tame and one native variable has the form
$$
                       h_{20}X^2+h_{11}XY+h_{02}Y^2 .
$$
For $r>3$ the stabilized residue at $w+a\nu$ is its evaluation at $(1,a)$, in the basis with tame direction $w$. Its second difference is $2h_{02}$. Specializing the tame variable to zero gives the original ordinary theta element multiplied by the trace Euler factor with constant $a_q(E)-2\ne0$, up to the indicated starting-level scalar. Since the lower homogeneous degrees vanish, $h_{02}$ is a nonzero scalar times the $T^2$ coefficient of $\vartheta_r\bmod r$. This proves (1).

For $s<r-1$, the degree-$s$ polynomial has nonzero value exactly when $D_u$ is invertible, by the true wild order theorem. The simultaneous local norm lift proves that $D$ is linear and alternating with the native coordinate included, as in [the native-slope proof](../notes/2026-12-12-all-native-slopes-on-one-tame-prime-and-an-integral-trace-identity-over-ordinary-anticyclotomic-layers.md). Enlarge the support by sufficiently many regular deep single primes so the induced linear map to the alternating matrices is onto. In coordinates consisting of matrix entries and complementary kernel variables, [the finite-field Pfaffian rigidity theorem](../notes/2026-12-12-sharp-pfaffian-rigidity-for-functions-supported-on-the-singular-alternating-locus.md) identifies the polynomial as a nonzero scalar times the determinant. Normalize the traces at each added tame coordinate by the inverse augmentation unit. The lower terms vanish, so the degree-$s$ polynomial restricts compatibly under deleting any of the added coordinates. Evaluating at a single nonsingular direction common to any two enlargements fixes the same scalar, or one can use their common further enlargement. This proves (2) and its assertions in degree two, since the determinant of a two-dimensional alternating form is the square of its one entry.

The coefficient in (1) also determines whether the entire native residual tower has dimension four over $\mathbf F_r$, by [the native residual equality](../notes/2026-12-12-one-pure-wild-sample-determines-the-entire-native-residual-tower-below-the-cyclotomic-threshold.md). Finiteness of the original primary group follows at each $r$ where (1) holds. Nonvanishing of the mixed difference at infinitely many different $r$ remains open.