# The étale cover for the native sigma germ and one marked residue for the ordinary test

Work at a sufficiently large ordinary $p=6k+1$, with $r=p-1$, on $E_1:y^2=x^3+1$ with $\omega=dx/(2y)$ and $D_E=d/\omega$. The arithmetic target remains $E_{225}$. Keep the fixed degree $d=90$, the polynomial $P_{225}$, $P(t)=t^{15}P_{225}(1/t)$, and all the old marks of [the two ordinary Taylor coefficients](2026-12-10-two-ordinary-taylor-coefficients-of-the-native-unary-section-and-a-test-with-denominators-prime-to-the-study-prime.md). Set $t=w^6$, where $w=x^{-1/2}$ is the parameter with leading term $z$ for the additive Néron coordinate $z$. Use $D(t)=(1+t)^{-1/2}=\sum d_i t^i$, $V(t)=z/w$, $L(t)=\sigma(z)/w$ and $C(t)=P(t)L(t)^dD(t)$. Put $H=d_k\in\mathbf F_p^\times$. This is the Hasse invariant on the **coordinate** curve $E_1$.

The original ordinary test is the following residue-field element. Write $V_0=V-d_k t^k/p$. Then
$$
 l_k=[t^k]C\log V_0,\qquad
 y_p=[t^{2k}]CV_0-Hl_k\pmod p.                                    \tag{1}
$$
All entries used on the right are integral. Rank two implies $C_k=[t^k]C=0\bmod p$ at every prime under consideration. A nonzero $y_p$ implies finiteness of the entire usual $p$-primary group. On the fixed splitting set of [the third-weight comparison](2026-12-10-the-third-ordinary-weight-and-the-exact-sign-of-the-original-residue-test.md), $y_p=d_k(C_k/p-l_k)\bmod p$. We give a geometric formula for (1) at one of the fixed points above $E_1[2]\setminus\{O\}$, including the entire trace of the division section. We also compute the Cartier image obstructing direct global integration of the differential for $l_k$.

## The Artin–Schreier equation and its normalized division function

In this section all curves and differentials are reduced modulo $p$. The restricted Lie algebra of the ordinary elliptic curve satisfies $D_E^p=H D_E$. Indeed the $p$th iterate is invariant and its scalar is the Hasse invariant, equivalently the Cartier coefficient of $\omega$. Expanding $\omega=D(w^6)\,dw$ gives that coefficient $d_k$. On $E_1$ one has
$$
                            D_E^{p-1}x=Hx.                           \tag{2}
$$
The difference is killed by $D_E$ and hence is a $p$th power over the perfect constant field. Its only possible pole is $O$ and has order at most $p+1$. Its $p$th root can consequently have at most a single simple pole, hence is constant. Under a sixth-root rotation the difference has weight $-2$ since $p\equiv1\bmod6$, so the constant is zero.

Define a cover of $E_1$ by
$$
                    h^p-Hh=D_E^{p-2}x.                              \tag{3}
$$
Its degree is $p$ and it is geometrically connected and étale. Here are the local details. The only possible pole on the right is $O$. Its leading coefficient in degree $-p$ is $1$, from differentiating $w^{-2}$ $p-2$ times, since $dz/dw$ has constant one. By (2) its differential is $Hx\omega$. The whole polar part is thus $w^{-p}-H w^{-1}$; differentiating detects every negative degree in this range except $-p$. Replacing $h$ locally by $h-1/w$ removes the pole and the polynomial has nonzero derivative $-H$. Its constant term in the reduced right side is zero by the nontrivial rotation weight $-1$. Take the point $O'$ above $O$ with residual value $h-1/w=0$. Over an algebraic closure the groups of translations of (3) have prime order. A disconnected cover would admit a rational root on the base, with a single simple pole at $O$, which cannot occur. The smooth pointed cover is an elliptic curve $E'$ and the covering map is an isogeny. The unique connected pointed étale cover of this degree in characteristic $p$ is the separable Verschiebung $V_E:E^{(p)}_1\to E_1$: the dual of an étale isogeny of degree $p$ has connected kernel and factors through the relative Frobenius. The pointed identification descends from the algebraic closure. The automorphism $[\epsilon]$, $\epsilon\in\mu_6$, lifts by $h\mapsto\epsilon^{-1}h$ and fixes $O'$.

