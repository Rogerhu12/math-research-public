# R3678 — The original mixed Fermat digit on the elliptic subgroup of the universal vector extension and the first three coefficients of the inverse Rubin angle

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-original-mixed-fermat-digit-on-the-elliptic-subgroup-of-the-universal-vector-extension-and-the-first-three-coefficients-of-the-inverse-rubin-angle.md)。以下保留全部证明正文。

# The original mixed Fermat digit on the elliptic subgroup of the universal vector extension and the first three coefficients of the inverse Rubin angle

Let $K=\mathbf Q(\omega)$ and $q=19$ or $37$. Write $\nu$ for the old marking of the original rank-two Fermat curve, $\eta=\nu^{-1}$ for the rank-zero companion, and $p$ for a sufficiently large rational prime inert in $K$. Let $M=3q$, $\psi_\alpha=D\alpha$, $D((a))=\epsilon(a)a$, and $c_\alpha(a)=\overline{\epsilon(a)\alpha((a))}$ on the units modulo $M$, extended by zero. Keep the common conductor-$27$ elliptic curve, its algebraic invariant differential, period $\Omega$, old points $R_a=a\Omega/M$, and the coefficients $C_{\alpha;i,j}$ of the complete marked Kronecker section. All old points, lifts and residues below are taken at the same chosen good place. Write
$$
  A=\frac{C_{\nu;2p,2}C_{\eta;0,0}-C_{\nu;p,1}C_{\eta;p,1}}
                {C_{\eta;0,0}^2}.
$$
In the original strict Lubin–Tate parameter $T$ with $[-p]T=T^{p^2}-pT$, there is a *single* old-marked elliptic function $J_\alpha$, whose marking is the inverse of the original one up to a fixed old Artin multiplier at $p$. Put
$$
 h_{j,\alpha}=[T^{p-1+j(p^2-1)}]J_\alpha .
$$
These coefficients are integral. With the unit $b$ specified below the first three genuine coefficients on this ray satisfy
$$
 h_{0,\eta}\equiv C_{\eta;0,0},\qquad
 h_{0,\nu}\equiv h_{1,\nu}\equiv0,\qquad
                 b^2h_{2,\nu}\equiv 2C_{\eta;0,0}A\pmod p .           \tag{1}
$$
Moreover $h_{0,\nu}\in p^2$. If the original usual $\Sha[p^\infty]$ is infinite then
$$
             h_{2,\nu}\equiv0,\qquad
             h_{0,\nu}/p^2+h_{1,\nu}/p\equiv0\pmod p.                  \tag{2}
$$
This identifies the mixed endpoint with a coefficient on the actual degree-one Fourier ray. It does not show that any specified coefficient is a unit for infinitely many $p$. The independent arithmetic bound using only $h_{0,\nu}$ is in [the crossed Coates–Wiles derivative](../notes/2026-12-14-a-crossed-coates-wiles-derivative-bounds-the-entire-original-residual-selmer-group-by-the-pure-weight-p-value-at-every-large-inert-prime.md).

## The elliptic subgroup and its old points

Use the integral short model $y^2=4x^3-g_3$, $\omega_E=dx/y$, $D_E=d/\omega_E$. In the special fiber $dT=\omega_E$; the strict Lubin–Tate change is over $\mathbf Z_p$ since both series and the strict isomorphism of derivative one are fixed by the unramified Frobenius. It intertwines the $\mu_6$ action with its scalar action (after adjoining $\mu_6$). In the coordinate $t=x^{-1/2}$ with leading term $T$, put
$$
 b=[t^{p+1}](1-g_3 t^6/4)^{-1/2},\qquad C=-1/b\pmod p.
$$
This $b$ is a unit. As in [the fixed-old Cartier calculation](../notes/2026-12-14-a-cartier-differential-with-only-simple-poles-on-the-fixed-old-conductor-for-the-original-noncentral-fermat-digit.md), the Laurent series $V_*=\zeta(z)+(b/p)z^p$ is integral through degree $2p+2$ in $z$. Thus $[T^{p-1}]x=b$ in the reduced strict coordinate, since $T$ and the logarithm $z$ first differ in degree $p^2$. The elliptic function
$$
                     S=-D_E^{p-2}x/b
