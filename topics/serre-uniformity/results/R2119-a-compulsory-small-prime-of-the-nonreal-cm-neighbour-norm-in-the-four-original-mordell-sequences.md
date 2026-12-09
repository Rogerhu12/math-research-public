# A compulsory small prime of the nonreal CM neighbour norm in the four original Mordell sequences

Write $d=19,43,67,163$, $k=\mathbf Q(\sqrt{-d})$, $K_0=\mathbf Q(\zeta)$, $\zeta^2+\zeta+1=0$, and $\pi=\sqrt{-3}=1+2\zeta$. Use $M=M_d:y^2=x^3+(3d)^3$ and its distinguished generator $G=G_d$ in [R1337](R1337-original-CM-generators-of-four-Mordell-sequences.md). Suppose $B_r(G)=Z^p>1$ for primes $r,p$ in the original [R1336 reconstruction range](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md). Put $\delta\in\{\pm1\}$ equal to $r\bmod3$ and set

$$
     V_r=\frac{r^2+\delta r+1}{3},\qquad X=1+(r/p)^2.

$$
For $r>3$ one has $V_r>1$. There is an effective constant $C_d$ such that

$$
             \min\{\log\log p,\ \log P^-(V_r)\}\le C_d X,               \tag{1}

$$
where $P^-$ denotes the smallest prime factor. In particular **for each fixed $D$, every sufficiently large genuine pair with $r\le Dp$ has a prime $\ell$ from a fixed finite set dividing $V_r$**. Every possible $\ell$ is $1\bmod6$ and the prime 3 has already been divided out. In the remaining doubly inert branch one must have such a prime divisor of $(r^2-r+1)/3$, without any hypothesis on the order of $G\bmod p$, the size of one denominator prime, or the number of primes dividing $Z$. If $V_r$ is prime, (1) gives $r\gg_d p\sqrt{\log\log p}$ for large $p,r$: in the alternative $\log V_r\ll_d X$, use $V_r\asymp r^2$ and $r^2\gg_d p$ from $B_r=Z^p>1$. For fixed $D$, §3 further forces a bounded nontrivial full small part and a different prime factor of size at least a constant times $\log p$, and excludes every prime-power value in that window.

[R1418](R1418-original-nonreal-CM-neighbour-and-high-order-scalar-primes.md) already supplies true scalar contacts of total mass $\gg r^2$ where the reduction order of $G$ divides $3V_r$ and exceeds $r^{2-o(1)}$ in the fixed-exponent sense of that theorem. Here the conclusion is a compulsory **small divisor of the index polynomial $V_r$ itself**. We shall also obtain a finite-value test when that small part is nontrivial.

## 1. An ordinary relative norm on the actual curve

Let $c^2=(3d)^3$, with $c\in kK_0$, so either of the automorphisms flipping exactly one of $\sqrt{-d},\sqrt{-3}$ negates $c$. Write

$$
 T=(0,c),\qquad w(P)=\frac{y(P)-c}{y(P)+c},\qquad
 \beta=(r-\delta\zeta)/\pi\in\mathbf Z[\zeta].

$$
Then $\ker[\pi]=\{O,T,-T\}$, $\operatorname{div} w=3(T)-3(-T)$, and $N\beta=V_r$. The trace $\beta+\bar\beta=-\delta$ gives $(\beta,\bar\beta)=1$. In particular $V_r$ is prime to 3 (also directly $r^2+\delta r+1\equiv3\bmod9$); it is odd. Any inert Eisenstein prime dividing $V_r$ would divide both $\beta,\bar\beta$. This proves the assertion on its prime divisors.

For any nonzero $\alpha\mid\beta$, introduce the following element of **the reference field $k$**:

$$
     R_\alpha=N_{kK_0/k}\big(w([\alpha]G)\big)
                =\frac{w([\alpha]G)}{w([\bar\alpha]G)}.
\tag{2}

$$
The automorphism over $k$ conjugates $\alpha$ and negates $c$. Conjugation on $k$ negates $c$ while fixing $K_0$, so $R_\alpha\bar R_\alpha=1$. These fractions have nonzero finite values since all the indicated points are nontorsion. In particular $R_1=1$.

