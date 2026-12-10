# R1803 — The even horizontal logarithm as a harmonic ternary theta weight and its full affine line of values

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-even-horizontal-logarithm-as-a-harmonic-ternary-theta-weight-and-its-full-affine-line-of-values.md)。以下保留全部证明正文。

# The even horizontal logarithm as a harmonic ternary theta weight and its full affine line of values

Let $N=24300$, $\phi:X_0(N)\to E$ and $p\equiv2\bmod3$ be as in [the mixed wild test](../notes/2026-12-10-the-three-horizontal-coefficients-of-the-ramified-heegner-trace-and-every-mixed-tame-slope.md). We compute the variation in the CM orientation of the individual even horizontal coefficient in [the finite-field extraction](../notes/2026-12-10-finite-field-and-hasse-cartier-extraction-of-the-second-wild-coordinate-with-every-class-weight.md). Write $B$ for the positive integer in the **preceding order** discriminant $-pB$, allowing square factors away from $pN$. Assume $p\nmid B$ and that $2,3,5$ split and do not divide the discriminant. Normalize the wild generator by $\alpha=1+N\Pi$, where $\Pi$ is the CM element of square $-pB$ at the preceding conductor. Thus for discriminant $-pbm^2$ one takes $\Pi=m\sqrt{-pb}$.

Fix a geometric supersingular marked point $x=(A_x,C_N)$ and write $\mathcal R_x=\operatorname{End}(A_x,C_N)$, the Eichler order of endomorphisms preserving the marking. Define a positive ternary lattice by
$$
 \begin{aligned}
       \Lambda_x&=\{v\in\mathbf Z+2\mathcal R_x:
                \operatorname{Trd}(v)=0,\quad
                  v\in\operatorname{rad}(\mathcal R_x\otimes\mathbf Z_p)\},\\
       Q(v)&=\operatorname{Nrd}(v)/p .
 \end{aligned}                                                       \tag{1}
$$
The radical here is the unique maximal ideal of the maximal order in the local division algebra. In particular its elements have reduced norm divisible by $p$. For a horizontal CM neighbor with reduction $x$, its orientation gives a vector $\Pi\in\Lambda_x$ with $Q(\Pi)=B$. Indeed $(1+\Pi)/2$ acts integrally and preserves the marking. The downward and horizontal neighbors have the same reduction with the common CM action on the smaller order.

We prove the following.

* There is a homogeneous harmonic quadratic $P_x$ for $Q$, integral on the lattice at $p$ over a finite unramified coefficient extension, such that for every preceding orientation as above
$$
            \boxed{\quad N^2 B^2(b_2-b_{p+1})=\overline{P_x}(\Pi).\quad} \tag{2}
$$
Here the $b_j$ are the logarithm coefficients of a single downward neighbor in the normalized parameter $T$ of [the second local obstruction](../notes/2026-12-10-the-second-wild-local-obstruction-in-degree-p-plus-two-and-its-trace-formula.md). The difference is independent of the downward line.
* For a point $x$ at which $\phi$ is unramified modulo $p$, the right side on any line $v+\mathbf F_p t$ with $Q(v)\ne0\bmod p$ and $t$ a generator of the radical of the reduced ternary form assumes $p$ distinct values. At most one is zero. Such directions can be realized by actual horizontal CM points, varying the discriminant.
* The sum with weight $\overline{P_x}$ over the shells of (1) is a reduction of a harmonic ternary theta series of weight $7/2$. The even lattice in (1) has determinant $32N^2p$ and level $4Np$. Fixed congruence restrictions can instead be recorded by coset components.

These assertions concern individual orientations and lattice sums. The additive ring class weights in a mixed slope test still need to be retained. No assertion that arbitrary such weights are congruence restrictions on (1) is being made.

## The local quadratic

