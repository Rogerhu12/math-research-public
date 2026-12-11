# All p-divisible CM discriminants and their exact constant norm symbol

**Proved.** Let $p>3$, $p\equiv3\pmod4$, and let $E/\mathbf Q$ have actual nonsplit-Cartan-normalizer image at $p$. Suppose $E$ is non-CM, and put
$$
 J=j(E),\qquad K=\mathbf Q(\sqrt{D_K}),\qquad
 T_0=\mathbf Q(\sqrt{-pD_K}).
$$
For an arbitrary imaginary quadratic order discriminant $\Delta$ divisible by $p$, let $D_F$ be its fundamental discriminant. Define
$$
 \epsilon_\Delta=
 \begin{cases}
  -1,&\Delta=-p^{2a+1}\text{ for some }a\ge0,\\
  1,&\text{otherwise}.
 \end{cases}
$$
Then
$$
 \epsilon_\Delta H_\Delta(J)\in N_{T_0/\mathbf Q}(T_0^\times),
 \qquad
 H_\Delta(J)\in
 N_{\mathbf Q(\sqrt{-pD_F})/\mathbf Q}
       \bigl(\mathbf Q(\sqrt{-pD_F})^\times\bigr).                 \tag{1}
$$
A split quadratic algebra is allowed. In particular, at every place $v$,
$$
 (D_KD_F,H_\Delta(J))_v=(-pD_K,\epsilon_\Delta)_v.                 \tag{2}
$$
Here the two sides are multiplicative Hilbert symbols. Formula (2) is an identity on actual points, including the bad places. In additive quaternion notation its global form is the corresponding equality in $\operatorname{Br}(\mathbf Q)[2]$.

For a reduced fraction $J=A/B$ and $h=h(\Delta)$, the exact cleared formula is
$$
 (D_KD_F,B^hH_\Delta(J))_v
   =(-pD_K,\epsilon_\Delta)_v\,(D_KD_F,B)_v^h.                    \tag{3}
$$
There is no blanket removal of the last factor when $h$ is odd. Under the established large-$p$ condition $p\nmid D_K$, the sign for $\Delta=-p^{2a+1}$ is genuinely nontrivial at $p$, since $(-1/p)=-1$.

This completes the conductor and true-ramification cases in one statement. It does not assert an upper bound for $p$.

## 1. The cyclic-isogeny norm

Every field of definition of a $p$-line contains $T_0$. Indeed its stabilizer in the nonsplit normalizer consists of scalars and split reflections. On the scalars the determinant square character and the Cartan quotient are both trivial. On split reflections they are both nontrivial because $p\equiv3\pmod4$. Their product is the character of $T_0$.

If $p\mid n$, a cyclic subgroup of order $n$ has a unique subgroup of order $p$. Thus its field of definition also contains $T_0$. Taking products over the Galois orbits of cyclic $n$-subgroups shows that
$$
                       \Phi_n(J,J)
$$
is a $T_0$-norm whenever it is nonzero. We use the classical modular polynomial for cyclic $n$-isogenies, of degree
$$
                 \psi(n)=n\prod_{\ell\mid n}(1+1/\ell)
$$
in its second variable.

Suppose $n$ is odd and $v_p(n)$ is odd. Transport the binary orientation along each cyclic isogeny, using
$$
             w^2=j-1728,\qquad w=\gamma_3=E_6/\eta^{12}.
$$
The transformation character of $w$ is the sign of the permutation of the three nonzero two-torsion points. Hence $w_C/w$ belongs to the field of the cyclic subgroup $C$. The products
$$
             G_{n,+}(j)=\prod_C(w-w_C),\qquad
             G_{n,-}(j)=\prod_C(w+w_C)                            \tag{4}
$$
are rational polynomials in $j$. Simultaneous orientation reversal changes $\psi(n)$ factors, an even number, and these functions have no finite poles. Since $4\mid\psi(n)$, the prefactor
$$
                       w^{\psi(n)}=(j-1728)^{\psi(n)/2}