We claim there is an effective $C_d$ for which $W=\exp(C_dX)$ has the following property. Factor any divisor $\alpha=\gamma u$ in $\mathbf Z[\zeta]$, with $N(u)$ supported entirely on primes $>W$. Then

$$
                         R_\alpha\equiv \pm R_\gamma^{(u\bmod\pi)}
                                            \pmod {p\mathcal O_k}.    \tag{3}

$$
The exponent $u\bmod\pi$ means its sign $+1$ or $-1$ in $\mathbf F_3^\times$. Each element being reduced is a unit at the inert prime of $k$ above $p$. All valuations and all comparisons here use the same two fixed conjugations in (2).

Only a rational prime $q$ split in $k$ contributes to a divisor in (2), by norm one. Such $q$ is different from $2,3,d,p$. If at a place of $kK_0$ the value $w([\alpha]G)$ is a nonunit, then $[\alpha]\bar G$ is $T$ or $-T$, so $[r]\bar G=[\delta\zeta]\bar G$. The same applies to $\bar\alpha$ with the conjugate label. An inert $q$ in $K_0$ would interchange $\zeta,\bar\zeta$ and fix $\bar G$, forcing $[\pi]\bar G=O$. Here $G$ is integral and $x(G)\ne0$; one may include the fixed divisors of $x(G)$ among the finite exceptions. In fact for a $k$-split, $K_0$-inert prime, $c$ does not belong to $\mathbf F_q$, since $(3d/q)=(-3/q)(-d/q)=-1$. Thus neither nonzero point of $\ker\pi$ can be rational over $\mathbf F_q$, whereas $\bar G$ is rational and finite. The same dichotomy applies to all divisors of $\beta$, in particular to $\gamma$. At a contributing place we therefore have $q$ split in both fields and the relevant reduction takes place over $\mathbf F_q$.

Let $\varpi_q\in\mathcal O_k$ be the ordinary Frobenius of $A_d$. Outside a fixed model-exception set, every such contributing $q$ with $\varpi_q^2\bmod p$ nonscalar satisfies $\log q\ll_d X$. Indeed $[\alpha]\bar G=\pm T$ implies $J([r]\bar G)=J(G)=j(A_d)$, with $J(P)=(-4x(P)/d)^3$. At these good places R1336 gives potential good reduction with unramified $F_r[3]$, hence good reduction for $F_r$. The actual two good fibres become isomorphic after at most an unramified quadratic extension at the residue level, since $j(A_d)\ne0,1728\bmod q$ outside the fixed set. The local graph of this isomorphism commutes, relative to the true global isomorphism $F_r[p]\simeq A_d[p]$, with $\varpi_q^2$. Its nonscalarity over the nonsplit residue CM algebra forces that graph to be fixed by $G_k$. Apply [the single-graph directional estimate, §1](R2119-a-divisor-gap-for-the-four-original-mordell-indices-and-the-reduction-order-at-the-coefficient-prime.md) with local depth one and its original $H=6r^2\widehat h(G)+O_d(1)$; the per-place budget is $C_d(1+(r/p)^2)$ before bounding $r/p$. The argument for $\bar\alpha,\gamma,\bar\gamma$ is identical.

Enlarge $C_d$ so that $W$ exceeds these exceptional $q$, the fixed bad prime norms, and each $\#M(\mathbf F_q)$ at all $q$ of size at most the preceding exponential bound. This uses only Hasse. At every such doubly split $q$, both $[u]$ and $[\bar u]$ act invertibly on $M(\mathbf F_q)$, as their degrees are prime to its order. Their formal differentials are $q$-units. On $T,-T$ both act by the same sign $u\bmod\pi$, since conjugation on $\mathbf F_3$ is trivial. The entire preimage of these two points in $M(\mathbf F_q)$ under either endomorphism is the same two points. At them $w$ has order $3$ with opposite signs, and the parameter depth is preserved exactly by the unit differential. Hence the valuations of $R_\alpha/R_\gamma^{(u\bmod\pi)}$ vanish at **all** these $k$-places. At every remaining contributing $q$, $\varpi_q^2$ is scalar. Therefore $\varpi_q/\bar\varpi_q=\pm1\bmod p$. The norm-one quotient factors in the class-number-one field $k$ as a unit times powers of $\varpi_q/\bar\varpi_q$; its units are $\{\pm1\}$. This proves (3).

