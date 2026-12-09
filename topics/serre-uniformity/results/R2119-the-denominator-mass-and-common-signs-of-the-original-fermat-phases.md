# The denominator mass and common signs of the original Fermat phases

Let the original non-CM rational elliptic curve have an irreducible two-division cubic $F$ and splitting field $L$. The principal conclusion applies to every positive rational $J=j(E)$, with either possible signature of $F$: whenever the actual mark $w=-1/T$ has a global $p^s$-th root in $F$ at an attained normalizer level $p^a$, a set of actual poles with matching two-division and Cartan signs carries strictly more than two thirds of the logarithmic denominator mass. At these poles the signs agree at the full attained $p^a$, and their valuation is divisible by $2p^s$. Any three such coefficient primes have a common matching pole. A weighted argument gives a single common-sign subproduct larger than the two-thirds power of the whole selected level product.

The proof first treats the totally real field and then removes that restriction using the congruence of the actual rational trace modulo $p$. For $J<0$ the final section keeps an explicit real-place term instead of asserting the same unconditional finite-mass bound. The global root is a hypothesis throughout; the ordinary moving-field theorem supplies it only under its stated small-field tests.

## The totally real case

Keep the original non-CM rational curve $E$ with totally real two-division field $L$ and cubic subfield $F=\mathbf Q(r_1)$. Here $r_1,r_2,r_3$ are the three nontrivial abscissas. Put $J=j(E)$, $D=\operatorname{den}J$, $H=h(J)$ for the absolute logarithmic height, and

$$
 w_i=-\frac{(r_j-r_\ell)^2}{(r_i-r_j)(r_i-r_\ell)},\qquad w=w_1.

$$
Suppose for one attained nonsplit Cartan normalizer prime power $p^a$, $p>37$, that $w\in F^{\times p^s}$ for $1\le s\le a$. The proof of the denominator assertion requires only this actual power, total reality and the original avoidance of small poles. It applies, in particular, at every selected positive cubic contact where the [moving ordinary class theorem](R2119-one-ordinary-kummer-quotient-for-all-cubic-contact-levels-and-original-poles.md) supplies such a power. There is no condition on a relative cyclotomic class group, and no requirement that the own valuation $v_pJ$ be a positive cubic contact once the global power is given. The hypotheses permit the quadratic sign of the normalizer to vary. They also permit arbitrary conductor of the two-division cubic.

There is a subset $S_p$ of the original rational denominator primes whose weights $d_q=-v_qJ$ satisfy

$$
 D_{1,p}:=\prod_{q\in S_p}q^{d_q}>D^{2/3},
 \qquad
 \log D_{1,p}>\frac23\bigl(H-\log 2048\bigr).                         \tag{1}

$$
Every $q\in S_p$ has $2p^s\mid d_q$ and unramified two-division field at $q$. If $L$ has group $S_3$ write $k_2$ for its quadratic sign field; otherwise use the trivial sign. Let $K_p$ be the actual rotation field. Then at every one of these primes

$$
               q\equiv\chi_{k_2}(q)=\chi_{K_p}(q)\pmod {p^a}.          \tag{2}

$$
Here each sign is $1$ or $-1$. In particular one may enlarge $S_p$ to all original poles satisfying the displayed splitting and divisibility requirements when applying (1). It follows unconditionally on this power branch that $J<2048\sqrt D$. Thus whenever the available aligned even poles do not carry the required weight, the point $w$ is not a $p^s$-th power in its actual cubic field. At $s=1$ this forces the full original $p^a$ in both factors of the moving ordinary class quotient at a positive cubic contact. If at the same time the small-cubic class and unit tests force $w$ to be a $p$-th power, the original prime is excluded. The criterion deals with actual poles even when there are arbitrarily many of them.

For a finite nonempty set of such primes put $N_+=\prod p^a$, with at least a $p$-th power in $F$ required for each prime (the individual depths $s$ may differ). Every subset of **at most three** of these coefficient primes has a common original pole in all its respective $S_p$. In particular some original denominator prime $q$ is $1$ or $-1$ modulo the product of the full attained powers for any specified triple. Also, for the whole set, one actual pole satisfies

$$
          q\ge 2N_+^{2/3}-1,                                           \tag{3}

$$
and is congruent to a single one of these signs modulo a subproduct strictly larger than $N_+^{2/3}$. For $N_+$ with at most three distinct prime factors one can replace $N_+^{2/3}$ in the numerical lower bound by $N_+$.

