# A dyadic CM correspondence preserves the unshifted critical value in every complex embedding and its marked digits in a single positive norm

Let $G,E,K,t,z$ have the [original isogeny-residue normalization](2026-12-13-one-algebraic-residue-on-the-original-cm-isogeny-has-seven-central-digits-and-an-explicit-complex-asymptotic-at-every-embedding.md). Write
$$
                       L_p=\partial^{p-1}G(O)/(p-1)! .
$$
Fix integers $h\ge6$, $A\ge0$. Put $t_h(Z)=\sum_{i=1}^h[t^i]z(t)\,t(Z)^i$, so $t_h(z)=z+O(z^{h+1})$. In particular $t_6=t$. For each sufficiently large split $p=\varpi\bar\varpi$ take the smallest positive dyadic integer $M=2^j$ with $M\ge p^{1/2+(A+1)/h}\log p$, and set $\alpha=\varpi/M$. In the formal completion at $O$ take the unique branch
$$
                    [M]\,Y=[\varpi]Z,\qquad Y(O)=O.
$$
This is an algebraic correspondence defined over $K$, with unique formal solution $Y=[\alpha]Z$. Define
$$
 Y_p=\alpha^p\operatorname{Res}_{Z=O}
              \frac{G(Z)\,dz}{t_h(Y)^p}+\alpha^{p-7}.
$$
There is an integer $D_h>0$, independent of $p$, such that
$$
 \begin{split}
 &Y_p\equiv L_p\pmod{\varpi^{h+1}},\qquad v_{\bar\varpi}(Y_p)=0,\\
 &Y_p/L_p=1+o(p^{-A})\qquad\text{in both complex embeddings},\\
 &N_p=\left|N_{K/\mathbf Q}\!\left(D_h^p M^{p-7}Y_p\right)\right|
                        \quad\text{is a positive rational integer}.   \tag{1}
 \end{split}
$$
All assertions apply separately to either choice of marked $\varpi$. Thus $\min(v_p(N_p),h+1)=\min(v_\varpi(L_p),h+1)$; valuation below four gives finiteness of the [entire usual primary](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md). Before integral scaling the denominator support is fixed, contained in the primes dividing $2D_h$. The norm has
$$
              \frac{\log N_p}{p\log p}
                          =1+\frac{2(A+1)}h+o(1).                     \tag{2}
$$
For fixed relative error exponent $A$ this upper cost approaches one as the prescribed local precision grows.

## The polynomial and the conjugate unit

For any nonzero scalar $\alpha$ the residue before the final adjustment is
$$
        H(\alpha)=[z^{p-1}]G(z)\left(\frac{\alpha z}{t_h(\alpha z)}\right)^p.
$$
It is a polynomial of degree at most $p-7$ in $\alpha$ because $G$ starts in degree six. Its constant is exactly $L_p$. At both study places all its scalar coefficients are integral: coefficients of $t_h(z)/z$ needed here have degree at most $p-7$, hence invariant derivative factorials at most $(p-6)!$, prime to $p$. The positive-degree coefficients of $(z/t_h(z))^p$ through this range are divisible by $p$. Their first possible degree is at least $h$. This shows $H(\alpha)-L_p\in\varpi^{h+1}\mathcal O_\varpi$ for our $\alpha$ and $H(\alpha)\equiv L_p\equiv0\bmod\bar\varpi$ at the opposite place. The latter zero uses the genuine rank-two bound for $L_p$. The added $\alpha^{p-7}$ is a unit at $\bar\varpi$ and vanishes to order at least $h+1$ at $\varpi$.

Away from $2$, the study characteristic and the fixed old places, $[M]^{-1}$ and $[\varpi]$ are integral formal maps with unit derivatives. Since $t_h(Y)/(\alpha t(Z))$ is then integral with constant one, the residue has no denominator there. At the fixed old places away from $2$ the same conclusion with cost $D_h^p$ follows by formal expansion: a fixed denominator clears the coefficients of the polynomial $t_h$ and the coefficients of the fixed rational germ $G(t)$ through order $n$ have cost at most exponential in $n$. At $2$ use the polynomial $H(\alpha)$ and clear $M^{p-7}$. Its coefficients have denominators at $2$ of size at most $2^{O_h(p)}$. Indeed the degree-$i$ coefficients of $G(z)$ and $t_h(z)/z$ have valuations bounded below by $-O_h(i+1)$ by the invariant derivative formula (or convergence on a fixed small formal disk); a reciprocal with constant one and its positive integral powers preserve an additive slope bound after increasing its constant. These arguments give the asserted fixed $D_h$. The two study places already have the displayed integral valuations.

## The unchanged nearest old pole

The primitive conductor-ninety poles of $G$ nearest the complex origin are one orbit $u z_0$, $u\in\mu_6$, with common modulus $\rho>0$. Indeed the old lattice is a homothety of $\mathcal O_K$, its shortest nonzero vectors are its six units, and every such label divided by $90$ is primitive. Fix a circle of radius $R>\rho$ enclosing just these poles and the origin. The residue of $G$ at $uz_0$ is $u$ times its nonzero residue $r_0$ at $z_0$. Thus
$$
                  L_p=-6r_0 z_0^{-p}+O(R^{-p}).
$$
Since $t_h$ has the same order-six equivariance as $t$, its contribution at the six poles to $H(\alpha)$ is exactly $-6r_0(\alpha/t_h(\alpha z_0))^p$. For large $p$ the denominator has just its simple zero at zero on the whole disk of radius $R$. Uniformly there,
$$
          t_h(\alpha z)/(\alpha z)=1+O_{h,R}(|\alpha|^h),\qquad
                        p|\alpha|^h\le p^{-A}(\log p)^{-h}.
$$
The outer circle integral for $H(\alpha)$ is $O(R^{-p}\exp(O(p|\alpha|^h)))$. The relative difference from $L_p$ is consequently $O_{h,R}(p^{-A}(\log p)^{-h}+(\rho/R)^p)$. The added $\alpha^{p-7}$ has relative contribution smaller than any power of $p^{-1}$. The same argument applies after conjugation, with the conjugate primitive old residues. This proves the complex assertion and eventual nonvanishing. Taking both absolute values gives $\log|N_{K/\mathbf Q}Y_p|=O(p)$, and the normalization of $M$ gives (2). The growth estimate for this positive integer does not decide which study primes satisfy the valuation bound.
