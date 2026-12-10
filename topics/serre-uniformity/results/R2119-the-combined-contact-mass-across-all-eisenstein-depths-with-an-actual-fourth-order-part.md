# The combined contact mass across all Eisenstein depths with an actual fourth-order part

**Proved.** For a non-CM $E/\mathbf Q$ write $J=j(E)$,
$$
 U=\prod_{\substack{q\ge5,\ v_qJ>0\\3\nmid v_qJ}}q,\qquad
 V=\prod_{\substack{q\ge5,\ v_q(J-1728)>0\\2\nmid v_q(J-1728)}}q.
$$
Suppose $V>1$. Let $P=\prod_i m_i$ for any nonempty collection of distinct actual exceptional coefficients $p_i>37$ with rotation field $M=\mathbf Q(\sqrt{-3})$ and any attained depths $m_i=p_i^{h_i}$. Put $a=\sqrt{\mathrm e}$ and $b=\exp(2/3)$. Uniformly in the curve, all the powers and the number of coefficients, for each $\epsilon>0$,
$$
           V\gg_\epsilon P^{2a/3-\epsilon},\qquad
           UV\gg_\epsilon P^{2(a+b)/3-\epsilon}.                             \tag{1}
$$
More precisely if $V\le P^{2a-\epsilon}$ then $U\gg_\epsilon P^{2b/3-\epsilon}$. The first inequality of (1) is the earlier [angular comparison, (3)](R2119-counting-the-actual-eisenstein-cubic-angles-and-testing-the-remaining-quartic-part.md), also applied to subcollections below. The additional assertion here is the simultaneous cost in $U$ and the resulting product estimate. We prove the simultaneous estimate by comparing a cubic character difference with the **full** product, using a common quadratic sign even when the fourth-order characters vary.

Since $U,V$ are coprime, removing every selected coefficient from $UV$ leaves a radical
$$
               (UV)_{\rm ext}\gg_\epsilon P^{2(a+b)/3-1-\epsilon}.
$$
Only positive contacts occur here. In combination with [the simultaneous square bound](R2119-a-simultaneous-square-bound-for-all-eisenstein-depths-and-concentration-in-a-single-cubic-class.md), one obtains for **all** original Eisenstein comparisons, including $V=1$ and arbitrary denominators,
$$
 P^2\ll\prod_{\substack{q\ge5\\3\nmid v_q J\ \text{or}\ q\mid V}}(q+1).
$$
The radical on the right after removing the selected coefficients always satisfies $R\log\log(4R)\gg P$.

## 1. The signed comparison

Use [the angular comparison](R2119-counting-the-actual-eisenstein-cubic-angles-and-testing-the-remaining-quartic-part.md) and [the three-Frobenius theorem, common sign section](R2119-three-fixed-frobenius-traces-with-arbitrary-eisenstein-cubic-support.md). With the same fixed CM reference at all layers the character differences $\nu_i$ on $G_M$ have order dividing twelve. Their sixth powers are one common quadratic character $\theta$, ramified away from six at exactly $V$. In particular it is nontrivial and its conductor norm is $\ll V^2$. Their fourth powers $\beta_i$ are cubic characters of conductor dividing $C U O_M$ for an absolute $C$ supported at two and three. Indeed the only tame cubic inertia away from six occurs at a positive contact with $3\nmid v_qJ$, including the own-coefficient correction in the angular comparison. All these characters are anticyclotomic. In particular $\theta$ is trivial at unramified inert prime ideals since it extends to a quadratic rational character.

At any split $q\ge5$ none of the coefficients equals $q$. At a pole we have $P\mid q-1$ by the primitive Tate line over each unramified quadratic algebra. At all other split primes use a common degree-one good Frobenius lift as in the three-Frobenius theorem, with integer trace $A$ and $|A|\le2\sqrt q$. Use a CM generator $\pi$ of norm $q$, and put
$$
 T_j=\operatorname{Tr}(\zeta_3^j\pi),\qquad
 Y_j=(\zeta_3^j\pi-\overline{\zeta_3^j\pi})/\sqrt{-3}
              \quad(0\le j<3).
$$
These are integers with $T_j^2+3Y_j^2=4q$. Choose $j_i$ by the value of $\beta_i$ on the lift. The other factor $\nu_i^{-3}$ has square $\theta$ and $\nu_i=\beta_i\nu_i^{-3}$.

When the lift has $\theta=-1$, the trace congruences give
$$
           m_i\mid A^2-3Y_{j_i}^2,\qquad
           P\mid\prod_{j=0}^2(A^2-3Y_j^2)\ne0.                              \tag{2}
$$
No $Y_j$ is zero, by primality of $q$. Each factor has absolute value at most $4q$. For any group of product $B$ with common $\beta_i$, just one nonzero factor is divisible by $B$. Thus $\theta$ has no negative split prime outside its conductor and six below $P^{1/3}/8$, or below $B/8$. These statements require no hypothesis that the cubic characters are unramified there.

At $q<P^{1/3}/8$ the negative case is impossible on **every** lift. In the positive case
$$
             A\equiv\pm T_{j_i}\bmod m_i,\qquad
             P\mid\prod_{j=0}^2(A^2-T_j^2).
