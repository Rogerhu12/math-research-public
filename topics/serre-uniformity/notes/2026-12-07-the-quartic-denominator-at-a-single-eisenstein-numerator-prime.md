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
