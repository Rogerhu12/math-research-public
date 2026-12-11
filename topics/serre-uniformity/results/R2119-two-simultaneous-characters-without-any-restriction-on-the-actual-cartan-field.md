# Two simultaneous characters without any restriction on the actual Cartan field

Use the original non-CM curve over $\mathbf Q$ with exceptional nonsplit normalizer at a sufficiently large $p$. Take either row of the table. The Bernoulli entries in the last column are required to have numerator prime to $p$.

| Prime | $d$ | $m=(p-1)/d$ | two indices $r$ | required entries |
|---|---:|---:|---|---|
| $p\equiv7\bmod12$ | 6 | odd | $m+1,3m+1$ | $B_{4m}$ |
| $p\equiv9\bmod16$ | 8 | odd | $m+1,3m+1$ | $B_{6m},B_{2m}$ |

Set $N=\lfloor p^{1/11}\rfloor$. Let $Q$ be the entire support of poles at which $p^2\nmid v_q(J)$, $t=|Q|$. If
$$
                              1\le t\le N/100 ,
$$
then the ordered tuple of these primes lies in an explicit Chebotarev condition of relative density at most
$$
                                   p^{-N/32} .                           \tag{1}
$$
This works for any prescribed mixture of $1$ and $-1$ modulo $p$, with no condition on the actual quadratic field, its discriminant or its behavior at small primes. It also makes no assumption about class numbers. As in [the middle-character matrix](R2119-the-middle-character-with-all-denominator-corrections-including-negative-one-primes.md) density is computed at fixed $p,t$ as the bound on the tuple entries tends to infinity.

The key is to retain **two** symbols of the same marked reduction, and to bound even the trace-zero markings. The auxiliary primes here can be larger than $p$. We ensure that none is a possible pole.

## 1. Auxiliary primes

Let $L=\mathbf Q(\zeta_p)$ and let $K$ be its degree-$d$ subfield. We can choose $N$ distinct rational primes
$$
             3<\ell_i\le X=p^{15/8},\qquad
        \ell_i\text{ split completely in }K,\qquad \ell_i\not\equiv\pm1\bmod p .
                                                                          \tag{2}
$$
Here is the estimate. The ideal count of $K$ through $Y$ has main term $Y L_*$, where $L_*$ is the product at one of the $d-1$ nontrivial Dirichlet $L$-functions of the field. It has error $O(Yp^{-c})$ for some absolute $c>0$ throughout $X/p^{1/10}\le Y\le X$. Indeed repeat the box proof of [the simultaneous detection estimate, §1](R2119-simultaneous-detection-for-each-small-cartan-discriminant-and-separation-of-the-exceptions.md), using the prime-modulus Burgess estimate now also for complex characters. Truncate each character variable at $p^{1/4+1/1000}$. The product of all cutoffs is at most $p^{7(1/4+1/1000)}$, a power below $p^{15/8-1/10}$. The box error, tail at one and sums above cutoffs are bounded exactly by floor summation, partial summation and a power saving in the first variable beyond its cutoff. Beyond length $p$ use complete periods and Pólya–Vinogradov.

We have $L_*\gg_\epsilon p^{-\epsilon}$ for every fixed $\epsilon>0$. For the real factor use Siegel. For a nonreal character $\xi$, positivity in the logarithm of the Euler product gives $\zeta(\sigma)^3 |L(\sigma,\xi)|^4 |L(\sigma,\xi^2)|\ge1$ for $\sigma>1$ by $3+4\cos t+\cos 2t\ge0$. The nonprincipal character bounds $L(\sigma,\xi^2)\ll\log p$, $L'(\sigma,\xi)\ll\log^2 p$ for $1\le\sigma\le2$ follow by truncating at $p$ and summing by parts. Taking $\sigma=1+(\log p)^{-12}$ gives $|L(\sigma,\xi)|\gg(\log p)^{-37/4}$, with change $O((\log p)^{-10})$ to one.