$$
This last product has absolute value at most $(4q)^3<P$, hence $A=\pm T_k$ for some $k$. No two $T_j$ agree up to sign: equality of norm and trace up to sign would identify the two generators up to sign or up to sign and conjugation, both impossible. Therefore if $\chi=\beta_i/\beta_{i'}$ is unramified and nontrivial on Frobenius at a prime over such a $q$, at least one of the two layers satisfies
$$
  m_e\mid T_k\pm T_j\ne0\qquad(e=i\text{ or } i',\ j\ne k).
                                                                            \tag{3}
$$
The finite collection of signed linear forms on the fixed Eisenstein lattice is independent of all conductors.

## 2. The two short-prime exponents

For clarity we specify the Burgess parameters in [the concentration proof, §§2–3](R2119-a-simultaneous-square-bound-for-all-eisenstein-depths-and-concentration-in-a-single-cubic-class.md). For either nontrivial character, quadratic or cubic, of conductor norm $D$, use any fixed large integer $r$ and moment $2r$. The same disk argument applies for
$$
            D^{(r+1)/(4r)+\delta}\le Z\le D^{1/3}
$$
when $\delta>0$ is fixed small and the range is nonempty. Indeed take $B_0=D^{1/(2r)}$ and $A_0=ZD^{-\delta}/B_0$. Then $4ZA_0<D$ for large $D$. The complete moment is $\ll D^{o(1)}(D B_0^r+D^{1/2} B_0^{2r})$. The no-singleton count has at most $r$ free shifts, and in a tuple with a singleton assign each colliding prime to one of the other $2r-1$ shifts as there. At every remaining prime the singleton gives a nonpower for the multiplicative Weil bound for either order. The bounded conductor part at six makes no difference. Hölder now gives relative error $\ll D^{o(1)}(D^{1/2}/(ZA_0))^{1/(2r)}$ besides the translated boundary. Since $ZA_0\ge D^{1/2+\delta}$ this saves a power. Take $X=D^{(r+1)/(4r)+2\delta}$ so the same cancellation holds after deleting primes over six.

In the quadratic case if all values away from the modulus and six up to $X^{1/s}$ are one, $1<s<a$, the smooth ideal proof gives real part at least $(1-2\log s-o(1))\kappa X$, a contradiction. The same conclusion for a cubic character holds when $1<s<b$ and the nontrivial primes in the range have reciprocal norm sum $o(1)$, now with $1-\tfrac32\log s$. Here $\kappa$ is the residue with the conductor primes and six removed. This is exactly the cofactor estimate of that proof, since $s$ is fixed strictly between 1 and 2. For bounded $D$, if the tested range tends to infinity the assertions follow instead from a fixed nontrivial split prime of the fixed character.

Apply the quadratic assertion to (2). Since $D\ll V^2$, first letting $r$ be sufficiently large and $\delta$ sufficiently small and then choosing $s$ sufficiently close to $a$ gives
$$
                V\gg_\epsilon\max(P^{2a/3-\epsilon},B^{2a-\epsilon})         \tag{4}
$$
for **every** common cubic group of product $B$.

## 3. Forcing the cubic contribution

Suppose $V\le P^{2a-\epsilon}$ with fixed small $\epsilon>0$. Applying (4) with a sufficiently small loss bounds every common cubic group by $P^{1-\eta}$ for some $\eta>0$ and large $P$. Select a largest layer and a largest layer outside its cubic group. The latter has $m_{i'}\gg_\epsilon\log P$ by Chebyshev, because all layers outside that group have total logarithmic weight at least $\eta\log P$ and at most $\sum_{\ell^j\le m_{i'}}\log\ell$. The former is at least as large.

For their nontrivial cubic quotient $\chi$ of conductor norm $D\ll U^2$, all exceptional degree-one primes in the range $q<P^{1/3}/8$ satisfy (3). Their sum of reciprocal norms is $o(1)$ by the fixed small-prime lattice sieve of [the concentration proof, §3](R2119-a-simultaneous-square-bound-for-all-eisenstein-depths-and-concentration-in-a-single-cubic-class.md). Indeed each form is a fixed nonzero integer multiple of a primitive linear form, its value is nonzero, and the two moduli are powers of inert primes of size at least a constant times $\log P$ as powers. The finitely many additional signs in (3) simply enlarge the fixed list. Inert primes have trivial character by anticyclotomicity. The cubic estimate of §2 yields $U\gg_\epsilon P^{2b/3-\epsilon}$ by letting $r$ grow, $\delta$ decrease and $s$ approach $b$. Explicitly if $U<P^{2b/3-\epsilon}$ then $X^{1/s}\ll P^{(4b/3-2\epsilon)((r+1)/(4r)+2\delta)/s}<P^{1/3}/8$ for suitable fixed choices and large $P$, a contradiction.

Multiplying with (4) gives (1) after decreasing the losses. In the complementary range $V>P^{2a-\epsilon}$ it already follows from $2a>2(a+b)/3$. This proves the stated external bound and the combined estimate.
