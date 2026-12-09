# Two rational CM marks of the same invariant, inherited contacts, and a Gaussian split division

Let $E/\mathbf Q$ be an original non-CM elliptic curve, $J=j(E)$, $H=h(J)$, and let $p>37$ be an actual nonsplit-normalizer prime. Write $N$ for any product of attained levels on this same curve containing $p^a$, $a\ge1$, and $D_0=\operatorname{den}J$. At each true pole $q$, $N\mid -v_qJ$, $q^2\equiv1\bmod N$, $q\equiv\chi_{K_p}(q)\bmod p^a$, and $q\ge2p^a-1$. All coefficient primes and $2,3$ are nonpoles. These are the earlier original [Tate conditions](R2119-global-division-of-the-original-mordell-point-at-a-split-prime-forces-distinct-poles.md). All heights and constants below are absolute unless specified.

Put $M=\mathbf Q(\sqrt{-3}), I=\mathbf Q(i)$. Use the actual invariants and the following two rational marked curves.

$$
 B_M:y^2=x^3-1728\Delta,\qquad
 B_I:y^2=x^3-dx,\quad d=1728\Delta/c_4,\qquad
 R_M=(c_4,c_6),\quad R_I=(c_4,c_6).
\tag{1}

$$
The identity $c_4^3-c_6^2=1728\Delta$ proves both incidences. Scaling $c_4,c_6$ by $u^2,u^3$, as under a rational quadratic twist, makes rationally isomorphic pairs. Since $J\ne0,1728$, these pairs are determined by $J$. Their quotient maps are

$$
 f_M(x)=x^3/\Delta,\qquad f_I(x)=1728x^2/d,\qquad
                         f_M(R_M)=f_I(R_I)=J .
\tag{2}

$$
The older [Gaussian Hurwitz divisibility theorem](R1310-original-Gaussian-full-local-p-divisibility-and-Hurwitz-rank-bound.md) uses a difference on a different, growing-dimensional Jacobian for five specified quadratic fields. The [sextic and quartic positive-invariant comparison](R2110-sextic-and-quartic-equations-for-the-same-positive-rational-invariant.md) concerns primitive generalized Fermat equations on selected input families. Here (1) consists of two elliptic curves and rational points for each individual invariant.

**Conclusions.** The three branch indices in the order $0,1728,\infty$ are

$$
                (e_{M,c})=(3,2,6),\qquad (e_{I,c})=(4,2,4).
\tag{3}

$$
For $B=B_M,B_I$, if $R_B=[p^t]G$ with $G\in B(\mathbf Q)$, the following unconditional finite bound holds for each separate endpoint $c$. Take all $q\nmid6p$ meeting $c$ with depth $d_q>0$. Thus $d_q=v_qJ,\,v_q(J-1728),\,-v_qJ$ in the three cases. Retain the union of primes satisfying any of the following tests:
* $e_{B,c}\nmid d_q$;
* $B$ has bad reduction at $q$;
* $p$ is inert in its CM field $L=M$ or $I$, and $q\not\equiv\chi_L(q)\bmod p$.
Then

$$
                   \sum_{\text{retained }q}d_q\log q\le H/p^{2t}+C .
\tag{4}

$$
In particular, writing $d_q=-v_qJ$ at the poles, the existence of a *single* retained pole gives

$$
                      H\ \ge\ p^{2t}\big(N\log(2p^a-1)-C\big).
\tag{5}

$$
Under any missing complete nontrivial order-orbit in one of the two CM coefficient embeddings of the original Mordell-neighbor representation at $p$, the prior [sparse height bound](R2119-a-sparse-cyclotomic-norm-for-missing-cm-rotation-characters-at-all-places.md) gives $H=O(p^2\log p)$. Thus for all sufficiently large $p$, any retained pole for $B$ forces $R_B$ to be $p$-primitive. Under this height-bound hypothesis, both points are primitive if some pole has odd depth. More generally any pole depth not divisible by six forces primitiveness on $B_M$, and any depth not divisible by four forces it on $B_I$. These assertions do not require an own-prime positive contact, a bounded discriminant, or equality of the rotation field to a prescribed CM field. They apply equally if the height upper bound comes from a different proved source, with its constant retained.

