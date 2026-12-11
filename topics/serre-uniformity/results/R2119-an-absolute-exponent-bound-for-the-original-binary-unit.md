# An absolute exponent bound for the original binary unit

**Proved.** Let $F$ be a cubic field of signature $(1,1)$ with a unique place above two. Suppose the three actual binary lines of an elliptic curve over $\mathbf Q$ give a degree-three point on $X_0(2)$ with value
$$
 t=\lambda(1-\lambda)\in F,\qquad
 J=256(1-t)^3/t^2\in\mathbf Z .
$$
Assume $t$ generates $F$. Choose the positive fundamental unit $\epsilon>1$ at its real place, and put $R=\log\epsilon$.

Then $J/256$ is an integer and
$$
 t=\epsilon^m,\qquad 0<|m|\le M_0,\qquad
                   h(J)=|m|R+O(1),                              \tag{1}
$$
where $M_0$ and the constant in $O(1)$ are absolute and effective. In particular the exponent is bounded independently of the field, its class number and its discriminant.

For an actual exceptional pair of sufficiently large prime $p$, the same unit has nonzero class in $F^\times/F^{\times p}$ and in the corresponding $S_3$ closure. Its symmetric standard divisor pairs nontrivially with the order-$p$ binary cuspidal class.

This strengthens the earlier integral nonvanishing assertion by identifying a uniformly bounded exponent in the ordinary unit group of the actual variable field. It places no bound on the regulator $R$ itself.

## 1. The trace equation and the ordinary unit

Eliminating $J$ gives
$$
             t^3+(J/256-3)t^2+3t-1=0.                            \tag{2}
$$
This is the minimal polynomial, since $t$ has degree three. Its coefficients give
$$
                    N_{F/\mathbf Q}(t)=1,\qquad
                    \operatorname{Tr}_{F/\mathbf Q}(t^{-1})=3.   \tag{3}
$$
Equation (2) and its reciprocal show that $t,t^{-1}$ are integral away from two. At two there is only one prime $\mathfrak q$. The norm identity gives
$$
                 0=v_2N(t)=f_{\mathfrak q}v_{\mathfrak q}(t).
$$
Thus $t$ is an ordinary unit. Its integral trace, equal to $3-J/256$, proves $J/256\in\mathbf Z$.

There is only one real embedding. Since the product of the two nonreal conjugates is positive, norm one makes the real value of $t$ positive. Dirichlet's unit theorem gives $t=\epsilon^m$ for an integer $m$. This integer is nonzero, because $t=1$ cannot generate $F$.

The positive fundamental unit has norm one. Its nonreal conjugates have modulus $\epsilon^{-1/2}$, so
$$
  1\le |N_{F/\mathbf Q}(\epsilon-1)|
       \le(\epsilon-1)(1+\epsilon^{-1/2})^2
       \le4(\epsilon-1).
$$
The first inequality holds because $\epsilon-1$ is a nonzero algebraic integer. Consequently
$$
                            R\ge\log(5/4).                       \tag{4}
$$

## 2. Negative exponents

Suppose $m<0$, and set $x=\epsilon^{-m}>1$. The two nonreal conjugates of $t^{-1}$ have modulus $x^{-1/2}$. Equation (3) implies
$$
                            3\ge x-2x^{-1/2}.
$$
The function on the right is strictly increasing, and equals three at $x=4$. Thus
$$
                 x\le4,\qquad
                 |m|\le\frac{\log4}{\log(5/4)}.                  \tag{5}
$$
This part uses no transcendence estimate.

## 3. Positive exponents

Suppose $m>0$. Let $\alpha,\beta=\overline\alpha$ be the nonreal conjugates of $\epsilon^{-1}$. They satisfy
$$
 |\alpha|=|\beta|=\epsilon^{1/2},\qquad
 \alpha^m+\beta^m=3-\epsilon^{-m}.
$$
With $z=\alpha/\beta$, it follows that
$$
             |1+z^m|=(3-\epsilon^{-m})\epsilon^{-m/2}
                               \le3\exp(-mR/2).                  \tag{6}
$$
The degree and height of $z$ obey
$$
               [\mathbf Q(z):\mathbf Q]\le6,\qquad
               h(z)\le2h(\epsilon)=2R/3.                         \tag{7}
$$

We check that $z$ is not a root of unity. Otherwise some positive integer $r$ gives $\alpha^r=\beta^r$. If $\epsilon^{-r}$ still had degree three, its minimal polynomial would have two coinciding conjugates, contrary to separability. Hence $\mathbf Q(\epsilon^{-r})$ is a proper subfield of the cubic field $F$ and must equal $\mathbf Q$. A rational algebraic unit is $\pm1$, whereas $\epsilon^{-r}$ is strictly between zero and one. This is impossible.

Choose the principal logarithm of $z$, and choose an odd integer $b$, with $|b|\le m+1$, such that
$$
                \Lambda=m\log z-b\log(-1),\qquad |\Lambda|\le\pi.
$$
Here $\log(-1)=\pi i$. The previous paragraph makes $\Lambda$ nonzero. Both logarithms have modulus at most $\pi$, and
$$
                       |1+z^m|=|1-e^\Lambda|
                                    \ge 2|\Lambda|/\pi.          \tag{8}
