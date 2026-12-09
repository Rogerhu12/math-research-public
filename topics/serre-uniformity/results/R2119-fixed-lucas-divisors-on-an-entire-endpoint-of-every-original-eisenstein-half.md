# Fixed Lucas divisors on an entire endpoint of every original Eisenstein half

Use the true $K=k=\mathbf Q(\sqrt{-3})$ negative-square branch, an actual exceptional $p>37$, and the same rational half of $P_-$ and ordered factorization $XY=b$ as in [R2117](R2117-the-two-squarefree-pole-factors-and-the-fixed-five-isogeny.md). Thus $u=a^{2p}$, $v=b^{2p}$, $a,b$ are coprime positive integers prime to six, $X,Y>1$, and

$$
 3^j X^{4p}-Y^{4p}=2z^2,\qquad j=1\text{ or }5,\quad z>0,\quad e=(z/3).

$$
For $P_+$ interchange the two original endpoints. At every true pole $q\mid ab$ define

$$
 s_q=(-3/q),\qquad C_q=(q-s_q)/p .

$$
This is a positive integer by the original pole congruence. Put

$$
 \pi=1+\sqrt{-2},\qquad \rho=\pi/\bar\pi,\qquad
 \epsilon=5+2\sqrt6,\qquad \tau=(1+\sqrt2)^4=17+12\sqrt2 .

$$
Use conjugation in the displayed quadratic field. For $C\ge1$ define **nonzero rational integers**

$$
 U_C=\frac{\pi^C-\bar\pi^C}{2\sqrt{-2}},\quad
 V_C=\epsilon^C+\epsilon^{-C}-2,\quad
 W_C=\tau^C+\tau^{-C}-2,\quad T_C=2^C-1,\qquad
 D_C=U_C V_C W_C T_C.                                               \tag{1}

$$
Here $\pi,\bar\pi$ have distinct prime ideals above three, and $\epsilon,\tau>1$, so none of the sequences vanish.

**Theorem.** Every $q\mid Y$ divides $U_{C_q}$; the factor $Y>1$ is compulsory. Moreover there is **one choice for the entire half** with the following alternatives:

$$
 \begin{array}{c|l}
 \text{first alternative}& q\mid X\ \Longrightarrow\ q\mid V_{C_q}\\
 \text{second alternative}&q\mid a\ \Longrightarrow\
   q\mid U_{C_q}\ (q=1,23\bmod24),\
   q\mid W_{C_q}\ (q=11\bmod24),\
   q\mid T_{C_q}\ (q=13\bmod24).
 \end{array}                                                         \tag{2}

$$
In particular at least one whole original endpoint has $q\mid D_{C_q}$ for **every** prime on it. This excludes *both* rational halves if each of $a,b$ has even one divisor $q$ with $q\nmid D_{C_q}$. All quantities in this last test use only the original $p$ and the actual pole. They do not require knowing $X,Y,z$ or the parameter of a half in advance. For either half, two poles on opposite endpoints with

$$
                         q+1\le p\,\log(q)/\log(17+12\sqrt2)            \tag{3}

$$
also suffice for exclusion (each pole uses its own $q$ in (3)). There is always a $q\mid Y$, at which in fact $C_q\ge (2\log q+\log2)/\log3$. These are constraints on the true poles including those where a fixed Frey trace difference is exactly zero.

When $a=1$, the second entire-endpoint alternative is vacuous, while the nontrivial $Y$ and its Lucas condition remain compulsory.

There are two additional conclusions. First, at **every split pole** of both endpoints

$$
                     C_q\gg(\log q)^2,                                 \tag{4}

$$
with an effective absolute constant. For $q\mid a,\ q=1\bmod24$ the exponent improves to three. Second, if the fundamental unit $\epsilon$ is not a $p$-th power in $(\mathcal O_{\mathbf Q(\sqrt6)}/p^2)^\times$, there is a finite fixed list of nonzero norm sequences giving $C_q\gg\log q$ at **every** prime of $ab$, on both sides, and all sufficiently small-cofactor poles can be individually excluded. The unconditional alternatives (1)–(4) allow any behavior of that unit at $p$.

