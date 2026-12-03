# R50. Two fixed closed points, at 1 and a primitive fifth root, give an integral local Tate-dual Iwasawa basis

Let $p\equiv7\bmod20$ be a good inert prime, $q=p^2$, $N=q-1$, $k=\mathbf F_q$, $\Phi=\mathbf Q_{p^2}$, $\mathcal O=\mathbf Z_{p^2}$. In the R48 strict frame choose the two geometric closed points $z=1$ over $k$, and $z=\zeta$ over $k_2=\mathbf F_{q^2}$ for any primitive fifth root. The latter has residue degree two since $q=-1\bmod5$. With R48's actual periodic lifts take the two norm-fixed polynomials
$$
        G_1(w)=\beta_1-w,\qquad
        G_\zeta(w)=(\beta_\zeta-w)(\beta_{\zeta^q}-w).
$$
Their R20 $\bar\psi^{-1}$-twisted, tamely projected **second** columns form an integral basis of the free rank-two local Iwasawa module over $\mathcal O[[1+p\mathcal O]]$. No residual nonvanishing for either original $R_d$ is assumed. The same pair of closed points works for every prime in this progression; the coefficient lifts are those of the actual LT endomorphism at that prime.

## Integral readers on the entire first ramified unit module

Set $t=w(P_1)$ and $L_1=\Phi(t)$, so $t^N=p$ and $\sigma_\delta t=\delta t$ for $\delta\in\Delta=\mu_N$. Extend coefficient Frobenius $\phi$ of $\Phi/\mathbf Q_p$ to $L_1$ by fixing $t$. For $m$ define $e_m=N^{-1}\sum_{\delta}\delta^{-m}\sigma_\delta$ on the additive field $L_1$. For $u\in\mathcal O_{L_1}^\times$ let $\log u$ be the usual logarithm on principal units, killing Teichmüller constants. Define
$$
 A(u)=-p t^{-p} e_p(\log u),\qquad
 B(u)=-p\,\phi\bigl(t^{-1}e_1(\log u)\bigr).
$$
Each takes values in $\Phi$ since the indicated eigenspaces are the one-dimensional $\Phi$-lines spanned by $t^p$ and $t$. Both transform under $\sigma_\delta$ by $\delta^p$. These maps are initially $\mathbf Z_p$-linear on completed multiplicative units, and extend $\mathcal O$-linearly on the *external coefficient factor* of the Kummer module. For every unit,
$$
     A,B\in\mathcal O,\qquad A-(1+p)^{-1}B\in p^2\mathcal O.              \tag{1}
$$
In particular the two further readers $A\bmod p$ and
$$
       H(u)=\bigl(A(u)-(1+p)^{-1}B(u)\bigr)/p^2 + A(u)\pmod p             \tag{2}
$$
factor through the genuine unit Kummer module modulo $p$.

To prove (1), successively match each $t$-adic leading coefficient of a principal unit to write it as a converging product of $1-at^r$, $r\ge1$, with $a$ a Teichmüller representative in $\mathcal O$. Such representatives can be chosen successively since the residue field of the totally ramified $L_1/\Phi$ is $k$. The logarithm and both projections are continuous. On such a factor the two negative signs cancel; before $\phi$ their sums are respectively over $r m=b+jN$, $m\ge1,j\ge0$, with $b=p$ and $b=1$, of $p^{j+1}a^m/m$. There are no smaller positive exponents congruent to $b$. All $j\ge2$ terms belong to $p^3\mathcal O$: for $j=2,3$ the integer $b+jN$ is prime to $p$; for $j\ge4$, $m\le b+jN<p^{j-1}$ since $p\ge7$, giving $v_p(m)\le j-2$. This also proves convergence of the projected sums. Modulo $p^2$, for $A$ the only possible terms are $a^p$ for $r=1$ or $pa$ for $r=p$, since $p+N$ is prime to $p$. For $B$ they are $(1+p)a^p$ for $r=1$ and $pa$ for $r=p$: the exponent $q$ has divisors $1,p,q$ and $r=q$ contributes only $p^2$. Here $\phi(a)=a^p$ and $a^q=a$. These congruences give (1) on the full unit group. As $H$ is the reduction of an integral additive homomorphism on *all* units, it vanishes on all $p$th powers, including those with no chosen norm-coherent $p$th root. A $p$th root in $L_1^\times$ of a unit is itself a unit. This proves independence of Kummer representatives.

