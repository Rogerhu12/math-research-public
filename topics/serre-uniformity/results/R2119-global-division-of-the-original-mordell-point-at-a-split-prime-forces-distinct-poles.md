# Global division of the original Mordell point at a prime split in the Eisenstein field forces distinct poles

The assertions concern actual nonsplit-normalizer coefficient primes that split in the auxiliary endomorphism field $\mathbf Q(\zeta_3)$. They impose no own-prime contact or fixed square, cube or rotation field. They do not force an arbitrary original mark to be divisible in its rational Mordell–Weil group.

Let $E/\mathbf Q$ be an original non-CM curve with $J=j(E)$. On $C:y^2=x^3-1728\Delta$ use its specified rational nontorsion mark $R=(c_4,c_6)$. Let $p>37$ be an actual nonsplit-normalizer coefficient prime, **split in $M=\mathbf Q(\zeta_3)$**, so $p\equiv1\bmod3$. Its attained prime-power layer will be denoted by $p^a,\ a\ge1$. Fix $t\ge1$ for which

$$
                       R=[p^t]G,\qquad G\in C(\mathbf Q).

$$
It suffices that the free class be divisible by $p^t$, since the rational torsion has order dividing six. The actual rotation field of $E[p]$ is denoted by $K$, and need not be specified in advance. Let $D=\operatorname{den}J$, $H=h(J)$, write $h_G=\widehat h_C(G)$, and if desired let $N$ be a product of attained powers at distinct coefficient primes on this same $E$, including $p^a$.

There is an absolute effective $p_0$ for the following conclusions for $p>p_0$.

* For each $0\le j<i\le t$ there is a distinct true rational pole $q_{ij}\mid D$, split in $M$, where $C$ has good reduction after its rational sixth-power scaling. Fix $\pi\in\mathbf Z[\zeta_3]$ of norm $p$. At the suitable one of the places over $q_{ij}$, the reduction of **the same rational $G$** has exact geometric CM annihilator $(\pi^i\bar\pi^j)$, and hence exact integer order $p^i$. The set of places can be chosen pairwise distinct even as **rational** primes. In particular at least $t(t+1)/2$ split-$M$ prime divisors of $D$ are necessary. For $j\ge1$, $C[p^j]$ is rational in the good special fibre over $\mathbf F_{q_{ij}}$, so $q_{ij}\equiv1\bmod p^j$, $q_{ij}\ge(p^j-1)^2$, and the actual Cartan/Tate comparison forces $q_{ij}\equiv1\bmod p^a$ and splitting in $K$.
* Already at $(i,j)=(1,0)$, with an absolute effective constant $C_1$,

$$
   12h_G\ \ge\ \frac{N}{p}\log(2p^a-1)-\frac{C_1}{p}.
   \tag{1}

$$
Here $N=p^a$ is always allowed. In addition, $q_{10}^2\equiv1\bmod N$, so the logarithm in (1) may be replaced by $\log\max(2p^a-1,\sqrt{N+1})$. In particular global $p$-division forces a true pole split in $M$, even at an original coefficient prime with $p\nmid J(J-1728)$.
* Uniformly for all $t\ge1$, as $p\longrightarrow\infty$,

$$
 H\ge(\tfrac12-o(1))p^{2t}\log p,\qquad
 \log D\ge(\tfrac12-o(1))p^{2t}\log p .
 \tag{2}

$$
The finite and full height assertions apply for every square and cube class. Thus a missing nontrivial rotation character at this $p$ on the original marked-neighbor orbit forces the original $R$ to be $p$-primitive for all sufficiently large $p$. Equivalently, if $p\mid R$ in the preceding Mordell sense then, for each of the two CM coefficient embeddings, all nontrivial characters of the actual order-$(p+1)$ rotation occur. Likewise any applicable genuine one-quarter height bound precludes global $p$-division, including at own good-prime units. The theorem gives no reason that an arbitrary actual mark must be globally $p$-divisible.

## 1. Archimedean and finite accounting over all twists