The norm-one power classes, their common global unit exponent, and their coefficient-prime restrictions are existing inputs from [the split opposite-pole unit theorem](R2117-three-norm-one-units-and-one-global-exponent-at-split-opposite-poles.md) and [the two inert opposite-pole tests](R2117-norm-one-power-residues-at-both-inert-opposite-poles.md). The new conclusions here are the fixed integer divisors on an entire endpoint and the cofactor growth obtained from all actual residue slots and independent powers.

## 1. The one global unit exponent

Use the two exact factorizations proved in Part II of R2117 in the section on the fourth-division comparison. With $\theta=\sqrt{-2}$, $r=\sqrt6$, there are integral elements $\gamma,\delta$ in their respective quadratic fields and **one integer $k$** such that

$$
 \begin{split}
  \alpha=Y^{2p}+\theta z&=(1+e\theta)^j\gamma^{4p},\\
  \beta=2z+3^{(j-1)/2}r X^{2p}&=(2+r)\epsilon^{k}\delta^{4p}.
 \end{split}                                                          \tag{5}

$$
Indeed their norms are $3^jX^{4p},-2Y^{4p}$ respectively, their conjugates have no common odd prime ideal, and the order at 2 in the second norm is one. Both quadratic fields have class number one; the imaginary units are the two signs and the real units are the signs times powers of $\epsilon$. Reduction at three assigns the prime $1+e\theta$ in the first line. The established sign in (5) will cancel on dividing each line by its conjugate. In the second line $(2+r)/(2-r)=-\epsilon$. Consequently with $K=2k+1$,

$$
      \alpha/\bar\alpha=\rho^{ej}(\gamma/\bar\gamma)^{4p},\qquad
      \beta/\bar\beta=-\epsilon^{K}(\delta/\bar\delta)^{4p}.           \tag{6}

$$
The first alternative in (2) is used if $p\nmid K$, the second if $p\mid K$. A different unit choice multiplying $\delta$ by $\pm\epsilon^v$ changes $k$ by a multiple of $4p$, which leaves the criterion invariant.

For a quadratic field $J$ unramified at $q$, its residue norm-one group consists of the elements of $(\mathcal O_J/q)^\times$ with product with their conjugate equal to 1. It is cyclic of order $q-(\operatorname{disc}J/q)$: in the split case use the first component, in the inert case use the norm kernel from $\mathbf F_{q^2}$. All the ratios of conjugate units used below are **in this group**. A $p$-th power in it is killed by $C_q$ whenever its quadratic splitting sign is $s_q$. Signs themselves are $p$-th powers there since $p$ is odd.

## 2. The two forced factors and the other endpoint

At $q\mid Y$, $\alpha/\bar\alpha=-1\bmod q$ and $\gamma$ is a unit. As $p\nmid j$, (6) makes $\rho$ a $p$-th power in the norm-one group for $\mathbf Q(\sqrt{-2})$. The quartic equation modulo $q$ gives $(6/q)=1$: $2z^2=3^jX^{4p}$, all displayed factors here being $q$-units and $j$ odd. Since $(-2/q)(6/q)=s_q$, this norm-one group has size $pC_q$. Thus $\rho^{C_q}=1$ in it. Clearing the denominator $\bar\pi^{C_q}$ and dividing by $2\theta$, a unit at $q$, gives $q\mid U_{C_q}$. This works on both splitting types and uses every prime of $Y$.

At $q\mid X$, the second ratio in (6) is $1\bmod q$ and $\delta$ is a unit. The nonzero values in the quartic equation give $(-2/q)=1$, so $(6/q)=s_q$. If $p\nmid K$, Bézout shows that $\epsilon$ itself is a $p$-th power in this norm-one group of order $pC_q$. We obtain $\epsilon^{C_q}=1$, whence $q\mid V_{C_q}$.

For $q\mid a$ we use the actual signed specialization in [the second fixed Frey comparison](R2119-a-second-fixed-frey-curve-at-every-prime-of-the-opposite-endpoint-of-an-original-half.md). In its notation, $s=c/d\bmod q$ satisfies $s^2=3$, and the exact rational formulas give

$$
         ez/Y^{2p}= -2\bmod q,\qquad
         3^{(j-1)/2}(X/Y)^{2p}= A/B= -s\bmod q.                     \tag{7}