## The real trace

The identity

$$
 (w_i-1)^3=(J/256)w_i,\qquad
                  \sum_i w_i=3,\qquad \prod_iw_i=1

$$
holds on this actual cubic field. At a real embedding, two of the $w_i$ are negative and the other positive, by ordering the three real $r_i$ in their defining formula. The Legendre expression gives $J\ge1728$, so $H=\log(DJ)$. Let $n=p$ for the moment and $\beta=w^{1/n}\in F$. Write its three conjugates as $a_0,-b,-c_0$ with $b\ge c_0>0$. Then $a_0bc_0=1$, $a_0^n-b^n-c_0^n=3$, and $a_0>b$, $c_0<1<a_0$. If $a_0\ge b+c_0$, the factorization

$$
 a_0^3-b^3-c_0^3-3a_0bc_0
    =(a_0-b-c_0)(a_0^2+b^2+c_0^2+a_0b+a_0c_0-bc_0)

$$
gives $a_0^3-b^3-c_0^3\ge3$.
As $a_0>b,c_0$, one obtains
$3=a_0^n-b^n-c_0^n>a_0^{n-3}(a_0^3-b^3-c_0^3)>3$. Thus the rational trace $\tau=\operatorname{Tr}_{F/\mathbf Q}\beta$ satisfies

$$
        -c_0<\tau<0,\qquad
        c_0^n=256(1+c_0^n)^3/J < 2048/J.                              \tag{4}

$$
In particular the nonzero trace has absolute value strictly less than one. For an integral ordinary mark this real inequality already excludes its power, by integrality of the trace. The new estimates use the full rational numerator and denominator when $J$ has actual poles.

## The exact valuation on either side of a pole

All non-poles of $J$ away from 2 are integral for $w_i$ by the monic equation above. They are therefore integral for all conjugates of $\beta$. The same holds at 2 when $v_2J\ge8$. In the remaining dyadic case, 2 is not a true pole of the original exceptional curve, so $0\le v_2J<8$; the monic equation gives a root of valuation $8-v_2J$ in the normalization $v_2(2)=1$, by its Newton polygon. Its valuation in the integral local normalization of $L$ is $e(8-v_2J)$, where $e\mid6$. The degree-six splitting field of a cubic at 2 has $e\in\{1,2,3,6\}$, so this positive integer has no prime factor larger than 7. Consequently this root cannot be a $p$-th power. Since all conjugate marks here are $p$-th powers, that dyadic case cannot occur.

At any true pole $q$, take one place of $L$ above $q$ and permute the roots so that $\lambda=(r_2-r_1)/(r_3-r_1)$ has positive valuation; normalize $v_q(q)=1$ throughout. Write $v_q(\lambda)=l=d_q/2$ by the Legendre invariant. The three conjugate marks in the appropriate order are

$$
        w'_1=-\frac{(1-\lambda)^2}{\lambda},\qquad
        w'_2=\frac{1}{\lambda(1-\lambda)},\qquad
        w'_3=-\frac{\lambda^2}{1-\lambda}.

$$
Let $\beta_i^n=w'_i$ be the corresponding conjugates. Then $r=-\beta_1/\beta_2$ has $r^n=(1-\lambda)^3$, so its residue $\zeta_q$ is an $n$-th root of unity. If $\zeta_q=1$, Hensel's unit calculation gives $v_q(r-1)=l$, using $q\nmid3n$; the excluded small and coefficient primes cannot be true poles. Therefore $v_q(\beta_1+\beta_2)=(1-1/n)l$, strictly greater than $v_q(\beta_3)=2l/n$. If $\zeta_q\ne1$, the first pair has valuation $-l/n$, strictly less than the third. Thus

$$
      v_q(\tau)=
       \begin{cases}
          d_q/n, & \zeta_q=1,\\
          -d_q/(2n), & \zeta_q\ne1 .
       \end{cases}                                                     \tag{5}

$$
The distinction is intrinsic since the trace is rational. Swapping the two negative-valuation labels merely inverts the residue. Define $S_p$ by the second case. Its primes have unramified $L$: the local Galois group fixes the unique positive-valuation label, so only the transposition of the other two can occur. Inertia fixes $\zeta_q$ on the prime-to-$q$ residue roots of unity, while this transposition acts on it by inversion. The odd-order nontrivial $\zeta_q$ disallows inertia. The unramified Frobenius then sends $\zeta_q$ to $\zeta_q^{\chi_{k_2}(q)}=\zeta_q^q$.

