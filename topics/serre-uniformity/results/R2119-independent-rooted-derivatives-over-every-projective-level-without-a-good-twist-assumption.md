# Independent rooted derivatives over every projective level without a good-twist assumption

Let $(E,p)$ be any actual non-CM exceptional pair, $p$ sufficiently large, and let $r>p$ have full mod-$r$ image and good reduction, with $r\not\equiv\pm1\bmod p$ and $v_p(r^{p-1}-1)=1$. Write
$$
 n=p+1,\qquad H_{i,N}=\mathbf Q(\mathbf P E[p^i],\mathbf P E[r^N]),
 \qquad l_0=\min\{l\ge2:r^{l-1}\ge p^{10}\}.
$$
Take $N\ge l\ge l_0$ and use the last-edge module $W_l$ reduced modulo $p$ as in [the fixed-distance rank theorem](R2119-exact-rank-and-saturation-for-all-exceptional-prime-vertices-at-a-fixed-distance.md). Choose a generator $P_x$ on each initial $p$-line $x$ and a common primitive root $\zeta$. Transport these through the initial $r^{l-1}$ paths, with the pairing transported as well.

**Theorem.** The $n$ maps on $W_l$ given by [the rooted derivative formula](R2119-one-and-the-same-pointed-modular-unit-for-every-cyclic-derivative.md) for the $P_x$ remain jointly injective as a map from $W_l^{\oplus n}$ into the product of local full residual Kummer cohomologies at $p$ over $H_{i,N}$ for every $i\ge2$. Use the formula with any $1\le m<i$. The images do not depend on $m$ with these normalizations. This includes additive potentially good reduction with no good quadratic twist at $p$.

Here the maps use the actual translated markings, so are defined over the projective field. Indeed a scalar on $E[p^i]$ scales both vectors of each transported frame by the same factor, giving the same marking and translation. We first specify additive lifts of the maps and the possible local restriction kernel.

## 1. Tame fields and the size of the loss under restriction

Use a sufficiently large finite unramified $K_0/\mathbf Q_p$ and put
$$
 t^{p^2-1}=p,\qquad L=K_0(t),\qquad K=K_0(t^{p-1}).
$$
By §1 of [the first cyclic derivative](R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth.md), $E$ has a supersingular good model over $K$, the marked Hasse parameter has valuation at least one with $v(p)=1$, and $K$ contains the projective initial $p$ data and all $r^N$ data. The full $E[p]$ and $\mu_p$ are defined over $L$. In fact each nonzero parameter of $E[p]$ has valuation $1/(p^2-1)$ and its leading coefficient relative to $t$ is a root of $X+cX^{p^2}$ with $c\ne0$. Hensel and an unramified enlargement suffice. The same valuation bound for the Hasse parameter holds after every prime-to-$p$ isogeny by transport of the formal group.

For a last-edge difference let $\lambda_x$ be the additive character over $L$ from the right side of the rooted formula, identifying the coefficient line with $\mathbf F_p$. It descends uniquely to $K$. Indeed an automorphism over $K$ acts on the initial frame by a scalar $a$, on $\zeta$ by $a^2$, and the two effects cancel by the diamond law. The degree $[L:K]$ is prime to $p$. Its restriction to $K_i=K(\mathbf P E[p^i])$ gives the physical derivative in $M$ by the rooted formula and injectivity of prime-to-$p$ restriction. Also
$$
                    H^1(K_i,\mathbf F_p D_r)\longrightarrow H^1(K_i,M)
$$
is injective: $K_i/K$ is a $p$-extension and its absolute index is $n$ times a power of $p$, so it cannot contain $\mu_p$. It will thus suffice to test additive characters by restriction from $L$ to $L_i=LK_i$.

Let $\Gamma=\operatorname{Gal}(L/K_0)$ and write $\vartheta(g)=\overline{g t/t}$, of order $p^2-1$. We use weight $j$ for the character $\vartheta^{(p-1)j}$, with $j$ taken modulo $n$. Put
$$
     B=\ker\left(H^1(L,\mathbf F_p)\to H^1(L_i,\mathbf F_p)\right).
$$
Then
$$
        \dim B\le3,\quad \dim B^\Gamma\le1,\qquad
        B\text{ has no weights }1,-1,n/2.                                  \tag{1}
