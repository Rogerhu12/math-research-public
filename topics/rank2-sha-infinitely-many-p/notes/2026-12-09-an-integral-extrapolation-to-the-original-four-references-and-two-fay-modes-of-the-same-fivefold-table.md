# A finite extrapolation to the original reference and two exact modes of a CM isogeny acting on the same fivefold table

Keep the marked $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\Lambda=\Omega\mathcal O_K$, $M=90$, $A_\Lambda=\operatorname{area}(\Lambda)/\pi$, $Z(z)=\zeta(z)-\bar z/A_\Lambda$ and the differential $dx/(2y)$. Write $F_j(z)=[w^{j-1}]\exp(-w\bar z/A_\Lambda)\Theta(z,w)$, with $F_0=1,F_1=Z$. All finite transforms below use the original elliptic pairing on $E[\lambda]\times E[\bar\lambda]$. At a nonzero Fourier index the second-coordinate point is $Q$, and at the original scale the point is $R=[M]^{-1}Q$. In particular the first-slot transform is always $\beta_{DG}=(\lambda/\bar\lambda)\chi(\lambda)^{-1}H(R)$ on the split prime-power levels of the [native transposition](2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md), (4). We do not replace that slot when changing the other four. On unit product fibers all five indices are units, so an identity at every such index can be inserted separately into any reference slot.

## An integral finite difference for the previous four references

First keep the integer $d$, the previously defined even $b\ge4$, $d_0$, the whole finite list $\mathcal A$ with its coefficients $\alpha^b$, and $J_{d,\lambda}$ of [the four algebraic references](2026-12-09-four-algebraic-references-preserving-the-native-ordinary-pole-and-a-nonzero-unaveraged-complex-limit.md), (1)–(4). Choose a positive integer $D$ divisible by $Md_0\mathrm N\lambda$, and restrict temporarily to positive $d\equiv1\bmod D$. At every nonzero $P\in E[\lambda]$ there is an explicit polynomial $P_P(X)$ of degree at most $b+1$, independent of $d$, such that
$$
 P_P(d)=d^{b+1}J_{d,\lambda}(P),\qquad
 P_P(1)=J(P),\qquad P_P(0)=-U(0)J(P),\qquad J=-y/x.              \tag{1}
$$
The $P_P(0)$ assertion is a statement about these finite values. The residue at the origin of the entire scaled source is $d^b$.

Here is the trace giving the polynomial. Put $K_P(Y)=y(P)/(x(P)-x(Y))$, extended by zero at $Y=O$, and $W_b(z)=\sum_{\omega\in\Lambda}(z+\omega)^{-b}=(-1)^{b-2}\wp^{(b-2)}(z)/(b-1)!$. The nonzero old weights are $v^J_O=1,v^J_{\pm A_\delta}=-1/2$. Write $Y=Y_0+[d_0]V$ with $Y_0\in E[\delta]$ and $V\in E[d]$; these are exactly the supported old classes and all the allowed auxiliary classes, with zero weights permitted. Since $[d\lambda]$ permutes the two nonzero old points, the coefficient on $Y_0$ is $v^J_{Y_0}$. For $V=\Omega t/d$ the auxiliary transform in (11) of that comparison selects the Fourier frequencies $a\equiv Md_0\lambda t\bmod d$, together with $a\equiv-\alpha\bmod d_0$. Indeed $e_{Md}(B,[\lambda]Y)=e_{-M\lambda d_0t}(B)$ on $E[d]$ in the sign convention of (11). Dividing the common lift by $dd_0$ gives the argument $[M\lambda]V-\Omega\alpha/d_0$ modulo $\Lambda$. The mean of $U$ on $E[d]$ is $d^{-b}U(0)$ by the same Fourier formula at zero. Consequently
$$
 P_P(d)=(d^b-U(0))J(P)+\sum_{V\in E[d]} h_P(V),
$$
$$
 h_P(V)=-d_0^{-b}\sum_{Y_0,\alpha}
 v^J_{Y_0}\alpha^b W_b([M\lambda]V-\Omega\alpha/d_0)
                    K_P([d_0]V+Y_0).                                \tag{2}
