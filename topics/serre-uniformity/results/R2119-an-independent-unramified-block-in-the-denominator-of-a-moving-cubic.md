# An independent unramified denominator block of arbitrary depth

Let $t=9u>0$ be odd, $D_0=12u^2-1$, $D_1=3t+8$, and let $F=\mathbf Q(\theta)$, where $\theta^3+t\theta^2-t=0$. Suppose all $r_q=v_qD_0>0$ are odd and $13\nmid D_1$. Consider a rational elliptic curve with two-division cubic $F$ and

$$
              \operatorname{den}j(E)=D_0^eD_1^{2f},\qquad e,f\ge1 .

$$
At each $q\mid D_1$, suppose the positive-valued label of its normalized two-division mark $w$ is the simple residue root $\theta=2$. This is automatic when $13$ is a nonsquare modulo that prime; for a completely split prime it specifies the true label.

For all sufficiently large $t$ one has $e\le19$, independently of $f$. Consequently every prime $p>37$ has full residual image for every non-CM curve meeting these hypotheses once $t$ is sufficiently large. The thresholds are absolute and effective. The two blocks need no common exponent, bound on their relative mass, assumption $p\mid t$, or class-number hypothesis. Actual examples of the two denominator blocks come from taking the three roots $\theta_i^2+(t+2)\theta_i$, which yield $D=D_0D_1^2$ with exactly the indicated labels.

## Two principal elements and two local upper bounds

We use the notation and estimates proved in [the two possible ramified denominator powers](R2119-the-two-possible-powers-of-the-ramified-denominator-in-a-moving-cubic-family.md). The blocks are coprime: at any common prime, $q\nmid6$, substitution $t=-8/3$ yields $4t^2-27=13/9$. Also $(D_1,6t)=1$. At $q\mid D_1$ the polynomial is separable, and at $t=-8/3$ its three roots are $2,(1+\sqrt{13})/3,(1-\sqrt{13})/3$. The splitting field has unramified local degree at most two. If the quadratic pair is not split its two valuations must agree, leaving only the root 2 for the positive label. Let $s_q=v_qD_1$. Since $N(2-\theta)=D_1$ and only the residue root 2 occurs in its divisor, the norm-one element

$$
                               W=(2-\theta)^3/D_1

$$
has valuations $2s_q,-s_q,-s_q$ on these labels. It is a unit elsewhere. These are the actual mark valuations divided by $f$. For the example above each root difference is multiplied by $2-\theta_k$ from the complementary label, hence the new normalized mark is $w_\theta W$. More explicitly its cubic is

$$
 z^3+2tz^2-t(t+6)z-t(2t^2+9t+8),

$$
and its invariant is

$$
 J=\frac{256t(7t+18)^3}{(4t^2-27)(3t+8)^2}.

$$
At primes of $D_0$ the factor $W$ is a unit and the old mark preserves pole order $r_q$; at primes of $D_1$ the old mark is a unit and the displayed divisor of $W$ gives pole order $2s_q$. Equivalently, $3(7t+18)-7(3t+8)=-2$, and a common prime of $7t+18$ and $4t^2-27$, away from 3, would have to divide 27. Thus neither denominator block cancels. At 2 the displayed invariant has valuation 8, and at 3, using $t=9u$, its valuation is at least 5. This proves that its reduced denominator is exactly $D_0D_1^2$.

With $U_\pm=1\pm\theta,\ V=(3\theta-t)/(3\theta+2t)$, the same ramified calculation gives $e$ odd and shows that $w/V^eW^f$ is an ordinary unit of norm one. Thus, setting $T=\log(2t)$, there is the exact identity

$$
                 w^I=U_+^A U_-^B V^{eI}W^{fI},\qquad I\ll T^2.       \tag{1}

$$
Here $I$ is the index of the two units in the norm-one global units. For $P=|A|+|B|,\ H_\infty=\log\max(2,|J|)$, comparison of the same two real unit-log rows as in the cited proof gives $P\ll (I/T)(H_\infty+e+fT)$; all $|\log|W_i||$ are $O(T)$. The ratio of the two large conjugates of $w$, in real absolute value, yields a nonzero real form in at most four logarithms of heights $O(T)$, with coefficients $A,B,eI,fI$. The same Baker–Wüstholz inequality and elementary absorption give

$$
 H_\infty\ll T^4\log(3+e+f+T),\quad
 P\ll (I/T)\{e+fT+T^4\log(3+e+f+T)\}.                            \tag{2}

$$
In detail the unabsorbed bound is $H_\infty\ll T^4\log(3+P+eI+fI)+\log(2I)$; insert the first bound for $P$ and absorb $\log(1+H_\infty/T^4)$.

At a prime in either block use the two negative-valued conjugates of $w$. Every conjugate ratio of the factors in (1) is a local unit: only $V$ has nonzero valuations in the first block and only $W$ in the second, and its two indicated valuations agree. The two marks sum to $3-w_{\rm lin}$, a local unit. For $d_q=v_qD$ this gives $v_q(-w_+/w_- -1)=d_q/2>1/(q-1)$, hence $v_q((w_+/w_-)^{2I}-1)=d_q/2+v_q(I)$ with $v_q(q)=1$. Use the four squared conjugate ratios with coefficients $A,B,eI,fI$ in the published Yu bound on p. 337 reproduced in the cited theorem. In the first block $e_{\mathfrak q}=2,f_{\mathfrak q}=1,q\le D_0\ll t^2$; in the second $e_{\mathfrak q}=1,f_{\mathfrak q}\le2,q\le D_1\ll t$. Thus $q^{f_{\mathfrak q}}\ll t^2$ in each case. If $q^{f_{\mathfrak q}}\equiv1\bmod4$, adjoining $i$ as required preserves the completion. The absolute field degree stays at most twelve, the four heights are $O(T)$, and (2) bounds the exponent logarithm. Taking one prime in each of the two nonempty blocks gives

