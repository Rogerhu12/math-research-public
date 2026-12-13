# R3005 — The complete module of tame-equivariant formal maps over the prime field and the integral ordinary quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-complete-module-of-tame-equivariant-formal-maps-over-the-prime-field-and-the-integral-ordinary-quotient.md)。以下保留全部证明正文。

# The complete module of tame-equivariant formal maps over the prime field and the integral ordinary quotient

Use the same split ray, arithmetic Frobenius generator $\pi$, $\mathcal F=\widehat E_1$, $\gamma=1+p$ and integral maps $f_A,f_C$ of the [connected-tower construction](../notes/2026-12-13-two-integral-formal-maps-on-the-original-connected-division-tower-and-the-exact-local-quotient-for-the-entire-usual-primary.md). Now work entirely on the special fibre, writing $\overline{\mathcal F}$ for the reduced formal group over $\mathbf F_p$. Let
$$
  \mathscr M=\{F\in t\mathbf F_p[[t]]:\ 
               F([\epsilon]t)=[\epsilon]F(t)
                          \text{ for every }\epsilon\in\mu_{p-1}\}.
$$
The operation is output addition in $\overline{\mathcal F}$, with scalars given by the output endomorphisms $[a]$ for $a\in\mathbf Z_p$. These maps need not preserve the formal group law on the input. Give $\mathscr M$ its jet topology and the $\Lambda=\mathbf Z_p[[T]]$ action
$$
                 (1+T)F(t)=[\gamma^{-1}]F([\gamma]t).
$$
There is an exact topological direct sum using the **actual reduced reference**:
$$
                 \mathscr M=\mathbf Z_p\cdot{\rm id}
                          \ \oplus\ \Lambda\cdot\overline f_C ,
       \qquad T{\rm id}=0,\qquad \Lambda\cdot\overline f_C\simeq\Lambda.
                                                                         \tag{1}
$$
The coordinate of the actual reduced target is
$$
                 \overline f_A= (V(T)/T)\overline f_C,\qquad
                  V(T)=U_A(T)/U_C(T)\in T\Lambda.                       \tag{2}
$$
In particular the two reduced maps determine **every integral coefficient** of the original ordinary physical quotient in this coordinate. There is no need to lift either reduced map to recover $V$.