Let $\psi$ be a rational function on $E'$ of divisor $\ker V_E-p[O']$, normalized by its leading coefficient at $O'$. Such a function exists because the sum of the points of the odd cyclic kernel is zero. It is the division function for this isogeny. Its logarithmic differential satisfies
$$
                        d\log\psi=h\,V_E^*\omega.                    \tag{4}
$$
Both sides have only simple poles at the kernel points with residue one, including $O'$ where the order $1-p$ reduces to one. The right side has this residue since the local principal part of $h$ is $1/w$. The difference is holomorphic and invariant under $\mu_6$, whereas the invariant differential on $E'$ has rotation weight one. This proves (4). Differentiating (3) also gives $dh=-V_E^*(x\omega)$.

Put $\tau=-x/y$ on the base, so $\tau=w/\sqrt{1+w^6}$ at the marked positive branch. In a local inverse of $V_E$ above $O$ put $s_*=c\,\tau^p\psi$, with $c$ fixed by $s_*/w=1$ at $O'$. A pullback notation on $\tau$ is suppressed. Then
$$
                \sigma(z(w))/w\ \equiv\ s_*/w
                         \pmod {w^{2p-1}}                            \tag{5}
$$
as a comparison of integral Taylor coefficients reduced in characteristic $p$. To see this, $w\zeta(z(w))=-\sum_{j\ge0} d_jw^{6j}/(6j-1)$ is integral through this range and several further terms; its first possible bad denominator has $6j-1=5p$. Its reduced derivative satisfies $d\zeta=-x\omega$. The difference from the germ $h$ has derivative zero through the needed range and rotation weight $-1$. Once the polar terms have canceled it could first contain a positive $p$-multiple exponent only at $5p$. Similarly the original $L=\sigma/w$ is integral through the required range by its logarithmic differential in the local variable $w^6$, in degrees strictly less than $p$ in that variable. By (4) the logarithmic derivatives of $\sigma$ and $s_*$ agree in the indicated window. Their quotient has constant one and rotation weight zero. A positive $p$-multiple exponent of that weight first occurs at $6p$. These facts prove (5) with the stated precision; no comparison of an infinite characteristic-$p$ sigma series is required.

## A rational replacement for the logarithm and the six fixed points

Use the smooth projective curve $Y^2=1+w^6$ and its map to $E_1$ given by $x=w^{-2},\,y=-Yw^{-3}$. On the positive branch $\omega=dw/Y$. On this genus-two curve define
$$
 B=Y^{-p}\sum_{\substack{0\le j\le3k\\j\ne k}}
                   \binom{3k}{j}\frac{w^{6j}}{6j+1},\qquad Z_*=wB.
                                                                         \tag{6}
$$
All displayed denominators are nonzero in the residue field. Direct differentiation gives
$$
                 d Z_*=\omega-HY^{-p}w^{p-1}dw .
$$
Indeed $Y^{p-1}=(1+w^6)^{3k}$. At $w=0,Y=1$, the factor $Y^{-p}$ is $1+O(w^{6p})$. It follows that $B$ agrees with the required part of $V_0$ through degree $2k$ in $w^6$. In particular $B=1+O(w^6)$ there. Put
$$
 J(B)=\sum_{i=1}^k\frac{(-1)^{i-1}}i(B-1)^i,\qquad
       e_+=(1+Y^p)/2 .
$$
These are global rational functions. Pull them back to the fiber product of the genus-two curve with $V_E:E'\to E_1$. This fiber product is connected since the two cover degrees $2,p$ are coprime and the second is geometrically Galois. Write
$$
 C_*=\frac{P(w^6)}{Y}\left(\frac{c\tau^p\psi}{w}\right)^d,\qquad
 \Xi=e_+ C_*\left(Bw^{-2r}-H J(B)w^{-r}\right)\frac{dw}{w}.        \tag{7}
