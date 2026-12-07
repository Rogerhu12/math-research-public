# Leading terms of the two native logarithms on the supersingular Drinfeld component

Use the original good inert setup, the primitive order-$p$ point $Q$, $k=\mathbf F_{p^2}$, $M=p^2-1$, $r=2,3$ on $E_{506},E_{-506}$, and [the two complete unit symbols](2026-12-07-the-two-native-tame-symbols-on-every-igusa-component-and-the-exact-cyclic-cofactor.md). In the strict Lubin–Tate coordinate $Y$ put $\pi=Y_Q$, so $\pi^M=p$. Set
$$
 d=(r+1)(p-1)+1=rp+(p-r),\qquad C=[Y^{d-1}]D\log\Phi(Y).
$$
Then $C$ is a unit at every sufficiently large good inert prime, by [the genuine cyclic quotient calculation](2026-12-07-the-original-normal-contact-on-every-cyclic-inert-isogeny-shell.md).

For an $\mathbf F_p$-linear labeling $\alpha:k\to E[p]$ and $c\in W(k)$ take the integral scalar coordinate
$$
 V_c(\alpha)=\prod_{v\in k^\times}\Phi(\alpha(v))^{
             \mathrm{Tr}_{W(k)/\mathbf Z_p}(c[v]^{-1})/M}.
$$
Powers here are the convergent binomial powers of principal units near the supersingular marked point. These two $\mathbf Z_p$ coordinates, for any integral trace-dual basis, recover both external coefficient embeddings of the original tame symbol. Write $z_v=Y_{\alpha(v)}/\pi$ on the finite part of the supersingular Drinfeld component. On that component their reductions take the form $\bar z_v=A v+B v^p$. Then
$$
 \frac{\log V_c(\alpha)}{\pi^d}\equiv
  \frac{\bar C}{d}\left(\bar c A^{rp}B^{p-r}+
                  \bar c^p A^{p-r}B^{rp}\right)\pmod\pi .                 \tag{1}
$$
The congruence includes integrality of the quotient. The same formula holds for $(V_c-1)/\pi^d$.

In particular this specializes on the original characteristic-zero CM elliptic curve to **each** of its full bases. For $\alpha(v)=[h(v)]Q$, $h(v)=A v+B v^p$ with $A,B\in k$, the pair of leading terms vanishes exactly for the normalizer bases $A B=0$. When $AB\ne0$, at least one of the two integral scalar coordinates has valuation exactly $d/M$. The assertion only involves the original functions evaluated on that same $E[p]$. A basis outside the normalizer uses a different permutation of the entire tame character in comparison with the actual CM Galois action.

## A finite integral expansion

First work directly at the original curve, where $z_v=[h(v)]$ exactly. Introduce an auxiliary formal variable $H$, and before setting $H=\pi$ form the integral product
$$
 \prod_{v\ne0}\Phi_{\rm CM}(H z_v)^{
             \mathrm{Tr}(c[v]^{-1})/M}\in\mathcal O[[H]] .
$$
Use its *formal* logarithm only through degree $d$. For each rational Teichmüller unit $a\in\mu_{p-1}$ one has $z_{av}=[a]z_v$; the exponent is rescaled by $[a]^{-1}$. Thus the formal log retains only degrees $n\equiv1\bmod p-1$. Its linear coefficient is zero because the original CM mass vanishes.

In the strict coordinate the invariant logarithm is $Y+O(Y^{p^2})$, by comparing its first terms under $[-p]Y=Y^{p^2}-pY$. Therefore for our entire range $n\le d$, the coefficient of $Y^n$ in $\log\Phi_{\rm CM}$ is $[Y^{n-1}]D\log\Phi/n$. For $n=1+j(p-1)$, $1\le j\le r$, its numerator belongs to $p\mathcal O$ by the cyclic quotient calculation. Only $n=p$ has a denominator divisible by $p$. The true opposite window of [the complete Selmer bound](../results/R1262-the-entire-selmer-determinant-and-both-integral-native-coefficient-windows.md) gives the classical $f_{p-1}\in p^s\mathcal O$, $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)\ge2$. Through degree $p-1$ the strict $D\log\Phi$ and classical expansions coincide. So the divided coefficient at $n=p$ still belongs to $p\mathcal O$. For $n=d$ the coefficient is $C/d$, a unit.

