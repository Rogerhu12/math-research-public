# Effective original heights from one marked contact and large single contact primes at sparse support

Work in the five original CM comparisons, $d=11,19,43,67,163$, of [the full-level oriented contact theorem](R2119-each-oriented-contact-component-and-all-moving-directions-at-the-full-cm-level.md). Use precisely its normalization and projective parameters. Thus $A/\mathbf Q$ has maximal-order CM by $k=\mathbf Q(\sqrt{-d})$, has $\Delta_A=-d^3$, and $E/\mathbf Q$ is the original non-CM curve in the common marked comparison. There is a genuine pole, and $N$ denotes the gcd of **all** original pole orders, $n=N/2\ge41$, $Y=\prod_{q\text{ pole}}q^{-v_q(j(E))/N}>1$. The same original primitive pair $(X,Z)\in\mathbf Z^2$ satisfies

$$
   F(X,Z)=W Y^n,\qquad F(U,V)=U^3-3c_4(A)UV^2-2c_6(A)V^3,\qquad
   W\in\mathbf Z\setminus\{0\},\quad \operatorname{supp}(W)\subseteq\{2,3,d\}.

$$
Every $q\mid Y$ satisfies $q\ge N-1$. These are the inputs of §1 of that theorem, including when $n$ is composite.

**Theorem.** Fix one rational direction, or one of the six marked contact directions in (2) of the cited theorem. For a specified finite set of rational primes $S_0$, all original $j(E)$ for which the corresponding component has no prime divisor outside $S_0$ and the fixed bad places are effectively enumerable in a finite list. The same holds if the permitted **prime ideals** in the field of that direction are given instead. This bounds the actual parameter height, $j$-height, list of pole primes and all pole orders. The other contact components, the squareclass of the denominator root, the size and support of $Y$, and the valuations at the specified places are unrestricted in this implication.

There is also an estimate for the *largest single rational prime* of a component as its support varies. Let $\omega$ count its distinct rational prime divisors outside a computable finite set depending only on the direction and model. If along any sequence of these original comparisons with $N\to\infty$

$$
                   \omega=o\!\left(\frac{\log N}{\log\log N}\right),

$$
then the largest of these primes is at least $N^{1/9-o(1)}$. The exponent $1/9$ is independent of the field of the contact component and of the number of these primes. In particular one may apply this separately to the three pairwise disjoint rational prime supports of the two signed cubic contacts and their indicated rational and quadratic factors as specified below. If all three supports satisfy the displayed sparsity, they give **three distinct rational primes** of size at least $N^{1/9-o(1)}$. No sparseness assumption is used in the effective enumeration or the explicit inequalities.

The earlier oriented theorem already bounds $N$ by a fixed effective power of the *product* of the primes of each component and treats moving rational directions with a cost for their own bad primes. The present result adds an actual height bound and the individual prime estimate for fixed directions, including growing support size. It does not bound $N$ for unrestricted support or compare a moving direction at no cost.

## A single integral equation with a unit factor of arbitrary height

On the original projective line the six components are, up to fixed scalars,

$$
 r_i X/12+\alpha Z/3\ (i=1,2,3),\qquad Z,\qquad
 X/12+Z\big(3\beta/(2\alpha)\pm d\sqrt{-d}/(24\alpha)\big),

$$
where $r_i$ are the roots of $x^3+\alpha x+\beta$ on the reference short equation, $\alpha=-c_4(A)/48,\ \beta=-c_6(A)/864$. None vanishes at a zero of $F$, by §3 of the cited oriented theorem. This also holds for each rational direction since $F$ is irreducible. For a finite direction write a chosen component as $L=X-\xi Z$ with $K=\mathbf Q(\xi)$; the component at infinity is $L=Z$, $K=\mathbf Q$. We work with one embedding of each coefficient field, so conjugate factors are not counted twice.

For a finite direction put $T=Z$; at infinity put $T=X$. If $L=0$, the original projective parameter is the fixed direction itself, hence gives at most one $j$. Otherwise put $x=T/L$. Then

$$
  f(x) = bY^n,\qquad b=W/L^3,\qquad
  f(U)=
   \begin{cases}
       F(1+\xi U,U),& L=X-\xi Z,\\
       F(U,1),&L=Z .
   \end{cases}                                                   \tag{1}

$$
The polynomial $f$ has degree three with three simple roots: the coordinate change on the projective line is invertible, and its point at infinity maps to the noncuspidal direction. In the finite case its leading coefficient is $F(\xi,1)\ne0$.

