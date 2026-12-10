# Preserving the local Hermite coefficients at every prime in a moving interval with a uniform real tail

Let $W_N,\mathcal M_N,\mathcal B_N,h_n,P_*,J(n),a_p^*$ have the meanings of the [two-type fixed reading](2026-12-10-one-two-type-hermite-reading-with-a-superexponential-real-tail-and-the-exact-original-denominator.md). Retain precisely the good study primes in that comparison. Let $\mathscr P$ be any subset of them in $(P,2P]$, where $P\ge5$. Both $P$ and the subset may depend on $N$.

Choose one faithful global dual class. At every $p\in\mathscr P$ prescribe any $\mathbf Q_p$-linear representative $\sum_n d_{p,n}h_n$ of its local class. There is a single rational representative $L_N=\sum c_n h_n$ of the original global class satisfying
$$
 c_n-d_{p,n}\in\mathbf Z_p\quad (p\in\mathscr P,\ n\le N),\qquad
 |c_n|\le \frac{\exp(Cn)}{2n!J(n)}.                                 \tag{1}
$$
The positive indices are multiples of six. The absolute constant $C$ is independent of the moving interval, the prescribed representatives and the window. In particular the denominator of $L_N(P_*)$ is still $\prod_p p^{(e_p(N)-v_p(a_p^*))_+}$. The part of the *same rational reading* above $m$ has real absolute value at most $\exp(-\tfrac12m\log m+O(m+1))$ uniformly in $P,N$.

## Bounding every coefficient of a first-dual adjustment

For each $k$ divisible by six and $p\in\mathscr P$ set
$$
 b_p(k)=
 \begin{cases}
 D+v_p(D!),\quad D=\lfloor k/(p-1)\rfloor,&p\ {\rm split},\\
 \lfloor k/(p-1)\rfloor,&p\ {\rm inert}.
 \end{cases}
$$
All the Hermite coefficients of $p^{b_p(k)}\mathcal M_k^\vee$ are $p$-integral. At a split prime decompose the integer-valued polynomials modulo constants on $\mathbf Z_p^\times$ under the tame group. On residue weight $s$, $0\le s<p-1$, they have the form $t^s Q(t^{p-1})$. At a nontrivial weight, integrality up to a constant implies integrality: the discarded constant disappears on applying the nontrivial integral idempotent, and $t^s$ is a unit at every test point. At weight zero only the nonconstant coefficients matter. In either case $\deg Q\le D$. The geometric-node basis in [the native-coefficient proof](2026-12-10-the-forced-denominators-of-the-low-hermite-coefficients-in-a-simultaneous-two-type-reading.md) gives the stated bound on every coefficient. The change back to the physical Hermite basis is by units.

At an inert prime $\mathcal M_k$ is the full integral $w$-jet lattice. Its rational jet with a single Hermite coordinate $h_j=1$ is the truncation of
$$
                    z(w)^j/(j!\,U(z(w))).
