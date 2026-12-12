# Sparse exceptional levels for moving curves of superpolynomial radical

**Theorem (proved).** For a rational non-CM curve put
$$
     \mathcal R(E)=
       \prod_{\substack{s\ge5,\ v_s(J)>0\\3\nmid v_s(J)}}s
       \prod_{\substack{s\ge5,\ v_s(J-1728)>0\\2\nmid v_s(J-1728)}}s
       \prod_{v_q(J)<0} q,\qquad J=j(E).
$$
Let $L=\log X$, $L\le B\le L^{3/2}/\log L$. There is an absolute $c>0$ such that the number of primes $p\in[X,2X]$ for which **there exists** a non-CM $E/\mathbf Q$ with exceptional $p$ and $\log\mathcal R(E)\le B$ is
$$
                        \ll X\exp(-c L^2/B).                       \tag{1}
$$
In particular for every fixed $A$ the number under $\mathcal R(E)\le p^A$ is $O_A(X^{1-\eta_A})$ with $\eta_A>0$. Curves and sign fields may change with every prime, with no restriction on pole orders. The estimate counts primes, not curves weighted by their heights.

## 1. Two automorphic tests

Use the normalized rational twist $E_0$ from the [short Sturm theorem](R2119-short-sturm-bounds-for-all-original-cartan-levels-and-distinct-fields.md). Its conductor divides $2^83^5\mathcal R(E)^2$. Write $\chi$ for the actual imaginary quadratic sign at $p$. Its conductor divides $24\mathcal R(E)$, and $p$ is inert. Use the unitary automorphic representation $\pi$ of $E_0$, and set
$$
                  \Pi=\operatorname{Sym}^2\pi,\qquad \Pi_\chi=\Pi\otimes\chi .
