# A period on the original Cartan field for rational cubes with three ramified

Let $E/\mathbf Q$ be non-CM, let $p>37$ be exceptional, and write $K$ for the original nonsplit-Cartan sign field and $D=|\operatorname{disc}K|$. Suppose $3\mid D$ and $J=j(E)=t^3$ with $t\in\mathbf Q$. For each $\epsilon>0$ and all sufficiently large $p$ one has
$$
                    D>p^{4/5-\epsilon}.
$$
Separately, $D\le p^{4/3-\epsilon}$ implies that $J$ is integral. Both statements allow an arbitrary original denominator. There is no hypothesis on the original two-division or four-division field, or on equality to the mod-three normalizer sign. By R15(1.1) the ramification of $3$ forces $p\equiv2\bmod3$. R2055 already excluded $K=\mathbf Q(\sqrt{-3})$ on all rational cubes, and R2004 gives $p^2<44d$ on the $p\equiv1\bmod4$, unequal-sign subcase, where $K=\mathbf Q(\sqrt{-d})$. The assertion here also treats $p\equiv11\bmod12$ and a varying $K$. Constants involving the quadratic class-number lower bound may be ineffective. [R15](../results/R15-ramification-splitting-and-cube-numerator.md). [R2004](../results/R2004-original-Cartan-discriminant-bound-for-all-rational-cubes.md). [R2055](../results/R2055-an-absolute-prime-bound-for-all-original-eisenstein-rational-cubes.md).

## The rational three-marking and the original directed point

On the full arithmetic level $3p$ take $N_{\rm ns}(3)$ and the **directed** nonsplit Cartan $C$ at $p$. The determinant is full. The normalization $X$ of $X_{\rm ns}^+(3)\times_j X_{\rm ns}(p)$ is connected, has width $3p$ at its cusps, and has genus and $j$-degree $O(p^2)$. The first factor has coordinate $t$ with $t^3=j$. There is therefore an actual $x\in X(K)$, with conjugate $wx$ for the $p$-orientation involution $w$ over $\mathbf Q$.

Use weight-two newforms $g$ with trivial central character, finite cuspidal standard type at $3$ (the two-dimensional standard representation through the partition quotient $S_4\longrightarrow S_3$) and principal type $V_\alpha=\operatorname{Ind}(\alpha,\alpha^{-1})$ at $p$, for $\alpha^2\ne1$. Their level is $9p^2$. At $3$ the local normalizer maps to a transposition subgroup of the partition quotient. The line it fixes has nonzero projections to both nontrivial $U_3$ frequencies. These coefficients in the standard model are units away from $2,3$: the transposition exchanges the two $C_3$ eigenlines, and an invariant vector is their sum after a cube-root scaling. At $p$ the physical vector is $C$-fixed and $w$ acts on it by $\alpha(-1)$, as one sees by field conjugation in the norm-form model of the fixed vector. Thus for odd $\alpha$ the image of $x-wx$ is in the actual $\chi_K$-part over $K$. The full arithmetic level realizes the usual rational Hecke systems with multiplicity given by their local invariant spaces. In particular each chosen $g$ requires the central value of $g\chi_K$. Twisting $g$ by the mod-three quadratic character, if it gives a different global system, is a different Hecke summand. We retain the normalizer-invariant line at $3$ on the $\mathbf Q$-model throughout.

## The original torus and the exact sign of the reverse embedding at three

Embed $K$ in the rational quaternion algebra $B$ ramified at $3,\infty$, and choose an optimal embedding of $\mathcal O_K$ into a fixed maximal order $\mathcal O$ there. Local embeddings exist since $3$ ramifies in $K$, and the maximal orders are conjugate: in the model $B=M+Mj_0$, $M=\mathbf Q(\sqrt{-3})$, $j_0^2=-1$, the order $\mathcal O_M+\mathcal O_Mj_0$ is Euclidean of class number one. Its projective unit group has order six. The model $M$ proves the class number assertion; the torus integrated in this proof is $K$.

At $3$ select a faithful character $\xi$ of $\mathbf F_9^\times/\mathbf F_3^\times$ on $\mathcal O_3^\times$ inflated from the residue division order. The integral units of the ramified $K_3$ reduce to $\mathbf F_3^\times$, so this vector can be used in the **trivial-character** torus period. We integrate over the complete idele class quotient; it includes the ideals above $3$. In particular a ramified uniformizer of $K_3$ is not arbitrarily removed from the period. The corresponding JL type is the stated finite cuspidal standard representation. At the inert $p$, choose the vector fixed by the torus of this embedding of $K_p$ in $V_\alpha$. At all other places use the spherical test vector. In the class-number-one definite model the Riesz vector is a sum over $\operatorname{Pic}\mathcal O_K$ and left units, with the corresponding frames transporting $\xi$ and the $p$-fixed vector. There is no class-character weight. Torus units stabilize the local vectors; this includes global units in the exceptional small quadratic fields.

