# The original invariant point, its global division index, and ordinary class groups at both coefficient-prime contacts

Let $E/\mathbf Q$ be non-CM. In any rational Weierstrass model take its invariants $c_4,c_6,\Delta$, write $J=c_4^3/\Delta,\ H=h(J)$, and form

$$
       B:\ y^2=x^3-1728\Delta,\qquad R=(c_4,c_6)\in B(\mathbf Q).

$$
Changing the original model changes these data by a rational isomorphism. Put $M=\mathbf Q(\sqrt{-3})$. Let $p>37$ be an actual exceptional prime of $E$, of attained nonsplit-normalizer depth $h_p\ge1$. There is no restriction on its rotation field. Use either of the two following inputs on the original curve.
* If $v_pJ>0$ is not a multiple of three, take $k_p=\lfloor v_pJ/3\rfloor$.
* If $v_p\Delta_{\min}\in\{3,9\}$, take $k_p=\lfloor v_p(J-1728)/2\rfloor$.

In both cases $k_p\ge h_p$, by (2) of the [sharp cubic contact theorem](R2119-sharp-coefficient-prime-contacts-at-every-original-cartan-depth.md) and (3) of the [sharp quartic contact theorem](R2119-sharp-gaussian-contacts-and-the-missing-quadratic-depth-two-obstruction.md). In the second case $v_p(J-1728)=2k_p+1$. These are the existing depth inputs; the point $R$ and all the division fields used below are attached to the same original curve.

**The theorem.** The point $R$ is nontorsion. Take $t_p=\max\{t:R\in p^t B(\mathbf Q)\}$ and $L_{p,l}=M(B[p^l])$. For $1\le l\le k_p$ there is a $\operatorname{Gal}(L_{p,l}/\mathbf Q)$-equivariant quotient

$$
 \mathrm{Cl}(L_{p,l})/\langle[\mathfrak q]: \mathfrak q\mid
                       p\,\operatorname{den}J\rangle
       \ \twoheadrightarrow\ B[p^{\max(0,l-t_p)}].                \tag{1}

$$
The right side is the actual torsion representation of $B$. At the same time there is an absolute effective $C$ such that

$$
       H+C\ \ge\ p^{2t_p}(\log p-C).                              \tag{2}

$$
In particular a single original first layer in either contact case requires a copy of $B[p]$ as a quotient in (1) at $l=1$, or $H\ge p^2(\log p-C)-C$. In the former case $p^2$ divides the ordinary class number, and (1) keeps its Galois action and all actual pole classes. These assertions hold for integral $J$ as well. No estimate for the class group of a moving CM division field is assumed.

## 1. Local division of the same rational point

At any pole $q$ of $J$, $q\ne p$ and $q\ge2p-1$. Over a degree dividing six extension of $\mathbf Q_q$ one may scale $B$ by $\sqrt[6]\Delta$ to $B_*:y^2=x^3-1728$. The $x$-coordinate of $R_*$ has valuation $v_qJ/3<0$ and the special fiber of $B_*$ is good. Thus $R_*$ is in the formal group, where multiplication by $p$ is invertible. In a Galois extension obtained by additionally adjoining the sixth roots of unity, of degree dividing 12, the whole assertion $R\in p^l B$ holds for every $l$. Tracing a division point back and using coprimality of the degree with $p$ gives

$$
                 R\in p^l B(\mathbf Q_q)\qquad(l\ge1)              \tag{3}

$$
at every actual pole. This argument also covers additive reduction of the original $B$ at $q$. The Galois closure of the local binomial splitting field suffices.

For the cubic input put $v_pJ=3k_p+j,\ j=1,2$. Let $a=p^j u$, with $u$ a $p$-adic unit, represent $J$ modulo cubes at $p$. Since $J-1728\equiv-1728\bmod p$, its squareclass is $-3$. Hence $J=ax_0^3,\ J-1728=-3y_0^2$ over $\mathbf Q_p$. Over $\mathbf Q_p$ the pair $(B,R)$ is isomorphic, with consistent roots, to

