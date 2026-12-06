# A quartic denominator test at one numerator prime for the actual Eisenstein Cartan field

Let $E/\mathbf Q$ be non-CM, $J=j(E)=m/n$ in lowest terms, $n>0$, and put $X=m-1728n$. Suppose $p>37$ is exceptional, $p\equiv5\bmod12$, with actual Cartan quadratic field $M=\mathbf Q(\sqrt{-3})$. Write $\eta=\operatorname{sgn}(X)$. For a prime $s\equiv1\bmod4$ and a unit $x$ square modulo $s$, write $[x]_{4,s}=x^{(s-1)/4}\in\{\pm1\}$ in $\mathbf F_s$. For every prime $\ell\ne p$ with
$$
 \ell\equiv p\bmod24,\qquad (\ell/p)=1,\qquad
 v_\ell(m)>0,\quad 3\nmid v_\ell(m),
$$
both symbols on the left are defined and
$$
 [n]_{4,\ell}=[n]_{4,p}=
 \begin{cases}\chi_{-3}(n)&p\equiv5\bmod24,\\
 1&p\equiv17\bmod24.\end{cases}                                      \tag{1}
$$
The hypotheses place no bound on $m,n$, or the other bad primes. This uses the same global linear marking at the residual and numerator primes.

## 1. A prime-to-six isogeny and its multiplier at the residual prime

Use the rational model $E_*:y^2=x^3-3kx-2k$, $k=m/X$. R21 and the [simultaneous marking argument](2026-12-07-a-simultaneous-symplectic-restriction-on-the-actual-eisenstein-numerator.md) give an actual $G_\mathbf Q$-isomorphism
$$
 T:E_*^{(u)}[p]\longrightarrow A_d[p],\qquad A_d:y^2=x^3+d^2 .
$$
The rational cubic twist comes from the cubic projection of the oriented linear character. Its quadratic projection extends with value $+1$ at complex conjugation, so $u>0$ may be chosen. Let $s_T$ be the Legendre sign of the Weil multiplier of $T$; this choice is kept throughout. R1927 gives $X=\eta\,3V^2$ for an integer $V>0$: indeed the discriminant character is $[X/n]$, the Cartan sign is $[-3]$, and their product is $[-\eta\,\operatorname{sf}(n)]$. The ramification of $u$ outside $6p$ gives
$$             [u]=[2^a3^bp^c |m| V],\qquad a,b,c\in\{0,1\}.         \tag{2}
$$
At $s\mid m$, $s\nmid6p$, its inertial quadratic sign is ramified exactly for $v_sm$ odd, since the model has discriminant valuation $2v_sm$ and cubic twist has odd inertia. At $s\mid X$, the discriminant has valuation $-3v_sX$ on the given model, $v_sX$ is even, and the quadratic sign ramifies exactly when $v_sX/2$ is odd. At $s\mid n$ the model is multiplicative and the relative quadratic sign is unramified. The remaining primes have good reduction. These conditions and positivity give (2).