Take integral axes given by the images of $m=\sqrt{-D}$; for conductor $r$, use $rm$. Their norms are $Dr^2$. Coincident oriented embeddings identify their ideal class, up to a bounded unit stabilizer, by the centralizer $K^\times$ and optimality of the local orders. Suppose two terms in a column give *opposite* axes. Write their idele representatives in frames $a_i y=\beta_i k_i$ as in the class-number-one expansion, with $y_3=y_p=1$ and the $3,p$ components of each $k_i$ units. Frame comparison at $3$ then gives a unit $h\in\mathcal O_3^\times$ with $hmh^{-1}=-m$ (with the inverse convention one takes $h^{-1}$). As $v_3(D)=1$, $m$ is a uniformizer of the local quaternion division algebra, and conjugation by $m$ induces $z\mapsto z^3$ on its residue field. The exact characteristic-zero comparison implies
$$
             \bar h/\bar h^3=-1,\qquad \bar h^2=-1.
$$
Thus $\bar h$ represents the unique order-two class in $\mathbf F_9^\times/\mathbf F_3^\times$ and $\xi(h)=-1$. This argument applies to every actual opposite pair in every column, since the auxiliary conductors are prime to $3$. At $p$ the comparison is in the nontrivial coset of the nonsplit torus normalizer, hence acts on the torus-fixed line by $\alpha(-1)$. At the spherical places the scalar is one. Consequently all opposite terms agree for **odd** $\alpha$. There is no need to suppose that an opposite representative exists for every embedding. Each oriented axis has bounded multiplicity and positive mass in the resulting diagonal; opposite pairs can only add to it. This local computation at the ramified place is essential for a real torus character. [Definite order and finite types](../results/R2054-an-absolute-prime-bound-on-the-original-common-cubic-field-branch.md).

## Uniform count over odd principal types

Put $S=\sqrt D$. For every prime $r\nmid 3pD$ the vertical column of conductor $r$ is in the Hecke span of the original vector $W_1$. For an inert prime it is $T_r W_1$ up to the normalization of Haar measure; for a split prime subtract the two horizontal translates of the torus class, which are both $W_1$ because the class character is trivial. At the fixed split vertex the order units act transitively on the $r-1$ remaining lines, with the order-$r$ unit stabilizer. This gives the full class column and allows **all** primes in $[R/2,R]$ not dividing $3pD$. No uniform prime-distribution theorem for splitting in a varying quadratic field is required. The unamplified argument uses $r=s=1$.

For the applications all parameters are polynomial in $p$. The class-number formula for orders and Siegel's quadratic bound give $h_r=Sr\,p^{o(1)}$, with two-sided $p^{o(1)}$ factors and bounded discriminants handled directly. Write $T_0=Drs$. Equal or opposite normalized axes in columns $r,s$ modulo $p$ give $p^2\mid\operatorname{Nrd}(sX_i\mp rX_j)$, hence $p^2\mid 2T_0\mp\operatorname{Trd}(X_i\bar X_j)$. When $4DR^2<p^2$ the trace bound forces *true* parallel axes. Distinct conductors have different optimal multiplier orders, hence no such pairs across their columns. On a single column the contribution of all parallel terms is $\asymp h_r$, positive for odd $\alpha$ by the sign just proved, and independent of that odd $\alpha$.

For the remaining pairs let $m_v$ count a fixed trace residue. The binary-representation bound in the fixed ternary lattice $\mathcal O^0$ gives
$$
                  \sum_v m_v^2\ll p^{o(1)}(T_0+T_0^2/p).
