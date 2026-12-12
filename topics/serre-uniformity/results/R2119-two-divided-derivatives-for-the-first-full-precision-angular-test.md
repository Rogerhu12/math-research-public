# Two divided derivatives in the first full-precision angular test

We give a finite coefficient formula for the $p^2$-valued condition of [the angular Hilbert measure theorem](R2119-a-full-precision-hilbert-measure-condition-already-at-cartan-depth-one.md). It uses one mixed-order term and two divided derivatives on the same Lubin–Tate disk. All signs below use the reciprocity convention of S. V. Vostokov, [*Explicit formulas for the Hilbert symbol* (2000), §8.1.1, pp. 81–82](https://msp.org/gtm/2000/03/gtm-2000-03p.pdf#page=94), namely the action of the reciprocity image of the first input on a root of the second, divided by that root. Inverting the convention negates the entire exponent.

Let $p>37$, $q=p^2$, $k=\mathbf F_q$, $W=W(k)$, $K_0=\operatorname{Frac}(W)$, and write $\varphi$ for the Witt Frobenius. Set
$$
   e=q-1,\quad e_2=qe,\quad s=q(q+p),\quad K=2s-s/p,
           \qquad A=T^{e^2},\qquad D=T\frac d{dT}.
$$
Take a good supersingular short equation over $\mathbf Z_p$, using a good quadratic twist if necessary. Work in the Lubin–Tate coordinate $T$ of §1 below with law $\mathcal F$ and
$$
            [p](T)=pT-T^q,\qquad [u](T)=uT
                        \quad(u\in W^\times\text{ Teichmüller}).
$$
Let $P$ have exact order $p^2$, with parameter $\pi$. Choose a primitive $\zeta_{p^2}\in K_0(\pi)$ and measure Hilbert exponents in this root. Fix a Teichmüller $\alpha$ of residue outside $\mathbf F_p$. Let $F,G$ be the series of two functions $f_m,f_n$ of the angular theorem, or products with integral exponents, normalized by dividing by their leading constants. The integers $m,n$ have $m(m^2-1),n(n^2-1)$ prime to $p$. Write
$$
       L_F=DF/F,\qquad L_G=DG/G,\qquad
       C_G=p^{-1}\log(G(T)^p/G(T^p)),\qquad
       B_j(S)=[U^j]\log\frac{G(\mathcal F(S,U))}{G(S)} .
$$
For $Y(T)$ use the Teichmüller expansion of $\zeta_{p^2}-1$ in $\pi$, replacing $\pi$ by $T$ and retaining through degree $2q(p+1)$. Put
$$
          \mathcal R=Y^{-q}-\sum_{i=1}^{p-1}\binom q{pi}Y^{pi-2q}
                                   \pmod{p^2}.
$$
Define, with $V=(\alpha T)^q$,
$$
 \begin{split}
 M_\alpha(T)&=C_G(V)-A L_G(V)
       +A^2\left((e-1/2)L_G(V)+(D L_G)(V)/2\right),\\
 J_\alpha(T)&=\frac{T^{q(q-2)}B_{q-2}(\alpha T)
                     -T^{q(q-p-1)}B_{q-p-1}(\alpha T)}{\alpha-\alpha^p}
                                      \pmod p .
 \end{split}
$$
In $(D L_G)(V)$ the derivative is taken before substitution.

**Theorem (proved).** Write $H_2(\beta)$ for the local $p^2$-Hilbert exponent of the original inputs at $P,\beta P$ respectively, using the module labels at $p$. Then
$$
 \boxed{\displaystyle
    \sum_{\substack{\beta\bmod p^2\\\beta\equiv\alpha\bmod p}}
         \frac{\alpha-\bar\alpha}{\beta-\bar\beta} H_2(\beta)
    =\operatorname{Tr}_{W/\mathbf Z_p}\operatorname{CT}
              \mathcal R L_F\big(M_\alpha-pJ_\alpha\big)
                                           \pmod {p^2}.}             \tag{1}
$$
Here $\operatorname{CT}$ is the constant term in $T$, and the bar denotes the nontrivial automorphism of $K_0$. The right side must vanish at the actual sources covered by the angular theorem and [its pole cancellation](R2119-exact-cancellation-at-each-pole-in-the-full-precision-angular-condition.md), also if Cartan depth is greater than one since then the individual exponents vanish. It is divisible by $p$ on every rational good supersingular lift by [the transverse theorem](R2119-automatic-isotropy-of-all-transverse-normalized-coordinate-differences.md) applied to the mixed-order term. This computation alone makes no assertion of nonvanishing of the divided result.

## 1. Coordinates and normalized inputs

Use the Lubin–Tate law for the uniformizer $-p$ and series $-pT+T^q$. It is defined over $\mathbf Z_p$ by uniqueness, and negation and multiplication by Teichmüller units are linear, as the corresponding linear series commute with this polynomial. On the good short equation the formal $[-p]$ in $t=-x/y$ reduces to $t^q$. Lubin–Tate theory supplies a strict isomorphism $t=t_E(T)$ from $\mathcal F$ to this law. Its coefficients lie in $\mathbf Z_p$ by uniqueness. The order-$p^2$ parameter $\pi$ satisfies $(p\pi-\pi^q)^e=p$ and is a uniformizer of the degree-$e_2$ extension over $K_0$. This realizes the module orientation of the angular theorem.

The series of $f_m$ has first term $\Delta_E(1-m^{-2})^{-6}T^{12}$ by the short parameter. The leading constants of the inputs are rational $p$-adic units. Removing them does not change any of the exponents. Indeed a reflection at $p$ fixing a given primitive point fixes its rational function values and those constants, and acts on $\mu_{p^2}$ by inversion. This kills their pairings. For an imprimitive nonzero point use a reflection fixing a primitive preimage. In the good quadratic twist case use the invariance of the normalized differences under the twist identification. Thus $F,G$ have the form $T^a(1+T\mathbf Z_p[[T]])$ for integral even $a$, possibly different for the two series.

## 2. The residue denominator and its precision

For a series $B$ equal to a Teichmüller unit times a monomial times an integral principal unit set
$$
    C_B=p^{-1}\log(B(T)^p/B^\varphi(T^p)),\qquad L_B=DB/B.
$$
Here $B^\varphi$ means applying $\varphi$ to the coefficients. Both series belong to $W[[T]]$, since the monomial and Teichmüller factor cancel in the corrected logarithm. The explicit formula of Vostokov cited above gives the exponent of the pair $F(\pi),B(\pi)$ as
$$
       \operatorname{Tr}_{W/\mathbf Z_p}\operatorname{CT}
         \frac{C_B(T)L_F(T)-C_F(T)L_B^\varphi(T^p)}
                       {Z(T)^q-1}\pmod{p^2},                       \tag{2}
$$
where $Z$ is the full series lifting $\zeta_{p^2}$ in $\pi$. The second logarithmic derivative already includes the division by $p$ in that formula, since $D$ applied after substitution multiplies it by $p$.

Write $Y_0=Z-1$. Its order is $p(p+1)$ by the cyclotomic valuation. Only binomial indices divisible by $p$ can contribute modulo $p^2$ in $(1+Y_0)^q-1$. The intermediate terms are divisible by $p$, so inversion in the Laurent ring gives exactly $\mathcal R$ above with $Y_0$ in place of $Y$. The most negative possible exponent is $-(2q-p)p(p+1)=-K$. Replacing $Y_0$ by $Y$ changes it by a relative factor $1+O(T^j)$ with $j=2q(p+1)+1-p(p+1)$. The $q$th power of such a factor is $1+O(T^{pj})$ modulo $p^2$, and its $p$th power is $1+O(T^{pj})$ modulo $p$. As $pj>K$, the replacement cannot affect (2). Only the coefficients of $Y$ modulo $p$ are needed since a change by a relative multiple of $p$ has trivial $q$th power modulo $p^2$. Also $Y$ is supported in degrees divisible by $p+1$, since norm-one Teichmüller inertia fixes the root and acts linearly on $\pi$.

For a finite way of specifying precisely this truncation put $J=2q(p+1)<e_2$. Take a Teichmüller polynomial $y$ in $\pi$ through degree $J$, with valuation $p(p+1)$, satisfying
$$
            (1+y)^q\equiv1\pmod{\pi^{J+1+2e_2}}.
$$
Such polynomials are exactly the truncations of primitive roots minus one. Indeed for a nearest root $\xi$ of $X^q-1$, the sum of valuations of the distances from $1+y$ to all other roots is at most $v(q)=2e_2$, by ultrametricity and the derivative at $\xi$. Hence $v(1+y-\xi)\ge J+1$. This exceeds every mutual distance valuation between distinct roots, at most $q(p+1)$, proving uniqueness and the converse by the same factorization. The prescribed valuation forces primitivity. The congruence itself needs only $W$ modulo $p^3$ in the Eisenstein presentation of the field since $J+1<e_2$.

## 3. The mixed-order term

For $c\in k$ write $[c]$ for its Teichmüller lift and $\beta=\alpha+p[c]$. The weight on the left of (1) is $1-p\lambda(c)$ modulo $p^2$, where
$$
                        \lambda(c)=\frac{[c]-[c]^p}{\alpha-\alpha^p}
                                         \in\mathbf Z_p.
$$
The unweighted sum of the exponents is the exponent at $P,[p\alpha]P$ by the exact distribution under $[p]$ in [the measure construction](R2119-a-full-precision-hilbert-measure-condition-already-at-cartan-depth-one.md). This uses the original functions before normalization. We may then normalize both entries by §1.

Define $V_0(T)\in1+T\mathbf Z_p[[T]]$ by $V_0=(1-AV_0)^e$, and put $W_0=1-AV_0$. Thus
$$
            p=\pi^{e_2}V_0(\pi),\qquad
             [p](\pi)=-\pi^q W_0(\pi).
$$
Indeed $(p\pi-\pi^q)^e=p$ gives this equation for $p/\pi^{e_2}$ and the solution is unique. Use $B(T)=G(-\alpha T^q W_0(T))$ in (2), whose initial coefficient is Teichmüller. Since $G$ is even and $\alpha^q=\alpha$, this is $G(VW_0)$ in the notation of (1). The second numerator term of (2) vanishes modulo $p^2$ through degree $K$. In fact $L_B=q L_G(VW_0)+O(T^{e^2})$ and $pe^2>K$.

For the first term write $B=G(V)B_0$, $B_0=1+O(T^{e^2})$. The Frobenius term in $C_{B_0}$ starts in degree $pe^2>K$, so through degree $K$ we need only $\log B_0$. Since $3e^2>K$, use
$$
     \log W_0=-A+(e-1/2)A^2+O(A^3),\qquad
     \log B_0=(\log W_0)L_G(V)
               +\tfrac12(\log W_0)^2(D L_G)(V)+O(A^3).
$$
The equalities are formal in characteristic zero, with the retained coefficients integral. The remaining contribution $C_{G(V)}$ is $C_G(V)$ by Teichmüller scaling and rational coefficients. This proves that the unweighted term in (1) is exactly $\operatorname{Tr}\operatorname{CT}\mathcal R L_F M_\alpha$.

## 4. The first moment of the second numerator

Only the exponent modulo $p$ matters in the sum with coefficients $\lambda(c)$ because of the outside factor $-p$. Thus the denominator reciprocal is now needed only modulo $p$, of pole order $s$, and both numerator terms need only be retained through degree $s$.

The point with label $\alpha+p[c]$ has parameter
$$
                    \mathcal F(\alpha\pi,-[c]\pi^q W_0(\pi)).
$$
In (2) take the series $G$ of this formal expression in $T$. The factor $G(\alpha T)$ has zero contribution after summing with $\lambda(c)$, since $\sum_c\lambda(c)=0$. The remaining factor is
$$
          B_c(T)=\frac{G(\mathcal F(\alpha T,-[c]T^q W_0(T)))}
                             {G(\alpha T)} .
$$
For every $j>0$, the Laurent expansion of $B_j(S)$ has pole order at most $j$, and $jB_j(S)$ is integral. Indeed
$$
        jB_j(S)=[U^{j-1}]\,\frac{L_G(\mathcal F(S,U))}
                         {\mathcal F(S,U)}\,\partial_U\mathcal F(S,U).
                                                                    \tag{3}
$$
The denominator at $U=0$ is $S$, and the geometric expansion of its inverse has pole order at most $i+1$ in degree $i$ of $U$. Consequently the characteristic-zero logarithm has the expansion
$$
            \log B_c(T)=\sum_{j>0}(-[c])^j T^{qj}
                                     W_0(T)^j B_j(\alpha T),
$$
whose $j$th summand starts in degree at least $ej$. This argument is in the formal power series ring before reduction, avoiding any reduction of an individual divided coefficient with $p\mid j$.

Since $\sum_{c\in k}[c]^i$ equals $e$ for positive $i$ divisible by $e$ and zero otherwise, the $\lambda(c)$-weighted sum keeps only
$$
                  j\equiv-1,-p\pmod e .
$$
The only such positive $j$ with $ej\le s$ are $q-2,q-p-1$, both odd and prime to $p$. The exact multipliers are $-e/(\alpha-\alpha^p)$ and $e/(\alpha-\alpha^p)$, respectively. At these terms $W_0^j$ can be replaced by one since $e(q-p-1)+e^2>s$. Thus the weighted sum of logarithms through degree $s$ is integral and reduces to $J_\alpha$.

The coefficients $\lambda(c)$ are Frobenius fixed. The weighted sum of $\log B_c^\varphi(T^p)$ starts no earlier than degree $pe(q-p-1)>s$, so its contribution to the corrected logarithm is zero in this range even before reduction. The same bound holds for the weighted sum of $L_{B_c}^\varphi(T^p)$, by applying the logarithmic derivative before substitution. Hence (2) gives $\operatorname{Tr}\operatorname{CT}\mathcal R L_F J_\alpha$ modulo $p$ for the first moment. Subtracting $p$ times this from the unweighted sum proves (1).

## 5. Finite precision for the formal group and the input curve

One may retain $F,G$ to relative degree $K$ modulo $p^3$, and the Lubin–Tate law through total degree $K+1$ modulo $p^3$. Indeed the terms in $L_F,L_G$ only require modulus $p^2$. For $C_G$ put $H=G(T)^p/G(T^p)-1\in pT\mathbf Z_p[[T]]$. Then
$$
                       C_G=(H-H^2/2)/p\bmod p^2,
$$
since $p>37$. For (3) we need $j$ prime to $p$ and need only modulus $p$. In total degree, $\mathcal F(S,U)$ starts in degree one, so its inverse starts in degree minus one in the Laurent expansion in $S$ with $U$ formal. Thus for $[S^r] B_j$ it suffices to know the law through degree $r+j+1$ and $L_G$ through degree $r+j$. Only $r+qj\le s$ enters $J_\alpha$, so these degrees are covered.

For completeness the short coefficients modulo $p^6$ suffice for this precision. Here is an explicit precision argument for the strict isomorphism $t_E$ and the formal law. Put $N_0=K+1<q^3$ and $g(T)=-pT+T^q$. Calculate the unknown coefficients in increasing total degree by
$$
     t_E(g(T))=[-p]_E(t_E(T)),\qquad
     \mathcal F(g(S),g(U))=g(\mathcal F(S,U)).
$$
The coefficient to divide by in degree $i\ge2$ is $(-p)^i+p$, of valuation one. Retain the coefficients of degree $i$ to precision
$$
               \rho(i)=3+\lfloor\log_q N_0\rfloor-\lfloor\log_q i\rfloor .
$$
In either recurrence a term involving a previously computed coefficient from degree $j<i$ has a factor of $p$ in its polynomial coefficient unless it comes from a pure $q$th-power monomial or a substitution sending degree $j$ to $qj$. To see this, reduce the polynomial in the earlier unknowns modulo $p$, using $g(T)\equiv T^q$ and $[-p]_E(T)\equiv T^q$ on the rational supersingular fibre. Only substitution by $q$th powers and taking the $q$th power in characteristic $p$ remain. Thus every contribution without the extra $p$ uses $j=i/q$, where $\rho(j)\ge\rho(i)+1$. All other earlier coefficients are already known modulo $p^{\rho(i)}$. The short formal law and $[-p]_E$ themselves are integral in the short coefficients and known modulo $p^6$, which is at least the required precision $\rho(i)+1$. The recurrences therefore give the claimed precision after division at every degree. Their integrality and uniqueness also follow from Lubin–Tate theory.

Finally $x(t)=t^{-2}(1+O(t^4))$ has integral unit part, and multiplication by each of the chosen integers is integral. Forming $f_m,f_n$ only requires division of the unit parts by units since $1-m^{-2},1-n^{-2}$ are units. Thus knowing $t_E$ through degree $K+1$ with at least three digits gives the specified relative precision. The construction works for products such as $f_2^2f_3$ without any change to (1).