$$
has its only pole at the origin. The leading Laurent term is $CT^{-p}$. As $D_E=\partial_T$ on the special fiber, $D_E^{p-1}x$ has no pole. Its constant term is $(p-1)!b=-b$, so $dS=\omega_E$. The weight-one action of $\mu_6$ and this derivative now give
$$
                  S=CT^{-p}+T+O(T^{5p}).                              \tag{3}
$$
This is the same one-pole primitive used in [the earlier inert third coefficient](../notes/2026-12-07-three-low-index-kronecker-coefficients-for-the-native-inert-third-coefficient.md).

On the universal vector extension $\mathcal G$ use a rational fiber coordinate $v$ whose group cocycle is
$$
 r(P,Q)=\frac{y(P)-y(Q)}{2(x(P)-x(Q))}.
$$
Under the complex uniformization the canonical lift of a prime-to-$p$ torsion point $R$ has $v=a_R=\zeta(R)-\bar R/(\operatorname{area}(\Omega O)/\pi)$ in a chosen complex lift. It is torsion on $\mathcal G$ by the zeta addition formula and the quasi-period law; it reduces to the canonical lift of $R$ since multiplication by its order is invertible on the vector fiber. At the identity $v-L(P)$ is an integral fiber coordinate for $L=-y/(2x)$, with $L(T)=T^{-1}+O(T^5)$ locally. On the special fiber
$$
                          \Xi(P,v)=v^p-S(P)/C
$$
is a globally regular additive coordinate. Near the origin the only possible pole is removed by (3). The defect of additivity is a rational function pulled back from $E\times E$, as the two fiber coordinates drop out. Since the defect is regular on the product of vector extensions, its descent to the base is regular (the two torsors have local sections). Properness makes it constant and evaluation at the identity gives zero. Its differential is $-\omega_E/C$, so its kernel is smooth of dimension one. That kernel is an actual elliptic subgroup. More explicitly, because the model and $C$ descend to $\mathbf F_p$, it is parametrized by
$$
             \iota(P)=(\operatorname{Frob}_p P,S(P)/C).                 \tag{4}
$$
Indeed $S(\operatorname{Frob}P)=S(P)^p$, and in (4) the apparent pole above $O$ cancels after subtracting $L(\operatorname{Frob}P)$. The kernel over $E$ is finite locally free of degree $p$ in a translated regular fiber coordinate. Its generic polynomial is irreducible because $dS\ne0$. Formula (4) induces an isomorphism of function fields since $[k(E):k(E)^p]=p$ over the perfect residue field. Both curves are smooth and proper, so (4) gives an isomorphism with the kernel. In particular every prime-to-$p$ torsion lift lies in this subgroup since $\mathbf G_a$ has no torsion of its order.

