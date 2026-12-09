# The complete signed finite flat spectrum and all principal-character values of the original inert theta graph

Fix a sufficiently large good inert prime for $E:y^2=x^3+225$. Write $\mathcal O$ for the unramified coefficient ring, $r=p+1$ and $g$ for the chosen generator of the principal norm-one units in $\mathcal O_{K,p}$. Use the two original slot lines with the fixed conductor and both seven cutoffs. The exact shell computation takes its Jacobi argument at $(0,p^m Z)$ after rational transport, with the second-slot vector $V^{(6)}$. The input for the present calculation is the first-slot vector $U$ and its action $\rho$ on the rigidified formal line. We use (2)–(4) of [the connected graph at the study place](2026-12-09-the-complete-first-hamilton-shell-in-the-connected-theta-group-and-its-reduction-to-a-fixed-space-of-sections.md), (3)–(4) of [the finite angular calculation](2026-12-09-an-integral-difference-equation-and-the-finite-norm-one-orbit-sums-for-the-supersingular-unary-theta-section.md) and (1)–(5) of [the single exceptional fiber calculation](2026-12-09-the-one-supersingular-unary-period-and-the-full-content-of-every-balanced-hamilton-shell.md).

Put $T=\rho(g)$, $L=T-1$, $U_{\mathscr T}=\sum_{\epsilon\in\mu_r}\rho(\epsilon)U$, and $\lambda=-2\log_p(g)/p$. Take the integral parameter $t$ linearizing $\mu_r$ and its invariant unit frame $e_*$ with $e_*(0)=1$. The invariant formal sections are $\mathcal B=\mathcal O[[s]]e_*$ for $s=t^r$. The cited first-slot calculation proves that $L:\mathcal B\to s\mathcal B$ is an integral isomorphism of topological modules. Modulo $p$ it sends a leading term $c s^i$ to $\kappa_* c s^{i+1}$, with the same nonzero $\kappa_*$ for all $i\ge0$. Let
$$
 F_*=\lambda L^{-1}U_{\mathscr T},\qquad J_p^{\rm in}=F_*(0).
$$
Thus $J_p^{\rm in}=-2N_p^U(0)/b$, where $b$ is the original unit in the supersingular angular Gaussian. A nonzero $J_p^{\rm in}$ is equivalent to finiteness of the usual primary group over $\mathbf Q$.

## The original section as one integral power series

Let $\operatorname{pr}S=S-S(0)e_*$. Define $B=L^{-1}\operatorname{pr}$. It satisfies $BL=1$ and $LB=\operatorname{pr}$ on the entire invariant line. The map
$$
 \Lambda=\mathcal O[[Y]]\longrightarrow\mathcal B,\qquad
       D(Y)\longmapsto D(L)e_*
                                                               \tag{1}
$$
is an isomorphism of topological $\Lambda$-modules. Indeed $K_g(0)=1$ and the substitution for $s$ has first coefficient $g^r\equiv1\bmod p$. Modulo $p$, $L$ raises $s$-order by one. More explicitly $L(s^i\mathcal B)\subset p s^i\mathcal B+s^{i+1}\mathcal B$, by the substitution $s\mapsto g^rs+O(s^2)$ and the unit frame multiplier of constant term one. Hence $L$ raises $(p,s)$-adic order by at least one. The inverse of (1) has coefficients $(B^jS)(0)$, by writing $S=S(0)e_*+LBS$ and iterating. The remainder $L^jB^jS$ tends to zero. The same identities give uniqueness; the successive coefficients, and the map (1), are continuous.

Write $\Delta(Y)$ for the element corresponding to $F_*$. Then $\Delta(0)=J_p^{\rm in}$ and $U_{\mathscr T}$ corresponds to $Y\Delta(Y)/\lambda$. A different invariant unit frame of the same rigidified value corresponds to a unit of $\Lambda$ with constant term one. In particular the following evaluations specify their frame.