Fix a finite bad set of rational primes including $2,3,d$, all denominators of the chosen scaling and $\xi$, the ramification of $K$, and the index primes of an integral primitive generator obtained by multiplying $\xi$ by a fixed rational integer. Include their prime ideals and all archimedean places in $S$; add only the prime ideals of $K$ outside that set which divide $L$. Then $x\in\mathcal O_S,\ f\in\mathcal O_S[U]$ and $b\in\mathcal O_S^\times$. No bound on the ordinary height of $b$ is needed. At an added prime $\mathfrak q\mid q$ in a finite direction one has $q\nmid Z$, by primitivity of $(X,Z)$, and hence $\xi\equiv X/Z\bmod\mathfrak q$. Away from the fixed indices the finite étale order is generated locally by $\xi$; evaluation at the rational residue $X/Z$ selects just one degree-one prime above $q$. Thus each added place has norm **$q$** and there is just one per added rational prime, also trivially in the rational case. Write $s=|S|$, $P_S=\max_{\mathfrak q\in S_{\rm fin}}N\mathfrak q$ and $Q_S=\prod_{\mathfrak q\in S_{\rm fin}}N\mathfrak q$, with empty values 1. Thus $s=\omega+O(1)$ and $P_S$ is at most the maximum of a fixed constant and the largest actual rational prime of this contact.

## Explicit effective height bounds

Write $D_K$ for the absolute field discriminant, $d_K=[K:\mathbf Q]$, $H(f)$ for the absolute affine multiplicative coefficient height, $\log^*z=\max(1,\log z)$, and define

$$
 C_S=4^{108s}(90s)^{114s}H(f)^{36d_K}|D_K|^{18}
             P_S^9(\log^*P_S)^{9s}.

$$
If $Y\notin\mathcal O_S^\times$, Theorem 2.2 of Bérczes–Bugeaud–Győry–Mello–Ostafe–Sha gives

$$
                         n\le 2 C_S\log C_S.                        \tag{2}

$$
This is the $S$-norm version of the Schinzel–Tijdeman bound: $N_S(b)=1$, even if $W$ and $L$ have arbitrarily high valuations. Degree three, $n\ge3$, and three simple roots give $m_i=n$ for all three roots in their notation. Theorem 2.1(ii), formula (2.9), therefore gives

$$
 h(x)\ \le\ (18s)^{378 n^3s}\,
        |D_K|^{18n^2}\,H(f)^{216d_K n^2}\,Q_S^{27n^2}.             \tag{3}

$$
Here $h$ is the absolute logarithmic height. Both inequalities use [*Explicit bounds for the solutions of superelliptic equations over number fields*, Theorems 2.1 and 2.2](https://arxiv.org/pdf/2310.09704).

If $Y\in\mathcal O_S^\times$, then $f(x)$ is itself an $S$-unit. Apply the very same height theorem to $f(x)=b'\cdot1^3$, with $b'=f(x)\in\mathcal O_S^\times$. Inequality (3) holds with $3$ in place of $n$, and no exponent bound is required for this use of Theorem 2.1. For the individual-prime estimate in this case choose any $q\mid Y$. Every place above it belongs to $S$. Since $q\ge N-1$, either $N$ is bounded by the fixed bad set, or $q$ occurs in the moving support and is already at least $N-1$. This also avoids any need to assume coprimality of $Y,L$.

For each fixed support, (2) and (3) in the nonunit case, and (3) with exponent 3 in the unit case, are independent of the unknown $Y,W$. With a prescribed allowed support rather than the exact support, simply include all such places in $S$ and apply the applicable unit or nonunit case for that $S$. The fixed inverse coordinate change bounds the original height explicitly. At infinity $h(X:Z)=h(x)$; in a finite direction $X/Z=\xi+1/x$ whenever $x\ne0$, giving $h(X:Z)\le h(x)+h(\xi)+\log 2$. The exceptional $x=0$ is the single parameter $Z=0$. Since $X,Z$ are coprime integers, $h(X:Z)=\log\max(|X|,|Z|)$. Enumerate those integers in the resulting finite box. From their ratio the original three roots $e_i$ are known up to a common scalar using the matched-root formulas $e_i=t r_i+z(r_i^2+2\alpha/3)$, $(12t,z)=\lambda(X,Z)$. A common scalar changes neither $j$ nor its pole data. Thus enumeration gives a finite effective list containing every actual $j$ and yields the claimed height and denominator bounds. It need not assert that all the candidates satisfy a large-prime comparison.

## The largest prime of a sparse component

Suppose the nonunit case holds along a sequence with $N\to\infty$, and let $s=o(\log N/\log\log N)$. If $P_S>N$, the claimed lower bound is immediate. Otherwise $\log s=O(\log\log N)$ and $\log\log^* P_S=O(\log\log N)$. Taking logarithms in (2) consequently gives

$$
                 \log N \le 9\log P_S+o(\log N).

$$
Indeed the other terms in $\log C_S$ are $O(s\log(2s)+s\log\log^*P_S+1)=o(\log N)$; also $\log C_S=O(\log N)$, so $\log\log C_S=o(\log N)$. Therefore $P_S\ge N^{1/9-o(1)}$, which must eventually come from a moving degree-one prime. The unit case proved the stronger $q\ge N-1$.

Outside a fixed finite set the six ideal factors are pairwise disjoint, and their three rational orbit products (the three $r_i$-factors together, the factor $Z$, and the two conjugate quadratic factors together) have pairwise disjoint rational supports. This is precisely the disjointness proved in §3 of the oriented theorem. A sparse support for an orbit product bounds $s$ for its chosen representative. Applying the single-prime conclusion on each orbit gives three distinct rational primes. The resulting bounds leave unrestricted contact supports open.