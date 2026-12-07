# One fixed division-function differential on infinitely many split primes for the original weighted trace

Date: 2026-12-07 (Asia/Taipei). A Galois difference eliminates the logarithms in the [whole original orbit formula](2026-12-07-the-original-whole-derivative-as-one-etale-orbit-of-logarithms-and-higher-moments.md). On infinitely many split primes the same fixed multiplication map works. The resulting finite-field trace still contains the original degree-34 weights.

## 1. Scope of the one-section calculation

Let $E:y^2=x^3+17,\ K=\mathbf Q(\sqrt{-3})$, and use the original section $S=-\prod_{c\in C}\sigma(cz)/84$ and the notation $b=\bar\pi,\ Z=Z_S,\ M=M_S,\ C_r$ of the whole orbit formula. Its proof for this individual section applies to every split good $p>7$, $p\ne13$. Indeed the only theta-core scalar it requires is $\nu_S|_{p\mathbf Z_p}=b^{-1}[\pi/b]_*\nu_S$, proved by R300 (6) for this actual section; the separate stronger ray condition in the two-degree-17 calculation paid for the scalar on both degree-17 inputs. The torsion-root construction uses the primitive cubic unit, $p\equiv1\bmod6$ and the good ordinary CM decomposition. The six marks have norms $1,3,4,7,7,12$, all prime to $p$, and $p\nmid34$. The unit masses, translation kernels, integral derivatives and unramified phases used in the single-section argument thus apply here.

Write $L=K(E[b]),\ G=\operatorname{Gal}(L/K)=\mathbf F_p^\times$, $I=L^{\mu_6}$, $h=[I:K]=(p-1)/6$. Choose a nonzero $Q\in E[b]$. By the actual zero total unit mass,
$$
 M=M(Q)\in I,\qquad \operatorname{Tr}_{I/K}M=0 .
$$
For an integer $g>1$ prime to $p$ whose image generates $G/\mu_6$, write $\sigma Q=gQ$ for the corresponding automorphism. Define the specific algebraic number
$$
 H=\frac1h\sum_{j=0}^{h-1}j\,\sigma^{-j}M\in I.
$$
Then $\operatorname{Tr}H=0$ and $(\sigma^{-1}-1)H=M$ by subtracting the two cyclic sums and using $\sum_j\sigma^jM=0$. In particular $H$ is integral at the distinguished $p$-adic places. Its absolute logarithmic height is $O_E(1+\log p)$: all conjugates of the genuine $M$ are uniformly bounded at infinity and have uniform denominators away from $p$, by the compatible-theta height proof applied to the six-factor product. They are integral at both places over $p$. At each archimedean place the displayed numerator divided by $h$ is $O_E(h)$, and the added finite denominator divides $h$.

## 2. Exact logarithmic cancellation

Use the original rational division function
$$
 R_g(P)=S(gz)/S(z)^{g^2}=(-1/84)^{1-g^2}\prod_{c\in C}r_g(cP),
 \qquad A_g(P)=g^{-2}D\log R_g(P).
$$
Its zeros and poles avoid the nonzero $b$-kernel when $p\nmid g$. At the distinguished place $A_g(Q)$ is integral. Indeed multiplication by $g$ is étale there, the fixed and pulled-back divisors avoid these nonzero points even after reduction, and $r_g$ is normalized by its $p$-unit leading coefficient. The zeta division identity including its quasi-period correction gives exactly
$$
               Z(gQ)=g Z(Q)+g^{-1}D\log R_g(Q).
$$
Since $v_p(Z)=-1$, the ratio $1+A_g(Q)/Z(Q)$ lies in $1+p\mathcal O$ componentwise. Use the semilocal trace over $L\otimes_K K_\pi$ and let $\sigma$ permute its components. The trace pairing is invariant under this operation. The actual logarithmic term becomes
$$
 \operatorname{Tr}(M\log_p(pZ))
 =\operatorname{Tr}\big(H\log_p(Z(gQ)/Z(Q))\big)
 =\operatorname{Tr}\big(H\log_p(1+A_g(Q)/Z(Q))\big),