$$
Indeed by inflation-restriction $B$ is dual to the Frattini quotient of $H=\operatorname{Gal}(L_i/L)$. The successive principal congruence images $V_j$ of $H$ at grades $1\le j<i$ lie in $\mathfrak{sl}_2(\mathbf F_p)$ and are nested by $p$-th powers, since
$(1+p^j A)^p\equiv1+p^{j+1}A\bmod p^{j+2}$. In the Frattini quotient grade $j$ is therefore a quotient of $V_j/V_{j-1}$, with $V_0=0$. The actions are adjoint by the residual inertia, and the sum of these successive factors is a subrepresentation of the adjoint space by prime-to-$p$ semisimplicity. Conjugation by lifts of $\Gamma$ can be computed in inertia by our unramified enlargement. The bound follows for good reduction up to twist because the local projective action then lies in the unramified Cartan on inertia by §1 of [the two-block theorem](R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime.md). The principal image in that case is on the invariant axis.

Otherwise let $\delta$ be the valuation of a minimal discriminant and scale a short equation to good reduction by a factor $z$ with $z^{12}=\Delta$. The good formal parameter is $z(-x/y)$. On leading residues inertia acts by
$$
             \vartheta^h,\qquad h=1-\delta(p^2-1)/12 ,
$$
since on applying $g$ to the point the parameter gains the additional factor $z/gz$. The two residual eigencharacters have exponents $h,ph$, so adjoint weights are $0,\pm h$. The good-model ramification index $12/\gcd(12,\delta)$ is $3,4$ or $6$. For index four $p\equiv-1\bmod4$ and $h\equiv1+n/2\bmod n$. For indices three and six $p\equiv-1\bmod3$ and $h\equiv1\pm n/3\bmod n$. In all cases these give (1) for large $p$.

## 2. A family of logarithmic differentials in the torsion parameter

Use the path construction of §1 of the fixed-distance rank theorem starting at $E$. In particular $r^{l-1}\ge p^{10}$. Fix a special endpoint $Y_0$ and two last lines $C,C'$ with different logarithmic derivatives of $u_r$, possible by [the three logarithmic moments](R2119-auxiliary-logarithmic-moments-and-uniform-detection-in-both-elliptic-residue-discs.md). There are paths with these same final choices, avoiding both reverse edges, whose maps on the special formal groups relative to a reference map have first coefficients $1,b$ in degrees $1,p$ respectively, for every $b\in\mathbf F_{p^2}$. The equality of degrees allows the scalar ambiguity to be removed by sign. Call the resulting siblings $w_b$.

Over a finite residue extension write $k$ for the residue field of $L$. Use the ring
$$
       \mathcal O_L/p=k[t]/(t^{p^2-1}).
$$
All the marked deformation coordinates of the terminal elliptic curves are those of the same constant curve in this ring: on the fine chart the degree-$p$ coefficient of multiplication by $p$ is a local parameter modulo $p$ and has valuation at least one. The last lines lift uniquely. We may use an extra prime-to-$p$ frame to identify each special endpoint with the fixed one. The path maps reduce to the constant special homomorphisms by rigidity (or uniqueness of prime-to-$p$ subgroup lifts on the constant source). The same Hasse argument applies to the source.

Choose a formal coordinate $Z$ on $Y_0$ in which the law is additive in degrees $<p^2$. Indeed over an algebraically closed field formal groups of height two are isomorphic, and the Honda law with logarithm $\sum_{i\ge0} Z^{p^{2i}}/p^i$ has this property. Only finitely many coefficients are needed, so a finite residue extension suffices. Normalize the leading coefficient of $[p]$ to one. The relative special maps of the preceding paragraph are now
$$
                       Z\longmapsto Z+b Z^p\pmod {Z^{p^2}} .
$$
They must be additive to this precision. Equivalently choose the radical endomorphisms in the path argument in this very coordinate, in which all $b$ occur.

On the reference path the transported points have parameters
$$
                  Z_x=a_x t+O(t^2),\qquad
                  Z_x=a_x U(t)+a_x^p V(t),
                                                                            \tag{2}
$$
where the $a_x$ are representatives of the lines in a common multiple of $\mathbf F_{p^2}$ and $U,V$ are independent of $x$. Indeed the first residues are the nonzero solutions of a height-two additive equation as in §1, transported by a common nonzero derivative. With zero included the correspondence is $\mathbf F_p$-linear by truncated additivity, which gives the second expression by solving on a basis. In particular the evaluation along $w_b$ uses $Z_x+b Z_x^p$ and its differential is $d Z_x$.

