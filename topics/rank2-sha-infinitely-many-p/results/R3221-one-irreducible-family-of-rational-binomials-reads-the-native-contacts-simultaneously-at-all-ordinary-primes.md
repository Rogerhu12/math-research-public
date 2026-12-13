# R3221 — One irreducible family of rational binomials reads the native contacts simultaneously at all ordinary primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-irreducible-family-of-rational-binomials-reads-the-native-contacts-simultaneously-at-all-ordinary-primes.md)。以下保留全部证明正文。

# One irreducible family of rational binomials reads the native contacts simultaneously at all ordinary primes

On $A:y^2=x^3+225$ use $G_0$, a fixed nonzero rational normalization of the genuine primitive conductor-$90$ source, and
$$
          h=\frac{x^3+900}{x^3-1800},\qquad
          \Delta=2\sqrt{-3},\qquad \theta=90/\Delta,\qquad R=|\theta|=15\sqrt3 .
$$
The [six-torsion reference comparison](../notes/2026-12-13-both-sides-of-the-genuine-six-torsion-reference-quotient-have-only-polylogarithmic-archimedean-cost-while-its-marked-valuation-reads-the-entire-original-moment.md) is used with the same invariant differential for both functions. Let $d_p$ be the order of the original ordinary trivial tame series $C_p$ and $b_p=v_p([X^{d_p}]C_p)$ with $[1+p]=1+X$. In particular $d_p$ is finite and at least $2+\operatorname{corank}_{\mathbf Z_p}\Sha(A/\mathbf Q)[p^\infty]$.

There are a fixed integer $M$ divisible by twelve and a single family of rational numbers $Z_k$, $k$ running through the sufficiently large multiples of $M$, with the following properties.

* $X^{3k}-Z_k$ is irreducible over $\mathbf Q$. Its splitting field has group of index at most two in $(\mathbf Z/3k)\rtimes(\mathbf Z/3k)^\times$ acting on all $3k$ roots. For each root $\alpha$, its absolute logarithmic Weil height satisfies $h_{\rm abs}(\alpha)\le\tfrac12\log k+O(1)$. The complex roots are equally spaced, each of the form
$$
                 R\zeta_{6k}^{2i+1}\big(1+O(7^{-k/2}/k)\big).
$$
* At every sufficiently large split $p$ with $p-1\mid k$ put $a=v_p(k)$. Among these same roots there is exactly one in $1+p\mathbf Z_p$, denoted $\alpha_{k,p}$. Its distance from one has the exact reading
$$
 v_p(\alpha_{k,p}-1)
     =v_p(C_p((1+p)^k-1))-a
     \ \ge\ d_p+(d_p-1)a .                                            \tag{1}
$$
For fixed $p$ equality to $b_p+d_p+(d_p-1)a$ holds as soon as $a$ is sufficiently large, uniformly in the rest of the weight. In particular
$$
 d_p<4\quad\Longleftrightarrow\quad
     \exists k\in M\mathbf Z_{>0},\ p-1\mid k:\quad
                     Z_k\notin(\mathbf Q_p^\times)^{p^{\,4a+3}}           \tag{2}
$$
where only weights from the stated range are used. Any finite list of such $p$ with $d_p<4$ has a *common* witnessing weight. This power failure suffices for finiteness of the whole usual primary.

Unlike a scale polynomial formed separately on each connected torsion kernel, this is a single irreducible polynomial over the rationals at a given weight, with every eligible marked place present. There is no auxiliary term in (1).

## A fixed normalization of the two real rows

For positive $6\mid k$ put $U_k=\partial^kG_0(O)/\partial^kh(O)$. These are nonzero rationals. There is a fixed $C\in\mathbf Q^\times$ such that
$$
                    C U_k^3=\theta^{3k}(1+O(7^{-k/2})).                 \tag{3}
$$
Indeed the six nearest poles in the two rows are the rotations of $\Omega/90$ and $\Omega/\Delta$, respectively, and their residues have weight one. If their residues at these two poles are $r_G,r_h$, take $C=(r_h/(\theta r_G))^3$. The marked residue of $G$ at that label is a nonzero rational number before the rational normalization $G_0$, which multiplies it by a rational multiple of $1/\sqrt{-3}$. This follows from the [old expression](../notes/2026-12-13-a-nonzero-first-derivative-reading-of-the-original-primary-obstruction-over-the-eisenstein-integers.md) $90^{-1}\sum t(d)E_1^*(z+\Omega d/90)$ with $t(-1)=-1$. Thus $\theta r_G$ is rational. For $h$ the residue is $2700/(6x^2 y)$ at $x^3=1800$, $y=\pm45$, so its **cube** is rational. This explains the cube in (3). The absolutely convergent ideal sums in the six-torsion comparison have first term one after normalization, and all other ideals have norm at least seven in either case. Bounding the tails by a fixed convergent ideal zeta sum proves (3).

At a sufficiently large split $p$ and $p-1\mid k$, the ordinary reference has unit derivative at weight $k$ and the true source has derivative valuation $v_p(C_p((1+p)^k-1))$ by the original unit restriction. The period is a unit and so is the removed Euler factor at every positive such weight. Hence
$$
       v_p(U_k)=v_p(C_p((1+p)^k-1))\ge d_p(1+v_p(k)).                   \tag{4}