$$
The two-logarithm theorem of Baker and Wüstholz, with degree at most six and with (7), gives an absolute effective $C$ such that
$$
                    \log|\Lambda|
                         \ge-C(1+R)\log(2m+2).                   \tag{9}
$$
For precision, the theorem bounds a nonzero integral linear form in two logarithms by the product of their modified logarithmic heights and the logarithmic height of its coefficients. The first modified height is $O(1+R)$ by (7), the second is absolute, and the coefficient height is at most $\log(2m+2)$.

Combining (6), (8) and (9) yields
$$
                  mR/2\le C'(1+R)\log(2m+2).
$$
By (4), the quotient $(1+R)/R$ is absolutely bounded. It follows that
$$
                              m\le M_0                           \tag{10}
$$
for an effective absolute $M_0$. Indeed $m/\log(2m+2)$ tends to infinity. Together with (5), this proves the exponent assertion in (1).

## 4. The exact comparison with the regulator

The fixed coprime homogeneous pair
$$
                    [\,256(V-U)^3:U^2V\,]
$$
defines a degree-three map on $\mathbf P^1$. The usual height estimate for a fixed morphism gives
$$
                          h(J)=3h(t)+O(1),
$$
with an absolute effective constant. The unit $\epsilon$ has one conjugate of modulus greater than one and two of modulus less than one, so $h(\epsilon)=R/3$. Heights of integer powers therefore give
$$
                              h(J)=|m|R+O(1).
$$
This proves all of (1). In particular, sufficiently large $h(J)$ forces $m>0$, and then $R$ and $h(J)$ are comparable with absolute constants.

For each fixed field $F$ of the indicated signature and dyadic type, there are at most $2\lfloor M_0\rfloor$ possible values of this real modular unit, and hence an absolute bounded number of such integral invariants $J$. The fields remain free to vary.

## 5. The actual order-p pairing

Let $L$ be the $S_3$ closure of $F$, and let $P_0,P_1,P_2$ denote the points corresponding to the three binary lines on
$$
                       Y=X_{\mathrm{ns}}^+(p)\times_{X(1)}X_0(2).
$$
Use the normalization of
[the binary detection theorem](R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient.md), so
$$
             D=\operatorname{div}(t)/p
$$
is the rational order-$p$ cuspidal class. Let $\iota$ be the transposition fixing $P_0$ and interchanging $P_1,P_2$. Since $t_0t_1t_2=1$, the $F$-rational standard divisor
$$
                         Z=(1+\iota)(P_0-P_1)
                             =2P_0-P_1-P_2
$$
has exact value
$$
                             t(Z)=t_0^3=\epsilon^{3m}.            \tag{11}
$$

For $p>3M_0$, this unit is not a $p$th power in $F$. A $p$th root of an ordinary unit has valuation zero everywhere, so lies in the unit group, where the exponent $3m$ would have to be divisible by $p$. The restriction to $L$ stays nonzero, since $[L:F]=2$ and norm composed with restriction multiplies a Kummer class by two.

Thus (11) gives an actual nonzero pairing with $D$. It is independent of the divisibility of $h_F$ by $p$. The binary detection theorem consequently applies to this particular original divisor and gives a fundamental Eisenstein quotient containing its nonzero standard component.

## 6. Class numbers and the remaining comparison

The unique dyadic ideal class has order dividing three. In fact $(2)=\mathfrak q^e$ with $e\in\{1,3\}$. Thus for $p>3$
$$
       \operatorname{Cl}(F)[p]
           \simeq\operatorname{Cl}(\mathcal O_F[1/2])[p].          \tag{12}
$$
The localization used in
[the rank bound](R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds.md)
therefore does not remove the varying $p$-class-group obstruction in this case.

Writing $\Delta=|D_F|$, the analytic class-number formula and the fixed-degree residue upper bound give
$$
                         h_F R\ll\sqrt\Delta\,\log^2(2\Delta).
$$
Together with (1), for sufficiently large $h(J)$ this yields
$$
                    h_F h(J)\ll\sqrt\Delta\,\log^2(2\Delta).       \tag{13}
$$
This is an additional uniform constraint on the actual field. It is compatible with growing $\Delta$.

The explicit CM divisor constructed in
[the variable cubic CM theorem](R2119-a-cm-divisor-detected-by-the-fundamental-unit-of-a-variable-cubic-field.md)
has unit value $\pm\epsilon^{\pm12e_0w_ch_F}$, with $p\nmid e_0$. Equations (1) and (11) identify the original unit exponent in the same unit group. They do not by themselves put the two divisors in a common characteristic-zero Hecke constituent, or give a lower bound for the canonical height of a CM point. A Kummer value is defined modulo $p$th powers, and the height of its displayed representative cannot be substituted for a Néron–Tate height.

## Sources

* A. Baker and G. Wüstholz, *Logarithmic forms and group varieties* (1993), Journal für die reine und angewandte Mathematik 442, 19–62, the main lower bound for linear forms in logarithms. [Published paper](https://doi.org/10.1515/crll.1993.442.19).
* S. Louboutin, *Explicit Upper Bounds for Residues of Dedekind Zeta Functions and Values of L-Functions at s = 1, and Explicit Lower Bounds for Relative Class Numbers of CM-Fields* (2001), Canadian Journal of Mathematics 53, 1194–1222, Theorem 1(1). [Published paper](https://doi.org/10.4153/CJM-2001-045-5).