$$
These are cuspidal by the non-CM hypothesis and Gelbart–Jacquet, [*A relation between automorphic representations of GL(2) and GL(3)*, 1978, Theorem 9.3](https://www.math.columbia.edu/~hj/Forms%20on%20GL%282%29%20and%20GL%283%29.pdf). Their central characters are $1,\chi$ respectively, and all three analytic conductors, including that of $\chi$, are at most $\exp(C B)$ with a common absolute $C$. Indeed the archimedean types are fixed, and locally one can bound the Artin conductor of a tensor product by the rank of each factor times the conductor of the other, added together. For the inertia terms this follows by taking tensor products of invariants at every break, and for the degree-zero term one takes inertia invariants killed by monodromy. Symmetric square is a direct summand. Local parameters are tempered by purity for elliptic curves, including the unitary Steinberg case.

At every good prime $\ell$ away from the conductors and $p$ with $\chi(\ell)=-1$,
$$
           p\mid a_\ell(E_0),\qquad
      \ell<p^2/4\ \Longrightarrow\ 
           \lambda_\Pi(\ell)=a_\ell(E_0)^2/\ell-1=-1.              \tag{2}
$$
The first assertion is the trace-zero outside coset and the second is Hasse. In particular for all primes in the support of a smooth weight $w(\ell/X)$ with $w$ nonnegative, supported in $[1/2,3]$ and at least one on $[1,2]$, this comparison holds apart from the excluded primes for large $X$.

## 2. Zero density and a uniform prime estimate

For degree $n=1,3$ and $0<\delta\le1/8$, call a representation exceptional for the analytic test if there is a zero with real part $>1-\delta$ and imaginary part of absolute value at most $X^4$. By J. Thorner and A. Zaman, [*An unconditional GLn large sieve*, Theorem 1.2](https://arxiv.org/pdf/1906.07717), among the stated unitary cuspidal representations of conductor at most $\exp(CB)$ there are at most
$$
                              O(\exp(C_0 B\delta))                  \tag{3}
$$
such exceptions. Here $C_0$ is absolute and can be enlarged for the two degrees simultaneously. The central characters are trivial on the positive real modulus subgroup as required by the normalization of the family.

For any of our representations $\sigma$ outside this analytic exception set, uniformly for $2\le Y\le X^2$,
$$
       \left|\sum_\ell w(\ell/Y)\lambda_\sigma(\ell)\log\ell\right|
       \ll_w (Y^{1-\delta}+\sqrt Y)(B+\log X)^3 .                  \tag{4}
$$
For degree one we use only nonprincipal quadratic characters. To recall the argument, integrate $-L'/L$ against $Y^s\widehat w(s)$, with the Mellin transform rapidly decreasing on vertical strips. The explicit formula has no pole main term and the nontrivial zeros give $-\sum_\rho Y^\rho\widehat w(\rho)$. The standard unit-interval zero count $O(B+\log(3+|t|))$ follows by taking the real logarithmic derivative of the completed Hadamard product at $2+it$, using the bounded Euler derivative and Stirling. Thus zeros up to $X^4$ cost $O_w(Y^{1-\delta}(B+1))$ and the tail is negligible by arbitrary vertical decay. The archimedean and conductor terms cost $O_w((B+\log X)^2)$, equivalently shift the contour across the fixed trivial zeros to a fixed negative real part avoiding gamma poles and apply the functional equation. The horizontal integrals tend to zero on heights avoiding the zeros by an inverse power of the unit-interval count, using the same logarithmic derivative expansion. Prime powers of exponent at least two cost $O_w(\sqrt Y\log^2(2Y))$ by temperedness. These estimates give (4). Removing all bad primes of an individual curve and its sign costs $O(B)$ in the prime sum, by their total logarithmic weight.

## 3. One exceptional representation accounts for few levels

If $\Pi_\chi$ is specified, its central character recovers $\chi$ and hence $\Pi$. Each given $\Pi$ can account for at most $O(1+B/L)$ of the primes in (1). Here are details to ensure this use of (3) does not count a varying number of curves as one curve.

For two curves giving the same $\Pi$, the squares of Frobenius traces agree away from finitely many primes. Their adjoint trace-zero representations on a fixed auxiliary rational Tate space have identical characters by Chebotarev. These representations are absolutely irreducible by Serre openness and hence are isomorphic. Over the algebraic closure an intertwiner preserves the invariant quadratic form up to scaling by Schur's lemma, and after scaling and a sign can be taken in $\mathrm{SO}_3$. The adjoint map $\mathrm{PGL}_2\simeq\mathrm{SO}_3$ now identifies the two projective representations. Equality of determinants makes their scalar ratio a continuous quadratic character. It follows that the traces are related by this same quadratic twist at almost all primes. For **every** residue characteristic the two semisimplified residual representations therefore match after twisting, again by Chebotarev and Brauer–Nesbitt. At a large exceptional prime of either curve the representation is absolutely irreducible, so semisimplification loses nothing and the other curve is also exceptional there.

Choose one representative in our height-independent radical range. The product of all its exceptional primes above $37$ is at most $H(T_{13})$ of the short Sturm theorem, hence at most $\exp(O(B))$ by the definitions. This gives the asserted count. This argument only uses a bound on the product for one representative per symmetric square.

## 4. Two widths and the varying quadratic field

Choose small fixed positive constants $b_3,b_1$ in this order, and put
$$
                     \delta_3=b_3 L/B,\qquad
                     \delta_1=b_1 L^2/B^2 .
$$
Take $C_0 b_3<1/4$ and $C_0 b_1<b_3/4$, with both widths at most $1/8$. By (3) and §3 the primes admitting a witness with either degree-three representation exceptional cost $O((1+B/L)X^{1/4})$.

For every remaining witness, subtract (4) for $\Pi_\chi$ from that for $\Pi$ at $Y=X$. By (2) the terms at good split primes cancel and the good inert terms all have the same sign. Thus the weighted inert mass for **that sign** satisfies
$$
          \sum_{\chi(\ell)=-1} w(\ell/X)\log\ell
                \ll X\exp(-b_3 L^2/B)(B+L)^3 .                    \tag{5}
$$
This includes the possible omitted prime $p$ at cost $O(L)$ and all bad primes at cost $O(B)$. If the degree-one test for $\chi$ were also ordinary, the prime number theorem and (4) would give an inert mass $\gg X$, since $\delta_1 L\ge b_1(\log L)^2$. This contradicts (5).

Consequently at most $O(\exp(C_0 b_1 L^2/B))$ different signs remain by (3). Even for these exceptional signs no lower bound for short inert prime sums is needed: every original level $p$ counted for such a sign is itself one of its inert primes in $[X,2X]$. For each sign with a remaining witness, (5) thus bounds **all** its possible original levels. Multiplying the two bounds and absorbing logarithms proves (1). The estimates do not assert that the exceptional sets are finite.