$$
since $\operatorname{Tr}H=0$ kills $\log_p g$. Consequently the whole original derivative, with $C_1=0$, is
$$
 \boxed{\quad b\log_p(1+p) J_S
 =\sum_{n\ge1}\frac{(-1)^{n-1}}n
   \operatorname{Tr}_{L/K}\!
   \left(\frac{H A_g(Q)^n+M C_n(Q)}{Z(Q)^n}\right).\quad}         \tag{1}
$$
Every numerator in this series is integral at the distinguished place. All traces are ordinary global algebraic traces; their sum converges after the selected embedding, with tail valuation at least $\min_{n>R}(n-v_p n)$ after truncation at $R$. In particular
$$
              b J_S\equiv
                 \operatorname{Tr}_{L/K}\!
                 \left(\frac{H A_g(Q)}{p Z(Q)}\right)\pmod p.       \tag{2}
$$
Only one residual digit of that rational-function numerator and denominator is required. The additive coordinate in the denominator has a direct recipe: $pZ(Q)=-\sum_{c\in C}c\,d_{cQ}$, where $d_T=D^2r_b(T)/(2Dr_b(T))$. At the distinguished place its reduction is $-34\,\bar d_Q$. To see this, $\bar d_T$ is additive on the $b$-kernel: expand $d\log(r_b(P+T)/r_b(P))$ at $O$ as in the marked-transfer calculation, whose reduced constant is $\bar d_T$ and adds under translation. Equivalently, $d_{T+R}-d_T-d_R=-p\,m(T,R)$ by zeta addition on nonvertical tame lifts in the étale kernel. The action of $c$ on $E[b]$ is the scalar whose residue at $\pi$ is $\bar c$, hence $\sum c\,\bar d_{cQ}=(\sum c\bar c)\bar d_Q$. The denominator is nonzero. Both (1) and (2) retain the trace against $H$, which is determined above from $M_S$.

## 3. A single fixed $g$ on infinitely many actual ordinary primes

The following elementary sieve argument ensures that (1) can use one fixed rational $A_g$ on an infinite set. It does not require a primitive-root conjecture. Fix $a_j=2,3,5,7,11$ and form seventeen fixed integers
$$
                    g_t=\prod_{j=1}^5 a_j^{\,t^{j-1}},\qquad 1\le t\le17.
$$
For at least one $t$, the image of $g_t$ generates $\mathbf F_p^\times/\mu_6$ for infinitely many good split $p\equiv7\bmod36$.

Here are the distribution inputs and details. Restrict to $x/2<p\le x$ in this progression and put $h=(p-1)/6$, which is prime to 6. For squarefree $d$ prime to 6, $d\mid h$ selects the single reduced CRT class $p\equiv7\bmod36,\ p\equiv1\bmod d$ modulo $36d$. Its main term in the prime count is the unsifted progression main term times $1/\varphi(d)$. Bombieri–Vinogradov gives a total absolute error $O_A(x/(\log x)^A)$ up to $d\le x^{0.49}$, by its usual maximum over reduced classes, applied at both endpoints. The local densities $1/(\ell-1)$ at $\ell\ge5$ have sieve dimension one by Mertens' product theorem. Apply the lower linear sieve with level $x^{0.49}$ and sifting limit $z=x^{1/5}$. Its parameter $s=2.45>2$, so $f(s)=2e^\gamma\log(s-1)/s>0$; the total remainder is bounded by the above error. Thus $\gg x/(\log x)^2$ such primes have every factor of $h$ greater than or equal to $x^{1/5}$. One may remove the endpoint by an arbitrarily small shift, or note that $h<x/6$ already implies at most four prime factors counted with multiplicity.