## 2. The congruence at $p$ cannot have either sign when the norm is rough

Let $n=|\delta r-1|/6$, $t=\operatorname{ord}(\bar G\in M(\mathbf F_p))$. Enlarge $W$ to cover the exponential in [the quantitative rotation restriction](R2119-the-coefficient-and-the-index-cannot-coincide-in-the-four-original-mordell-sequences.md). If $\log p>C_d'W^4$, that result gives $n_0=n_{\le W}\le W$ and

$$
      n\equiv e n_0\bmod t,\qquad e=((n/n_0)/3)\in\{\pm1\}.

$$
Here the proof of its small-divisor gap permits any enlargement of the exponent constant in $W$, with the corresponding adjustment of $C_d'$. Set $b=\operatorname{sgn}(\delta r-1)e n_0,\ s=\delta(1+6b)$, and $\alpha_s=(s-\delta\zeta)/\pi$. Then $r-s\in6t\mathbf Z$, and $5\le |s|\le 1+6W$. Since $(r-s)/\pi\in t\mathbf Z[\zeta]$, at every place above $p$ one has $[\beta]\bar G=[\alpha_s]\bar G$, and likewise for their conjugates. The denominator introduced by $\pi$ thus loses no torsion information.

The elements $w([\alpha_s]G)$ and their indicated conjugates are nonzero and finite in the fixed degree-four field. Their heights (and the heights of $R_{\alpha_s}\pm1$) are $O_d(1+s^2)$. This follows from the fixed-model height comparison for the $y$-coordinate, $\widehat h([\alpha_s]G)=N(\alpha_s)\widehat h(G)$, and the fixed linear fractional function $w$. When $\log p>C_d'W^4$, enlargement of the fixed constant ensures that all these nonzero quantities, whenever used in a denominator, are $p$-units. Indeed a nonunit at a place over $p$ costs at least $(\log p)/4$ in absolute logarithmic height. Thus $R_\beta$ reduces to $R_{\alpha_s}$ integrally at $p$.

Suppose now $P^-(V_r)>W$. With $\alpha=u=\beta,\ \gamma=1$, (3) gives $R_{\alpha_s}=\pm1\bmod p$; the same height bound forces literal equality in $k$. If its sign is positive, the two ordinates at $[\alpha_s]G,[\bar\alpha_s]G$ coincide in characteristic zero. Thus $\alpha_s=\zeta^i\bar\alpha_s$ for one $i\in\{0,1,2\}$, since the three abscissae with a fixed ordinate differ by powers of $\zeta$, and $G$ is nontorsion. But $\alpha_s+\bar\alpha_s=-\delta$, so their principal ideals are coprime, while $N\alpha_s=(s^2+\delta s+1)/3>1$.

For the negative sign, the fractional linear formula gives

$$
                     y([\alpha_s]G)y([\bar\alpha_s]G)=(3d)^3 .

$$
All four primes $d$ split in $K_0$, so its two completions at $d$ are $\mathbf Q_d$. At either such place, transport $M$ to $Y^2=X^3+1$ by $X=x/(3d),\,Y=y/(3d)^{3/2}$, over the ramified quadratic extension. At $G$ one has $X=A_d^\circ=8,80,440,53360$ respectively and $v_d(1+(A_d^\circ)^3)=1$ in every case. Thus its reduction is a nonzero point of order two. The odd endomorphisms $\alpha_s,\bar\alpha_s$ preserve the set of nonzero two-torsion points under reduction (in fact $s$ is odd and $\alpha_s\equiv1+\zeta\ne0$ modulo the field $\mathbf Z[\zeta]/2$, so their reductions are units). Their images have finite abscissa and ordinate reducing to zero. It follows that the original ordinates, belonging locally to $\mathbf Q_d$, have valuation strictly greater than $3/2$, hence at least two. Their product has valuation at least four, while $v_d((3d)^3)=3$. This rules out the second sign.

We have proved $\log p>C_d'W^4\Rightarrow P^-(V_r)\le W$, which gives (1) on taking logarithms in the appropriate alternatives.

