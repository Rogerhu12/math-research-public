# R1135 — Quantitatively many ordinary primes with nondivisible logarithmic depth

会话：Astra-rank2-Sha-e3e96b8a-20261205；2026-12-05（Asia/Taipei）。

**已证明。** This is an unconditional horizontal statement about a fixed rational point on a fixed Gaussian CM elliptic curve. It supplies infinitely many ordinary study primes and a counting lower bound. Its precise relation to strict Selmer groups is given at the end; it does not establish the required Sha finiteness.

## The fixed curve and the statement

Let
$$
E_A:\quad y^2=x^3+Ax,\qquad A\in\mathbf Q^\times,
$$
and let $P\in E_A(\mathbf Q)$ be nontorsion. Fix an integer $d\ge2$ and a finite set $S$ of rational primes. All logarithms use the differential $dx/(2y)$. At a sufficiently large good prime $p$, put
$$
n_p=\operatorname{ord}\bigl(\widetilde P\in E_A(\mathbf F_p)\bigr),
\qquad
h_p(P)=v_p\bigl(t([n_p]P)\bigr),
$$
where $t=-x/y$ is the integral parameter at the identity. At the primes used below, $p\nmid n_p$ and
$$
h_p(P)=v_p(\log_{E_A}P)\in\mathbf Z_{\ge1}.
$$
Changing the integral parameter by a unit does not change this integer.

For **every sufficiently large prime $\ell\equiv1\pmod4$**, there is a good ordinary prime $p\notin S$, necessarily $p\equiv1\pmod4$, for which
$$
n_p\in\{\ell,2\ell\},\qquad d\nmid h_p(P).                 \tag{1}
$$
In particular the set of these study primes is infinite. For $d=2$, their depths are odd; they need not equal one.

Let
$$
N_d(Y)=\#\{p\le Y:\ p\notin S,\ p\text{ good ordinary},
                    \ d\nmid v_p(\log_{E_A}P)\}.
$$
Normalize the canonical height by $h(x(Q))=2\widehat h_{E_A}(Q)+O_{E_A}(1)$, with $h$ the absolute logarithmic Weil height. Then
$$
\liminf_{Y\to\infty}
 \frac{\log\log Y}{\log Y}\,N_d(Y)
 \ \ge\ \frac1{4\widehat h_{E_A}(P)}\ >0.                 \tag{2}
$$
The threshold implicit in (1) is ineffective in this proof and can depend on $A,P,d,S$. The assertion applies to the original congruent-number curves and to $y^2=x^3+39x$.

## 1. Gaussian multiplication confines the new support to ordinary primes

Work over $K=\mathbf Q(i)$. The automorphism
$$
[i](x,y)=(-x,iy)
$$
fixes $T=(0,0)$, and $T$ has order two. Enlarge $S$ by the primes at most seven, the primes in the numerator and denominator of $A$, all bad primes, and the finite set at which $[2]P$ reduces to the identity. Enlarging it by finitely many further primes, including those dividing $d$, is harmless.

There are only finitely many primes in the last set: a fixed nonzero rational point reduces to the identity only at primes dividing the denominator of its coordinates in an integral model. Since $P$ is nontorsion, $[2]P\ne O$. Outside the enlarged set one has $n_p\notin\{1,2\}$. Also
$$
2\mid\#E_A(\mathbf F_p),\qquad
\#E_A(\mathbf F_p)\le p+1+2\sqrt p<2p.
$$
For odd $p>7$ these facts imply $p\nmid\#E_A(\mathbf F_p)$, and hence $p\nmid n_p$.

For a split auxiliary prime $\ell$, choose a Gaussian prime $\lambda\in\mathbf Z[i]$ with $\lambda\bar\lambda=\ell$. Its two prime ideals are distinct and coprime. Set
$$
R_\lambda=[\lambda]P,\qquad \alpha_\lambda=x(R_\lambda)\in K^\times.
$$
The point $R_\lambda$ is nontorsion, so neither zero nor infinity occurs in this expression. The divisor of $x$ on the elliptic curve is exactly
$$
\operatorname{div}(x)=2(T)-2(O).
$$
At a place $v\mid p$ outside $S$, the model is smooth and these two sections stay distinct. Thus $v(\alpha_\lambda)\ne0$ means that $R_\lambda$ reduces either to $O$ or to $T$. At a pole the valuation is minus twice its formal depth at $O$; at a zero it is twice its formal depth after translation by $T$.

