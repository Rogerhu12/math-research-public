# R3265 — A two-step Galois extension and the exact change of the last Selmer lifting obstruction under genuine Steinberg raising

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-two-step-galois-extension-and-the-exact-change-of-the-last-selmer-lifting-obstruction-under-genuine-steinberg-raising.md)。以下保留全部证明正文。

# A two-step Galois extension and the exact change of the last Selmer lifting obstruction under genuine Steinberg raising

Put $E:y^2=x^3+225$ and take any sufficiently large split study prime $p$. Write $V=E[p]$, $A=\operatorname{ad}^0 V$ and $W=A^*(1)=\operatorname{Sym}^2 V$, with the convention
$$
                (x\odot y)(D)=\langle Dx,y\rangle,\qquad D\in A ,
$$
using the Weil pairing additively. This is symmetric since $D$ has trace zero. Let $S$ consist of $p,\infty$ and the old bad places. Use the [minimal adjoint problem](../notes/2026-12-13-arbitrarily-deep-strong-double-level-raising-with-rational-p-adic-coefficients-exact-tame-depths-and-the-entire-original-truncated-usual-sha.md), with local tangent spaces $\mathcal L_v$; its global Selmer and dual Selmer groups vanish.

For a lattice $T$ of determinant cyclotomic let $G(T)$ be its ordinary **usual** discrete Selmer group over $\mathbf Q$, with finite local conditions propagated from $T\otimes\mathbf Q_p/\mathbf Z_p$. Put
$$
        S_a(T)=G(T)[p^a],\qquad U_a(T)=p^{a-1}S_a(T)\subset S_1(T).
$$
We use $T_0=T_p E$ and actual weight-two lattices $T_1$ over $\mathbf Z_p$ as in the [positive Steinberg construction](../notes/2026-12-13-the-minimum-absolute-central-value-valuation-of-genuine-steinberg-lifts-is-the-entire-original-truncated-selmer-length.md). In particular the reduction modulo $p^a$ is identified, with compatible determinant pairings. At new primes $v\in Q$ we require $v\not\equiv1\bmod p$ and positive sign. Global invariants in the discrete modules vanish by irreducibility, so the indicated Selmer groups on torsion modules coincide with $S_a(T)$. We prove a formula with the following features.

* There is a bilinear form $b_{T,a}:U_a(T)^2\to\mathbf F_p$ whose left radical contains $U_{a+1}(T)$. In particular nonsingularity at $a$ implies $G(T)=S_a(T)$.
* Fix independent $x_1,\ldots,x_e$ in $U_a(T_0)$, represented by cocycles on $G_{\mathbf Q,S}$ as below. There are cochains $h_{ij}$ with values in $W$, depending only on these residual cocycles and the old problem. If the $x_i$ admit common lifts in $S_a(T_0)\cap S_a(T_1)$ under the given identification and their actual cocycles vanish on decomposition groups at the new places, then
$$
 b_{T_1,a}(x_i,x_j)-b_{T_0,a}(x_i,x_j)
                 =-\sum_{v\in Q}\operatorname{inv}_v(t\cup h_{ij}).
                                                                         \tag{1}
$$
Here $\rho_1=(1+p^a t)\rho_0\bmod p^{a+1}$, and $t$ is the genuine adjoint difference cocycle. In (1) $h_{ij}$ at each new prime is an unramified cocycle. The local term pairs the ramification of $t$ with $h_{ij}(F_v)$.
* On a prescribed residual Frobenius fiber with the individual $x_i(F_v)=0$, all the $h_{ij}(F_v)$ for $i<j$ can be set independently in $W$ by commutators over $\mathbf Q(E[p])$. This adjustment preserves every abelian prescription over that field. The diagonal readings vanish and the opposite readings are negatives.

## The last lifting obstruction without a short-factor assumption