Work over an unramified ring $W$ with finite residue field $k$ large enough for the marked point and its endomorphisms. Choose an unramified lift $x_*$ and a basis $e_1,e_2$ of the crystalline first cohomology, identified with de Rham cohomology on that lift, with $e_1$ spanning the lifted Hodge line. In this basis the action of any $v\in\Lambda_x$ has matrix
$$
                v^*=\begin{pmatrix}pA&D\\pC&-pA\end{pmatrix},
                       \qquad Q=-p A^2-DC .                          \tag{3}
$$
Indeed it has trace zero and determinant the reduced norm. Modulo $p$ it preserves the Hodge line and has square zero, so it kills that line and the quotient. In particular $A,C,D$ are integral linear forms over $W$. When $Q$ is a unit both $C,D$ are units.

For clarity about the small lifting precision, use the crystalline comparison on the thickening of the special point by $W[\lambda]/(\lambda^3)$ with $\lambda^2=-pB$. Its maximal ideal has compatible nilpotent divided powers, given by $a^j/j!$ before quotienting, since $p\ge7$ and the ramification index is two. With the basis above write the deformed Hodge line as
$$
                              W[\lambda](e_1+z e_2)
$$
modulo $\lambda^3$. This is the usual Grothendieck–Messing description of the Hodge filtration, using the contravariant crystal. Only the functorial evaluation of a lifted endomorphism and the comparison with the horizontal de Rham frame through degree two are needed here. Equivalently one extends the frame at $x_*$ by the Gauss–Manin connection through degree two, dividing only by $1,2$, and uses the resulting Hodge parameter. The first derivative is a unit by Kodaira–Spencer. The comparison agrees with this frame by the connection Taylor isomorphism on the divided-power thickening. The prime-to-$p$ marking lifts uniquely. Thus $z$ is a parameter to this precision at every such lift, with $z=0$ at $x_*$.

For the horizontal point $x_{\rm hor}$ the CM action lifts. Its action on the Hodge line by $\Pi$ is one of the two roots of $-pB$, which we denote by $\lambda$. Equation (3) gives
$$
                        z(x_{\rm hor})=(\lambda-pA)/D\bmod\lambda^3 .
                                                                         \tag{4}
$$
Subtract from $\phi$ the prime-to-$p$ torsion lift of $\phi(x)$ and take the formal logarithm. At this precision its expansion has the form
$$
                        p c_0+h_1 z+h_2 z^2\bmod\lambda^3
$$
for coefficients depending only on the chosen unramified lift and frame. In particular $h_1$ is a unit exactly at the unramified points of the reduced map. The constant is divisible by $p$ since it is computed over $W$ and reduces to zero. The logarithm has integral coefficients in these degrees and the later terms do not contribute, by the height-two estimate in the local test.

Let $\varepsilon$ denote the even part of this logarithm divided by $p$ and reduced in $k$, using $\lambda\mapsto-\lambda$. Substitution gives
$$
       \varepsilon=c_0-h_1 A/D-h_2 B/D^2,\qquad
       B\varepsilon=c_0 Q+h_1 AC-h_2 C^2 \qquad\text{in }k .          \tag{5}
$$
All formulas with residue coefficients use the reductions of the displayed integral quantities. The second equality uses $Q=-DC\bmod p$. Formula (5) is independent of the sign of $\lambda$ and of the orientation sign.

## The uniform normalization of the wild coordinate

We verify the factor in (2), since changing the preceding discriminant can change a uniformizer scale. Let $T$ satisfy $\sigma T=T/(1+T)\bmod T^{p+3}$ and $\tau T=-T$ for a reflection. For the reduction of the self-correspondence of $\alpha=1+N\Pi$, the de Rham matrix modulo $p$ on the special fiber is upper triangular with diagonal $1,1$ and upper right $ND$. In the horizontal frame, the disk map therefore sends
$$
                          z\longmapsto z/(1-ND z)\bmod z^3 .
