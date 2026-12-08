# R2117 supplement: the part outside small primes of the original bottom sum

**Status: proved.** The fixed-set bound has an ineffective constant; the fixed-smoothness finiteness and moving-cutoff bounds are effective. The assumptions concern the same original first exceptional prime, endpoints and half point throughout.

Let $p>37$ be an actual first exceptional prime of the negative-square family with $K=k=\mathbf Q(\sqrt{-3})$. Write $u=a^{2p}$, $v=b^{2p}$ for distinct coprime positive integers $a,b$ prime to six. These are the roots obtained by taking out the **first** $p$th power from each square root. Put $L=\max(a,b)$, $S=u^2-v^2$ and
$$
 k=\max(\Omega(a),\Omega(b)),
$$
where prime factors are counted with multiplicity and $\Omega(1)=0$. For a finite set $T$ of primes write $[n]_T=\prod_{\ell\in T}\ell^{v_\ell(|n|)}$ and $[n]_{T'}=|n|/[n]_T$ for $n\ne0$.

If either original point $P_+=(S,2vS)$ or $P_-=(-S,2uS)$ on $C:y^2=x^3-3S^2x+2S^2(u^2+v^2)$ has a rational half, then $k\ge2$. For **every fixed** $T$ and $\varepsilon>0$,
$$
 [a+b]_{T'}\gg_{T,\varepsilon} L^{\,1-3/(2k)-\varepsilon},
 \qquad [a^2+b^2]_{T'}\gg_{T,\varepsilon} L^{\,2-3/(2k)-\varepsilon}.       \tag{1}
$$
The same estimate on the part supported in $T$ holds **once** for the product of all the original contact factors and the whole square root of the tested denominator endpoint. Thus, for any fixed $T$ and $\eta>0$, the family with $[a+b]_{T'}\le L^{1/4-\eta}$ has only finitely many inputs admitting either half. This includes $\chi_{12}(ab)=+1$, unbounded contact conductor, and unbounded valuations of the contacts at $2,3,5$. The estimate in (1) uses an ineffective constant. The subfamily with $a+b$ supported on any fixed $T$ is **effectively** finite.

There is also a uniform effective moving cutoff. For all sufficiently large $L$, put $Y=\log\log L$. Every half requires
$$
             [a+b]_{\{\ell>Y\}}\ \ge\ \exp\big(\tfrac12\sqrt{\log L}\big).   \tag{2}
$$
If $k\ge3$, one can take $Y=c(\log L\log\log L)^{1/3}$ for an absolute effective $c>0$ and obtain $[a+b]_{\{\ell>Y\}}\ge L^{1/6}$. These statements concern the given integer $a+b$ for each curve. No additional prime is prescribed.

## The local orders at all contacts

Write $E:Y^2=X^3+3X$ and $G=(1,2)$. For $\ell\ge5$ let $d_\ell$ be the order of $G$ modulo $\ell$ and $\lambda_\ell$ the positive valuation of the formal parameter of $[d_\ell]G$. For any integer $n\ne0$ with $[n]G=O\bmod\ell^s$, $s\ge1$, the formal logarithm gives
$$
           s\le\lambda_\ell+v_\ell(n/d_\ell)\le\lambda_\ell+v_\ell(n).
                                                                    \tag{3}
$$
These parameters admit the effective uniform estimate $\lambda_\ell\log\ell\ll\ell^2$. Indeed the square root of the denominator of $X(d_\ell G)$ contains $\ell^{\lambda_\ell}$. The fixed height comparison gives $\tfrac12 h(X(d_\ell G))\le d_\ell^2\widehat h(G)+\log(81)/6$, $\widehat h(G)<0.29$, and Hasse gives $d_\ell\le(\sqrt\ell+1)^2$.

For a half of $P_-$ use the single odd integer $N=2m+1$ from the original parametrization, with $N^2<6\log v+27$. For $P_+$ interchange $a,b$ and use the resulting $N$. The four indices $N=\pm1,\pm3$ are excluded by the fixed-function computation. Let $b_*=b$ in the first case and $a$ in the second. At $\ell\mid b_*$, $\ell\ge5$, $[N]G$ has formal depth $p\,v_\ell(b_*)$. At $\ell\ge5$ dividing $u-v$, putting $s=v_\ell(S)$, one of $[N\pm1]G$ has depth at least $s/3$ on the triple branch, or one of $[N\pm3]G$ has depth at least $s$ on the simple branch. At $\ell\ge5$ dividing $u+v$, the square endpoints give $\ell=1\bmod4$. In the two branches $NG$ reduces to one of $\pm[i]G$ to depth $s/3$ or one of $\pm[3i]G$ to depth $s$. Composing with the conjugate Gaussian endomorphism gives $[N^2+1]G$ or $[N^2+9]G$ to the indicated depth. This remains valid when $3\mid s$ on either branch. The proofs use the two identities $AB-L_0^2=-8d^3(2c+3d)$ and $AB+L_0^2=2(c+d)^3(c-3d)$ with $L_0=c^2-3d^2$, in the same half-point parametrization. [Original pole depths and height](R2117-one-fixed-generator-and-simultaneous-order-lifting-at-original-poles.md) · [Both contact factors, including inactive primes](R2117-simultaneous-orders-on-both-original-contact-factors.md) · [The two distinct tested pole primes and four excluded indices](R2117-compulsory-contact-signs-and-the-original-half-index.md)

The supports of $b_*,u+v,u-v$ are disjoint away from two. For
$$
       F(X)=X(X^2-1)(X^2-9)(X^2+1)(X^2+9)
$$
formula (3) therefore gives
$$
 v_\ell(b_*^pS)\le3\lambda_\ell+3v_\ell(F(N)) \qquad(\ell\ge5).           \tag{4}
$$
At $\ell=2,3$ the root $b_*$ is a unit. The original identities give $v_2(S)=3v_2(N^\sharp-1)+v_2(N^\sharp+3)$ with $N^\sharp=\pm N$ congruent to $1\bmod4$. Hence $v_2(S)\le 3v_2(F(N))$. At three the exact valuation is $3v_3(N\mp1)$ on the two unit branches or $|v_3(N+3)-v_3(N-3)|$ when $3\mid N$, so again $v_3(S)\le3v_3(F(N))$. Consequently
$$
 [b_*^p S]_T\ \le\ \exp\!\left(3\sum_{\ell\in T,\ \ell\ge5}
                  \lambda_\ell\log\ell\right)[F(N)]_T^3.                 \tag{5}
$$
This accounts for the case in which all the local signs at small primes are compatible. [Exact formulas at two and three](R2117-compulsory-contact-signs-and-the-original-half-index.md)

The degree-nine polynomial $F$ has distinct complex zeros. Bugeaud–Evertse–Győry, Theorem 2.1(i), gives $[F(N)]_T\ll_{T,\eta}|F(N)|^{1/9+\eta}$ for every $\eta>0$. Taking $\eta$ sufficiently small in terms of $\varepsilon$, (5) gives
$$
      [b_*^p S]_T\ll_{T,\varepsilon}(1+|N|)^{3+\varepsilon}.              \tag{6}
$$
Both $a+b$ and $a^2+b^2$ divide $S=a^{4p}-b^{4p}$. By the quartic factorization of the tested endpoint, a half requires two distinct primes there, so $k\ge2$. The original mod-$p$ Tate condition gives $q\equiv\pm1\bmod p$ for every $q\mid ab$. These odd primes satisfy $q\ge2p-1$, whence $(2p-1)^k\le L$. Finally $|N|^2\le12p\log L+27$. Substitution in (6), using $a+b\ge L$, $a^2+b^2\ge L^2$, proves (1) with constants independent of $p,k$. [Bugeaud, Evertse and Győry, *Acta Arith.* 184 (2018), 151–185, Theorems 2.1 and 2.2](https://doi.org/10.4064/aa170828-7-3)

## Effective estimates for the bottom sum

To make the bound for the positive sum effective, keep the two multiplicities separately. The rational-function identity on the same fixed curve reads
$$
       t(mG)=\frac{f(mG)-1}{f(mG)+1}
             =\frac{1-X(mG+G)}{X(mG)-1},\qquad
       \operatorname{div}(t)=3(O)+(-2G)-3(-G)-(G),
$$
where $f(mG)$ is $b^p/a^p$ or its reciprocal. At each odd $\ell\mid a+b$, the valuation of $f(mG)+1$ is at least $v_\ell(a+b)$ and the numerator $f(mG)-1$ is a unit. For $\ell\ge5$ the four centers have distinct reductions because $G,2G,3G$ have integral coordinates there. The equation has good reduction, and the displayed ratio has the same divisor on the reduced curve. On the disk of $-G$ its pole has order three, and on the disk of $G$ its pole has order one. Their leading coefficients are units by the smooth reduction and the simple zeros of $X-1$ at $\pm G$ (ordinates $\pm2$). In (3) this gives, with $H_+(X)=(X+1)^3(X-1)$,
$$
      v_\ell(a+b)\le3\lambda_\ell+v_\ell(H_+(m))\qquad(\ell\ge5).
$$
If $2\mid a+b$ and $v_2(a+b)>1$, $m$ is odd and the exact two-adic formula gives $v_2(a+b)=2+3v_2(m+1)+v_2(m-1)$. The same upper bound holds when $v_2(a+b)=1$. At three the pole disk $m=-1\bmod3$ gives $3v_3(m+1)$; the overlap of $G$ with $-2G$ on the reduced fibre gives at most $v_3(m-1)$, from $-v_3(t)=v_3(m-1)-v_3(m+2)$ when positive. Thus, effectively,
$$
 [a+b]_T\le4\exp\!\left(3\sum_{\ell\in T,\ \ell\ge5}
             \lambda_\ell\log\ell\right)[H_+(m)]_T.                    \tag{7}
$$
The excluded four indices ensure $H_+(m)\ne0$.

Bugeaud–Evertse–Győry, Theorem 2.2, applies to $H_+$: its two distinct roots are rational. In the notation of that theorem
$$
 [H_+(m)]_T\le C_2 |H_+(m)|^{1-\kappa_T},\qquad
   \kappa_T^{-1}=C_1^{|T|}(\max T)\prod_{\ell\in T}\log\ell
$$
for a nonempty $T$, with effective constants depending only on $H_+$. One may increase $C_1$ to make $0<\kappa_T<1$. The pole and height bounds above imply
$$
         |H_+(m)|\ll(p\log L+1)^2\ll L(\log(2L))^2.
$$
For fixed $T$ this and (7) give $[a+b]_{T'}\gg_T L^{\kappa_T}/(\log(2L))^2$ effectively. In particular all possible $a,b,p$ for the $T$-smooth bottom sum are effectively bounded.

For $T=\{\ell\le Y\}$, take $Y=\log\log L$ and $L$ sufficiently large. The effective Chebyshev bound $\pi(Y)\ll Y/\log Y$ gives $\log\kappa_T^{-1}\ll \log Y+Y(\log\log Y+1)/\log Y=o(Y)$. In particular $\kappa_T\ge(\log L)^{-1/4}$ beyond an effective threshold. The exponential prefactor in (7) has logarithm $O(Y^3)$ since $\lambda_\ell\log\ell\ll\ell^2$. Thus
$$
       \log [a+b]_{T'}\ge\kappa_T\log L-O(Y^3+\log\log L)
                    \ge\tfrac12\sqrt{\log L},
$$
as asserted in (2). For $k\ge3$, the polynomial bound alone gives $\log|H_+(m)|\le(2/3)\log L+O(\log\log L)$. Using also $\sum_{\ell\le Y}\ell^2\ll Y^3/\log Y$, choose the absolute effective $c$ sufficiently small in $Y=c(\log L\log\log L)^{1/3}$; (7) then leaves at least $(1/6)\log L$ outside $T$.

Failure of any of the necessary inequalities for **either** half excludes both, since their right sides allow the switched endpoint and the same $L,k$. For $F_C=\mathbf Q(\sqrt[3]{(u+v)/(u-v)})$ cubic and $v_2(S)\ge8$, the two original unramified classes give $4\mid h(F_C)$; in the matched case with $v_2(S)\ge9$, the corresponding two classes are independent in the rational two-Selmer group of the actual cubic twist. These consequences apply also when the positive-contact support away from $T$ varies without bound. They leave open inputs whose bottom sum and bottom square sum already have the required large parts outside $T$. [The two original descent classes](R2117-compulsory-contact-signs-and-the-original-half-index.md)


## Uniform constants and original consumers

The degree-nine polynomial in the proof has nine distinct complex roots, so Bugeaud–Evertse–Győry Theorem 2.1(i) applies with exponent $1/9+\eta$. Their Theorem 2.2 allows repeated roots; for $H_+(X)=(X+1)^3(X-1)$ the splitting field has degree one, and both its constant $C_2$ and its base constant $C_1$ depend only on this fixed polynomial. Thus the moving-set argument is legitimate: the dependence on the varying set of primes occurs in the explicitly displayed $\kappa_T$, together with the separately estimated formal-depth prefactor. An unspecified fixed-$T$ constant is not used with growing $T$.

To check uniformity in $k$, each prime of either endpoint root is at least $2p-1$, and the root with $k$ prime factors counted with multiplicity is at most $L$. Hence $p\le (L^{1/k}+1)/2\le L^{1/k}$. The estimate $(p\log L+1)^{(3+\eta)/2}\ll_\epsilon L^{3/(2k)+\epsilon}$ follows with constants independent of $k\ge2$ by first fixing $\eta$ in terms of $\epsilon$ and using $1/k\le1/2$. For a fixed smooth set, the effective inequality $L\ll_T L^{1-\kappa_T}(\log(2L))^2$ bounds $L$ effectively; the same bound on $p$ then makes all the input integers finite.

Root read the complete source 432173688edbc5810cc81c3a3ef8460fd6c43505, blob f7079921dbc82d7a7d4587e93c2321a7f86307ec, and checked Theorems 2.1 and 2.2 directly in the authors' [full paper](https://irma.math.unistra.fr/~bugeaud/travaux/BuEvGy-AAdef.pdf). The fixed contact and dyadic/triadic formulas, two-prime endpoint lemma and actual descent transfer are included with complete proofs in [the compulsory-contact supplement](R2117-compulsory-contact-signs-and-the-original-half-index.md).

The entire original bottom sum can already have the required large part outside the displayed cutoff. The proof gives no contradiction for such inputs and no bound on all possible prime supports. The conclusions about two unramified classes or two matched Selmer classes are only the established consumers of failure of a half test. Their groups may grow with the original curve, so the full uniformity problem remains open in the recorded cases.