$$
The sum with $K_P(Y_0)$ is $J(P)$ by zeta addition and the old residue table. There is no evaluation at a pole in (2). All poles of the meromorphic function $h_P$ lie in $E[Md_0\lambda]$, have order at most $b+1$, and are disjoint from $O$. Write its partial fractions as a constant plus linear combinations of $Z^{(i-1)}(V-T)$, $1\le i\le b+1$, with the coefficients of the simple-pole terms summing to zero. The complete $d$-division trace of a term is $d^i Z^{(i-1)}(-dT)$ by the zeta distribution and its derivatives. Here $[d]T=T$; the constant term gives $d^2$ times that constant. This trace is a polynomial with zero constant coefficient. At $d=1$ the auxiliary grid has one point and weight one, giving (1).

With $d_j=1+jD$ this proves the integer identity
$$
 J(P)=\sum_{j=1}^{b+2}(-1)^{j-1}\binom{b+2}{j}
                      d_j^{\,b+1}J_{d_j,\lambda}(P).                 \tag{3}
$$
It is the vanishing of the $(b+2)$nd forward difference of (1). The same integer combination of the residues equals one by the forward difference for $d^b$. The constant Laurent convention at $P=O$ also satisfies (3) by oddness. Hence (3) holds at the full additive table and after its finite Fourier transform; the four applications in the raw multiplicative table may use independent indices. No inverse Vandermonde denominator is introduced at $\lambda$. The coefficients at the infinite place cost $O_b(D^{b+1})$ per reference. An invariant interpolation assertion with only expressions $A_i([d]P)$ in place of the coefficients of (1), uniformly before fixing $d\bmod\lambda$, is already false in general: for $U(0)\ne0$ the constant coefficient on every old ray with any fixed invertible $d\bmod\lambda$ is $-U(0)J(P)$. The latter follows from the same trace computation with $[d]T$ a fixed permutation of the poles' containing torsion group. The choices $d\equiv\pm1\bmod\lambda$, with $d\equiv1\bmod Md_0$, would otherwise force $A_0(P)=A_0(-P)$ while $J$ is odd and nonzero.

The weight can instead be chosen with $U(0)=0$ while retaining all the prescribed values $\widehat U(-\alpha)$ of the previous comparison. Enlarge $d_0$ and add a disjoint fixed six-unit orbit of frequency filters, with weights $\gamma^b$ in the same convention. Its value at the origin is nonzero: its finitely many principal frequencies each give $-\Omega^{-b}$ there, and the sum of the absolute values of all the other frequencies is $O(d_0^{-b})$ for this fixed orbit. This value and $U(0)$ are algebraic by the torsion formula. Subtract the required fixed algebraic multiple of the new filter. It leaves every specified old frequency unchanged and still has mean zero. In this case (2) is divisible by the polynomial variable and $d^bJ_{d,\lambda}(P)$ has degree at most $b$. The analogue of (3) uses $b+1$ nodes. This improvement concerns the whole sampled values; pointwise bounds for the separate residues before summation need not make this cancellation visible.

## An addition formula with two independent coordinates

The mixed argument can be read before any congruence at the Fourier level. We give the formula in a form also allowing a nonreal auxiliary isogeny $\sigma\in\mathcal O$. Set $\Phi(x,w)=\exp(-w\bar x/A_\Lambda)\Theta(x,w)$. Use
$$
 \Phi(x,w)\Phi(y,v)=\Phi(x-y,w)\Phi(y,w+v)
                      +\Phi(y-x,v)\Phi(x,w+v).
