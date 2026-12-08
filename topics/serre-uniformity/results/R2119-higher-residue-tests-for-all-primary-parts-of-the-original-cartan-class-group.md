# Higher residue tests for all primary parts of the class group of an original Cartan field

This continues [the order-eight class test](R2119-independent-quartic-residue-tests-from-the-order-eight-classes-of-an-original-cartan-field.md). It treats all class exponents simultaneously and gives imaginary quadratic fields of odd fundamental discriminant where a **single** ideal class yields arbitrarily many surviving binary conditions after the abelian conditions on the proposed prime have been fixed.

Let $K$ be imaginary quadratic of **odd fundamental discriminant** $d<0$. Choose ordinary ideal classes $c_i$ of orders $2^{l_i}$, $l_i\ge3$, such that $c_i^{2^{l_i-1}}$ are linearly independent in $\mathrm{Cl}(K)[2]$. This permits the generators of all cyclic factors of the 2-class group of order at least eight. Fix $e\ge4$, and put

$$
                t_i=\min(l_i-1,e-2),\qquad m_i=2^{t_i}.

$$
We give finite-field tests which, for $p>37,\ p\equiv-1\bmod 2^e$, are necessary for **any** non-CM $E/\mathbf Q$ to have an actual nonsplit Cartan normalizer at $p$ with quotient field $K$. The tests do not require $j(E)$ integral, any bound on its denominator, or a comparison curve. Assume for the density assertion that every ramified rational prime of $K$ is square modulo $p$ and that $p$ is inert in $K$.

In any compatible fixed finite rational abelian Frobenius class, the relative fraction of primes passing the tests on any specified subcollection $I$ is exactly

$$
                    \prod_{i\in I}2^{1-t_i}.                          \tag{1}

$$
In particular the events that individual classes pass are independent. Equality here describes the chosen residue tests at the prescribed cutoff $e$, including for primes with $v_2(p+1)>e$. A prime passing can still be excluded by other tests or deeper levels. The base field of the density assertion is fixed before taking the limit. There is no implied uniform prime-counting estimate in the input fields.

## 1. The necessary residue test

For $s=(p+1)_2$ put $T=\mathbf F_{p^2}^\times/\mathbf F_p^\times$. The original linear principal-ideal theorem gives the following condition on $\mathfrak a^m=(\alpha)$ with $\mathfrak a$ prime to $p$:

$$
        [\alpha]_{T_{(2)}}\in(T_{(2)})^{\gcd(m,s/2)}.                \tag{2}

$$
For clarity, if $\lambda,\bar\lambda$ are the original two eigencharacters on $G_K$, the character $\chi=(\lambda/\bar\lambda)_{(2)}$ on the units at $p$ factors through $T$ by local reciprocity and conjugation on $K_p$. Inertia has full 2-Sylow in the original cyclic Cartan since its norm is the surjective cyclotomic determinant. Thus $\chi$ gives an isomorphism from $T_{(2)}$ to the norm-one $C_s$. At every place away from $p$, potentially multiplicative inertia is scalar mod $p$, since the normalizer has order prime to $p$. Potentially good inertia in the Cartan has determinant one and each element has 2-part of order at most four, as also holds for individual automorphisms in characteristics 2 and 3. Thus $\chi^2$ is unramified there. Principal-idèle reciprocity gives (2) by taking the $m$-th power in $C_{s/2}$. At $p\equiv3\bmod4$ this is the pre-existing linear character information: $\chi^2=\lambda_{(2)}^4$, hence $(\lambda^{12})_{(2)}=(\chi^2)^3$. See [R2118, (2) and (4)](R2118-full-depth-inertia-and-principal-ideals.md).

Represent $c_i$ by integral ideals $\mathfrak a_i$. As in the order-eight argument, an order-two ideal class has a conjugation-stable representative up to multiplication by a principal ideal: if $\bar{\mathfrak a}/\mathfrak a=(u)$, then $N u=1$ and rescaling by a solution of $v/\bar v=u$ gives a stable ideal. Removing rational ideal factors leaves a product $\mathfrak d_i$ of distinct ramified primes. Choose $\beta_i\in K^\times$ and these representatives so that, with $D_i=N\mathfrak d_i$,

