# R2694 — One integral Poincaré point reads the entire prime-power tame point pairing and its regulator

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-integral-poincare-point-reads-the-entire-prime-power-tame-point-pairing-and-its-regulator.md)。以下保留全部证明正文。

# One integral Poincaré point reads the entire prime-power tame point pairing and its regulator

Let $E:y^2+y=x^3+x^2-2x$ be the fixed curve of R2. Use its principal polarization to identify its dual with $E$. Write $\mathcal E$ for its Néron model. The invariants of this equation are $b_2=4$, $b_4=-4$, $b_6=1$, $b_8=-3$, hence
$$
              \Delta=-16(-3)-8(-4)^3-27+9(4)(-4)=389.
$$
The curve has good reduction away from $389$ and multiplicative reduction of type $I_1$ there; $c_4=112$ is a unit there. Its Néron model therefore has connected geometric fibers at every prime. The rigidified Poincaré biextension extends to $\mathcal E\times_{\mathbb Z}\mathcal E$; this is Grothendieck's extension to the product with the connected Néron model, as in Milne, Appendix C, or Edixhoven–Lido, Proposition 6.7.1.

Fix rational points $P,Q$. Use the order of the factors in the Poincaré biextension for which the extension $\mathcal G_Q$ of $\mathcal E$ by $\mathbb G_m$ over the second section $Q$ is the dual of the $1$-motive $[\mathbb Z\xrightarrow{Q}E]$ on the generic fiber. The pullback of $\mathcal G_Q$ along $P$ is a $\mathbb G_m$-torsor on $\operatorname{Spec}\mathbb Z$. Choose an integral section $U(P,Q)$ of this torsor. It exists and is unique up to $\{\pm1\}$ because $\operatorname{Pic}(\mathbb Z)=0$. At a good prime $q$ put
$$
      N_q=\#E(\mathbb F_q),\qquad
      u_q(P,Q)=[N_q]_{\mathcal G_Q}\big(U(P,Q)\bmod q\big)
                         \ \in\mathbb F_q^\times/\{\pm1\}.
      \tag{1}
$$
The multiple lands in the rigidified torus because $N_q$ kills the reduction of $P$. This quantity is independent of $p$: the same two rational points, integral section and residue-field torus supply it for every study prime and every level.

Take an odd sufficiently large $p$ with $E(\mathbb Q_p)[p]=0$, and a good $q$ for which $m=p^a\mid q-1$ and $p\nmid N_q$. Fix a primitive $\zeta_m$ and an oriented place over $q$ in $\mathbb Q(\mu_m)$. For $b\in\mathbb F_q^\times$ define $\operatorname{ind}_{q,m}(b)\in\mathbb Z/m$ by
$$
                 b^{(q-1)/m}=\zeta_m^{\operatorname{ind}_{q,m}(b)}
                         \quad\text{in }\mathbb F_q^\times .
$$
This kills $-1$. Let $\chi$ be the additive order-$m$ character given by this index on $\operatorname{Gal}(\mathbb Q(\mu_q)/\mathbb Q)$, with Frobenius at a prime $\ell\ne q$ acting on $\mu_q$ by the $\ell$th power.

**The point pairing.** Let $B_{q,m}$ be the first-order tame Bockstein on the usual $m$-Selmer classes, evaluated on the ordinary Kummer classes of $P,Q$. More explicitly, use the two-step representation
$$
 E[m]\otimes U_\chi,\qquad U_\chi=(\mathbb Z/m)[\epsilon]/\epsilon^2,
                 \qquad h\longmapsto 1+\epsilon\chi(h)
       \tag{2}
$$
with the ordinary, unramified or finite flat local conditions specified below. Use the local-defect sign in R2686 (6), identifying $m^{-1}\mathbb Z/\mathbb Z$ with $\mathbb Z/m$ by multiplication by $m$. Then
$$
                B_{q,m}(P,Q)= N_q^{-1}\operatorname{ind}_{q,m}u_q(P,Q)
                          \quad\text{in }\mathbb Z/m .
       \tag{3}
$$
At $a=1$ this is the restriction of the actual faithful first lifting form of R2678 and R2686. At larger $a$ it is the full integral augmentation Bockstein at precision $p^a$. Indeed the map from $(\mathbb Z/m)[\operatorname{Gal}(L_{a,p}/\mathbb Q)]$ onto $U_\chi$ is the quotient by the square of its augmentation ideal, after choosing the generator sent to $1+\epsilon$. The faithful lattice modulo $(\zeta_{p^a}-1)^2$ alone has characteristic $p$ and does not give (3) at $a>1$. The description uses no finiteness assumption on $\Sha(E/\mathbb Q)$ or $\Sha(E/L_{a,p})$.