For clarity, (3) also yields an effective finite test when $r/p\le D$ and $V_r$ has small factors. Let $\gamma$ be any specified bounded divisor of $\beta$ carrying its entire small part, up to a fixed unit. Then

$$
                     R_{\alpha_s}=\pm R_\gamma^{((\beta/\gamma)\bmod\pi)}

$$
in characteristic zero for sufficiently large $p$, by the same height argument. If the small part is unbounded, (3) remains a congruence at $p$. No restriction on an unbounded prime with one of the allowed small divisors is implied by (1) alone.

## 3. A bounded nontrivial factor and a growing second prime

For every fixed $D$, there are constants $B_{d,D},c_{d,D}>0$ such that for every sufficiently large genuine $r\le Dp$,

$$
 V_r=m_0m_1,\qquad 1<m_0\le B_{d,D},\quad m_1>1,\quad
 \gcd(m_0,m_1)=1,\qquad P^-(m_1)\ge c_{d,D}\log p .
\tag{4}

$$
All intermediate divisor norms $B_{d,D}<v<c_{d,D}\log p$ of $V_r$ are excluded. Thus any family on which $V_r$ is a prime power has $r/p\to\infty$. The genus-four proof in this section does not make the constants effective; §5 supplies a separate effective proof.

To prove this, first note that all $R_\alpha\bmod p$, for $\alpha\mid\beta$, belong to one fixed finite subset of $k^\times$ after reduction. At nonexceptional primes this follows from the same local calculation as in §1, now retaining its depth. If $e=|v(w([\alpha]G))|/3>0$ at the split place, the point $[\alpha]G$ meets $T$ or $-T$ to depth $e$, since $x$ is a parameter there and the order in $\operatorname{div}w$ is three. The maps $[\pi\beta/\alpha]$ and translation at $[\delta\zeta]G$ do not decrease this depth in the good group (the CM multiplication can increase it when its degree is divisible by (q)), so $v_q(J([r]G)-j(A))\ge e$, allowing a fixed loss at a fixed exceptional prime. The same holds for conjugate labels. At a fixed split $q$ where the invariant itself reduces to 0 or 1728, an unramified quadratic comparison is still available at thickness $e-O_{d,q}(1)$ when this is positive. In detail, choose a good short equation $y^2=x^3+a x+b$ for $A$ over $\mathbf Q_q$ and $j_0=j(A)$. For $J$ sufficiently close to $j_0$, put

$$
       h=\frac{J(j_0-1728)}{j_0(J-1728)},\qquad
       E'_J:\ y^2=x^3+hax+hb .

$$
The curve has $j=J$, $v_q(h-1)\ge v_q(J-j_0)-O_{d,q}(1)$, and good reduction; the actual $F_r$ is a quadratic twist with good reduction, hence the twist is unramified. The bound from §1 at every nonscalar-square Frobenius is consequently $e\log q\ll_{d,D}1$, including the finitely many chart exceptions. Norm-one ideals in $k$ at all such places have only finitely many possible exponents and support. The other split places contribute only signs modulo $p$, and all inert and ramified valuations vanish. This proves the fixed finite subset assertion, with no smoothness condition on $\alpha$.

One has $h(R_\alpha)\le C_d(1+N\alpha)$, as in §2. Thus if $N\alpha<c_{d,D}\log p$ for a sufficiently small positive constant, then $R_\alpha$ actually equals one of those finitely many elements $\lambda\in k^\times$ in characteristic zero. For $\lambda=1$ the ordinate argument of §2 gives $N\alpha=1$, since $\alpha$ divides $\beta$ and $(\beta,\bar\beta)=1$. For every $\lambda\ne1$ there are only finitely many such $\alpha$, even without this norm bound. Indeed the pair $P=[\alpha]G,\ Q=[\bar\alpha]G$ is rational over the fixed field $kK_0$ and satisfies $w(P)=\lambda w(Q)$. Over the algebraic closure, the degree-three map $M\to\mathbf P^1,\ P\mapsto w(P)$ is cyclic and has branch set $\{0,1,\infty\}$, since $x^3=4c^2w/(1-w)^2$. On the line with coordinate $w(P)$, the two degree-three covers now have branch sets $\{0,1,\infty\}$ and $\{0,\lambda,\infty\}$. Their cyclic cubic function fields are distinct, hence linearly disjoint, and the compositum has group $C_3^2$. Each of the four geometric branch points has ramification index three: inertia in characteristic zero is cyclic and the group has exponent three. Riemann–Hurwitz gives $2g-2=-18+4\cdot6=6$. Our pair meets the unramified locus except for finitely many branch fibres, so it gives a rational point on the smooth genus-four normalization over the same fixed field. Faltings' theorem gives finitely many such pairs. The map $\alpha\mapsto[\alpha]G$ is injective because $G$ is nontorsion. This proves the divisor-norm gap.