Weight the ideals by log norm as in §2 of the same estimate. The total is $(15/8+o(1))XL_*\log p$, and prime ideal powers of norm $\le p^{1/10}$ contribute at most $(d/10+o(1))XL_*\log p$. The higher rational prime powers above this cutoff are negligible by $A(Y)\ll Y\log^{d-1}(2Y)$ for the ideal count and summation of reciprocal prime powers, giving $O(Xp^{-1/20}\log^{d+2}p)$. The ramified prime and both progressions $\pm1\bmod p$ cost $O(Xp^{-1}\log^{d+1}p)$ since the sum of reciprocals of integers $>1$ in these progressions up to $X$ is $O((\log p)/p)$. The remaining degree-one primes split completely and each rational prime contributes $O(Xp^{-1/10}\log^d p)$. This proves (2), with ineffective threshold.

## 2. The number of symbol pairs on any one fiber of reduction

Fix places $\lambda_i$ of $L$ over $\ell_i$ and use the residue exponent $I_\lambda$ of (3) in the middle-character matrix. For the two $r$ use
$$
                 \beta_r=e_r[V_1],\qquad
                 y_{i,r}= I_{\lambda_i}(\beta_r).
$$
There is no pole at these primes. The two entries for an $i$ come from the same geometric Cartan marking. By the specialization and descent argument in §4 of the middle-character matrix, any arithmetic Frobenius lift acts, in the specialized marking, by the Frobenius of some form over $\mathbf F_{\ell_i}$. This uses potentially good reduction and also allows additive reduction. The marking is determined by its Cartan up to isomorphism once the pairing is fixed. All products are invariant under the determinant-one normalizer.

Write $\ell=\ell_i$. Every form has nonscalar Frobenius modulo $p$. Otherwise on the $p$-adic Tate module its Frobenius matrix would be a scalar plus $p$ times an integral matrix. Its discriminant $a_\ell^2-4\ell$ would be divisible by $p^2$, impossible since it is nonzero and $4X<p^2$ for large $p$. A nonzero trace is also nonzero modulo $p$. In this case Frobenius is in the Cartan and determines it by its centralizer. There are at most $6\ell$ forms.