$$
Indeed pulling back the target Hodge line gives the source line, and the matrix is constant through degree two in horizontal frames by functoriality of the connection. If the inverse reciprocity convention is used the sign changes. At a downward point $y$ the parameter $z$ has order one in the wild field by the node computation in the mixed test. Comparing the quadratic terms of the two rotation laws gives
$$
                          z(y)=-T/(ND)+O(T^2)                        \tag{6}
$$
up to this sign. An integral disk parameter extending the chosen Hodge parameter through degree two may be used.

At a fixed preceding CM source take the sum of this target parameter over **all** $p+1$ neighbors. That sum vanishes modulo $p$ at the source. Here are details. The local source projection at the supersingular node is finite flat of degree $p+1$. This also follows from the regular node model $uv=p$ and the two branch maps of degrees $1,p$ on the special fiber. In characteristic $p$ the trace from the purely inseparable source branch is zero, and on the other branch the target map is Frobenius. One may compute over the fraction field of the smooth source disk and then use integrality, so the branch intersection gives no extra term. Thus the trace series modulo $p$ has order at least $p$ at the residual source. The actual preceding source has ramification index two, so this trace evaluates to zero modulo $p$.

The downward terms in the sum form one orbit under $\sigma$. The trace formula (5) of the second local obstruction, applied to (6), gives first term $T^p/(ND)$ up to the possible sign. The horizontal term has first term $\lambda/D$ by (4). The vanishing just proved implies
$$
                             T^{2p}/p\equiv -N^2 B
                                       \pmod{\mathfrak m_w}.        \tag{7}
$$
This uses the disk parameter and holds also where $h_1=0$. The actual Hecke relation for the logarithms gives the negative horizontal logarithm as the sum of the downward logarithms. Its even component modulo $p\mathfrak m_w$ is $(b_2-b_{p+1})T^{2p}$ by the same local trace formula. Consequently $B\varepsilon=N^2B^2(b_2-b_{p+1})$, proving the normalization.

## Harmonic lift and the integral lattice

In the coordinates (3) the Laplacian for $Q$ is proportional to
$$
                   p^{-1}\partial_A^2+4\partial_D\partial_C .
$$
The functions $AC,C^2$ are already harmonic. The term $Q$ can be replaced modulo $p$ by $Q+3pA^2=2pA^2-DC$, which is harmonic as well. Hence
$$
              P_x=c_0(2pA^2-DC)+h_1 AC-h_2 C^2                      \tag{8}
$$
is the required integral harmonic lift after any lifts of the three residue scalars.

We check the coordinate and lattice assertions. At every prime $\ell\ne p$ the endomorphism order is the standard Eichler order with lower left entry divisible by $N$ in suitable coordinates, by the prime-to-$p$ Tate module description with cyclic marking. Thus at odd $\ell\ne p$ the form on the trace-zero lattice is $-(u^2+Nvw)/p$, and at $2$ it is $-(u^2+4Nvw)/p$ by the condition $\mathbf Z+2\mathcal R_x$. At $p$ the maximal order in the division algebra is $\mathcal O_L+\mathcal O_L j$ with $L/\mathbf Q_p$ unramified quadratic, $j^2=p$ after a unit normalization, and $ja=\bar a j$. The trace-zero radical consists of $p a+b j$ with $\operatorname{Tr}(a)=0$. Its form is $-p a^2-b\bar b$. Thus the determinant of the even Gram matrix has $p$-valuation one. The model in (3) has the same determinant valuation, so the integral linear coordinates $A,C,D$ identify $\Lambda_x\otimes W$ with $W^3$. The displayed local models give determinant $32N^2p$ and level $4Np$ by taking the determinant and the denominator of the even inverse Gram matrix.

