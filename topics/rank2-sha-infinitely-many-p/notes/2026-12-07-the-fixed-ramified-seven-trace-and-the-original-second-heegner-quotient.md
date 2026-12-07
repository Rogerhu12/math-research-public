# The fixed ramified-seven trace of the 389a1 Heegner family

Keep the integral $Y=Y_\ell\in E(H)$ of [R1225](../results/R1225-the-second-inert-heegner-quotient-and-the-exponent-of-the-whole-primary-group.md), with $H=K[\ell]$, $K=\mathbf Q(\sqrt{-7})$, $G=\langle\sigma\rangle$ of order $n=\ell+1$. Let $h=\sigma^{n/2}$, $H'=H^{\langle h\rangle}$, $\tau=\sigma|_{H'}$, and $Y'=(1+h)Y$. For every sufficiently large inert $\ell$, with the valuation on $H$ giving $v_{\mathfrak l}(\ell)=n$, one has
$$
 v_{\mathfrak l}(t(Y'))=2,\qquad K(Y')=H'.
\tag{1}
$$
Every character of exact order $n/2$ has nonzero Heegner component in $Y'$. For every odd $p$ the order of the second integral augmentation quotient on the genuine $H'/K$ point $Y'$ has exactly the same $p$-adic valuation as the order of $B_\ell$ on $Y$. We first prove the fixed-coordinate calculation responsible for (1).

## A single fixed correspondence and its second derivative

The ramified prime of $K$ above $7$ is $(\sqrt{-7})$. Its intersection with the order of conductor $\ell$ represents the unique order-two ring class. Indeed its square is $(7)$ and under the class-number-one description $G=\mathbf F_{\ell^2}^\times/\mathbf F_\ell^\times$ its class corresponds, up to inversion, to $\sqrt{-7}$. The latter is outside $\mathbf F_\ell$ since $\ell$ is inert. Put both this ideal marking and the original cyclic $389$-marking on the CM elliptic curve of conductor $\ell$. This gives a point $P_\ell$ on the fixed curve $X_0(7\cdot389)$ over $H$. With $\pi_1,\pi_2$ the two $7$-degeneracies to $X_0(389)$, the CM ideal action gives the two original points $x_\ell$, $h x_\ell$, and hence the exact identity
$$
       Y'=\Phi_7(P_\ell),\qquad
       \Phi_7=\varphi\pi_1+\varphi\pi_2 .
\tag{2}
$$
The map is invariant under the $7$-Fricke involution exchanging the two degeneracies.

At conductor one the same ideal is the self-isogeny $\delta=\sqrt{-7}$. At the oriented CM point $\tau_0=(-185+\delta)/778$ its matrix in uniformization is
$$
       g=\begin{pmatrix}-185&-44\\778&185\end{pmatrix}.
$$
Indeed it has determinant $7$, fixes $\tau_0$, and $778\tau_0+185=\delta$. Its lower left entry is divisible by $389$, so it preserves the prescribed $389$-subgroup. It is the self branch of the $7$-Hecke correspondence. The conjugate orientation gives the conjugate marked point, which is related by the real structure. Both are fixed points of $w_7$. At either of them the value under $\Phi_7$ is $O$ because $\varphi(x_1)=O$.

In a complex local logarithm, a lift of $\varphi$ has derivative $C f(z)$ for a nonzero constant $C$, where $f$ is the normalized newform of the specified curve. The fixed branch acts by $z\mapsto gz$, with $g'(\tau_0)=-1$ and $g''(\tau_0)=1556/\delta$. Hence the first derivative of the sum is zero and the second, divided by $4\pi i C$, is
$$
       Df(q)-\frac{778}{2\pi\sqrt7}f(q),\qquad
       D=q\frac{d}{dq},\quad q=e^{2\pi i\tau_0}.
\tag{3}
$$
It is nonzero. The [moving first-jet certificate](2026-12-07-moving-reduction-and-the-first-ramified-heegner-jet-on-389a1.md) proves $\Im f(q)<-63$ and bounds $|q-q_0|<2\cdot10^{-6}$ at the same rational $q_0$. In its exact Python code set $N=1024$ and replace the Horner summand $D\,a[m]$ (here $D=10^8$ in the code) by $D\,m\,a[m]$. The output integers are $(-60143668316,-267612746298)$. For $R=0.98$, the tail is at most $2\sum_{m\ge1025}m^2R^m<0.118$ and the rounding error is still $<10^{-6}$. Changing $q_0$ to $q$ costs at most
$$
       2|q-q_0|\sum_{m\ge1}m^3 R^{m-1}
       =2|q-q_0|\frac{1+4R+R^2}{(1-R)^4}<148.
$$
Thus $\Im Df(q)>-2825$. Since $778/(2\pi\sqrt7)>46$, the imaginary part of (3) is greater than $73$. This proves ramification index exactly two for $\Phi_7$. Equivalently its descended map on the $w_7$-quotient is unramified at this CM point; the involution has derivative $-1$ and its local quotient has parameter of order two.

This calculation spreads out over the ring of integers of a number field away from a fixed finite set of primes, including primes of bad reduction or of nonunit leading coefficient. At inert $\ell$ the level-$\ell$ quasi-canonical point reduces to the Frobenius of the conductor-one point with both markings: the additional $7$-ideal acts compatibly with the conductor-lowering $\ell$-isogeny by ideal multiplication, and its cyclic subgroup specializes uniquely from this prime-to-$\ell$ marking. The map forgetting it is étale on the local disk at all sufficiently large $\ell$ (the automorphisms are only $\{\pm1\}$). The Gross–Yu uniformizer computation in the linked first-jet note therefore applies on this disk as well. In a good local coordinate $u$ vanishing at the canonical lift one has $v_{\mathfrak l}(u(P_\ell))=1$. The first coefficient in $t\circ\Phi_7$ is zero, the second is a unit, and the constant vanishes. This proves the valuation in (1). It forces local degree at least $n/2$ while the field of definition of $Y'$ over $K$ already has degree at most $n/2$, proving (1).

## Exact character order and the original augmentation quotient

The first jet of $Y$ has a primitive inertia eigenvalue $\lambda$ of order $n$. For $Y'$ the valuation two in (1) gives inertia eigenvalue $\lambda^2$ on its first nonzero graded piece. This has exact order $n'=n/2$. For the cyclic action of $\tau$ put $A(X)=(X^{n'}-1)/\Phi_{n'}(X)$, where the denominator denotes the cyclotomic polynomial. Reduction modulo $\ell$ gives $A(\lambda^2)\ne0$, as $\ell\nmid n'$. Formal addition on the leading graded piece gives $v_{\mathfrak l}(t(A(\tau)Y'))=2$ as well.