More precisely, with the originally assumed depth $s$, take the unique real roots $\gamma_i^{p^s}=w'_i$, so $\beta_i=\gamma_i^{p^{s-1}}$. The residue of $-\gamma_1/\gamma_2$ has order exactly $p^s$ for $q\in S_p$, because raising it to $p^{s-1}$ gives $\zeta_q\ne1$. The same labels are integral in the unramified local normalization; their negative valuations are $-d_q/(2p^s)$, giving $2p^s\mid d_q$. The two-division Frobenius therefore gives $q\equiv\chi_{k_2}(q)\bmod p^s$.

Finally the original Tate representation at the full attained $p^a$ has its primitive Tate line stabilized by decomposition, with eigenvalue ratio $q$ up to interchange on Frobenius, and scalar projective inertia. In the nonsplit Cartan a rotation fixing a primitive line is scalar (identify the free rank-two module with the unramified quadratic order). A nonrotation in its normalizer has square scalar and trace zero. The first case gives $q\equiv1\bmod p^a$; the second gives $q\equiv-1\bmod p^a$, using the Tate diagonal characters directly also at higher depth. Both cases allow the usual simultaneous quadratic twist. Comparing signs even modulo $p$ proves (2), including the unramifiedness of the rotation sign at $q$.

## The weighted inequalities

Put $D_0=D/D_{1,p}$. Equation (5) says that the reduced denominator of $\tau$ is exactly $D_{1,p}^{1/(2p)}$, and its nonzero integer numerator is divisible by $D_0^{1/p}$. There are no denominator contributions at other primes. Applying (4) gives both

$$
 D_0<\sqrt{D_{1,p}},\qquad J D_0<2048\sqrt{D_{1,p}} .

$$
These prove (1), including strictness when $J$ is small. In particular $D>1$ under the hypotheses. The method uses one trace in the actual cubic field and compares its valuations at all actual poles; a list of possible primes with no forced support would not give these inequalities.

For simultaneous primes, give each denominator prime $q$ mass $d_q\log q/\log D$. Each set $S_p$ has mass strictly greater than $2/3$, so any three have nonempty intersection by the union bound for their complements. To use the whole set, weight its coefficient primes by $\log(p^a)$. Averaging the sum of the weights of the sets containing a denominator prime gives strictly more than $(2/3)\log N_+$. For some $q$ the containing subproduct $M_q$ is therefore greater than $N_+^{2/3}$. All its signs in (2) are the single two-division sign at $q$, so $M_q\mid q-\chi_{k_2}(q)$. Since $M_q$ is odd and $q$ is an odd prime, $q\ge 2M_q-1$. This proves (3) and gives the claimed stronger bound for a specified triple. When no such triple of powers is available the general whole-level local restriction remains $N\mid q^2-1$ at every true pole; the proof does not assume all signs already agree.

## An integer congruence and the other real signs of $J$

In the preceding proof the rational trace at degree $p$ carries an additional numerator factor. This permits a denominator-mass theorem for **every positive $J$**, including when two of the abscissas of $E[2]$ are nonreal. Retain any actual $p^a$, $p>37$, and $w\in F^{\times p^s}$, $s>0$. The real condition on $L$ can now be removed; take the unique $p^s$-th root in each conjugate field from the given root in $F$. In particular there is no arbitrary choice among complex roots of unity: $L$ has degree at most six and contains no nontrivial $p$-th root of unity. The original $J$ is rational. For an irreducible cubic, all abscissas are real when $J>1728$ and exactly one is real when $J<1728$. Indeed $\Delta$ and $J-1728=c_6^2/\Delta$ have the same sign, and the discriminant of the two-division cubic is $\Delta$ times a positive rational square. The exceptional $J=0,1728$ are CM.

At a non-pole $p$ the three conjugates of $\beta=w^{1/p}$ are integral. Taking the $p$-th power of the trace in residue characteristic $p$ gives $\tau^p=\sum w_i=3$ in the residue field. Since the trace is rational, $\tau\equiv3\bmod p$, in particular $\tau\ne0$. The two exact valuations (5), the dyadic argument, the set $S_p$, and all the sign conditions (2) required only the original labels and their local Galois action, not total reality. With $D_0=D/D_{1,p}$, write