For a line over $\mathbf F_p$ in the assertion take $t\ne0$ in the radical of $Q\bmod p$. Then $C(t)=D(t)=0$ and $A(t)\ne0$ after extension to $k$. For $Q(v)\ne0$ one has $C(v)\ne0$ and
$$
          \overline{P_x}(v+i t)=\overline{P_x}(v)
                           + i h_1 A(t)C(v),\qquad i\in\mathbf F_p . \tag{9}
$$
At an unramified point the slope is nonzero. Such points exist for all large $p$ since the fixed map is separable with bounded ramification away from a finite set, while the number of supersingular points grows with $p$.

## Realization and theta series

Each direction of unit norm in $\Lambda_x/p\Lambda_x$ can be realized by global vectors $\Pi$ with $-pB$ split and prime to $2,3,5$. Indeed maintain the direction at $p$ and impose at the other three primes the local congruences of a trace-zero diagonal matrix with entries $1,-1$ to sufficient precision. The local models above and the Chinese remainder theorem give such vectors. Positivity gives $B>0$.

Here is a direct lifting check. The endomorphism $\gamma=(1+\Pi)/2$ is integral and prime to $p$. Its residual deformation disk map has difference from the identity of exact order two, by the same horizontal-frame calculation as for (6), since $D$ is a unit. Lift the prime-to-$p$ kernel and the target marking over the whole deformation disk. By Weierstrass preparation the fixed point equation has characteristic-zero roots specializing to $x$. With the residual identifications fixed, a root supplies a lift of $\gamma$ as an endomorphism. One may work on the deformation functor with fixed special fiber, for which the prime-to-$p$ marking is uniquely lifted. Preservation of the marking follows from preservation on the special fiber and étaleness of the level torsion. The resulting elliptic curve has CM by an order containing $\mathbf Z[\gamma]$, with field $\mathbf Q(\Pi)$ and order maximal at $pN$. The cyclic marking is stable under the full order since the two orders agree at the level primes. The lifted point is itself the horizontal neighbor of the preceding point obtained by the ramified ideal. If the endomorphism order is larger than $\mathbf Z[\gamma]$, the chosen $\Pi$ is a prime-to-$pN$ integer multiple of its discriminant generator. Formula (5) remains valid with this multiple, and (7) uses the wild generator scaled by the same factor. In particular nonzero even part is unaffected. This proves realization for the individual logarithms without imposing a class number condition.

Finally, to use a complex theta series one can approximate the coefficients of (8) within the rational vector space of harmonic quadratics, retaining their residues on the lattice. Indeed take a rational basis of that space and approximate the coordinates sufficiently closely in the finite unramified field by elements of a number field with this completion. This gives an algebraic harmonic lift $P$ with the same integral reduction. For $\mu\in\Lambda_x^\vee/\Lambda_x$ put
$$
         \Theta_\mu(\tau)=
                \sum_{v\in\mu+\Lambda_x} P(v)\exp(2\pi i\tau Q(v)).
$$
With $(\ ,\ )$ the even bilinear form and $d=32N^2p$, Poisson summation gives
$$
 \begin{aligned}
    \Theta_\mu(\tau+1)&=e^{2\pi i Q(\mu)}\Theta_\mu(\tau),\\
    \Theta_\mu(-1/\tau)&=
        \frac{(-i\tau)^{3/2}\tau^2}{\sqrt d}
                       \sum_\nu e^{2\pi i(\mu,\nu)}\Theta_\nu(\tau).
 \end{aligned}
$$
Indeed the Fourier transform of the Gaussian multiplied by $P$ gives the transformed Gaussian times $\tau^{-2}P$ in addition to the ordinary Gaussian factor. The constant contraction in the second derivative vanishes by harmonicity. These identities give the weight $7/2$ vector-valued theta transformation, with zero constant terms because $P$ has positive degree. The zero component has the desired integral shell coefficients. Fixed restrictions modulo $r$ use the corresponding cosets for $r\Lambda_x$. Formula (9) proves nonvanishing before class summation. It does not rule out cancellation in the required weighted CM sums or prove the infinite-prime assertion.