This formal point is nontorsion. At a good prime $\ell$ only $\ell$-power torsion could belong to the formal group. On the formal group over the unramified base, any nonzero point of order $\ell$ has valuation $1/(\ell^h-1)$ normalized by $v_\ell(\ell)=1$, where $h=1$ or $2$ is the ordinary or supersingular height. Indeed in $[\ell](t)$ the linear coefficient is $\ell$, all coefficients between degrees $2$ and $\ell^h-1$ are multiples of $\ell$ and the coefficient of degree $\ell^h$ is a unit, so the two least valuations must coincide at a nonzero root of positive valuation. Neither denominator divides $\ell+1$ for $\ell\ge5$. Thus there is no such torsion even over $H_{\mathfrak l}$. The rational $G'$-span of $Y'$, for $G'=\operatorname{Gal}(H'/K)$, consequently contains the simple cyclotomic representation $\mathbf Q(\zeta_{n'})$: $A$ vanishes on every other rational simple block. In particular all individual exact-order-$n'$ complex characters occur, giving rank at least $\varphi(n')$ in the actual orbit. The same argument with the known first jet of $Y$ gives all order-$n$ characters of the original orbit.

Finally put $M_H=E(H)/\mathrm{tors}$, $V_H=\ker(N_{H/K}:M_H\to M_H)$ and similarly $M_{H'},V_{H'}$. For odd $p$ take the two integral projectors $(1\pm h)/2$ on $M_H\otimes\mathbf Z_p$. On the minus part $\Delta=\sigma-1$ is invertible, since in characteristic $p$ an eigenvalue $1$ for $\sigma$ would give eigenvalue $1$ for $h=\sigma^{n/2}$. The plus part identifies with $M_{H'}\otimes\mathbf Z_p$ by restriction and half the quadratic trace (identities follow by composing the two actual point maps). There $N_{H/K}=2N_{H'/K}$, $\Delta=\tau-1$, and $Y'=2((1+h)/2)Y$. Thus the $p$-parts of
$$
   Y\bmod\Delta^2V_H,\qquad
   Y'\bmod(\tau-1)^2V_{H'}
$$
have the same order. Formula (1) supplies a primitive local parameter and a whole exact-order character packet in a family preserving that original quotient. A nonzero rational character component does not determine the divisibility of the integral second derivative. In particular, when $n'$ still has a nontrivial prime-to-$p$ factor, its primitive $n'$-packet lies away from the trivial prime-to-$p$ character.