Let $R'_a$ be the unique prime-to-$p$ torsion lift in characteristic zero of $\operatorname{Frob}_p^{-1}\bar R_a$ in the same old torsion group. In the common lattice put
$$
                      J_\alpha(z)=\sum_a c_\alpha(a)E_1^*(z+R'_a).
                                                                         \tag{5}
$$
The complete sum kills the antiholomorphic and quasi-period terms, so this is a rational elliptic function, integral at the formal origin away from finitely many places of its fixed old data. The old Frobenius map anticommutes with the CM embedding in the sense $F[a]=[\bar a]F$, and $F(R_1)=[u_p]R_1$ with $u_p$ a unit modulo $M$. Thus $R'_a=R_{\overline{u_p^{-1}a}}$. Reindexing (5) sends the weight to $c_\alpha(u_p)c_\alpha(\bar a)=c_\alpha(u_p)c_\alpha(a)^{-1}$, because the character comes from a rational CM elliptic curve. This proves the precise direction of the inverse old marking; keeping (5) absorbs the Artin unit in (1).

## Three polar functions on the elliptic subgroup

On $\mathcal G$ put
$$
 H_1=v,\qquad H_2=(v^2-x)/2,\qquad H_3=(v^3-3xv-y)/6 .
$$
These are the first three coefficients in the vertical variable of the reduced Kronecker function multiplied by $\exp((v-\zeta(z))w)$. For $\alpha=\nu,\eta$ let $B_j$ be the sum of $H_{j+1}$ translated by the canonical lifts $(R_a,a_{R_a})$, with the weights $c_\alpha(a)$. Under the group law the vertical coordinate after such translation is $v+k_{R_a}$ where $k_R=\zeta(z+R)-\zeta(z)-\bar R/(\operatorname{area}(\Omega O)/\pi)$. Consequently $B_0=F_0$, $B_1=vF_0+F_1$, $B_2=v^2F_0/2+vF_1+F_2$ in the notation of the fixed-old Cartier calculation, for either row.

Pull back the three unmarked functions by (4). In $T$ at $O$, the base coordinate on $\mathcal G$ is $T^p$ and $v=T^{-p}+T/C+O(T^{5p})$. Using $x(T)=T^{-2}+O(T^4)$ and $y(T)=-2T^{-3}+O(T^3)$, one gets the sole pole with principal part
$$
                          \frac{T^{j-p}}{C^j j!},\qquad j=0,1,2.
$$
There are no further negative terms; in the third polynomial the terms of degrees $-3p$ and $1-2p$ cancel. For $m=p-j$ the function with sole principal part $T^{-m}$ equals $(-1)^{m-2}D_E^{m-2}x/(m-1)!$ up to constant: the negative terms come only from differentiating $T^{-2}$. The old marking kills constants. Translating by the old preimages from (5), using $D_E E_1^*=-x$ for the positive holomorphic derivatives on the equianharmonic lattice, gives on the special fiber
$$
                    \iota^* B_j=\frac{b^j}{j!(p-j-1)!}
                                      D_E^{p-j-1}J_\alpha.              \tag{6}
$$
The formula also follows by differentiating the elliptic sum (5) directly. Its formal derivative kills the common antiholomorphic correction. Extract $[T^{jp^2}]$ in (6): the binomial coefficient $\binom{jp^2+p-j-1}{p-j-1}$ is one modulo $p$, so the right side is $b^j h_{j,\alpha}/j!$.

## The comparison in the rigidified vertical coordinate

Set $W=((S-T)/C)^{1/p}$ in the special formal Laurent field. The exact local Bockstein is
$$
                       dW=-(x+C^{-1}T^{p-1})dT .                      \tag{7}
$$
For clarity, the proof in the [earlier third-coefficient calculation](../notes/2026-12-07-three-low-index-kronecker-coefficients-for-the-native-inert-third-coefficient.md) works for the present model without a scale assumption on $g_3$. Write $f(x)=4x^3-g_3$, $c_i=[x^i]f^{(p-1)/2}$, and $\widetilde R=y^{-p}\sum c_i x^{i+1}/(i+1)$. The only possible index $i=p-1$ has $c_i=0$ in characteristic zero since $3\nmid p-1$. Then $d\widetilde R=\omega_E-p\widetilde R\,d\log y$ and $dR=dT$. From $\lambda'(T)=(1-pT^{p^2-1})\lambda'(T^{p^2}-pT)$ the Cartier image of $((\lambda'-1)/p)dT$ is $-T^{p-1}dT$; after iteration the higher exponents $(p^2-1)p^{2i}$ for $i>0$ are killed by Cartier. For any integral Laurent lift $B$ whose reduction is a $p$th power, $\mathscr C(dB/p)=d(\bar B^{1/p})$, by checking monomials. Apply this to $\widetilde R-T$. If $W_0=((S-R)/C)^{1/p}$, one also has
$$
               \mathscr C((R/C)d\log y)=dW_0+x\omega_E.
$$
At a dyadic point take $y$ as uniformizer. A term $\beta y^{-p}$ of $R/C$ yields $\beta^{1/p}y^{-2}dy$ on both sides. There are no other polar terms after Cartier except a possible residue, excluded by inversion. At $O$, $R$ vanishes and $W_0$ has leading term $T^{-1}$, which cancels the double pole from $x\omega_E$. Both sides have $\mu_6$ character $u^{-1}$ (Cartier is inverse-Frobenius semilinear) and the only holomorphic differential has character $u$. This proves the last identity; combining it with the calculation for $\widetilde R-T$ gives (7).

The leading term of $W$ is $T^{-1}$. By (7) it agrees with the regularized $V_*=\zeta+(b/p)z^p$ through degree $2p+2$ up to a multiple of $T^p$: in this range differences of primitives are $p$th powers, the constant and $T^{2p}$ are excluded by their weights, and $\lambda(T)=T+O(T^{p^2})$. These assertions about truncated series concern reductions of integral coefficients. They do not reduce $\zeta$ by itself at the exceptional denominator.

Now $S/C=W^p+T/C$. Each coefficient of the base functions $F_k$ in $\iota^*B_j$ multiplies a series in $T^p$. When extracting $[T^{jp^2}]$, all terms with positive powers of the extra $T/C$ disappear, since $1\le j\le2<p$. The remaining coefficient is the $[T^{jp}]$ coefficient of $F_0$, $WF_0+F_1$ or $W^2 F_0/2+WF_1+F_2$, respectively. Here $W$ is defined over $\mathbf F_p$, so the coefficients on the marked old field remain unchanged in passing from $W(T)^p$ to $W(T^p)$. For the original $\nu$, replacing $W$ by $V_*$ in the middle coefficient changes it by a multiple of $F_0(0)=0$. In the last coefficient the resulting change is a multiple of $[T^p](V_*F_0+F_1)$ plus a multiple of $F_0(0)$. Both are zero modulo $p$ by the two original signed directions. The fixed-old Cartier identity (4) in the earlier note gives the remaining last coefficient exactly $\overline{C_{\eta;0,0}A}$. For $j=0$ the coefficient is $F_0(0)=C_{\alpha;0,0}$. Comparison with (6) gives all of (1).

## The unramified Fourier ray and the first carry

Fix a nonzero first division parameter $t_1$ in the strict model, so $t_1^{p^2-1}=p$ and $[\delta]t_1=\delta t_1$ for $\delta\in\mu_{p^2-1}$. Summing (5) over this full tame orbit against $\delta^{1-p}$ gives exactly
$$
 (p^2-1)t_1^{p-1}\sum_{j\ge0}p^j h_{j,\alpha}.                        \tag{8}
$$
The ratio of (8) for $\nu$ and $\eta$ is, up to a unit at the selected place, the true inverse-weight Rubin ratio at the argument $\rho^{-1}$. Here $\rho$ is the principal anticyclotomic character of local index one, normalized with $v_p(\rho(\gamma)-1)=1$ on a generator. To check the angle directly, in the joint distribution of an $M$-mark and a primitive $p$-point the CRT parameter at denominator $Mp$ has old residue $pa$ and new residue $M\delta$ up to fixed generators. Replacing by those generators scales by finite character units. The old weight of (5) is $\epsilon(a)\alpha((a))$ and the new one is $\delta^{1-p}=\theta_p(\delta)$. Hence the classical ideal summand, after omitting the fixed period and Gauss factors common in the ratio, is $\epsilon(a)\alpha((a))\,\theta_p(a)/a$. This is exactly the inverse marked test, including its primitive tame character. The two finite old normalizations differ by fixed roots of unity; distribution and passive Euler restoration give units in this primitive ratio as in [the all-negative-jet calculation of the original inverse weight](../notes/2026-12-14-every-negative-rubin-weight-on-one-inert-cm-orbit-and-the-first-wrapped-carry-in-its-genuine-high-toric-derivatives.md). At a restored fixed passive prime generated by $\lambda$, the factor modulo $p$ is $1-\epsilon(\lambda)\alpha((\lambda))/\bar\lambda$, with a fixed finite character value. Its numerator is nonzero in characteristic zero by the norm of $\lambda$, hence it is a unit for all sufficiently large $p$. The normalized first-orbit interpolation carries no other $\nu$-dependent $p$-factor. The original denominator in (8) is a unit after the common prefactor is removed, by (1) at $\eta$.

The inverse-weight Rubin ratio has order at least two at the trivial character, by the two original points and the signed Selmer comparison. If usual $\Sha[p^\infty]$ is infinite this order is at least three. At the above argument its value is therefore divisible by $p^2$, or respectively by $p^3$, in the integral ratio after removing the common orbit prefactor. Formula (8), $h_{1,\nu}\equiv0$, and integrality of the entire tail give $h_{0,\nu}\in p^2$. In the second case the earlier mixed endpoint criterion gives $A\equiv0$, hence $h_{2,\nu}\equiv0$ by (1). Taking (8) modulo $p^3$ proves the last congruence in (2). The coefficient $h_{0,\nu}$ itself is a unit multiple of $6(M/\Omega)^p L_M(\bar\psi_\nu^{\,p},p)$ by summing the $p$th inverse powers on all six generators of each ideal in (5). The bound in (1) of the crossed Coates–Wiles note also gives its divisibility by $p^2$, independently of the first carry.