For a $\mathbb Z$-basis $P_1,P_2$ of the rational point group, put $u_{ij}=u_q(P_i,P_j)$ and consider the single element
$$
         D_q=u_{11}\otimes u_{22}-u_{12}\otimes u_{21}
          \quad\text{in }
            (\mathbb F_q^\times/\{\pm1\})^{\otimes_{\mathbb Z}2}.
       \tag{4}
$$
For every eligible $p$ and $a$ its image by $\operatorname{ind}_{q,m}^{\otimes2}$ is $N_q^2\det B_{q,m}$. Thus nonsingularity at level $p$ implies that the order of $D_q$ has $p$-valuation **exactly** $v_p(q-1)$. For every sufficiently large nonanomalous $p$ and $a$, among the oriented silent $q\equiv1\bmod p^a$ the point matrix in (3) is uniform on the symmetric two-by-two matrices over $\mathbb Z/p^a$. Over rational primes this gives the corresponding distribution of its Smith invariants. For a density-one set of prime conductors in the counting sense of R2690, the same element $D_q$ has full $p$-power order at $(1+o(1))\log_3 X$ distinct growing primes $p$, in the interval $\log_3 X\le p\le(\log X)^{1/40}$. Here $X$ is the conductor cutoff and $\log_j$ is iterated natural logarithm.

## The cochain furnished by an integral point

Take $V=E[m]$ and use additive notation for $\mu_m$. Our alternating pairing $e(w,v)$ means evaluation at $v$ of the Cartier functional corresponding to $w$ by the principal polarization. Write the Kummer cocycles $x=\delta_m(P)$ and $t=\delta_m(Q)$ using $\delta_m(P)(h)=h(P/m)-P/m$.

Put $A=G_Q[m]$ on the generic fiber. There is an exact sequence $0\to\mu_m\to A\to V\to0$. Its action in split module coordinates is
$$
              h(z,w)=(h z+e(t(h),h w),h w).
       \tag{5}
$$
To verify the extension class and sign, the $m$-torsion of $[\mathbb Z\to E:1\mapsto Q]$ consists of pairs $(v,k)$ in split coordinates with $h(v,k)=(hv+k t(h),k)$, by choosing $Q/m$. Its Cartier dual is $G_Q[m]$ by duality for $1$-motives and the Poincaré biextension. Write the functional $(z,w)$ as $(v,k)\mapsto kz+e(w,v)$. The contragredient action sends its constant coordinate to $hz-e(hw,t(h))=hz+e(t(h),hw)$, proving (5). Any consistent inversion of the Artin or character convention changes the associated first-order character accordingly.

Choose a division of $U(P,Q)$ by $m$ whose image in $E$ is the chosen $P/m$. It exists by surjectivity of multiplication on the geometric torus. Its Kummer cocycle in $A$ is $(k,x)$, where by (5)
$$
                 d k=-e(t\cup x).
$$
Set $f(h)=-k(h)-e(x(h),t(h))$. Expanding the coboundary of the second term using alternation gives
$$
                         d f=e(x\cup t).                            \tag{6}
$$
This one cochain will supply the point entry of the governing matrix. There is no further prime-dependent adjustment of the lift $U$ by a rational scalar.

Here is the precise local interpretation of (2). At $p$ use the image of flat cohomology over $\mathbb Z_p$. Both factors in (2) extend there, the second as an unramified finite locally constant free sheaf of rank two. At good primes away from $p,q$ use unramified cohomology. At $389$ and $q$ the old group $H^1(\mathbb Q_v,V)$ is zero: at $389$ use the Tate curve inertia line with Frobenius eigenvalue $\pm389$ modulo $p$ as in R2686; at $q$ use silence. Vanishing in these places holds at every $m$ by devissage and self-duality. At the real place $p$ is a unit on cohomology in positive degree. Usual Kummer point classes have local lifts $(x,y_v)$ at every place, so $dy_v=-\chi\cup x$. At $p$ this includes the full precision even if there is no splitting. Take an unramified local extension realizing the local image of $\chi$ (or a cyclic unramified extension of degree $m$). The norm on the points of the good abelian scheme is surjective: after unramified base change the trace map is the sum of projections with smooth connected kernel; Lang on the special fiber and Hensel imply surjectivity on local points. Kummer of a local norm preimage gives a finite flat lift over the regular permutation module by Shapiro. The module map sending a deck generator to $1+\chi(g)\epsilon$ and projecting by augmentation gives the required finite flat lift over $U_\chi$. This also works for any residual finite Kummer class, and for trivial $\chi$ one can take the constant summand.

