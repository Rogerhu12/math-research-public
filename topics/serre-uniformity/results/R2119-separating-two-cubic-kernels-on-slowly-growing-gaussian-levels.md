# Separating two cubic kernels on slowly growing Gaussian levels

**Proved.** Retain the actual Gaussian levels and notation of [the whole Gaussian level at nontriple positive contact](R2119-the-whole-gaussian-level-at-nontriple-positive-contact.md). Write $W_i=p_i^{h_i}$ for distinct selected coefficients, $P=\prod_i W_i$, $s_0=\exp(2/3)$, and $\beta_i$ for the anticyclotomic cubic character at level $W_i$. Let $U>1$ be the radical of the nontriple positive contacts at $0$ outside six and $V$ the radical of the odd positive contacts at $1728$ outside six. All constants below are effective.

1. For each $\epsilon>0$ there is $B_\epsilon$ such that for any two selected $W_i,W_j>B_\epsilon$ with different cubic kernels, the rational ramification supports $T_+,T_-$ outside six of $\beta_i\beta_j,\beta_i/\beta_j$ partition $U$ and satisfy
$$
          T_\pm\gg_\epsilon P^{4s_0/9-\epsilon},\qquad
          U\gg_\epsilon P^{8s_0/9-\epsilon}.                              \tag{1}
$$
There is no condition on the rates at which the two selected levels grow.
2. Without any condition on the kernels or the levels,
$$
          U\gg_\epsilon P^{2s_0/3-\epsilon},\qquad
          UV\gg_\epsilon P^{2s_0/3+1/3-\epsilon}.                        \tag{2}
$$
Consequently after removing **all** selected coefficient primes, the remaining prime factors of $U$ alone have product $\gg_\epsilon P^{2s_0/3-1-\epsilon}$, and the remaining prime factors of $UV$ have product $\gg_\epsilon P^{2s_0/3-2/3-\epsilon}$. The exponents before subtracting $\epsilon$ are approximately $0.2985$ and $0.6318$. In particular a positive cubic contact outside the actual Gaussian coefficients is forced for sufficiently large full Gaussian level, including when all coefficients are first-layer. The same assertion holds after excluding any fixed finite set as well, upon changing the constant.
3. Allow also $U=1$ and put $S=\prod_{q\ge5,\ v_qJ<0,\ v_qJ\ {\rm odd}}q$ for $J=j(E)$. The radical of $UVS$ outside the selected coefficients is always $\gg_\epsilon P^{1/3-\epsilon}$. This permits arbitrary binary sign, signatures and denominators, and uses the effective inactive bound in the linked result. The growing outside support still has no absolute upper bound.

## The two conductor supports and their small primes

At each rational $q\mid U$ the two characters have exact inertia order three at every prime above $q$, including at an own coefficient. Inertia characters of that order lie in a single cyclic group there, by tameness. They are either equal or inverse. At the conjugate prime the same alternative holds, by anticyclotomicity. Precisely one of their product and quotient ramifies above $q$, and neither has ramification away from $6U$. Thus $T_+T_-=U$, with coprime factors, and each of the two characters $\gamma$ has conductor dividing $C T\mathcal O_I$, where $T$ is its respective factor and $C$ is an absolute integer supported at two and three. If the cubic kernels differ both $\gamma$ are nonprincipal. These facts permit either choice between a cubic character and its inverse; the two supports may be interchanged.

Take $Y=P^{1/3}/4$. For a prime ideal of $I=\mathbf Q(i)$, away from $6T$, of norm $\le Y$ with $\gamma(\mathfrak q)\ne1$, conjugation shows that the prime is split over its odd rational norm $q$. A split pole would give $P\mid q-1$ and is excluded. For a lift $g$ of its Frobenius, at least one of $\beta_i(g),\beta_j(g)$ is nontrivial. This remains true at $q\mid U/T$, since the value of the unramified $\gamma$ is independent of the lift even there. The signed cubic trace identity and its rational-root calculation from the linked result hold at this lift: $a=\pm t$ since $4q^3<P$. Consequently a Gaussian generator of $\mathfrak q$ belongs to one of the four lattices for an index $m=i$ or $j$,
$$
 \Lambda_{m,u}=\{b\in\mathbf Z[i]:b=u\bar b\bmod W_m\},\qquad
                         u=\pm z_m,\ \pm z_m^{-1},
$$
where $z_m$ is a primitive cube root in the quadratic coefficient ring. Indeed $z\pi+z^{-1}\bar\pi=\pm(\pi+\bar\pi)\bmod W_m$ yields $\pi/\bar\pi=\pm z^{-1}$ when $z=\beta_m(g)\ne1$. Unit changes and conjugation preserve the union. Crucially this lattice argument makes no Euler-factor deletion at $U/T$.

## Counting prime norms on the lattices away from small factors

Fix $1<s<s_0$, $X=Y^s$, and a fixed small $\delta>0$ with $2\delta<1/s$. For a single level $W$ above, the harmonic sum of the prime ideals detected on its four lattices with $X^\delta\le N\mathfrak q\le Y$ is
$$
                    O_\delta(1/W)+o_\delta(1)                             \tag{3}
