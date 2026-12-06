# The fixed mixed curve of the original 137 angular section

Work over $K=\mathbf Q(i)$, in the undoubled [R136 frame](R136-the-original-imaginary-angular-factor-and-the-fixed-isogeny-pencil.md). On $E:y^2=x^3-x$ use $X=1/x^2$, the quotient by $\mu_4$, and $T_0=(0,0),T_\pm=(\pm1,0)$. Write $A=A_{137},\ \delta=11-4i$, and use the two full R136 polynomials
$$
 B(X(z))=U(\delta z)/U(z)^{137},\qquad C=\overline B.
$$
They have degree 34, constant coefficient 1 and leading coefficients $-\delta,-\bar\delta$. Set $f=A/B,\ g=A/C$. Let $D\subset\mathbf P^1_X\times\mathbf P^1_Y$ denote the scheme $f(Y)=g(X)$, using the projective rational maps. Put $Z=(X\times X)^{-1}D\subset E_z\times E_w$, and let $\widetilde Z$ be its normalization.

The curve $D$ is smooth and geometrically integral of genus 1089. The curve $Z$ is geometrically integral. Its normalization has genus 18487. These are the mixed loci of the actual R136 section
$$
 \mathcal I(z,w)=P_{137}(w)U(\bar\delta z)-U(\delta w)P_{137}(z).
$$
The full section divisor additionally contains each of $\{T_0\}\times E$ and $E\times\{T_0\}$ with multiplicity one. Indeed the theta expression equals $U(z)^{137}U(w)^{137}\big(A(X(w))C(X(z))-B(X(w))A(X(z))\big)$. Each coordinate polynomial has polar bound $34\cdot4=136$ there, and the leading coefficient as a polynomial in the other coordinate is nonzero. The doubled frame is obtained by pullback under $[2]\times[2]$.

## A good prime certificate for the branch loci

The map $X:E\to\mathbf P^1$ has index four over 0 and infinity at $O,T_0$, and index two at the two $T_\pm$ over 1. These are its only ramifications. For $h=B,C$ form
$$
 W_h=(A'h-Ah')/\operatorname{lc}(A'h-Ah'),\qquad
 D_h(T)=\operatorname{Res}_X(W_h,A-Th).
$$
At the place $1009,i\mapsto469$ both $h$ are separable and coprime to $A$, and both $W_h,D_h$ have degree 66. Here $A/h$ has degree 34, infinity in the source is unramified by the full Wronskian degree, and every pole in the source is simple. Thus in characteristic zero all branch values occur in these finite resultants. The degree bounds and the leading coefficient computations verify good reduction of the two rational maps and preservation of the resultant degrees. With the indicated monic normalization the exact reductions are

| $h$ | lc $A$ | lc $h$ | $D_h(0)$ | $D_h(4)$ | lc $D_h$ | values of $A/h$ at $0,1,\infty$ |
|---|---:|---:|---:|---:|---:|---|
| $B$ | 977 | 856 | 684 | 461 | 687 | 0, 4, 264 |
| $C$ | 977 | 131 | 700 | 454 | 731 | 0, 4, 485 |

The characteristic-zero values at 0 and 1 are 0 and 4. At infinity they are $32/\delta,32/\bar\delta$. The [exact certificate](../scripts/r148-original-mixed-pencil-curve.mjs) reconstructs every coefficient of $B$ from the published R136 recurrence, computes each full resultant by interpolation at 67 distinct arguments, and checks
$$
 \gcd\left(D_B\prod_{b\in f(\{0,1,\infty\})}(T-b),
            D_C\prod_{b\in g(\{0,1,\infty\})}(T-b)\right)=T(T-4)
$$
in the residue field. Every displayed factor has unit leading coefficient in the valuation ring after monic normalization. A monic common factor in characteristic zero is integral there by Gauss's lemma, and keeps its degree upon reduction. The exact common factors $T,T-4$ already account for the residual gcd. Neither $D_B$ nor $D_C$ vanishes at 0 or 4. Consequently the two rational maps on the projective lines have disjoint branch loci even over $\bar K$, and the two maps $f\circ X,g\circ X$ have precisely 0 and 4 in common as branch values. This argument does not require simple ramification at the remaining branch points.

## Irreducibility, singularities and the angular jet

Take geometric function fields over $\bar K(T)$. The normal closures of $f,g$ have disjoint branch loci. Their intersection is everywhere unramified and is trivial, by Riemann–Hurwitz for $\mathbf P^1$. The rational fibre product is integral. It is smooth since at every pair over a common value at least one map is étale. Adjunction in $\mathbf P^1\times\mathbf P^1$ gives genus $(34-1)^2$.