Put $L=\mathbf Q_p(p^{1/12})$, with residue field $\mathbf F_p$. Both curves acquire good supersingular reduction over $L$. Indeed their integral $j$ gives potentially good reduction, in residue characteristic $p>37$ the inertia order divides $12$, and the original Cartan condition rules out potentially ordinary reduction. Equivalently scale the integral short equations by the appropriate power of the chosen twelfth root. The $G_L$-isomorphism extends to the finite flat $p$-kernels with its Weil pairing since $e(L)=12<p-1$ (Raynaud, Corollaires 3.3.3 and 3.3.6). Every automorphism of a supersingular $p$-kernel over $\mathbf F_p$ has square Weil multiplier: on its two-dimensional Dieudonné module it commutes with nonzero rank-one nilpotent Frobenius, whose invertible centralizer has square determinant. Thus one can compute $s_T$ with any $\mathbf F_p$-isogeny of degree prime to $p$ between the two reduced curves. [Freitas and Mocanu, Proposition 8.5](https://arxiv.org/pdf/2509.04294#page=35).

Here one can take an isogeny $\phi$ of degree $D$ prime to $6p$. Both reductions have characteristic polynomial $t^2+p$, so an $\mathbf F_p$-isogeny exists. At $s=2,3$ the order $\mathbf Z_s[\pi]$ for $\pi^2=-p$ is the maximal order of $\mathbf Q_s\otimes\mathbf Q(\sqrt{-p})$ since $p\equiv1\bmod4$ and its global discriminant is $-4p$. Each of the two $s$-adic Tate lattices is free of rank one over this order, including the split case by its idempotents. The rational Frobenius centralizer $\mathbf Q(\sqrt{-p})$ therefore has a scalar at each of $2,3$ correcting the initial map of lattices to an isomorphism. By weak approximation choose a single element making both corrections, an open condition. Clear the other denominators. Integrality at $s$ suffices to remove any factors $s$ from a remaining common denominator: an integral map divisible by $s^c$ on the Tate module kills the full $s^c$-torsion and factors through $[s^c]$. Finally remove the purely inseparable Frobenius part, an endomorphism here since the curve is over $\mathbf F_p$. A separable isogeny of supersingular elliptic curves has degree prime to $p$.

Every odd $s\mid D$ with odd exponent has $(-p/s)=1$. If $t^2+p$ is irreducible modulo $s$, its order acts as the unramified quadratic maximal order on the $s$-adic lattices and their relative index has even $s$-valuation. Quadratic reciprocity for $p\equiv1\bmod4$ now gives $(D/p)=(-1/D)$. Both reduced curves have precisely one nonzero rational $2$-torsion point since $\#E(\mathbf F_p)=p+1\equiv2\bmod4$. Their discriminants are nonsquares. Let $\Delta_*,\Delta_A$ denote their classes in $\mathbf F_p^\times/(\mathbf F_p^\times)^{12}$. The isogeny identity $\Delta_*=\Delta_A^{D}$ makes
$$ s_T=(D/p)=(-1/D)=[\Delta_*/\Delta_A]_{4,p}.                      \tag{3} $$
Indeed the quartic symbol of $\Delta_A^{D-1}$ is $(-1)^{(D-1)/2}$. This identity holds over the actual finite residue field. [Fukuda and Yoshikawa, Corollary 6.1](https://arxiv.org/pdf/1503.06449#page=21).

For a rational nonzero $z$ write $z_0=z/p^{v_pz}$. On passing to good models over $L$, the reduced discriminant classes are exactly the unit parts of the original discriminants. One can divide by powers of $p^{1/12}$ to scale; changing a remaining unit frame only multiplies by a twelfth power. They are thus the unit parts of $1728^2m^2nu^6/X^3$ and $-432d^4$. Using $X=\eta3V^2$ and $p\nmid n$, their quotient modulo fourth powers is $-\eta n(m_0 u_0 V_0)^2$. In particular $-\eta n$ is a square and since $(-1/p)=1$ the same holds for $n$. With (2) and $(3/p)=-1$ equation (3) reads
$$             s_T=[-\eta n]_{4,p}\,(2/p)^a\,(-1)^b.                 \tag{4} $$
This calculation includes $p\mid mX$.

## 2. The same multiplier at the numerator prime

Here $\ell\ge5$, $\ell\nmid 6pXn$, and $\ell\equiv2\bmod3$. Both source and target have defect three after the prescribed global quadratic twist. Indeed the target has cubic inertia, which the oriented marking identifies with the nontrivial cubic part of the source. $A_d$ has a rational point of order three. The criterion of Freitas–Kraus gives
$$
 s_T=\left(\frac{\operatorname{unit}_\ell(-2m u/X)}{\ell}\right).
                                                                        \tag{5}
$$
In detail, $(\ell/p)=1$, $(3/p)=-1$, and the source has a local point of order three exactly when $-6$ times its minimal unit $c_6$ is a square. Since $c_6=1728(m/X)u^3$, the square class after extracting its unit is the displayed one. Minimizing changes this unit by a sixth power. [Freitas and Kraus, Theorems 1(i) and 2(A)](https://arxiv.org/pdf/1607.01218#page=13).

By (2), (5) becomes
$$
 s_T=(-6\eta\,\operatorname{sgn}(m)/\ell)\,(V/\ell)
                         (2/\ell)^a(3/\ell)^b .
$$
Here $(p/\ell)=(\ell/p)=1$, and $m|m|$ contributes its sign since its unit is a square up to sign. Now $X\equiv-1728n\bmod\ell$ gives $V^2\equiv-\eta\,24^2 n\bmod\ell$. Hence $n$ is square at $\ell$ and $(V/\ell)=(24/\ell)[-\eta n]_{4,\ell}$. Signs disappear since $\ell\equiv1\bmod4$ and $(-6\cdot24/\ell)=1$. Comparing (4) and (5), $\ell\equiv p\bmod24$ identifies $(2/\ell),(3/\ell)$ and the quartic value of $-\eta$ at the two primes. This proves the first equality of (1).

Finally, at each $q\mid n$ the Tate prime satisfies $q\equiv\chi_{-3}(q)\bmod p$. Indeed its actual semisimplified Frobenius has eigenvalues $1,q$ up to twist. Inside the nonsplit Cartan it is scalar, while the exterior coset has trace zero. The Cartan field is unramified there and divides the two cases by $\chi_{-3}(q)$. R2 gives $p\nmid n$ and $(n,6)=1$, so multiplicativity gives $n\equiv\chi_{-3}(n)\bmod p$. Raising to $(p-1)/4$ proves (1).

## 3. A family with one prescribed numerator test and a genuine pole

Fix any $p>37$, $p\equiv5\bmod12$. There are nonintegral non-CM invariants with an arbitrarily large square denominator to which (1) applies as a contradiction. All residual primes greater than $37$ are surjective for these examples. The construction can keep the local representations at $2,3,p$ equal to those of a fixed CM curve and gives an allowed Tate marking at the pole.

Choose a prime $\ell\equiv p\bmod24$, $\ell\equiv4\bmod p$ by CRT and Dirichlet. Choose a prime $q\equiv1\bmod12p$ which is a nonsquare at $\ell$. Choose two distinct primes $v_1,v_2\equiv11\bmod12$, coprime to $6p\ell q$, and put $V'=v_1v_2$. We impose the following further residue conditions:
$$
 V'\equiv q^p+\ell\bmod\ell^2,\qquad
 V'\equiv v_0\bmod q,\quad -1728v_0^2\equiv1\bmod q,\qquad
 V'\equiv q^p(1+M_0^6)\bmod M_0^7,\quad M_0=(6p)^k .
$$
The second condition is possible since $(-3/q)=1$. The last is $1\bmod12$, consistent with the two prime factors being $11\bmod12$. Fix $v_1$ coprime to the moduli; CRT and Dirichlet then supply infinitely many $v_2$. Take $k$ as large as required.

Set
$$ J=1728\{1-(V'/q^p)^2\},\quad
 m=1728(q^{2p}-V'^2),\quad n=q^{2p}.
$$
These are reduced terms, $v_\ell(m)=1$, and $X=-1728V'^2$. Nonintegrality gives non-CM. Any exceptional prime $r>37$ must divide $v_q(n)=2p$ by the Tate unipotent criterion (a pole at $r$ itself is impossible). Thus $r=p$. R1927 gives its Cartan field from the square denominator, $J<1728$ and $[X]=[-3]$, namely $M$. But $[n]_{4,p}=1$ and $[n]_{4,\ell}=(q/\ell)^p=-1$. This contradicts (1).

For the local assertions, the Tate period at $q$ is $q^{2p}$ times a unit with residue one, since $-1728 V'^2\equiv1\bmod q$. This unit is a $p$th power by Hensel, and $\mu_p\subset\mathbf Q_q$. The Tate representation at the pole is thus projectively trivial. All primes $v_i$ of $V'$ are $3\bmod4$, and at them $j=1728$ in the residue field; they introduce no split Gaussian contact prime. At $2,3,p$, put $z=V'/q^p$. For increasing $k$, $z=1+M_0^6+O(M_0^7)$ at all three places and $k_*=m/X=1-z^{-2}=2M_0^6+O(M_0^7)$. After scaling the two coefficients of $E_*$ by $M_0^{-4}$ and $M_0^{-6}$, the short equation tends to $y^2=x^3-4$, a nonsingular rational CM model with CM field $M$. The scheme of ordered $p$-torsion bases with fixed pairing is finite étale over the characteristic-zero smooth locus, and its finite Galois action is locally constant on each of these three local fields. Thus for $k$ large the asserted local representations hold. This construction asserts the global exclusion and the stated local compatibilities.


## 4. Both extraneous local square-class exponents vanish

In (2) one always has $a=c=0$. At $2$ the curve $A_1:y^2=x^3+1$ has good reduction after adjoining $c_0=\sqrt[3]{2}$: the substitution $x=c_0^2 X$, $y=2Y+1$ gives $Y^2+Y=X^3$, whose discriminant is a $2$-unit. Over the strict unramified base there is a single tame extension of degree three. The rational cubic twist $A_d$ also becomes isomorphic to $A_1$ over an extension of degree dividing three of that base, so it has good reduction over this same tame extension. The true isomorphism $T$ gives the same property for $E_*^{(u)}$. More explicitly, both curves have potentially good reduction, so the action of inertia on their $p$-adic Tate modules is finite. A finite inertia group injects on $p$-torsion, since the kernel of reduction modulo $p>37$ is torsion-free. Néron–Ogg–Shafarevich for the extension therefore gives good reduction there. For any discriminant of a model over $\mathbf Q_2$, good reduction over a field of ramification index $e=1$ or $3$ gives $12\mid e v_2(\Delta)$ by the discriminant change of frame. In particular $4\mid v_2(\Delta)$. On our original twisted equation this valuation is
$$ 12+2v_2(m)-6v_2(V)+6v_2(u),$$
because $n$ is odd. This proves $a=0$ in (2).

At $p$, R294 (294.8) excludes $J\equiv1728\bmod p$ since $p\equiv1\bmod4$. In particular $p\nmid XVn$. Let $D_0$ be the valuation of the minimal discriminant of $E_*$ at $p$; $D_0\equiv2v_p(m)\bmod12$. Put $T_0=p^2-1$. By R294 (294.4)–(294.5) the two actual linear inertia characters are $\omega_2^{B_0}$ and $\omega_2^{pB_0}$, $B_0=1-D_0T_0/12$. The two characters of $A_1$ are $\omega_2,\omega_2^p$, with exponent $1$ referring to the same chosen tame parameter. The ratio prescribed by R21 has order dividing six. Since $D_0$ is even, comparison modulo $T_0/6$ pairs the two characters in the displayed order or its simultaneous reverse: $p-1<T_0/6$, so the opposite pairing is impossible. The quadratic projection $\nu^3$ thus restricts to $\omega_2^{-D_0T_0/4}$ or its $p$th power. It ramifies precisely when $D_0\equiv2\bmod4$, equivalently $v_p(m)$ is odd. Since $p\nmid V$, this proves $c=0$, including $p\mid m$. We have obtained
$$                            [u]=[3^b|m|V].                           \tag{6} $$

Take any $\ell\ne p$, $\ell\equiv5\bmod12$ with positive $v_\ell(m)$ prime to three. Let $r_\ell=0$ if $v_\ell(J)\equiv v_\ell(d^2)\bmod3$ and $r_\ell=1$ otherwise. Recall $d$ is the rational cubic-twist parameter in the actual fixed target $A_d$. The discriminant valuations modulo three, $2v_\ell(m)$ and $4v_\ell(d)$, give exactly the index $r_\ell$ in Freitas–Kraus Theorem 1. Formula (5) acquires the additional factor $(\ell/p)^{r_\ell}$ if $(\ell/p)=-1$. In (4) one now has $a=0$, and at $\ell$, $(3/\ell)=-1$ since $\ell\equiv5\bmod12$. The quadratic signs $\eta$ and $\operatorname{sgn}(m)$ are squares at $\ell$. Substituting (6), and using $V^2\equiv -\eta24^2 n\bmod\ell$, we obtain the single formula
$$       (\ell/p)^{r_\ell}=[-\eta n]_{4,p}\,[-\eta n]_{4,\ell}.       \tag{7} $$
All these quartic symbols are defined: the equality for $V^2$ proves this at $\ell$, and the two nonsquare discriminants in (3) prove it at $p$. This gives (1) when $\ell\equiv p\bmod24$ and $(\ell/p)=1$, and also determines the actual local direction at every such nonsquare prime. For example, if $n=1$ and $J>1728$, every inert $\ell\ge5$ dividing the cubefree part of $m$ is $5\bmod12$, since $V^2\equiv-24^2\bmod\ell$. Any such $\ell$ with $\ell\not\equiv p\bmod8$ must be a quadratic nonresidue modulo $p$ and must have $r_\ell=1$. At a nonresidue with $\ell\equiv p\bmod8$, one has $r_\ell=0$.

There is a useful local boundary on examples of this positive integral branch. On a good supersingular model over the tame extension at $2$ used above, $v_2(a_1)>0$ and all Weierstrass coefficients are integral. In the normalization $v_2(2)=1$, if $v_2(a_1)=1/3$ or $2/3$, then $c_4=(a_1^2+4a_2)^2-24(2a_4+a_1a_3)$ has valuation $4v_2(a_1)$. If $v_2(a_1)\ge1$, it has valuation at least four. Since the good discriminant is a unit, positive $v_2(J)$ must belong to $\{4,8\}\cup[12,\infty)$. In particular $J=1728(1+w^4)$ with $w$ odd, which has $v_2(J)=7$, is already locally excluded. It contributes no further application of (7).


## 5. A dyadic exclusion with no conductor bound in the positive integral branch

Suppose $J>1728$ is an integer. Every original example with $K=M$ and $p\equiv5\bmod12$ has $J=1728+48v^2$ with $v$ a positive odd integer. For $p\equiv17\bmod24$ it necessarily satisfies
$$                              (2/v)=1 .                              \tag{8} $$
In particular $v\equiv3,5\bmod8$ is excluded for every such $p$, with no bound on the prime factors of $J$ or $J-1728$.

For the shape, $X=3V^2$ by §1. When $V$ is odd, $J$ is a $2$-adic unit. The curve then has potentially good ordinary reduction, admits a good quadratic twist over $\mathbf Q_2$, and on this twist Frobenius has ordinary trace $1$ or $-1$. Indeed the geometric ordinary special fibre in characteristic two has automorphism group $\{\pm1\}$, so finite inertia acts by scalars and its quadratic character extends over the decomposition group (equivalently, use an ordinary model for the given unit $j$ and then its quadratic twists). This conflicts with the trace zero in the outer coset since $2$ is inert in $M$. For even $V$ its valuations $1,2,3,\ge4$ give $v_2(J)=2,4,7,6$, respectively. At $v_2(V)=3$, after extracting the common $2^6$ the remaining sum has valuation one. The end of §4 leaves only $V=4v$ with $v$ odd.

Let $k=(36+v^2)/v^2$. Using (6), an odd $2$-adic representative of the rational twisting class $u$ is $U=3^{b+1}(36+v^2)v$. The short equation with this representative has $(v_2c_4,v_2c_6,v_2\Delta)=(4,6,8)$, and is minimal since $v_2\Delta<12$. Its semistability defect is exactly three. Section 4 shows it divides three, and $12\nmid8$ rules out good reduction. Its nontrivial order-three inertia fixes exactly one line in the actual three-torsion: the reduction on $3$-torsion is nontrivial, since the kernel of $\operatorname{GL}_2(\mathbf Z_3)\to\operatorname{GL}_2(\mathbf F_3)$ is torsion-free, and a nontrivial unipotent fixes one line. Inertia acts trivially on the line. Frobenius acts by a sign. Consequently exactly one of this curve and its unramified quadratic twist by $5$ has a $\mathbf Q_2$-rational point of order three.

Apply Freitas–Kraus Theorem 2(B)(3) separately to $U$ and $5U$. The four accepted pairs $(\widetilde c_4\bmod32,\widetilde c_6\bmod16)$ are $(29,15),(5,3),(13,7),(21,11)$. They are computed by $\widetilde c_4=9kU^2$ and $\widetilde c_6=27kU^3$. Testing the odd classes modulo $32$ gives the following full table; the entries are constant on the displayed classes modulo $8$:

| $v\bmod8$ | $b$ | which curve has the $3$-point |
|---:|---:|---|
| $1$ | $1$ | unramified twist |
| $3$ | $0$ | unramified twist |
| $5$ | $1$ | original twisted curve $E_*^{(u)}$ |
| $7$ | $0$ | original twisted curve $E_*^{(u)}$ |

For the other choice of $b$ neither pair is on the accepted list. Thus $(-1)^b=-(-1/v)$. The index $t$ of Freitas–Kraus Theorem 1 at $2$ satisfies $(-1)^t=-(-2/v)$, since $A_d$ has its rational $3$-point. For $p\equiv17\bmod24$ one has $(2/p)=1$ and $(3/p)=-1$; the local multiplier is $(-1)^t$, while (4) gives $s_T=(-1)^b$ since $[-1]_{4,p}=1$. This proves (8). For $p\equiv5\bmod24$, the same comparison gives $(-1)^{r_2}=-(2/v)$. Here $r_2=0$ means $v_2(d^2)\equiv2\bmod3$, and $r_2=1$ means $v_2(d^2)\equiv0\bmod3$. Indeed the two possible target valuations come from defect three. If $v_2(d^2)\equiv1\bmod3$, the curve would be locally isomorphic to $y^2=x^3+16$, which has good reduction at two via $x=4x',y=8y'+4$. The remaining two valuations are distinguished by the equality modulo three of $8$ and $4+4v_2(d)$.

Here is the exact finite arithmetic for the table. Each residue computation uses positive integer representatives. The assertions check all $16$ input classes, both rational quadratic twists at two, and the unramified twist.
~~~javascript
const accepted = new Set(["29,15", "5,3", "13,7", "21,11"]);
for (let v = 1; v < 32; v += 2) {
  let inv = 1;
  while ((inv * v * v) % 32 !== 1) inv += 2;
  const k = (36 + v*v) * inv % 32;
  for (const b of [0, 1]) {
    const found = [1, 5].map(h => {
      const U = h * 3**(b+1) * (36+v*v) * v % 32;
      return accepted.has([9*k*U**2 % 32, 27*k*U**3 % 16].join(","));
    });
    const expected = b !== Number(v%4 === 1) ? [false, false]
      : [v%8 >= 5, v%8 <= 3];
    if (String(expected) !== String(found)) throw Error([v,b,found].join(";"));
  }
}
~~~