$$
              A_a:Y^2=X^3+a^2,\qquad
              (X,Y)=(-a x_0/12,a y_0/24).

$$
For clarity the general identity behind this transport is that $\Delta$ and $a^2 D^3$ have the same square and cube classes if $J=ax_0^3$, $J-1728=Dy_0^2$. The actual change of variables may be chosen using $c_4,c_6$: if $v=c_6x_0/(D c_4y_0)$, then $v^2=(c_4/x_0)/(aD)$, $v^3=(c_6/y_0)/(aD^2)$, by $c_4^3=J\Delta,\ c_6^2=(J-1728)\Delta$. Thus $R$ scales to $(aDx_0,aD^2y_0)$, followed for $D=-3$ by the scale 6. Equivalently one may choose $v$ up to simultaneous units and use the same torsion sign. These formulas use $J\ne0,1728$.

Here $v_pX=j+k_p$. Choose $\epsilon=\pm1$ so $Y/a\equiv\epsilon\bmod p$. Then the chord formula for subtracting $(0,\epsilon a)$, a local 3-torsion point, gives

$$
              v_p\!\left(\left((Y+\epsilon a)/X\right)^2-X\right)
                      =-2k_p .

$$
This is a point at exactly depth $k_p$ in the formal group of the displayed minimal equation: $v_p(a^2)=2j<6$. Additive reduction gives $A_0/A_1=\mathbf F_p^+$. Over an extension of ramification at most three the curve has good supersingular reduction, since $a$ can be made a cube and $p=2\bmod3$ by the contact theorem. At that good model every rational $p$-point would be formal and the logarithm is injective because $3<p-1$. It follows that the pro-$p$ group $A_0(\mathbf Q_p)$, with its open subgroup $A_1\simeq p\mathbf Z_p$, has no torsion and is isomorphic to $\mathbf Z_p$. Hence $p^k A_0=A_k$ for $k\ge1$. Adding back the prime-to-$p$ local torsion proves $R\in p^{k_p} B(\mathbf Q_p)$. The nonzero formal point obtained by subtraction also proves that $R$ is nontorsion.

For the quartic input, $J\equiv1728\bmod p$ with $v_p(J-1728)=2k_p+1$. The $p$-adic cubic root $j_0$ of $J$ congruent to 12 exists by Hensel. Set $d=c_4/j_0$, so $d^3=\Delta$. After a rational local scaling $d\gets d/p^{2m}$ we may assume $v_p d=1$, since $v_p\Delta\equiv3$ or $9\bmod12$. Then the model and actual point in the new coordinates satisfy

$$
    y^2=x^3-(12d)^3,\qquad x=dj_0,\qquad y^2=d^3(J-1728).

$$
It is minimal, and $T=(12d,0)$ is a local two-point. The derivative of cubing at 12 is a unit, so $v_p(x-12d)=1+(2k_p+1)$, while $v_py=k_p+2$. The chord slope $y/(x-12d)$ therefore has valuation $-k_p$, and the $x$-coordinate of $R-T$ has valuation $-2k_p$. This again is a nonzero point of exact formal depth $k_p$. The curve is a ramified quadratic twist of $B_*$ and is good over the ramified quadratic extension $\mathbf Q_p(\sqrt d)$. Its residue field is still $\mathbf F_p$. The group $B_*(\mathbf F_p)$ contains a two-point, and its Hasse interval lies in $(0,2p)$ at $p>37$, so its order is prime to $p$. The formal logarithm is injective over this extension since its absolute ramification index is $2<p-1$. Thus there is no $p$-torsion over $\mathbf Q_p$, and the same additive $A_0/A_1$ argument gives $R\in p^{k_p}B(\mathbf Q_p)$, whether $p$ splits or is inert in the Eisenstein CM field $M$. In both contact cases we have proved the required local division for the actual point through every $l\le k_p$.

## 2. Global height cost of dividing the invariant point