$$
All factors in (6) are units at $q$. The first ratio at (7) is

$$
              \frac{1-2e\theta}{1+2e\theta}=\rho^{2e}.

$$
Thus $\rho^{e(2-j)}$ is a $p$-th power in its norm-one group. Since $j=1,5$, $p>37$, $\rho$ itself is one. For the other ratio set $r_2=sr/3$, so that $r_2^2=2$ in $\mathcal O_{\mathbf Q(\sqrt6)}/q$, and conjugation negates $r_2$. Direct rationalization gives

$$
  \frac{\beta}{\bar\beta}\equiv
          \frac{4e+3r_2}{4e-3r_2}
           =-(1+r_2)^{4e},\qquad
  (1+r_2)^{4e}\epsilon^{-K}\text{ is a norm-one }p\text{-th power}. \tag{8}

$$
Both signs of $s$ are allowed; replacing it by its negative inverts $(1+r_2)^4$.

Since $(3/q)=1$, the classes at the opposite endpoint are exactly among $1,11,13,23\bmod24$. At $1,23\bmod24$ the imaginary splitting sign $(-2/q)$ equals $s_q$, so $q\mid U_{C_q}$ already without a condition on $K$. At $11\bmod24$, $(6/q)=s_q=-1$. If $p\mid K$, (8) shows that the norm-one element $(1+r_2)^4$ is a $p$-th power in that group. Its $C_q$-th power is one, hence $q\mid W_{C_q}$ independently of the choice of $r_2$. At $13\bmod24$ both quadratic norm-one groups have the opposite sign to $s_q=+1$. Here the original split-Tate equation and the opposite-endpoint fourth power give $2,3\in\mathbf F_q^{\times p}$, so $q\mid T_{C_q}$. This proves (2).

The elementary bounds $|U_C|\le 3^{C/2}/\sqrt2$, $V_C<\epsilon^C$, $W_C<\tau^C$, $T_C<2^C$ now prove (3) and the stronger bound on $Y$. For example a prime that passes in its designated line of (2) satisfies $q<\tau^{C_q}$, and $q+1\ge pC_q$. For the divisibility-only test $D_C$ in (1) one uses the same estimate on each individual factor since a prime divisor of a product divides a factor. In particular, for every fixed $C_0$, if $p>\max_{1\le C\le C_0}|D_C|+1$, every pole with cofactor at most $C_0$ must lie outside one entire endpoint, and all of them lie outside $Y$. The growth formulation (3) avoids first fixing $C_0$.

## 3. All split poles give at least two independent powers

At a split pole of either endpoint $432=2^4 3^3$ is a $p$-th power in $\mathbf F_q$, from the original Tate unit equation (4) in the second fixed Frey comparison. At $q\mid a$ the same comparison gives that both 2 and 3 are $p$-th powers. These two positive rationals are multiplicatively independent. At $q\mid a$ with $q=1\bmod24$, $-2$ also splits. In one residue component (7) and (6) give in addition the power $\rho$. The three elements $2,3,\rho$ are multiplicatively independent: the two prime valuations over three of $\rho$ are opposite, those of 3 agree, and 2 is independent of both.

For $q\mid Y$ split, $-2$ splits, and (6) above gives the two powers $432,\rho$, again independent. For $q\mid X$ split, $(-2/q)=1$. Exactly one component of $\alpha\bmod q$ is nonzero: in it $\alpha=2Y^{2p}$, while $\bar\alpha=0$. In that residue component (5) gives the additional $p$-th power $2/(1+e\theta)^j$. It is multiplicatively independent of $432$, as seen by subtracting the two valuations above 3. Its coefficient list has fixed size for $e=\pm1,\ j=1,5$.

For completeness, for each fixed list of multiplicatively independent algebraic numbers $g_1,\ldots,g_r$ above, the reductions of the monomials $\prod g_i^{b_i}$, $0\le b_i\le L$, are all distinct at a good degree-one prime over $q$ if $L\le c\log q-1$, for an effective constant $c>0$ depending only on this list. Indeed clear their fixed denominators to bound the norm of the nonzero difference of any two such monomials by $C^{1+L}$. A collision forces divisibility of this integer by $q$. Only finitely many lists occur, and 2 and 3 are excluded. All the monomials lie in $\mathbf F_q^{\times p}$ of size $C_q$. This proves (4) and its cubed-log assertion. There is no prime distribution theorem in this argument.