$$
At $(O',Y=1)$ the residue of (7) is exactly $y_p$ by (1), (5) and (6). The factor $e_+$ equals $1+O(w^{6p})$ there. Over $(O',Y=-1)$ it vanishes to order at least $6p$; $B,J(B),C_*$ are regular there. At all other points above $w=0$, $\psi$ has a simple zero, so $(c\tau^p\psi)/w$ has order $p$. They have zero residue as well.

There are no poles above the points at infinity of the genus-two curve. There $w$ has a simple pole, $Y$ has a pole of order three, $\tau=-x/y$ a zero of order two, and $\psi$ is regular. The function $P(w^6)$ has pole order at most $84$; its pole and the possible order $3p$ of $e_+$ are absorbed by $(\tau^p/w)^d$. The function $B$ is regular there by (6). At finite points with $wY\ne0$ all factors are regular. The remaining possible poles therefore lie only above the six points $Y=0,\ w^6=-1$. Rotation of $w$ by $\mu_6$ with $Y$ fixed permutes them transitively. The differential (7) is invariant, using the lifted action on $E'$ and the scalar action on the normalized $\psi$ (of weight $1-p$). After taking the whole trace to the genus-two curve the six residues are equal. For any one of the six geometric points $W$, the residue theorem gives
$$
                      y_p=-6\,\operatorname{res}_{W}
                                  \operatorname{Tr}_{V_E}\Xi.        \tag{8}
$$
The trace in (8) is the trace after the separable base change. All its factors except $\psi^d$ come from the genus-two base. Thus it is given by replacing $\psi^d$ by $\operatorname{Tr}_{V_E}(\psi^d)$. This last function is a polynomial in $x^3$ of exact degree $15(p-1)$: its only pole is $O$, at which just the $O'$ summand has a pole of order $90(p-1)$, and it is $\mu_6$-invariant. This preserves the contributions of all $p$ sheets at the marked point. The location of the residue is fixed even though the degree of this polynomial grows.

For a local simplification at the six points one may use $Z_*-\xi(w/Y)^p$ in place of $Z_*$, replacing $B$ accordingly. The scalar that removes the highest $Y^{-p}$ pole is
$$
                      \xi=\frac H6\sum_{i=1}^{3k}i^{-1}.
$$
At $w^6=-1$ the numerator of $B Y^p$ is $(-1)^kH(H_k-H_{2k})/6$, with $H_j=\sum_{i=1}^j1/i$. This follows by taking the finite part of $(3k)!/\prod_{j=0}^{3k}(X+j)$ at $X=-k$. Pairing odd denominators below $2k$ with their even complements modulo $p=6k+1$ gives $H_k-H_{2k}=H_{3k}$. Since $w^{p-1}=(-1)^k$ at each mark, the stated replacement removes the leading term. At $w=0,Y=1$ it changes $B$ first by $-\xi w^r$. Its change in the first residue of (1) is $-\xi C_k=0$ and the logarithmic change at degree $k$ is killed by $C_0=0$. Thus (8) holds with this choice too.

## The full Cartier image of the local logarithmic obstruction