Write $C$ in its rational sixth-power-free short form $B_c:y^2=x^3+c$, $c\in\mathbf Z\setminus\{0\}$. Transport $G,R$ to that equation by the rational isomorphism. Write $\alpha^6=c$, $L=M(\alpha)$, and use $(x,y)\mapsto(x/\alpha^2,y/\alpha^3)$ to write $P,Z$ for the images of $G,R$ on the **fixed** $B_1:y^2=x^3+1$. Then

$$
            Z=[p^t]P,\quad (12x(Z))^3=-J,\quad
            \widehat h(P)=h_G.
 \tag{3}

$$
The point $P$ itself has degree at most six over $\mathbf Q$. Every complex conjugate of $P$ is obtained from it by a sixth-root automorphism of $B_1$, since the source point $G$ is rational. We use the absolute effective estimates

$$
  |h(x(V))-2\widehat h(V)|\le C_0,\qquad h_G\ge c_0>0 .
 \tag{4}

$$
The first is the height comparison for a single fixed Weierstrass equation, for every algebraic $V\ne O$. The second follows from fixed degree at most six and nontorsion; its effective bounded-degree finite enumeration is proved in [the prime-to-six divisibility theorem, §1](R2119-the-prime-to-six-divisibility-of-the-original-mark-and-the-denominator-of-j.md).

Put $W_{ij}=[\pi^i\bar\pi^j]P$, including indices below $t$ in either order when needed. All comparisons of depth are made using (3) on $B_1$, so they do not charge primes from the changing twist discriminant. On $\mathbf C/\Lambda=B_1(\mathbf C)$ use the flat distance to the identity and a uniformization with the usual real structure. Multiplication by an Eisenstein integer is Lipschitz with constant its complex modulus; complex conjugation and the six units are isometries. Fix $i>j$, put $b=i-j$, $T=[p^j]P$, and $W=[\pi^b]T$. The conjugate of $T$ under the fixed complex conjugation is a sixth-root multiple of $T$, whence $W$ and $[\bar\pi^b]T$ have exactly the same distance to the identity, at this embedding. The same argument works at each embedding, including one interchanging the labels $\pi,\bar\pi$.

There exist $A,B\in\mathbf Z[\zeta_3]$ with $A\pi^b+B\bar\pi^b=1$ and $|A|+|B|\le C p^{b/2}$, with an absolute $C$. Invert $\pi^b$ modulo $\bar\pi^b$; select a representative of the inverse in a translated fundamental parallelogram for the lattice $\bar\pi^b\mathbf Z[\zeta_3]$ centered at zero, so $|A|\le C p^{b/2}$. The equation determining $B$ gives the same bound. The triangle inequality now yields

$$
 \operatorname{dist}(T,O)\le C p^{b/2}\operatorname{dist}(W,O).

$$
On the fixed torus $1+|x(V)|$ is comparable to $1+\operatorname{dist}(V,O)^{-2}$, by compactness and the double pole at zero. Thus, summing the archimedean weights,

$$
 h_\infty(x(W_{ij}))\le h_\infty(x([p^j]P))+(i-j)\log p+C
                \le 2p^{2j}h_G+(i-j)\log p+C .
 \tag{5}

$$
This bound holds independently of $c,P,t$; it uses both conjugate CM operators on the same complex torus.

For a finite place normalize $v(q)=1$. Negative $x$-valuation on the integral $B_1$ equation is exactly positive formal-parameter depth $-v(x)/2$. All Eisenstein endomorphisms preserve this formal group: use integral addition and the automorphism $(x,y)\mapsto(\zeta_3x,y)$. An endomorphism whose differential is a local unit preserves exact positive depth. In particular this applies to $\pi,\bar\pi$ and their products at $q\ne p$, even on the indicated model at 2 or 3. Whenever $W_{ij}$ is formal, so is its multiple $Z=[p^t/(\pi^i\bar\pi^j)]W_{ij}$. No coefficient prime of an actual nonsplit layer is a pole of $J$; 2 and 3 cannot be poles either, by the original Tate congruences for $p>37$. Consequently $W_{ij}$ has no $p$-adic pole, and by (3) the total finite contribution at 2 and 3 is at most $\log12$. At every remaining pole of $W_{ij}$, $q\mid D$ and the exact equality is

