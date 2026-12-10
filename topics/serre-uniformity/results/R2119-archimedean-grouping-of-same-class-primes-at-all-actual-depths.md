# Archimedean grouping of same-class Frobenius witnesses at all original Cartan depths

**Proved.** Let $E/\mathbf Q$ be non-CM. Let $K$ be one of its actual imaginary quadratic rotation fields, with ordinary class number $h>1$, absolute discriminant $D$, and $H=\log(2D)$. For each actual exceptional $p>37$ with this field let $h_p$ be its Cartan depth, $d_E$ the gcd of all pole orders of $j(E)$ (zero for integral $j$), and

$$
 k_p=\max\{h_p,\min(2h_p,v_p(d_E))\},\qquad
 P=\prod_p p^{k_p},\qquad P_K=\prod_p p^{h_p}.

$$
These are the actual levels and the extra depth paid by the actual pole orders in [R2118](R2118-effective-same-class-primes-and-all-original-Cartan-depths.md). All the following bounds are effective. There is an absolute constant such that

$$
                  p^{k_p}\ll D^{3/2}H^9.                              \tag{1}

$$
For each fixed $\epsilon>0$,

$$
 P\ll_\epsilon D^{18+\epsilon},\qquad
 \prod_p (p^{k_p})^{1/g_p}\ll_\epsilon D^{3/2+\epsilon},
 \quad g_p=\gcd(12,p+1).                                                 \tag{2}

$$
In particular $P_K\ll_\epsilon D^{9+\epsilon}$ if every pole order is a multiple of $P_K^2$, including integral $j$. The bounds concern the original curve with all its denominators and all its $p$ of this rotation field. No CM comparison for $E$ or additional torsion marking is required.

## A supply of primes at a common size

For every fixed integer $b\ge2$ there is an effectively bounded $T$, a nonprincipal ordinary class and $t\ge b$ distinct rational split primes at least five with oriented prime ideals $\mathfrak q_i$ in that class, all of norm $q_i\le 2T$, satisfying

$$
                 T\ll_b DH^6,\qquad T/t\ll_b \sqrt D H^3,\qquad
                 T^2/t\ll_b D^{3/2}H^9.                              \tag{3}

$$
For sufficiently large $D$ we may take $T\le X=DH^6$. If $1<h<H^3$, use part (B) of R2118 with $T=X$; it gives $t\gg\sqrt D H^6/(\log(2H))^2$, which suffices.

For $h\ge H^3$ put $y=hH$, $L=L(1,\chi_K)\asymp h/\sqrt D$, and $Z=\sqrt D H^3$. Equations (4)–(10) and (12) of R2118, subtracting all the indicated contributions from the exact weighted sum of logarithms of norms, give

$$
 \sum_{\substack{y<N\mathfrak q\le X\\
          \mathfrak q\ {\rm split,\ nonprincipal}}}
       (\log N\mathfrak q) A(X/N\mathfrak q)
       \ge LX(2\log H-O(1)).

$$
Here $A(Y)$ counts integral ideals of norm at most $Y$;
$A(Y)\ll LY+h+\sqrt{YhH}$ and $A(Y)\ll Y\log(2Y)$ for $Y\ge1$, by R2118 (2). Use intervals $(T,2T]$, $T=2^j y$, truncating the last at $X$. Let $t_T$ be the largest number of distinct underlying rational primes in one nonprincipal class on the interval. If no interval has $t_T\ge b$ and $T/t_T\le Z$, then

$$
 t_T\le b+T/Z= b+T/(\sqrt D\,H^3).

$$
The number of oriented prime ideals in the interval is at most $2h t_T$. The contribution corresponding to the constant $b$, using the first estimate on $A$ and summing the geometric series and the $O(H)$ intervals, is

$$
 \ll b hH\left(LX/y+hH+\sqrt{XhH/y}\right)\ll_b LX.

$$
Indeed $y=hH$, $h\ll \sqrt D H$, and $X=DH^6$. For the other term use $A(X/T)\ll XH/T$; each interval contributes $O(hX/(\sqrt D H))$, hence their sum is $O(LX)$. This contradicts the displayed lower bound for all sufficiently large $D$ effectively in $b$. For the finite remaining range, the ordinary ideal-class prime theorem supplies as many primes as needed in each nonprincipal class. Enumerating prime ideals gives a terminating procedure for an effective constant in (3).

## One integer for a pair at the actual enhanced depths

Choose the above family for a constant $b$ to be set below. If at least half of the $t$ primes are poles, two such rational primes differ by $O(T/t)$ when $t\ge8$. At every split pole $q_i$ the primitive Tate line makes the original Cartan scalar at actual depth, so $P_K\mid q_i-1$, by R2118 §4. Therefore $P\le P_K^2\ll(T/t)^2$, stronger than (1) and (2) by (3). Otherwise discard the poles, preserving $>t/2$ rational primes; replacing $t$ by the new count costs at most a factor two in (3). At each remaining prime fix once and for all a totally ramified good-reduction extension with unchanged residue field and a lift of its Frobenius as in R2118 §4. Its integral trace $a_i$ is independent of $p$; choose a root $\beta_i=\sqrt{q_i}e^{i\theta_i}$ of $X^2-a_iX+q_i$ in $\mathbf C$. Either choice works here.

Fix a fractional ideal $\mathfrak b$ in the inverse of the chosen class, and generators $\mathfrak b\mathfrak q_i=(\gamma_i)$. Put $z_i=\gamma_i/\sqrt{N\mathfrak b}=\sqrt{q_i}e^{i\alpha_i}$ for one fixed complex embedding of $K$. Then

