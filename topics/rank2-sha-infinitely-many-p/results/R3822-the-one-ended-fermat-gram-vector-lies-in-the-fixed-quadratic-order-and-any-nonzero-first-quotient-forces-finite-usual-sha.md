# R3822 — The one-ended Fermat Gram vector lies in the fixed quadratic order, and any nonzero first quotient forces finite usual Sha

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-one-ended-fermat-gram-vector-lies-in-the-fixed-quadratic-order-and-any-nonzero-first-quotient-forces-finite-usual-sha.md)。以下保留全部证明正文。

# The one-ended Fermat Gram vector lies in the fixed quadratic order, and any nonzero first quotient forces finite usual Sha

*Intermediate result. This gives an integral sufficient test for the entire usual primary at a sufficiently large clean inert prime.*

Fix $q=19$ or $37$ with its original rank-two Fermat curve $F_q$, and a sufficiently large clean inert study prime $p$ for this label. Keep the actual old test $H^\#$, marked crystalline lattice $M$, opposite lattice $\overline M$, and one-ended vector $r$ of the [integral Frobenius norm](../notes/2026-12-14-the-actual-divided-fermat-rankin-numerator-is-an-integral-frobenius-norm-in-the-complete-steinberg-order.md). Write $O=\mathbf Z_{p^2}$, $\sigma$ for its nontrivial automorphism, $A_O=O[x]/(x^2-d)$, $k=v_p(d)\ge1$, and $\mathbb T_O=A_O[U]/(U^2+p)$. All identifications below use the actual good-Hecke primary projector $e$ of the original Artin system. They take place on the integral lattices before evaluation at a newform. Let $S_O$ be the Fourier lattice. The local ring $\mathbb T_O$ has maximal ideal $(p,x,U)$.

There is a generator of the free $\mathbb T_O$-module $M$ for which the adjoint coordinate of the **actual CM endpoint** is
$$
                         z=a_0+a_1x\ \in A_O,\qquad a_0\in pO.          \tag{1}
$$
Thus both $U$ coefficients of the original four-term expression vanish in this basis. One has $r\in UM$ if and only if $r\in pM$. More generally its greatest $U$-divisibility exponent, if finite, is $2\min(v_p(a_0),v_p(a_1))$. In a generator $L$ of the full Fourier module,
$$
       eH^\#=U(a_0+a_1x)(\sigma a_0+\sigma a_1 x)L .                   \tag{2}
$$
In particular the **following sufficient test does not require any hypothesis on the discriminant**:
$$
     eH^\#\notin p^2US_O
       \quad\Longrightarrow\quad
       v_p(\mathcal R_{q,p}(\rho^{-1}))=2
       \quad\Longrightarrow\quad
       |\Sha(F_q/\mathbf Q)[p^\infty]|<\infty .                        \tag{3}
$$
Here $\mathcal R_{q,p}$ and $\rho^{-1}$ are the original marked Rubin quotient and inverse horizontal character. The first condition allows the image of $eH^\#/(pU)$ to be a nonzero nilpotent multiple of $L$ modulo $p$. When $k=1$, valuation two in (3) is in fact equivalent to this quotient generating $S_O$ over $\mathbb T_O$. Both square classes of $-d/p\bmod p$ are allowed.

## The local trace mask and the determinant involution

Put $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, $\epsilon=\epsilon_K$. On the full old quaternion marking let $\mathscr C$ multiply values at the class $y$ by $\epsilon({\rm nrd}\,y)$. This is the finite idelic character with the real sign component understood. Norms of rational nonzero Hamilton quaternions are positive rationals, on which the finite product is trivial. A fine old frame with determinant fixed modulo $3$ allows this component character before passing to old summands. At $p$ the quadratic character is unramified, so the operation is defined on the marked supersingular crystal and is $O$-linear. It acts only on indices. It is its own adjoint for the old mass-cup pairing. On bare isogeny operators of good degree $\ell$ it intertwines $T_\ell$ and $\epsilon(\ell)T_\ell$, and on the $p$ correspondence it anticommutes with $U$, since $\epsilon(p)=-1$. The [supersingular two-transfer theorem](../notes/2026-12-14-the-fixed-cuspidal-weight-one-artin-vector-lies-in-the-reductions-of-the-two-actual-cm-transfers-with-a-nonzero-ordinary-quotient.md) uses this determinant character followed by a Fricke map on a tame-minimal line. Here the old compact projector is a *different*, explicitly specified one.