$$
                    -v(x(W_{ij}))=-v(x(Z))=v_q(D)/3 .
 \tag{6}

$$
Each such $q$ satisfies $N\mid v_q(D)$, $q^2\equiv1\bmod N$, and $q\equiv\pm1\bmod p^a$. In the latter two residue classes the actual rotation character at $q$ is respectively $+1$ and $-1$: on a Tate curve the semisimplification has eigenvalue ratio $q$ and reduction at an attained nonsplit layer permits only a scalar rotation or a reflection, up to central twist. For $q\equiv1\bmod p^a$ this is projectively trivial, hence in the rotation subgroup. The extension at a true pole is projectively unramified by the same Tate divisibility.

## 2. The new poles and their exact labels

Call a finite place outside $6p$ a new place for $(i,j)$ when $W_{ij}$ is formal there, $W_{i-1,j}$ is not formal, and $W_{i,j-1}$ is not formal if $j>0$. Suppose no such place exists. Every finite pole of $W_{ij}$ outside $6p$ then occurs for at least one listed predecessor, to exactly the same depth by the unit differential. Use absolute place weights to sum this assertion. The contribution at the two small primes is at most $\log12$. By (4),

$$
 h_f(x(W_{ij}))\ \le\ (1+\mathbf1_{j>0})2p^{i+j-1}h_G+C.

$$
On the other hand $h(x(W_{ij}))\ge 2p^{i+j}h_G-C_0$. Together with (5) and $2j\le i+j-1$, this implies

$$
                2p^{i+j-1}(p-3)h_G\le(i-j)\log p+C .

$$
For all sufficiently large $p$, uniformly for every $i>j\ge0$, this contradicts $h_G\ge c_0$; for example $p^{i+j-1}\ge i-j$. This proves existence of a new place and also shows why a pole already present at $P=W_{00}$ cannot be the one used at $(1,0)$.

At a new place the reduction on the good curve $B_1/\overline{\mathbf F}_q$ is killed by $\pi^i\bar\pi^j$, but not by dividing this element by either of its prime factors. Its annihilator ideal is therefore exactly $(\pi^i\bar\pi^j)$. Since $i>j$, its integer order is $p^i$ and is nontrivial. If $q\mid c$, then $0<v_q(c)<6$. After adjoining unramified scalars the sixth root $\alpha$ gives a totally ramified extension of degree $6/\gcd(6,v_q c)>1$ because $q>3$. Inertia sends $P$, which comes from $G\in B_c(\mathbf Q)$, to a nontrivial sixth-root multiple. It fixes the reduction of $P$; hence that reduction is killed by a nonzero $\epsilon-1$, $\epsilon\in\mu_6\setminus\{1\}$, of norm at most four. This contradicts its exact $p$-power order. Thus $q\nmid6c$, and the isomorphism after good reduction identifies the label just computed with the geometric CM annihilator of $\bar G$ on the rational good fibre of $B_c$.

At a prime of $L$ above a fixed place of $M$ all conjugates of $P$ over $M$ differ by units of the CM ring; the annihilator does not change. A Galois element fixing the rational place and interchanging the two embeddings of $M$ would conjugate its ideal to $(\bar\pi^i\pi^j)$, a different ideal. More explicitly one may take Frobenius acting on the rational good special fibre at an inert $q$: it fixes $\bar G$ and conjugates its CM ring, forcing a conjugation-stable annihilator. This rules out inert $q$, and $q>3$ excludes ramification. In the split case the only two possible ideals at this rational prime are the conjugate pair. Their unordered exponent labels distinguish all the chosen pairs $i>j$. Hence the rational primes are distinct.

