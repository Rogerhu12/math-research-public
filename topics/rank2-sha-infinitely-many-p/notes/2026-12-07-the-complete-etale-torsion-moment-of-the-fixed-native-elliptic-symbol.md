# All finite étale moments of the fixed native elliptic symbol

Let $E=E_0:y^2=x^3+1$, $K=\mathbf Q(\sqrt{-3})$, and fix a number field $F\supset K$ containing the original $f=2\sqrt{-3}\,37$ markings $T$. Use the opposite row $e_T=w_j(T)^{-1}$ for $j=1,3$. Write $Z$ for the class $\mathcal Z_j$ of the [fixed-symbol calculation](2026-12-07-the-fixed-symbol-and-all-depth-iterated-integrals-in-the-native-horizontal-digit.md), and retain its common denominator $d$ for the orders of the marks. The character coefficient ring is external; at an inert prime it may be taken as $\mathcal O_K\otimes\mathbf Z_p$. Galois acts trivially on this coefficient factor. After the descent proved there, this is the specified CM component of a nonzero rational-curve class on $E_{37^j}$.

Let $p>5$ be inert in $K$, unramified in $F$, and prime to $df$ and the excluded fixed denominators. For $h\ge1$ put $n=p^h,\ L_h=F(E[n])$. Write $\delta_n$ for the Kummer map on scalars modulo $n$. A prime-to-$p$ point $-n^{-1}T$ here means the unique such point of $E[f]$ sent by $[n]$ to $-T$. Up to the single sign of the geometric Kummer identification with $\operatorname{Pic}^0(E)[n]$, the odd étale class of the fixed $Z$ satisfies
$$
 \operatorname{res}_{L_h/F}\operatorname{cl}_n(Z)
   =\ \pm\sum_T e_T\sum_{Q\in E[n]}
       \delta_n\!\left(x(-n^{-1}T+Q)\right)\otimes Q
       \quad\text{in }H^1(L_h,E[n](1))\otimes\mathcal O_{K,p}.       \tag{1}
$$
Every summand uses the original elliptic group law. No argument is a zero or pole of $x$, since its $37$-component is primitive.

## Removing the torsion ambiguity in the motivic comparison

Over $L_h$, for every $A$ with $nA=-T$ choose $g_A$ with divisor $dn[A]-dn[O]$ and unit leading coefficient one. The rational motivic identity $n Z_n=Z$ is (4) of the fixed-symbol calculation, with
$$
                n Z_n=\frac1d\sum_T e_T
                            \sum_{nA=-T}\{g_A,x/x(A)\}.
$$
Both sides are integral at $p$ in the unramified weight-two motivic group: their only denominators outside the characters divide $d$, and the tame-symbol check works over the $p$-local coefficient ring. In particular the factor $1-\omega^{-1}$ used at $\pm(0,1)$ is a unit. For clarity $H_M^2(E,\mathbf Z(2))$ identifies with the unramified Milnor $K_2$ in the function field by localization, since $H_M^0(k(A),\mathbf Z(1))=0$. Project both sides to the odd part under $[-1]$; the two sums themselves are odd over the $p$-local ring by reindexing and the leading normalization (root-of-unity factors of order dividing $6$ vanish there after tensoring).

Their difference can only be $p$-primary torsion after localization, and is fixed by the subgroup $\Delta_0=\mathbf F_{p^2}^{\times}$ of $\operatorname{Gal}(L_h/F)$ acting via Teichmüller scalars on the division points. This subgroup exists compatibly for all $h$: at a place over $p$ the supersingular CM formal group is Lubin–Tate for the unramified quadratic field, and extension by the fixed unramified $F_v$ preserves its surjective inertia action. The weight-two motivic Bockstein and the norm-residue comparison in degree one give a surjection
$$
            H^1_{\mathrm{\acute et}}(E_{L_h},\mu_p^{\otimes2})
                          \longrightarrow H_M^2(E_{L_h},\mathbf Z(2))[p].
$$
The odd part of the group on the left injects into the geometric $H^1$: the kernel from $H^1(L_h,\mu_p^{\otimes2})$ is even. On the geometric group $E[p](1)$ the two weights of $a\in\Delta_0$ are $aN(a)$ and $a^pN(a)$. Neither is trivial for these primes. Taking $\Delta_0$ invariants is exact since its order is a $p$-unit. There is therefore no invariant odd $p$-torsion, hence no invariant odd element of order a power of $p$. The rational equality above holds integrally at $p$ on this row, at every $h$.

## Computing the class and the primitive shell

In the multiplicative tensor of functions one has
$$
 \sum_T e_T\sum_{nA=-T}[g_A]=n\sum_T e_T[g_T(nP)].
