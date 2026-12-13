# A sublinear uniform bound for all affine fibers of the actual Frobenius obstruction on the fixed genus-two curve

Let $C:y^2=x^6+225$, $A:y^2=x^3+225$, $H=\mathbf Q(\sqrt{-3},\sqrt[3]{225})$ and $J=\operatorname{Jac}(C)$. Embed $C$ in $J$ at the rational point at infinity of the [single-axis original-point test](2026-12-13-one-fixed-genus-two-theta-divisor-detects-an-original-rational-logarithm-over-the-prime-residue-field-on-every-negative-trace-marked-class.md). Let $p$ tend to infinity through primes split completely in $H$. At each chosen mark above $p$ the geometric Frobenius endomorphism of the special fiber in the sense of the $p$-power morphism has an integral lift $\Phi$ coming from the scalar CM endomorphism $[\pi]$. Its differential on both invariant tangent directions is $\pi$, with $v_p(\pi)=1$.

For each $z\in C(\mathbf F_p)$ denote by $T_z\in J[\Phi-1]$ the genuine prime-to-$p$ torsion lift of its image. Then
$$
         \#\{z\in C(\mathbf F_p):T_z\in C\bmod p^2\}=o(p).              \tag{1}
$$
The same bound holds uniformly after adding any **one** first formal digit in the tangent space of $J$ over $\mathbf F_p$ to all the $T_z$. The digit may depend arbitrarily on $p$. With the single-axis count $J_1(P,p)$ of the cited test for any specified original nontorsion rational point $P$ we obtain the dichotomy
$$
 \begin{array}{ll}
    \text{zero normalized point logarithm modulo }p:
                         &J_1(P,p)=o(p),\\
    \text{nonzero normalized point logarithm modulo }p:
                         &J_1(P,p)\ge p-1-2a_p=p+O(\sqrt p).
 \end{array}                                                            \tag{2}
$$
The two cases are distinguished at every sufficiently large such $p$ by the threshold $p/2$, with no trace-sign condition. The estimates are uniform on all compatible additional old Frobenius sets. A bounded number of allowed correction vectors still gives $o(p)$ successful points, even if those vectors can be chosen anew at every $p$.

## The differential equation of the genuine normal section

Let $\omega=dx/y$. Choose invariant differentials $\eta_1,\eta_2$ on $J$ restricting to $\omega,x\omega$ on $C$, respectively; this is the usual identification of regular differentials on a Jacobian and its embedded curve. These give an integral frame outside finitely many places. On the affine curve
$$
                      \lambda=\eta_2-x\eta_1
$$
generates the conormal line. At either infinity it has pole order at most one as a conormal section since $x$ has a simple pole, the two invariant differentials are regular, and the conormal line is a subbundle of the ambient cotangent bundle along $C$. Apply the [normal obstruction](2026-12-13-the-exact-mass-of-every-linear-division-sheet-and-the-frobenius-obstruction-to-a-nonlinear-test-for-the-original-logarithms.md), which is a homomorphism from the Frobenius pullback of the conormal line to $\mathcal O_C$, to the Frobenius pullback of $\lambda$. Divide the resulting rational function by the nonzero residue of $\pi/p$ and call it $u$. Its only possible poles are the two points at infinity, each of order at most $p$. In the function field $k(C)$ with $k=\mathbf F_p$ it satisfies the exact identity
$$
                             du=(x-x^p)\frac{dx}{y}.                    \tag{3}
$$

Here is the computation. In a local integral equation $f$ for $C$ the obstruction at the generator $df$ is $(\Phi^*f-f^p)/p$ restricted modulo $(f,p)$. Its differential along $C$ is the restriction of the divided differential $d\Phi/p$ applied to the Frobenius pullback of $df$: the term $f^{p-1}df$ restricts to zero. Changing the conormal frame multiplies the scalar by a $p$th power, whose differential is zero. In the invariant frame the divided differential sends the Frobenius pullback of each $\eta_i$ to $(\pi/p)\eta_i$ on the special fiber, since the scalar action is exact in characteristic zero. Thus at $\lambda$ it gives $(\pi/p)(\eta_2-x^p\eta_1)|_C$, proving (3).

At an affine rational point $z$, evaluating this local formula at the fixed lift $T_z$ gives $f(T_z)/p$ modulo $p$, up to the local conormal unit and the fixed scaling. Indeed $\Phi T_z=T_z$ and $f(T_z)^p/p$ reduces to zero. Consequently $T_z\in C\bmod p^2$ is equivalent to $u(z)=0$. After a common tangent correction vector the added digit paired with $\lambda$ is of the form $a+bx$ at rational points; the Frobenius pullback of the change of conormal frame has the same value there as its original frame. The fixed unit $\pi/p$ can be absorbed in $a,b$. It is enough to prove
$$
         \sup_{a,b\in\mathbf F_p}
          \#\{(x,y)\in C(\mathbf F_p)_{\mathrm{aff}}:u(x,y)=a+bx\}
                              =o(p).                                    \tag{4}