Use continuous inhomogeneous cochains with $d w(g)=g w-w$ in degree zero. Enlarge $S$ by the new primes when needed. Take a class $X_a\in S_a(T)$ and an arbitrary cochain lift $X$ of its representing cocycle to $T/p^{a+1}$. Write $dX=p^a B$. For each local group take a finite cocycle lift $X+p^a l_v$, so $dl_v=-B|_v$. Such local lifts always exist here. At $p$ the connected line $L$ has residual character $\omega_{\rm cyc}u^{-1}$ with $u$ unramified and $u\ne1$: rational three-torsion and the Hasse bound exclude $a_p(E)\equiv1\bmod p$ for large split $p$. The étale quotient has no invariants and $H^2(L)=0$ by local duality. The ordinary finite condition at each depth is the image of the connected line. Indeed over $\mathbf Q_p$ on coefficients its $H^1$ is the crystalline finite line (the weight-one character has nontrivial unramified twist, hence finite dimension one and total dimension one). The quotient has zero finite part, and propagation to torsion gives precisely the connected image by vanishing of the quotient invariants and of $H^2(L)$. This also applies to a nonsplit ordinary lift. At $v\ne p$ the discrete finite part is zero, and its inverse image on the finite module is the Kummer image of local discrete invariants modulo $p^a$; reduction from the next level is onto. At infinity $p$ is odd. Lifts of representatives may always be adjusted by coboundaries. We use local orthogonality of the finite conditions under the alternating determinant pairing, equivalently finite local Tate duality with the propagated dual conditions. Here it is also immediate at $p$ from the connected line, and away from $p$ by lifting the two local Kummer classes to integral cocycles: their local cup is torsion in $H^2(\mathbf Q_v,\mathbf Z_p(1))=\mathbf Z_p$ and therefore zero.

For $y\in U_a(T)$ represented by a residual cocycle choose a global two-cochain $M$ satisfying
$$
                 dM=B\cup y .
$$
This uses $H^3(G_{\mathbf Q,S\cup Q},\mu_p)=0$. Define
$$
        b_{T,a}(\overline X_a,y)=
                   \sum_{v\in S\cup Q}\operatorname{inv}_v(M+l_v\cup y),
                \qquad \overline X_a=p^{a-1}X_a .                      \tag{2}
$$
Invariants of order $p$ are read in $\mathbf F_p$. The indicated local two-cochains are closed. Changing $M$ costs zero by reciprocity. Changing $l_v$ adds a residual finite cocycle since propagation is by inverse image from the same discrete module. Its pairing with $y$ vanishes. Changing $X$ by $p^a f$ is absorbed by $M\mapsto M+f\cup y$ and $l_v\mapsto l_v-f$. A global coboundary in $X_a$ can be lifted as a coboundary. For $y\mapsto y+dw$ take $M\mapsto M+B\cup w$; the local difference is $-d(l_v\cup w)$. Extra good unramified places do not change the sum by cohomological dimension one of the unramified quotient.

Here is the verification that **all shorter factors disappear**. If $p^{a-1}X_a=0$, for $a>1$ take $X=pX^\sharp$ with $X^\sharp$ a cochain modulo $p^a$; this choice is possible by the finite coefficient sequence since the residual representative can be made zero. Then $dX^\sharp=p^{a-1}B\bmod p^a$. Take a global Selmer lift $Y_a$ of $y$ to depth $a$. The global two-cochain
$$
                p^{a-1}M-X^\sharp\cup Y_a
$$
is a cocycle with values in $\mu_{p^a}$. Locally it differs from $p^{a-1}(M+l_v\cup y)$ by $-(X^\sharp+p^{a-1}l_v)\cup Y_a$. The first factor here is a finite cocycle because its image under the coefficient inclusion by $p$ is the chosen finite lift, and both conditions are defined by the same discrete module. Local orthogonality and global reciprocity prove zero in (2) by compatibility of invariants with $\mu_p\hookrightarrow\mu_{p^a}$. For $a=1$ there is no shorter factor. This proves well-definition and bilinearity. For $x\in U_{a+1}(T)$ choose its depth-$a$ representative by reduction from an actual global finite lift. One may take $B,l_v,M$ all zero. Thus the asserted radical containment holds, which is all that we need.

## A global center with the prescribed local corrections

Fix the ordinary flag at $p$. Choose global cocycle representatives of $x_i$ taking values locally at $p$ in $L$, possible by the connected description and a global zero-cochain for each class. Choose the basis identifying the two lattices to carry their ordinary lines onto one another modulo $p^{a+1}$ at $p$. This is possible by a change congruent to the identity modulo $p^a$, since the connected flags already match there by the distinct inertia characters. In particular $t|_p$ is upper triangular.

With the symmetric coefficient pairing $\odot$ choose
$$
                  dh_{ij}=x_i\cup_{\odot} x_j                          \tag{3}
$$
over the old group, with these local normalizations up to an element of $H^1_{\mathcal L_v^\perp}(\mathbf Q_v,W)$ and coboundaries:

