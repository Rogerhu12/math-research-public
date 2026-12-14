# R3734 — Each of the four single-input derivatives with the other Artin form fixed gives half the original inert Fermat regulator

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-each-of-the-four-single-input-derivatives-with-the-other-artin-form-fixed-gives-half-the-original-inert-fermat-regulator.md)。以下保留全部证明正文。

# Each of the four single-input derivatives with the other Artin form fixed gives half the original inert Fermat regulator

Fix $q=19$ or $37$, a sufficiently large inert study prime $p$, and either of the two roots $\alpha$ of the original conductor-$27$ form $f_0$. Use the two primitive Hida branches $g_e,h_e$, $e=+,-$, matched by the inverse nebentype as in the [exchange of the diagonal periods](../notes/2026-12-14-the-primitive-cubic-exchange-at-the-old-prime-identifies-the-two-actual-adjoint-diagonal-periods-on-the-entire-original-oldspace.md). Use their weight-normalized rows and the genuine old tests
$$
 X_e(s)=\nabla^{-s/2}g_e(s)^{[p]},\quad
 Y_e(t)=\nabla^{-t/2}h_e(t)^{[p]},\quad
 D_e(s,t)=M(X_e(s),Y_e(t)).
$$
Here the input weights are $1+s$ and $1+t$, the powers of the connection use the unit parts, and
$$
 M(X,Y)=-XY+3((\mathcal D_9X)Y+X\mathcal D_9Y).
$$
The output test is $\mathcal L(H)=(\Pi_1(U_q+1)H)^{[3q]}$. In the $\alpha$-slope choose the original functional $\lambda_\alpha$ normalized on $f_\alpha^{[3q]}$, using the newvector at three. Put $A_e(s,t)=\lambda_\alpha\mathcal L D_e(s,t)$. Then
$$
 \partial_1 A_+(0,0)=\partial_2 A_+(0,0)
 =\partial_1 A_-(0,0)=\partial_2 A_-(0,0)
 =-\frac{L_C\log_p(\gamma)}{2p} B'_q(0).                              \tag{1}
$$
In particular, one can keep the entire second input equal to the fixed depleted weight-one Artin form $F_{\bar C}^{[p]}$ and vary just one genuine branch through $F_C$, or interchange the roles of the two Artin forms. The derivative of the difference of the two refinements in either single input contributes zero to this original read. The existing exchange at $q$ interchanged the two markings and the two variables *together*. The second operation required for (1) takes place at $3$ and keeps the variables in their original order.

## Reflection of the actual three-mask

Write $\epsilon=\epsilon_K$ for $K=\mathbf Q(\sqrt{-3})$. The identities of primitive systems $g_-=g_+\otimes\epsilon$, $h_-=h_+\otimes\epsilon$ have an explicit effect at three. There $\epsilon$ has conductor one, $\epsilon(-1)=-1$ and $\epsilon(3)=1$ since $3$ is the norm of $\sqrt{-3}$. In unitary normalization at a positive classical $s$, write the local principal series of $g_+(s)$ as
$$
  \operatorname{Ind}(\lambda_s,\epsilon\mu_s),\qquad
  \lambda_s(3)\mu_s(3)=D.
$$
The two letters on the left are unramified characters apart from the displayed $\epsilon$. Below the same letters denote their values at $3$. The unitary central character is the fixed nebentype, so $D$ is constant. The local representation of $h_+(s)$ is the contragredient and the two primitive minus inputs have unramified parameters $\mu_s,\mu_s^{-1}$. Use exponents $s,t$ divisible by $2(p-1)$ in the calculations; this is a dense subset of each small weight disc and removes any Teichmüller-square-root convention in $\lambda_s=3^{-s/2}a_3(g_+(s))$. All the resulting analytic germs use $\langle3\rangle^{-s/2}$.

Use newvectors $u_s,w_t$ of the plus inputs with Whittaker value one at the identity. Put
$$
 B=\begin{pmatrix}1/3&0\\0&1\end{pmatrix},\qquad
 W_3=\begin{pmatrix}0&1\\-3&0\end{pmatrix},\qquad
 W_{27}=\begin{pmatrix}0&1\\-27&0\end{pmatrix}.
$$
Bring the minus inputs back to the plus representations by their determinant twists. They become $c_g(s)W_3u_s$ and $c_h(t)W_3w_t$. To verify this, the original newvector transforms under $K_0(3)$ by its nebentype on the lower-right unit. Conjugating the group by $W_3$ puts that character on the upper-left unit, precisely the effect of a determinant twist by the ramified quadratic character. The resulting new line is one dimensional. Choose $c_g,c_h$ by the Whittaker value at the identity of the transported vector, which equals one. At the same weight their product is
$$
                         c_g(s)c_h(s)=-1.                              \tag{2}