The equation $dy=-\chi\cup x$ has a global solution because the local-global kernel of $H^2(\mathbb Q,V)$ is zero. For the dual $H^1$ kernel, restrict to the $m$-division field, use Chebotarev on the homomorphism there and use the central scalar $-I$ to kill inflation; then apply finite-module Poitou–Tate. The ordinary bottom conditions are self-dual. The usual first obstruction paired with $t$ is the sum of local invariants of $e((y-y_v)\cup t)$. At $p$, the inverse image of the finite flat condition under the bottom map is the ordinary one. To see this, apply local flat duality to the bottom finite and dual finite conditions, or use the flat exact sequence for (2): the local reduction from the middle finite classes onto all residual finite classes is surjective by the norm argument, and the same holds for the dual extension. The local Tate annihilator of the dual finite subgroup then gives the inverse-image condition. At good $\ell\ne p$ the analogous statement holds for unramified classes by cohomological dimension one and the unramified representation. Subtracting the global two-cocycle $e(y\cup t)-\chi\cup f$ changes the invariant sum to
$$
                 \sum_v\operatorname{inv}_v
                       \big(\chi\cup f-e(y_v\cup t)\big).
       \tag{7}
$$
Even solely as a pairing on point classes, (7) is independent of the local finite lifts by isotropy of the bottom finite group and independent of any global primitive by reciprocity. It also describes the connecting homomorphism for the first-order coefficient sequence and the usual Selmer local conditions: lift the global cocycle and its local finite trivializations and take their local differences. Hence it is the point restriction of the integral Bockstein in the convention above.

## Why every old local contribution is zero

The finite-flat check is important at $p$, since vanishing of the first cup in cohomology alone need not specify a compatible local trivialization. For a local lift $Y=(x,y)$ let
$$
          F=A\times_V(V\otimes U_\chi).
$$
There is an exact sequence
$$
       0\longrightarrow\mu_m\longrightarrow A\otimes U_\chi
                          \longrightarrow F\longrightarrow0 .       \tag{8}
$$
The two projections take the constant coefficient in $A$ and the image in $V\otimes U_\chi$. The missing coordinate is the $\epsilon$-copy of $\mu_m$. At $p$ this is an exact sequence of finite flat sheaves: tensor with the locally free unramified $U_\chi$ is a direct-sum operation after étale base change. The extension $\mathcal G_Q[m]$ is finite flat there since the model is an extension of an abelian scheme by a torus.

The actual cocycle $((k,x),(x,y))$ represents a class in $H^1(F)$. At $p$ both projections come from flat classes, the first because $U(P,Q)$ is integral and the second by the norm construction. They project to the same flat class in $H^1(\mathbb Z_p,V)$ since that group injects into $H^1(\mathbb Q_p,V)$ by properness of finite flat torsors. Thus they come from some flat $F$-class, by the exact sequence for the fiber product over $V$. On the generic fiber the class matching the two is unique since $H^0(\mathbb Q_p,V)=0$, by our nonanomalous local assumption. Its obstruction in (8) is zero because $H^2_{\rm fl}(\mathbb Z_p,\mu_m)=0$, by flat Kummer, $\operatorname{Pic}(\mathbb Z_p)=0$ and $\operatorname{Br}(\mathbb Z_p)=0$.

To identify this obstruction with (7), the remaining coordinate of a lift in (8) would have coboundary equal to minus
$$
       O(g,h)= e(t(g),g y(h))+\chi(g)\,gk(h)
                              +\chi(g)e(t(g),g x(h)).
$$
Indeed these are the mixed terms in the action on $A\otimes U_\chi$ from (5) and (2). Expanding the scalar cochain $h\mapsto e(t(h),y(h))$, with $dy=-\chi\cup x$, gives
$$
    \chi\cup f-e(y\cup t)=-O-d\big(h\mapsto e(t(h),y(h))\big).
$$
Thus vanishing of the obstruction in (8) is exactly what is needed at $p$.