If $p\equiv 11\bmod12$, every true pole $q$ with $(3/q)=-1$ is retained for at least one specified curve, according as its actual sign $\chi_{K_p}(q)$ differs from $\chi_M(q)$ or from $\chi_I(q)$. At any one endpoint, the entire weighted mass with $(3/q)=-1$ is at most $H/p^{2t_M}+H/p^{2t_I}+2C$ when the two divisibilities hold. This last assertion uses no comparison between the two global points. In the actual $K_p=M$ branch, unequal dyadic and triadic bits in the [odd-pole theorem](R2119-an-odd-set-of-original-poles-from-the-local-squareclasses-at-two-and-three.md) force a nonempty set of odd-depth true poles. Here the simultaneous primitive conclusion under the small height bound has no extra chosen-prime premise.

If $p\equiv1\bmod4$, the Gaussian point has a stronger test independent of the existence, parity and sign of any prespecified pole. For all sufficiently large such $p$, if $R_I=[p^t]G$, $t\ge1$, and $R_I$ is nontorsion, then

$$
                 H\ge \tfrac12 p^{2t}\log(2p-1)-C p^{2t-1}.
\tag{6}

$$
The term $\tfrac12p^{2t}\log 2$ retained in this bound covers even a single missing coefficient orbit when $K_p=M$ and $3\mid p+1$. For an actual original curve and all sufficiently large $p\equiv1\bmod4$, *any* such missing nontrivial orbit forces the rational Gaussian mark to be $p$-primitive. In particular this applies at own units $p\nmid J(J-1728)$ (meaning $v_pJ=v_p(J-1728)=0$), including a missing half-orbit at $p\equiv5\bmod12$. The conclusion does not identify a place of local $p$-divisibility at this unit.

Finally, if both marks are $p$-primitive, §4 gives simultaneous translations of order $p^{4b}$ over one prescribed compositum, at every $b\ge1$. All true poles split completely relative to the compositum and ramification is confined to $p$. For

$$
               v_p(J-1728)>2b\quad\text{or}\quad v_pJ>4b
\tag{7}

$$
this is a quotient $(\mathbf Z/p^b)^4$ of the **ordinary** class group killing all the true poles and all places over $p$. In particular an original sharp Gaussian own contact $v_p\Delta\equiv3,9\bmod12$ on a minimal model at an attained $p^a$ gives $v_p(J-1728)/2\ge a+1/2$ and permits $b=a$, also for integral $J$ if primitiveness has separately been established. At a unit, the first statement of this paragraph allows ramification over $p$. None of the alternatives assumes that a varying ordinary class group has bounded rank.

## 1. Branches, torsion and height

Over a sixth radical of $-1728\Delta$ and a fourth radical of $d$, respectively, take the good normalizations $A_M:y^2=x^3+1$ and $A_I:y^2=x^3-x$. On these curves (2) becomes $f_M=-1728x^3,\ f_I=1728x^2$. The fibres over infinity consist of $O$, that over zero on $A_M$ is the pair $(0,\pm1)$ of order three, and that over 1728 is the nonzero two-torsion. On $A_I$ zero has the one point $(0,0)$ of order two, and 1728 the two other points $(\pm1,0)$ of order two. They are single unit-orbits on each fibre, the unit groups having orders six and four. Their ramification indices give (3), also on the good fibres in every characteristic other than two and three. In every fibre multiplication by any $p>3$ permutes the indicated points. For an arbitrary nonidentity point $U$ (away from these branches whenever a local contact is used),

$$
                   h(f_B(U))=w_B\widehat h(U)+O(1),\qquad
                              w_M=6,\ w_I=4 .
\tag{8}

$$
Indeed on the two *fixed* equations $h(x)=2\widehat h+O(1)$, by telescoping the duplication height estimate. Hence $h(f_B(G))=H/p^{2t}+O(1)$ uniformly over every twist and $t$. This estimate by itself needs no elliptic logarithms.

