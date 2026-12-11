# Many actual auxiliary detections or exponentially deep poles for nonintegral original points

**Proved.** Let $(E,p)$ be an actual non-CM exceptional pair with $p$ sufficiently large. Write
$$
          J=j(E)=A/B,\qquad (A,B)=1,\quad B>1,\qquad H=h(J).
$$
For every $q\mid B$ put $n_q=-v_q(J)$, and put
$$
                         P=\sum_{q\mid B}n_q\log q=\log B.
$$
For each prime $37<r<p/2$ let $M_r$ be the actual projective $r$-division field. For an actual cyclic line $C\subset E[r]$ use the modular unit
$$
                 u_C=u_r(E,C),\qquad
                 u_r(z)=r^{12}\Delta(rz)/\Delta(z).
$$

Call $r$ detected if the original mod-$r$ representation is full and at least one ratio $u_C/u_{C'}$ is nonzero in $M_r^\times/M_r^{\times p}$. Let $\mathcal Z$ be any set of primes in the indicated range that are not detected. No integrality assumption at the archimedean place is needed.

The following estimates hold with absolute constants, individually for each $r\in\mathcal Z$:
$$
 \boxed{\begin{split}
     \sum_{\substack{q\mid B\\r\nmid n_q}}n_q\log q
                                &\ll r^2 H/p,\\
     \sum_{\substack{q\mid B\\q^2\not\equiv1\pmod r}}n_q\log q
                                &\ll r^3 H/p.
 \end{split}}                                                    \tag{1}
$$
The estimates control the total mass of all the excluded poles. In particular, when $P\ge H/2$, for every $40\le R<p/2$,
$$
 \boxed{\begin{split}
       \sum_{\substack{r\le R\\r\in\mathcal Z}}\log r
                     &\le \log(2H)+O(R^3/p),\\
       \sum_{\substack{r\le R\\r\in\mathcal Z}}\log r
                     &\le \frac{2}{P}\sum_{q\mid B}n_q(\log q)^2
                                                +O(R^4/p).
 \end{split}}                                                    \tag{2}
$$

In the double-zero branch of the binary and ternary detections one has $P\sim H$. In that branch:

* If $\log H=o(\sqrt p)$ along an exceptional sequence, there are intervals $[R/2,R]$ with $R\to\infty$ in which a proportion $1-o(1)$ of all primes detect the actual original points. One can require $R\gg(\log p)^3$ and the same proportion of primes can be taken non-Wieferich to base $r$.
* There are absolute constants $c_0,c_1>0$ such that either at least $c_0\sqrt p/\log p$ of the primes $r\le c_1\sqrt p$ detect the original point, or a positive absolute fraction of the entire pole mass lies at poles with
$$
                                 n_q\ge\exp(c_0\sqrt p).         \tag{3}
$$
The constants can be decreased to require the detecting primes to be non-Wieferich and $r\equiv1\bmod6$.
* At the smaller scale $R\asymp p^{1/3}$, absence of a positive proportion of detections throughout that interval forces a positive fraction of the pole mass to lie at primes with $\log q\gg p^{1/3}$.

The proof treats the actual projective fields, with no restriction on their discriminants. The alternative (3) still permits arbitrarily large heights. It is not an exclusion of the nonintegral branch.

## 1. The individual pole and the auxiliary image

Every true pole of the original pair satisfies
$$
                    q\ne p,\qquad q\equiv\pm1\pmod p,\qquad
                    p\mid n_q.                                 \tag{4}
$$
This follows from the Tate representation in the nonsplit normalizer. In particular every such $q$ exceeds $r$. Here $p$ is large and $r<p/2$.

If the mod-$r$ representation is not full, then since $r>37$ and $E$ has no CM, the remaining subgroup is a nonsplit normalizer at $r$. The same Tate calculation gives
$$
                        r\mid n_q,\qquad q^2\equiv1\pmod r
$$
at every true pole. Both sums in (1) are zero in that case.

It remains to consider a full mod-$r$ image and total vanishing of the ratio classes. The Galois group of $M_r$ is $\mathrm{PGL}_2(\mathbf F_r)$. Its order $r(r-1)(r+1)$ is prime to $p$. Moreover its abelianization has exponent two, so $M_r$ contains no nontrivial $p$-th root of unity.

For distinct lines $i,j$ there is therefore a unique element
$$
                         \delta_{ij}\in M_r^\times,\qquad
                         \delta_{ij}^p=u_i/u_j .                \tag{5}
$$
Uniqueness gives the cocycle identities
$$
                               \delta_{ij}\delta_{jk}=\delta_{ik}
$$
and compatibility with all Galois permutations of the labels.

None of the ratios $u_i/u_j$ for $i\ne j$ is a root of unity. Indeed at any true pole there is one canonical Tate line with valuation different from the other $r$ lines. If a ratio were a root of unity, double transitivity of the full image would give that property for every ordered pair of distinct lines, contradicting these valuations. In particular every $\delta_{ij}^r-1$ used below is nonzero.

## 2. A simultaneous height budget over the growing auxiliary level

We claim
$$
                              \sum_i h(u_i)\ll r(H+\log r).     \tag{6}
$$
The simultaneous sum is important when $r$ grows.

At a potentially good finite prime, pass to good reduction for the two isogenous curves and use minimal differentials. As in Section 3 of the
[common quotient theorem](R2119-one-preselected-fundamental-quotient-detects-every-large-integral-original-point.md),
the change of minimal differential has valuation between zero and $v(r)$. Thus all the values have nonnegative valuation.

At a true pole choose a Tate parameter $Q$ with $v(Q)=n_q$, normalizing the valuation by $v(q)=1$. A possible quadratic twist changes no discriminant ratio. For the canonical line the valuation is $(r-1)n_q$. The remaining lines have valuations
$$
                                  -\frac{r-1}{r}n_q.
$$
Hence the sum of positive finite logarithms at this prime, with the local height weights, is $(r-1)n_q\log q$.

For the archimedean estimate choose the fundamental-domain parameter $\tau$ of $E$. Put
$$
                          G(\tau)=
                 \log\bigl((\operatorname{Im}\tau)^6|\Delta(\tau)|\bigr).
$$
This is modular invariant and bounded above. Also
$$
                      G(\tau)\ge-\log^+|J|-O(1),
$$
by the cusp expansion and compactness away from the cusp. For every target parameter $\tau_i$, the discriminant formula gives
$$
                      \log|u_i|=G(\tau_i)-G(\tau)+6\log r .
$$
This follows directly from the representatives $r\tau$ and $(\tau+a)/r$. Thus each positive archimedean logarithm is at most $\log^+|J|+6\log r+O(1)$. Conjugation permutes the labels, so (6) follows.

Equations (5)--(6), the elementary height inequalities and the all-height lower bound $H\gg p$ give
$$
 \begin{split}
       \sum_{i\ne j} h(\delta_{ij}^r-1)
        &\le \frac rp\sum_{i\ne j}(h(u_i)+h(u_j))
                                      +r(r+1)\log2\\
        &\ll r^3H/p .
 \end{split}                                                     \tag{7}
$$
The bound $H\gg p$ applies to the nonintegral pairs as well by the degree-one Cartan isogeny estimate used in the
[auxiliary interval theorem](R2119-a-surjective-interval-with-non-wieferich-auxiliary-primes-for-every-integral-original-point.md).

## 3. Normalized residues at a true pole

At a place above a true pole, label the $r$ noncanonical lines by $a\in\mathbf F_r$, using $\zeta_r^a Q^{1/r}$ as their Tate parameters. For distinct such labels,
$$
       u_a/u_b=
       \zeta_r^{a-b}\bigl(1-24(\zeta_r^a-\zeta_r^b)Q^{1/r}
                                           +O(Q^{2/r})\bigr).  \tag{8}
$$
The series has integral higher coefficients at the prime in question. Since $q\ne r$ and $q>3$, the displayed first coefficient is a unit.

After taking the $r$-th power, the leading root of unity disappears. In the residue field of an algebraic closure choose a primitive $p$-th root $\zeta$. By the multiplicative identities in (5), there are elements $b_a\in\mathbf F_p$, unique up to common translation, with
$$
                              \overline{\delta_{ab}^{\,r}}
                                          =\zeta^{b_a-b_b}.     \tag{9}
$$
If $b_a=b_b$ for two distinct labels, the factorization of
$\delta_{ab}^{rp}-1$ and (8) give
$$
                               v(\delta_{ab}^{\,r}-1)=n_q/r.    \tag{10}
$$
These valuations are computed with $v(q)=1$, even over ramified fields.

The distribution of the $b_a$ is constrained by the local Galois action. Inertia acts on the noncanonical lines by translations in $\mathbf F_r$. It acts trivially on the residue roots of unity. Thus (9) says its permutation takes $b_a$ to $b_a+c$ for a constant $c$. The order of this permutation divides $r$, so $c=0$.

If $r\nmid n_q$, the extension obtained by taking an $r$-th root of the Tate parameter has full inertia of order $r$ over the unramified cyclotomic extension. The translations are transitive. It follows that all $b_a$ are equal.

In this case there are $r(r-1)$ ordered collisions in (10). Their total positive valuation is $(r-1)n_q$. Summing the local contributions with normalized height weights and using (7) gives
$$
           (r-1)\sum_{\substack{q\mid B\\r\nmid n_q}}n_q\log q
                                      \ll r^3H/p.
$$
This proves the first estimate in (1).

## 4. A second collision estimate for Frobenius

An arithmetic Frobenius lift acts on the noncanonical labels by
$$
                               a\longmapsto qa+d
$$
over $\mathbf F_r$, and on (9) by the $q$-power map. If its permutation is denoted by $\rho$, it follows that
$$
                             b_{\rho(a)}=q b_a+c
                                          \quad\text{in }\mathbf F_p.  \tag{11}
$$
Suppose $q^2\not\equiv1\bmod r$. By (4) the value of $q$ modulo $p$ is $1$ or $-1$.

When $q=-1\bmod p$, applying (11) twice gives $b_{\rho^2(a)}=b_a$. When $q=1\bmod p$, the permutation $\rho$ has order prime to $p$, so its additive translation on the $b_a$ must be zero. Again $b_{\rho^2(a)}=b_a$.

Since the slope of $\rho^2$ modulo $r$ differs from one, this affine permutation has only one fixed point. At least $r-1$ ordered pairs of distinct labels consequently collide in (10). Their total positive valuation is at least $(r-1)n_q/r$.

The same height sum (7) now gives the second estimate in (1). All lower bounds were proved at every place above the rational prime, so no uncontrolled factor depending on the degree of $M_r$ enters either estimate.

## 5. Averaging the divisibility conditions over the actual pole measure

Assume $P\ge H/2$. Give the true poles the probability weights
$$
                              \nu(q)=n_q\log q/P .
$$
For each pole,
$$
           \sum_{\substack{r\le R,\ r\in\mathcal Z\\r\mid n_q}}\log r
                            \le\log n_q ,
\qquad
           \sum_{\substack{r\le R,\ r\in\mathcal Z\\r\mid q^2-1}}\log r
                            \le\log(q^2-1).
$$
The expected missing sums, by (1) and the prime number theorem, are at most
$$
 \begin{split}
 \sum_{\substack{r\le R\\r\in\mathcal Z}}\log r\,
                   \nu\{q:r\nmid n_q\}&\ll R^3/p,\\
 \sum_{\substack{r\le R\\r\in\mathcal Z}}\log r\,
                   \nu\{q:r\nmid q^2-1\}&\ll R^4/p .
 \end{split}                                                     \tag{12}
$$
Taking the expectation of the two preceding pointwise bounds proves (2), since $n_q\le H/\log2$.

More precisely, let
$$
                  W_{\mathcal Z}(R)=
                        \sum_{\substack{r\le R\\r\in\mathcal Z}}\log r .
$$
Markov's inequality and (12) give
$$
 \begin{split}
  \nu\{q:\log n_q<W_{\mathcal Z}(R)/2\}
             &\ll R^3/(p W_{\mathcal Z}(R)),\\
  \nu\{q:\log q<W_{\mathcal Z}(R)/4\}
             &\ll R^4/(p W_{\mathcal Z}(R))
 \end{split}                                                     \tag{13}
$$
when $W_{\mathcal Z}(R)>0$.

## 6. Consequences for the unfixed-height branch

If the ternary detection vanishes, the
[matched ternary pole theorem](R2119-matched-pole-mass-for-zero-ternary-kummer-classes.md)
already gives $P/H=1-O(\log(2p)/p)$. In particular the estimates just proved apply throughout the double-zero branch.

Suppose $\log H=o(\sqrt p)$. Choose $R$ with
$$
                \max(\log(2H),(\log p)^3)=o(R),\qquad R=o(\sqrt p).
$$
The first estimate in (2) makes the total missing prime weight $o(R)$ in $[R/2,R]$. Thus all but $o(R/\log R)$ primes in that interval detect the point.

For clarity, the elementary products-of-small-primes argument remains effective on this larger scale. Let $k=\lfloor\log(p^2-1)/\log R\rfloor$. Products of $k$ distinct Wieferich primes at most $R$ are distinct positive integers below $p^2$, all belonging to the order-$(p-1)$ subgroup of Teichmüller residues modulo $p^2$. If there are $m$ such primes, then
$$
                     \binom{m}{k}\le p-1,\qquad
                     m\le k p^{1/k}.
$$
For $R=o(\sqrt p)$, or $R$ a sufficiently small fixed multiple of $\sqrt p$, we have $k\ge4$ and
$p^{1/k}\ll R^{5/8}$, since $p^2-1<R^{k+1}$. Consequently
$$
                          m\ll R^{5/8}\log p/\log R .
$$
In the ranges used here, $R\gg(\log p)^3$, this is $o(R/\log R)$. Hence a proportion tending to one of the interval primes are both detected and non-Wieferich. The same argument works inside the progression $1\bmod6$.

For the unrestricted alternative take $R=c_1\sqrt p$ with a sufficiently small fixed positive $c_1$. If a fixed positive proportion of the primes in $[R/2,R]$ in the progression $1\bmod6$ are not detected, then $W_{\mathcal Z}(R)\gg R$ for their set. By choosing $c_1$ small, the first error in (13) is less than $1/2$. Thus a positive proportion of the pole mass has $\log n_q\gg\sqrt p$. Otherwise there are $\gg\sqrt p/\log p$ detecting primes even in the chosen progression. The same Wieferich count removes a negligible fraction.

For the last assertion apply the second inequality of (13) with a sufficiently small constant times $p^{1/3}$, fixing the positive missing proportion first. This gives $\log q\gg p^{1/3}$ on a positive fraction of the pole mass.

At any of these full-image detecting primes the entire mod-$p$ standard augmentation is detected by irreducibility, since $p\nmid r(r^2-1)$. At a non-Wieferich such prime the single fundamental quotient is the one determined by $p,r$. The characteristic-zero support and torsion arguments of Sections 5--7 of the common quotient theorem require only that detection, and apply also here.

These alternatives concern the original points even when their archimedean $j$-values stay small. Exponentially deep poles remain admissible, and a nonzero newform projection alone still permits positive Mordell--Weil rank. Neither alternative proves the requested uniformity bound.