$$
This is the [Kronecker Fay identity, Brown–Levin, Proposition 5(iii)](https://arxiv.org/pdf/1110.6917); its two sides have the same exponential completion. The division sum in the first variable is
$$
 \sum_{B\in E[\sigma]}\Phi(B+x,w)=\sigma\Phi(\sigma x,w/\bar\sigma).
$$
After removing the common exponential in $\bar x$, this follows by matching poles and quasiperiods for generic $w$, then by continuation. In particular the two uses of $\sigma$ on the right are different for a nonreal isogeny. Sum Fay with $x=C+B,\ y=Y+B$, divide by $\mathrm N\sigma$, and take the constant coefficient in $v$ first, then the coefficient of $w^{b-1}$. Away from the poles this gives
$$
\begin{split}
 {1\over\mathrm N\sigma}\sum_B F_b(C+B) Z(Y+B)
 &=\sum_{i+j=b+1}\bar\sigma^{-j}
       F_i(C-Y)F_j(\sigma Y)\\
 &\quad+\bar\sigma^{-b} Z(Y-C)F_b(\sigma C)
         +b\bar\sigma^{-b-1}F_{b+1}(\sigma C).                      \tag{4}
\end{split}
$$
Here $i,j\ge0$. The last term is essential: it comes from the product of the $1/v$ term and the linear term of $\Phi(\sigma C,(w+v)/\bar\sigma)$. Formula (4) also gives the complete two-variable expansion of the original $F_d$ above by summing at $Y=R+T$ with the old residues of $L$ and including the constant part of its weight. The appearances of $C-Y$ and $\sigma Y$ account for the two variables explicitly.

For a sharper projection we use (4) with $b=1$. Fix a rational integer $s$ divisible by the old level of a finite coefficient array $e_C$ on $E[s]$. Assume it has $e_O=0$, $\sum e_C=0$, and $e_{uC}=u e_C$ for $u\in\mu_6$. Work over a fixed number field containing these data. Put
$$
 U(z)=\sum_C e_C Z(z+C),\quad U_0=U(0),\quad
 A(R)=\sum_C e_C F_2(C-R),\quad
 B(R)=\sum_C e_C Z(C)Z(R-C).                                      \tag{5}
$$
The elliptic rational function $U$ is even and invariant under $\mu_6$. Its actual torsion values are algebraic. The identities $A(uR)=u^{-1}A(R)$ and $B(uR)=u^{-1}B(R)$ follow directly from the theta functions. In particular the notation $B(R)$ in this section is a function and not a division point.

At a nontrivial $\sigma$ coprime to $s$ use the full weights and completed function
$$
 w_T={U(T)-U_0\over\mathrm N\sigma}\quad(T\in E[\sigma]),\qquad
 F_\sigma(R)=\sum_T w_T Z(R+T).                                    \tag{6}
$$
Their sum is $U_0(\bar\sigma^{-1}-1)$ when $\sigma\equiv1\bmod s$; this follows from the $Z$ distribution. Their origin coefficient vanishes exactly. There is no use here of an unweighted $Z$ pole at the origin of the opposite table. All arguments $T+C$ of nonzero terms are regular, including at $T=O$.

For clarity we give the actual native function. Suppose $\lambda$ is prime to $\mathrm N\sigma$ and $s$. For $T\in E[\sigma]$, $Y\in E[\bar\sigma]$ put
$$
 e^\sigma(T,Y)=\exp((\overline{\sigma T}Y-\sigma T\bar Y)/A_\Lambda),
 \qquad v_Y={1\over\bar\sigma}\sum_{T\in E[\sigma]}
                       w_{-T}\, e^\sigma(T,[\lambda]Y)^{-1}.
$$
The finite pairing is the perfect isogeny pairing or its inverse. Thus $v_{-Y}=v_Y$, $\sum_Y v_Y=0$, and
$$
 j_{\sigma,\lambda}(z)=\sum_Y v_Y Z(z+Y),\qquad
 v_O={U_0\over\bar\sigma}(\bar\sigma^{-1}-1).                       \tag{7}
$$
It is an odd rational function over the fixed field by simultaneous Galois permutation. The Fourier transform at $Q\ne0$ is $\bar\lambda^{-1} F_\sigma([\sigma]^{-1}Q)$. Indeed the residue at $T$ of $\Psi_{[\lambda]Y}(\sigma R)$ is $e^\sigma(T,[\lambda]Y)/\sigma$; Fourier inversion gives $w_{-T}$ after inserting all $v_Y$, including the term $v_O Z(\sigma R)$. The antiholomorphic derivative equals that of (6). The common oddness disposes of the constant. In the initial exchange of the Kronecker arguments the extra exponential is one: $[\bar\lambda]R$ and $[\bar\sigma]Y$ are lattice periods for the chosen lifts, as required in the alternating lattice pairing.

At any good marked place over $p$ where $U_0,e_C$ and the fixed old data are integral, $p\nmid s\,\mathrm N\sigma$, all the $w_T,v_Y$ are integral. One may see this either from good reduction of the fixed rational function away from its poles or by the old zeta addition formulas; no point of $E[\sigma]$ specializes to a nonzero supported pole under these hypotheses. The entire $j_{\sigma,\lambda}-v_OJ$ represents a bounded integral measure on the connected ordinary chart, by the same cancellation of the formal origin pole as in the previous comparison. There are fixed examples with $U_0\ne0$. Take a sufficiently small nonzero complex torsion point $C_0=\Omega/s$ and set $e_{uC_0}=u$ and all other coefficients zero. Then $U_0=6Z(C_0)\ne0$ by the expansion at zero. The bad primes for this fixed nonzero algebraic number form a finite set.

## Precisely two angular modes at each unit index

Take a good rational split $p$ sufficiently large and $\lambda=\pi^m$, $m\ge1$. We may use an auxiliary element $D=t\bar\lambda$ with $D\equiv1\bmod s$ and $t$ from a fixed finite set of nonzero algebraic integers which are units at $p$. Require $\sigma_u=D+s u$ to be prime to $p$ for all $u\in\mu_6$. To obtain such a $t$, choose first a bounded representative of $\bar\lambda^{-1}\bmod s$, and add $s h$ for seven consecutive integers $h$. At $\bar\pi$ each $\sigma_u$ is a unit; at $\pi$ at most six choices of $h$ are forbidden once $p>7$. One may start with representatives and shifts avoiding $t=0$. All $\sigma_u$ are also prime to $s$ and congruent to one modulo $s$. For $p$ outside the divisors of $s^6-1$, the native residues (7) are units whenever $U_0$ is a $p$-unit. At each nonzero $Q\in E[\bar\lambda]$ put $R=[s]^{-1}Q$ and $R_u=[\sigma_u]^{-1}Q=u^{-1}R$.

The exact angular relation is
$$
 \bar\sigma_u F_{\sigma_u}(R_u)
  =\underbrace{s A(R)+(U(R)-U_0)Z(Q)}_{\mathcal C_0}
    +u\,\underbrace{\big(\bar D A(R)+B(R)\big)}_{\mathcal C_1}.      \tag{8}
$$
Indeed in (4) the three terms of the first sum for $b=1$ have $j=0,1,2$. The $j=2$ term disappears since $\sum e_C=0$, and $\sum_C e_C F_2(C)=0$ by oddness of the coefficients and evenness of $F_2$. Thus at $R_u$ they give $u A(R)$ and $\bar\sigma_u^{-1}U(R) Z(Q)$. The $Z(Y-C)$ term gives $\bar\sigma_u^{-1}u B(R)$, and the constant part of (6) subtracts $\bar\sigma_u^{-1}U_0 Z(Q)$. Finally $u\bar\sigma_u=s+\bar D u$, which proves (8).

The zeroth and inverse-first finite unit averages extract the displayed modes individually. Their coefficients are just $\bar\sigma_u/6$ and $u^{-1}\bar\sigma_u/6$. They are integral at $p$ and cost $O_s(\sqrt{\mathrm N\lambda})$ per slot at infinity. The original $Q$ in (8) is unchanged. Consequently this entire operation applies separately to the four reference slots of the actual unit table, with the same source $\beta_{DG}$ in the remaining slot. The common factor $1/\bar\lambda$ converting each side of (8) into its physical Fourier transform is retained. At the marked place the hypothesis $h_p\ge4$ therefore gives integrality of every such fourfold product by the $DJ^j$ identities and the bounded parts in (7). The native residues of the two averaged *source functions* are respectively
$$
 U_0\left(-1-{\bar D^5\over s^6-\bar D^6}\right),\qquad
 U_0\,{s^5\over s^6-\bar D^6}.
$$
For example the second identity follows by averaging $u^{-1}/\bar\sigma_u=(s+\bar D u)^{-1}$. Both residues are units for a fixed $p$-unit $U_0$ since $\bar D\equiv0\bmod\pi$. These are residues before finite sampling, and should not be inferred by taking the Laurent term of an alternative representative of the same finite array.

## The modes of the original rank-two section

Take $s=M$ and $e_C=w_C=\chi(C)/6$ on its full marked orbit including all six rotations, so $U=G$ and $U_0=0$. This case may be read as the difference of the two actual nonzero-residue constructions for a fixed nonzero-central-value array $e^*$ and $e^*+w$, with $s$ any common multiple if needed. In fact such an array exists at $s=M$: some nonzero $C\in E[M]$ away from the smaller rotation orbits has $Z(C)\ne0$. Here is a direct count requiring no old center calculation. If all the points of exact order $M$ had $Z(C)=0$, then $Z(2C)-2Z(C)=y'(C)/(2y(C))$ in the additive parameter, with $y'=3x^2$. The order-$M$ points above a fixed point of order $45$ include three distinct order-$90$ points. Thus the rational function $3x^2/(2y)$ would have the same value on those three for every primitive $45$-point. Translating by a fixed nonzero $T\in E[2]$ gives $3x(P+T)^2/(2y(P+T))=3x(P)^2/(2y(P))$ at far more than eight such points (in each fiber two of the three are exchanged by $T$). The difference has at most eight poles counted with multiplicities, since the original function has degree four. It cannot be identically zero: the residue at $O$ is $-3/2$ while at a nonzero two-torsion point it is $1/2$, in the additive coordinate. This proves the assertion and all exact order $90$ rotation orbits have size six. Alternatively (6) with $U_0=0$ is directly a bounded-source construction.

The complete identifications in the original frame are
$$
 A(R)=-{H(R)\over cM},\qquad
 \mathcal C_0=-{DG(R)\over M}
                    +c^{-1}\sum_C w_C Z(C)\Psi_C(MR),\qquad
 \mathcal C_1=-{\bar D\over cM}H(R)+B(R),                           \tag{9}
$$
where $c\in\{1,-1\}$ is the original finite Gauss sign. To check the first, $\partial_{\bar R}A=G(R)/A_\Lambda$ from $-A_\Lambda\partial_{\bar z}F_2=Z$. On the other hand $\partial_{\bar R}H=-cM G(R)/A_\Lambda$ away from the old points by (4) of the native opposite comparison. Both functions are bounded at those points (the leading nonholomorphic term of $F_2$ is a multiple of $\bar z/z$), and both are odd. Their indicated linear combination is holomorphic with removable singularities and zero constant. Substituting the full native formula for $H$ now gives (9), with all old terms retained.

In the physical transform $\mathcal C_1/\bar\lambda$, the coefficient of $\beta_{DG}$ is $-\chi(\lambda)\bar D/(cM\lambda)$. Since $D=t\bar\lambda$, it is a $p$-unit from a fixed finite set. The factor of $\lambda$ in the true differentiated transform is necessary for this equality. The residual $B$ is a fixed odd meromorphic old function here, since $\sum_C w_C Z(C)=0$. At levels $\lambda\equiv1\bmod M$, the sum in $\mathcal C_0/\bar\lambda$ is precisely $c^{-1}\beta_{B}$, since $w_C Z(C)$ is even in $C$ and the transposition of a zeta translate is the corresponding $\Psi_C(MR)/\bar\lambda$. At other levels the permutation $C\mapsto[\lambda]C$ must be restored in that identification; the formula (9) itself holds at all the stated levels.

Thus the rank-two input gives one rational double-pole mode with every remaining simple-pole coefficient explicit, and one mode containing the same original differentiated input with its unit coefficient. For this input the averaged references themselves have zero native residue. In a nonzero-central-value array (8) both true residues survive but the extra terms depend on that array. Solely applying the six-unit average to the rank-two array does not create a nonzero fourth-order obstruction at a new study prime. No assertion of infinitude for the usual primary group follows from (1)–(9) alone.