$$

## Fixed-degree independence from all $p$th-power coefficients

For any fixed positive integers $I,L$, the functions
$$
                    x^i u^j,\qquad 0\le i<I,\quad 0\le j<L,            \tag{5}
$$
are linearly independent over $k(C)^p$ for all sufficiently large primes under consideration. We give a characteristic-zero proof; it does not give an effective dependence of the prime cutoff on $I,L$.

If this fails on an infinite sequence of increasing primes, form the ultraproduct of the corresponding fields $k(C)$ along a nonprincipal ultrafilter on that sequence. Explicitly one takes sequences of field elements modulo equality on a set belonging to the ultrafilter; addition, multiplication, inverses of nonzero classes, and derivation are all componentwise. Endow the characteristic-zero field so obtained with the derivation $D=d/dx$ and let $k_0$ be its field of constants. The sequence of the $x$'s defines an element still denoted $x$ with $D x=1$, so $x$ is transcendental over $k_0$. The sequence of the $x^p$ defines a constant $z_0\in k_0$. Writing $y,u$ for the corresponding elements, we have
$$
          y^2=x^6+225,\qquad D u=(x-z_0)/y.
$$
The curve over $k_0$ is still the fixed smooth geometrically integral genus-two curve. If $u$ were algebraic over $k_0(x,y)$, then the trace of $u$ from that finite separable extension divided by its degree would be a rational function with differential $(x-z_0)dx/y$. Derivation commutes with trace because it extends uniquely to the separable closure. This differential is regular and nonzero on the complete curve: $dx/y,x\,dx/y$ are independent regular forms. In characteristic zero the differential of every nonconstant rational function has a pole at each pole of that function. This is a contradiction.

In the hypothesized sequence of bounded relations in (5), normalize a nonzero coefficient to one, using a subsequence with a fixed index. All other coefficients, being $p$th powers, give elements of $k_0$. They give a nonzero polynomial relation in $x,u$ over $k_0$, contrary to the transcendence just proved. This proves (5). The same argument, or a triangular change with larger fixed $I$, gives the assertion uniformly with $u$ replaced by $u-a-bx$ for arbitrary $a,b\in k$.

## Bounding all rational intersections

Use a fixed integer $k_1\ge16$ and parameters $I=k_1^3$, $J_0=L=k_1$, $D_0=\lfloor k_1^2/8\rfloor$. In formal variables $x,X,U$, take the vector space of polynomials of degrees less than $I,J_0,L$ in the respective variables. After substituting $X=x^p$, $U=u-a-bx$ every nonzero such polynomial gives a nonzero function on $C$ for large enough $p$. Indeed by (5) the coefficients in the $x^iU^j$ basis, which are polynomials of degree less than $J_0$ in $x^p$, would all have to be zero, and $x^p$ is transcendental over $k$.

On the polynomial algebra with $y^2=x^6+225$ impose the derivation
$$
 \delta x=y^2,\quad \delta y=3x^5y,\quad \delta X=0,\quad
                 \delta U=(x-X)y-b y^2 .
$$
It specializes to $y^2d/dx$ by (3). Assign weights $1,1,3,0$ to $x,X,y,U$. Each derivative raises the weighted degree by at most six. Require that for $0\le m<D_0$ the polynomial $(\delta^m\Psi)(x,y,x,0)$ vanish identically on the curve. After reducing powers of $y$ to degree at most one, each such condition uses at most $2(I+J_0+6D_0+1)$ scalar linear equations. The total is strictly less than $I J_0 L$ for the stated parameters. Thus a nonzero $\Psi$ exists for every $a,b$.

Its associated rational function on $C$ has poles only at the two infinities, of order at most $I+(J_0+L)p$ at each. At each affine solution of (4) with $y\ne0$, the first $D_0$ iterated derivatives vanish because $x^p=x$. Since $y^2d/dx$ is nonvanishing there and $p>D_0$, the zero has multiplicity at least $D_0$. The remaining affine points with $y=0$ number at most six. Consequently the supremum in (4) is at most
$$
                 6+\frac{2I+2(J_0+L)p}{D_0}.
$$
First let $p$ tend to infinity and then let the fixed $k_1$ increase. The resulting upper ratio tends to zero, proving (4), (1), and the first line of (2). For the second line, the actual tangent digit of $[\pi-1]P$ spans $\mathbf F_p$ when it is nonzero. The one-axis argument of the cited original-point test then realizes a correction over every transverse rational point, with at most two exceptions. This proves (2).

The upper estimate is unconditional and detects the logarithm of the specified original point by a gap of order $p$. It supplies no independent lower bound on the number of actual corrections on a nonidentity marked set and no upper bound on the strict Selmer kernel. The infinitude of the finite usual primary groups remains open.