For completeness the group-size exception estimate is elementary. Let $\Gamma_p$ be the subgroup generated by the five $a_j$ modulo $p$. There are $O(Y^{6/5})$ primes $p\nmid\prod a_j$ for which $|\Gamma_p|\le Y$. Take all distinct integers $\prod a_j^{e_j}$, $0\le e_j<m$, with $m=\lceil(2Y)^{1/5}\rceil$. Their number is at least $2Y$ and $O(Y)$ for $Y\ge1$, and logarithms of all nonzero absolute differences are $O(m)$. By the pigeonhole principle (or Cauchy–Schwarz), at least a constant times $Y$ pairs coincide modulo each such $p$. The logarithm of the product of all differences is $O(Y^2m)$ and is at least the sum of these counts times $\log p$. This proves the bound. If $\Gamma_p$ and $\mu_6$ do not generate $\mathbf F_p^\times$ at a sifted prime, the index has a prime divisor $\ell\mid h$ with $\ell\ge x^{1/5}$. Thus $|\Gamma_p|\le x^{4/5}$, giving $O(x^{24/25})$ exceptions. All remaining sifted primes have the five given generators on the quotient.

For each prime $\ell\mid h$ choose discrete indices for the $a_j$ in the cyclic quotient of order $\ell$. They are not all zero. Failure of $g_t$ to generate this quotient means that $t$ is a root of the resulting nonzero polynomial of degree at most four over $\mathbf F_\ell$. For large $x$, $\ell>17$, so at most four of the seventeen candidate integers fail for each $\ell$. There are at most four such primes, leaving at least one $g_t$ that generates the cyclic group of order $h$. Pigeonholing the finite list over the infinitely many sifted primes proves the assertion. The sieve gives a fixed operator and a prime set; it does not supply a nonzero value of (2).

The analytic inputs used above are the classical Bombieri–Vinogradov theorem and the dimension-one lower linear sieve. For the latter lower function and error hypotheses see the source statement in [Matomäki and Zuniga–Alterman, *Weighted sieves with switching*, Lemma 2.5](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C).

## 4. The actual residues lie on a fixed tame set

For this fixed $g$, put $\mathcal T=\operatorname{Supp}(\operatorname{div}S\cup[g]^*\operatorname{div}S)$, using effective section divisors. It includes $O$ and consists of torsion of bounded order depending on $g$ and the six original marks. Discarding finitely many additional primes allows their distinct geometric points to remain distinct in reduction. For $V=H,M$ put
$$
 k_Q(P)=\frac{y_P+y_Q}{x_P-x_Q},\qquad
 B_{n,V}(P)=\sum_{Q\in E[b]\setminus\{O\}}\frac{V(Q)}{Z(Q)^n}\,k_Q(P).
$$
Here $H(Q)$ is the explicit cyclic sum on each point. The differential $k_Q\omega$ has simple poles at $Q,O$ with residues $1,-1$. The apparent pole at $-Q$ is removable. Each $B_{n,V}$ is rational over $K$ by Galois equivariance. The only poles of $A_g^n$ are in $\mathcal T$, of order at most $n$, and $C_n$ has the same bound there: $D^{j-2}x(cP)$ has poles of order at most $j$ at the $c$-kernel and the Bell polynomial is homogeneously weighted of degree $n$. For every $n\ge1$ the trace in (1) therefore equals
$$
 -\sum_{T\in\mathcal T}\operatorname{Res}_T
       \left((B_{n,H}A_g^n+B_{n,M}C_n)\omega\right).
$$
This is the algebraic residue theorem on the proper curve, since the residues at the remaining poles $Q$ are exactly the individual original trace summands. The same fixed points suffice for all $n$ and all primes in the asserted infinite set. At the distinguished place the regular local coefficients of $B_{n,V}$ at those tame points, and also its possible polar coefficient at $O$, are divisible by $p^n$: the kernel $k_Q$ has integral expansions there in good integral parameters after extracting its indicated simple pole, since the étale nonzero $b$-points do not meet the tame points in reduction. Thus finite precision needs only finitely many jets at these points.

For the first digit one can reduce the $H$-dependence further. On the special fiber use
$$
 \mathcal B_V(P)=\sum_{Q\ne O}\frac{\bar V(Q)}{\bar d_Q}k_Q(P),\qquad V=H,M .
$$
The functions are $\mu_6$-invariant. The sum of their residues at the $Q$ is zero, and $\mathcal B_V(O)=0$, since $k_Q=-t^{-1}+O(t)$ there. More explicitly, for $X=x^3$, $X_Q=x_Q^3$,
$$
 \mathcal B_V(X)=\sum_{Q\,\bmod\,\mu_6}
           \frac{6\,\bar V(Q)y_Qx_Q^2}{\bar d_Q(X-X_Q)} .