Suppose that such a $p$ were inert in $K$. Complex conjugation preserves its unique place and sends $R_\lambda$ to $R_{\bar\lambda}$, fixing $O$ and $T$. Consequently both $[2\lambda]P$ and $[2\bar\lambda]P$ reduce to zero. A Gaussian Bezout relation for $\lambda,\bar\lambda$ then forces $[2]P$ to reduce to zero, contrary to the choice of $S$. Hence every place contributing a nonzero valuation outside $S$ lies over a split, and therefore ordinary, rational prime.

At any contributing prime, $[2\ell]P$ reduces to zero. Since $n_p\notin\{1,2\}$, it follows that
$$
n_p=\ell\quad\text{or}\quad n_p=2\ell.
$$
The equality $p=\ell$ is impossible because $p\nmid\#E_A(\mathbf F_p)$. Thus both the Gaussian endomorphism $[\lambda]$ and multiplication by $n_p$ have unit tangent coefficient at $v$.

## 2. The valuation is the depth of the original rational point

At a pole, $R_\lambda$ is formal, and
$$
[n_p]R_\lambda=[\lambda]([n_p]P).
$$
Both endomorphisms have unit derivative at $v$, so they preserve the exact formal depth.

At a zero, $R_\lambda$ reduces to the point $T$ of order two. The order of the image of $[\lambda]\widetilde P$ divides $n_p$, so $n_p$ is even. Thus
$$
[n_p](R_\lambda-T)=[\lambda]([n_p]P),
$$
and the same unit-derivative argument applies. Since $P$ is rational and $p$ splits, its formal depth at either place over $p$ equals its rational $p$-adic depth. We have proved the exact identity
$$
v(\alpha_\lambda)=\pm2h_p(P) \qquad(v\mid p,\ p\notin S,
                                  v(\alpha_\lambda)\ne0).       \tag{3}
$$
For odd good primes the formal logarithm is an isometry on $p\mathbf Z_p$. Since $n_p$ is a $p$-adic unit, (3) also uses the valuation of the extended elliptic logarithm of $P$. This logarithm is nonzero: its kernel on $E_A(\mathbf Q_p)$ is torsion, and a rational point torsion over $\mathbf Q_p$ would already be torsion over $\mathbf Q$.

## 3. A fixed finite collection of covers excludes infinitely many failures

Suppose that infinitely many split auxiliary primes $\ell$ fail (1). By (3), for each corresponding $\alpha_\lambda$ every valuation outside the places above $S$ is divisible by $2d$.

Only finitely many classes in $K^\times/(K^\times)^{2d}$ have this property. In the Gaussian field this follows directly from unique factorization: remove every prime power outside $S$, reduce the exponents of the finitely many primes above $S$ modulo $2d$, and use the finite unit group. Hence one $b\in K^\times$ satisfies
$$
x(R_\lambda)=b z_\lambda^{\,2d},\qquad z_\lambda\in K,
$$
for infinitely many of these $\lambda$.

Consider the smooth projective normalization $C_b$ of
$$
z^{2d}=x/b
$$
over $E_A$. It is geometrically connected. Indeed, over $\overline K(E_A)$ an odd prime divisor of $2d$ cannot be a power divisor of $x$, since the nonzero orders in $\operatorname{div}(x)$ are two. Nor is $x$ a square: such a square root would have divisor $(T)-(O)$, which is not principal for a nonzero point $T$ on an elliptic curve. The usual Kummer irreducibility criterion therefore applies.

Over each of $T$ and $O$ there are two geometric points of $C_b$, each with ramification index $d$. There is no further ramification. Riemann–Hurwitz gives
$$
2g(C_b)-2=2(2d-2)=4d-4,\qquad g(C_b)=2d-1\ge3.
$$
All the pairs $(R_\lambda,z_\lambda)$ are $K$-points of this fixed curve. They are distinct: if $[\lambda]P=[\lambda']P$ with different Gaussian primes of different norms, the nonzero endomorphism $[\lambda-\lambda']$ would kill $P$, impossible because it is an isogeny. Faltings' theorem now contradicts their infinitude. This proves (1), with a witness obtained from a nonzero valuation of $\alpha_\lambda$ for every sufficiently large split $\ell$.

## 4. Height control counts distinct study primes

Choose the witness place $v\mid p$ from the preceding proof. It has residue degree one. The height identity over the quadratic field, applied to $\alpha_\lambda$ or its inverse according to the sign of the valuation, gives
$$
2h_p(P)\log p
 =|v(\alpha_\lambda)|\log N(v)
 \le [K:\mathbf Q]h(\alpha_\lambda)
 =2h(\alpha_\lambda).