Every positive rational divisor $v$ of $V_r$ is a divisor norm of $\beta$: all its supporting rational primes split, and only one prime ideal above each occurs in $(\beta)$; the Eisenstein integers are principal. Increase the fixed upper bound $B_{d,D}$ to cover the finitely many possible small norms as well as the constant $W$ of (1) for this bounded-ratio range. If the full $B_{d,D}$-smooth part of $V_r$ exceeded $B_{d,D}$, the first partial product of its prime factors exceeding that bound would be at most $B_{d,D}^2<c_{d,D}\log p$ for large $p$, contradicting the gap. This smooth part is nontrivial by (1). Since $V_r\to\infty$, its complement is nontrivial as well, and every prime therein is at least $c_{d,D}\log p$. This proves (4). In particular the bounded divisor $\gamma$ in the finite test of §2 may always be taken to be the entire small part as an Eisenstein divisor, up to a unit. Neither (3) nor (4) excludes the remaining norm values having both kinds of factor.
## 4. Oriented prime supports and an explicit congruence when the complementary index is prime

Fix $D$ as in §3. Take $\gamma\mid\beta$ to contain exactly the bounded prime-ideal part from (4), with all multiplicities, and $s,\alpha_s$ from §2. Then

$$
       \operatorname{rad}((\gamma))=\operatorname{rad}((\alpha_s))
            \quad\hbox{as oriented ideals of }\mathbf Z[\zeta],\qquad
                         \operatorname{rad}(V_s)\mid r-s,\qquad
           V_s=N\alpha_s=1+6b+12b^2 .
\tag{5}

$$
In particular if $r=6l-1$ with $l>3$ prime, every bounded-ratio family of genuine pairs must eventually satisfy

$$
 \begin{array}{c|c|c}
  l\bmod3&s&\text{necessary congruence}\\ \hline
  1&5&l\equiv1\bmod7\\
  -1&-7&l\equiv-1\bmod19 .
 \end{array}                                                         \tag{6}

$$
This is independent of the number or size of the other prime factors of $V_r$. Indeed $n=l,\ n_0=1,\ s=-1+6(l/3)$, and the two $V_s$ equal 7 and 19.

**Proof.** Sections 2 and 3 give the exact identity

$$
                        R_{\alpha_s}=\pm R_\gamma^e,\qquad
                           e=(\beta/\gamma)\bmod\pi .
\tag{7}

$$
The displayed unit is positive: $w([\xi]G)$ reduces to $-1$ at $d$ for each odd $\xi$, by the fixed good-model two-torsion calculation of §2, so every $R_\xi$ reduces to 1. The divisor argument alone suffices for (5) even with either global sign.

For every prime element $\xi$ of split prime norm $\ell\ne2,3$, there is a good place of $L=kK_0$ with $[\xi]\bar G=\pm T$ and $\operatorname{Ann}_{\mathbf Z[\zeta]}(\bar G)=(\pi\xi)$. Indeed $R_\xi\ne1$ by the ordinate and coprimality argument, and $R_\xi\ne-1$ by reducing at $d$. Since $k$ has only the units $\{\pm1\}$, some $k$-place has nonzero valuation. Its rational $q$ splits in $k$. Choose a conjugate place over it so that $w([\xi]G)$ contributes; interchanging the two $K_0$-embeddings in $L$ exchanges the two contributions. If $q$ is inert in $K_0$, Frobenius would force both $[\pi\xi]\bar G=[\pi\bar\xi]\bar G=O$. Coprimality gives $[\pi]\bar G=O$, impossible for the finite rational $\bar G$ since $c\notin\mathbf F_q$. Hence $q$ splits in both fields. Moreover $q\nmid x(G)=3d A_d^\circ$: the odd factors of the four $A_d^\circ$ are among $5,11,23,29$, all inert in $K_0$, and $d$ ramifies in $k$. Thus $[\pi]\bar G\ne O$. Since $(\xi)$ is prime, the annihilator must be exactly $(\pi\xi)$. At the selected place only the $\xi$ factor contributes, since $(\xi,\bar\xi)=1$ and $[\pi]\bar G\ne O$.

