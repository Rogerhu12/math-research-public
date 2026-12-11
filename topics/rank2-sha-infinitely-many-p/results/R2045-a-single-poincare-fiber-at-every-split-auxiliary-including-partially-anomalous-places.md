# R2045 — A single Poincaré fiber at every split auxiliary including partially anomalous places

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-single-poincare-fiber-at-every-split-auxiliary-including-partially-anomalous-places.md)。以下保留全部证明正文。

# A single Poincaré fiber at every split auxiliary including partially anomalous places

Use the notation and the actual old point and pairing conventions of [the split point derivative](../notes/2026-12-11-the-split-point-derivative-and-the-elliptic-theta-logarithm-in-the-fixed-mordell-weil-pairing.md). Thus $A,B,C$ have coefficients $225,2025,25$, $K=\mathbf Q(\lambda)$ with $\lambda=\sqrt{-3}$, $\mathcal O=\mathcal O_K$, and $P_1=(-6,3), P_2=(6,21)$ on $A$, $Q=(-9,36)$ on $B$. Let $m=p^h$, $p$ sufficiently large, $h\ge1$. At a good split auxiliary $s$, prime to $30p$, impose only
$$
                              m\mid s-1.
$$
Fix $\mathfrak s\mid s$. Put $\alpha=\psi_A(\mathfrak s)$, $\delta=\omega({\rm Fr}_{\mathfrak s})$ and
$$
 M=a_s(C)-\delta-\bar\delta,\qquad M'=a_s(A)-\delta-\bar\delta,\qquad
         D=\bar\delta-\delta\bar\alpha .
$$
In particular
$$
     M=(\alpha-1)D+\delta(s-1),\qquad
                      \alpha\bar D=-D\pmod m .                   \tag{1}
$$
Use the logarithm $\ell_s$ in the chosen order-$(s-1)$ ring class generator $\sigma$ of local Artin symbols from $\mathfrak s$ in arithmetic reciprocity.

## 1. The finite-field reading

Write $\widetilde X_Y$ for the everywhere compact rationalized lift of $X$ in $G_Y$, the multiplicative extension defined by the rigidified Poincaré line $\mathcal P(-,Y)$ of the split point derivative. Only $X,Y$ in the fixed $\mathcal O$-span of $P_1,P_2$ occur. Work outside the fixed denominators. Define
$$
        t(X,Y)=\ell_s\left(
                \operatorname{red}_{\mathfrak s}
                      \big(\widetilde{[(\alpha-1)]X}_{\,Y}\big)
                          \right)\quad\in\mathbf Z/m .          \tag{2}
$$
The reduced first point is zero on $A$ by arithmetic Frobenius. Therefore the argument of the logarithm is directly in the rigidified torus $\mathbf F_s^\times$, with the fixed denominators inverted. In particular this works when the order of the reduced elliptic curve is not invertible modulo $m$. For the variable multiplication by $\alpha-1$ use bilinearity on the fixed span; there are no new denominators.

Let $L(X,Y)\in\mathcal O/m$ be characterized by
$$
         {\rm coeff}_\lambda\big(\beta L(X,Y)\big)=t(\beta X,Y)
                              \quad(\beta\in\mathcal O),
              \qquad N=L(P_1,P_2)-L(P_2,P_1).
$$
The coefficient is in the basis $1,\lambda$, and the two values $\beta=1,\lambda$ suffice. We prove the unrestricted point identity
$$
                 \boxed{\quad D_sW_{B,s}
                           =\bar\xi\, c(p)\,D\,N\,Q\bmod m .\quad} \tag{3}
$$
In particular this includes all intermediate cases in which $\alpha-1$ has positive valuation less than $h$, and all anomalous behavior of $B,C$. In Section 4 we give the consequence for the elliptic theta logarithm, retaining an Euler multiplier where needed.

We will use
$$
               t(X,Y)=-t(\bar\alpha Y,X),\qquad
               L(Y,X)=\alpha\overline{L(X,Y)} .                 \tag{4}
$$
Indeed the push along $(\alpha,\alpha)$ on $\mathcal P$ identifies $\mathcal P(\alpha X,\alpha Y)$ with the $s$-th tensor power of $\mathcal P(X,Y)$, since $\alpha\bar\alpha=s$. All the lifts in this identity agree by uniqueness and preservation of compactness. On reduction it is the relative Frobenius pullback identification with the $s$-th power. Both identifications are uniquely rigidified, and coincide since $\alpha$ reduces to Frobenius and the line extends over the good integral model. The ratio of the two reduced vectors in the common fiber is therefore one, since the initial vector is defined over $\mathbf F_s$. By biextension bilinearity the logarithm of this ratio is
$$
                   t(X,\alpha Y)+t(Y,X)=0.