For every $d\in\mathbf Z_p$ put $h_d=g^{rd}$, $y_d=h_d^{-1}-1$. The operator $\operatorname{pr}(h_dT-1)=L(h_d+(h_d-1)B)$ is again an isomorphism from $\mathcal B$ to $s\mathcal B$. The second factor is invertible by the geometric series since $h_d-1\in p\mathcal O$. Its inverse applied to $F_*$ gives the unique integral $F_d$ with
$$
 (h_dT-1)F_d=\lambda U_{\mathscr T}+(h_d-1)F_d(0)e_*,
 \qquad h_dF_d(0)=\Delta(y_d).                                  \tag{2}
$$
The second equality follows either from that geometric series or from evaluating the corresponding $\Lambda$ identity at $y_d$.

To identify this value with the original corrected characteristic-zero derivatives, let $M_p^S(X)$ be the integral angular interpolation of the cited exceptional fiber calculation. It satisfies $M_p^{TS}(X)=g^{rX}M_p^S(X)$: this holds on the nonnegative integers by Taylor pullback and extends by restricted analyticity. The tame average gives $M_p^{U_{\mathscr T}}(X)=r(p/b)X N_p^U(X)$. For a unit frame one has $M_p^{e_*}(X)\equiv1\bmod p$. Indeed the constant summand is one; the summands with $i\ge1$ contain $(p/b)^i$ times an angular coefficient of valuation at least $-\lfloor ir/(5(p-1))\rfloor$. Apply the linear interpolation to (2) and set $X=-d$. For $d\ne0$ this gives
$$
 N_p^U(-d)=
 \frac{b}{\lambda r p}\frac{1-g^{-rd}}{d}\,
       M_p^{e_*}(-d)\,\Delta(g^{-rd}-1).                           \tag{3}
$$
The factor displayed in front of $\Delta$ is an analytic unit, also at $d=0$ by removal of the zero of the numerator. Its value there is $-b/2$, recovering the signed endpoint. Thus (3) identifies the negative shifts of [the translated native square](2026-12-09-the-complete-restricted-translation-of-the-inert-angular-square-and-its-negative-integer-values.md) in the same first-slot integral module.

## The signed quotient at every division level

Let $\mathcal B_m$ be the sections in the invariant frame on the full finite flat group $C[p^m]$, invariant under the same $\mu_r$ action. Restriction from $\mathcal B$ is onto: the formal group ring maps onto the ring of the division group, and the tame averaging idempotent is integral. Put
$$
 \Psi_m(Y)=Y\prod_{h=1}^m\Phi_{p^{2h-1}}(1+Y).
$$
The kernel of the composite of (1) with this restriction is exactly $(\Psi_m)$, so
$$
                  \mathcal B_m\simeq \Lambda/(\Psi_m).             \tag{4}
$$
Here is the geometric calculation proving (4). At the origin $T$ acts by one. At a primitive point $R$ of order $p^h$, the scalar on the fiber of $T^{p^{h-1}}$ is $\xi_h(t_*R)^c$ for $c=-\log_p(g)/(p\delta)$. In the actual CM Tate marking it is a primitive $p^h$th root specified by a fixed unit times the norm of the coordinate of $R$ modulo $p^h$. This uses the half-Weil factor in the graph. Without it the resulting list of characters would change.

Modulo $\mu_r$ the set of primitive points of a given norm in $(\mathbf Z/p^h)^\times$ is a single orbit of length $p^{h-1}$ under $g$. In fact the unit norm map is onto, and its kernel is the product of $\mu_r$ and the principal norm-one group modulo $p^h$. On the corresponding fiber lines the characteristic polynomial of $T$ is $X^{p^{h-1}}-\xi_h(t_*R)^c$: a weighted cyclic permutation has this polynomial by multiplying its nonzero weights around the orbit. The displayed phase runs exactly once through the primitive $p^h$th roots as the norm varies. It follows that every primitive $p^{2h-1}$th root appears once and these exhaust this stratum. The total generic characteristic polynomial of $L$ is consequently $\Psi_m$.

The invariant finite module is $\mathcal O$-free, being a summand of the full finite free module by the tame idempotent. The generic annihilation therefore holds integrally. The polynomial $\Psi_m$ is distinguished and the source quotient has $\mathcal O$-rank $\deg\Psi_m$. The same number is the rank of the target by the preceding enumeration. The integral surjection is thus an isomorphism. This proof includes the finite flat lattice at the origin.

## Actual Fourier quotients and a uniform limit