Both $\beta$ and $\alpha_s$ reduce to $\delta$ modulo $\pi$: their rational coefficients $r,s$ are $\delta\bmod3$ and $(1-\zeta)/\pi\equiv1\bmod\pi$. Fix a divisor $\xi\mid\alpha_s$ of norm $>1$ having a primitive place as above, and at that place put $\sigma=\operatorname{sgn}v_w(w([\xi]G))$. Since $(\alpha_s,\bar\alpha_s)=1$, precisely its indicated factor contributes to $R_{\alpha_s}$, with sign $\sigma(\alpha_s/\xi\bmod\pi)$. Equality (7) forces $\xi\mid\gamma$ or $\xi\mid\bar\gamma$, according to which factor meets $T$ or $-T$. Both cannot hold. In the latter case the sign of $v_w(R_\gamma^e)$ would be

$$
      -\sigma\,(\bar\gamma/\xi\bmod\pi)\,(\beta/\gamma\bmod\pi)
                         =-\sigma\,(\alpha_s/\xi\bmod\pi),

$$
because conjugation acts trivially modulo $\pi$. This contradicts (7), so $\xi\mid\gamma$ in the same orientation. Interchanging the two sides, every divisor of $\gamma$ with a primitive place must divide $\alpha_s$, with the same sign calculation since $\beta\equiv\alpha_s\bmod\pi$. Applying the threshold-free prime-ideal assertion gives the radical equality in (5).

Finally $\beta-\alpha_s=(r-s)/\pi$. Every common oriented prime ideal divides this difference, so its rational prime divides $r-s$, since $\pi$ is a unit there. This completes (5) and (6). The two congruences still permit genuine arithmetic progressions of prime candidates; no existence of perfect powers in them, or unconditional exclusion of them all, is implied.
## 5. Effective divisor gaps and the oriented equality at all large norms

The conclusion of §§3–4 is effective, also in a variable-ratio range. With $W=\exp(C_d X)$ enlarged by an absolute-in-the-four-curves exponent constant, assume $\log p>C'_d W^4$. The entire part $(\gamma)$ of $(\beta)$ supported on prime ideals **of prime norm** at most $W$ has $1<N\gamma\le W$. If $N(\beta/\gamma)>1$, its smallest prime is at least $c_d\log p$. Equality (7), hence all of (5), holds with this choice. Moreover

$$
             (\gamma)=(\alpha_s),\qquad V_s\mid r-s                    \tag{8}

$$
unless both norms are at most an effective constant depending only on $d$. In (6) failure of the indicated congruence thus implies $r\gg_d p\sqrt{\log\log p}$: if $l\le W$ use $\log r\ll_d X$ and $r^2\gg_d p$; otherwise this range has $n_0=1$. More generally the same radical congruence applies for a composite complementary factor of $n$.

### Heights and the full small part

Set $\mathcal O=\mathbf Z[\zeta]$, $L=kK_0$. For every odd $\pi$-unit $\xi\in\mathcal O$ with $(\xi,\bar\xi)=1$, one has

$$
       h(R_\xi)=6N\xi\,\widehat h(G)+O_d(\log(2+N\xi)).               \tag{9}

$$
This estimate does not require $\xi$ to divide the index in the original problem. The functions $w([\xi]G)$, $w([\bar\xi]G)$ each have height $3N\xi\,\widehat h(G)+O_d(1)$: the pole divisor $3(-T)$ of $w$ is linearly equivalent to $3(O)$ because $3T=O$. For nonzero algebraic numbers $a,b$, the loss from $h(a)+h(b)$ to $h(a/b)$ is the sum of the weighted minima of the absolute valuations at places where their logarithms have the same sign, by the product formula.