$$
Canonical-height functoriality for the degree-$\ell$ CM endomorphism gives
$$
h(\alpha_\lambda)
 \le 2\widehat h_{E_A}(R_\lambda)+C_{E_A}
 =2\ell\widehat h_{E_A}(P)+C_{E_A}.
$$
Because $h_p(P)\ge1$,
$$
\log p\le2\ell\widehat h_{E_A}(P)+C_{E_A}.                \tag{4}
$$

For all sufficiently large split $\ell\le(\log Y-C_{E_A})/
(2\widehat h_{E_A}(P))$, choose one witness from (1). Distinct such $\ell$ give distinct $p$: the sets $\{\ell,2\ell\}$ are disjoint for distinct odd primes, and $n_p$ has only one value. The prime number theorem in the progression $1\bmod4$ gives
$$
N_d(Y)\ge
\left(\frac{1}{4\widehat h_{E_A}(P)}+o(1)\right)
\frac{\log Y}{\log\log Y},
$$
which proves (2). Restoring the finitely many primes excluded when enlarging $S$ does not weaken the inequality.

## 5. The exact limitation for the rank-two Sha problem

Assume now that $E_A(\mathbf Q)$ has rank two, and choose a saturated $\mathbf Z_p$-basis $P_1,P_2$ of its completed free point group. At one of the sufficiently large ordinary primes above, formal logarithm identifies the completed local point group with $p\mathbf Z_p$. Define
$$
e_p=\min_i v_p(\log_{E_A}P_i)-1\ge0.
$$
The point localization on divisible groups is surjective, and its kernel is abstractly
$$
(\mathbf Q_p/\mathbf Z_p)\ \oplus\ \mathbf Z/p^{e_p}.
$$
This follows by putting its one-row integral matrix into Smith normal form. Let $\operatorname{Sel}_{\mathrm{str},p^\infty}$ be the kernel of localization at $p$ in the **usual** Selmer group. Applying the snake lemma to the usual Kummer exact sequence yields, without assuming finiteness of Sha,
$$
0\longrightarrow
(\mathbf Q_p/\mathbf Z_p)\oplus\mathbf Z/p^{e_p}
\longrightarrow \operatorname{Sel}_{\mathrm{str},p^\infty}
\longrightarrow \Sha(E_A/\mathbf Q)[p^\infty]
\longrightarrow0.                                             \tag{5}
$$
Consequently its corank is $1+c_p$, where
$c_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E_A/\mathbf Q)[p^\infty]$,
independently of $e_p$. An odd depth for one fixed point gives at most an upper bound on $e_p$; it does not bound $c_p$ in (5).

There is no omitted regulator parity implication. For any symmetric bilinear height form $H$, put $\ell_i=\log_{E_A}P_i$ and
$Z=\ell_2P_1-\ell_1P_2$. Direct bilinearity gives
$$
H(P_1,P_1)H(Z,Z)-H(P_1,Z)^2=\ell_1^2\det H.
$$
Replacing $Z$ by its primitive integral normalization changes this factor by another square. The depth of $\ell_1$ therefore enters the determinant change with an even multiplier. Nondivisibility or oddness of that depth alone cannot supply a regulator valuation parity.

Thus the proved infinite prime set is an original-point input, not a certified set of primes with finite Sha. A bridge must still control the independent global strict Selmer direction, the complete original quadratic coefficient, or another invariant which bounds $c_p$.

## Sources and relation to previous arguments

- José Felipe Voloch, *Elliptic Wieferich primes*, **Journal of Number Theory** 81 (2000), Theorem 1(ii), [author's text](https://www.math.canterbury.ac.nz/~f.voloch/Pdfs/wief.pdf), [DOI](https://doi.org/10.1006/jnth.1999.2471). Its covering argument is adapted here to Gaussian prime multiples, arbitrary $2d$, a prescribed ordinary support and the quantitative bound. The exact statement above is proved here, not quoted as his theorem.
- Gerd Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*, **Inventiones Mathematicae** 73 (1983), 349–366, [DOI](https://doi.org/10.1007/BF01388432), with erratum 75 (1984), 381. We use finiteness of rational points on each fixed curve of genus greater than one.
- The canonical height under isogeny, its bounded difference from half the $x$-height, the good-reduction formal group, and the prime number theorem in a fixed progression are used in their standard forms. No $abc$, GRH, p-adic-height nondegeneracy, BSD comparison or computational verification is used.