Put $\mathscr D=\mathscr M/(\mathbf Z_p\cdot{\rm id}+\Lambda\cdot\overline f_A)$. This is finite free over $\mathbf Z_p$ of rank $\lambda_p-1$, where $\lambda_p$ is the original unary Weierstrass degree. We have
$$
 \begin{aligned}
    v_p(\det(T\mid\mathscr D)) &= v_p(U_A'(0)),\\
    \operatorname{ord}_{X=0}\det(X-T\mid\mathscr D)
                               &=\operatorname{ord}_{X=0}U_A(X)-1 .
 \end{aligned}                                                         \tag{3}
$$
Use determinant one in rank zero and infinite valuation for zero. Thus the whole usual primary is finite if and only if $T$ is injective on this finite-rank quotient formed in characteristic $p$. It is enough to use the target and the full space in this test.

## A differential on maps modulo output multiplication by p

The action exists continuously because $[p]$ raises positive orders by a factor $p$ and $T$ strictly raises them. The latter follows from the first-order terms of $[\gamma]$ and $[\gamma^{-1}]$ in characteristic $p$. The space is compact, and multiplication by $p$ is injective since height is one. Let $i:\widehat{\mathbf G}_m\to\overline{\mathcal F}$ be the reduction of the ordinary multiplicative marking over $k=\overline{\mathbf F}_p$. For $X=1+Z$ define
$$
           Y_F(Z)=1+i^{-1}(F(i(Z))),\qquad
               B_F(Z)=X\,Y_F'(Z)/Y_F(Z).
$$
This is additive in $F$ and $B_F(0)=F'(0)$. It has kernel precisely $p\mathscr M$. Indeed vanishing means $F$ has zero derivative, so $F=G(t^p)$ over $\mathbf F_p$. In these coordinates $[\pi]t=t^p$ and $[\bar\pi]$ is invertible. As $G(t^p)=G(t)^p$, $F=[p]([\bar\pi^{-1}]G(t))$, and the divided map still commutes with every tame unit by injectivity of $[p]$. The converse follows by differentiation.

View $B_F$ as the Amice transform of a $k$-valued measure $\mu_F$ on $\mathbf Z_p$, using the coefficients in the group basis $X^j$ modulo $Z^{p^m}$ at each level. Commuting with the tame units gives invariance under their multiplication, and $1+T$ on maps pushes $\mu_F$ forward by $\gamma$. The Cartier identity for a logarithmic differential gives for every compact open $D\subset\mathbf Z_p$
$$
                            \mu_F(pD)=\mu_F(D)^p .                      \tag{4}
$$
Indeed (5) of the [finite centralizer calculation](../notes/2026-12-13-the-full-finite-centralizer-of-a-principal-rotation-and-an-exact-characteristic-p-field-test-for-the-original-derivative.md) holds for the logarithmic derivative of any invertible series, with no commutation hypothesis needed for that identity. Taking $p$th powers and reading cylinders gives (4). Since $\mu_F(\mathbf Z_p)=F'(0)\in\mathbf F_p$, the restriction to the units has mass zero. Conversely the total mass and the full restriction to the units determine $\mu_F$ by (4): they determine the masses on every shell and on each successive inner ball.

Let $b_F(T)$ denote the pushforward of that restriction to the principal-unit quotient with generator $\gamma$. Tame invariance loses no information here since $p-1$ is invertible. Thus
$$
                F\bmod p\mathscr M\longmapsto(F'(0),b_F(T))
$$
is injective into $\mathbf F_p\oplus Tk[[T]]$. If $\varphi$ acts on coefficients by $p$th powers then $i^\varphi=i\circ[a]$ for a common $a\in\mathbf Z_p^\times$. Indeed both markings identify the same ordinary group and the automorphisms of the formal multiplicative group over $k$ are the unit powers, as is also seen on the compatible kernels $\mu_{p^m}$ by Cartier duality. Conjugating and differentiating gives $B_F^\varphi(Z)=B_F(X^a-1)$. It follows that
$$
                        b_F^\varphi=[\langle a\rangle] b_F
$$
for the principal-unit point mass indicated. The multiplier is independent of $F$.

## The reference differential supplies the whole augmentation ideal

The formal maps of the connected-tower construction commute with the tame units. This follows in characteristic zero from the tame projection on their logarithms, hence for the maps and their reductions. Their linear terms are zero. For the reference,
$$
                        b_{\overline f_C}(T)=T\,\overline U_C(T).       \tag{5}
$$
Here is the calculation, including the distinction between output multiplication and input substitution. In the integral multiplicative coordinate the logarithmic derivative is the derivative of $\ell(f_C(\iota(Z)))$ by $X\,d/dZ$ divided by $\Omega_p$, with $\ell$ the formal logarithm and $\iota$ the lifted marking. The differential has integral coefficients and reduces to $B_{\overline f_C}$. On the right of the logarithm formula (4) of the connected-tower construction the $k$th summand is $\pi^{-k} w_C([\pi]^k t)$. Its derivative cancels $\pi^{-k}$ and substitutes $[\pi]^k$ in the derivative of $w_C$. The latter derivative in this normalization is the unit measure of (3) there acted on by pushforward by $\gamma$ minus the identity. Its total mass vanishes. For $k\ge1$ the resulting measures are supported on $p^k\mathbf Z_p$; after reduction the terms vanish modulo $Z^{p^k}$, since their total masses are zero. Thus only $k=0$ contributes to unit cylinders, giving (5).

The reference $\overline U_C$ is a unit. For every $F$ the ratio $b_F/b_{\overline f_C}$ is therefore integral and has coefficients fixed by $\varphi$ by the common multiplier, so it belongs to $\mathbf F_p[[T]]$. The identity map has differential $1$, corresponding to the mass at zero, with no unit restriction. We have proved
$$
 \mathscr M/p\mathscr M
     =\mathbf F_p\cdot{\rm id}\ \oplus\ \mathbf F_p[[T]]\cdot\overline f_C
$$
with unique coordinates. Lifting the two coordinates, subtracting, and dividing by $p$ iteratively gives (1): the residual term multiplied by $p^j$ has order at least $p^j$, so the successive approximations converge. Any relation would have both coefficients divisible by $p$ and could be divided by $p$ indefinitely. Compactness gives the asserted topological isomorphism.

Finally $h_A=V(T_*)h_C$ in the [unramified lifting calculation](../notes/2026-12-13-the-exact-transferred-kummer-symbol-on-every-base-element-and-a-single-unramified-division-by-difference-field.md). The logarithms in the connected-tower formula are obtained from $h_A$ and $T_*h_C$ by the same sum commuting with $T_*$. In additive coordinates it acts by scalar geometric series in each degree greater than one. Consequently $f_A=(V(T)/T)f_C$ in the formal-group module before reduction: the output logarithm takes the displayed action of $T$ to $T_*$. The group-ring operations converge on every integral jet in the $p$-adic topology by triangularity with topologically nilpotent diagonal, or by reduction and successive lifting. This proves (2).

We now have $\mathscr D\simeq\Lambda/(V(T)/T)$. The [original unit-content calculation](../notes/2026-12-13-the-true-inverse-weight-cm-point-logarithms-measure-exactly-half-the-anticyclotomic-katz-lambda-invariant.md) and [signed comparison](../notes/2026-12-13-one-fixed-signed-hermite-sequence-approximates-the-genuine-inverse-heegner-point-quotient-at-arbitrarily-many-primes.md) give content zero and degree $\lambda_p-1$ for $V/T$. Its distinguished polynomial is the characteristic polynomial in (3), proving the assertions by preparation and the original derivative criterion. The unanswered question in this description is to rule out a nonzero $T$-kernel for infinitely many different primes.