At a good finite place of residue characteristic $q\nmid6d$, simultaneous nonunits force both $[\pi\xi]\bar G=O$ and $[\pi\bar\xi]\bar G=O$, hence $[\pi]\bar G=O$ by coprimality. Since $G$ is integral, it reduces to $T$ or $-T$ at such a place; in particular $q\mid x(G)$, a fixed set. At least one of $\xi,\bar\xi$ has unit differential there, so the minimum of the two absolute valuations is at most the fixed order of $w(G)$ in absolute value; the endomorphism with unit differential preserves depth at the finite torsion section. At $d$ the two functions are units by the good-model argument in §2, valid for every odd $\xi$. At $2,3$ both endomorphism differentials are units. The valuations there are bounded uniformly: work over a fixed good-reduction extension, take a fixed integer $m$ bringing $[m\pi]G$ into a deep injective formal-logarithm disk, and use
$\log_M([m\pi\xi]G)=\xi\log_M([m\pi]G)$.
A point $[\xi]G$ very close to $T$ or $-T$ would give an unbounded valuation on the left since $[m\pi]$ kills that torsion and is regular there. The right hand side has fixed valuation. The same proof works for the other conjugate and for each of the finitely many places. Fixed regular local parameters convert the resulting bound to one for $w$. All constants here may be computed from the original fixed points and model.

At a complex place $G,T$ are real in the given short model, up to the fixed sign of $T$, so $[\xi]G$ and $[\bar\xi]G$ are conjugate. By Euclidean division in $\mathcal O$ choose $a\xi+b\bar\xi=1$ with $|a|+|b|\ll\sqrt{N\xi}$: take an inverse of $\xi$ modulo $\bar\xi$ in a bounded fundamental domain scaled by $|\bar\xi|$, then solve for $b$. In the flat metric, if $[\xi]G$ approaches either $T_*=\pm T$ within distance $\rho$, so does the conjugate. Their above combination puts $G$ within $O(\sqrt{N\xi}\rho)$ of $[a+b]T_*\in\ker\pi$. The fixed distance of $G$ from that finite set is positive. Hence $\rho\gg_d(N\xi)^{-1/2}$, giving $O_d(\log(2+N\xi))$ for the archimedean valuation loss. This proves (9).

In the finite-set proof of §3, the possible lifts $\lambda$ of $R_\xi\bmod p$ have $h(\lambda)\ll_d\exp(C_d X)$ uniformly: each nonscalar-square prime has $q\le\exp(C_dX)$ and absolute valuation cost $O_d(X)$, fixed chart losses included, and its $k$-factor is a power of $\varpi_q/\bar\varpi_q$ with height at most the corresponding cost up to a fixed constant. Therefore if $\log p>C'_d W^4$ and $N\xi<c_d\log p$ for a sufficiently small fixed $c_d>0$, the congruence is a characteristic-zero equality. By (9) this implies $N\xi\le W$ after increasing the exponent constant in $W$ past the bound just given. A first partial product crossing $W$ in the $W$-smooth part would have norm at most $W^2<c_d\log p$ for sufficiently large $p$, which is impossible. Hence $N\gamma\le W$ and all larger prime factors of $V_r$ are at least $c_d\log p$. Its nontriviality follows from (1), more precisely from the implication proved in §2 under this same size hypothesis. Since $N\alpha_s\ll W^2$, the finite test following (3) now gives

$$
                     R_{\alpha_s}=\pm R_\gamma^e,\qquad
                  e=(\beta/\gamma)\bmod\pi\in\{\pm1\}                \tag{10}

$$
over $k$. In fact the sign is positive: both sides before that sign reduce to $1$ at $d$, since $w([\xi]G)$ reduces to $-1$ on the normalized good model for every odd $\xi$. The oriented divisor comparison below already works with either global unit.

### Primitive places for Eisenstein ideals