$$
Moving $\alpha$ by CM adjunction gives (4), including its second equality by applying the first at $\beta Y,X$ and using ${\rm coeff}_\lambda(\bar z)=-{\rm coeff}_\lambda(z)$. The same argument with arbitrary $\beta$ gives $L(\beta X,Y)=\beta L(X,Y)$ and $L(X,\beta Y)=\bar\beta L(X,Y)$. In particular
$$
 \begin{split}
    t(\lambda D X,Y)
       &={\rm Re}\big(D L(X,Y)\big)
         =\tfrac12 D\big(L(X,Y)-L(Y,X)\big),                      \tag{5}
 \end{split}
$$
where ${\rm Re}(z)=(z+\bar z)/2$, using (1) and (4). This is an alternating form even in the anomalous cases. At a nonanomalous $A$-place it gives $D N=2M H_s$ by applying the finite-field torus projection of the split point derivative to (2) and using (1).

## 2. The actual relative lift at a split auxiliary

Use $V=A[m]$, $W=G_Y[m]$, $\varepsilon^2=0$, and the coefficient twist by $1-\varepsilon\ell(g)$ where $\ell$ is the ring class character in the generator $\sigma$, modulo $m$. For one detecting inert $r\equiv-1\bmod120m$, use all data of Sections 1–2 of the split point derivative. Thus $L_s/K$ is the degree $n=p^{v_p(s-1)}$ subextension at $s$, and $F=H_{90r}$ is the lower ring class field, unramified at $s$ and disjoint from $L_s$ by total ramification of $L_s$ there. The mixed $A$ point $S\in A(FL_s)$ is obtained by the usual old sum on the conductor $rs$ paths, applying $D_r$ and summing the prime-to-$p$ part at $s$. We work with fixed prime-to-$p$ denominators cleared if necessary. Write $P=D_r W_{A,r}\in A(F)$. The [adelic coefficient](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md) gives
$$
              P=P_0+mZ,\qquad
     P_0=\xi c(p) R,\qquad R=L_1P_2-L_2P_1,\qquad Z\in A(F),
$$
taking integral lifts in $\mathcal O$ of the coefficients modulo $m$. Here $L_i=L_{r,h}(P_i)$ are the two inert rows. The norm and local reduction formulas in [the original split determinant, (4)–(5)](../notes/2026-12-11-a-split-auxiliary-determinant-and-the-integral-quotient-in-one-free-companion-module.md) give
$$
 \begin{split}
       {\rm N}_{FL_s/F} S
          &=(a_s(C)-\bar\delta\rho-\delta\rho^{-1})P=MP_0+mZ',\\
       Z'&=(a_s(C)-\bar\delta\rho-\delta\rho^{-1})Z,\qquad
                             \rho={\rm Fr}_{\mathfrak s}|F,\\
       {\rm red}\, S&=\frac{s-1}{n}\,\delta\,{\rm Fr}_s^{-1}\,{\rm red}\,P.
 \end{split}                                                       \tag{6}
$$
All reductions here are at a fixed place over $\mathfrak s$, and ${\rm Fr}_s$ denotes the actual Frobenius on the reduced curve. The last equality uses the same étale quotient on each of the $(s-1)/n$ downward lines retained. These two path calculations do not use the active-prime restriction of the original determinant.

Consider the mixed Shapiro class $X\in H^1(K,V_\varepsilon)$ of the split point derivative. Its augmentation is $\kappa(MP_0)$. It is paired with the Kummer class of $\widetilde{[M]P_0}_Y$ in the fiber product $V_\varepsilon\times_V W$, whose global class is unique by $H^0(K,V)=0$. We need the local class of the **pair**, since the two individual classes need not specify it at a place with $H^0(K_{\mathfrak s},V)\ne0$.

Choose lifts $\tau_i$ in inertia over $\mathfrak s$ mapping to $\sigma^i$, $0\le i<n$, fixing $F$. Choose $mH=S$ in the algebraic closure and put $H_i=\tau_i^{-1}H,\ S_i=\tau_i^{-1}S$. For $g\in G_K$, let $a(g)$ be its exponent modulo $n$. Then the induced representative in the group ring has coordinate
$$
           z_i(g)=gH_{i+a(g)}-H_i-Z_{g,i},
           \qquad
             m Z_{g,i}=g S_{i+a(g)}-S_i,\quad Z_{g,i}\in A(FL_s).
                                                                    \tag{7}
$$
Indices are taken modulo $n$. Indeed the element comparing the two translates fixes $L_s$, and $S\bmod m$ is invariant over $L_s$ by the $D_r$ descent. Thus the divisions exist and are unique there by the absence of ring class $p$-torsion. They satisfy the corresponding cocycle rule by uniqueness. Restricting the coordinate at one to $G_{L_s}$ gives the original descended cocycle, confirming the Shapiro convention. The augmentation of (7) is the Kummer cocycle with chosen division
$$
                                  H_*=\sum_i H_i-Z'