In fact multiplication of the actual local projector at $3$ by $\epsilon_3(\det)$ fixes it exactly. In the chosen term $i=0$ of the $27$-to-$3$ trace, the irreducible finite representation is $\tau_3=\operatorname{Ind}_{B(\mathbf F_3)}^{\mathrm{GL}_2(\mathbf F_3)}(1,\epsilon_3)$, and the mask is a normalized Hermitian projector on the function supported on unit rays of $\mathfrak o_K/3\mathfrak o_K$, having the prescribed primitive character $s_3$ there. This is the first summand in equation (3) of the norm calculation; the other neighboring lattice gives the same complete series by rational $\delta$-conjugation. Use the transpose character for the source endpoint if required by the convention.

The finite ramified torus $(\mathfrak o_K/3\mathfrak o_K)^\times$ has six elements. Modulo the scalar subgroup $\mathbf F_3^\times$ its group of order three fixes the nilpotent line and acts simply transitively on the other three projective rays. On the four-dimensional scalar-equivariant model the latter three give a regular order-three module up to the central character. The fixed ray has trivial order-three character: on its vector in $\delta\mathfrak o_K/3\mathfrak o_K$ the factor $1+b\delta$ acts trivially. Since $s_3$ is primitive of conductor $\delta^2$ it is nontrivial on the order-three subgroup. Its weight therefore occurs just once in $\tau_3$. The same holds for its inverse. Twisting $\tau_3$ by $\epsilon_3(\det)$ exchanges the two distinct inducing characters, hence fixes its isomorphism class; on the ramified torus this determinant sign is one since the determinant is a norm. Consequently the twisted projector in the finite group algebra remains in the same simple block, with image the same one-dimensional torus weight and still Hermitian. Equality of these orthogonal projectors gives equality as group algebra elements, including zero on all other irreducible representations. This calculation in characteristic zero is integral at $p>3$ since all finite group denominators are fixed units there. In particular the mask itself is supported on determinants of sign $+1$.

At $q$ the global quadratic character splits and is identically one; at all other old unramified places it is trivial on the maximal compact. Thus $\mathscr C$ preserves the exact marked projector and its transpose on both $M$ and $\overline M$. It preserves $e$ since the residual Artin representation is its own quadratic twist, as is its cyclotomic twist. On $\mathbb T_O$ its action is precisely the primitive twist $\iota$, fixing $A_O$ and negating $U$. Indeed they agree on all good operators, which generate the generic algebra by strong multiplicity one. They preserve the lattices, hence agree on the integral order. Choose the CM identity frame in the stated endomorphism sum. Its norm component has sign $+$, so $\mathscr C r=r$, also after the genuine old and primary projectors. A common change of base component changes the two signs below together.

## Fixing the sign of a generator on the actual old component

The operation on $M/UM$ is scalar $+1$ or $-1$. This module is free rank one over $A_O/pA_O$, so $\mathscr C$ is linear there since $\iota$ acts trivially on that algebra. A unit of square one in the local dual-number ring of odd residue characteristic is $+1$ or $-1$. There is a perfect pairing
$$
             M/UM\ \times\ U\overline M/p\overline M\longrightarrow O/p
$$
from the mass-cup pairing. Indeed the two $U$-images are Hodge and have rank half modulo $p$; alternatively $\langle Uv,Uw\rangle=p\langle v,w\rangle$. Both sides consequently have the same determinant sign. In contrast the Hodge space $UM/pM$ on the source has the opposite sign to $M/UM$, since $U$ anticommutes with $\mathscr C$.

To determine it one must use a nonzero evaluation in the required determinant component. Use the [positive-color reference on the very same input](../notes/2026-12-14-the-first-coordinate-of-the-crystalline-fermat-gram-vector-detects-the-inverse-rubin-value-by-a-divided-cm-period.md): $P_+(v_1)$ is a unit at the selected place. Its reduction evaluates the opposite Hodge block at the same CM base and the same $i=0$ old $3$ test. This comparison uses the fixed rank-zero factors $L(d)$ and $L(d\nu^2)$; the negative color $P_-$ may vanish. The two colors change the open torus weight at $q$, and the Hodge spaces there are identified by a fixed compact matrix unit between the two rank-one lines in the same finite cubic principal series. It intertwines $\mathscr C$ because $\epsilon_q$ is trivial on the entire local group. The toric norm-class representatives in the reference have sign $+$: the variable lies in the quadratic torus, whose norms have trivial quadratic character; the unit and open-orbit integrations at $q$ have the same sign, and the retained old $3$ projector is supported in sign $+$. The remaining tame and $p$ unit markings do not change it. Thus the nonzero reference detects sign $+$ on the opposite Hodge space. This proves $\mathscr C=+1$ on $M/UM$ for the actual negative-color source as well. The argument determines the sign without supposing the sought negative-color value is itself nonzero.

