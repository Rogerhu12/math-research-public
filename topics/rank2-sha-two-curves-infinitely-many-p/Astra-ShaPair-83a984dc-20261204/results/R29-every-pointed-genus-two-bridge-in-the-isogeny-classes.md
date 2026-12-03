# R29 — Every genus-two bridge with a rational point is excluded

**Proved intermediate result.** We allow **arbitrary positive degrees** and all rationally isogenous models of the elliptic targets. Statement: if $C/\mathbf Q$ is a smooth projective geometrically connected curve of genus two and has nonconstant $\mathbf Q$-maps to $E_{137}$ and $E_{219}$, then $C(\mathbf Q)=\varnothing$. The degree-two closed points used in the explicit quadratic transfers are compatible with this assertion.

## Optimal degrees

Suppose $P\in C(\mathbf Q)$ and embed $C$ in $J=\operatorname{Jac}(C)$ with origin $P$. At 73, $E_{137}$ has good reduction whereas $E_{219}$ is the quadratic twist of the good $E_1$ by a ramified quadratic character. At 137 the good and twisted roles are reversed. At either prime $\ell$, on every $p$-adic Tate representation with $p\ne\ell$, inertia acts trivially on the good curve and some inertia element acts as the scalar $-1$ on the other. These scalar actions are unchanged for any $\mathbf Q$-isogenous curves and any stable integral Tate lattices. In particular the two rational isogeny classes are distinct.