$$
              \tau=U\,\frac{D_0^{1/p}}{D_{1,p}^{1/(2p)}} ,
                   \qquad U\in\mathbf Z\setminus\{0\}.                \tag{6}

$$
All displayed powers of the two coprime integers are integers by (5). At every true pole $q\equiv\pm1\bmod p$ by the original Tate representation, including poles outside $S_p$. Thus (6) modulo $p$ gives $U\equiv\pm3\bmod p$, in particular $|U|\ge3$. Over a totally real $L$, (4) now strengthens (1) to

$$
                      D_{1,p}^{\,3/2}>3^p JD/2048.                     \tag{7}

$$

For $J<1728$, the mark corresponding to the real abscissa is positive: its numerator is minus the square of the difference of the two conjugate nonreal abscissas, and its denominator is positive. Denote this positive real mark by $w_{\mathrm r}$. The other two marks are complex conjugates, and $J=256(w_{\mathrm r}-1)^3/w_{\mathrm r}$. Write the conjugates of $\beta$ as $e^{2t}, e^{-t+i\varphi}, e^{-t-i\varphi}$ using their product one. Thus $w_{\mathrm r}=e^{2pt}$.

If $0<J<1728$ then $t>0$. The fixed trace of $\beta^p$ gives

$$
       2|\sin(p\varphi/2)|
        =(e^{pt}-1)\sqrt{e^{pt}+2}
        >p(e^t-1)\sqrt{e^t+2}.

$$
The equality follows from $2\cos(p\varphi)=3e^{pt}-e^{3pt}$ and the factorization $2-3z+z^3=(z-1)^2(z+2)$. The strict inequality uses $(e^{pt}-1)>p(e^t-1)$. Applying $|\sin(pu)|\le p|\sin u|$ and squaring gives $2\cos\varphi<3e^t-e^{3t}$. Consequently

$$
                     -1<e^{2t}-2e^{-t}\le\tau<3 .

$$
Comparison with $|U|\ge3$ in (6) gives $D_0<\sqrt{D_{1,p}}$. In particular the following hold for all $J>0$, without a sign condition on the two-division discriminant:

$$
   D>1,\qquad D_{1,p}>D^{2/3},\qquad
   \log D_{1,p}>\tfrac23(H-\log2048).

$$
For $0<J<1728$ the last inequality follows from $H<\log D+\log2048$, and for $J>1728$ it follows from (7). The three-set intersection, the common full $p^a$ sign, and (3) therefore all hold throughout $J>0$. If $D=1$ the strict inequality for $D_{1,p}$ is itself a contradiction. The integer case $0<J<1728$ ranges over a fixed finite set of $j$'s; the mass statement also applies to varying rational nonintegral $J$ in that interval.

If $J<0$ then $0<w_{\mathrm r}<1$, $t<0$, and the triangle inequality gives
$|\tau|<3e^{-t}=3w_{\mathrm r}^{-1/(2p)}$. Now (6) gives the exact real-place alternative

$$
           D_{1,p}^3 > w_{\mathrm r}D^2,\qquad
           w_{\mathrm r}^{-1}\le\max(2,|J|/32).                        \tag{8}

$$
For the second inequality split at $w_{\mathrm r}=1/2$ and use
$|J|=256(1-w_{\mathrm r})^3/w_{\mathrm r}$. Thus the archimedean term is explicit and its error does not grow with $p$. If $S_p$ is empty, (8) forces $D^2<\max(2,|J|/32)$; in particular a nonintegral $J<0$ with $|J|\le32D^2$ has an actual pole aligned at $p^a$ whenever the stated power exists. More generally, for $D>1$ the weighted common-sign argument over all selected $p$ gives a single pole with common-sign subproduct $>N_+^{2/3+\log w_{\mathrm r}/(3\log D)}$ whenever the exponent is positive. This treats the real place explicitly when it can account for the missing finite weight.

The integral totally real case and its exact unit content are proved separately in [the real trace rigidity theorem](R2119-real-trace-rigidity-for-integral-original-two-division-marks.md). They are not recounted as new denominator coverage here. The present mass and intersection assertions use the valuations of the same rational trace at all actual poles; no bound for varying cubic regulators, ordinary class groups or original height is inferred.