Choose any generator $v$ of $M$. The average $v_+=(v+\mathscr C v)/2$ is again a generator by its nonzero maximal residue. In this basis $\mathscr C(tv_+)=\iota(t)v_+$. The identity $\mathscr Cr=r$ places its standard coordinate in $A_O$, precisely the fixed subring. The adjoint coordinate is its $\iota$ and therefore is the same element. The norm theorem gives $a_0\in pO$ and (2). Two generators chosen with this positive sign differ by an $A_O$-unit. Thus the conclusions on $p$-content are intrinsic. In this basis $U^{2j}M\cap A_Ov_+=p^j A_Ov_+$ and $U^{2j+1}M\cap A_Ov_+=p^{j+1}A_Ov_+$, proving the assertion about exact $U$-depth.

## The first full quotient and a bound at every depth

The divided-period theorem cited above proves on $M/UM$ that $r\notin UM$ precisely when $v_p(\mathcal R_{q,p}(\rho^{-1}))=2$. The rank-two usual-group implication is its even-order Rubin argument. If that valuation is different from two, (1) gives $r\in pM$ and (2) gives $eH^\#\in p^2US_O$, proving (3). In particular infinite usual primary forces this full integral containment. Dividing (2) by $pU$ and reducing at the maximal ideal yields
$$
              \frac{eH^\#}{pU L}\ \bmod (p,x,U)
                  = (d/p)\,a_1\sigma(a_1)\pmod p.                     \tag{4}
$$
This is a statement about the original rank-one module with its chosen generator. For $k=1$ the right side is nonzero precisely when $a_1$ is a unit, equivalently when $r\notin UM$. No auxiliary nonsquare requirement appears. For arbitrary $k$ the $x$ coefficient of this same quotient modulo $p$ is $\operatorname{Tr}_{O/\mathbf Z_p}((a_0/p)\sigma(a_1))$. For $k>1$ it can supply a nonzero test in (3) even though (4) vanishes.

Here is a further restriction involving the integral different. Write $\operatorname{ord}_p$ for content in the indicated module. If $r\ne0$, $t=\operatorname{ord}_p(r;M)$, and the generic algebra $A_{\mathbf Q_p}$ is split or ramified quadratic, then
$$
  2t\le \operatorname{ord}_p(eH^\#;US_O)\le 2t+k .                     \tag{5}
$$
For the proof divide $a_0,a_1$ by $p^t$ to make them primitive. If the resulting constant is a unit its norm is a unit modulo $(p,x)$ and the residual content is zero. Otherwise the resulting $x$ coefficient is a unit. Set $\beta=a_0/a_1\in pO$ using the primitive coefficients. After a scalar unit the exact norm is
$$
       d+N_{O/\mathbf Z_p}\beta+x\,\operatorname{Tr}_{O/\mathbf Z_p}\beta .
$$
When $k$ is odd the norm term has even valuation or is zero, so the constant cannot have valuation greater than $k$. When $k$ is even and $A_{\mathbf Q_p}$ is split, $d/p^k$ is a nonzero square modulo $p$. If both displayed coefficients had valuation above $k$, one would have $v_p(\beta)=k/2$ and $\beta/p^{k/2}$ nonzero trace zero modulo $p$, with minus its norm equal to $d/p^k$ modulo $p$. For a nonzero trace-zero element $b\in\mathbf F_{p^2}$, $-N(b)=b^2$ is a nonsquare in $\mathbf F_p$, since $b^{p-1}=-1$. This contradiction proves (5). The unramified quadratic case with nonmaximal $A$ can have cancellation between the two geometric components, and (5) makes no assertion in that case.

Thus a single nonzero coefficient of the first full Fourier quotient gives a sufficient usual finiteness test on the clean inert branch. The proof supplies a restriction on this coefficient, but does not establish such nonvanishing at infinitely many distinct $p$.