Consider the global rational differential $\Lambda=C_*dw/w^p$ on the fiber product. Its residue at $(O',Y=1)$ is $C_k=0$. Its full Cartier image is nonzero. To prove this, use the good CM lift of $E_1$ at the chosen split place. Take the generator $\pi$ of the connected CM prime inducing relative Frobenius on reduction, so $[\bar\pi]$ induces the dual isogeny. Use $L_d=\mathcal O(d[O])$ with its symmetric rigidification. Both pullbacks have the common line $L_d^p$. Form
$$
 A_\pi=\operatorname{Tr}_{[\pi]}\,[\bar\pi]^*,\qquad
 A_{\bar\pi}=\operatorname{Tr}_{[\bar\pi]}\,[\pi]^*
                 \quad\text{on }H^0(E_1,L_d).
$$
The rational-section conventions in the pullbacks use the division function to the $d$th power. These are the rigidified line identifications. In characteristic zero
$$
                       A_\pi A_{\bar\pi}=p\,\mathrm{Id}.              \tag{9}
$$
After pullback by $[\pi]$ the expression is the double sum of translations $T_aT_b[\pi]^*s$ with $a\in E[\pi]$, $b\in E[\bar\pi]$ in $L_d^p$. The descent lift of $a$ fixes $[\pi]^*s$. Commuting the lifts gives the commutator pairing on the two complementary cyclic groups of order $p$. It is perfect since $p\nmid d$. Thus the sum on $a$ kills each $b\ne0$ and gives $p[\pi]^*s$ for $b=0$, proving (9). The two line identifications here are the same in composing the traces and in commuting the lifts; the unique symmetric rigidifications fix their common scale.

The operator $A_\pi/\pi$ is integral. Under the invariant differentials its trace is the finite-flat trace on relative dualizing differentials, since $[\pi]^*\omega=\pi\omega$; the assertion also holds for the line twist by the projection formula. $A_{\bar\pi}$ is integral as an ordinary section trace. Hence the composite after division by $\pi$ is the unit $\bar\pi$ times the identity. The reduction of $A_\pi/\pi$ is an isomorphism, and its connected trace on differentials is Frobenius trace, or Cartier in the perfect residue-field convention.

More explicitly,
$$
       \Lambda=c^d\left(\frac{\tau^d}{w}\right)^p
              \psi^d\,V_E^*\big(P_{225}(x^3)\omega\big).            \tag{10}
$$
On the base-change curve the absolute Cartier commutes with separable differential pullback. The Cartier image of the last factors in (10), regarded with the line $L_d$, is the image of the nonzero section $P_{225}(x^3)$ under the just established isomorphism, up to the nonzero constant from the normalization of $\psi$ and the two invariant differentials. The extra factor lifts out of Cartier as $c^{d/p}\tau^d/w$. Thus $\operatorname{Cart}(\Lambda)\ne0$. A global primitive of $\Lambda$ itself does not exist on this cover.

There is an exact compensated version that gives a genuine $d\log$ calculation of $l_k$. Use $w$ as a separating variable in the function field of the fiber product over the perfect residue field. Write uniquely
$$
    \Lambda=\sum_{j=0}^{p-1} a_j^p w^j\,dw,\quad
    R=\sum_{j=0}^{p-2}a_j^p\,w^{j+1}/(j+1),\quad
    \Lambda=dR+a_{p-1}^p w^{p-1}dw .
$$
Here $a_{p-1}dw=\operatorname{Cart}(\Lambda)$ is the actual nonzero correction of (10). At the positive marked origin the exponents of $\Lambda$ are $6i-p$ in the critical window. The $-1$ coefficient is zero and there are no earlier terms with exponent $-1\bmod p$. It follows that the correction term is regular there. The chosen $R$ has pole order at most $p-1$ there: its local expansion integrates each unblocked exponent separately without adding any exponent divisible by $p$. The polynomial $J(B)$ agrees with the logarithmic primitive to the required order, since $(B-1)^k$ has order at least $p-1$. Multiplying its differential by $R$ therefore has the same residue as multiplying $dB/B$ by $R$: explicitly $dJ(B)-dB/B$ has order at least $(p-1)+5$. Integration by parts in the local parameter gives the exact equality
$$
                  l_k=-\operatorname{res}_{(O',Y=1)} R\,dB/B.
                                                                        \tag{11}
$$
A global residue evaluation with (11) must include zeros and poles of $B$ as well as poles of $R$. In contrast (8) keeps a polynomial $J(B)$ and locates the whole native test at one complete trace above a nonzero two-torsion mark. Neither the nonzero Cartier image nor the leading pole of its division trace determines this remaining residue as $p$ varies. Nonvanishing for infinitely many primes remains open.
