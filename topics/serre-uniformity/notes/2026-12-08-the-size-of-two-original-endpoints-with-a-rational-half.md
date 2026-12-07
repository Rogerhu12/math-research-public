# The size of two original endpoints with a rational half

Let $u,v$ be distinct coprime positive squares prime to $6$. Put $H=\max(u,v)$, $S=u^2-v^2$, $D=u^2+v^2$, and consider the points $P_+=(S,2vS)$ and $P_-=(-S,2uS)$ on $y^2=x^3-3S^2x+2S^2D$. Use $\log^+t=\max(1,\log t)$ and iterates of this function. If either point has a rational half, there is an effective absolute constant $C$ such that
$$
 \left|\log\frac uv\right|+\log\frac{H}{|u-v|}
       \le C\,(\log^+\log^+ H)(\log^+\log^+\log^+ H)^4 .          \tag{1}
$$
There is also an absolute constant $C_0$ such that
$$
         \max\{2^{v_2(S)},3^{v_3(S)}\}\le C_0(\log(2H))^{3/2}.    \tag{2}
$$
Both bounds are uniform in the odd prime factors and valuations of the endpoints and contacts. For (2) only the fixed curve's formal groups at $2$ and $3$ are needed.

## The fixed rational function

Set $E:Y^2=X^3+3X$, $G=(1,2)$, $T_0=(0,0)$. For a half of $P_-$ the [fixed-generator calculation](2026-12-08-simultaneous-order-lifting-at-the-poles-of-an-original-half-point.md) gives a rational point $Q=mG+\tau$ with $\tau=O$ or $T_0$. On the open coordinate chart,
$$
 \lambda=\frac{Y-2}{1-X},\qquad
 f(Q)=\frac{2X-\lambda^2+1}{\lambda^2-3}=\sqrt{v/u}.
$$
Indeed the two points of the line through $G$ with this slope parameter have $X$-coordinates $(\lambda^2-1\pm y)/2$ with $y^2=\lambda^4-6\lambda^2-16\lambda-15$. Fix the choice $y=(\lambda^2-3)\sqrt{v/u}$. The earlier height estimate gives $(2m+1)^2<6\log v+27$. For a half of $P_+$ the endpoints are switched and the same height estimate with $H$ applies. The function $f$ extends uniquely to a rational function on the smooth curve. Its values $0,\infty,1,-1$ are excluded on the inputs. The finitely many special points outside the coordinate chart, when they have a finite positive value different from $1$, are absorbed into the absolute constants.

Put $t=(f-1)/(f+1)$. One has an identity of rational functions
$$
              t(Q)=\frac{1-X(Q+G)}{X(Q)-1}.                      \tag{3}
$$
In fact the third intersection on the line is $-Q-G$, with abscissa $\lambda^2-1-X$. Since $X-1$ has divisor $(G)+(-G)-2(O)$, identity (3) gives
$$
                 \operatorname{div}(t)=3(O)+(-2G)-3(-G)-(G).      \tag{4}
$$
This proves in particular that $f$ is nonconstant and determines all the points at which the relative square roots are close to $1$ or $-1$.

## The real place