$$
uniformly as $X\to\infty$. The constants in the little-oh bounds below are effective. Each lattice has index $W$, shortest nonzero length at least $\sqrt{W/3}$, and a reduced basis of diameter $O(\sqrt W)$, as proved in the linked result. For $W\ge X^{\delta/4}$ the unsieved disk count and partial summation starting at $W/3$ already give $O(\log(2Y)/W)=o_\delta(1)$.

Otherwise consider a dyadic interval $H<Nb\le2H$ with $H\gg X^\delta$, so $W\ll H^{1/4}$. Sieve rational split primes $\ell$ in the norms of lattice points in the annulus. The index is prime to each such $\ell$. There are $2\ell-1$ classes in $\mathbf Z[i]/\ell$ with norm divisible by $\ell$. For squarefree products $d$ of the sifting primes let $\rho(d)=\prod_{\ell\mid d}(2\ell-1)\ll_\eta d^{1+\eta}$. Counting the $\rho(d)$ lattice classes modulo $d$ using the reduced basis gives main term $\pi H\rho(d)/(Wd^2)$ and total remainder
$$
                 O_\eta(d^{1+\eta}+d^\eta\sqrt{H/W}).
$$
This follows from the boundary annulus error $O(1+\sqrt H/(d\sqrt W))$ per class. The densities $\rho(\ell)/\ell^2=2/\ell-1/\ell^2$ at split primes have sieve dimension one by Mertens for the fixed progressions modulo four. Apply the dimension-one upper sieve with level $D=H^{1/10}$ and sifting limit $D^{1/10}$. Its main term is $O(H/(W\log H))$ and the remainder, even after divisor weights, is $O_\eta(D^{2+\eta}+D^{1+\eta}\sqrt{H/W})=o(H/(W\log H))$. Prime norms in the annulus survive this sieve. Summing their reciprocals over the dyadic intervals gives $O((1+|\log\delta|)/W)$, since $\sum_{X^\delta/2\le 2^k\le X}1/k\ll1+|\log\delta|$. This proves (3). We use the ordinary dimension-one fundamental lemma and upper bound sieve throughout; for example see J. Friedlander and H. Iwaniec, *Opera de Cribro* (2010), Chapters 6 and 11.

## A cubic discrepancy on rough ideals

Fix either nonprincipal $\gamma$ and extend it completely multiplicatively by assigning one to every prime ideal above $6T$. Denote this filled character by $\widetilde\gamma$. The [fixed-field Hecke Burgess estimate with finite Euler-factor filling](R229-cubic-hecke-burgess-and-stronger-conductor-growth.md) gives, with any fixed smooth nonnegative $h$ of compact support in $(1/2,1)$ and $\int h=1$,
$$
 \sum_{\mathfrak a}\widetilde\gamma(\mathfrak a)h(N\mathfrak a/H)
                      \ll_{\eta,h} (2T)^{3/8+\eta}\sqrt H.              \tag{4}
$$
Indeed the primitive conductor norm and product of removed prime norms are $O(T^2)$ and the Mellin transform decays faster than any power. The fixed Gaussian ideal count gives $\sum h(N\mathfrak a/H)=\kappa_I H+O_h(\sqrt H+1)$ with $\kappa_I=\operatorname{Res}_{z=1}\zeta_I(z)>0$.

Suppose $T\le P^c$, with $0<c<4s_0/9$. Choose $s\in(1,s_0)$ so $3c/8<s/6$. Since $\sqrt X\asymp_s P^{s/6}$, (4) has a power saving against $X$ for $\eta$ sufficiently small. We must keep a substantial part of that discrepancy after removing prime factors below $z=X^\delta$. Sift by **rational** primes $\ell<z$ dividing $N\mathfrak a$. In ideal language the main proportion of survivors is
$$
 V_I(z)=\prod_{\ell<z}\prod_{\mathfrak l\mid\ell}(1-1/N\mathfrak l)
                         \asymp 1/\log z .
$$
Here and below only the fixed Gaussian field enters this Mertens estimate. Use the nonnegative sequence $h(N\mathfrak a/X)(1-\Re\widetilde\gamma(\mathfrak a))$. For squarefree $d$ the condition $d\mid N\mathfrak a$ expands into at most $3^{\omega(d)}$ ideal divisibility conditions with signs: for split $\ell$ take the union of the two prime ideals by inclusion-exclusion, for inert and ramified $\ell$ take its unique prime ideal. Each ideal divisor in this expansion has norm between $d$ and $d^2$. Complete multiplicativity, (4), and the smooth principal count give main term $\kappa_I X\prod_{\ell\mid d}(1-\prod_{\mathfrak l\mid\ell}(1-1/N\mathfrak l))$ with error
$$
 O_{\eta,h}\big(d^\eta(1+(2T)^{3/8+\eta}\sqrt{X/d})\big).
$$
Choose $\lambda>0$ sufficiently small, depending on the strict exponent gap $s/6-3c/8$. Summing these errors even with fixed divisor weights for $d\le X^\lambda$ is $O(X^{1-\kappa})$ for some $\kappa>0$. This is the available sieve level. The local densities have dimension one. For any prescribed $\tau>0$ the fundamental lemma therefore gives lower bound
$$
              (1-\tau)\kappa_I X V_I(z)                                  \tag{5}