## 4. Fixing the common exponent at the original coefficient

In the finite ring $\mathcal O_{\mathbf Q(\sqrt6)}/p^2$ the class of a unit modulo $p$-th powers has exponent dividing $p$. Call the class of $\epsilon$ nonzero if $\epsilon\notin((\mathcal O_{\mathbf Q(\sqrt6)}/p^2)^\times)^p$. This is directly testable by raising $\epsilon$ to $p-(6/p)$: in the norm-one units reduction modulo $p$ has that prime-to-$p$ order and the principal group modulo $p^2$ has exponent $p$. Conversely an element in this norm-one group is a $p$-th power in the full unit group if and only if its principal part vanishes. This follows from the prime-to-$p$ Teichmüller subgroup and the principal units of the unramified quadratic algebra, including a split algebra. Thus $\epsilon^{p-(6/p)}\ne1\bmod p^2$ is exactly the stipulated nonzero condition.

All original endpoint primes are $1$ or $-1\bmod p$, so their $p$-power factors have the required signs modulo $p^2$. The [coefficient-place calculation, final section](../notes/2026-12-08-simultaneous-order-lifting-at-the-poles-of-an-original-half-point.md) gives, in the chosen $AB/L^2=v/u$ normalization, $d=0\bmod p^2$ if $e_3=0$, and $c/d=-3/2\bmod p^2$ if $e_3=1$, with $j=1+4e_3$. All ratios used next are units where divided. In the two cases

$$
 (ez/Y^{2p},\,3^{(j-1)/2}(X/Y)^{2p})
          =(1,1)\quad\text{or}\quad(-11,9) \pmod {p^2}.

$$
Indeed these are $J_0/B,A/B$, evaluated at the just specified chart. It follows that $\beta/Y^{2p}$ equals $2e+r$ modulo $p^2$ in the first case and $-22e+9r$ in the second. The identity $22+9r=(2+r)\epsilon$, together with $(2+r)/(2-r)=-\epsilon$, gives the following consequences of (6) in the same unit group:

$$
 \epsilon^{K-e}\text{ is a }p\text{-th power if }j=1,\qquad
 \epsilon^{K+3e}\text{ is a }p\text{-th power if }j=5.              \tag{9}

$$
When the unit class is nonzero, necessarily $K\equiv e$ or $K\equiv-3e\bmod p$, respectively. In particular the first alternative of (2) applies at every prime of $X$.

At $q\mid a,\ q=11\bmod24$, (8) is now a $p$-th power condition on a member of the fixed list

$$
                 \tau^{\pm1}\epsilon^v,\qquad v\in\{1,-1,3,-3\},
                  \quad\text{in }\mathbf Q(\sqrt2,\sqrt6).

$$
One chooses the prime above $q$ with $\sqrt2$ reducing to $s\sqrt6/3$; it exists by independent signs in the biquadratic field. The list has no roots of unity: changing the sign of $\sqrt2$ alone in the real biquadratic field inverts $\tau$ and fixes $\epsilon$, and $\tau>1$. The images for the indicated choice are in the norm-one group for $\mathbf Q(\sqrt6)$ modulo $q$, with size $q+1$. Thus $q$ divides $\left|N_{\mathbf Q(\sqrt2,\sqrt6)/\mathbf Q}\big((\tau^{\pm1}\epsilon^v)^{C_q}-1\big)\right|$ for one choice. These absolute norms are nonzero and bounded by $C_1^{1+C_q}$ with $C_1$ effective and absolute. The other classes at $a$ were handled without the nonzero assumption. Together with the bounds for $X,Y$ this proves the last claim. In particular the possible degeneracy of the fixed real-unit test is kept separate from (2); (2) persists even if it degenerates.

These conclusions constrain the actual factorization of the original denominator. A half can survive these arguments if its true poles lie in the permitted classes and have sufficiently large cofactors; no exclusion in that remaining range is asserted.
