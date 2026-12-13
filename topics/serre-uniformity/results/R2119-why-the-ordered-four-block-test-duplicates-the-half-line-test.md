# The four-block duplication is governed by a quadratic residue code

Let $p>73$ be 7 modulo 8. Use the notation of [the half-line theorem](R2119-a-dyadic-obstruction-from-sums-over-half-the-lines.md), [the four-block theorem](R2119-a-second-dyadic-test-from-four-blocks-of-p-lines.md) and [the dyadic theta derivative theorem](R2119-the-dyadic-half-line-test-by-a-weight-one-theta-derivative.md). In particular $\chi$ is a character of the odd class group of $K=\mathbf Q(\sqrt{-p})$ with $\chi(\mathfrak p_2)\ne1$ and $\gamma$ is either ordinary branch. **Theorem (proved).** We show that the two adjacent-block entries in the four-block test are **not independent of the original half-line entry**. The ordering in that test is geometric. Even with that ordering the additional scalar equality is automatic.

Write $U=B_0+B_2$, $W=B_0+B_1$ and $W'=B_1+B_2$, with the odd cuspidal multiplier and centering at $\infty$. For each source there is a choice $W_0$ among $W,W'$ determined by the Weil pairing, the marked torus and the chosen dyadic embedding alone. If $W_1$ is the other choice, then
$$
                  b_\gamma(W_0)=0,\qquad b_\gamma(W_1)=b_\gamma(U).
                                                                  \tag{1}
$$
This requires no vanishing of the strict class group. The choice is the same for every $\chi$ and branch. The corresponding assertion holds on the coherently oriented CM systems. When the fixed CM member and the actual source have the same $p$-vertex, the matching of lines by their leading parameters at $p$ used in the four-block theorem carries $W_0$ to $W_0$, up to complement. In particular the common interchange in that theorem does not furnish an additional obstruction once the original half-line equality holds.

## 1. The code on a symplectic $p$-basis

Fix a primitive $p$-th root of unity in the algebraic closure of $\mathbf Q$, together with its images under the chosen embeddings. Choose the symplectic basis convention given on the complex Tate model by the ordered points $1/p,\tau/p$, and transport its Weil pairing convention to every elliptic curve. A basis with this pairing identifies $p$-lines with $t\in\mathbf F_p$ and $\infty$ by taking $(\tau+t)/p$ and $1/p$ on the Tate model. Denote by $\zeta$ the reduction of $\exp(2\pi i/p)$ in this convention. Changing the pairing convention throughout merely exchanges the two code labels if the corresponding multiplier is nonsquare.

In $k^{\mathbf P^1(\mathbf F_p)}$, $k=\overline{\mathbf F}_2$, put
$$
 v_a(t)=\zeta^{at},\qquad v_a(\infty)=0,\qquad
 Q_+=\langle \mathbf1,v_a\ (a\in \mathbf F_p^{\times2})\rangle,\qquad
 Q_-=\langle \mathbf1,v_a\ (a\in \mathbf F_p^\times\setminus \mathbf F_p^{\times2})\rangle .
$$
Each code is defined over $\mathbf F_2$ since 2 is a square modulo $p$. They are self-dual for the ordinary dot product. Each has dimension $(p+1)/2$ and is isotropic by the finite geometric sum and the nonsquareness of $-1$. Their intersection is the constants and their sum is the augmentation kernel. Both are preserved by $\operatorname{PSL}_2(\mathbf F_p)$. Translation and square dilation are immediate. For inversion $t\mapsto-1/t$, the pairing of a transformed $v_a$ with $v_b$ of the same square class is
$$
                        \sum_{t\ne0}\zeta^{bt-a/t}=0.
$$
Indeed the involution $t\mapsto-a/(bt)$ has no fixed point and preserves the summand. The pairing against constants is zero as well. This proves stability by self-duality. Every nonsquare determinant exchanges the two codes.

For any symplectically based elliptic curve in characteristic two with invariant differential, the function on its $p$-lines given by evaluation of the weight-one CM form $h_\chi$ belongs to $Q_+$. The assertion holds in families, and therefore for both coefficients $h_0$ and $h_1$ on the framed supersingular deformation disk. We give the $q$-expansion check including the constant coordinate. Lift $\chi$ to characteristic zero by odd roots of unity and denote the normalized theta series by $h$. Its weight-one Fricke transform satisfies
$$
        h|_1 S(\tau)=\frac{-i}{\sqrt p}\ h(\tau/p),
        \qquad S=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$
For example Poisson summation on each lattice $\theta_I$ with norm $N(z)/N(I)$ gives this formula. Its Gram determinant is $p$ and its dual is the lattice multiplied by $1/\sqrt{-p}$, by the inverse different and $I\overline I=N(I)\mathcal O_K$. The linear combination with nontrivial class character is cuspidal. The scalar reduces to one at 2 since its square is $-1/p$. In characteristic two the quadratic nebentypus and sign ambiguities disappear.

Thus at the full-level cusp the $\infty$ entry is $h(\tau)$ modulo two and the $t$ entry is $h((\tau+t)/p)$ modulo two. The $p$-divisible Fourier indices give exactly the same contribution $h(\tau)$ in every finite entry, since the ramified prime over $p$ is principal and multiplication by it gives the bijection on ideals of norms $n$ and $pn$. All other norms $n$ are squares modulo $p$ since the quadratic character of $-p$ on such a norm is one, and equals $(n/p)$ by reciprocity. The remaining Fourier vectors are therefore $v_a$ with a square. Applying the $q$-expansion principle on the geometrically connected full-$p$ component with specified Weil pairing proves the claim. Concretely one applies each linear functional annihilating $Q_+$ to the regular weight-one sections pulled back by the differently labelled line maps. The weight-one sections are available integrally on the fine level at 2 since they are regular generically, have integral $q$-expansions, and the fixed-pairing special component is smooth and geometrically irreducible. A vertical pole would be visible at the cusp. Thus the argument applies also to the first-order deformations at supersingular curves.