$$
for the sifted sum when $\delta$ is small enough relative to $\lambda,\tau$ and $X$ is sufficiently large.

We give both error estimates on its upper side. An ideal that survives the sieve and has a prime ideal factor above $Y$ contributes at most $3/2$ times its ordinary weight. Summing over that factor overcounts the total. Put $\omega=\sqrt\delta$. For $Y<N\mathfrak q\le X^{1-\omega}$ the complementary ideal has scale $H=X/N\mathfrak q\ge X^\omega$. The same fundamental lemma applied to the principal count bounds its $h$-weight by $(1+\tau)\kappa_I H V_I(z)$ uniformly. Indeed the fixed Gaussian count supplies level $H^{1/4}$ with power saving, and $\log(H^{1/4})/\log z\ge1/(4\sqrt\delta)$. The remaining factors satisfy $X^{1-\omega}<N\mathfrak q\le X$. The rough complementary ideal count at scale $H$ is $O(1+H V_I(z))$ uniformly. For $H<z$ only the unit ideal is possible; otherwise the ordinary dimension-one upper sieve with sifting limit $\min(z,H^{1/40})$, level $H^{1/4}$, gives $O(H/\log z)$, since $H\ge z$. These bounds hold for unweighted sharp counts as well by the same disk count and positive upper sieve. The prime ideal theorem bounds the sum of the unit errors by $O(X/\log X)$. Fixed-field Mertens bounds the harmonic weight of this last interval by $O(\sqrt\delta)+o(1)$, and that of the full interval $(Y,X]$ by $\log s+o(1)$. In total the contribution from ideals with a large prime factor is at most
$$
 \kappa_I XV_I(z)\big(\tfrac32(1+\tau)\log s
                              +O_h(\sqrt\delta)+o(1)\big).               \tag{6}
$$
The constants in the explicit $\sqrt\delta$ error are independent of $\delta$ as it tends to zero. The fixed $\delta$ controls the rate of the final $o(1)$.

Any other contributing rough ideal has an exceptional prime ideal factor with norm in $[z,Y]$. Indeed a nontrivial value needs a nontrivial local value, and the filled and inert primes have value one. The remaining exceptional prime is split, so its norm equals its underlying rational prime. By (3) for both chosen levels, the harmonic weight of these factors is $O_\delta(W_i^{-1}+W_j^{-1})+o_\delta(1)$. Each complementary scale $X/N\mathfrak q\ge X/Y$ is a fixed positive power of $X$; the rough upper bound just proved gives $O_h(XV_I(z)/N\mathfrak q)$ uniformly (after taking $\delta<1-1/s$). Thus their total contribution is at most
$$
   XV_I(z)\big(O_{\delta,h}(W_i^{-1}+W_j^{-1})+o_{\delta,h}(1)\big).
$$
Since $\tfrac32\log s<1$, first choose $\tau$ sufficiently small, then $\delta$ sufficiently small, then the lower threshold for both $W_i,W_j$ sufficiently large, and finally $X$ sufficiently large. This contradicts (5). The choices require no relation between either level and $\log P$. Taking $c$ as close as desired to $4s_0/9$ proves (1) for each support, absorbing bounded cases into the constants.

## Absolute thresholds, all kernels, and removal of the actual coefficients

For a fixed $\epsilon$, let $B$ be the threshold just proved with a correspondingly smaller error. The product of all selected layers $W_i\le B$ is bounded by a constant depending only on $B$, since their rational primes are distinct. If two levels above $B$ have different kernels then $U\gg_\epsilon P^{8s_0/9-\epsilon}$ by (1). If not, all levels above $B$ have a common kernel (bounded $P$ is harmless). The preceding paper's common-kernel estimate gives $U\gg_\epsilon P^{2s_0/3-\epsilon}$. This proves the uniform first estimate of (2), regardless of the sizes of any remaining coefficients.

For the product with $V$, the distinct-large-kernel case suffices immediately since $8s_0/9>2s_0/3+1/3$. In the common-large-kernel case write $b=\log P_*/\log P$ for the largest quartic class fraction. Removing the bounded small factors from that class leaves a common-quartic, common-cubic-kernel product $\gg_\epsilon P_*$. The earlier simultaneous estimate for that class gives $U\gg_\epsilon P^{(4s_0/3)b-\epsilon}$. For $b\le1/2$ the earlier quartic sign comparison gives $V\gg_\epsilon P^{1/3-\epsilon}$, and use the uniform bound for $U$ just proved. For $b\ge1/2$ the majority comparison gives $V\gg_\epsilon P^{(2/3)(1-b)-\epsilon}$. Adding the exponents and minimizing at $b=1/2$ proves (2). Since $U$ and $V$ are coprime, stripping all selected coefficient primes costs at most $P$ once. The previously proved inactive estimate for the outside radical of $VS$ supplies statement 3, as $2s_0/3-2/3>1/3$. This proves a necessary lower bound on actual outside contacts, with the Serre uniformity problem still open.