The original Mordell nontorsion input and its finite exceptional invariants are in the [original marked-point theorem](R2119-all-original-neighbor-characters-on-one-mordell-curve.md). For the Gaussian curve, all rational torsion is killed by four. At good primes $\ell\equiv3\bmod4$, summing the quadratic character of $x^3-dx$ in $x,-x$ gives $\#B_I(\mathbf F_\ell)=\ell+1$. For each odd prime $r$ choose such good $\ell$ with $\ell\not\equiv-1\bmod r$, coprime to $r$, by Dirichlet's theorem; reduction excludes rational $r$-torsion. Choosing $\ell\equiv3\bmod8$ excludes eight-torsion. If the mark is torsion of order at most two its invariant is a branch value. If a rational point of order four doubles to $(0,0)$, the duplication numerator $(x^2+d)^2$ gives $x^2=-d$, hence $J=-1728$. If its double is another rational point $(e,0)$, then $e^2=d$ and all three two-torsion points are rational. The rational halving criterion requires the root differences $e$ and $2e$ to be rational squares, which is impossible. Directly, the line through $(e,0)$ tangent at a possible half has slope $m$. The residual quadratic in $x$ is $x^2+(e-m^2)x+e m^2$; its discriminant $m^4-6e m^2+e^2$ cannot vanish at a rational $m$, since its nonzero roots for $m^2/e$ are $3\pm2\sqrt2$. For example $d=-4u^4$ and $(x,y)=(2u^2,4u^3)$ give this Gaussian four-torsion case and $J=-1728$. It is a single fixed invariant and its quadratic twists have the same projective Galois image, so a fixed-curve Serre bound (or the original period estimate at fixed $J$) absorbs this case in a sufficiently-large-$p$ statement. The presence of a true pole already removes it. When speaking of $p$-primitive we refer to the free rational class; the rational torsion orders of both marked curves are prime to $p>37$, so free and pointwise divisibility agree.

## 2. Every contact retained at the rational preimage

Fix $q\nmid 6p$ and work over $\overline{\mathbf Q}_q$, with $v(q)=1$. First use one of the two normalized good equations. If $f(Z)$ is in a branch disk at $c$, there is a unique branch section $T$ reducing to the reduction of $Z$. A local parameter at $T$ is obtained by translation to $O$ followed by a formal parameter. The valuation of the quotient coordinate of $Z$ at $c$ is precisely $e_{B,c}$ times this parameter depth; for infinity use the reciprocal and for a finite branch subtract $c$. The leading coefficient is a local unit on the indicated disk since the quotient is tame and the explicit formula, or its leading term in a uniformizer, has good reduction.

Write $P,Z$ for $G,R$ after normalization. The reduction of $P$ has order dividing $6p^t$, since $[p^t]\bar P=\bar T$. If it has order prime to $p$, it equals the prime-to-$p$ inverse of $[p^t]$ applied to $\bar T$. This lies in the same branch orbit. The corresponding $T'$ in characteristic zero satisfies $[p^t]T'=T$. The linear term of $[p^t]$ is a unit at $q$; it preserves exact depth on the translated formal groups. Thus $f(G)$ meets the same branch with exactly the same rational valuation $d_q$.

For the other case, the reduction of $P$ has a nonzero $p$-primary component. Write the coefficient of the sextic or quartic twist in power-free integral form. At $q>3$, ramification in its radical field over the maximal unramified extension means that inertia multiplies $P$ by a nontrivial CM unit $\epsilon$; it fixes $\bar P$. The norm of $\epsilon-1$ is at most four. This excludes the nonzero $p$-primary component. Consequently the rational twist is good at $q$, and its normalization needs at most an unramified extension there. The translated formal parameter of $Z$, now in that unramified extension, has integral valuation. Thus $e_{B,c}\mid d_q$. The point $\bar G$ is rational on the good twist. If $p$ is inert in $L$ and $q$ splits in $L$, its $p$-primary component of order $p^k$ generates $B[p^k]$ under $\mathcal O_L$, since $\mathcal O_L/p^k$ is the unramified quadratic local ring of length $k$. All these endomorphisms are defined on the rational special fibre; hence $q\equiv1\bmod p^k$ by the Weil pairing. If $q$ is inert in $L$, every such twist has supersingular trace zero: for $L=I$ use $x,-x$; for $L=M$ the cube map is a permutation of the residue field and the character sum is zero. Therefore $p^k\mid q+1$. This proves the three tests in (4). It also gives, for $0\le j<t$, the refined version with $q\not\equiv\chi_L(q)\bmod p^{j+1}$: all those contacts are inherited by $[p^j]G$, so their total at one branch is at most $H/p^{2(t-j)}+C$.

