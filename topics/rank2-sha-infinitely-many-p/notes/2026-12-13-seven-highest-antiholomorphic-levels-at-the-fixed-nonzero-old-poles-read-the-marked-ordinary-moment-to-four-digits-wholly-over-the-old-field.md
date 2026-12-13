# Seven highest antiholomorphic levels at the fixed nonzero old poles read the marked ordinary moment to four digits wholly over the old field

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $p=\pi\bar\pi$ be large ordinary, $e=p-1$, and $a_p=p+1-\#E(\mathbf F_p)$. Use the [opposite Fourier companion](2026-12-13-the-exact-opposite-tame-first-derivative-and-a-two-dimensional-fourier-reciprocity-law-for-the-original-ordinary-source.md) $B$ of the original $D=\partial G$ and write $m=v_\lambda M_G(p)$ for the original marked positive-weight moment. On the $\pi$-line at its étale place $\lambda^c$ one has $v_{\lambda^c}(\bar\pi B_\omega)=m$. All valuations below have $v(p)=1$. We give a formula confined to the fixed old coefficient field and then remove all evaluations on the new torsion from its calculation.

Fix $h\ge2$, with $p$ sufficiently large in terms of $h$. Define rational coefficients by
$$
  \sum_{\ell=1}^h d_{\ell,h}X^{\ell-1}
        =\sum_{k=0}^{h-1}{1/e-1\choose k}(X-1)^k .
$$
They are $p$-integral. For $q_\ell=\ell e$ put
$$
 \begin{aligned}
 W(U)&=-\bar\pi E_1^*(U),\\
 S_\ell&=\sum_{U\in E[\pi]\setminus O}W(U)^{q_\ell-1}\bar\pi B(U),\\
 \mathscr L_h&=\sum_{\ell=1}^h d_{\ell,h}\,a_p^{h-\ell}S_\ell .
 \end{aligned}                                                        \tag{1}
$$
Then
$$
                    \min(v_{\lambda^c}\mathscr L_h,h)=\min(m,h).      \tag{2}
$$
For the four-digit test the following bounded old-field expression suffices. Let $F_\ell=(E_1^*)^{q_\ell-1}B$. For a principal-part pair $(a,j)$ with $a>0$, let $b_{\ell,a,j}^{(\pi)}$ denote the constant term at $O$ of the corresponding characteristic-zero projection of $F_\ell$, with its old pole labels permuted by multiplication by $\pi$. The [old principal-part splitting](2026-12-13-the-entire-old-principal-part-spectrum-and-a-unit-on-every-fixed-positive-etale-moment-of-the-original-first-derivative-in-its-unit-class.md) specifies the constant uniquely. At fixed $p,\ell$ the field required is fixed independently of $p,\ell$: expansions of $E_1^*$ at the old points and the old function $B$ are defined over one fixed number field, as are the principal-part splittings by a fixed old isogeny. The permutation depends only on $\pi$ at the old modulus. One may replace $S_\ell$ modulo $\bar\pi^h$ by
$$
 (-1)^{q_\ell-1}
       \sum_{k=0}^{h+\ell-2}
       \ \sum_{1\le a\le\max(2,k-6)}
                \bar\pi^k\pi^a b_{\ell,a,q_\ell-k}^{(\pi)} .          \tag{3}
$$
Absent components count as zero. In particular for $h=4$ the four weights require only $0\le k\le6$ and $a=1,2$. All retained principal parts occur at nonzero old torsion points, since no pole at the origin survives for $k\le6$. Their normalized linear combination in (1) has valuation at least four whenever the entire usual primary is infinite. The input involves neither a primitive division-point label nor an unknown local differential period.

## Recovering the actual finite character to fixed depth

By the [additive étale coordinate](2026-12-13-a-fixed-finite-set-of-rational-torsion-translates-gives-an-exact-connected-tame-leading-term-and-an-opposite-etale-unit-at-every-large-split-prime.md), every $W(U)$ is integral, and $W([a]T)\equiv aW(T)$ with $W(T)$ a unit. These torsion values are algebraic and Galois equivariant: the completed zeta at a torsion point is given by the rational chord formulas with a rational integer denominator. Arithmetic residue Frobenius fixes the old model and sends $\widetilde T$ to $[a_p]\widetilde T$. Indeed Frobenius satisfies its degree-two characteristic polynomial on the geometric étale $p$-line and there is invertible. Thus $\widetilde{W(T)}^p=a_p\widetilde{W(T)}$ and $W(T)^e\equiv a_p$. The scalar $a_p$ is a $p$-unit.

Choose the unique local unit $Z\equiv W(T)$ such that $Z^e=a_p$. For each $a\ne0$, the unit $w=W([a]T)/Z$ reduces to $a\in\mathbf F_p^\times$. At $\lambda^c$ the character $\omega(a)$ is its **inverse** Teichmüller lift. Exactly
$$
                    \omega(a)=w^{e-1}(w^e)^{1/e-1},
$$
where the fractional power is the binomial branch on $1+p\mathcal O$. All quantities used here belong to an unramified local field: at $\bar\pi$ the points in the $\pi$-kernel are étale and the displayed choice of $Z$ is obtained by simple Hensel lifting there. Reduction of the binomial through degree $h-1$ is valid modulo $\bar\pi^h$. Also $\bar\pi B([a]T)$ is integral individually. In fact the [explicit formula for $B$](2026-12-13-the-exact-opposite-tame-first-derivative-and-a-two-dimensional-fourier-reciprocity-law-for-the-original-ordinary-source.md) gives
$$
                     B=f E_1^*G+R,\qquad f=90,