$$
of $MP_0$, since $\sum_i Z_{g,i}=(g-1)Z'$ by (6) and uniqueness.

For $g$ in the decomposition group at the chosen place, all $H_i$ have the same reduction. Also $Z_{g,i}=\tau_i^{-1} Z_{g,0}$ by commutativity on $FL_s$ and uniqueness, so all these divisions have the same reduction too. Therefore the $m$-torsion values $z_i(g)$ are **equal**, since reduction is injective on $V$. Consequently
$$
              \sum_i (1+i\varepsilon)z_i(g)=0
                       \quad\text{in }V_\varepsilon
$$
as $m\mid n$ and $m$ is odd. This proves local vanishing on the whole decomposition group, without passing to a further unramified field in cohomology.

The position of the common division $H_*$ is now explicit. Using ${\rm red}\sum_i H_i=(n/m){\rm red}\,S$ and (6),
$$
 {\rm red}\,H_*=
   \frac{s-1}{m}\delta{\rm Fr}_s^{-1}{\rm red}\,P
          -(a_s(C)-\bar\delta{\rm Fr}_s-\delta{\rm Fr}_s^{-1})
                                                       {\rm red}\,Z.
$$
The Frobenius identity
$$
          a_s(C)=\bar\delta{\rm Fr}_s+\delta s\,{\rm Fr}_s^{-1}
$$
as operators on reduced geometric points cancels the entire contribution of $Z$. Since $P_0$ is defined over $K$, this leaves
$$
                      {\rm red}\,H_*=
                   [\delta(s-1)/m]\,{\rm red}\,P_0 .             \tag{8}
$$
Here ${\rm Fr}_s^{-1}$ is the inverse permutation on geometric points. The displayed identity follows from the CM eigenvalue $\bar\delta\alpha$ of $C$ at $\mathfrak s$.

Choose the global division for the $G_Y$ Kummer cocycle above $H_*$, possible since the multiplicative group is divisible over the algebraic closure. At the chosen split place the pair in (7) therefore has zero $V_\varepsilon$ component and a torus cocycle in its second component. By (8), on reduction one may subtract from this division the compact lift of $[\delta(s-1)/m]P_0$ in $G_Y$, making its elliptic coordinate zero. The division is compact there because its $m$-multiple is compact. The original local cocycle takes values in $\mu_m$, on which reduction is injective. Consequently it is the Kummer class of the reduced torus element
$$
        \operatorname{red}\left(
         \widetilde{[M]P_0}_{\,Y}-
               \widetilde{[\delta(s-1)]P_0}_{\,Y}\right)
             =\operatorname{red}\big(\widetilde{[(\alpha-1)D]P_0}_{\,Y}\big).
                                                                    \tag{9}
$$
This uses additive notation in the semiabelian group. It suffices to perform the subtraction after reduction, where the subtracted lift is rational over the residue field. The reduced cocycle is unramified and gives precisely the unit Kummer class by lifting through the prime-to-$s$ power map. Equations (7)–(9) specify the common local trivialization even if there are many local $m$-division points. The same computation with inertia lifts at $\bar{\mathfrak s}$ computes the restriction of the same global pair there by global uniqueness.

## 3. The resulting point derivative

Write $D_s W_{B,s}=u_s Q\bmod m$. The descent of this derivative, the Shapiro singular formula at $r$, and all local calculations in Section 2 of the split point derivative outside the two places over $s$ use no nonanomaly at $s$. Apply the obstruction (5) of that result to the same global pair, with $Y=wP_i$, $w=1,\lambda$. Its local invariant at $r$ is
$$
                         {\rm coeff}_\lambda(wu_s)L_i .
$$
At $\mathfrak s$, (9) gives $-t(D P_0,Y)$. Indeed the boundary of the pair with first component zero is the negative of the character-first cup on its torus cocycle. At the other place use the conjugate lift and reverse the character, so the sum of the two invariants is
$$
 \begin{split}
 -c(p)\big(t(D\xi R,wP_i)-t(D\bar\xi R,\bar w P_i)\big)
      &=-2c(p){\rm coeff}_\lambda(\xi\bar w)t(\lambda D R,P_i)\\
      &=c(p){\rm coeff}_\lambda(\xi\bar w) D N L_i .
 \end{split}