For $\chi$ of order $p^{2h-1}$ write $\alpha=\chi(g)$, and choose any $R$ on the norm orbit with $\alpha^{p^{h-1}}=\xi_h(t_*R)^c$. In the fixed fiber frame define
$$
 C_{\alpha,R}(S)=\sum_{i=0}^{p^{h-1}-1}
                     \alpha^{-i}(T^iS)(R).
$$
It satisfies $C_{\alpha,R}(TS)=\alpha C_{\alpha,R}(S)$ by the physical stabilizer identity. It is nonzero as a functional on the corresponding generic orbit since all its weights are nonzero and it includes the evaluation at a fixed orbit representative. Thus $C_{\alpha,R}(e_*)\ne0$ by (4), which makes $e_*$ a cyclic generator. The following are exact values over the finite splitting field:
$$
 \Delta(\alpha-1)=
 \frac{\lambda}{\alpha-1}
       \frac{C_{\alpha,R}(U_{\mathscr T})}{C_{\alpha,R}(e_*)}.
                                                                  \tag{5}
$$
The two fiber multipliers and their choice of evaluation point cancel in this ratio. In particular (5) uses the same original section and seven cutoffs in all primitive conductors. All sufficiently high odd-conductor quotients (5) are nonzero since $\Delta$ is nonzero. Indeed $N_p^U$ is not identically zero by the full angular order of the spherical section, as used in the translated-square calculation, and (3) then implies the assertion by Weierstrass preparation. Explicitly if $\Delta=p^\mu D(Y)E(Y)$ with $D$ distinguished monic of degree $\ell$ and $E$ a unit, then the length over $\mathcal O$ of the primitive-layer quotient by the $\Lambda$-span of $U_{\mathscr T}$ is exactly
$$
        \mu\,\varphi(p^{2h-1})+\ell+1
$$
for all sufficiently large $h$. The primitive-layer module here means $\Lambda/(\Phi_{p^{2h-1}}(1+Y))$ from (4). Its quotient length is the valuation of the norm of $Y\Delta(Y)/\lambda$. At a primitive root the uniformizer $\alpha-1$ has valuation $1/\varphi(p^{2h-1})$. For $\varphi(p^{2h-1})>\ell$ the leading monomial of $D(\alpha-1)$ strictly dominates, which proves the length formula.

One can recover all the principal-character values directly from (5), with a depth estimate uniform in the mark. Put $A_m(Y)=\Psi_m(Y)/Y$. There is a unique polynomial $D_m$ of degree below $\deg A_m$ interpolating the values (5) at the zeros of $A_m$. It is integral by Weierstrass division of the integral $\Delta$ by $A_m$. For every $d\in\mathbf Z_p$,
$$
       \Delta(g^{-rd}-1)\equiv D_m(g^{-rd}-1)\pmod {p^m}.          \tag{6}
$$
Every factor $\Phi_{p^j}(g^{-rd})$ has valuation one, by lifting the exponent for $d\ne0$ and because $\Phi_{p^j}(1)=p$ at $d=0$. This proves (6). It also proves the stronger precision $m+v_p(y_d)$ for the remainder upon division by $\Psi_m$ when $d\ne0$ and the origin value is supplied. These estimates use all the primitive orbits through level $m$ and no arbitrary Fourier data at the even conductor layers.

In characteristic-zero Tate labels the two displacements of the actual graph are $(R',B)=(\epsilon g^j B/t_*,B)$ modulo $p^m$. Thus a holomorphic monomial $(R'B)^{dr}$ factors there as $t_*^{-dr}B^{2dr}g^{jdr}$ for nonnegative integer $d$; this is an identity of the marked residue-ring labels. The shift $h_d$ in (2) is precisely the principal-character factor in this expression. Neither that label identity nor the integral Fourier reconstruction (6) asserts that a scalar power of the Tate label $B$ is an integral global function on the finite flat elliptic group. The extracted second-slot reference in the original shell is still $V^{(6)}$. Vanishing of the exceptional value $\Delta(0)$ is compatible with the nonvanishing of all sufficiently high primitive quotients, and (6) retains their signed interpolation weights. Proving that the constant term is nonzero at infinitely many study primes remains open.