There are $O(\sqrt\ell\log\ell)$ forms with zero trace by [Delfs–Galbraith, Theorem 2.7](https://arxiv.org/pdf/1310.7789) and the quadratic class number formula, since these are supersingular. For each trace-zero matrix $A$ there is at most one Cartan containing it. The others normalized by $A$ admit an element $J_0$ of square a fixed nonsquare scalar $\nu$, with $A J_0=-J_0 A$ by the nontrivial field automorphism. In a cyclic basis $A$ has matrix with rows $(0,-\ell),(1,0)$. The anticommuting matrices have rows $(x,\ell y),(y,-x)$ and $x^2+\ell y^2=\nu$ gives at most $2p$ choices, each determining its centralizer. Hence at most
$$
                  O(\ell+p\sqrt\ell\log\ell)\le p^{31/16+o(1)}          \tag{3}
$$
pairs are possible for each $i$, with no prior condition on the Cartan quadratic field. One can take the set by ranging over the forms and normalized Cartans as above, retaining only values in the required residue fields. The reductions of the normalized products are units off the cusp as in [the independent-cover theorem, §2](R2119-independent-covers-of-the-original-curve-and-a-joint-residue-bound-for-all-denominators.md).

## 3. Avoiding a class number assumption

Write $\omega$ for the mod $p$ cyclotomic character on $\Delta=\operatorname{Gal}(L/\mathbf Q)$ and $\psi_r=\omega^{1-r}$. These are two distinct odd characters factoring through $G=\operatorname{Gal}(K/\mathbf Q)$. For instance when $d=6$ the second one is quadratic. Write $e(\psi)$ for the idempotent on $G$ with coefficients $\psi(g)^{-1}/d$.

Let $\mathfrak l_i=\lambda_i\cap K$. Use divisors modulo $p$ in $K$ and form the linear map
$$
           x\longmapsto e(\psi_r)\sum_i x_i\mathfrak l_i
                                  \longrightarrow \mathrm{Cl}(K)/p .
$$
Its kernel has a basis of $N_r\ge N-3$ vectors $x_{r,j}$. In fact the conductor-discriminant formula gives $|\operatorname{disc}K|=p^{d-1}$. Minkowski and the elementary ideal count in §1 give $h(K)\ll p^{(d-1)/2}\log^{d-1}p<p^4$ for large $p$. Thus the dimension lost is at most three.

For each basis vector choose $\gamma_{r,j}\in K^\times/K^{\times p}$ whose divisor is the displayed projected divisor modulo $p$. Existence follows from the kernel definition, by subtracting $p$ times an ideal divisor before taking a generator. Reapply the idempotent to the generator class so that the class has character $\psi_r$. The images of **all** these elements in $L^\times/L^{\times p}$ are independent by their divisors, since the auxiliary primes split completely in $K$, are unramified in $L$, and the two idempotents are distinct. These choices depend only on the auxiliary data.

## 4. Symbol equations and uniform columns

Put $f_v$ equal to the order of $v\bmod p$ for a rational prime $v\ne p$. The $N_r$ equations given by Hilbert reciprocity on $(\beta_r,\gamma_{r,j})$ take the form
$$
 \sum_i\frac{p-1}{d f_{\ell_i}}\,x_{r,j,i}\,y_{i,r}
          = z_{r,j}+\sum_{q\in Q}\frac{p-1}{f_q}\,v_{\lambda_q}(\beta_r)
                                 I_{\lambda_q}(\gamma_{r,j}),            \tag{4}
$$
where each $\lambda_q$ is a chosen prime over $q$ and $I$ uses the unit part at valuations divisible by $p$. The vector $z_{r,j}$ is the contribution at $p$, with sign according to the symbol convention. For each $r$ its entire vector has at most $p$ possibilities because the local $\omega^r$-space has dimension one as in [the auxiliary support theorem, §1](R2119-recovering-the-original-local-classes-with-a-small-product-of-auxiliary-primes.md). The tame symbols are sums of valuation times unit exponent with opposite signs. For an eigenclass of weight $u$ the valuation at $\sigma_a\lambda$ acquires $a^{-u}$ and the unit exponent at valuation zero modulo $p$ acquires $a^{1-u}$. Thus each local term is constant over the places of $L$ above its rational prime since $r+(1-r)=1$. At $\lambda_i$ the valuation of $\gamma_{r,j}$ is $x_{r,j,i}/d$, giving the stated factors. At all other nonpolar primes both valuations vanish modulo $p$.

For every $q\in Q$ the coefficient of its symbol on the right is nonzero on **both** characters. Indeed every pole order of $J$ is a multiple of $p$ and the valuation row is the reference row translated and multiplied by $-v_q(J)/p$. For $r<s=(p-1)/2$ the projected coefficient is nonzero exactly when $p\nmid B_{p+1-2r}$, by [the order computation, §3](R2119-one-digit-for-every-irregular-eisenstein-test-on-the-original-color-products.md). These are exactly the entries required in the table. For $d=6$ the second index is $s+1$ and always has nonzero coefficient. This also explains the absence of any other pole terms in (4).

By the independence of §3 the joint Kummer extension obtained over $L$ by taking the $p$-th roots of the $\gamma_{r,j}$ has group $\mathbf F_p^{N_1+N_2}$, writing $N_1,N_2$ for the two basis sizes. The extension is normal over $\mathbf Q$ by the characters. The vector of symbols in (4) at $q$ is the Frobenius of $\lambda_q$ over $L$ since the radical valuations there vanish modulo $p$. Complex conjugation centralizes this Kummer group because all radical characters are odd. Consequently for rational primes $q\equiv1\bmod p$ we get uniform vectors and for $q\equiv-1\bmod p$ the square on the conjugation coset gives the same uniform law. As in §3 of the middle-character matrix, this assertion about Chebotarev probabilities is for conditions invariant under the Galois changes of place, and tuples give independent probabilities after taking the density limit. Changing a place rescales each block, which is harmless upon taking the union over the two nonzero coefficients for each $q$.

The left sides of (4) jointly have at most $p^{(31/16+o(1))N}$ possibilities by (3). For fixed coefficients and fixed local vectors the right sides are jointly uniform since $t\ge1$ and both blocks have nonzero coefficients. Taking the union therefore gives an upper bound
$$
              p^{2+2t+(31/16+o(1))N-N_1-N_2}
                       \le p^{8+2t-(1/16-o(1))N}\le p^{-N/32}.
$$
This proves (1). The conclusion does not exclude individual tuples passing the test or poles occurring only at orders divisible by $p^2$.