$$
Indeed the norms are $Dr^2,Ds^2$, the integral pairing $t$ lies in $[-2T_0,2T_0]$, and each independent fixed pairing has $\ll p^{o(1)}\max\{u:u^2\mid\gcd(Dr^2,Ds^2,t)\}$ representatives up to bounded unit factors. Sum over the square divisors, and use $O(1+T_0/(pu^2))$ candidates in one residue, $O(1+T_0/u^2)$ in all residues and $u^2\le T_0$. Divisor Cauchy gives the claimed bound. [ELMV, Proposition 3.4](https://ems.press/content/serial-article-files/44237#page=22).

On $\mathrm{PGL}_2(\mathbf F_p)$ the torus projection of the off-diagonal group-algebra element is supported on double cosets of size $\gg p^2$, each determining the pairing residue up to sign. The coefficients are the actual unit phases from $\xi$ and are independent of $\alpha$. The squared normalized group-algebra norm is $\ll p^{-2}\sum m_v^2$. Finite Plancherel and $\dim V_\alpha=p+1$ bound the squared Gram error normalized by the two positive masses, averaged over any odd order family of size $p^{1-o(1)}$, by
$$
                     p^{o(1)}(p^{-1}+DR^2/p^2).
$$
For $r=s=1$, summing over all odd characters gives at most $p^{o(1)}(1+D/p)$ zero columns, including the possible low character. For amplification take all characters of exact order $p-1$, which are odd. When $R/p+DR^3/p^2\le p^{-c}$ for fixed $c>0$, polynomially growing $R$ has $\gg R/\log p$ eligible primes. Summing over pairs shows that the mean squared Hilbert–Schmidt distance to the identity is $o(R/\log p)$, so some type in the orbit has Gram rank $\gg R/\log p$. The Hecke-span description gives at least that many different supporting eigensystems of this exact type. [R2070 §§VII–VIII](../results/R2070-nearly-linear-original-cubic-conductor-window-and-full-rational-height.md). [Varying discriminant, split-prime Hecke columns](2026-12-07-the-bare-two-division-period-for-a-varying-common-cartan-field.md).

A nonzero torus component now gives, by Waldspurger and JL,
$$
                        L(g_K,1)=L(g,1)L(g\chi_K,1)\ne0.
$$
Kato's rank-zero implication applies to $g\chi_K$ and its rational conjugates. Hence the entire corresponding anti-invariant Mordell–Weil summand over $K$ is finite. Analytic nonvanishing is proved on each supporting eigensystem, rather than inferred from the sign. [Kato, Theorems 14.2(2), 14.3 and §15](https://www.numdam.org/item/AST_2004__295__117_0/).

## Integrality and the archimedean obstruction

At a pole $q$ of $J$ one has $q>p+1$, $3p\mid v_q(\operatorname{den}J)$ by the rational cube and R2, and $K$ is unramified there by the original Cartan sign criterion at a potentially multiplicative place. The $3p$-cusp parameter has valuation at least one in an unramified field. For every good odd system the image of $(1-w)(x-c)$ for the specializing cusp $c$ is torsion in the unramified formal kernel, hence zero. The primitive coefficient at three is a unit and $1-w$ acts by two. At $p$ the same physical torus-fixed vector yields, for all these systems at this fixed cusp, the odd Mellin transform of
$$
    F(v)=\sum_{x^2=d+v}\zeta_p^{a x},\qquad
    d\in\mathbf F_p^\times\text{ nonsquare},\quad a\ne0 .
$$
The single-parity finite-place lemma for this bare sum gives at least $c p^{1/3}$ nonzero coefficients of **each** parity. In Gauss coordinates they give $\psi(Ct+B/t)\pm\psi(-Ct-B/t)$; the same dilation identity and the finite Möbius commutator rank lower bound hold for either sign. Thus the upper bound $p^{o(1)}(1+D/p)$ for the missing odd types forbids a pole if $D\le p^{4/3-\epsilon}$. [Two Cartan orientations at a pole](2026-12-07-the-two-cartan-orientations-at-a-pole-for-every-original-quadratic-field.md).

Finally assume $D\le p^{4/5-\epsilon}$ with $0<\epsilon<4/5$, and choose $R=p^{\epsilon/4}\sqrt D$. Then
$$
              DR^3/p^2=D^{5/2}p^{-2+3\epsilon/4}
                        \le p^{-7\epsilon/4},\qquad R/p\le p^{-c_\epsilon}.
$$
Separation $4DR^2<p^2$ follows as well. The large exact order gives $k_0\gg R/\log p$ good systems; at the actual archimedean cusp R2070's conic mean square gives a conjugate $\alpha$ with $|S_\alpha|\gg\sqrt p$, to which the good systems transport by conjugation. Its fixed three-marking coefficient and $1-w$ are nonzero. The short integral source correspondence $T$ of R2062 §§V–VII isolates a good rational image and a visible system at that type, with $\log(2+\|T\|)\ll(p/k_0)\log(2p)$. The number of systems of a fixed type is $O(p)$ by the nebentypus twist down to level $9p$.

The point $T(x-wx)$ is torsion over $K$ and $T(c-wc)$ is torsion over the cyclotomic cusp field. Apply the two good Hecke annihilators of exponent $e=2$ from the bare two-division proof: two distinct Linnik primes $r_i\equiv1\bmod3p$ are obtained by imposing the two different odd classes modulo $4$. The Eichler–Shimura recurrence kills the entire combined torsion at logarithmic cost $O(\log p)$ and does not kill a complex eigensystem. The resulting source Abel–Jacobi integral is a genuine period. The shortest-period bound $\gg (3p)^{-6}$, the visible first term and the polynomial tail bound yield
$$
                   1+\log^+|J|\ll p^2\log^2(2p)/R .
$$
Integrality has already been proved. The original-field comparison R2065(2) gives instead $1+h(J)\gg p^2/(\sqrt D\log^2(2D))$, contradicting the choice of $R$. This proves the claimed exclusion. [Two Hecke annihilators](2026-12-07-the-bare-two-division-period-for-a-varying-common-cartan-field.md). [R2062](../results/R2062-an-absolute-prime-bound-for-the-original-mixed-six-division-plane.md). [R2065(2)](../results/R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md).