$$
is a rational square. Thus both values in (4) are $T_0$-norms. Their product is $\Phi_n(j,j)$.

These arguments also work over the function field of the actual normalizer curve.

## 2. The odd-multiplicity diagonal factors

Assume $v_p(n)$ is odd. In particular $n$ is nonsquare. A cyclic self-isogeny of a characteristic-zero elliptic curve is represented by an endomorphism $\alpha$ of norm $n$. Its dual is represented by $\bar\alpha$. Kernels not fixed by duality pair, with equal intersection multiplicity. When $n$ is odd the two kernels lie in the same factor of (4), because an isogeny and its dual induce inverse, hence equal-sign, permutations on two-torsion.

A duality-fixed kernel satisfies $\alpha=u\bar\alpha$ for a unit $u$ of the endomorphism ring. Away from the Gaussian and Eisenstein elliptic points, the units are $\{\pm1\}$. The plus choice gives a real endomorphism and a square norm. Thus the fixed cyclic kernels have trace zero and
$$
                            \alpha^2=-n.
$$
In the Gaussian and Eisenstein rings, an endomorphism whose quotient by its conjugate is a unit has norm a square, twice a square, or three times a square. None is possible because the exponent of the prime $p>3$ in $n$ is odd. There are no additional fixed kernels.

The trace-zero element must be primitive in the endomorphism ring, since its kernel is cyclic. In an order of even discriminant $D$, its coefficient in the basis $1,\sqrt D/2$ is therefore $\pm1$, giving $D=-4n$. In an order of odd discriminant, the basis is $1,(1+\sqrt D)/2$ and a primitive trace-zero element is $\pm\sqrt D$. This gives $D=-n$, possible exactly when $n\equiv3\pmod4$.

At each of these nonelliptic CM points the diagonal intersection is simple. On a local complex period the self-isogeny has derivative $\alpha/\bar\alpha=-1$, and subtracting the identity gives a nonzero derivative. The primitive trace-zero kernel is unique. All other contributions are even. At an elliptic CM point, every self-isogeny commutes with the units and hence fixes its kernel under those units. In the invariant local parameter its derivative can be one only if $\alpha/\bar\alpha$ is a unit, already excluded. Dual pairs therefore still have equal simple coarse multiplicities.

For odd $n$, the order $-n$ puts $\alpha\equiv1\pmod2$, whereas in the order $-4n$ its action modulo two is a nonidentity unipotent. The former preserves the binary orientation and belongs to $G_{n,+}$, and the latter reverses it and belongs to $G_{n,-}$. There is no hidden common zero at $j=1728$: a Gaussian norm has even valuation at the inert prime $p$, so no degree-$n$ self-isogeny exists there.

Consequently, up to their leading constants, the square-free parts of (4) are $H_{-n}$ and $H_{-4n}$ when $n\equiv3\pmod4$. When $n\equiv1\pmod4$, the plus part is a square and the minus part has square-free part $H_{-4n}$. For even $n$, the only odd-multiplicity factor of $\Phi_n(j,j)$ is $H_{-4n}$.

## 3. Leading signs for composite degree

Write $\omega(n)$ for the number of distinct prime divisors of $n$, and put
$$
 c(n)=(-1)^{2^{\omega(n)-1}}
       =\begin{cases}-1& n\text{ is a prime power},\\
                      1&\text{otherwise}.
         \end{cases}                                             \tag{5}
$$
There is no square-root ambiguity in the preceding factorizations.

For odd $n$, use the cyclic representatives
$$
       \tau\longmapsto\frac{a\tau+2b}{d},\qquad
       ad=n,\quad 0\le b<d,\quad \gcd(a,b,d)=1.
$$
All are the identity on the binary marking. Their oriented leading terms are
$$
                    q^{-a/(2d)}\zeta_d^{-b}.