1. At $p$ use a primitive with values in $L^{\otimes2}$. It exists since its second local cohomology is dual to invariants of $\omega_{\rm cyc}^{-1}u^2$, which vanish.
2. At old bad places write $x_j=dw_j$ locally and use $-x_i\cup_\odot w_j$. Such $w_j$ exist by the old zero local cohomology. The real place is harmless.

To justify the simultaneous choice, the cup in (3) is locally zero in cohomology everywhere. The kernel of localization in $H^2(G_{\mathbf Q,S},W)$ is dual by finite Poitou–Tate to the everywhere locally zero subgroup in $H^1(G_{\mathbf Q,S},A)$, contained in the vanishing minimal adjoint Selmer group. This supplies a global primitive. The cokernel of
$$
    H^1(G_{\mathbf Q,S},W)\longrightarrow
               \bigoplus_{v\in S}H^1(\mathbf Q_v,W)/\mathcal L_v^\perp
$$
embeds in the dual of the same minimal Selmer group by that sequence. Subtracting a global cocycle gives all the required normalizations. We may take
$$
 h_{ii}(g)=-x_i(g)\odot x_i(g)/2,\qquad
 h_{ji}(g)=-h_{ij}(g)-x_i(g)\odot x_j(g).
$$
Indeed the coboundary of the negative pointwise product is the sum of the two ordered cups. At $p$ that product belongs to $L^{\otimes2}$; at bad places the local formulas agree up to coboundaries by expanding $d(w_i\odot w_j)$.

## Comparing the two actual lifts

Use a common mod-$p^a$ global Selmer cocycle lifting $x_i$ on both sides. At $p$ take the lift valued locally in the common connected line, also for the underlying cochain to depth $a+1$. To keep its residual representative fixed, the necessary coboundary at depth $a$ may be chosen zero modulo $p$ in the quotient since the quotient has no residual invariants. Any residual change in the connected line is unnecessary. Cochain lifting with the stated restriction follows by using a section of the coefficient reduction respecting the line.

Use the same cochain $X$ in the two bases. Then
$$
 B_1-B_0=t\cup x_i,\qquad M_1-M_0=-t\cup h_{ij}
$$
is a valid choice, by (3), the cup Leibniz rule and the definition of $\odot$. Put $z_v=l_{1,v}-l_{0,v}$ so $dz_v=-t\cup x_i$. At $p$ both finite corrections can be chosen in $L$ by the local liftability just proved. Thus $z_v\cup x_j$ vanishes there, and $t\cup h_{ij}$ has invariant zero by the local annihilator condition and upper triangularity. At bad old places $z_v\cup dw_j$ equals $-(t\cup x_i)\cup w_j$ modulo a coboundary by the Leibniz rule applied to $z_v\cup w_j$. This cancels the contribution from the chosen $-x_i\cup_\odot w_j$, with any remaining term zero by the same annihilator condition. At new places the hypothesis on representatives gives $z_v\cup x_j=0$ and (3) makes $h_{ij}$ an unramified cocycle. Formula (1) follows. For a prescribed nonzero inertia in the positive root line at $v$, the functional $H\mapsto-\operatorname{inv}_v(t\cup H)$ on unramified $W$ is nonzero by local duality: the annihilator of the unramified subgroup is exactly the unramified subgroup on the other side. The functional ignores unramified changes of $t$.

## Independence of all central readings

Over $F=\mathbf Q(E[p])$ the residual action is trivial. Restriction of the $x_i$ gives the full simultaneous translation group $V^e$. Indeed the split Cartan normalizer has order prime to $p$, $V$ is absolutely irreducible, and inflation–restriction and semisimplicity would otherwise give a nontrivial linear relation. The same argument permits including independent marked Kummer classes with the $x_i$. On $G_F$ equation (3) implies, for the commutator of elements with translation vectors $v,w$, the central value
$$
                 -v_i\odot w_j+w_i\odot v_j .
$$
This follows by writing $h_{ij}(gg')=h_{ij}(g)+h_{ij}(g')-x_i(g)\odot x_j(g')$ on this subgroup. Use vectors supported on the distinct single slots $i,j$; their products span $W$. Thus products of such commutators give arbitrary independent central translations with every first translation zero, fixing every abelian extension of $F$. The finite simultaneous cochain data factor through finite groups by continuity. Multiplying Frobenius representatives by these elements leaves the prescribed linear translations fixed and alters each upper-triangular entry freely. Choosing decomposition embeddings corresponding to the specified representatives is allowed. This proves the claimed independence. The argument does not assert independence from arbitrary nonabelian prescriptions over $F$.
