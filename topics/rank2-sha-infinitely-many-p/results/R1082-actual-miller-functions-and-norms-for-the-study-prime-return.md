# Actual Miller functions and cyclic norm equations for the study-prime return

**会话核验：2026-11-30。** 承接[同一个原Picard杯](R1082-one-kato-norm-lift-and-the-canonical-original-picard-cup.md)。P在本文为原曲线上的真实点；Y_i必须是既定Kato类的Kummer代表。根核Miller根与Weil配对符号、含进位的循环范数余链、p′转移只在差余圈上使用，以及全局负valuation的唯一消去。

Use (V1)–(V4), with $P$ now the residual Kummer class of an actual $P\in E(\mathbf Q)$ strictly divisible by $p$ at the specified study place. The compact local conditions and the fixed set $S$ are those of (V2). One may enlarge the fixed exceptional set of study primes to remove all local $p$-torsion at the fixed places of bad reduction; the local division point is then unique there and at the supersingular place. Put $H=KL\mathbf Q(E[p])$; its degree is prime to $p$. The formulas below allow additional finite places in intermediate calculations and remove them by the specified negative valuation adjustment.

**X1. The two genuine Kummer coordinates of $P$.** Over $H$ choose a basis $T_1,T_2$ of $E[p]$ with $e_p(T_1,T_2)=\zeta$. For each $T$ choose a degree-zero divisor $D_T$ representing its class in the Jacobian $E$, and a function $f_T$ with divisor $pD_T$. Evaluate on a degree-zero divisor $D_P$ representing $P$, moving supports to make each expression defined, and set
$$
        X_1=f_{T_2}(D_P)^{-1},\qquad X_2=f_{T_1}(D_P).
$$
In the coordinate $\mu_p=\langle\zeta\rangle$ their Kummer cocycles give the respective coordinates $x_1,x_2$ of the original point class. To verify the sign, take $pR=P$, a divisor $D_R$ of class $R$, and $\operatorname{div}g_R=D_P-pD_R$. The expression $g_R(D_T)f_T(D_R)$ is an actual $p$th root of $f_T(D_P)$ by Weil reciprocity. If $R$ is changed to $R+S$ by Galois, write $D_{R+S}=D_R+D_S+\operatorname{div}l$. Then $g_{R+S}/g_R=f_S^{-1}l^{-p}$ up to constant, where $\operatorname{div}f_S=pD_S$. Hence the ratio of the roots is $f_T(D_S)/f_S(D_T)=e_p(T,S)$ in the divisor convention used here. Since $D_T$ has degree zero all multiplicative constants drop. Arbitrary movements of the divisors change these normalized functions by Kummer coboundaries.

Trivialize $\lambda$ over $H$ and choose exact Kummer representatives $Y_i\in H^\times$ for the two coordinates $y_i$ of the actual rank-zero Kato class $\bar z_2$. This prescription uses the Kato class itself; the $Y_i$ are not free test units. In these frames its ordered Weil cup with $P$ is $y_1\smile x_2-y_2\smile x_1$, where the signs on the scalar products are those of $e_p(T_1,T_2)$.

**X2. Global cyclic norms giving an explicit primitive.** For each of $(i,j)=(1,2),(2,1)$, the cyclic algebra $(X_j,Y_i)_p$ vanishes in $\operatorname{Br}(H)$. At every prime over $S$ the point class is locally zero. Away from $S$ both residual classes restrict to unramified classes and their cup vanishes by the $p$-cohomological dimension one of the residue field. The archimedean places give zero. Global reciprocity for the Brauer group and the cyclic algebra norm criterion therefore give an actual $\eta_{ij}\in H_j^\times$ satisfying
$$
 H_j=H(X_j^{1/p}),\qquad N_{H_j/H}\eta_{ij}=Y_i
$$
when $x_j\ne0$. Include the zero primitive for a vanishing $x_j$ after choosing its root in $H$. If $x_j\ne0$, specify $\sigma(X_j^{1/p})=\zeta X_j^{1/p}$, let $b^p=Y_i$, and set
$$
 w=\prod_{t=0}^{p-1}(\sigma^t\eta_{ij})^t,\quad s^p=w,\qquad
 N_a\eta=\prod_{t=0}^{a-1}\sigma^t\eta\quad(0\le a<p).
$$
One has $\sigma w/w=\eta_{ij}^p/Y_i$. For $g\in G_H$ and the integer representative $a=x_j(g)$ the element
$$
 \zeta^{K_{ij}(g)}
 =\frac{g(s)}{s}\frac{b^a}{N_a\eta_{ij}}
