# A four-character witness from any auxiliary Cartan normalizer

Let $E/\mathbf Q$ be non-CM. Use any nonempty set of actual nonsplit-normalizer levels $p^{h_p}$ with $p>37$ and the **same** Cartan quotient field $K$ of discriminant $-D$. Put
$$
      P_0=\prod p^{h_p},\qquad \varepsilon=\chi_K .
$$
Assume at least one of these $p$ is $1\bmod4$. Work along $D\to\infty$. The product here is the attained matrix product, since divisibility of traces on the outer coset is used. No integrality assumption on $j(E)$ or bound on the number of poles is imposed.

Suppose that at an auxiliary odd prime $\ell$ the representation on $E[\ell]$ lies in the normalizer of a Cartan of type $c$, where $c=1$ for split and $c=-1$ for nonsplit. Write $L$ for its quadratic quotient character, permitting the trivial character. Put
$$
        \lambda=(\cdot/\ell),\qquad s=-c(-1/\ell).
$$
The prime $\ell$ may be fixed, or more generally $\ell=D^{o(1)}$. If the auxiliary prime belongs to the attained list, delete that prime from the trace test by excluding its residue characteristic as a test prime, while retaining its attained factor in $P_0$.

**Theorem (proved).** Unless
$$
   L=\varepsilon,\qquad
   \text{or}\quad s=1,\ L=\varepsilon\lambda,\qquad
   \text{or}\quad s=-1,\ L=\lambda,                                \tag{1}
$$
one has $P_0\le D^{1/4+o(1)}$. The comparison depends on the chosen auxiliary normalizer, so any one choice avoiding (1) suffices.

In particular if $J=j(E)=t^3$, $t\in\mathbf Q$, and $P_0\ge D^{1/4+\xi}$ for fixed $\xi>0$, then for all sufficiently large $D$ the original $E[3]$ itself is in a Cartan normalizer with quotient character **exactly $\varepsilon$**. More precisely put
$$
        \nu=\chi_{-3},\qquad R=[t^2+12t+144],\qquad U=\varepsilon R .
$$
Here $[x]$ denotes the quadratic character of the squareclass of $x$. The only possibilities are

* $U=\nu$, in which case the rational ternary partition gives a nonsplit normalizer of sign $\varepsilon$;
* $R=1$, in which case the two stable blocks have permutation signs $\varepsilon$ and $\varepsilon\nu$ and an auxiliary split normalizer has sign $\varepsilon$.

The proof uses the Burgess argument of [the four-character witness for the actual binary field](R2119-a-four-character-burgess-witness-for-the-actual-binary-field-with-all-poles-removed.md). Its decisive input here is the conductor product on each of **two separate cosets**, obtained from the local types at the two levels.

## 1. Ramified primes

Choose an original coefficient prime $p_*\equiv1\bmod4$. At a rational prime $r>3$, $r\ne\ell,p_*$, ramification of $L$ implies ramification of $\varepsilon$. Conversely, if $s=1$ then ramification of $\varepsilon$ implies ramification of $L$.

Indeed at a potentially multiplicative prime the projective inertia is unipotent at either coefficient prime and has odd order, so is killed by the sign. At a potentially good prime of residue characteristic $>3$, the good geometric inertia is cyclic, of order dividing 4 or 6. Its projective image kills the central signs. Thus a ramified sign requires order-four inertia, at a $j=1728$ fibre. An element acting by an order-four automorphism has polynomial $X^2+1$ on every odd prime torsion of distinct residue characteristic. On $E[p_*]$ this is split with distinct roots, forcing the outer coset of the nonsplit normalizer. On $E[\ell]$ the eigenvalue type is $(-1/\ell)$, so when $s=1$ this type is opposite to $c$ and again forces the outer coset. These are the same local good-inertia facts as in [the order-four calculation](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) and the earlier four-character witness.

At $p_*$ itself the original character $\varepsilon$ is unramified. If $\ell\ne p_*$ the good fibre is potentially supersingular by the actual coefficient-prime classification and cannot have $j=1728$ since $p_*\equiv1\bmod4$. Therefore $L$ is unramified there as well. The primes $2,3,\ell$ are left unrestricted. Quadratic conductors at these primes contribute at most $24\ell$ each, which is $D^{o(1)}$.

Thus away from $2,3,\ell$ the conductor support of $L$ is contained in that of $\varepsilon$, and coincides with it when $s=1$. In particular, writing $f(\chi)$ for the primitive conductor of a character including $f(1)=1$,
$$
   f(L) f(\varepsilon L)\le D^{1+o(1)},\qquad
   s=1\ \Longrightarrow\ f(\varepsilon L)=D^{o(1)}.               \tag{2}
$$
At odd primes two ramified quadratic characters have unramified product. Multiplication by $\lambda$ changes any conductor by at most a factor $\ell$ in either direction.