$$
For sufficiently large $v_p(k)$ the leading term is strictly dominant and gives $b_p+d_p(1+v_p(k))$.

## One fixed ramification condition, invisible at all other study places

Fix once and for all one split prime $q$ large enough for (4) and outside the support of $C$. Put $d=d_q$, $B=b_q+d_q$. Choose $M$ divisible by $12$, by $q-1$, and by a sufficiently high power of $q$ that $v_q(U_k)=B+d v_q(k)$ for every positive multiple of $M$. This choice uses only finiteness of the order of a nonzero series at one place. Put
$$
            \lambda_k=1+q^{-B-1}
                           \left(\frac{q^k-1}{k(2q+1)^k}\right)^d,
             \qquad Z_k=1-CU_k^3-\lambda_k U_k .                       \tag{5}
$$
The denominator $2q+1$ is prime to $q$ and larger than $q$. Hence $\lambda_k$ tends to one at the real place and $v_q(\lambda_k)=-B-1-dv_q(k)$. It follows that $v_q(Z_k)=-1$. At all sufficiently large $p\ne q$ with $p-1\mid k$, lifting powers gives $v_p((q^k-1)/k)\ge1$, so $\lambda_k\equiv1\bmod p$. By (4), $C U_k^2+\lambda_k$ is a unit at that place. Thus
$$
                  v_p(Z_k-1)=v_p(U_k)
$$
exactly. The linear term keeps the original valuation, including at large depth, while the cube fixes the archimedean radius over the rationals. Since $12\mid k$, (3) gives $Z_k=-R^{3k}(1+O(7^{-k/2}))$, proving the complex root formula.

The valuation at $q$ proves irreducibility, for instance by applying Eisenstein to the reciprocal binomial. Write $m=3k$ and $L=\mathbf Q(\mu_m)$. Over $L$ the translations of a root form a subgroup of order $s\mid m$, so $\alpha^s\in L$. With $a_0=m/s$, this gives an abelian root field for $X^{a_0}-Z_k$, and the same is true for every divisor of $a_0$. No odd prime $l$ can divide $a_0$, since the real root of $X^l-Z_k$ generates a real field and its other conjugates are nonreal. If $4\mid a_0$, the quartic root field is normal and contains $i$. It is totally ramified at the odd prime $q$ by the same Eisenstein test, whereas $\mathbf Q(i)$ is unramified there, a contradiction by multiplicativity of ramification indices. Thus $a_0\le2$. The restriction to $L$ is surjective, giving the asserted index bound.

## Height and the simultaneous local roots

Here are details of the height bound. At a large good prime let $Q=p$ for split reduction and $Q=p^2$ for inert reduction. For either elliptic function $J=G_0,h$, the additive Taylor coefficient satisfies
$$
                       v_p([z^k]J)\ge -(k-1)/(Q-1).
$$
Indeed write the formal parameter as $t(z)=z+\cdots$. In the identity $t(pz)=[p](t(z))$, nonlinear coefficients of the integral $p$-series in degrees below $Q$ are divisible by $p$ by the ordinary and supersingular heights. Induct on the degree $k\ge2$ using the linear divisor $p^k-p$. In the term of degree $j\ge2$ in the $p$-series the lower factors cost at most $(k-j)/(Q-1)$ and, if $j\ge Q$, the loss of one from the divisor is allowed. Substitution into each integral germ proves the same bound. At the old primes both additive series have positive radius, and at infinity their coefficients are at most exponential. The inert losses are summable after division by $k$, and no nonintegral coefficient occurs for $k<Q$. The split losses through $k$ are at most $\tfrac12 k\log k+O(k)$ in log common denominator by the [split-prime sum](../notes/2026-12-13-a-single-rational-diagonal-inverse-of-optimal-gevrey-order-one-half-with-exactly-the-original-jet-denominators.md). Clearing both coefficients by this one denominator gives $h_{\rm abs}(U_k)\le\tfrac12 k\log k+O(k)$. In (5) the rational coefficients have logarithmic height $O(k)$, and a polynomial of degree three costs at most three times the height of $U_k$ plus $O(k)$ by clearing its common denominator once. Division by $3k$ for the radical proves the claim.

Finally the logarithm maps $1+p\mathbf Z_p$ isometrically to $p\mathbf Z_p$ in the sense of distance from the identity. Since $v_p(Z_k-1)\ge2(1+a)$ and $v_p(3k)=a$, the equation for $\alpha_{k,p}$ has exactly one solution in this group with the valuation in (1). A principal unit lies in $(\mathbf Q_p^\times)^{p^j}$ exactly when its difference from one has valuation at least $1+j$. Formula (4) proves (2), since if $d_p<4$ the exact linear function $b_p+d_p(1+a)$ eventually falls below $4(1+a)$. A common multiple of $M$ and sufficiently deep $(p-1)p^a$ for each of finitely many primes retains every strict inequality. The construction does not prove that the family has such local power failures at infinitely many different places.