$$
Their divisors agree. In the parameter $-x/y$ at $O$, the extra constant on the right comes from the linear coefficient $n$ of $[n]$ and is independent of $T$, so the zero sum of $e_T$ removes it. Expanding the second entries $x/x(A)$, the term with common second entry $x$ thus vanishes modulo $n$. It remains to evaluate $-d^{-1}\sum_{T,A}e_T\{g_A,x(A)\}$. The class of $g_A$ is unramified as a $\mu_n$-torsor on the curve since its divisor is divisible by $n$. In geometric $H^1(E_{\bar F},\mu_n)=\operatorname{Pic}^0(E_{\bar F})[n]$ it corresponds up to convention to $d[A]-d[O]$, hence to $dQ$ for $A=-n^{-1}T+Q$. Its arithmetic constant part is even and gives no odd cup product with a base scalar. The odd part of $H^2_{\mathrm{\acute et}}(E_{L_h},\mu_n^{\otimes2})$ identifies by Hochschild–Serre with $H^1(L_h,E[n](1))$: the geometric degree zero and degree two rows are even. This yields (1). Restriction uniquely determines the class over $F$. Indeed the Galois group is abelian by CM and contains a central $a\in\Delta_0$ with $aN(a)-1$ invertible on $E[n]$; for example choose a lift of a generator. Sah's lemma kills the inflation and transgression groups in degrees one and two.

Let $S_h^{\rm prim}$ denote the right side of (1), with the same sign and with only points $Q$ of exact order $p^h$. Then
$$
                  S_h^{\rm prim}=(1-p e(p))\,
                      \operatorname{res}_{L_h/F}\operatorname{cl}_n(Z).
                                                                         \tag{2}
$$
For $h=1$ only the zero $Q$ was omitted. For $h>1$ reindex the imprimitive terms by $T'=p^{-1}T$, which changes their weight by $e(p)$. For $Q\in E[n/p]$, the tensor $Q\otimes\delta_n(u)$ equals the image of $Q\otimes\delta_{n/p}(u)$ under the natural inclusion $E[n/p](1)\hookrightarrow E[n](1)$. To see this choose a lift $\widetilde Q$ with $p\widetilde Q=Q$ and compatible bases of the Tate twist: the tensor on the left is $p\widetilde Q\otimes\delta_n(u)$, independent of the lift and determined by the reduction of $\delta_n(u)$ modulo $n/p$. The inclusion after coefficient reduction multiplies the fixed class by $p$. The imprimitive part of (1) is therefore $p e(p)$ times the whole class, proving (2). At inert rational $p$, $e(p)=-1$: its bad old components are the sign at $\sqrt{-3}$ and the trivial dyadic value, while the two split factors above $37$ cancel on rational units. Here the factor in (2) is $1+p$.

To compare literally to theta units, use multiplicative tensor notation and normalize the primitive $u(P)$ of the fixed-symbol calculation by $u(O)=1$. One has
$$
               [u(P)]=-\tfrac13\sum_T e_T[x(P+T)] .
$$
This follows from $\operatorname{div}(x)=[R]+[-R]-2[O]$, which acts by $-3$ on the native marked divisor. The normalization also agrees since $x(T)=x(-T)$ and the weights are odd. Replacing $-p^{-h}T$ in (1) by $T$ introduces exactly the phase $e(-p^h)$. If $u_5$ is the genuine $5$-smoothed theta row normalized at $O$, its multiplicative form is $[u_5(P)]=25[u(P)]+[u(5P)]$. In the primitive $Q$-sum the second term contributes $5^{-1}$ times the first unsmoothed moment, by reindexing $Q$. Consequently
$$
 \sum_{\operatorname{ord}(Q)=p^h}\delta_n(u_5(Q))\otimes Q
 =\ \pm\frac{(25+1/5)(1+p)}{3 e(-p^h)}\,
                  \operatorname{res}_{L_h/F}\operatorname{cl}_n(Z).    \tag{3}
$$
A reversal of the fixed original theta-unit convention changes the common sign. The $x$-formula (1) and the smoothing normalization above specify the row and all units. In particular the class of this specific motivic symbol has been calculated without identifying Deninger's distinguished generator merely by a matching complex regulator. The shape is consistent with [Kings, Theorem 4.2.9 and Corollary 5.1.3](https://arxiv.org/abs/math/0003113).

In the underlying unit lattice, the positive linear $Q$ in (3) selects weights $a^{-1},a^{-p}$ on the tame inertia orbit. The fixed rank-two criterion of R1250 instead uses weights $a,a^p$ there. Tensoring a primitive $Q$ by the inverse of the primitive cyclotomic vector $\langle Q,\sqrt{-3}Q\rangle$ changes its weight from $a$ to $a/N(a)$; it changes the motivic twist as well. More explicitly, writing $\iota$ for the geometric Lubin–Tate embedding, $c$ for local conjugation and $\varepsilon=\iota\iota^c$, the analytic reflection $t\mapsto\varepsilon/t^c$ preserves each of the two central characters $\iota,\iota^c$. It sends the positive twist $t=\iota\varepsilon$ to $(\iota^c)^{-1}$, rather than to the center. Equation (3) does not implement the missing norm twist or establish the required valuation on the R1250 row.