$$
where $R$ is a fixed elliptic rational function: use $E_1^*(fX)-fE_1^*(X)=Z_f(X)$. Its old poles avoid the étale points. Multiplying the summed character formula by $Z^{he-1}$ now gives exactly $\mathscr L_h$ modulo $\bar\pi^h$, since $Z^{(h-\ell)e}=a_p^{h-\ell}$. The multiplying scalar is a unit; (2) follows.

## A uniform denominator for all old spectral constants

In the expansions of $F_\ell=f(E_1^*)^{q_\ell}G+(E_1^*)^{q_\ell-1}R$ the antiholomorphic degrees are $0\le j\le q_\ell$. The fixed $G$ vanishes to order six at $O$ and $R$ to order at least five there. For $R$, this follows also from its unit weight $-1$, regularity at $O$, and the explicit Fourier formula for $B$. Both old functions have poles of order at most two and only at the old torsion. Thus for a given $j=q_\ell-k$ the largest possible holomorphic pole order is $\max(2,k-6)$, and over all $j$ it is at most $d=q_\ell-6$ for $p$ large. Constants are a separate weight denoted by $(a,j)=(1,-1)$.

For every occurring pair, including constants, its projected constant term and the same term with the old labels permuted have valuations at least $-\ell$. To prove this, include also a dummy weight $(a,j)=(0,0)$ to control the origin in evaluating the projectors. Every label, including the dummy and the norm, satisfies $a+j\le q_\ell+2$, by the joint pole-order bound above.

Work in the $p$-adic coefficient space of the finitely many characteristic-zero spectral components at this $p$. For $\delta\equiv1\bmod f$ prime to $p$, $I_\delta$ acts on pair $(a,j)$ as $\delta^a\bar\delta^{-j}$. CRT makes $(\delta,\bar\delta)$ dense in $\mathbf Z_p^\times\times\mathbf Z_p^\times$ at this place. On this finite-dimensional space the operators have limits at all such pairs by their diagonal formula. Choose $g$ primitive modulo $p^2$. The limiting operators at $(g,1)$ and $(1,g)$ have eigenvalues $g^a$ and $g^{-j}$, respectively.

For a target pair first exclude all pairs outside its residue block modulo $e$. For each such pair use a coordinate whose eigenvalue differs by a unit at the target and multiply the corresponding Lagrange factor. This stage has integral coefficients and value one at the target. Inside its block write $a=a_0+es$ and $j=j_0+et$ with $0\le a_0<e$ and $-1\le j_0<e-1$. All actual indices have $s,t\ge0$ and
$$
             s+t\le n=\left\lfloor\frac{q_\ell+2-a_0-j_0}{e}\right\rfloor
                           \le \ell .
$$
Use the full triangle $s+t\le n$, filling absent pairs with zero target values. The scaled coordinates $x_s=(g^{a_0+es}-g^{a_0})/p$ and $y_t=(g^{-j_0-et}-g^{-j_0})/p$ are integral, with distinct residues along each coordinate for $p$ sufficiently large. The products $\prod_{i<s}(X-x_i)\prod_{k<t}(Y-y_k)$ for $s+t\le n$ interpolate arbitrary integral data on this triangle over the valuation ring: in order of increasing total degree their evaluation matrix is triangular with unit diagonal. Choose the delta datum at the target. This gives a polynomial of total degree at most $n$. After returning to the two unscaled operators its denominator is at most $p^n$, since each variable substitution costs a single $p$. Multiplication by the integral first-stage factors produces the exact projector onto the target. For every actual target its value at the dummy $(0,0)$ is zero, so the sum of its operator coefficients is zero.

Approximate the limiting operators by actual traces $I_\delta$ using CRT, keeping these polynomial coefficients fixed. The constant coefficient at $O$ of each trace is the same possibly nonintegral contribution $\mathrm{CT}_O F_\ell$ plus integral terms: the other preimages are nonzero prime-to-$p$ torsion disjoint from all old poles, and their completed zeta values are integral by the chord calculation in the [moving inverse-character formula](2026-12-13-two-integral-auxiliary-isogeny-projectors-reach-the-moving-inverse-character-and-identify-its-precise-first-digit-with-the-adjacent-old-hecke-value.md). This applies to products of the approximating traces, including the identity. The common contribution disappears because the coefficients sum to zero. Multiplication by $p^n$ gives integral readings, also in the limit. To permute the old slots first apply $I_\kappa$ with $\kappa\equiv\pi\bmod f$ prime to $p$ and divide the result on the selected component by its unit eigenvalue. The same argument applies because $\delta\kappa$ stays prime to the old modulus and $p$. Thus for the actual block the sharper bound is
$$
                  v_{\lambda^c} b_{\ell,a,j}^{(\pi)}\ \ge -n.          \tag{4}
$$

## Removing the new fiber

The exact first-kernel sum is
$$
 S_\ell=(-1)^{q_\ell-1}\bar\pi^{q_\ell}
                  (\mathrm{CT}_O I_\pi F_\ell-\mathrm{CT}_O F_\ell).
$$
The second constant term is the sum of the projected ones and so also satisfies (4). Its scaled contribution vanishes to depth $h$ for large $p$; so does the scaled norm action on the constant component. For $(a,j)$ the first term is $\pi^a\bar\pi^{q_\ell-j} b_{\ell,a,j}^{(\pi)}$. By (4) it vanishes to the required depth when $k=q_\ell-j\ge h+\ell$. At $k=h+\ell-1\ge2$, all possible $a$ are fixed bounded positive integers and $j_0=e-k$. Hence $a_0+j_0>2$ for large $p$, giving $n\le\ell-1$ in this last block, so that level too vanishes. The remaining pole-order bound gives (3). This proves (1)–(3) using only finitely many old spectral coefficients at any fixed precision; their weights still grow with $p$. No upper bound below four for the valuation of their total at infinitely many primes follows here.