## Exact residual values on the linear Coleman systems

For any finite residue extension $k_s/k$ and $z\in k_s^\times$, write $\alpha_z=\beta_z^{-1}$, $M_m=\mathrm{Tr}_{B_s/\Phi}(\alpha_z^m)$, and denote by $[z]$ the Teichmüller lift. The fixed polynomial of R48 gives the raw unit $G_z(t)$. Its constant factor $\operatorname{Norm}\beta_z$ has zero projections. The same converging expansions now give
$$
 \begin{aligned}
 A(G_z(t))&=M_p+p^2 M_{N+p}/(N+p)\pmod {p^3},\\
 B(G_z(t))&=\phi(M_q+pM_1)\pmod {p^3}.
 \end{aligned}                                                            \tag{3}
$$
All terms with $j\ge2$ have just been estimated; this calculation before projection also works over $B_s$. The inverse-period relation is $\alpha_z^q=\alpha_{z^q}(1-p\alpha_z^N)$. Write $\alpha_z=[z](1+p\widetilde b_z)$ with $b_z=\widetilde b_z\bmod p$. The relation modulo $p^2$ gives
$$
                       b_z^{\,q}=z^N .
$$
In fact $\alpha_z^q\equiv[z]^q\bmod p^3$ and $\alpha_z^p\equiv[z]^p(1+p^2\widetilde b_z)\bmod p^3$. Coefficient Frobenius on the trace can be calculated by the arithmetic $p$-power Frobenius on the whole unramified field. Its application to $\mathrm{Tr}[z]^q$ gives exactly $\mathrm{Tr}[z]^p$, because $q$ permutes the full trace orbit. Dividing the difference in (3) by $p^2$ now gives, with traces in the residue field,
$$
   A(G_z(t))\bmod p=\mathrm{Tr}(z^p),\qquad
   H(G_z(t))=\mathrm{Tr}\{z^p b_z-z^{p+N}-z^p b_z^p+z^p\}.
$$
Using the $q$-invariance of trace on the first and third terms and $b_z^q=z^N$, let $u=z^N$. This simplifies to
$$
                H(G_z(t))=\mathrm{Tr}\{z^p(u^{p+1}-u-u^{2p}+1)\}.          \tag{4}
$$
In particular $(A,H)(G_1(t))=(1,0)\bmod p$. For the fixed fifth root, $u=\zeta^{q-1}=\zeta^{-2}$ has order five and $u^q=u^{-1}$. Put $B_0(U)=U^{p+1}-U-U^{2p}+1$. Formula (4) at residue degree two is $\zeta^p(B_0(u)+u^p B_0(u^{-1}))$. Since $p=2\bmod5$ its parenthesis reduces to $u^3-u-u^4+1+u^4-u-u^3+u^2=(1-u)^2$. Consequently
$$
                         H(G_\zeta(t))=\zeta^p(1-u)^2\ne0.                 \tag{5}
$$
Degree two is essential in (4); the trace was never normalized by division by its degree.

## The actual tame branch and passage to every depth

In R20 the restrictions of the second columns at augmentation modulo $p$ to $L_1$ are the $\Delta$-averages of the raw units twisted by $\bar\psi^{-1}$. This follows directly by reduction of the twisted norm-compatible family at the first ramified layer, where the twist is trivial on $G_{L_1}$ modulo $p$ and the principal-unit group is trivial in the layer quotient. After removing the fixed basis of the twist, the average on raw units with external $k$-coefficients is $N^{-1}\sum_\delta\sigma_\delta\otimes\delta^{-p}$. Since both maps $A,H$ transform by $\delta^p$, applying them to this average recovers their *unaveraged* values just computed. Neither a factor from a different angular branch nor a field trace of (5) appears. The restriction map on the *bottom* residual cohomology is injective by restriction–corestriction and $[L_1:\Phi]=N$ prime to $p$. In particular the two actual local bottom specializations are linearly independent by (5). The known free local module specializes modulo the maximal ideal $(p,I)$ to this two-dimensional residual local cohomology (R20). Nakayama and the equal ranks prove the asserted integral basis, with determinant a unit. Perfectness of the local Iwasawa–Tate pairing (R23) gives the corresponding two-row integral test at every $p$-adic precision and every augmentation order. For each original $d$ the two columns are exactly the R43 geometric tests by R48. This establishes the fixed choice of the entire dual basis on an infinite progression. Nonvanishing of the original source through its required order still needs an arithmetic comparison.