For $f\circ X,g\circ X$ the intersection of the normal closures is branched at most at 0 and 4. A finite connected characteristic-zero Galois cover of the projective line with at most those two branch points is cyclic, totally ramified at each if nontrivial. This follows from the geometric fundamental group of the twice punctured projective line. The intersection of the first source function field with the opposite normal closure is therefore cyclic as well. Any nontrivial such subcover would force every index above 0 in the first source to exceed one. Yet $A$ has simple roots different from $0,1,\infty$ by $D_B(0)\ne0$ and its degree. Their lifts to $E$ give simple zeros of $f\circ X$. Hence the first source is linearly disjoint from the opposite Galois closure. The generic fibre product is a field. Both maps are finite flat, so the full fibre product is integral.

There is one singularity above 0, at $(O,O)$, with local indices $(4,4)$. It is an ordinary fourfold point. Above 4 there are exactly the four ordinary nodes $(T_s,T_t)$, $s,t\in\{+,-\}$, with indices $(2,2)$. Everywhere else one of the two local indices is one. The arithmetic genus is $1+136^2=18497$ by adjunction on $E^2$, where the canonical bundle is trivial. The five singularities subtract $6+4=10$.

In the invariant additive coordinate at $O$, put $p_4=[z^4]P_{137}=1360,\ p_8=[z^8]P_{137}$. Since $U(z)=1+z^4/12+O(z^8)$ and $\bar\delta^4-\delta^4=36960i$, the jets in the original theta frame are
$$
 \mathcal I(z,az)=p_4(a^4-1)z^4+
   \big[p_8(a^8-1)+3080i\,p_4a^4\big]z^8+O(z^{12}).
$$
Consequently the four branches read $w=\epsilon(z-770i z^5+O(z^9))$, $\epsilon\in\mu_4$. At the nodes use invariant local coordinates and $X(T_s+z)=1-4s z^2+O(z^4)$, where $s=\pm1$. Exact coefficient calculation gives $f'(1)=76-44i,\ g'(1)=76+44i$. Thus the two tangent slopes square to $(s/t)g'(1)/f'(1)$, with $g'(1)/f'(1)=(19+11i)^2/482$. They are defined over $K(\sqrt{482})$, a nontrivial quadratic extension since 241 occurs to odd valuation. Every branch difference at one singular point projects to zero in both elliptic Albanese factors because the two branches have the same image in each coordinate. The proper correspondence also acts by zero on the single ambient Jacobians, as its action factors through the pushforward to $\operatorname{Jac}(\mathbf P^1)=0$.

## Proper invariant cohomology and the original coefficient

For rational étale cohomology the finite quotient of $\widetilde Z$ by the independent $\mu_4^2$ actions is $D$. This follows from the geometric function fields and the normality of $D$. Thus the proper invariant $H^1$ has dimension 2178. On the complement of the two finite branch sets in $\mathbf P^1_{\bar K}$, split the two permutation local systems $f_*\mathbf Q_\ell=\mathbf1\oplus V_f$ and $g_*\mathbf Q_\ell=\mathbf1\oplus V_g$ by their normalized fibre averages. Write $j$ for this open immersion. Then
$$
 H^1(D,\mathbf Q_\ell)\simeq H^1(\mathbf P^1,j_*(V_f\otimes V_g)).
$$
At a branch point one of the two local systems is unramified, hence the invariants of their tensor are the tensor of the two invariant stalks. The finite pushforward from $D$ is therefore $j_*$ of the tensor on the open. The constant contribution has zero $H^1$; so do $j_*V_f,j_*V_g$, as both source projective lines have genus zero.

The actual auxiliary-prime functional of R136 is $[z^{Q-1}]\mathcal I(z,xz)=-8i_0J_Q((\delta_0/h)^4x^4)\pmod{\bar\pi}$, with its full theta frame, $h^2=137$, and the original plus progression. The finite branch contacts above determine the displayed low-order coefficients. No identification of the order-$Q-1$ functional with a Frobenius eigenvalue of proper cohomology is used.


## Verification and scope

Root and global review read the complete proof and separately ran the entire exact certificate. Root also executed it independently in V8 from the registered R136 recurrence. The staged proof and script blobs were `69e3c59d318ff1d858561973ba3b3d09a99817ab` and `9dbf7fdf8f535e303da1b591f5e99f2f215d75ea`; this version standardizes the mathematical delimiters and adds source links. The finite computation proves the branch separation and the exact derivatives used in the geometric argument. It does not identify the high auxiliary angular coefficient with a proper-cohomology eigenvalue or prove any new nonzero compatible scalar.