## 2. The subgroup with trivial signs

The desired rational prime has
$$
          \varepsilon(q)=-1,\qquad L(q)=1,\qquad \lambda(q)=s.      \tag{3}
$$
Define a subgroup $\mathcal C$ of the rational quadratic characters by
$$
  \mathcal C=
   \begin{cases}
      \langle L,\lambda\rangle,&s=1,\\
      \langle L,\varepsilon\lambda\rangle,&s=-1.
   \end{cases}
$$
Its order is at most four. A prime satisfying (3) is equivalently trivial on $\mathcal C$ and negative on $\varepsilon$. Since $f(\lambda)=\ell=D^{o(1)}$ and $f(\varepsilon)=D$, one has $\varepsilon\ne\lambda$ for large $D$. Inspection of the generators shows $\varepsilon\in\mathcal C$ precisely in (1). We assume henceforth that $\varepsilon\notin\mathcal C$.

For each of the two sets $\mathcal A=\mathcal C,\varepsilon\mathcal C$ we have
$$
                     \prod_{\chi\in\mathcal A} f(\chi)\le D^{2+o(1)}.  \tag{4}
$$
For $s=1$ the lists, before deleting repetitions, are
$$
       1,L,\lambda,L\lambda,\qquad
       \varepsilon,\varepsilon L,\varepsilon\lambda,\varepsilon L\lambda.
$$
Here use $f(L)\le D^{1+o(1)}$ and $f(\varepsilon L)=D^{o(1)}$. For $s=-1$ they are
$$
       1,L,\varepsilon\lambda,\varepsilon L\lambda,\qquad
       \varepsilon,\varepsilon L,\lambda,L\lambda .
$$
In each use the first bound of (2). Both arguments remain valid after removing repeated entries.

## 3. The relative witness and the true poles

Let $T$ be the multiquadratic field cut out by $\mathcal C$, of degree at most four. For each fixed $\eta>0$ put $Y=D^{1/2+\eta}$. There are $YD^{-o(1)}$ integral ideals of $T$ of norm at most $Y$, prime to $6D\ell P_0$, with $\varepsilon(N\mathfrak a)=-1$. In this proof the previously established upper bound $P_0\le D^{1/2+o(1)}$ from [the enhanced product bound](R2119-a-fixed-power-below-three-eighths-for-every-actual-enhanced-product.md) suffices for all size estimates.

Here are details of the comparison. With rational Euler factors for primes of $M=6D\ell P_0$ deleted, the ideal series and its twist by $\varepsilon\circ N$ are respectively
$$
         \prod_{\chi\in\mathcal C}L^{(M)}(z,\chi),\qquad
         \prod_{\chi\in\varepsilon\mathcal C}L^{(M)}(z,\chi).