$$
Indeed start with a fixed additive character in both Whittaker models. In the unitary contragredient model the normalized function is $W^\vee(x)=\overline{W(\operatorname{diag}(-1,1)x)}$. The diagonal matrix passes through $W_3$ as $\operatorname{diag}(1,-1)$ and contributes the factor $\epsilon(-1)=-1$ on the newvector. Moreover $|W(W_3)|=1$. For a direct verification, in the Kirillov model with its unitary invariant norm $\int |W(y)|^2d^\times y$, the primitive function at depth $v_3(y)=a\ge0$ has absolute value $3^{-a/2}$ and is zero for $a<0$. The transported twisted newvector has the same norm as the original, and $W_3$ acts unitarily. The inducing characters are unitary: the two distinct tame types preclude a complementary pair in a unitary principal series. These facts give (2). For the primitive newvector formula see [Miyauchi, Theorem 4.1](https://www.jstage.jst.go.jp/article/jmath/66/1/66_17/_article).

Let $L(v,u,w)$ denote a simultaneous-translation-invariant local trilinear coordinate in the three test spaces, keeping every other place fixed, and assume that the target belongs to the conductor-$27$ packet. An unmodified pair of newvectors has trivial diagonal $K_0(3)$-type, whereas the target has zero $K_0(3)$-invariants. Hence $L(v,u_s,w_t)=0$ for every target $v$. The same assertion holds for the pair transported from the minus system. In the local Kirillov coordinate $\mathcal D_9$ is restriction to $v_3(y)\ge2$ on the primitive vector. Consequently
$$
 3\mathcal D_9u_s=\lambda_s^2 B^2u_s,\qquad
 3\mathcal D_9w_t=\lambda_t^{-2} B^2w_t.
$$
The analogous formula for the transported vectors uses $\mu_s,\mu_t^{-1}$: the quadratic character of $3$ is one. This accounts for the two high old terms and the entire low unmodified term of the mask. Write $L_1(v)=L(v,B^2u_s,w_t)$ and $L_2(v)=L(v,u_s,B^2w_t)$. The plus mask reads
$$
                        \lambda_s^2L_1(v)+\lambda_t^{-2}L_2(v).         \tag{3}
$$
For the minus mask, simultaneously move $W_3$ back and then move $B^{-2}$ from one input to $B^2$ on the other and on the target. The identities needed are
$$
 W_3^{-1}B^2W_3=3^{-2}B^{-2},\qquad
 B^2W_3^{-1}=(-1/27)W_{27}.
$$
The target central character is trivial. The central scalar $3^{-2}$ on the first input contributes $D^{-2}$, and the same scalar on the other contributes $D^2$. Thus $\mu_s^2D^{-2}=\lambda_s^{-2}$ and $\mu_t^{-2}D^2=\lambda_t^2$. The transported minus mask at $v$ is exactly
$$
 c_g(s)c_h(t)\bigl(\lambda_t^2 L_1(W_{27}v)+
                           \lambda_s^{-2}L_2(W_{27}v)\bigr).            \tag{4}
$$
This calculation compares the two ordered systems without swapping the varying rows. It applies to the full target multiplicity space. On the $W_{27}=-1$ part the scalar relating (4) to (3) is $-c_g(s)c_h(t)(\lambda_t/\lambda_s)^2$; by (2) it equals one for $s=t$.

## The original test and the two analytically independent variables

Use (3)–(4) on the prime-to-$p$ tower with both rows in fixed weight $(1;0)$. Multiplication is equivariant under simultaneous prime-to-$p$ isogenies, and passage to the noncritical target is equivariant under the same tame correspondences. The normalized unit powers of the connection commute with these transports on the framed tower. One way to check this precisely is to pull the de Rham frames along the prime-to-$p$ isogeny: the Gauss–Manin connection is horizontal for the induced morphism of the two relative cohomologies. The interpolated action agrees by continuity with that of polynomials in the connection on locally analytic functions of the differential index. The tame-degree factor is absorbed by the determinant character in the pair weight $(1+s;-s/2)$; at a dense set of classical inputs it is exactly the unitary normalization above. A Fourier check gives the same factor on a dilation at three, since scaling an index by $3$ changes its unit-part multiplier by $\langle3\rangle^{-s/2}$. This identifies the smooth local row and all its translates, rather than assuming that a scalar Hecke eigenvalue identifies a generalized vector. The global character multiplier $\epsilon(\det)$ occurs on both input legs. Its square is one on every component of the diagonal. At $p$ the determinant character is unramified; the normalized, depleted local Whittaker test is supported on units there and the ordinary roots match with multiplier $\epsilon(p)=-1$. These observations give the same trilinear coordinate after transporting the two systems. The root-of-unity calculation (2) and all the row calculations may first be made at the dense classical weights. The scalars $c_g(s),c_h(t)$ are analytic units locally: the first coefficient of the tame-translated normalized row determines the inverse scalar and is nonzero at zero by the same weight-one newvector calculation. [Graham–Pilloni–Rodrigues Jacinto, §§4–6 and §7.1, prime-to-$p$ action, functional calculus and determinant conventions](https://doi.org/10.1112/S0010437X25102479)

There is a choice of the original functional with primitive target at three. Indeed the original line is $f_\alpha^{[3q]}$; its $3$-depletion already holds on $f_0$, and all remaining tame degeneracies are at $q$. Take a dual coordinate at $q$ nonzero on that depleted vector and normalize it to value one there. For the $p$ coordinate take the dual of the $\alpha$-refinement. Before the mod-three operator all the target coordinates moved by adjunction from the output are combinations of $f_0(q^i p^j z)$, with $j=0,1$ for the two $p$-old vectors and with bounded $i$. The change of the $p$-old vector caused by the adjoint $p$-projector is permitted in this description. In the phase convention on the connected Fourier component, $\Pi_1$ is self-adjoint: it is the idempotent of the finite translation group $z\mapsto z+a/3$, with its unitary action on a common invariant refinement. Equivalently use pullback and normalized trace to that refinement. The Fourier coefficients of $f_0$ are supported on indices $1\bmod3$ by the explicit eta product $f_0=Q\prod_{n\ge1}(1-Q^{3n})^2(1-Q^{9n})^2$. Since $q\equiv1$ and $p\equiv-1\bmod3$, $\Pi_1$ keeps the above old vectors with $j=0$ and kills those with $j=1$. In particular it need not keep a $p$-refined vector itself. The surviving target is still in the $W_{27}=-1$ line at three: the local newvector has this eigenvalue because its weight-two global root number is $+1$ ($L(f_0,1)>0$), and translates at $q$ leave that local vector fixed. The three-depletion is self-adjoint in the same additive-translation description and acts identically on these already depleted rows. This verifies the source of the sign in (4) on the actual chosen target, including the numbering projection. The argument can also be phrased on all determinant components: on translating a component, both the marking of the additive character and the Fourier row are transported together, so the invariant coordinate computed on the connected curve gives the same result.

Consequently, for some analytic unit $d$ on the disc one has
$$
                      A_-(s,t)=\frac{d(s)}{d(t)}A_+(s,t),              \tag{5}
$$
with the explicit choice $d(s)=c_g(s)\lambda_s^{-2}$. Both sides refer to the same ordered variables. The scalar is independent of every $q$-old coordinate as long as the target at three is as just specified. Formula (5) is an identity in characteristic zero.

In the independent cubic calculation at $q$, the target operator before final depletion is
$$
    (U_q-u(s,t))^{-1}(U_q-u(t,s)),\qquad u(s,t)=a(s)/a(t).
$$
Here $a(s)$ is the normalized unramified $q$-root of the first branch. This operator relates the plus pair at $(s,t)$ to the minus pair at $(t,s)$ in the opposite order. Both factors are invertible on the $q$-old $f_0$ space near zero since $q+1-a_q(f_0)\ne0$. The transition is the identity at $(0,0)$. Every original $f_0$-projection at that point is zero, including the coordinates before tame depletion, by the classical central period theorem applied to the tensor with its vanishing rank-two Fermat factor. Thus the derivative of the transition does not contribute. Final $q$-depletion is applied after this argument.

It follows from (5) that $\partial_i A_-(0,0)=\partial_i A_+(0,0)$ for each $i$, and from cubic exchange that $\partial_1 A_+(0,0)=\partial_2 A_-(0,0)$ and conversely. Their sum along the diagonal is $-L_C\log_p(\gamma) B'_q(0)/p$ by the [balanced diagonal limit](../notes/2026-12-14-a-limit-of-two-trace-free-diagonal-abel-jacobi-values-at-balanced-weights-gives-the-original-inert-fermat-regulator.md). This proves (1). In particular at every eligible $p$ the first derivative of a *single normalized genuine Hida row*, paired with a fixed Artin input, is enough to read the original value. The two input derivatives are taken on the half-power-normalized rows; omitting that normalization reintroduces the norm logarithm.

When the other input is fixed, its tensor with $f_0$ has a fixed factorization as $\operatorname{AI}(D C_0)\oplus\operatorname{AI}(D C_0^c)$, where $D$ is the weight-one algebraic Hecke character of the elliptic curve and $C_0$ induces that fixed weight-one Artin input. This is just the tensor identity for two inductions from $K$. An analytic relation on the one-row family implying a nonzero first derivative at infinitely many $p$ would give the original result. The pointwise complex factorization alone does not compare the distinct dominant $p$-adic interpolations.