$$
For $a<d$ the original $w$ dominates in (4), and for $a>d$ the transported $w_C$ dominates. There is no equality since $n$ is nonsquare. Pairing $b$ with $d-b$ makes the product of phases equal to one. The number of allowed $b$ is $d\varphi(g)/g$, $g=\gcd(a,d)$, which is odd exactly when $g=1$. Exactly half of the $2^{\omega(n)}$ coprime ordered factorizations have $a>d$. Therefore the leading signs of $G_{n,+},G_{n,-}$ are $c(n),1$ respectively. The factorizations are
$$
 \begin{aligned}
  G_{n,+}&=c(n)H_{-n}Q_+^2 &&(n\equiv3\pmod4),\\
  G_{n,+}&=c(n)Q_+^2 &&(n\equiv1\pmod4),\\
  G_{n,-}&=H_{-4n}Q_-^2
 \end{aligned}                                                    \tag{6}
$$
with monic rational polynomials $Q_\pm$.

For even $n$ use the usual representatives $(a\tau+b)/d$. In a block $a>d$ the leading coefficient of the product of $j-j_C$ is
$$
              (-1)^{d\varphi(g)/g}
                   \prod_{\gcd(b,g)=1}\zeta_d^{-b}.
$$
If $g=1$, this coefficient is $-1$, whether $d$ is odd or even. If $g>1$, pairing $b$ and $d-b$ gives coefficient $1$. The only possible unpaired term is $b=d/2$, when $g=2$ and $v_2(d)=1$, and its negative phase cancels the odd cardinality in that case. Thus the total leading sign is again (5). Since $2p\mid n$, it is $1$. We get
$$
                           \Phi_n(j,j)=H_{-4n}(j)Q(j)^2.           \tag{7}
$$

Now let $v_p(\Delta)$ be odd. If $\Delta$ is even take $n=|\Delta|/4$ and use the minus formula of (6) or (7). If $\Delta$ is odd take $n=|\Delta|\equiv3\pmod4$ and use the plus formula. The only negative constant is when $n$ is a prime power, which here means $n=p^{2a+1}$. This proves the first assertion of (1) in every true-ramification case.

If $v_p(\Delta)$ is positive and even, write $\Delta=Dp^{2a}$ with $p\nmid D$. The first assertion is exactly [the all-conductor theorem](R2119-binary-orientations-remove-the-gaussian-exception-and-every-higher-p-conductor.md). Its sign is positive. This proves the assertion for every $p\mid\Delta$.

## 4. The second norm and the exact symbol

For every order with $p\mid\Delta$, its action on the $p$-torsion has a nonzero nilpotent $n$, and conjugation in its imaginary quadratic field sends $n$ to $-n$. If $p$ divides the conductor, use the conductor multiple of an integral quadratic generator. If the local order is maximal and ramified at $p$, use its quadratic uniformizer modulo $p$. Faithfulness follows because an endomorphism killing all $p$-torsion factors through $[p]$.

Over a field of definition of a CM root $\xi$, Galois therefore preserves the kernel of $n$ and acts on its two diagonal lines with ratio $\chi_F$. The determinant square character is $\chi_F$, since $(-1/p)=-1$. The Weil pairing identifies that determinant character with $\chi_{-p}$. Thus
$$
                  \mathbf Q(\sqrt{-pD_F})\subset\mathbf Q(\xi)
$$
whenever this quadratic algebra is a field. This argument is independent of the splitting behavior of $p$ in $F$ and of the conductor exponent.

The root-field norm of $J-\xi$ gives the second assertion of (1). The product of the two quadratic square classes in (1) is $D_KD_F$. Bilinearity of Hilbert symbols gives (2), and multiplying by $B^h$ gives (3).

In particular one must retain the negative constant on the prime-power discriminants and the denominator term for odd degree. These are fixed, explicitly accounted contributions. Repeating the quadratic comparison at successively larger discriminants supplies no additional unspecified local sign.