Fix $X_*,Y_*$ on $B_*$ by the global change $x_*=x/\Delta^{1/3},\ y_*=y/\Delta^{1/2}$ with compatible roots. The canonical height gives

$$
  |h(x_*)-2\widehat h|\le C,\qquad |h(y_*)-3\widehat h|\le C

$$
on this one fixed curve. The second follows also from $y_*^2=x_*^3-1728$. For $R$, $x_*^3=J$, giving $|6\widehat h(R)-H|\le C$. For any nontorsion rational point $Q\in B(\mathbf Q)$, both coordinates are nonzero: abscissa zero gives a three-point and ordinate zero a two-point. At a cubic contact $v_p\Delta$ is not a multiple of three, and $v_p x_*(Q)$, the same at all places over $p$, is nonintegral of absolute value at least $1/3$. Applying the height bound to $x_*$ or to its reciprocal gives $6\widehat h(Q)\ge\log p-C$. At a quartic contact $v_p\Delta$ is odd. Apply the same argument to $y_*$, whose valuation has absolute value at least $1/2$, with the same conclusion. Taking $R=[p^{t_p}]Q$ proves (2).

## 3. Ordinary Artin quotients and residual irreducibility

For completeness the argument at higher levels also works at the split CM primes in the quartic case. The group $\operatorname{Gal}(L_{p,l}/M)$ acts by multiplication in $(\mathcal O_M/p^l)^\times$, so is abelian. If $p$ is inert in $M$, comparison with $B_*$ on inertia after a goodization of ramification at most six retains a residual nonscalar multiplier: on the good supersingular $B_*/M_p$, nonzero $p$-torsion formal parameters have valuation $1/(p^2-1)$, and the CM unit group containing the inertia image already has order $p^2-1$. The formal valuation follows from the good supersingular $p$-series of height two over the unramified base. If $p$ splits in $M$, $B_*$ is ordinary at $p$. On passing to the good model its inertia in the two CM coordinates is cyclotomic on the connected factor and trivial on the étale factor; this also follows from the two idempotents of $\mathcal O_M\otimes\mathbf Z_p$, unramifiedness of the étale torsion and the Weil pairing. Restriction to the goodization of degree at most six retains an element $(b,1)$ with $b\ne1\bmod p$; at the conjugate prime there is an element $(1,b')$ with $b'\ne1$. Consequently in either case:
* there is a central element of $\operatorname{Gal}(L_{p,l}/M)$ for which $\sigma-1$ is an automorphism of $B[p]$ (take the product of the two elements in the split case);
* $B[p]$ is irreducible under $G_{\mathbf Q}$. For inert $p$ a nonscalar in $\mathbf F_{p^2}$ suffices. For split $p$ the two distinct eigenspaces are interchanged by complex conjugation.

Suppose $l>t_p$. Write $R=p^{t_p}Q$ with $Q\in B(\mathbf Q)$ and $Q\notin pB(\mathbf Q)$. The trace shows that $Q\notin pB(M)$, since $[M:\mathbf Q]=2$. Commutation with the foregoing central element makes $H^1(\operatorname{Gal}(L_{p,l}/M),B[p])=0$. Thus $Q$ cannot become $p$-divisible over $L_{p,l}$. Over $L_{p,l}$, the field of the $p^l$-division fiber of $R$ is exactly the field of the $p^{l-t_p}$-division fiber of $Q$: one such point is a division point of $R$ and all other translates are already supplied by the base torsion. Its translation subgroup in $B[p^{l-t_p}]$ has nonzero reduction to $B[p]$, since otherwise there would be a first division point of $Q$ in the base. It is stable under the full $G_{\mathbf Q}$, because $Q$ is rational and the base and division field are normal over $\mathbf Q$. Hence its residual image is all $B[p]$, and Nakayama gives $B[p^{l-t_p}]$ at the full level. For $l\le t_p$ the original fiber is already rational over $L_{p,l}$, which accounts for the trivial quotient in (1).

Away from $p$, $B$ becomes good over $L_{p,l}$: its $j$-invariant is zero, and its finite inertia image in the $p$-adic Tate module is detected modulo $p$, since $1+pM_2(\mathbf Z_p)$ is torsion-free. Over a valuation ring of good reduction with $p$ invertible the multiplication map is finite étale. At each prime over $p$ or a true pole, the *original* fiber is entirely rational over the local base by §1. These primes split in the division extension, including when the smaller point $Q$ need not by itself admit a division point over the rational pole completion. Applying the Artin map now gives (1) with its natural Galois action. This uses ordinary class groups since $M$ is imaginary.

## 4. A joint bound and first-layer consumers

For each chosen contact prime $p$ let $e_p\in[0,k_p]$ be the largest $b$ such that the left side of (1) at $l=k_p$ admits $B[p^b]$ as an equivariant quotient. Then $t_p\ge (k_p-e_p)_+$. For any nonempty set $S$ of such actual primes set $d=\prod_{p\in S}p^{(k_p-e_p)_+}$. The same $R$ belongs to $dB(\mathbf Q)$ by coprimality. The direct joint height statement is

$$
 H+C\ \ge\ d^2\left(\max\left\{\max_{p\in S}\log p,\
                         \tfrac13\sum_{p\in S}\log p\right\}-C\right).   \tag{4}

$$
To verify the second term, for $Q\in B(\mathbf Q)$ with $dQ=R$ write $J_Q=x(Q)^3/\Delta=A/B_0$ in lowest terms. For a cubic contact $v_p J_Q\ne0$; for a quartic contact $v_p(J_Q-1728)\ne0$, since $J_Q-1728=y(Q)^2/\Delta$. Thus each $p\in S$ divides the nonzero integer $A B_0(A-1728B_0)$. Its absolute value is at most $1729\exp(3h(J_Q))$, and $h(J_Q)=6\widehat h(Q)+O(1)$. The individual lower bound of §2 gives the other term. In particular absence of all the first-level ordinary modules forces $R$ divisible by the product of all such distinct $p$; absence at each $k_p$ forces divisibility by the product of the full $p^{k_p}$'s. The class quotient with pole classes killed is not assumed to vanish.

Whenever one of the already proved quarter-leading *full height* upper bounds applies to this original $p$, it gives $H\le(1/4+o(1))p^2\log p$. Inequality (2) then forces $t_p=0$ for sufficiently large $p$, even if only the first attained layer is present. Therefore **all** the quotients $B[p^l]$ in (1), unshortened up to $l=k_p$, are necessary; e.g. $p^{2k_p}\mid h(L_{p,k_p})$. This applies both to either kind of contact of any genuine rank-zero [quarter-leading row](R2119-the-quarter-leading-height-bound-for-a-specified-rank-zero-mordell-target.md) (including the determinant-character targets once their rank hypothesis is verified) and to the [rank-one comparison](R2119-a-rank-one-comparison-with-the-original-level-six-point-on-the-same-mordell-curve.md). These are obstructions at the original first layer. The ordinary group involved is over the actual invariant curve's CM torsion field, and a general vanishing theorem for its required component is not asserted.


## 5. The preassigned field on the explicit Eisenstein rank-one branch

Under $K_p=\mathbf Q(\sqrt{J-1728})=M,\ p\equiv8\pmod9,\ [J]_3=[p^j]_3$ with $j=1,2$, the curve $B$ is rationally isomorphic to $A_{p^j}:y^2=x^3+p^{2j}$, as follows either from the explicit scaling in §1 or from the actual point (12) in the rank-one comparison. That comparison supplies its quarter-leading height bound without a Mordell–Weil rank hypothesis. Consequently $t_p=0$ for sufficiently large $p$. Writing $v_pJ=3k_p+j$, for every $1\le l\le k_p$ one obtains the unshortened quotient

$$
 \mathrm{Cl}\bigl(M(A_{p^j}[p^l])\bigr)/
 \langle[\mathfrak q]:\mathfrak q\mid p\,\operatorname{den}J\rangle
 \ \twoheadrightarrow\ A_{p^j}[p^l].

$$
The ambient field here depends only on $p,j,l$. In particular an original isolated first layer in this branch requires $p^2\mid h(M(A_{p^j}[p]))$, with the prescribed two-dimensional CM representation and all the original pole classes killed. The explicit point on $A_{p^j}$ has rational Mordell–Weil index at most $(1/2+o(1))p$, so its primitivity can alternatively be read directly from that index. The local $p$-division is not used to infer global $p$-division; the everywhere unramified Kummer extension is the obstruction to that inference.

## Scope

The new conclusion compares the local division of the original invariant point with its global division index, including at a single attained first layer. It does not assume a rank bound on $B(\mathbf Q)$ in §§1–4. The earlier coefficient-prime contact depths and the already established full height upper bounds are inputs, not additional conclusions of this proof. No claim is made that the moving ordinary class-group components in (1) vanish for all sufficiently large primes; proving their absence, or controlling the alternative global height cost without a restricted-branch upper bound, remains necessary for a global Serre-uniformity conclusion.


## Previously registered scope

[R2060](R2060-uniform-primitivity-and-the-original-bounded-degree-strict-selmer-class.md), Theorem A, already proves uniform rational primitivity of this specified level-six point for integral $J$. Its §5 proves first local $p$-division in the two deep disks, and its Theorem B constructs the ordinary class quotient after transfer to the original elliptic curve when $K_p=M$. The [prime-to-six divisibility theorem](R2119-the-prime-to-six-divisibility-of-the-original-mark-and-the-denominator-of-j.md) already bounds the full prime-to-six content by $A(1+\log\operatorname{den}J)$ after squaring it. Consequently the integral primitivity assertion and the underlying local-division or Kummer mechanisms are not new exclusions here.

The [largest-pole quotient](R2119-ordinary-class-quotients-at-the-largest-original-pole.md) and [full original division tower](R2119-actual-ordinary-class-quotients-throughout-the-original-division-tower.md) use a true pole $q$ as the torsion characteristic. The present theorem instead uses the coefficient prime $p$ at a positive original contact, works over the explicit small CM division field $M(B[p^l])$, and retains every $l\le k_p$, all actual pole classes, arbitrary rotation field, and the split-CM quartic case. Its height comparison has the additional $\log p$ factor needed to remove the global index on the already established quarter-height branches with nonintegral $J$. The preassigned $p\equiv8\pmod9$ field is a specialization of this statement; it is not separately counted as a new integral first-layer exclusion.


## 6. The finite denominator cost of a globally missing class

Keep the actual invariant point $R=(c_4,c_6)$, its original cubic and quartic contact primes, and their ordinary quotients from the preceding sections. Write $D=\operatorname{den}J$ in lowest terms. For any nonempty finite set $S$ of these contact primes set $A_S=\max(\max_{s\in S}\log s,\tfrac13\sum_{s\in S}\log s)$. Let $n\ge2$ be prime to six, and suppose that $R=[n]Q$ in the rational group. If $A_S\le n$, then there are effective absolute constants $C,n_0$ such that for $n>n_0$
$$
 \log D\ \ge\ \bigl(n^2-C(\log(2n))^8\bigr)(A_S-C)-C.       \tag{10}
$$
The condition $A_S\le n$ is automatic for every nonempty $S$ contained in the prime support of $n$. In particular at a single original prime a loss of $j\ge1$ successive levels at the top of the translation quotient at depth $k$ costs
$$
 \log D\ge (1-O((\log(2p^j))^8/p^{2j}))p^{2j}(\log p-C)-C. \tag{11}
$$
Here a loss means that the largest $e\le k$ for which the ordinary group of the specified $L_{p,k}$, modulo its original places, surjects equivariantly onto $B[p^e]$, satisfies $k-e\ge j$. For any finite collection of losses $j_s\le(k_s-e_s)_+$, the same inequality (10) uses simultaneously $n=\prod_{s:j_s>0}s^{j_s}$ and $S=\{s:j_s>0\}$. When $S$ is empty this assertion has no content. All places and degrees here are from the same rational point.

For the proof we use the fixed-curve calculation in [the prime-to-six content of the original point](R2119-the-prime-to-six-divisibility-of-the-original-mark-and-the-denominator-of-j.md), §§1–2, and the new contact lower bound $6\widehat h(Q)\ge A_S-C_0$ from §4 above. To track constants, transport $R,Q$ over a field of degree at most six to $Z,P$ on $y^2=x^3+1$. We have $Z=[n]P$, $ (12x(Z))^3=-J$, and $\widehat h(P)=\widehat h(Q)=h_0$. Put $L=\log12+(\log D)/3$. The finite $x$-height of $Z$ is at most $L$; the division-polynomial argument (3)–(6) of that paper gives $c_0\le h_0\le C_1(1+L+\log n)$. The lower constant $c_0>0$ is absolute and effective by bounded-degree Northcott on the one fixed curve. These assertions hold independently of any relation between $L$ and $n^2$.

If $\log D\ge n^2 A_S$, (10) already follows. Otherwise $L\ll1+n^2A_S\ll n^3$, so $h_0\ll n^3$. This replaces the cutoff $L\le n^2$ used only to prove the older coarser conclusion. In (7)–(9) of that paper the coefficients of the elliptic logarithm of $Z$ are bounded by $C_2 n$, the field degree by six and the curve, periods and second algebraic input are fixed. The bound $\log^+h_0\ll\log(2n)$ is unchanged. Consequently their Bosser–Surroca/David estimate still gives
$$
 2n^2h_0\le C_3+L+C_4(\log(2n))^8\max(1,h_0).
$$
All embeddings contribute the same archimedean $x$-absolute value because their images of $Z$ differ by sixth-root automorphisms. Multiply by three and use $\max(1,h_0)\le\max(1,c_0^{-1})h_0$ to obtain $\log D\ge6(n^2-C_5(\log(2n))^8)h_0-C_6$. The asserted estimate now follows from the contact lower bound once the coefficient is positive. The absolute elliptic-logarithm constants and their independence from varying discriminants are justified in the cited proof. The loss statements follow from the actual rational divisibility supplied by §3, and Bézout gives joint divisibility when the primes differ.

For example, for any fixed $\epsilon>0$, uniformly in all original inputs at sufficiently large $p$, the hypothesis $\log D\le(1-\epsilon)p^2\log p$ forces the full depth-$k$ quotient $B[p^k]$. More generally $\log D\le(1-\epsilon)p^{2j}\log p$, $1\le j\le k$, forces the quotient $B[p^{k-j+1}]$. No upper bound on $h(J)$, condition on the rank of a modular target, or prior existence of a vanishing character is needed. Written $D=B_0^N$ with $N$ an actual simultaneous Cartan depth product, a lost level requires $N\log B_0\ge (1-o_{p\to\infty}(1))p^{2j}\log p$; this holds even if the real absolute value accounts for arbitrarily more height than the poles. More explicitly if every genuine pole $q\le p^A$, a loss forces $\sum_{q\mid D}(-v_qJ)/N\ge (1-o(1))p^{2j}/(AN)$. The unrestricted case permits poles of larger size or multiplicity, as well as the ordinary quotient itself.

The earlier prime-to-six theorem already gives $n^2\ll 1+\log D$; uniform primitivity for integral $J$ was proved in [R2060](R2060-uniform-primitivity-and-the-original-bounded-degree-strict-selmer-class.md). The additional factor in (10) is paid by the actual coefficient-prime contacts of the specified rational point. In particular the new regime $\log D$ between a fixed multiple of $p^2$ and $(1-\epsilon)p^2\log p$ is covered without an archimedean hypothesis.