We use the published [S. David, *Minorations de formes linéaires de logarithmes elliptiques*, Mém. SMF 62 (1995), Théorème 2.1, pp. 9–10](https://smf.emath.fr/system/files/filepdf/MSMF_1995_2_62__1_0.pdf). Its nonzero lower bound, with fixed curves, parameters $E,D,V_j$, and $k$ fixed elliptic logarithms, has coefficient-size dependence
$$
                   -C_1\log B\,(\log^+\log B)^{k+1}.              \tag{5}
$$
Here $D$ is the fixed field degree in David's notation. The hypotheses allow a logarithm at a lattice period, representing the algebraic point $O$. For the fixed Weierstrass coefficients and fixed logarithms one may take David's parameter $E=\exp(1)$ and choose each $V_j$ sufficiently large in his conditions (1)–(4). The variables below are integer coefficients, with logarithmic heights at most $\log B$ after increasing a fixed lower limit for $B$.

For each of the three functions $f,1/f,1/(f-1)$ there are finitely many algebraic poles. Only the real poles can be approached by the real points $Q$. The group $E(\mathbf R)$ is connected since $X^3+3X$ has one real root. Fix a real pole $Z$ and the possible $\tau$. The distance from $mG+\tau$ to $Z$ in the real period coordinate is the absolute value of a reduced expression
$$
                   m u_G+u_{\tau-Z}+n\omega_{\mathbf R}.
$$
All three logarithms are fixed and the bound on a reduced real logarithm gives $|n|\ll |m|+1$. This expression is nonzero when $Q\ne Z$. Apply (5) with $k\le3$ and $B\asymp |m|+2$, increasing the implied constants for the finitely many poles and torsion choices. This uses only the actual algebraic points and the real period. In a neighborhood of a pole of order $s$ the rational function is bounded above by a constant times the real distance to the power $-s$. Away from these neighborhoods it is bounded by compactness. Thus for each of the three functions $\varphi$,
$$
     \log^+|\varphi(Q)|\ll\log^+(|m|+2)(\log^+\log^+(|m|+2))^4 .
$$
The constants are effective from David's theorem and the fixed functions. Local expansion in the period coordinate, or real algebraic charts and the nonsingular invariant differential, gives effective comparison constants on these finitely many fixed arcs.

Write $r=f(Q)>0$. Then $|\log(u/v)|=2|\log r|$. If $1/2\le r\le2$, $\max(1,r^2)/|1-r^2|\ll 1/|1-r|$; outside this interval that ratio is bounded. Substituting $m^2\ll\log(2H)$ proves (1).

## The fixed places two and three

At each $\ell=2,3$ the only places with unbounded $|v_\ell(t(Q))|$ occur on small neighborhoods of the four rational points in (4). Take a formal-group parameter $z=-X/Y$ after translating the center $Z=n_0G$ to $O$. The function $t$ is a unit times $z^j$ there, with $j$ equal to the signed multiplicity from (4); the valuation of the unit is constant after shrinking the neighborhood. The complement is compact and $t$ has bounded valuation on it. Choose once for each $\ell$ a positive integer $M_\ell$ with $M_\ell G$ in a ball where the formal logarithm is an isometry. These balls can all be taken inside that same formal neighborhood. For $Q-Z$ in such a ball, apply the formal logarithm to the group identity
$$
          [2M_\ell](Q-Z)=[2(m-n_0)](M_\ell G).
$$
If $m=n_0$ then $Q-Z$ is torsion and, in a sufficiently deep torsion-free ball, zero; the latter is excluded by the endpoint hypotheses. Otherwise this equality gives
$$
                 v_\ell(z(Q-Z))=v_\ell(m-n_0)+O_\ell(1).
$$
Using $|j|\le3$, we obtain $|v_\ell(t(Q))|\le3\log_\ell(|m|+3)+O_\ell(1)$. The constants can also be computed using the group law at the two fixed primes and finite residue disks. For $A=\sqrt u,B=\sqrt v$ both odd and prime to $3$, $(B-A)/(B+A)$ is $t$ up to a sign under the switch of endpoints. One of $A-B,A+B$ has $2$-adic valuation one, and $A^2+B^2$ also has valuation one. Exactly one of $A-B,A+B$ is divisible by $3$, whereas $A^2+B^2$ is a $3$-adic unit. Hence
$$
                 v_2(S)=3+|v_2(t)|,\qquad v_3(S)=|v_3(t)|.
$$
Exponentiation of the preceding bounds proves (2).

## Consequences at an isolated first prime

Suppose $u=a^{2P},v=b^{2P}$ for an odd prime power $P=p^h$. If $|\log(a/b)|\ge c>0$, a rational half requires, for $P$ sufficiently large in terms of $c$,
$$
                   \log\log H\gg_c\frac{P}{(\log P)^4}.            \tag{6}
$$
Indeed $2cP$ bounds the left side of (1) from below. If $\log\log H<P$, replace the third logarithm there by $\log P$; the opposite case already implies (6). For any $\eta>0$, both halves are therefore excluded, for sufficiently large $P$, throughout the range $|\log(a/b)|\ge c$ and $\log\log H\le P/(\log P)^{4+\eta}$. This includes arbitrarily varying pole and contact support. If $v_2(S)\ge8$ and $F_C=\mathbf Q\sqrt[3]{(u+v)/(u-v)}$ is cubic, this exclusion gives $4\mid h(F_C)$ by the individual unramified classes and their nonsquare product. At $v_2(S)\ge9$ the matched two-division case gives two independent classes in the genuine rational two-Selmer group of the three-kernel CM target.

For an actual non-CM negative-square exceptional point with $K=k=\mathbf Q(\sqrt{-3})$ and genuine $S_3$ two-division, the original denominator is $(uv)^2$. The explicit one-system denominator threshold for a missing two-neighbor augmentation in any matched high principal-series or depth-zero cuspidal system of order $>4$ gives $\log H\ll p^2\log p$. The exponent estimate (1) and the finite-place bound (2) then require, if either half exists,
$$
       |\log(a/b)|\ll \frac{\log p\,(\log^+\log p)^4}{P},\qquad
       \max\{2^{v_2(S)},3^{v_3(S)}\}\ll p^3(\log p)^{3/2}.         \tag{7}
$$
The bounds use the Rank inequalities over the genuine cubic field, including on the first layer $P=p$. A half outside (7) forces the stated new ranks throughout these packets, with no assumption on the lift of the fixed point at $p$. The relevant finite-place bounds and their numerical constants are in the [principal-series result](../results/R2111-original-two-isogeny-packets-over-the-true-cubic-field.md) and the [cuspidal result](2026-12-07-the-norm-circle-at-a-pole-and-the-entire-cuspidal-two-neighbor-packet.md).