Let $f(Z)$ be the special unit $V_C/V_{C'}$ as a function of the point near zero, with common factors canceled. Its logarithmic differential after the $e_2$ projection is
$$
      \sum_{j\ge0} c_j Z^{k_j-1}dZ,\qquad k_j=2+(p-1)j,                       \tag{3}
$$
through degrees used below, since multiplication by $a\in\mathbf F_p^\times$ is linear there. We claim
$$
                            c_0\ne0,\qquad c_2=c_0^p .
$$
The leading coefficient of $d\log f$ is a fixed nonzero multiple of
$\sum_{T\in C-\{0\}}x(T)-\sum_{T\in C'-\{0\}}x(T)$ by (2) of the pointed unit test and the double pole of $x(Z)$. This difference is a nonzero multiple of the difference of the two chosen weight-two logarithmic derivatives. Explicitly, in short coordinates at the Tate cusp with the Tate differential, for $C=\mu_r$ the sum is
$$
                  \frac r{12}\big(E_2(q)-rE_2(q^r)\big).
$$
Indeed the constant is $-(r^2-1)/12+(r-1)/12$ by the root-of-unity sum and the remaining series is $2r^2\sum\sigma_1(j)q^{rj}-2r\sum\sigma_1(j)q^j$. This proves the identity on the marked curve by $q$-expansion and reduction, with the same nonzero factor on every line. The second equality follows by Cartier invariance of logarithmic differentials, comparing degrees $1$ and $2p-1$ before projection. Both degrees are retained by $e_2$.

## 3. No nonzero simultaneous relation

Suppose a combination with coefficients $d_x\in\mathbf F_p$ is zero on all siblings after localization and restriction. Over $L$ its additive class for every $w_b$ belongs to $B$. Convert to a multiplicative class by $\zeta$ and take the logarithmic differential modulo $p$. This is well defined on unit classes since $p$-th powers disappear. For general classes one may equivalently use the Laurent logarithmic differential of a uniformizer power times a unit, retaining the valuation term separately. We need only the subspace of unit classes in $\zeta\otimes B$.

By the rooted formula the resulting differentials, up to one fixed nonzero scalar, are
$$
          D_b=\sum_x d_x\sum_{i\ge0}c_i
                      (Z_x+bZ_x^p)^{k_i-1}\,dZ_x .                          \tag{4}
$$
The transported pairing changes $\zeta$ by the same power $r^{l-1}$ for all paths. At $t^{k_j-1}dt$ the weight on additive characters is $j-1$, because the differential has exponent $k_j$ under $\vartheta$ and conversion by $\zeta$ adds $p+1$. The coefficients are well defined for all $0\le j\le p$ since $k_p=p^2-p+2<p^2-1$. In particular (1) applies to each such coefficient. Put $M_j=\sum_x d_x a_x^{k_j}$.

At $j=0$ the coefficient is $c_0 M_0$, necessarily zero by (1). At $j=1$ the coefficient as a function of $b$ is affine with slope $c_0 M_1$. A nonzero slope gives differences spanning dimension two over $\mathbf F_p$, impossible for the invariant weight by (1). Thus $M_1=0$ and also $M_2=M_0^p=0$. By (2) the entire $i=0$ contribution now vanishes, since $Z_x,Z_x^p,dZ_x$ are linear in $a_x,a_x^p$ on this space. The $i=1$ contribution is independent of $b$ since $Z_x^{p^2}=0$.

For $3\le j\le p$ the coefficient of $t^{k_j-1}dt$ in (4) has degree at most $j-2$ in $b$, with coefficient at $b^{j-2}$ equal to
$$
                       {2p-1\choose j-2}c_0^p M_j .                           \tag{5}
$$
Each appearance of $b$ costs $p-1$ in order. Thus only $i=2$ contributes at the top degree and only the first terms of (2) occur there. The binomial is a unit modulo $p$.

If some such $M_j$ is nonzero then so is $M_{j'}$ with $j'=p+3-j$, by Frobenius and $a_x^{p^2-1}$ constant. If $j=j'$, (5) is impossible by the missing weight $n/2$. Otherwise the two coefficients together, as $b$ varies, have differences spanning dimension at least four over $\mathbf F_p$. Indeed each nonconstant degree $1\le d\le p-2$ can be tested independently with an arbitrary value of $\sum_b u_b b^d$ in $\mathbf F_{p^2}$ using $u_b\in\mathbf F_p$ of sum zero. This follows by trace duality: the powers $b^d,b^{pd}$ and $1$ are distinct monomials of degrees below $p^2$, so no nontrivial dual relation is possible. Test the larger of the two degrees first and then the smaller, using triangularity and the nonzero top coefficients. This contradicts $\dim B\le3$.

Thus $M_j=0$ for $0\le j\le p$. The $p+1$ values $a_x^{p-1}$ are distinct, so Vandermonde with coefficients $d_x a_x^2$ gives $d_x=0$ for all $x$.

The auxiliary Galois group acts independently of the projective $p$-tower by the solvability and ramification argument in §2 of the two-block theorem. Each $W_l$ is absolutely irreducible for this prime-to-$p$ group, and distinct $l$ give inequivalent modules. Hence any kernel for the product over all $p$-places would contain a copy specified by one nonzero scalar vector $(d_x)_x$ as above. This proves the joint assertion.