$$
        e,f\ll t^2T^4\log(3+e+f+T),\qquad
        e+f\ll t^2T^5,\qquad eI+fI+P\ll t^2T^{O(1)}.              \tag{3}

$$

## Simultaneous approximation at every ramified discriminant prime

At $q\mid D_0$ write $c+h,c-h$ for the two ramified roots, $x=h/c,\ s=x^2,\ S=4t^2-27$. Then $v_q(s)=r_q,\ C=c^2=(3+s)/(1-s)^2,\ t=-c(3+s)/2$, and $S=s(9-s)^2/(1-s)^2$. For $L(s)=\sum_{n\ge0}s^n/(2n+1)$, the first three functions of the one-block theorem are

$$
 F_1=L(s/9),\quad F_2=L(s),\quad
 F_3=-\frac{1-s}{(1+s)(3+s)}L\!\left(\frac{s(3+s)}{(1+s)^2}\right).

$$
Set

$$
 G=2C/(C(1+s)-4),\qquad H=4/(C(1-s)-4),\qquad
 F_4=\tfrac32 G L(sG^2),\qquad F_5=-3H L(sCH^2)/(3+s).

$$
The extra logarithm $\log(W_+/W_-)/(2x)$ is $F_4+tF_5$: it equals $3\operatorname{arctanh}(xc/(c-2))/x$. Pair the inverse-hyperbolic tangent in this expression with $\operatorname{arctanh}(xc/(c+2))$. In their sum and difference the addition law gives arguments $xG$ and $xcH$, respectively. Recombine and use $c/t=-2/(3+s)$. Both new denominators $C(1\pm s)-4$ have constant term $-1$. The full $\log((-w_+/w_-)^I)/(2x)$ is therefore the scalar product of $F_1,\ldots,F_5$ with

$$
                \mathbf v=(eI,\tfrac32(A+B),t(B-A),fI,tfI).        \tag{4}

$$
Its valuation is $(e-1)r_q/2+v_q(I)$.

Construct five rows of polynomials $P_{i1},\ldots,P_{i5}$ of degree at most eight in $S$ with leading coefficient matrix the identity, by imposing

$$
            P_{i1}(S)F_j-P_{ij}(S)F_1=O(s^{10}),\quad 2\le j\le5.

$$
These forty linear conditions on forty rational coefficients are nonsingular. The following certificate gives determinant $156\bmod1009$.

~~~python
K = GF(1009)
A = PowerSeriesRing(K,'s',default_prec=10)
s = A.gen().add_bigoh(10)
S = s*(9-s)**2/(1-s)**2
C = (3+s)/(1-s)**2
G,H = 2*C/(C*(1+s)-4), 4/(C*(1-s)-4)
def L(z):
    return sum(z**j / K(2*j+1) for j in range(10))
F = [L(s/9), L(s),
     -(1-s)*L(s*(3+s)/(1+s)**2)/((1+s)*(3+s)),
     (K(3)/2)*G*L(s*G**2), -3*H*L(s*C*H**2)/(3+s)]
cols = []
for m in range(8):
    for a in range(5):
        terms = [S**m*(int(a==0)*F[j]-int(a==j)*F[0]) for j in range(1,5)]
        cols.append([y[n] for y in terms for n in range(10)])
assert matrix(K,cols).det() == 156
~~~

Clearing the four columns using $F_j/F_1$ shows matrix determinant of order at least forty in $s$; monicity and degree at most forty in $S$ give precisely $S^{40}$. Clear rational denominators in the rows. The coefficient of degree $n$ in each remainder has $q$-valuation at least $-\lfloor\log_q(2n+1)\rfloor$ since only one $L$-series occurs in each term and its substitutions have integral power series. The remainder valuations are at least $10r_q-c_q$, where

$$
          c_q=\max_{n\ge10}\max(0,\lfloor\log_q(2n+1)\rfloor-(n-10)),

$$
zero for $q>21$. As $F_1$ is a unit, if $e\ge21$ the five integers obtained by multiplying the cleared matrix at $S$ by $2\mathbf v$ are each divisible by $D_0^{10}$ after multiplication by the fixed integer $\prod_{5\le q\le21}q^{c_q}$ over primes. At least one integer is nonzero by the determinant and $eI>0$. Its ordinary size and (3) imply

$$
          t^{20}\ll (1+|S|)^8(1+t)(eI+fI+P)
               \ll t^{19}T^{O(1)}.

$$
This fails for all sufficiently large $t$; hence $e\le19$. The fixed Schinzel–Tijdeman corollary applied to $12u^2-1$ as in the one-block theorem gives $\gcd_{q\mid D_0}r_q=1$ for large $t$. At every such prime the full true Cartan level product $N$ divides $e r_q$, so $N\mid e$ and no prime $>37$ is attained. For the finite set of remaining parameters $N\mid q^2-1$ at any true pole yields an effective bound. The independent block can exceed two thirds of the entire denominator mass; the statement imposes no density or class-group test. 


The fixed root-position example with parameter $b=2$ is also covered by [the root-position overlap theorem](R2119-a-uniform-bound-from-the-position-of-the-original-two-torsion-roots-in-a-moving-cubic-field.md), since its overlap is bounded by $13^2$. The new scope here concerns every actual root position with the prescribed two denominator blocks and labels, allowing the independent exponent $f$ and the overlap to grow. It is not a second count of that fixed-position example.