$$
The fixed parameter $w=x^{-1/2}$ has $z(w)=\int_0^w(1+t^6)^{-1/2}dt$ after fixing the sign of $w$ at zero. Work in the ring of formal series $\sum_i a_iw^i$ with $v_p(a_i)\ge-i/(p-1)$. It is closed under multiplication and inversion of constant-one series. The coefficient of degree $i$ in $z(w)/w$ has denominator dividing $i+1$ at $p$, hence that series and its inverse belong to the ring. The Weierstrass sigma series is Hurwitz integral at every such prime by [Ônishi's universal elliptic sigma theorem](https://arxiv.org/abs/1003.2927). Since $v_p((i+1)!)\le i/(p-1)$, its ratio $\sigma(z)/z$ satisfies the same coefficient estimate. Substituting $z=z(w)$ preserves the estimate, using $z(w)/w$ in the ring. Therefore $U(z(w))=(\sigma(z(w))/w)^{90}$ and its inverse belong to it. Multiplication by $z(w)^j/j!$ preserves the estimate on the resulting coefficients, since $v_p(j!)\le j/(p-1)$. After truncation at $k$ the pure Hermite jet becomes integral upon multiplying by $p^{\lfloor k/(p-1)\rfloor}$. Testing every integral functional on all these pure jets proves the bound, including nontrivial tame weights.

Now put $B_k=\prod_{p\in\mathscr P}p^{b_p(k)}$. We have $b_p(k)\le 2k/(p-1)$ and $b_p(k)=0$ when $p>k+1$. Chebyshev's bound on $\sum_{p\le2P}\log p$ gives $\log B_k\le Ck$ with a uniform $C$. First choose a rational representative matching the local prescriptions to the indicated coefficientwise integral precision by CRT, while retaining its class at every place. To see this, start from a rational lift and approximate the required differences in the global lattice $\mathcal M_N^\vee$ at the finite set of prescribed primes; it is dense in the product of its completions at this set. Then descend through $k=N,N-6,\ldots,6$. Use adjustments in $B_k\mathcal M_k^\vee$, pulled back to $N$. Their coefficients are integral at every prescribed prime. By the exact leading ideal from the fixed-reading proof, they change the $k$-th coefficient in steps of $B_k/(k!J(k))$ and leave higher coefficients unchanged. Centering in the corresponding interval gives (1). The Gaussian estimate for the fixed physical theta section absorbs $\exp(Ck)$ without changing the leading exponent of its real tail.

## One rational low sum at the entire interval

Take $N\ge2P$ and $\mathscr P$ in $(P+1,2P-1]$. At each designated place choose the representative projected onto its native weights $r\mid n$, $r=p-\chi_K(p)$. This is valid over $\mathbf Q_p$: in Hermite coordinates the tame projector simply erases the other indices, and the original character factors through that projector. Write $D=\lfloor N/r\rfloor$ and $e=D+v_p(D!)$, with $D,e$ understood separately at each prime. The rational numbers
$$
        Y=\sum_{n\le 2P}c_n h_n(P_*),\qquad Z=L_N(P_*)-Y
$$
then satisfy, simultaneously at every $p\in\mathscr P$,
$$
 \begin{split}
 v_p(\operatorname{den}Y)
   &=\big(e+1-v_p(D)-v_p(h_r(P_*))\big)_+,\\
 |Z|&\le \exp(-P\log(2P)+O(P+1)).
 \end{split}                                                        \tag{2}
$$
A zero Hermite value has infinite valuation. Indeed the only native positive index through $2P$ is $r$. All other coefficients in the partial sum are $p$-integral by (1). The physical $h_n(P_*)$ are $p$-integral: the fixed section is a rational integral multiple of the [six-sigma product](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md), whose fixed denominator involves only discarded places; Hurwitz integrality also survives multiplication and the displayed CM substitutions of that product.

For split $p$, formula (1) of the native-coefficient proof applied at $j=1$ gives $v_p(c_r)=-e+v_p(D)-1$. At an inert prime its extra term $v_p(h_r(U))$ is zero. To verify this, truncate the invariant mass-zero module at $r$. All its elements start in degree $r$ and the integral tame projector of $w^r$ has coefficient one at degree $r$, since the tame action has diagonal one there. Thus the ideal of its $r$-th Hermite values is $r!\mathcal O$. In the cyclic presentation the same ideal is $(g^r-1)h_r(U)\mathcal O$. Both $r!$ and $g^r-1$ have valuation one. This proves the assertion and (2).

For example, if $a_p^*=0$ for every $p\in\mathscr P$, the exponents in (2) are exactly the exponents in the denominator of $Z$ at these same places, since $L_N(P_*)$ is integral there. If any displayed exponent is positive, $Z\ne0$, so the denominator outside the interval subset also satisfies
$$
 \log\operatorname{den}_{p\notin\mathscr P}(Z)
 \ \ge\ P\log(2P)-O(P+1)
       -\sum_{p\in\mathscr P}\big(e+1-v_p(D)-v_p(h_r(P_*))\big)_+\log p .
$$
This follows from the rational numerator having absolute value at least one. The interval contribution measures the true leading Hermite values $h_r(P_*)$. Prime divisors outside that interval can still enter the tail and its complementary low sum, even when the denominator of the full reading has fixed support.