$$
At a prime outside $M$, Frobenius has order 1 or 2, and the local identity follows by listing the corresponding character values. Only the first series has a principal factor. For each nonprincipal primitive factor of conductor $f$ cut its summation variable at $f^{1/4}D^{\eta/10}$. Above that cutoff the partial character sums save a fixed power relative to their length by D. A. Burgess, [*On character sums and L-series II* (1963)](https://doi.org/10.1112/plms/s3-13.1.524), for quadratic characters, including the bounded even part by splitting into classes modulo 8. As in the binary witness, deleting the primes of $M$ preserves that saving: for divisors $\le D^{\eta/20}$ use Burgess at the reduced cutoff and for the rest use their reciprocal factors and $2^{\omega(M)}=D^{o(1)}$.

Partition the complement of the resulting short box by the first long variable and sum that variable last between its cutoff and the hyperbola endpoint. The other harmonic sums cost only powers of $\log D$. By (4) each short box has product of nonprincipal cutoffs at most $D^{1/2+4\eta/10+o(1)}$. Thus the entire twisted sum is $O(YD^{-\delta})$ for some fixed $\delta>0$. In the untwisted box the principal factor contributes $(Y/u)\varphi(M)/M+O(2^{\omega(M)})$ at product $u$ of the remaining variables. The summed rounding error saves a power by the same bound. Completing the harmonic character sums by partial summation gives the main term
$$
          Y\frac{\varphi(M)}{M}
              \prod_{1\ne\chi\in\mathcal C}L^{(M)}(1,\chi)
                             =Y D^{o(1)}
$$
in the two-sided sense by Siegel's lower bound for quadratic characters and the elementary logarithmic upper bound. Subtract the twisted sum and divide by two. This proves the asserted count.

If $P_0<D^{1/4}$ there is nothing left to prove. Otherwise the actual pole theorem implies that each rational pole $q$ satisfies $q\equiv\pm1\bmod p^{h_p}$ at every original level, hence $P_0\mid q^2-1$. These primes lie in at most $2^{\omega(P_0)}=D^{o(1)}$ residue classes modulo $P_0$ and are $\ge\sqrt{P_0+1}$. Their reciprocal sum up to $Y$ is
$$
       \ll 2^{\omega(P_0)}(P_0^{-1/2}+P_0^{-1}\log(2Y)).
$$
Each lies below at most four prime ideals. The count of ideals of norm $\le x$ is at most $x(1+\log x)^3$ by domination by the fourfold divisor function. Thus deleting all ideals divisible by any prime over a true pole costs $O(YD^{-\delta'})$ for some fixed $\delta'>0$.

Choose a surviving negative ideal. Some prime ideal above $q$ dividing it contributes negative sign. Its residue degree must be one, since degree two gives a square norm. Hence $q$ is split completely in $T$, satisfies (3), is prime to $6D\ell P_0$, is not a true pole and obeys $q\le Y$.

## 4. The common integer trace

Use the Frobenius lift of a totally ramified good model at $q$ as in [R2118 §4](R2118-effective-same-class-primes-and-all-original-Cartan-depths.md). Its trace is a common integer $a_q$ of absolute value at most $2\sqrt q$ on all the torsion levels in question. Every original matrix lies in the outer coset by (3), so $P_0\mid a_q$. The auxiliary matrix lies in the Cartan of type $c$ since $L(q)=1$. Were $a_q=0$, its characteristic polynomial modulo $\ell$ would be $X^2+q$ with distinct roots of splitting type
$$
                         (-q/\ell)=(-1/\ell)s=-c .
$$
A nonscalar Cartan element cannot have the opposite type, and a scalar cannot have this separable polynomial. Hence $a_q\ne0$. This gives
$$
                         P_0\le2\sqrt q\le2D^{1/4+\eta/2},
$$
and $\eta>0$ was arbitrary.

## 5. The original ternary representation when $J$ is a cube

The projective action on the four lines identifies $\mathrm{PGL}_2(\mathbf F_3)$ with $S_4$ and the determinant with its permutation sign $\nu$. When $J=t^3$, the resolvent calculation in [§1 of the ternary-sign theorem](R2119-two-complementary-ramification-sets-from-the-actual-ternary-division-polynomial.md) gives a rational partition into pairs with block permutation sign $R=[t^2+12t+144]$. Its stabilizer in $S_4$ has order eight and is the normalizer of the cyclic subgroup of order four generated by a four-cycle whose square swaps internally in both blocks. This cyclic subgroup is a projective nonsplit Cartan: an element of projective order four over $\mathbf F_3$ is nonsplit semisimple, with projective Cartan of order four. Its normalizer sign on the partition stabilizer is $R\nu$, because a four-cycle exchanges the blocks and is odd, while a transposition within one block is odd without exchanging the blocks. Pulling back to $\mathrm{GL}_2(\mathbf F_3)$ gives the auxiliary nonsplit normalizer.

Here $\lambda=\nu$ and $s=-1$. The only exceptions in (1) are $R\nu=\varepsilon$ or $R\nu=\nu$, that is, $U=\nu$ or $R=1$. If $R=1$, the partition is individually stable on each block. Write $V_1,V_2$ for the two internal permutation signs, so $V_1V_2=\nu$. Stabilizing either unordered pair of lines is precisely containment in a split Cartan normalizer, whose sign is the permutation on that pair. Apply the theorem to it with $s=1$. Its sign must be $\varepsilon$ or $\varepsilon\nu$, and the other sign is their product with $\nu$. Thus at least one auxiliary split normalizer has sign exactly $\varepsilon$.

## 6. A variant with smaller character-sum cutoffs

On any subsequence where the groups of characters are indexed with their coincidences fixed, assign each nonprincipal character $\chi$ its own cancellation cutoff $b_\chi$ measured in $\log D$, and put $b_1=0$. For example take the cutoffs of [the common-dilation theorem](R2119-a-common-burgess-dilation-and-the-total-mass-of-large-discriminant-factors.md) after rescaling by the logarithm of its own primitive conductor divided by $\log D$. The same proof gives
$$
   \limsup\frac{\log P_0}{\log D}
       \le\frac12\max\left\{
          \sum_{\chi\in\mathcal C} b_\chi,\
          \sum_{\chi\in\varepsilon\mathcal C} b_\chi\right\}.
$$
Indeed replace the exponent $1/2$ in $Y$ by the maximum shown inside the braces, and each cutoff by $D^{b_\chi+\eta/10}$. When the limiting product exponent is positive the pole deletion still saves a power. Otherwise the bound holds directly. For positive discriminants the same differencing argument works verbatim, since the primitive quadratic evaluation on each odd component is the Legendre symbol independently of parity. In the nondegenerate ternary case the maximum is $b(R)+b(U)+b(\varepsilon)$ using cutoffs unchanged under multiplication by the fixed $\nu$.