The finite numerator, numerator after subtracting 1728, and denominator of the one rational number $f(G)$ have logarithms at most $h(f(G))+\log 1729$. This proves (4) without any summation over different rational points. At a true pole (5) now follows. For $p$ inert in both fields the product of the two good signs is $(3/q)$. When it is negative the two eligible congruences have distinct right sides, so every such $q$ belongs to at least one retained set. At a true pole the prescribed Tate congruence identifies that set by the actual $K_p$. These arguments use neither the existence of a primitive divisor of a prescribed index nor a missing-orbit hypothesis. The [good-reduction primitive-contact theorem](R2119-primitive-good-reduction-contacts-of-every-large-divisor-of-the-original-mark.md) produces particular order-$3n$ good primes of the Mordell mark. It does not bound all inherited contacts at the three branch values, nor identify the second rational marked curve.

## 3. Splitting of the coefficient prime in the Gaussian CM field

Suppose $p=\pi\bar\pi$ in $\mathbf Z[i]$, $R_I=[p^t]G$ is nontorsion, and write $P,Z$ for the images on $A_I$ of $G,R_I$, respectively. The new argument here applies the split-CM method to the *other* fixed curve and keeps the main constant for a half-orbit. For convenience we give the single factor needed, rather than deducing it from an existence statement for an unspecified primitive divisor.

Put $h_G=\widehat h(P)$, $W=[\pi]P$; $P$ is defined over a field of degree at most four and all conjugates are Gaussian unit multiples of $P$. There are effective absolute constants $C,c>0$ with $|h(x(U))-2\widehat h(U)|\le C$ on $A_I$, and $h_G\ge c$. For the latter bound, on the fixed curve enumerate all coordinates of bounded degree and bounded naive height allowed by $\widehat h\le1$. Iterated duplication distinguishes torsion (a repeated point) from positive height (eventually exceeding the fixed height difference). This is the effective bounded-degree argument of the [Mordell prime-to-six divisibility proof](R2119-the-prime-to-six-divisibility-of-the-original-mark-and-the-denominator-of-j.md) applied on $A_I$.

One can choose $u,v\in\mathbf Z[i]$ with $u\pi+v\bar\pi=1$ and $|u|+|v|\le C\sqrt p$ by choosing the inverse of $\pi$ in a centered fundamental square modulo $\bar\pi$. At any fixed complex embedding the distance of $[\bar\pi]P$ from the identity equals that of $W$: complex conjugation exchanges the operators and acts on the original $P$ by a Gaussian unit. The flat triangle inequality on the fixed complex torus and the double pole of $x$ give

$$
                    h_\infty(x(W))\le h_\infty(x(P))+\log p+C .
\tag{9}

$$
At all finite places the Gaussian endomorphisms preserve the formal group of the integral fixed equation $A_I$, by integral addition and the automorphism $(x,y)\mapsto(-x,iy)$. Unit differential preserves positive depth. A pole of $x(W)$ stays a pole of $x(Z)$. At $p$ one is impossible, and at $2,3$ their combined contribution to $h_f(x(W))$ is at most $(\log1728)/2$, by $1728x(Z)^2=J$ and original integrality there. If all other poles were inherited from poles of $x(P)$, with the same local depth since $q\ne p$, then $h_f(x(W))\le h_f(x(P))+C$. Together with (9) this gives $2(p-1)h_G\le\log p+C$, impossible for all sufficiently large $p$.

Take a new place above $q\nmid6p$, formal for $W$ but not $P$. It is a true pole, with $-v(x(W))=-v(x(Z))=d_q/2$, since the differential of the remaining endomorphism from $W$ to $Z$ is a unit. The annihilator of $\bar P$ in $\mathbf Z[i]$ is exactly $(\pi)$. As in §2, ramified twist inertia would kill it by a nontrivial $\epsilon-1$, so the rational twist has good reduction at $q$. If $q$ were inert in $I$, the Frobenius fixing the rational point $\bar G$ would conjugate its CM annihilator to $(\bar\pi)$. Hence $q$ splits in $I$. At all places above the chosen prime of $I$, the conjugates of $P$ differ by Gaussian units, so $W$ is formal at all of them with the same depth. Their total absolute height weight is $1/2$. It follows that