For $j\ge1$ the CM orbit $\mathcal O\bar G$ has module type $\mathbf Z/p^i\oplus\mathbf Z/p^j$; its $p^j$-torsion already has order $p^{2j}$. All these CM endomorphisms on $B_c$ are defined over $\mathbf F_q$, since $q$ splits in $M$. Thus all of $B_c[p^j]$ is rational over $\mathbf F_q$. The Weil pairing and Hasse's bound give the two asserted constraints. Since $q\equiv1\bmod p$, its Tate congruence at $p^a$ must be the plus sign.

For $q=q_{10}$, the total local degree weight of all extensions to $L$ of the chosen split place of $M$ is $1/2$. The valuation in (6) holds throughout those extensions, by the preceding invariance over $M$, or directly from $x(W_{10})=x([\pi]G)/\alpha^2$ with $x([\pi]G)\in M$. Therefore $2p h_G+C_0\ge h_f(x(W_{10}))\ge v_q(D)\log q/6$. Use $N\mid v_qD$ and $q\ge 2p^a-1$ (both $q,p$ odd) to obtain (1).

## 3. The finite denominator and actual missing characters

Put $n=p^t$. The absolute height in (3) gives $H=6n^2h_G+O(1)$, with an absolute error from the fixed scale 12 and (4). Equation (1) with $N=p$ proves the first bound in (2). To obtain the second, write $L_0=\tfrac13\log D+\log12$. If $\log D\ge n^2\log p$, the stated result already holds. Otherwise the finite denominator theorem cited under (4), its inequality (4) for a chosen divisor $n$ of the free content, gives

$$
    h_G\ll 1+L_0+\log n\ll n^2\log(2p).

$$
Its subsequent proof of inequality (9) applies unchanged to this divisor: use the single point $P$ on the fixed curve over a field of degree at most six; $\log(2+h_G)\ll\log(2n)$ still holds. The two-period elliptic logarithm bound and the one archimedean absolute value of $Z$ give

$$
       2n^2h_G\le L_0+C+C(\log(2n))^8\max(1,h_G).

$$
All constants are effective and absolute. Since $h_G\ge c_0$ and $n\ge p$, this yields $\log D\ge(6-o(1))n^2 h_G-O(1)$ uniformly in $t$. Substitution of (1) with just the $p$-level proves (2).

Finally invoke [the sparse norm for a missing orbit](R2119-a-sparse-cyclotomic-norm-for-missing-cm-rotation-characters-at-all-places.md), (1)–(2). Here $3\nmid p+1$; the characters of any prescribed order $m>1$ dividing $p+1$ form one orbit over $M$. Absence in a specified CM coefficient type gives the finite upper bound

$$
 \log D\le \frac{p(p-1)}4\log\!\left(\frac{p(s-1)}{p-1}\right),
 \qquad s=\frac{p+1}{m}2^{\omega(m)}\le p+1 .

$$
Thus $\log D\le(\tfrac14+o(1))p^2\log p$, contradicting (2) for $t\ge1$. The earlier rank-zero or rank-one estimates that give a genuine one-quarter full height bound likewise contradict the first inequality of (2) for the applicable original inputs. Where the [original prime-saturation theorem](R2119-original-prime-saturation-and-joint-kummer-images.md) applies, the primitivity conclusion can be substituted directly in its Kummer-image statement; it does not establish an ordinary class quotient without that theorem's local conditions.

The previously proved prime-to-six denominator bound had an absolute multiple of $n^2$ without this additional logarithm. The original local contact argument also supplies logarithmic division costs when the own prime is a nontriple cubic or half-integral Gaussian contact. The new split-prime estimate and the distinct off-diagonal poles above assume no such own contact. Integral $J$ already satisfied effective primitivity by R2060 and its successors. The new pole restrictions apply to arbitrary nonintegral denominators and arbitrary rotation and two-division fields. The CM-ideal-indexed primitive-divisor theorem of Streng concerns a fixed curve and point; here (3)–(6) give an absolute threshold as both vary, track the actual denominator, and identify every witness with an attained original Tate pole. The possible case that the original mark is already primitive remains.