$$
lies in $\mu_p$. Direct multiplication gives $dK_{ij}=y_i\smile x_j$ in additive cochains. Indeed letting $a'=x_j(g')$ gives the factor $\zeta^{a'y_i(g)}$ when $g$ acts on $b^{a'}$. For $a+a'\ge p$ the extra $Y_i$ is canceled exactly by $N_p\eta_{ij}=Y_i$. This is an equality of cochains including the carry. Thus $K_{12}-K_{21}$ is a true primitive of $\bar z_2\smile P$ over $H$, with the actual two Miller functions and both Kato coordinates retained.

**X3. Transfer, finite support and local evaluation.** Normalize this explicit primitive down to (V2) as follows. There exists a primitive $t^0$ over $G_{\mathbf Q,S}$ by the global $\Sha^2(\mu_p\lambda)=0$ statement proved in (V2) for that set of places (precisely the kernel of localization there is zero). On $G_H$ take the difference $k=(K_{12}-K_{21})-\operatorname{res} t^0$ in the chosen frames, with coboundary corrections if the linear cocycles have been changed to the chosen Kummer representatives. This is a degree-one cocycle with the original torus coefficient $\mu_p\lambda$; inflate to the absolute groups when extra finite primes occur. The cochain
$$
       t^0+[H:\mathbf Q]^{-1}\operatorname{cor}_{H/\mathbf Q} k
$$
has the required differential and has, modulo coboundaries, the transferred difference from any other such base primitive. The dependence on the chosen $t^0$ cancels by $\operatorname{cor}\operatorname{res}=[H:\mathbf Q]$ on $H^1$. Equivalently take the averaged lifts in the affine space of splittings of the central two-step torsor; the formula above specifies descent without a cochain-level assertion of $\operatorname{cor}\operatorname{res}$ on an arbitrary primitive.

Only finitely many extra places ramify in the expressions for $X,Y,\eta,s$. Outside $S$, any extra inertia in the rational primitive equals that of a torus class, because $t^0$ is unramified there. The negative valuation components over $L$ at those primes are prescribed: over inert rational places they vanish and over a split pair they are opposite. The exact $S$-unit valuation sequence, $p\nmid h_L$, and the prime-to-$p$ order of the global units of $L$ allow removal of all these valuations simultaneously, preserving unramifiedness at all other extra places. This step is global. Equivalently choose a divisor lifting the required negative valuations, principalize its $h_L$th multiple and invert $h_L$ modulo $p$, then apply the negative projector. At the fixed places in $S$ away from $p$ one next sets the remaining local torus classes to zero as in (V2); one can do both valuation adjustments at once. At a split fixed $v$ discard the finitely many study primes dividing $v-1$; at the ramified study place the negative valuation component is zero. The normalized result defines exactly the same local $b(P)$ as (V3). The adjustments have not changed either the global Kato class or $P_c$ or their original local conditions.

Concretely, at $p$ use the actual point $R_p\in E(\mathbf Q_p)$ with $pR_p=P$. Formula (X1) specifies roots by $g_{R_p}(D_T)f_T(D_{R_p})$, up to the same tensor frames, and therefore gives the required local trivialization $i_p$ of $P$. After the transfer and the finite-place adjustment, the local center $[t_p+\bar z_{2,p}\smile i_p]$ is the class of a negative local unit modulo $p$th powers over $L_p$. Its logarithmic coefficient divided by $\sqrt{-627p}$ gives the original study-prime pairing with the exact reciprocity and degree-two normalization of (V4). Choosing different norm solutions or roots changes the unnormalized primitive by a torus cocycle, removed by the same global normalization. The formula solves the norm and cochain lifting problem and reduces the specified value to actual global norm solutions. It does not supply a nonzero value of this logarithmic coefficient, nor an automatic lift in any new usual Selmer cone.


## Standard arithmetic input checked

The local norm criterion and the cyclic local-to-global norm theorem used in X2 are the class-field-theoretic statements in J. S. Milne, [Class Field Theory](https://www.jmilne.org/math/CourseNotes/CFT.pdf), Chapter III §4 and Chapter VIII Theorem 3.1. The explicit central cochain, its carry cancellation and its normalization are proved above; the norm theorem supplies existence of the actual norm solutions, not the nonvanishing of the final elliptic study-prime reading.