$$
  2p h_G+C\ \ge\ h_f(x(W))\ \ge\ \tfrac14 d_q\log q
        \ \ge\ \tfrac14 N\log\max(2p^a-1,\sqrt{N+1}) .
\tag{10}

$$
Now (8) gives the full-height estimate (6), including its absolute $O(p^{2t-1})$ error; the stronger first bound with $(N/p)\log q$ is available as well.

For explicit comparison with the original sparse theorem, set $n=p+1$, fix a missing character of order $m>1$ in one coefficient embedding, and use its Galois orbit. The full order-$m$ version has $s=(n/m)2^{\omega(m)}\le n,\ e=1$; the one-half version for $3\mid m$ has $s=3(n/m)2^{\omega(m)-1}\le n,\ e=2$. The last inequality follows from $3\cdot2^{\omega(m)-1}\le m$. The registered *full* archimedean and finite estimate (2) in [the sparse norm theorem](R2119-a-sparse-cyclotomic-norm-for-missing-cm-rotation-characters-at-all-places.md) gives in either case

$$
 H\le\tfrac12 p(p-1)\log\big(p^2/(p-1)\big)+C_0p\log(2p+2)
     \le \tfrac12 p^2\log p+O(p\log p).
\tag{11}

$$
In (6) the $t=1$ lower bound exceeds this upper bound by $\tfrac12p^2\log2-O(p\log p)>0$ for large $p$; for $t>1$ the bound only increases for such $p$. Thus even a missing half-orbit forces $p$-primitiveness of $R_I$ when $p$ splits in $I$. For $p\equiv1\bmod12$ the [split Eisenstein result](R2119-global-division-of-the-original-mordell-point-at-a-split-prime-forces-distinct-poles.md) gives simultaneous primitiveness of both marks for any missing nontrivial orbit without any assumption of a pole or a contact. For $p\equiv5\bmod12$ the Gaussian conclusion allows precisely the half-orbit case in (11) without any comparison of its sign with the other half.

## 4. Simultaneous Kummer extensions and ordinary splitting

Let both rational marks be primitive at the given $p$. Put $F=MI=\mathbf Q(\zeta_{12})$, $F_b=F(B_M[p^b],B_I[p^b])$, and adjoin to $F_b$ the coordinates of a $p^b$-division point of each of $R_M,R_I$, obtaining $U_b$. All conjugate division points are included since $F_b$ contains both full torsion modules. We prove

$$
 \operatorname{Gal}(U_b/F_b)=B_M[p^b]\oplus B_I[p^b].
\tag{12}

$$
For just one primitive mark the corresponding single summand is available. These are the actual rational twists from (1), not a pair of CM references chosen independently of $E$.

For detail on the representations, $\mathbf Z[\zeta_3]$ and $\mathbf Z[i]$ act on the two geometric torsion modules, free of rank one over their respective CM rings modulo $p^b$. Their actions over $\mathbf Q$ are conjugated by the quadratic characters of $M,I$, respectively. In particular $F_b/F$ is abelian, and $F_1/\mathbf Q$ has order prime to $p$: each residual image lies in a split or nonsplit Cartan normalizer, both of order prime to $p$. The two $\mathbf F_p[G_{\mathbf Q}]$-modules $V_L=B_L[p]$ are simple and not isomorphic. Here are the local facts ensuring that conclusion for every twist in (1). For the fixed curves $A_L$, the inert case is good supersingular at $p$, with inertia image the full $\mathbf F_{p^2}^\times$. Indeed the reduction of the formal $p$-series begins in degree $p^2$; all nonzero $p$-torsion parameters have valuation $1/(p^2-1)$ on the unramified good equation by its Newton polygon. This forces ramification degree at least $p^2-1$, and all the CM endomorphisms are defined over the unramified quadratic field. In the split case use the two CM idempotents on the good ordinary $p$-divisible group; the étale rank-one summand has trivial inertia, and determinant gives the cyclotomic character on the other. The good types can also be seen from the trace-zero elementary counts in §2 for inert primes; in the split case the two idempotents rule out the supersingular one-dimensional height-two formal group, since both summands have height one.