$$
Here (5) accounts for the last equality. Every remaining invariant is zero, including the flat ones at $p$, by the same proof as in the split point derivative. Choosing $L_1$ a unit and applying global reciprocity gives (3). In particular, at an active $s$ with $\alpha\equiv1\bmod m$ and $\delta\ne1$, the coefficient $D$ is a unit. Comparison with the adelic coefficient is consistent with $c(p)(N+2\lambda\Delta_{s,h})=0\bmod m$; one may not cancel $c(p)$ here without further input.

## 4. Clearing a single Euler factor on the theta side

Take the fixed inert character $\eta_0$ of [the split theta logarithm](../notes/2026-12-11-a-single-split-ray-logarithm-with-its-exact-sign-at-every-auxiliary-depth.md), and assume
$$
                 \eta_0({\rm Fr}_{\mathfrak s})\ne1
       \quad\text{or}\quad p\nmid\#A(\mathbf F_s)\#B(\mathbf F_s)\#C(\mathbf F_s).
$$
For the identical $f_A$ and the signed constant $k$ of that source one has
$$
            M'\left(
                \sum_{x\ne0}\ell_s(x) f_A(x)
                     +\frac{c(p)}{2\lambda k}N
               \right)=0\pmod m.                                \tag{10}
$$
In particular this gives the formula without the multiplier when $M'$ is a unit. We verify the character argument without assuming that the $B$ point space over $L_s$ is cyclic.

With $U_s,U'_s$ the two actual $B$ points of the split system over $L_s$, use the same $M_A,M_C$ as in (9) of the split point derivative. We claim the equality on the point module
$$
                       M_C U_s=a_0 k\delta\, M_A U'_s ,
                     \qquad a_0=2\lambda\bar\xi .                \tag{11}
$$
At the trivial character this follows from the zero norm of $U_s$ and zero augmentation of $M_A$. For any nontrivial $\chi$ of the split group take a fixed $\eta_0^j$ satisfying (10) of the split point derivative. This choice is possible under the extra assumption here. The separate point norm multipliers and theta multipliers in that proof are units at the chosen coefficient place. Thus the actual mixed points and theta sums are all nonzero at $\chi\eta_0^j$, and the sign there is determined by reduction exactly as in that proof. This reasoning uses only the fixed $\eta_0^j$ points before taking the split norm, and their primitivity on restriction by absence of ring class $p$-torsion.

For clarity about interpolation when the initial exchanged point might vanish, vary the odd layers at $q$, keeping $\chi$ on the split group fixed. Use the two bounded point evaluations $a_\tau,a'_\tau$ and the two bounded theta readings $E_\chi,D_\chi$ as in Section 3 of the split theta logarithm. Their construction by the trace polynomials and the degree-$s^2$ pullback uses no initial nonvanishing. On the point side, evaluation on the kernel of the $q$-tower and the full $B[q^\infty]$ action detects the Kummer class at every finite character, by the same residual scalar and abelian quotient as in Section 4 of [the mixed line](../notes/2026-12-11-the-single-companion-line-on-mixed-wild-layers-and-its-interpolation-in-each-prime.md). Choose $\tau$ with $a'_\tau$ nonzero at $\eta_0^j$. Thus this series is nonzero, and all sufficiently high odd layers have nonzero exchanged point. The mixed-line argument applies at these layers since it requires only this nonzero projected point and allows the fixed split letter as verified in Section 3 of the split theta logarithm. Hence the squared identity of that section holds for the bounded series. Its sign at $\eta_0^j$ now gives
$$
                  D_\chi a_\tau=a_0 k\delta\, E_\chi a'_\tau .
$$
For every other evaluation $\tau'$, the same identity follows from $a_{\tau'}a'_\tau=a_\tau a'_{\tau'}$ on all sufficiently high odd layers and hence as bounded series. This argument uses no nonvanishing at augmentation. Specializing these cross-multiplied identities at augmentation gives (11) on the $\chi$ projection, by injectivity of the point evaluations there. The two point multipliers at the origin are the same $-(q+1)$, and the two theta multipliers are likewise common and nonzero. This proves (11) on the rational CM point space with the given algebraic coefficients. It holds integrally at $p$ on the completed point group since the scalars there are integral and there is no $p$-torsion.

Apply the cyclic derivative modulo $m$ to (11). On the left the norm of $U_s$ is zero, giving $(\bar\delta\alpha-1)u_s Q$. On the right the augmentation of $M_A$ is zero and the norm of $U'_s$ is $M'Q$, giving
$$
           -a_0 k\delta M'\left(\sum_{x\ne0}\ell_s(x) f_A(x)\right)Q.
$$
The rational point $Q$ remains primitive over $L_s$ by the same torsion argument. Substituting (3) and $(\bar\delta\alpha-1)D=\delta M'\bmod m$ proves (10). The unrestricted assertion (3) retains all auxiliary depths regardless of the Euler multiplier in (10).