$$
 \mathfrak a_i^{2^{l_i-1}}=(\beta_i)\mathfrak d_i,\qquad
 \mathfrak a_i^{2^{l_i}}=(D_i\beta_i^2),\qquad
 n_i:=N\beta_i=(N\mathfrak a_i)^{2^{l_i-1}}/D_i.                   \tag{3}

$$
For an individual test take representatives prime to $p$; a single fixed set omits only finitely many primes from (1). From (2), $[D_i\beta_i^2]=[\beta_i]^2$ lies in the $2^{\min(l_i,e-1)}$-th powers of $T_{(2)}$. Therefore $[\beta_i]$ must be an $m_i$-th power in $T$. Every element of $\mathbf F_p^\times$ is an $m_i$-th power in $\mathbf F_{p^2}^\times$, since $m_i\mid p+1$. The test is consequently

$$
           \beta_i^{(p^2-1)/m_i}=1\quad\text{in }\mathbf F_{p^2}.     \tag{4}

$$
The hypothesis $(D_i/p)=1$ means $\beta_i$ is already a square by (3) and the norm map. Thus after the abelian conditions the possible nontrivial part of (4) has order at most $m_i/2$. The next section proves that this whole cost is attained independently across the chosen classes.

## 2. The simultaneous Kummer computation

Let $B/\mathbf Q$ be any finite abelian extension containing $K,\mu_{2^e}$ and the positive square roots of all rational primes ramified in $K$. Fix $b\in\mathrm{Gal}(B/\mathbf Q)$ acting by inversion on $\mu_{2^e}$, trivially on those positive square roots, and nontrivially on $K$. On the minimal field such an element is complex conjugation. Extra abelian restrictions, including a more specific progression at 2, are permitted if they extend this action. Set

$$
          \theta_i=n_i^{1/m_i}>0,\quad \gamma_i^{m_i}=\beta_i,\quad
          B'=B(\theta_1,\ldots,\theta_r),\quad
          L=B'(\gamma_1,\ldots,\gamma_r).

$$
The fields $L,B'$ are normal over $\mathbf Q$: conjugates of each $\theta_i$ are $\mu_{m_i}\theta_i$, and conjugates of $\gamma_i$ are in $\mu_{m_i}\gamma_i$ or $\mu_{m_i}\theta_i/\gamma_i$. We require no abelianness of $B'$.

The rational squareclasses of $-1,2,d,D_1,\ldots,D_r$ are independent. Indeed a product of the $D_i$ equal to $1$ or $|d|$ modulo squares would give a product of the corresponding $\mathfrak d_i$ equal to a rational principal ideal or to $(\sqrt d)$ times such an ideal, contrary to the independence of $c_i^{2^{l_i-1}}$. Signs exclude the other possibilities without a factor of 2. The discriminant and all $D_i$ are odd, which gives the assertion with the additional class 2. The hypotheses imply $r>0$ in the assertion of interest, so $d\ne-1$. The maximal elementary two-subextension of $\mathbf Q(\mu_{2^e})/\mathbf Q$ is generated by $i=\sqrt{-1}$ and $\sqrt2$. Hence on $K(i,\sqrt{D_1},\ldots,\sqrt{D_r})$ we may choose one auxiliary $\sigma$ conjugating $K$ only and automorphisms $\tau_j$ changing the sign of $\sqrt{D_j}$ only, **all fixing the entire** $\mathbf Q(\mu_{2^e})$. Extend them arbitrarily to the algebraic closure. They need not fix the added abelian field $B$.

Put $z_i=\gamma_i^{m_i/2}=\sqrt{\beta_i}$ with the selected choice and $u_i=\theta_i^{m_i/2}=\sqrt{n_i}>0$. The elements $\sigma,\tau_j$ send $\theta_i$ to root-of-unity multiples of itself. Since both fix these roots of unity they commute on all $\theta_i$, and they commute on $B$ by its abelianness. Their commutator thus fixes $B'$. On $z_i$ the two compositions differ by the sign $(-1)^{[i=j]}$, because

