# The full original tame class as an unweighted Miller norm over one fixed coefficient field

Take $d=137,219$, $E=E_d$, $K=\mathbf Q(i)$, and a sufficiently large good split study prime $p=\mathfrak p\bar{\mathfrak p}$. Choose the place at which $E[\mathfrak p^\infty]$ is connected and $E[\bar{\mathfrak p}^\infty]$ is étale. Set $M=p^n,\ m=M^2$, with $n\ge1$. This construction applies to **every** original R64 conductor $q=-1\bmod1244$ of exact depth $M\parallel q+1$. There is no local-generator condition on Frobenius at $p$.

There is one fixed global field $B=B_{d,p,n}$ and one fixed rational Miller function (over an explicit cyclic extension $B'/B$) for the whole $q$-family. An unweighted field norm, denoted $\mathcal V_q$, is the image of a unique class $\xi_q\in B^\times/B^{\times M}$ by inclusion of roots of unity and extension of fields. Its order is precisely that of the **global** rational single-star class $b_{q,n}$, including when its local ordinary reading at $p$ vanishes. In particular a non-$m$-th-power norm gives finiteness of the ordinary, usual $\Sha(E/\mathbf Q)[p^\infty]$. This is an identification of the complete class. Horizontal nonvanishing of these norms is still required.

**A fixed torsion point with additive conjugates.** Take a primitive generator $R\in E[\bar{\mathfrak p}^{\,2n}]$ as an order-$m$ cyclic group, put $B'=K(R)$, and choose $\sigma\in\operatorname{Gal}(B'/K)$ acting by $1+M$ on $R$. This automorphism exists for large good $p$: for the CM character of $E$, principal Gaussian generators $a\equiv1$ modulo its fixed conductor give the actual scalar $a$ (or its conjugate on the opposite axis), and prescribing a unit residue at $\bar{\mathfrak p}^{\,2n}$ is compatible by CRT. The action on $R$ is faithful by the definition of $B'$. Thus $B=(B')^{\langle\sigma\rangle}$ has $[B':B]=M$. The point $T=[M]R\in E[M](B)$ is primitive on its étale axis, and
$$
                    \sigma^jR=R+jT\quad\text{in }E[m].                   \tag{1}
$$
Both fields are unramified at $\mathfrak p$ by étaleness and good reduction. At any old bad prime inertia on the prime-to-residue-characteristic Tate module of this potentially good fixed CM elliptic curve has bounded order independent of $p,n$ (pass to a fixed finite good-reduction extension). Hence the $p$-extension $B'/B$ is unramified there for all sufficiently large $p$. Its only possible ramified prime downstairs over $K$ is $\bar{\mathfrak p}$.

**The actual partial trace.** Let $L=L_{q,M}$ and $s$ be the Gaussian ring-class quotient and a generator from R64. Write $y=\sum_{v\mapsto0}Y_q(v)\in E(L)$ for its unrotated zero-coordinate positive partial star, including all old marks. In particular $Y_q(v)$ is evaluated via the single signed morphism $\Phi_d$ of the canonical-lift result, using $h_+$, $\tau$, the entire old test and any fixed clearing factor. Use the group sum as an actual point, choosing the original cleared maps. Its norm $N_sy$ is torsion of order prime to $p$: $T_q=0$ gives torsion and $E(L)[p]=0$ (or take its norm, a point of $E(K)$). Put
$$
                    P_q=\Delta_sy=\sum_{j=0}^{M-1}j s^j y .
$$
Its Kummer image modulo $M$ descends from $L$ to a unique $\tilde b_q\in H^1(K,E[M])$. Indeed $(s-1)P_q=My-N_sy$ and all $p$-prime torsion is uniquely $M$-divisible in the torsion group; inflation–restriction applies with $E[M](L)=0$. Under the actual real rephasing $y'=[\gamma]s^k y$ of R59/R64, the restriction of the rational $b_{q,n}$ is $[i\gamma]\tilde b_q$. This identity is read modulo $M$: rotation does not affect the derivative, and the fixed Gaussian norm is prime to $p$. Inessential fixed clearing multiples are also units. Reflection acts by $-1$ modulo $M$ on $\Delta_sy'$, since $c y'=y'$ in the free group and $csc=s^{-1}$. Equivalently the rational class $b_{q,n}$ is reflection-invariant after the $[i]$. Thus the two CM components $\tilde b_q^{\mathfrak p},\tilde b_q^{\bar{\mathfrak p}}$ have the same order, by conjugation and the indicated invertible Gaussian multipliers. Their common order is that of $b_{q,n}$; restriction from $\mathbf Q$ to $K$ is injective on this odd torsion.

Let $F=B'L$, and let $D=F^{\langle(s,\sigma)\rangle}$ where $(s,\sigma)$ denotes the simultaneous chosen actions on $L,B'$. Their intersection over $K$ is trivial: $L/K$ is cyclic and totally ramified at $q$, whereas $B'/K$ is unramified there. Thus $[F:D]=[D:B]=M$. Moreover $F/D$ is everywhere unramified. At $q$ the inertia in $F/B$ is on the $L$-axis, and at $\bar{\mathfrak p}$ on the $B'$-axis. Each has trivial intersection with the diagonal subgroup. All remaining places are unramified in the two relative factors; the fields are totally imaginary. All places of $F$ over $\mathfrak p$ are unramified over $K_{\mathfrak p}=\mathbf Q_p$. In particular $\mu_p(F)=1$, and also $E[\mathfrak p](F)=0$ since a nonzero point of the height-one connected group cannot be rational over an unramified $p$-adic extension.

**Fixed rational-function evaluation and the norm.** For $P\in E(k)$, $U\in E[m](k)$ over a field of characteristic zero, write
$$
 [U,P]_{m,k}=e_m(U,\delta_m P)\in H^1(k,\mu_m)=k^\times/k^{\times m}.
$$
Use the Weil-pairing convention given by translating a division function in its argument. Choose $f_R\in B'(E)^\times$ with divisor $m(R)-m(O)$; it exists since $mR=O$. Choose an auxiliary $A\in E(K)$ so neither $A$ nor $P+A$ is in $\{O,R\}$. Then a representative of $[R,P]_{m,F}$ is
$$
                         g_R(P)=f_R(P+A)/f_R(A).                         \tag{2}
$$
Indeed $[m]^*((R)-(O))$ is principal. Choose a function $g$ for it defined over $B'$ (scalar descent), so $f_R\circ[m]=c g^m$. In evaluating the divisor $(P+A)-(A)$ the scalar cancels. Translating $g$ by $m$-torsion gives the Weil character, so the Kummer cocycle of the quotient is $e_m(R,\delta_m P)$. Other choices of degree-zero representative give the same class by Weil reciprocity. One can fix a nontorsion $A\in E(\mathbf Q)$; for evaluating individual children of a nonconstant fixed $\Phi_d$ the two forbidden fibres then exclude only finitely many $q$, by distinct new CM conductors. At any exceptional evaluation use an admissible translated divisor. This also deals with a coincidence for the partial sum $y$ itself.

Define the unweighted multiplicative norm class
$$
                 \mathcal V_q=\operatorname{Norm}_{F/D}[R,y]_{m,F}
                         \quad\in D^\times/D^{\times m}.                 \tag{3}
$$
It can be obtained directly from the original individual children using the **same** $g_R\circ\Phi_d$ for the entire $q$-family. In the full old/new field adjoined to $F$, $[R,y]$ is the product $\prod_{v\mapsto0}g_R(Y_q(v))$ modulo $m$-th powers by bilinearity of the elliptic Kummer map. Include all multiplicities. If one does not choose a literal Galois-stable product representative over $F$, take its field norm down to $F$ and raise to the inverse of this extension degree modulo $m$. This is valid since the remaining new cofactor is prime to $p$ by exact depth and all further old indices are fixed and prime to $p$. Then apply the ordinary field norm (3). Formula (2) evaluated on $y$ gives the same construction without entering that auxiliary field.

After restriction to $F$, (1) and functorial bilinearity give
$$
 \mathcal V_q\big|_F
  =\prod_{j=0}^{M-1}[R+jT,s^j y]_{m,F}
  =[R,N_s y]_{m,F}[T,P_q]_{m,F}=[T,P_q]_{m,F}.                         \tag{4}
$$
The first factor is one by the prime-to-$p$ norm torsion. Set
$$
             \xi_q=e_M(T,\tilde b_q^{\mathfrak p}|_B)
                       \in B^\times/B^{\times M}.                        \tag{5}
$$
Since $T$ is primitive, pairing with it identifies $E[\mathfrak p^n]$ with $\mu_M$ over $B$. For $W\in E[m]$ the exact compatibility of the pairings is
$e_m(MR,W)=e_M(MR,MW)$, with the latter root of unity included into $\mu_m$. Multiplication by $M$ on $\delta_mP_q$ gives $\delta_MP_q$. Thus (4) is the image of (5) in $H^1(F,\mu_m)$. In multiplicative coordinates we obtain the exact global identity
$$
              \boxed{\ \mathcal V_q=\xi_q^{\,M}\big|_D
                       \quad\text{in }D^\times/D^{\times M^2}.\ }        \tag{6}
$$
Indeed restriction from $D$ to $F$ on $H^1(\mu_m)$ is injective by $\mu_m(F)=1$ and inflation–restriction. Restriction from $B$ to $F$ on $H^1(\mu_M)$ is injective by the same argument; the injection $\mu_M\hookrightarrow\mu_m$ induces an injection on $H^1(F,-)$ since its quotient has no $F$-invariants. Also restriction of the original $\mathfrak p$-component from $K$ to $B$ is injective: $B/K$ is abelian and $E[\mathfrak p^n](B)=0$, as above. These injectivities establish uniqueness in the fixed field $B$ and the complete order statement
$$
                  \operatorname{ord}\mathcal V_q=\operatorname{ord}\xi_q
                                  =\operatorname{ord} b_{q,n}.           \tag{7}
$$
In particular no full local-generator hypothesis on $\mathfrak p$ at $q$ has been used. The test is whether the displayed norm is an $M^2$-th power in $D$; being the $M$-th power of the specified base-field class is automatic.

**Usual conditions and the ordinary local reading.** The possible nonunit valuations of (5) modulo $M$ are confined to a set in $B$ fixed independently of $q$: take all primes over $p$ and the fixed old bad primes. Away from the support this is the ordinary finite Kummer condition of R64, hence unramified at good residue characteristic different from $p$. Such a class in $H^1(\mu_M)$ has valuation a multiple of $M$. At $q$ itself the one-star class also has zero singular part at this full depth: the all-depth physical finite–singular parent calculation of [R64](R64-all-tame-depths-and-one-bounded-original-angular-tensor.md) sends it to the Kummer value of the fixed negative empty star, which is torsion of fixed prime-to-$p$ order by the original empty Gross–Zagier calculation in [R63](R63-the-physical-finite-singular-map-and-original-mordell-weil-bivector.md), commit `8358e0390855cd1762a2e29cc35d664789de6547`. Indeed the original positive central factor has sign $+1$, vanishes, and thus has order at least two; its product with the negative factor has first derivative zero. The complete fixed old test therefore has height zero. This is the empty toric point, not the rank-one rational generator of the negative donor curve. R64, commit `14e09f28f89efd3743832bfac1b78100b65f3e37`, proves the parent formula at every $M$, with coefficient $(q+1)/M$; applying it to the fixed torsion parent gives zero Kummer class at every precision. Its finite value is zero as well. In the totally ramified degree-$M$ extension the reduction of $P_q$ is $\sum j$ times that of $y$, and $M\mid M(M-1)/2$. An unramified class is unchanged on the residue field under this restriction. Consequently (5) belongs to the fixed finite virtual-unit group $\{x\in B^\times/B^{\times M}: v(x)=0\bmod M\text{ outside the fixed set}\}$. At the place of $K$ over $\bar{\mathfrak p}$ the usual local condition for $\tilde b_q$ on the **$\mathfrak p$-axis** is already zero: $E(\mathbf F_p)$ is prime to $p$ by nonanomaly, and the formal $p$-completion is entirely on the other CM axis. Thus a nontrivial local signal at that opposite place is not a consequence of the ramification of the tag.

At the place $\mathfrak p$, when the R66 full-local-generator condition holds, let $O_n$ be the ring of integers of the degree-$M$ unramified completion of $L$. The $p$-completion of $E(O_n)$ is formal, by nonanomaly. Its connected Kummer image on restriction to the unramified completion of $F$ retains the full order: the formal logarithm identifies the formal groups with $pO_n$ and $pO_F$, and $O_n\subset O_F$ is $p$-saturated. A possible new étale torsion component in the larger finite residue extension cannot divide a connected point, by the two integral CM idempotents on the $p$-completions. The connected torsion pairs perfectly with primitive étale $R$, and the local inclusions of roots of unity on $H^1$ are injective in these unramified fields. Hence the local order of (3) at the corresponding place of $D$ is exactly the R66 order of $\operatorname{Tr}V_q\bmod M$. Formula (7) keeps the global information in all cases. The fact that $F/D$ is unramified and the restriction to virtual units do not give a value of (3) outside the $M^2$-th powers.


**In fact an everywhere virtual unit.** The fixed set above can be removed after enlarging the fixed exceptional set of study primes. At every old bad place $v\nmid p$, the compact group $E(K_v)$ is an extension of an open pro-$\ell$ group by a fixed finite group. For all sufficiently large $p$, multiplication by $M$ is therefore onto, so the original usual Kummer class is zero there. At the study place $\mathfrak p$, the good model and its integral CM idempotents give the connected finite flat factor $E[\mathfrak p^n]$. Over $O_{B_w}$, the primitive étale point $T$ identifies this factor with $\mu_M$ by the perfect finite flat Weil pairing. The Kummer class of an integral point comes from the finite flat Kummer sequence, so its paired image belongs to
$$
 H^1_{\mathrm{fppf}}(O_{B_w},\mu_M)
       =O_{B_w}^{\times}/O_{B_w}^{\times M}.
$$
At the opposite study place the selected axis is zero, as proved above; away from $p$, the old places and $q$, the good usual condition is unramified. Thus for every finite prime $w$ of $B$, $v_w(\xi_q)=0\bmod M$. Any representative has ideal $(\xi_q)=\mathfrak a_q^M$ and determines a class in $\mathrm{Cl}(B)[M]$. The kernel of this ideal-class map is $O_B^\times/O_B^{\times M}$. Neither its unit component nor its ideal-class component has yet been proved nonzero for the required original stars.