The two original maps therefore give a $\mathbf Q$-isogeny of $J$ with a product of the two classes. Choose its elliptic subvariety $F$ in the $137$-class, let $\lambda$ be the canonical principal polarization, and let $G$ be its orthogonal complement, the kernel of $J\xrightarrow{\lambda}J^\vee\to F^\vee$. This kernel is connected by duality for the exact sequence of abelian varieties $0\to F\to J\to J/F\to0$. The complementary $G$ lies in the $219$-class and has orthogonal complement $F$. The polarization restricted to $F$ is multiplication by some $n_F>0$ under its elliptic principal polarization. Its kernel is $F\cap G=F[n_F]$ as a group scheme. Similarly this intersection equals $G[n_G]$, whence $n_G=n_F=n$, and in particular
\[
F[n]\simeq G[n]\quad\hbox{over }\mathbf Q.
\]
The maps from $C$ obtained by its Abel–Jacobi embedding followed by the two quotient maps $J\to F^\vee,G^\vee$ have degree $n$, since the composite of pushforward with pullback on each elliptic Jacobian is $[n]$. Degree one would give an isomorphism of curves of different genera. Equivalently this is the optimal polarized $(n,n)$ splitting of Bruin–Doerksen, *The arithmetic of genus two curves with (4,4)-split Jacobians*, §2, Lemma 2.6 and Proposition 2.8. [Article](https://doi.org/10.4153/CJM-2011-039-3).

If an odd prime $p$ divides $n$, choose $\ell\in\{73,137\}$ different from $p$. The inertia element acting by $1$ on one $p$-torsion and by $-1$ on the other contradicts the displayed isomorphism. If $4\mid n$, the same contradiction holds on $4$-torsion at 73. Thus $n=2$.

## Rational elliptic isogeny classes

Every curve in the rational isogeny class of $E_d$, $d=137,219$, is isomorphic over $\mathbf Q$ to $E_d$ or one of its three quotients by a subgroup of order two. Here is a proof independent of any isogeny database. Twisting $E_1:y^2=x^3-x$ by $d$ changes Galois matrices by scalar signs, so preserves invariant lines. For odd $p\ne5$, at a chosen prime above 5 in $\mathbf Q(i)$ the Frobenius on $E_1[p]$ is the reduction of $-1\pm2i$. Indeed $i$ is defined over the split residue field; the good Frobenius commutes with $i$ and belongs to $\mathbf Q(i)$ (the centralizer of a quadratic field in the elliptic endomorphism algebra is that field), and $\#E_1(\mathbf F_5)=8$ gives trace $-2$ and norm $5$. When $p=5$ take 17, with $\#E_1(\mathbf F_{17})=16$ and Frobenius $1\pm4i$. Consequently any rational invariant $\mathbf F_p$-line must be invariant under $i$. Its $i$-eigenvalue $r$ is nonzero; complex conjugation on that same line and $cic^{-1}=-i$ force $r=-r$, impossible in odd characteristic.

Every finite subgroup kernel of a rational isogeny from $E_d$ is cyclic after quotienting its maximal full torsion subgroup $E_d[m]$, which just gives back $E_d$ by $[m]$. A rational cyclic kernel of order divisible by an odd prime would contain a rational invariant line. Each of the three order-two quotients below has exactly one nonzero rational point of order two. A rational cyclic kernel of order four would project into that unique line after dividing by its order-two subgroup $H$. But the unique line is $E_d[2]/H$, whose inverse image is the noncyclic $E_d[2]$. This rules out cyclic kernels of every order greater than two.

Translating a nonzero two-torsion root to $x=0$ and applying $(a,b)\mapsto(-2a,a^2-4b)$ to $y^2=x^3+ax^2+bx$ gives the models and their splitting fields:

| Origin kernel | Quotient model | Field of all two-torsion |
|---|---|---|
| No quotient | $y^2=x^3-d^2x$ | $\mathbf Q$ |
| $(0,0)$ | $y^2=x^3+4d^2x$ | $\mathbf Q(i)$ |
| $(s,0)$ with $s=d$ or $-d$ | $y^2=x^3-6s x^2+s^2 x$ | $\mathbf Q(\sqrt2)$ |

Two degree-two complementary quotients must come from the same row type by $F[2]\simeq G[2]$.

## Descent of the two double covers

The degree-two maps have deck involutions $\tau$ and $\iota\tau$, where $\iota$ is the genus-two hyperelliptic involution. Indeed $\tau$ acts as $+1$ on the pulled-back factor of one quotient and $-1$ on the other: this follows from $1+\tau=f^*f_*$ on the Jacobian. The hyperelliptic involution acts as $-1$ on all of $J$. Faithfulness of automorphisms on $J$ gives the asserted relation. All involutions are defined over $\mathbf Q$. Their quotient group is the Klein four group acting on $C$. The common quotient has genus zero and is $\mathbf P^1$ over $\mathbf Q$ because of the assumed $P$. Over the algebraic closure, $\iota$ fixes six points, each other nonidentity involution fixes two by Riemann–Hurwitz, and stabilizers are cyclic in characteristic zero. The common base therefore has three branch positions shared by the two elliptic double covers and exactly one further branch position for each cover alone. Each unmatched branch position, and the unique elliptic point over it, is rational by uniqueness and Galois invariance. Choose these latter points as the two elliptic origins; translation is rational under the pointed elliptic models. The involution of each elliptic double cover is then $[-1]$. With the usual Weierstrass coordinates on the displayed models, the unmatched positions are both at infinity in their respective coordinates; the associated rational Möbius map matches the three finite roots, and does not send infinity to infinity. The function field of $C$ is the compositum of these two distinct quadratic function fields over the common rational base; this accounts for the whole descent, including the square classes of both double covers.

For full rational two-torsion the four possibilities and rational-point exclusion are precisely [R24](R24-all-rational-three-branch-gluings-and-specified-quadratic-exchange.md). For the $\mathbf Q(i)$ type, use $u=x/d$ on the first quotient and the same scaling on the second. The finite roots are $0,\pm2i$ in both cases. A rational matching sends $0$ to $0$ and either fixes or exchanges the remaining pair. Its unique Möbius realization is $v=u$ or $v=-u$: each also matches infinity, contradicting the branch count.

For the $\mathbf Q(\sqrt2)$ type put $d_a\in\{137,-137\}$, $d_b\in\{219,-219\}$. With $f(u)=u(u^2-6u+1)$ the two models are $Y^2=d_a f(u)$ and $Z^2=d_b f(v)$. The roots are $0,3+2\sqrt2,3-2\sqrt2$. The identity matches infinity; the unique remaining rational matching fixes $0$ and swaps the conjugates. It is
\[
v=\frac{u}{6u-1},\qquad f(v)=\frac{f(u)}{(6u-1)^3}.
\]
Set $D=d_a d_b$. The compositum consequently has $6u-1=D t^2$, with $t=Y/(d_a Z(6u-1))$, and $u=(1+Dt^2)/6$. This identity also shows the inverse at the generic point, as $Z=Y/(d_a t(6u-1))$. Hence on setting $x=1/t,\ h=36Yx^3$ the smooth model is
\[
h^2=6d_a(x^2+D)(x^4-34Dx^2+D^2).
\]
It agrees exactly, including its coefficient, with the four exchange models of R24 under $D=\pm30003$ and $c=-d_a/137$. Their local obstructions at 2 and 3 prove the claim for the remaining branch type. This contradiction in each of the three types establishes the stated genus-two exclusion.

## The minimum genus is three

The exclusion applies to arbitrary positive map degrees, not only the four previously displayed double-cover models. In combination with the actual genus-three construction of [#53 R9](../../Astra-ShaPair-371d49f5-20261204/results/R9-a-fixed-pure-angular-genus-three-correspondence.md), it identifies the minimum possible genus of a smooth connected curve with a rational point and nonconstant maps to both original curves as three. Here is an explicit check of existence, independently of any Abel–Jacobi assertion in that result.

Put $A=-3136/25$, $B=-144$, $r=137/A$, $s=219/B$. Normalize the compositum
\[
u^2=A^3t(t^2-r^2),\qquad v^2=B^3t(t^2-s^2).
\]
Its two maps are $(t,u,v)\mapsto(At,u)$ and $(t,u,v)\mapsto(Bt,v)$. The branch sets of the two elliptic double covers are $\{0,\infty,r,-r\}$ and $\{0,\infty,s,-s\}$, sharing just $0,\infty$. The three intermediate quadratic covers all have genus one, so the normalization has genus three. The point $(1,77112/125,1980)$ is rational and unramified. A genus-zero curve cannot map nonconstantly to an elliptic curve; a genus-one curve with a rational point mapping to both would make them isogenous, contrary to their inertia actions above. This proves the minimum.

No exclusion of quadratic points is implied: R27 and R28 construct such points on the genus-two models. The minimum-genus assertion also does not annihilate the original mixed cycle or establish any new original usual Sha finiteness.