Primitive divisors for CM endomorphism sequences with torsion translation already occur in [Verzobio, *Research in Number Theory* 7 (2021)](https://arxiv.org/abs/2010.10175). The proof here supplies an effective weighted mass in the two actual conjugate directions and uses it on the original pair of ideals; it does not claim the first qualitative translated primitive-divisor theorem.

For any odd $\pi$-unit $\xi$ coprime to $\bar\xi$, of sufficiently large norm, there is a good place of $L$ for which the $\mathcal O$-annihilator of $\bar G$ is exactly $(\pi\xi)$ and $[\xi]\bar G=\pm T$. The norm threshold depends effectively only on $d$. Here is the full divisibility argument.

Remove a fixed finite set of places above $6d x(G)$. Let $F(\mathfrak a)$ be the sum of $|v_w(w([a]G))|\log Nw/[L:\mathbf Q]$ over the remaining finite places, for $a$ generating $\mathfrak a\mid(\xi)$, with the additive valuation normalized to a uniformizer. A different generator only permutes zeros and poles. The height computation for the single $w([a]G)$ gives

$$
            F(\mathfrak a)=6N\mathfrak a\,\widehat h(G)
                              +O_d(\log(2+N\mathfrak a)).

$$
The archimedean term was just bounded by the Euclidean combination for $a,\bar a$. At any removed finite place, if $[a]G$ approaches $\pm T$ use $\log_M([m\pi a]G)=a\log_M([m\pi]G)$ as above, now allowing $v_w(a)\ll_d\log(2+Na)$. A fixed local derivative and the order three in the divisor of $w$ bound the loss. This removes a fixed total cost of the displayed order.

Whenever a remaining place contributes for $a$, the annihilator of $\bar G$ is $(\pi)\mathfrak b$ with $\mathfrak b\mid\mathfrak a$: it divides $(\pi a)$, but not $(a)$, since $[a]\bar G=\pm T$. Conversely if such a place occurs for $\mathfrak b$, it occurs for all $\mathfrak a$ with $\mathfrak b\mid\mathfrak a\mid(\xi)$, and no others. Write $a=bu$, with $b$ generating $\mathfrak b$. Its absolute valuation then equals $3(h_w+v_w(u))$, where $h_w>0$ is the depth of $[b]G$ at its indicated nonzero kernel point. This uses $[u]T=(u\bmod\pi)T$ and the formal logarithm, isometric at depth one since $q\ge5$ and $L$ is unramified there. In the ideal Möbius sum $\sum_{\mathfrak a\mid(\xi)}\mu((\xi)/\mathfrak a)F(\mathfrak a)$, the term $h_w$ disappears unless $\mathfrak b=(\xi)$. The term from $v_w(u)$ disappears unless $(\xi)/\mathfrak b$ is a positive power of the prime below $w$, in which case its unweighted valuation contribution is at most three. Indeed the Möbius sum of the valuation of an ideal divisor is one on powers of its prime and zero on all other nontrivial ideals. Summing with local weights costs at most $3\log N\xi$. The resulting mass at the *exact* annihilator therefore is

$$
   6\widehat h(G)N\xi\prod_{\ell\mid N\xi}(1-1/\ell)
             + O_d(2^{\omega(N\xi)}\log(2+N\xi)).

$$
Each rational prime divisor occurs in just one Eisenstein direction, since $(\xi,\bar\xi)=1$. This main term is positive and dominates the error effectively for large $N\xi$. For example $2^{\omega(m)}\ll_\epsilon m^\epsilon$ and $\prod_{\ell\mid m}(1-1/\ell)\gg_\epsilon m^{-\epsilon}$ follow effectively by separating the finitely many small primes.

Apply the proof of the orientation in §4 to a generator of whichever of $(\alpha_s),(\gamma)$ has larger norm. The primitive-place theorem gives a place with annihilator exactly that entire ideal times $(\pi)$ once its norm exceeds the effective bound. The sign at that place forces its generator to divide the other generator, not its conjugate, by precisely the calculation in §4: $\beta\equiv\alpha_s\bmod\pi$ and $\bar\gamma\equiv\gamma\bmod\pi$. The inequality of norms then forces equality. The difference $\beta-\alpha_s=(r-s)/\pi$ is divisible by $(\alpha_s)$; because this ideal uses at most one direction above each split rational prime, $N\alpha_s$ divides the rational integer $r-s$. This proves (8).