At $389$, both $E(\mathbb Q_{389})=\mathcal E(\mathbb Z_{389})$ and $\mathbb Z_{389}^\times$ are $m$-divisible for sufficiently large $p$. For the former use its open pro-$389$ subgroup, connected reduction of type $I_1$, and $p\nmid 389^2-1$. The model extension is surjective on integral points since a torus torsor in a single fiber has a section over this DVR. Hence $\mathcal G_Q(\mathbb Z_{389})$ is also $m$-divisible and the local Kummer class $(k,x)$ is zero. The class of $Y$ is zero by the vanishing of local cohomology in (2). Since $V(\mathbb Q_{389})=0$, the matching $F$-class is zero, so (8) gives zero contribution here also. Away from $p,q,389$ the integral division data are unramified (use that $m$ is a unit on the good models), and (7) is unramified and therefore zero. Nothing is contributed by the real place.

## The single surviving residue-field calculation

At $q$, the reduction of $P$ has a unique $m$-division in $E(\mathbb F_q)$ since $(N_q,p)=1$, and similarly for $Q$. Choose the roots defining the cocycles so that $x,t$ vanish on Frobenius at the chosen place. Equivalently one can conjugate a Frobenius representative as described below. All these data are unramified at $q$. The local lift in (7) can be taken to have $y_q=0$. Now $f(\operatorname{Fr}_q)=-k(\operatorname{Fr}_q)$.

The class of $k(\operatorname{Fr}_q)$ in $\mu_m$ is determined by the Kummer map of $\mathcal G_Q$ over the residue field. Since the $V$-row vanishes, the evaluation is in the toric submodule. Multiplying the class by $N_q$ gives the Kummer class of $[N_q]U(P,Q)_q$ in the torus. Indeed Kummer is functorial and this multiple belongs to the torus already on points. On the residue Galois group the map on toric $H^1$ is injective since $V^{\operatorname{Fr}_q}=0$. The toric unramified Kummer class of $b\in\mathbb F_q^\times$ evaluates on arithmetic Frobenius at $b^{(q-1)/m}$. Therefore
$$
          \log_{\zeta_m} k(\operatorname{Fr}_q)
                     =N_q^{-1}\operatorname{ind}_{q,m}(u_q(P,Q)).
       \tag{9}
$$

Finally use local reciprocity sending a uniformizer to arithmetic Frobenius on the maximal unramified extension. For a local Kummer class $\delta_m(b)$ and additive $\chi$,
$$
         m\,\operatorname{inv}_q(\chi\cup\delta_m(b))
                      =\chi(\operatorname{rec}_q b).
$$
This is the cyclic-algebra invariant convention. A $q$-adic unit $b$ acts under $\operatorname{rec}_q$ on $\mu_q$ by its inverse residue, since global rational principal ideles have trivial Artin symbol and at an unramified prime $\ell$ the uniformizer acts on $\mu_q$ by $\ell$. Thus if $f$ is unramified at $q$,
$$
          m\,\operatorname{inv}_q(\chi\cup f)
                          =-\log_{\zeta_m} f(\operatorname{Fr}_q).
$$
Together with the minus sign in $f(\operatorname{Fr}_q)=-k(\operatorname{Fr}_q)$ and (9), this proves the plus sign in (3). Switching the chosen sign for the first obstruction changes the whole point form by a minus sign. It has no effect on (4).

One can see the symmetry in (3) without choosing any cochain normalizations. Transposition in the rigidified Poincaré biextension identifies the integral generator at $(P,Q)$ with the one at $(Q,P)$ up to sign, since the polarization is symmetric. Starting with one generator in the biextension over $\mathbb F_q$, multiply by $N_q$ in its first variable and then in its second, or in the other order. The interchange law yields the same element over $(0,0)$. By rigidification, the first computation gives $u_q(P,Q)^{N_q}$ and the second gives $u_q(Q,P)^{N_q}$ modulo signs. As $N_q$ is a unit modulo $m$, their indices coincide. This proves symmetry for every eligible prime-power projection.

## Distribution to full precision and the common regulator

Fix a saturated point basis $P_1,P_2$. For a given $m=p^a$ record the action on $V$, the two point rows, and the three toric coordinates for the pairs $11,12,22$ from the integral lifts. This is a finite Galois quotient by the product laws in (5) and for $(k,x)$. On the $m$-division field the joint image of the two point rows is all of $V^2$. For clarity, at level $p$ the joint rows on the $p$-division field are full by absolute irreducibility, injectivity of restriction by the scalar $-I$, and the mod-$p$ independence of the two basis points. Passing to the $m$-division field leaves these residual rows full: over the $p$-division field the congruence kernel has conjugation action by a scalar lift of $-I$ equal to the identity, whereas the residual rows transform by minus one. The rows at level $m$ on its division kernel give an additive subgroup of $(\mathbb Z/m)^4$ surjecting modulo $p$, hence all by Nakayama. The same argument applies to any independent saturated point list when such a list is used.