On passing to $B_L$, the common twist-trivializing inertia subgroup has index at most six or four, respectively (roots of unity are unramified at $p$). Thus in the projective rotations the image still has order at least $(p-1)/6>4$. If the Cartan is nonsplit some inertia element has no rational eigenline. If split, a non-scalar inertia element distinguishes its two CM lines and complex conjugation exchanges them. This proves simplicity. In the projective image every element outside the rotation subgroup has order two and the subgroup is cyclic of order $>4$, so the subgroup generated by elements of order $>2$ is exactly the rotation subgroup. Its preimage is precisely $G_L$, as the normalizer action on the non-scalar CM algebra has this kernel. An isomorphism between the two representations would identify $G_M$ and $G_I$, which are distinct. Also, neither representation is trivial on $G_F$, by the same lower bound and $[F:\mathbf Q]=4$.

A rational point which is primitive at $p$ remains so over $F_1$: if it became a $p$-multiple, trace and $([F_1:\mathbf Q],p)=1$ would make it a $p$-multiple already over $\mathbf Q$. Kummer translations over $F_1$ therefore project nontrivially onto each simple $V_L$, and hence surject. The only submodule of $V_M\oplus V_I$ projecting onto the two nonisomorphic simples is their whole sum (apply Goursat, or take the kernels of the two projections). This proves (12) at level one. The intersection $U_1\cap F_b$ is Galois over $\mathbf Q$. Its translation group over $F_1$ is a quotient of $V_M\oplus V_I$ on which $G_F$ acts trivially, since $F_b/F$ is abelian. Such a nonzero quotient cannot exist by the preceding description of the two simple summands. Thus all level-one translations survive over $F_b$. Over this field multiplication by $p^{b-1}$ on the two $p^b$-division points identifies the mod-$p$ image of the full translation group with that whole level-one image. Nakayama over $\mathbf Z/p^b$, or successive multiplication by $p$, proves (12).

At every place of $F_b$ above a rational prime $\ell\ne p$, both curves have good reduction. They have potential good reduction, and the finite geometric inertia on their $p$-adic Tate modules, already the identity modulo $p$, is trivial since $1+pM_2(\mathbf Z_p)$ is torsion-free for odd $p$. This also handles $\ell=2,3$. Néron–Ogg–Shafarevich and étaleness of $[p^b]$ on the good models show $U_b/F_b$ is unramified there. At an actual pole $q$, both normalized points are in the formal group of the respective good fixed curve, and $q\ne p$. There is a unique formal $p^b$-division on that disk. It gives a division point over a local extension of $\mathbf Q_q$ of degree dividing six or four (one can harmlessly include the corresponding roots of unity, still prime to $p$). Trace and Bézout give divisibility of the original rational mark over $\mathbf Q_q$. Thus, after all torsion is present, $q$ splits completely relative to $F_b$ in (12).

For (7) translate on the fixed normalized curves by the unique branch section reducing to the mark at the place over $p$, after a prime-to-$p$ extension splitting the branch sections and trivializing the twist. Such an extension has degree dividing a product of powers of two and three. At $1728$ both translated formal parameters have depth $v_p(J-1728)/2$; at zero the depths are $v_pJ/3$ and $v_pJ/4$. Since $p>37$, the strict inequalities in (7) give in both cases depth $> b+1/(p-1)$, using the denominators $2,3,4$. The integral formal logarithm and exponential on the disks of depth $>1/(p-1)$ now divide this difference by $p^b$. The branch section itself has order prime to $p$. The same trace descent gives $p^b$-divisibility over $\mathbf Q_p$ of both $R_M,R_I$. Under (7) the extension (12) is therefore unramified everywhere and totally split at all places over $pD_0$. The ground field is totally imaginary. Global class field theory gives a surjection

$$
 \mathrm{Cl}(F_b)/\langle [\mathfrak q]:\mathfrak q\mid pD_0\rangle
    \twoheadrightarrow (\mathbf Z/p^b)^4 .
\tag{13}

$$
For the stated sharp Gaussian contact, the original [integral contact estimate](R2119-sharp-gaussian-contacts-and-the-missing-quadratic-depth-two-obstruction.md) gives the indicated half-integer lower bound for $v_p(J-1728)/2$. At $p$-adic units (4), (6), and (12) require no (7); the proof then only gives (12) unramified away from $p$, with all true poles split. The older single Mordell Kummer extension and its ordinary local conditions apply to $R_M$ alone. Relative splitting in (12) does not imply that the prespecified ordinary or ray class groups are bounded.