$$
 \sigma(z_i)=\pm u_i/z_i,\quad \tau_j(z_i)=\pm z_i,\qquad
 \sigma(u_i)=u_i,\quad \tau_j(u_i)=(-1)^{[i=j]}u_i .

$$
As the commutator fixes $u_i$ this computes its sign on $z_i$. The phase subgroup $\mathrm{Gal}(L/B')\subset\prod_i\mu_{m_i}$ therefore surjects onto the product reduced modulo squares. A subgroup of a finite abelian 2-group whose image modulo doubles is full is the entire group (otherwise the nonzero quotient would itself be equal to its doubles). We have proved

$$
                       \mathrm{Gal}(L/B')=\prod_i\mu_{m_i}.            \tag{5}

$$

Now let $g$ lie over the prescribed $b$. It acts as inversion on the roots of unity used in (5), as conjugation on $K$, and fixes all $u_i$. Therefore

$$
       g(\theta_i)=v_i\theta_i,\quad v_i\in\mu_{m_i/2},\qquad
       g(\gamma_i)=a_i\theta_i/\gamma_i,\quad a_i\in\mu_{m_i},
       \qquad \frac{g^2(\gamma_i)}{\gamma_i}=v_i a_i^{-2}.            \tag{6}

$$
Also $g^2(\theta_i)=\theta_i$. Replacing $g$ by $hg$ for $h\in\mathrm{Gal}(L/B')$, $h(\gamma_i)=w_i\gamma_i$, leaves $v_i$ fixed and changes $a_i$ to $a_i w_i^{-1}$. Thus the entries of the last vector in (6) vary by independent squares $w_i^2$ in the *full* product (5). For each fixed lift of $b$ to $B'$, that vector is uniformly distributed in $\prod_i\mu_{m_i/2}$. All lifts of $b$ to $B'$ are allowed; the argument works for every such lift. In particular it does not require $b^2=1$ on arbitrary extra abelian data.

For a Frobenius element over $b$ and an unramified prime outside the denominators, the vector (6) reduces to $(\beta_i^{(p^2-1)/m_i})_i$. The condition that the $i$-th entry is one is preserved by conjugation: another choice of conjugate root uses a root-of-unity multiple of $\gamma_i$ or of $\theta_i/\gamma_i$, and $g^2$ fixes both the roots of unity and $\theta_i$. For $m_i>4$, an individually named nontrivial root of unity need not define a conjugacy-invariant rational-prime condition. Only the tests of equality to one are used in (1). Chebotarev applied to their simultaneous conjugacy-stable event proves (1), with absolute density $[B:\mathbf Q]^{-1}\prod_{i\in I}2^{1-t_i}$. The empty set gives the normalizing Frobenius density.

## 3. Odd fundamental discriminants with one test of arbitrarily large cost

For every fixed integer $t\ge2$ there are infinitely many odd fundamental discriminants with one ordinary class of exact order $2^{t+1}$ and explicit data (3). Write $M=2^t$. Let $q$ be a sufficiently large odd rational prime and $X=q^M$. Choose an odd integer $x$ with $0<x<X,\ q\nmid x$ and both $D_+=2X+x,\ D_-=2X-x$ squarefree. Here is an elementary count, uniform once $X$ is large. There are at least $X/2-O(1)$ odd candidates. At most $X/(2q)+1$ are odd multiples of $q$. For each odd prime $\ell\le\sqrt{3X}$, $\ell\ne q$, the two possible conditions $\ell^2\mid 2X\pm x$ each exclude at most $X/(2\ell^2)+1$ odd candidates. Hence the remaining count is at least

$$
    X\left(\tfrac12-\tfrac1{2q}
       -\sum_{\substack{n\ge3\\n\ {\rm odd}}}n^{-2}\right)
            -O(\sqrt X).

$$
The sum is $\pi^2/8-1<1/4$, giving a positive lower bound as asserted. The integer $q$ does not divide either $D_+$ or $D_-$. Since their greatest common divisor divides $4X$ and they are odd, they are coprime. Thus

$$
       d=-D_+D_-=x^2-4X^2\equiv1\bmod4

$$
is a negative fundamental discriminant, with $3X^2<|d|<4X^2$. Set $K=\mathbf Q(\sqrt d)$, $\alpha=(x+\sqrt d)/2$. Then $N\alpha=X^2=q^{2M}$. The prime $q$ splits because $d\equiv x^2\not\equiv0\bmod q$. The trace $x$ is prime to $q$, so exactly one ideal $\mathfrak a$ above $q$ divides $\alpha$, and $\mathfrak a^{2M}=(\alpha)$. Its $M$-th power cannot be principal. A generator would have norm $X$, so in the representation $(a+b\sqrt d)/2$ it would satisfy $a^2+|d|b^2=4X$. This forces $b=0$, and a rational generator would have equal valuations at both primes above $q$. Thus $[\mathfrak a]$ has order exactly $2M$. Along an unbounded sequence of $q$ the discriminants are unbounded, hence infinitely many distinct fields occur for the fixed $t$.

Here one may avoid any class-group computation. With $D=D_+$ take

$$
          \beta=(D+\sqrt d)/(2D),\qquad
          D\beta^2=\alpha,\qquad N\beta=X/D.

$$
Every prime dividing $D$ is ramified and $D$ is squarefree. If $\mathfrak d$ is the product of the corresponding ramified prime ideals, then squaring gives $\mathfrak a^M=(\beta)\mathfrak d$ by uniqueness of ideal factorization. Take $e=t+2$. For any fixed compatible abelian data on a prime $p\equiv-1\bmod2^{t+2}$ with $p$ inert and every ramified rational prime square modulo $p$, a relative fraction exactly $1-2^{1-t}$ of the primes fail this **single** explicit test and therefore cannot have an original non-CM curve with quotient field $K$. The set of primes for the abelian conditions is nonempty by §2. The discriminant, the level $e$, and the abelian data remain fixed within each density statement. This family illustrates an arbitrarily large cost on the indicated prime classes. It gives no absolute upper bound for an isolated exceptional prime, no result at the four class-number-one fields, and no lower bound for the frequency of actual curves on the passing prime classes.

## 4. The odd part of the ordinary class group and the full joint fraction

For this section alone the discriminant of $K$ may be even. For an odd prime $\ell$ let $c_{\ell,j}\in\mathrm{Cl}(K)$ have exact order $\ell^{a_{\ell,j}}$, $a_{\ell,j}\ge1$, with $c_{\ell,j}^{\ell^{a_{\ell,j}-1}}$ linearly independent in $\mathrm{Cl}(K)[\ell]$ for each fixed $\ell$. One may choose all the nontrivial cyclic factors of the $\ell$-part. Fix finitely many such $\ell$, and integers $e_\ell\ge1$; put

$$
       m_{\ell,j}=\ell^{\min(a_{\ell,j},e_\ell)},\qquad
       U=\prod_\ell\ell^{e_\ell+v_\ell(12)} .

$$
Take a finite abelian extension $B/\mathbf Q$ containing $K,\mu_U$, and fix any $b$ acting as conjugation on $K$ and inversion on $\mu_U$. This is feasible on the minimal field by ordinary complex conjugation. The rational primes in its Frobenius class are inert in $K$ and satisfy $p\equiv-1\bmod U$. Write $\mathfrak a_{\ell,j}$ for integral ideal representatives prime to $p$, with $\mathfrak a_{\ell,j}^{\ell^{a_{\ell,j}}}=(\alpha_{\ell,j})$. At an individual prime $p>37$, every original nonsplit Cartan curve with quotient field $K$ must satisfy, for every indicated pair,

$$
                \alpha_{\ell,j}^{(p^2-1)/m_{\ell,j}}=1
                      \quad\text{in }\mathbf F_{p^2}^\times.          \tag{7}

$$
The relative fraction passing (7) on any subset $I$ of the pairs is exactly

$$
                                \prod_{(\ell,j)\in I}m_{\ell,j}^{-1}. \tag{8}

$$
There is no preliminary square test at a ramified prime for the odd part. The additional factor $3$ in $U$ if $\ell=3$ pays for the third roots of unity in the linear principal-ideal formula.

Indeed, [R2118, (4)](R2118-full-depth-inertia-and-principal-ideals.md) gives
$\alpha_{\ell,j}\bmod p\in\mu_{12}(\mathbf F_{p^2})\,
(\mathbf F_{p^2}^\times)^{\ell^{a_{\ell,j}}}$.
Since $v_\ell(p^2-1)\ge e_\ell+v_\ell(12)$, the roots of unity on the right are all $m_{\ell,j}$-th powers. This proves (7). For the distribution first fix $\ell$ and suppress it from subscripts. The $\alpha_j$ are independent in $K^\times/K^{\times\ell}$. If $\prod_j\alpha_j^{t_j}=w^\ell$, equality of fractional ideals, a torsion-free group, gives

$$
             (w)=\prod_j \mathfrak a_j^{t_j\ell^{a_j-1}}.

$$
The assumed independence forces all $t_j=0\bmod\ell$. The same independence holds in $K_0=K(\mu_\ell)$ by taking the norm to $K$, since $[K_0:K]$ is prime to $\ell$. Therefore

$$
             X=K_0(\sqrt[\ell]{\alpha_1},\ldots,
                              \sqrt[\ell]{\alpha_r})
        \quad\text{has}\quad A=\operatorname{Gal}(X/K_0)
                                   \simeq(\mathbf Z/\ell)^r .

$$
This is a Galois extension of $\mathbf Q$. In fact $N\alpha_j=(N\mathfrak a_j)^{\ell^{a_j}}$, so complex conjugation replaces a chosen radical by a root-of-unity multiple of $(N\mathfrak a_j)^{\ell^{a_j-1}}/\sqrt[\ell]{\alpha_j}$.

The conjugation action of $G_{\mathbf Q}$ on $A$ is the **single scalar** $\bar\chi_{\rm cyc,\ell}\varepsilon_K$, with $\varepsilon_K$ the quadratic character of $K$. This follows on each radical by the preceding expression and the cyclotomic action on its phases: an automorphism fixing $K$ preserves the radical up to phase, and one conjugating $K$ takes its inverse up to phase and a rational factor. For $\ell\ge5$ this scalar character is nontrivial, since the cyclotomic character is surjective of order at least four and the second character is quadratic. For $\ell=3$ it can be trivial only when $K=\mathbf Q(\sqrt{-3})$; this field has class number one and supplies no input class. Choose a nontrivial scalar value. Subtracting one gives a unit modulo $\ell$, so commutators with a lift of this scalar generate all of $A$. As $K_0/\mathbf Q$ is abelian, $X\cap\mathbf Q^{\rm ab}=K_0$. It follows that $XB/B$ still has the full group $A$, for **every** abelian overfield $B$ of the specified kind.

Let $\gamma_j^{m_j}=\alpha_j$, and let $L_\ell=B((\gamma_j)_j)$. All the required roots of unity lie in $B$, and $L_\ell/\mathbf Q$ is normal by the same norm computation. Its phase subgroup over $B$ lies in $\prod_j\mu_{m_j}$. It surjects modulo $\ell$-th powers by the preceding result about $XB/B$, so it equals the whole product. For an element $g$ over $b$ write

$$
       g(\gamma_j)=z_j\, (N\mathfrak a_j)^{\ell^{a_j}/m_j}/\gamma_j,
              \qquad z_j\in\mu_{m_j}.

$$
Then $g^2(\gamma_j)/\gamma_j=z_j^{-2}$. Multiplying $g$ by a phase in $\mathrm{Gal}(L_\ell/B)$ makes the $z_j$ range independently over all of $\mu_{m_j}$. Squaring is an automorphism here, since $\ell$ is odd. The shares in (8) follow for this $\ell$ as before: at Frobenius the entry is the residue in (7), and the identity entry is a conjugacy-invariant condition. Choices of ideal representatives and of their generators are harmless in the necessary condition by R2118; for the density we hold a single set fixed and discard the finitely many bad primes.

For distinct odd primes $\ell$, the extensions $L_\ell/B$ are Galois of mutually coprime prime-power degrees, so their joint group over $B$ is their full product. For an odd-discriminant $K$ one may impose §2 and §4 simultaneously, with the corresponding field $B$ containing all the stated data and a compatible $b$. The full field $L/B$ in §2 is an extension of 2-power degree (adjoin the indicated roots of rational numbers and then of the $\beta_i$). It too is linearly disjoint from the product of all $L_\ell/B$. The choices above any one fixed $b$ are thus independent across **all** primary parts, even if $B$ itself contains entangled extra abelian conditions. The relative passing fraction for the designated list is the product of (1) and (8). For example, when $v_\ell(p+1)$ is constrained to be at least $v_\ell(\exp\mathrm{Cl}(K))+v_\ell(12)$ at all odd class primes, the passing fraction for all odd invariant factors is exactly $1/|\mathrm{Cl}(K)|_{\rm odd}$, where the denominator is the greatest odd divisor of the class number. This remains a statement about the explicit class tests; the density of actual elliptic curves is not identified by this calculation.

There is an equivalent way to use (8) without initially selecting the fully inverted congruence class at all odd class primes. Enlarge any prescribed abelian field by the roots of unity of orders $\ell^{A_\ell+v_\ell(12)}$, where $A_\ell=v_\ell(\exp\mathrm{Cl}(K))>0$ for the odd class primes. Fix an element $b$ conjugating $K$ in that compositum, with arbitrary allowable actions on those roots of unity. For primes in this fiber put

$$
 c_\ell=\min\!\left(A_\ell,\ \max(0,v_\ell(p+1)-v_\ell(12))\right).

$$
This truncated integer depends only on $b$, even in the highest congruence class. Discard $c_\ell=0$; for the other primes apply the proof with $e_\ell=c_\ell$. The relative fraction passing all selected odd class tests is exactly

$$
                 \biggl(\prod_{\ell\ {\rm odd}}
                          |\mathrm{Cl}(K)[\ell^{c_\ell}]|\biggr)^{-1}.\tag{9}

$$
Here one chooses a full system of odd invariant factors. An odd $\ell\mid p-1$ supplies no additional obstruction from the residual principal-ideal formula: the norm from $\mathbf F_{p^2}^\times$ to $\mathbf F_p^\times$ is an isomorphism on its $\ell$-part, and $N\alpha_j=(N\mathfrak a_j)^{\ell^{a_j}}$. An odd $\ell\nmid p^2-1$ contributes nothing either. For $\ell\mid p+1$ the cyclic residue group gives the exponent in (9) by taking the subgroup generated by $\ell^{a_j}$-th powers and $\mu_{12}$. Thus (9) also spells out the effect for every rational residue progression after this finite cyclotomic refinement; no lower bound on $v_\ell(p+1)$ is required of the initially proposed progression.

## 5. A sieve on all inert primes, with no favorable progression required

Fix a finite rational abelian extension $B_0/\mathbf Q$ and $\varepsilon>0$. There are infinitely many imaginary quadratic $K$ and for each a single ideal $\mathfrak a$, an odd squarefree integer $m$, and a generator $\alpha$ of $\mathfrak a^m$ such that the following holds. In **every** fixed Frobenius class of $B_0/\mathbf Q$, among all rational primes inert in $K$, this list of necessary tests for $K$ passes on a relative fraction **exactly** $\varphi(m)/m<\varepsilon$:

$$
     \text{for every }\ell\mid m\ \text{such that }p\equiv-1\bmod\ell,
          \qquad \alpha^{(p^2-1)/\ell}=1\bmod p.                     \tag{10}

$$
As before discard finitely many ramified primes and primes dividing the representatives. In contrast with initially requiring $p\equiv-1\bmod m$, (10) uses whatever subset of the tests applies to the individual $p$.

Choose $m$ to be a product of distinct primes $\ell\ge5$ unramified in $B_0$, with $\prod_{\ell\mid m}(1-1/\ell)<\varepsilon$. Such products exist by divergence of the sum of reciprocals of the primes. We construct infinitely many negative odd fundamental discriminants $d$ prime to $m\,\operatorname{disc}(B_0)$ (the phrase prime to a discriminant here refers to its absolute value). Let $D_0$ be the odd radical of that fixed integer. Take a sufficiently large prime $q\nmid 2D_0$, $Y=q^m$ and $T=\sqrt Y$. Among $0<x<T$ take the single progression $x\equiv D_0\bmod 2D_0$, excluding multiples of $q$. For every odd prime $r\nmid qD_0$ the congruence $x^2\equiv4Y\bmod r^2$ has at most two solutions modulo $r^2$, by the nonzero derivative at a root mod $r$. Thus the candidates lost to all square divisors, and to multiples of $q$, number at most

$$
 {T\over 2D_0}\left( 2\!\sum_{n\ge3,\ n\ {\rm odd}}\!n^{-2}+1/q\right)
     +O(\pi(2T)+1).

$$
Indeed $r\le2T$ suffices, and each forbidden class in the progression contributes its mean count plus at most one. The primes dividing $D_0$ cannot divide $x^2-4Y$ since $q\nmid D_0$. The prime 2 does not divide it either. The coefficient $2(\pi^2/8-1)$ is strictly less than one, and $\pi(2T)=o(T)$, with $D_0$ fixed. We may therefore choose $x$ such that $d=x^2-4Y$ is squarefree; then $d\equiv1\bmod4$, $d<-3Y$ and $(d,m\operatorname{disc}(B_0))=1$.

Here $\alpha=(x+\sqrt d)/2$ has norm $q^m$. Exactly one prime ideal $\mathfrak a$ above $q$ divides $\alpha$, since $q\nmid x$ and $d\equiv x^2\bmod q$. For each $\ell\mid m$, $\mathfrak a^{m/\ell}$ is not principal. Its putative generator would have norm $q^{m/\ell}$; the inequality $|d|>4q^{m/\ell}$ forces such a generator to be rational, which gives equal valuations at both primes over $q$. Thus $[\mathfrak a]$ has exact order $m$; the fields vary infinitely since $|d|>3q^m$. For each $\ell\mid m$ the ideal $\mathfrak a^{m/\ell}$ supplies an order-$\ell$ class whose $\ell$-th power is generated by the same $\alpha$.

The extensions $K,B_0,\mathbf Q(\mu_m)$ have joint product Galois group. Their finite ramification sets are pairwise disjoint; for the intersection of one with the compositum of the other two this leaves no finite ramification, so Minkowski gives the assertion. Conditional on any fixed Frobenius in $B_0$ and inertness in $K$, the rational components modulo the distinct $\ell\mid m$ are therefore uniform and independent. For each refined class of their full product, (8) applies to the subset where $p\equiv-1\bmod\ell$, taking $B=B_0K(\mu_m)$. In that subset precisely a fraction $1/\ell$ pass the $\ell$-test, independently. The congruence selecting that test itself has probability $1/(\ell-1)$. Averaging the product over the abelian classes proves the claimed fraction, since

$$
              1-{1\over\ell-1}+{1\over\ell(\ell-1)}
                     =1-{1\over\ell}.

$$
The quantifier fixes $B_0$ *before* choosing $m,K$. After these choices an extra condition $p\equiv1\bmod m$ would remove all of the tests in (10). Neither this calculation nor the known separate discriminant-dependent bound for each fixed nonprincipal field gives an absolute bound on $p$ as the field varies.


## Verification and scope

The complete source is blob 783c9d6a2a21b8622c7c7789680809c9081a4fb5 (24845 characters). Root and the Kummer reviewer independently read all five sections, and the author re-fetched the immutable source. Root also re-read the ordinary-class formula (4) in R2118. The reviews checked the auxiliary commutators over the possibly nonabelian field B′, the full odd primary phase groups over every rational abelian overfield, the squarefree counts with their error terms, the exact orders of the constructed ideal classes, and the averaging over all inert primes in §5. The constructions produce quadratic fields and residue tests; they do not produce exceptional elliptic curves. The previously proved discriminant-dependent bound for each fixed nonprincipal Cartan field remains in force, and no density statement is used as an absolute bound on a varying original prime.