Fix $g\in\mathrm{SL}_2(\mathbb Z/m)$ regular in the sense that $1-g$ is invertible modulo $p$. For $q$ split in $\mathbb Q(\mu_m)$ its Frobenius can be normalized to have the two point rows zero by conjugating with any prescribed pair of rows on the division kernel: the change of joint rows is addition of $(1-g)Y$. All normalized fibers over such $g$ have equicardinal matrix fibers. Indeed on the division kernel the commutator formula in (6) varies a diagonal entry by $-2e(v,w)$ and an off-diagonal entry by $\pm e(v,w)$. Taking rows supported on the same or on different basis vectors gives all three coordinates, since the Weil pairing at level $m$ is perfect and two is a unit. Products add their changes while fixing the original normalized rows and $g$. This proves uniformity on the three upper-triangular entries over $\mathbb Z/m$ and we have just proved that the lower entry is their transpose. The cyclotomic orientation removes the residual scalar ambiguity: normalized representatives conjugate above a fixed place differ by an element with zero rows, and its determinant is one on $\mu_m$. Chebotarev now proves the matrix assertion. Full $p$-adic image for this fixed non-CM curve ensures every admissible $g$ occurs; the individual count is independent of $g$. The resulting Smith invariants are independent of orientation over the rational primes.

Taking the determinant in (3) gives (4) with the stated factor. The group $\mathbb F_q^\times/\{\pm1\}$ is cyclic and its tensor square is cyclic of the same order. At an odd $p\mid q-1$ the index to $\mathbb Z/p^{v_p(q-1)}$ induces an isomorphism of their respective $p$-primary factors, up to the harmless factor of two and basis units. Hence nonvanishing of the point determinant modulo $p$ gives the full $p$-power in the **order** of (4). In R2690, assertion 4 with $t=2$, restrict to the density-one set of large nonanomalous ordinary $p$: the same uniform failure bound applies, and the excluded reciprocal count is negligible. This yields the stated number of simultaneous full prime powers in one $D_q$.

For example, more than unbounded order follows. Let $H(X)$ tend to infinity sufficiently slowly, with $1\ll H(X)\ll(\log_2 X)^{1/2}$. In the subinterval
$$
       (\log X)^{1/(40H(X))}\le p\le(\log X)^{1/40}
$$
the reciprocal-prime sum is $\log H(X)+O(1)$ for all primes. To ensure the same divergence for nonanomalous primes take $H(X)$ tending sufficiently slowly or use the following direct choice instead: first fix $J>1$, and restrict $p$ to the interval with $H=J$. For a set of natural prime density one, partial summation on this interval gives the omitted reciprocal sum $o_J(1)$, since the logarithms of the endpoints have bounded ratio. Then let $J$ tend to infinity by a diagonal choice. The second moment argument of R2690 shows that with probability tending to one there is such an eligible divisor $p\mid q-1$, and the uniform union bound there makes its point determinant a unit. Thus for some function $H(X)\to\infty$ the common $D_q$ has a prime divisor at least $(\log X)^{1/(40H(X))}$ for almost all prime conductors. The main group-theoretic assertion (3) is stronger than a size estimate: it identifies the precise entry tested at every prime-power quotient.

The point formula supplies a single geometric finite-field regulator for the rational point rows. It does not construct integral Poincaré sections for general inverse-limit Selmer classes outside the point subgroup. A comparison forcing every such class to be a rational point at infinitely many $p$ is still missing.

Primary references: J. S. Milne, [*Arithmetic Duality Theorems*](https://www.jmilne.org/math/Books/ADTnot.pdf), I §§2–6 and Appendix C; B. Edixhoven and G. Lido, [*Geometric quadratic Chabauty*](https://doi.org/10.1017/S1474748021000244), §6.7; P. Deligne, *Théorie de Hodge III*, Publ. Math. IHÉS 44 (1974), §10, for $1$-motives and their Cartier duals. For comparison with the general height formalism see D. Burns and D. Macias Castillo, [*On refined conjectures of Birch and Swinnerton-Dyer type for Hasse-Weil-Artin L-series*](https://arxiv.org/abs/1909.03959), §10. Their Theorem 10.3 includes hypothesis (H6), finiteness of the full Tate–Shafarevich group over the extension. The finite-flat and residue calculation above does not use that hypothesis.
