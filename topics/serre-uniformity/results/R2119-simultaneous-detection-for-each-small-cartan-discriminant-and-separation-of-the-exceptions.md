# Simultaneous detection for each small Cartan discriminant and separation of the exceptions

Suppose $p\equiv3\bmod4$. Let $\chi=(\cdot/p)$, $K=\mathbf Q(\sqrt{-p})$, and use the [detectors for the middle character](R2119-many-small-primes-detecting-one-and-the-same-middle-character.md). For a quadratic character $\psi$ write $D_*(\psi)$ for the smaller of the conductors of the primitive characters inducing $\psi,\chi\psi$, including conductor one. Fix $0<\eta\le1$ and put
$$
                 X=p^{1-\eta/4},\qquad n=\lfloor p^{\eta/7}\rfloor.
$$

**Individual bound.** For all sufficiently large $p$ and every quadratic field with primitive character $\psi$ and $D_*(\psi)\le p^{1-\eta}$, at least $n$ distinct detectors $3<\ell\le X$ split in that field. This includes all fundamental discriminants $|D|\le p^{1-\eta}$ and also those with $p\mid D$ and $|D|\le p^{2-\eta}$. The threshold is ineffective.

**Consequence for the actual denominator.** Suppose the actual Cartan quadratic field of an original curve satisfies this bound on $D_*$. Write $t$ for the total number of poles whose order is not divisible by $p^2$. For $1\le t\le\eta n/16$ the ordered tuple of these primes belongs to a condition of relative density at most $p^{-\eta n/8}$ among tuples with the prescribed signs $\pm1\bmod p$. This is one condition for **all** the fields in the indicated range, valid without restricting the other poles.

**Separation.** There is an absolute $c_*>0$ such that the following holds, with the same $X$. Suppose each of a fixed even number of fields has fewer than $p^{c_*\eta}$ detectors $3<\ell\le X$ which split or ramify in it. For the product $\psi$ of their characters one has
$$
       D_*(\psi)=1\qquad\text{or}\qquad D_*(\psi)>p^{3/2-\eta}.          \tag{1}
$$
There is no upper bound on the individual discriminants in this last assertion. This controls even products of exceptions to a test at scale $X$; exceptions counted using only primes up to $\sqrt p$ need not be exceptions at this larger scale.

## 1. Analytic ranges

We give the uniform estimates used below. For a nontrivial primitive quadratic character $\xi$ of conductor $d\le p^4$, and any fixed $\delta>0$, there is a power saving
$$
        \left|\sum_{m\le T}\xi(m)\right|\ll_\delta T p^{-c(\delta)}
                          \qquad (T\ge d^{1/4}p^\delta).                 \tag{2}