In exponentiating back through degree $d$, the smallest possible positive degree is $p$, so the factorial denominators needed are at most $\lfloor d/p\rfloor!$, prime to $p$. Terms involving any of the indicated $p$-divisible coefficients disappear modulo $\pi^{d+1}$ after evaluating $H=\pi$, because $M>d$. Terms above $d$ have integral coefficients in the original binomial product, including the full tail. It follows that $(V_c-1)/\pi^d$ reduces to
$$
 \frac{\bar C}{Md}\sum_{v\ne0}
   (\bar c v^{-1}+\bar c^p v^{-p})(A v+Bv^p)^d .                          \tag{2}
$$
Here and in (1) all residue-field integer scalars have their literal images. For the first character, the term with $j$ factors $Bv^p$ survives only if $j\equiv-(r+1)\bmod p+1$. Since the two base-$p$ digits of $d$ are $r,p-r$, Lucas's theorem allows exactly $j=p-r$ in that residue class with a nonzero binomial coefficient. Indeed the other possible $j=p-r+k(p+1)\le d$ have $1\le k\le r-1$, and their units digit is $p-r+k>p-r$. For the second character use $j\mapsto d-j$ and interchange $v$ with $v^p$; its only term has $j=rp$. Both binomial coefficients reduce to $1$, and the sum of $1$ over $k^\times$ cancels $M$. This proves (1) for the actual CM fibers. Since $d/M>1/(p-1)$, the convergent $p$-adic logarithm of this **whole product** has the same leading term as the product minus one. Using a high-degree tail of the separate logarithms without this bounded-product argument would require additional estimates.

## The full supersingular component

We explain why the same calculation applies before evaluating at the canonical point. Extend the CM coordinate to the framed one-dimensional deformation, taking the original canonical section as $u=0$. Apply the integral $\mu_{p-1}$ idempotent to its power series coordinate to arrange that $[a]Y=[a]Y$ for rational Teichmüller multipliers (the left notation means formal multiplication). This keeps its restriction to the CM section. The universal $[-p]$-series then has the form
$$
 [-p]_uY=Y^{p^2}-pY+uY^p L(Y,u),\qquad L(0,0)\in\mathcal O^\times .
$$
Indeed the difference vanishes at $u=0$, the linear coefficient is always $-p$, and all exponents are $1\bmod p-1$. In characteristic $p$ the coefficient at $Y^p$ is a unit multiple of the Hasse invariant (factor the $p$-series into relative Frobenius and Verschiebung). Its simple supersingular zero gives the asserted unit. The local semistable model on the smooth affine part of the exceptional component has scaled universal division coordinates $Y_{\alpha(v)}/\pi$ regular, with reductions linear in $v$ over $\mathbf F_p$, since the linear terms of the formal group law are additive. The equation of that component is a nonzero constant value of the Moore determinant of two reduced coordinates, equivalently $A^{p+1}-B^{p+1}=c_0\ne0$ after the fixed change of basis. These facts follow directly from [Edixhoven–Parent, §2.2 and (15)–(18)](https://websites.math.leidenuniv.nl/edixhoven/publications/2021/xpnonsplit_model_documenta.pdf); changing the integral division coordinate by a unit linear coefficient only rescales the special coordinates.

At every affine component point some $z_v$ is invertible, by the determinant equation. Substituting $Y=\pi z_v$ in the displayed $[-p]$-series gives $u\in\pi^{p^2-p}$ in the local chart. In particular all integral coefficients of the original marked function agree with their CM values modulo $\pi^{p^2-p}$. The original tame sections extend uniquely, and the rigidification at $O$ extends with them. Since $d+1\le p^2-p$, this change does not affect the bounded product computed above. The exact rational multiplication identity $z_{av}=[a]z_v$ holds in the family. Hence the entire proof of (2) also works on this chart and proves (1).

The two separate residual functions obtained using two trace coordinates are proportional to $A^{rp}B^{p-r}$ and $A^{p-r}B^{rp}$. Their differentials on this component have orders $p-r-1$ and $(r+1)p$ respectively at its canonical point $B=0$, where $A$ is a unit and $B$ is a uniformizer. This follows from $A^p dA=B^p dB$. Both differentials and values are generically nonzero. The true CM evaluation is at the exceptional axes, where the whole leading pair vanishes. In particular the $p(p-1)$ choices of full basis cannot all be used as zeros of either fixed leading polynomial on the basis orbit.
