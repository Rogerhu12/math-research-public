# R4099 — A fixed weight-two Hecke resolvent generates the complete primitive angular product traces of both rank-two Fermat targets

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-fixed-weight-two-hecke-resolvent-generates-the-complete-primitive-angular-product-traces-of-both-rank-two-fermat-targets.md)。以下保留全部证明正文。

# A fixed weight-two Hecke resolvent generates the complete primitive angular product traces of both rank-two Fermat targets

Use the unprojected [weight-one forms on the single old modular curve](../notes/2026-12-14-the-complete-fermat-central-value-tables-on-one-weight-one-modular-curve-and-their-common-cuspidal-quadratic-relations.md), always deleting the same old Euler factors. Write $f_q,g_q$ for the target and inverse-cubic rows at $q=19,37$, and $f_0$ for the passive row. Put
$$
                       H=f_{19}g_{19}-f_{37}g_{37}.
$$
It is a holomorphic weight-two cusp form: each $f_qg_q-f_0^2$ is cuspidal. At the old CM point $x_0$ both $f_{19},f_{37}$ vanish. Choose a fixed CM elliptic curve with algebraic invariant differential $\eta_0$ and the requisite full old marking over a fixed number field $F$ containing $K=\mathbf Q(\sqrt{-3})$ and the form coefficients. Write $\operatorname{ev}$ for evaluation there with this differential. In particular $\operatorname{ev}H=0$.

Let $p$ split completely in the fixed old ray class field with modulus divisible by the marking level $M$, and choose a generator $\pi$ with $\pi\equiv1\bmod M$ of a prime over $p$. Then $\bar\pi\equiv1\bmod M$ as well when $M$ is taken to be a rational modulus, and $p\equiv1\bmod M$. These conditions retain a positive-density set of rational primes by the theorem on primes splitting completely in a fixed Galois extension. Write $T_p$ for the classical weight-two Hecke operator on the fixed cusp space, with diameter-one cyclic trace equal to $T_p$ after division of the marked differential evaluations by $p$.

For a primitive character $\chi$ of $U_b=(\mathbf Z/p^b)^\times$, let $\ell_\xi(\chi)$ be the single angular Hecke value in the fixed algebraic weight-one normalization of the [outward ring class table](../notes/2026-12-14-the-original-fermat-square-differences-on-every-split-ring-class-packet-have-a-uniform-positive-mean-already-at-the-first-study-layer.md). Precisely, it is $p^{-b}\sum_t\chi(t)a_{\xi,b,t}$ where $a_{\xi,b,t}$ evaluates the form on the quotient elliptic curve with differential pulling back to $\eta_0$. For characters trivial on the CM unit ratios the lattice expression is the imprimitive-at-the-fixed-old-primes central $L$-value twisted by $\chi(\alpha_+/\alpha_-)$, with the common CM period convention. Set it to zero for incompatible characters: this is already the value of the displayed Fourier transform by rotation of the lattice.

Use $q^-$ as a row label for the inverse-cubic character at $q$ and set
$$
  S_b=\sum_{\chi\ {\rm primitive\ on}\ U_b}
    \big(\ell_{19}(\chi)\ell_{19^-}(\chi^{-1})
              -\ell_{37}(\chi)\ell_{37^-}(\chi^{-1})\big).
$$
Both genuine rank-two targets enter. The following identity holds over the fixed old field:
$$
 \boxed{\displaystyle
 \sum_{b\ge1}S_b T^b =
  (1-p^{-1})\frac{(1-T)^3}{1+T}
  \left(1-\left(\frac{\pi}{\bar\pi}+\frac{\bar\pi}{\pi}\right)T+T^2\right)
       \operatorname{ev}\big((1-T_p T+pT^2)^{-1}H\big).}                \tag{1}
$$
There is a positive integer $D$ independent of $p,b$ such that $Dp^2 S_b\in\mathcal O_F$. In every complex embedding
$$
                         |S_b|\ll (b+1)p^{b/2},                          \tag{2}
$$
with a constant independent of the prime and the depth. This estimates a signed sum of products of *individual* central values in a fixed algebraic normalization. The product pairs inverse variable characters, while $19^-,37^-$ refer to the fixed old characters. The full unit group is used before any study-prime tame projection.

## The ordinary Hecke series of the diagonal

Write $a_{b,t}$ for the vector of the four algebraic evaluations, and $a_0$ for the vector at the original marking. Use the symmetric bilinear form $B$ obtained by polarizing $B(v,v)=v_{19}v_{19^-}-v_{37}v_{37^-}$, and put
$$
                     J_b=\sum_{t\in U_b} B(a_{b,t},a_{b,t}),\qquad
                     u_b=p^{-b}J_b,\qquad u_0=0.
$$
The sum for $J_b$ evaluates the single holomorphic cusp form $H$ using the transported differential. In particular no complex conjugate of an algebraic point enters this trace.

On a sphere of distance $j$ normalize every evaluation of a weight-two form by $p^{-j}$. This gives the unitary weight-two slash: homothety by the rational $p$ compensates for two steps of backtracking. Concretely the sum over all index-$p$ isogenies with this factor is the classical $T_p$, with the usual $p$ multiplying the $p$-fold argument in its weight-two Fourier expansion. On the tree of cyclic isogenies the resulting full sphere series for forms at the old point is therefore
$$
             (1-T^2)\operatorname{ev}\big((1-T_pT+pT^2)^{-1}H\big).