$$
This follows from [Burgess for cubefree moduli](https://arxiv.org/abs/2511.17778), with bound
$\ll_{j,\epsilon} T^{1-1/j}d^{(j+1)/(4j^2)+\epsilon}$
for fixed $j$ and then sufficiently small $\epsilon$. Choose $j$ large compared with $1/\delta$. The fundamental discriminant has squarefree odd part and $2$-part dividing eight. Split into progressions modulo eight to apply the interval estimate to the translated odd character, with trivial periodic summation if the odd part is one. Partial summation through $p^{10}$ followed by periodicity shows that the tail of the series at one above this threshold is $O_\delta(p^{-c'})$ for some $c'>0$.

For at most three such characters $\xi_i$ put $R=\prod_i d_i^{1/4}$. For $R p^\delta\le Y\le p$,
$$
      \sum_{m\le Y}(1*\xi_1*\cdots *\xi_j)(m)
           = Y\prod_i L(1,\xi_i)+O_\delta(Yp^{-c''}).                   \tag{3}
$$
With the initial constant-one function omitted, only the error term remains. Indeed truncate the character variables at $Z_i=d_i^{1/4}p^{\delta/6}$. The product of cutoffs is $\le Yp^{-\delta/2}$. Partition the complementary sum by the first character variable exceeding its cutoff. For fixed other variables, (2) bounds the interval sum in this variable by a power saving times $Y$ divided by the product of the other variables, so harmonic summation suffices. On the box with an initial constant-one function, sum its variable using the floor. The total floor error is bounded by the product of the cutoffs, and the main term gives (3) by the tail estimate. Without that function the whole box is bounded by its size. In the main-term case $\prod_i L(1,\xi_i)\gg_\epsilon p^{-\epsilon}$ for every fixed $\epsilon>0$ by Siegel's theorem, with constants uniform here. All exponents of saving may decrease between uses.

For later use we extend the exceptional split-prime bound (4) of the middle-character theorem. If $B(Y)$ counts primes split in $K$ but failing detection, then
$$
                     B(Y)\ll_\delta Y^{3/4}\quad(p^\delta\le Y\le p).     \tag{4}
$$
Indeed put $\theta=\log Y/\log p$ and $k=\lfloor 7/(5\theta)\rfloor$. Then $k\theta\ge7/10$ and $2k\theta\le14/5$. Apply the multiset bound (3) there with $h(K)\ll\sqrt p\log p$ to obtain (4).

## 2. Proof for each field

If $D_*=1$ the claim follows from the middle-character theorem at scale $\sqrt p$. Otherwise choose $\xi$ from $\psi,\chi\psi$ primitive of conductor $D_*=:D_0$ prime to $p$. This is possible since twisting by $\chi$ inserts or removes precisely the odd prime discriminant $-p$. The compositum of the two quadratic fields is biquadratic and its Dedekind zeta function is
$$
                   \zeta(w)L(w,\chi)L(w,\xi)L(w,\chi\xi).
$$
The three conductors are $p,D_0,pD_0$. Hence in (3) we have $R=\sqrt{pD_0}\le p^{1-\eta/2}$. Write $A(Y)$ for the ideal count and $L_*$ for the product of the three $L$-values at one. Put $Z=p^{\eta/6}$. Then $X/Z\ge Rp^{\eta/12}$, so (3) applies throughout $[X/Z,X]$.

Logarithmic weighting as in §2 of the middle-character theorem gives
$$
 (1-\eta/4+o(1))X L_* \log p
      =\sum_{N\mathfrak l^j\le X}
                        (\log N\mathfrak l) A(X/N\mathfrak l^j).
$$
Here $\mathfrak l$ runs over prime ideals, $j\ge1$. For the partial summation below $X/Z$ one can use $A(Y)\ll Y\log^3(2Y)$ from the fourfold divisor bound. The terms with $N\mathfrak l^j\le Z$ contribute at most $(4\eta/6+o(1))X L_*\log p$ by the Mertens prime estimate, since the sum of residue degrees above a prime is at most four. We have $4\eta/6<1-\eta/4$ throughout our range.

Above $Z$ the rational prime powers of exponent at least two cost $\ll X\log^6 p/\sqrt Z$ by the same divisor estimate. Ramified rational primes above $Z$ cost $\ll X\log^5 p/Z$ since the discriminant has logarithm $O(\log p)$. Every remaining degree-one prime lies above a rational prime splitting completely, since the compositum is Galois. Those failing detection cost $\ll_\eta X\log^4 p\,Z^{-1/4}$ by (4) and dyadic summation. All three errors are negligible. Each remaining rational prime contributes $\ll X\log^4 p/Z$, proving that their number is at least $p^{\eta/6-o(1)}$. In particular at least $n$ detectors work for the field.

Now use those $n$ prescribed indices in (2) of [the full denominator matrix](R2119-the-middle-character-with-all-denominator-corrections-including-negative-one-primes.md). We have $X<p/4$ for sufficiently large $p$. The number of possible fields is $\le 4p^{1-\eta}+2$ by twisting back. Thus the union of the necessary conditions has relative density at most
$$
         (4p^{1-\eta}+2)p(p-1)^t(6p^{-\eta/4})^n
                            \le p^{-\eta n/8}
$$
for the stated range, including every prescribed mixture of positive-one and negative-one primes.

## 3. Separation of the exceptions

Suppose $1<D_*(\psi)=D_0\le p^{3/2-\eta}$ for the even product in (1), and write $\xi$ for the primitive representative with this smaller conductor. Apply the signed case of (3) to the coefficients
$$
                  a(m)\xi(m),\qquad a=1*\chi.
$$
Indeed these are the convolution of $\xi$ and $\chi\xi$, both nonprincipal and primitive since $(D_0,p)=1$. Now $R=p^{1/4}\sqrt{D_0}\le p^{1-\eta/2}$. The signed sum therefore has a power saving for $Y\ge Xp^{-\eta/8}$ through $X$. Meanwhile the unsigned sum of $a$ has the main term $Y L(1,\chi)$ with power saving there.

We compare the signed and unsigned sums on integers through $X$ free of prime factors $\le z=p^{b\eta}$ for a sufficiently small absolute $b>0$. Here are details of the truncation. Use the blocks, $U_j,V_j$ and even cutoffs $k_j=2(M+j)$ of [the exceptional-field count, §1](R2119-the-actual-cartan-fields-with-few-small-middle-character-tests.md). Increase the fixed $M$ until
$$
            \sum_j\mathbf E V_j/\mathbf E U_j<1/10
$$
for the independent model there, with $g(\ell)=(1+\chi(\ell))/\ell-\chi(\ell)/\ell^2$. Choose $b$ so small that $b\sum_j k_j2^{-j}<1/16$. Both the upper product $U=\prod U_j$ and the error polynomial $V=\sum_j V_j\prod_{i\ne j} U_i$ use divisibility conditions only through $p^{\eta/16}$. For each such squarefree $d$ the local multiplier for the signed sum on multiples of $d$ is the product over $\ell\mid d$ of
$$
         (1+\chi(\ell))\xi(\ell)\ell^{-w}
                         -\chi(\ell)\xi(\ell)^2\ell^{-2w}.
$$
Hence every summatory argument is at least $Xp^{-\eta/8}$. Summing the power-saving errors costs only logarithmic factors as in (4) of that proof. In particular for some $c_\eta>0$ and $M_0=XL(1,\chi)\mathbf E U\gg XL(1,\chi)/\log^2 p$,
$$
 \sum_{m\le X}a(m)U(m)=M_0+O_\eta(Xp^{-c_\eta}),\qquad
 \sum_{m\le X}a(m)V(m)\le M_0/10+O_\eta(Xp^{-c_\eta}),\qquad
 \sum_{m\le X}a(m)\xi(m)U(m)=O_\eta(Xp^{-c_\eta}).
$$
Since $0\le U-1_{(m,\prod_{\ell\le z}\ell)=1}\le V$, the true sifted unsigned sum is at least $(9/10-o(1))M_0$ and the absolute signed sum at most $(1/10+o(1))M_0$.

On the other hand, remove integers divisible by a prime square above the cutoff, or by a split nondetecting prime above the cutoff. Their total weight is $O_\eta(Xp^{o(1)}z^{-1/4})$ by (4) and the divisor bound. Also remove multiples of detectors above $z$ which split or ramify in any one of the given fields. For a fixed number of fields this costs $O(Xp^{c_*\eta+o(1)}/z)$, negligible on taking $c_*=b/2$. On every remaining integer of positive weight all prime factors split in $K$ and are inert in every field in the even product. Hence $\xi(m)=1$, since the product character is one on each factor and the possible extra $\chi$ is one there too. Thus the two sifted sums differ by $o(M_0)$, a contradiction. This proves (1).

The separation assertion leaves the possibility of one exceptional field of large conductor and allows several exceptions whose products also have large conductor. The individual result still permits pole supports inside its thin exceptional set.