For a good supersingular lift at two, identify its special curve after unramified extension with $E_*:\ y^2+y=x^3$ and use the framed parameter $a$ as in the dyadic theta derivative theorem. The identification preserves the Weil pairing. With $\Pi$ the Frobenius on $E_*$ the line function
$$
               L\longmapsto b_\gamma(E_a,L)
                 =\gamma^{-1}\big(h_1(\Pi L)+\overline{a/2}\,h_0(\Pi L)\big)
                                                                  \tag{2}
$$
also belongs to $Q_+$ because $\Pi$ has determinant 2, a square modulo $p$. For clarity, the line test over an unramified extension is understood with extended tangent scalars. The original source and the individual CM systems in question can be treated over extensions of two-power degree as in the half-line theorem. Any marking of the special curve used in (2) yields the same code assertion. In particular lifting choices do not alter this assertion.

## 2. Which adjacent union is killed?

Write $R$ for a generator of the cyclic nonsplit rotation group, acting regularly by $j\mapsto j+1$ on $p$-lines numbered modulo $p+1$. Its determinant is nonsquare. Work in $\mathrm{Aug}/\langle1\rangle$, where $\mathrm{Aug}$ is the kernel of summation. The $R^2$-fixed space has dimension two. Indeed a representative satisfies $f(j+2)=f(j)+c$, giving a four-periodic sequence. Such a sequence is automatically augmented since 8 divides $p+1$. After subtracting the constants there are two parameters. A basis is provided by the indicator vectors of $U$ and $W$. The third nonzero binary vector is represented by $W'=U+W$ modulo two.

The two code summands $Q_+/\langle1\rangle$ and $Q_-/\langle1\rangle$ are interchanged by $R$. Thus their $R^2$-fixed parts are lines, both defined over $\mathbf F_2$. The class of $U$ is nonzero and fixed by $R$, so lies in neither line. Consequently exactly one of $W,W'$ belongs to $Q_+$ and the other belongs to $Q_-$, with complements immaterial. Take $W_0$ to be the former. One may test whether the dot products of the indicator of $W$ with all $v_a$ of square frequency vanish. By self-duality and (2) we obtain (1), using the fact that adding the two adjacent unions gives $U$ modulo two.

For a CM system, transport the choice made at a fixed member under $G_K$ as in the four-block theorem. The determinant is square on $G_K$, so the transport always preserves the code label, including when a complement is used. Thus the same choice gives the zero column after summing. For the common two-scalar normalization of the four-block test this means that the ratio of the adjacent entry to the nonzero original entry is 0 or 1, with the same choice across $\chi$. This also holds when the original entry is zero if expressed directly as (1).

## 3. Leading-coordinate matching at $p$ preserves the Weil pairing

We include this detail because a change of nonsquare determinant would interchange $Q_+$ and $Q_-$ and the ordering might then appear to yield an extra condition. Work with two good geometric models at $p$ identified on their special fiber, using the four-block theorem's comparison. They come from fields of ramification index at most six, allowing arbitrary unramified enlargement. Choose integral formal parameters with the same special parameter. Fix $\rho$ with $\rho^{p^2-1}=p$. The common leading-coordinate identification is the $\mathbf F_p$-linear map which sends each $p$-torsion point $R$ to the point with the same reduction of $T(R)/\rho$ on the second curve. The leading roots on both sides form a common scalar multiple of $\mathbf F_{p^2}$, as shown in that theorem. In particular they contain $p^2$ distinct elements.

In either parameter the finite flat $p$-torsion is supported in the formal disk on the special fiber. Weierstrass preparation for $[p]$ gives the free power basis through degree $p^2-1$. Hence the function $e_p-1$ of the finite flat Weil pairing on two copies of $p$-torsion has an integral polynomial representative
$$
                        \sum_{0\le i,j<p^2} c_{ij} X^iY^j .
$$
Its coefficient reductions are common to the two curves. The identified special fiber, its parameter, and its canonical polarization give precisely the same function in $k_p[X,Y]/(X^{p^2},Y^{p^2})$, where $k_p=\overline{\mathbf F}_p$.

On geometric pairs every value of $e_p-1$ has valuation at least $1/(p-1)$, with equality for all nontrivial pairing values. Coefficients with positive valuation can be ignored through this depth, since each has valuation at least $1/6>1/(p-1)$. If the lowest degree of a nonzero reduced homogeneous part were $d<p+1$, evaluation after division by $\rho^d$ and reduction would force this nonzero polynomial to vanish on the full grid of leading roots. This is impossible since its degree in each variable is less than $p^2$. Thus the reduction of
$$
                          (e_p(R,S)-1)/\rho^{p+1}
$$
is exactly the value of the common reduced homogeneous part of degree $p+1$ on the leading coordinates. In particular it agrees for every matched pair. The map on $\mu_p$ given by this reduction is injective, since two distinct roots differ by valuation exactly $1/(p-1)$. The leading-coordinate identification therefore preserves the **full** Weil pairing.

Via the fixed global embeddings this means that the line comparison used in the four-block theorem preserves $Q_+$. It consequently identifies the two zero choices and the two remaining choices, up to complement. Thus (1) together with the single half-line equality implies the ordered four-block comparison. No assertion about independence of those two ordered entries is required.