$$
This follows by first pairing $Q,-Q$ and then summing the three cube rotations. Hence $\mathcal B_V=P_V(X)/D_b(X)$, where $D_b(X)=\prod_{Q\bmod\mu_6}(X-X_Q)=\bar r_b/\bar b$ and $\deg P_V< (p-1)/6$. At each root $P_V(X_Q)=\bar V(Q)\bar g_b(Q)/\bar d_Q$, because $D X=6yx^2$. Applying the residue theorem to (2) as above gives
$$
 bJ_S=\frac1{34g^2}\sum_T\operatorname{ord}_T(R_g)\mathcal B_H(T)\pmod p .
$$

Trace $\mathcal B_H\omega$ under the separable map $[g]$ on the special curve. At a nonzero $b$-point $P=gQ$ its residue is $\bar H(g^{-1}P)/\bar d_{g^{-1}P}=g(\bar H(P)+\bar M(P))/\bar d_P$. The remaining difference is a holomorphic differential, so
$$
  g^{-1}\sum_{gR=P}\mathcal B_H(R)=g(\mathcal B_H(P)+\mathcal B_M(P))+k,
 \qquad k=g^{-1}\sum_{R\in E[g]}\mathcal B_H(R).
$$
The constant uses $P=O$. With $\operatorname{div}R_g=[g]^*\operatorname{div}S-g^2\operatorname{div}S$ and $\deg\operatorname{div}S=34$, this yields the more specific fixed-point evaluation
$$
 bJ_S=\frac1{34}\sum_{T\in\operatorname{div}S}
       \operatorname{mult}_T(S)\mathcal B_M(T)
       +g^{-2}\sum_{R\in E[g]}\mathcal B_H(R)\pmod p .             \tag{3}
$$
The first sum has only the original $2,3,7$ torsion zeros and $O$, with their actual R297 multiplicities. It has the original mass itself. Indeed $\sum_{T\ne O}\operatorname{mult}_T(S) k_T(P)=D\log v_S(P)$ for $v_S=S/\sigma^{34}$: the poles and residues agree and both sides are odd, fixing the additive constant. As $k_Q(T)=-k_T(Q)$, its numerator sum equals $-\sum_{Q\ne O}M(Q)D\log v_S(Q)/\bar d_Q$ after reduction. The source of its numerator is the holomorphic degree-34 section $\sigma^{34}Dv_S$, since $v_S$ has its only pole at $O$ of order 28. Formula (3) also retains the second fixed $g$-kernel average; a cross-prime value of their combined scalar is unproved.

## 5. Independent single-prime check

At $p=13873=1+3\cdot68^2$, use $\pi=1+68\delta$, $b\equiv2\bmod p$ and $g=5$, whose image has order 2312 modulo $\mu_6$. The [FLINT script](../scripts/check_original_etale_orbit_trace.py) constructs $D_b$ directly from the numerator of $x([68\delta]P)/x(P)-1$ and verifies its degree and separability. It computes the cyclic sums in $\mathbf F_p[X]/D_b$ by binary modular compositions. It verifies the zero mass and the signed difference defining $H$. The quotient trace in (2), with the $-34$ from $pZ$ stripped off, is 7039, giving $J_S=603\bmod p$. In (3) the native $2,3,7$ part is 10023 and the separate $5$-kernel part is 5056. They add to $bJ_S=1206\bmod p$. This agrees with the earlier sigma recurrence at this one prime.

The public check used Python 3.12 and python-flint 0.9.0 at commit `eaba984da6a6c4ee519eaa5d7b67112b164c2f9e`. The script and both residue assertions passed in [Actions run 47724398208, job 146319189013](https://github.com/Rogerhu12/math-research-public/actions/runs/47724398208/job/146319189013) at 00:44:37 UTC on 2026-12-07. SHA-256 of the source was `6c7f90161df81d518a5bb3a5fc013c17b3e7da4a71e80a7200835983ed0085ff`. SHA-256 of its three stdout lines, including final LF, was `e6d78ff39236e073b2ce04ec0a182eb652b99cbcd673d1d79bcc79be8e34e4d7`.