$$
The radius-two correction follows from the $p+1$ return paths; further spheres obey the nonbacktracking recurrence with $p$ returns. Because $p\equiv1\bmod M$, the diamond in this formula is trivial.

Apply the exact removal of the two horizontal directions from the preceding ring class calculation. At the two horizontal neighbors the elliptic curves identify with $x_0$ with the same old marking, since $\pi,\bar\pi\equiv1\bmod M$. Their differentials supply the normalized scalars $\pi^2/p=\pi/\bar\pi$ and $\bar\pi^2/p=\bar\pi/\pi$. For example multiplication by $\pi$ identifies the lattice $\pi^{-1}\mathfrak o$ with $\mathfrak o$ and pulls back the original differential to $\pi$ times the transported one. The same two scalars act on the evaluation of every form $T_p^jH$ there. The tree identity consequently gives
$$
    u(T)=\sum_{b\ge0} u_b T^b
      =\left(1-(\pi/\bar\pi+\bar\pi/\pi)T+T^2\right)
           \operatorname{ev}\big((1-T_p T+pT^2)^{-1}H\big).             \tag{3}
$$

## Primitive characters and the adjacent shells

For each row the distributions on $U_b$ are the exact functions
$$
        d_b(t)=p^{-b}\left(a_{b,t}-a_{b-1,\bar t}\right).               \tag{4}
$$
For $b=1$ the parent is $a_0$. In the primitive-pair expression for $a_{b,t}$ the subtraction removes precisely the terms $\alpha=p\beta$. The old scalar is common and equals one on our progression. The remaining sum uses only $\alpha$ a unit in both split factors with ratio $t\bmod p^b$. This proves $\sum_{t\mapsto s}d_b(t)=d_{b-1}(s)$ for $b\ge2$ by the Hecke trick, and gives the prescribed individual values on primitive characters since they annihilate the parent. It also gives total mass zero for each of the target rows, since its central $L$-value with both $p$ factors removed is zero.

It follows that for $b\ge2$
$$
       \sum_{t\mapsto s}a_{b,t}=2p\,a_{b-1,s}-p\,a_{b-2,\bar s}.
$$
Put $C_b=\sum_t B(a_{b,t},a_{b-1,\bar t})$ and $v_b=C_b/p^b$. Then $C_b=2pJ_{b-1}-p C_{b-1}$. At $b=1$ both target entries of $\sum_t a_{1,t}$ vanish by (4) and their zero mass, and both target entries of $a_0$ vanish. Thus $C_1=0$. Taking $v_0=0$ gives
$$
                           v(T)=\frac{2T}{1+T}u(T).
$$
For $z_b=p^b\sum_t B(d_b(t),d_b(t))$, $z_0=0$, expansion of (4) gives $z_b=u_b-2v_b+u_{b-1}$; at $b=1$ the different fiber size multiplies $u_0=0$. Consequently $z(T)=(1-T)^2u(T)/(1+T)$.

Character orthogonality on $U_b$ pairs Fourier transforms at $\chi$ and $\chi^{-1}$, including the polarization of $B$ since the sum is invariant under inversion. Subtract the characters from $U_{b-1}$. Compatibility in (4) gives
$$
                       S_b=(1-p^{-1})(z_b-z_{b-1}).
$$
At $b=1$ the omitted trivial-character product is zero by the target masses, so this formula also holds at the initial layer. Combining these identities proves (1).

## All embeddings and all finite denominators

Hecke operators at primes away from the fixed level preserve the integral Fourier-expansion lattice of the fixed cusp space. Choose a single integer clearing the coefficients of $H$ in this lattice and the values of a fixed lattice basis at the algebraic marked point with $\eta_0$. The coefficients of the resolvent evaluation in (3) then have that same bounded denominator, since its recursion is integral. The scalar $\pi/\bar\pi+\bar\pi/\pi=(\pi^2+\bar\pi^2)/p$ costs at most one more $p$, and $1-p^{-1}$ one more. This proves the integrality claim without a growing finite-place cost in $b$.

For (2) use a simultaneous eigenbasis for the prime-to-level Hecke algebra in the fixed cusp space. In every conjugate eigenpacket the two unnormalized Satake roots at $p$ have modulus $\sqrt p$ by the weight-two Ramanujan theorem. Thus the $j$th resolvent coefficient is bounded by $(j+1)p^{j/2}$ times a fixed constant for the finitely many forms, embeddings and marked evaluations. The horizontal factor has coefficients of absolute value at most two, and the coefficients of $(1-T)^3/(1+T)$ are bounded. Their geometric sum preserves the bound (2).

The variable $T$ in (1) counts the depth of the conductor. In particular the displayed $(1-T)^3$ comes from exact parent removal and primitive character subtraction. It does not measure an order of vanishing of a Katz function in its weight variable. Extracting only the trivial tame part from $S_b$ introduces relative translations by the study-prime Teichmüller group in the two point tables. The diagonal cusp trace above, by itself, does not control those translated terms or the original central orders.