$$
 \delta_{ij}=z_i\bar z_j\in\mathcal O_K,\quad
 (\delta_{ij})=\mathfrak q_i\bar{\mathfrak q}_j,\quad
 u_{ij}=\operatorname{Tr}\delta_{ij}\in\mathbf Z .

$$
A change of common complex conjugation does not affect $u_{ij}$. Define the fixed integer

$$
 F_{ij}=u_{ij}^2-a_i a_j u_{ij}
             +q_j a_i^2+q_i a_j^2-4q_iq_j.                              \tag{4}

$$
The polynomial on the right in $u$ has roots
$\operatorname{Tr}(\beta_i\bar\beta_j)$ and
$\operatorname{Tr}(\beta_i\beta_j)$, where trace here means the sum with complex conjugate. This is an identity in the two root pairs with given traces and norms. In particular (4) is the exact-order-one pair integer in R2118 §5. It is nonzero. Indeed, equality of the traces and norms would identify a product of the two chosen Weil roots with $\delta_{ij}$ or its conjugate. Its twelfth power is nonreal, since its ideal has unequal valuations above $q_i$. This puts $K$ inside the compositum of the two imaginary quadratic Weil fields. If they are distinct their third quadratic field is real, and otherwise their compositum is already imaginary quadratic. Thus one of the two Weil fields is $K$, which makes a prime above the corresponding $q_i$ or $q_j$ principal by the norm of the integral Weil root. This contradicts the chosen class.

Fix $p$ in the theorem and orient the two embeddings of $K$ as in its actual principal-ideal formula of R2118 §4. In the unramified quadratic residue ring modulo $p^{k_p}$ put $c_i=a(\mathrm{Frob}_{\mathfrak q_i})$, using the actual doubled character at the fixed good-reduction Frobenius lifts. These have trace $a_i$, norm $q_i$ and are units: every original $p$ is inert in $K$. The unramified-away-from-$p$ principal-ideal formula gives

$$
 (c_i/c_j)^{12}=(\gamma_i/\gamma_j)^{12}\pmod {p^{k_p}} .

$$
The fractional generator on the right is a $p$-unit even if $\mathfrak b$ meets $p$. Relative to a fixed index $i_0$, color index $i$ by
$(c_i/c_{i_0})/(\gamma_i/\gamma_{i_0})$. The color has twelfth power one and norm one. All colors belong to the cyclic group of size $g_p$ since the roots reduce injectively modulo $p$ and lift uniquely. For indices of the same color, $c_i\bar c_j=\delta_{ij}$ in the chosen orientation. Evaluating the polynomial identity in (4) on the two finite-ring pairs gives

$$
                        p^{k_p}\mid F_{ij}.                              \tag{5}

$$
This uses no identification of a finite-ring root with a chosen complex Weil root. It holds just as stated at repeated roots modulo $p$. All $p$ use the same integers $F_{ij}$, although their colors can differ.

## Archimedean grouping and simultaneous divisibility

The chosen complex angles give exactly

$$
 \frac{F_{ij}}{4q_iq_j}=
 [\cos(\alpha_i-\alpha_j)-\cos(\theta_i-\theta_j)]
 [\cos(\alpha_i-\alpha_j)-\cos(\theta_i+\theta_j)] .

$$
Fix $k>12$ and take $b\ge4k$ above. Partition the circle of angles $\alpha_i-\theta_i$ into $\lfloor t/k\rfloor$ equal arcs, retaining any $k$ indices in an arc containing at least $k$. Every pair among them satisfies

$$
                1\le |F_{ij}|\ll k T^2/t.                               \tag{6}

$$
Indeed the first difference of cosines is at most the circular distance of the two selected angles and the second is at most two. For (1) take $k=13$; there is a pair of exactly equal colors for each $p$, so (3), (5) and (6) suffice.

For the simultaneous estimate let $B=\prod_{i<j}|F_{ij}|$ over the retained $k$ indices, $M=k(k-1)/2$. For each $p$, if the color classes have sizes $n_c$, the number of equal-color pairs is at least

$$
 \frac12(k^2/g_p-k)\ \ge\ \frac{M}{g_p}\frac{k-12}{k-1}.

$$
This follows from Cauchy's inequality and $g_p\le12$. Thus, for any finite set of actual primes, taking logarithms of (5), summing by pair and using (6),

$$
 \sum_p\frac{k_p\log p}{g_p}\le
 \frac{k-1}{k-12}\frac{\log B}{M}
 \le \frac{k-1}{k-12}\log(CkT^2/t).

$$
Take $k$ sufficiently large in terms of $\epsilon$, then absorb the fixed logarithmic power in (3) into $D^\epsilon$. This proves the weighted estimate; multiply the logarithmic inequality by at most $12$, taking a smaller epsilon, for the first part of (2). The finite-number-of-discriminants procedure and all thresholds are effective in fixed $k$. The argument does not accumulate an independent constant for each original prime.

The pair construction and the enhanced character are from R2118. The improvement comes from taking many same-class primes, using one coherent system of their phases for each actual prime, and bounding the same nonzero pair integers at the complex place before combining divisibility. In particular it improves R2118's simultaneous $D^{24+o(1)}$ to $D^{18+o(1)}$. For a single $p\equiv1\bmod12$ it improves the former $D^{2+o(1)}$ to $D^{3/2+o(1)}$. The discriminant can still grow and the class-number-one fields are outside these estimates. They do not establish a uniform exceptional-prime bound.
