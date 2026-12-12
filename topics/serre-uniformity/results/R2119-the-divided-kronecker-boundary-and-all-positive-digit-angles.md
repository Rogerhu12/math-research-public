# The missing Cartier–Kronecker boundary by a torsion-pole kernel

Use [R1763, §§1–2](R1763-original-supersingular-Cartier-Kronecker-moments-and-four-marked-CM-Hasse-digits.md), on a good supersingular short lift over $\mathbf Z_p$, $p>37$. Work over the residue field $\mathbf F_p$ and use the notation there:
$$
  X=x(z)=z^{-2}+\sum_{w\ge4}(w-1)G_w z^{w-2},\qquad
  D=d/\omega,\qquad P=-D^{p-2}x/\beta,\qquad
  Z=P+\beta^{-1}\Xi^p.
$$
Here $Z$ agrees with the true formal logarithm in degrees below $p^2$ on reduction, $dZ=\bar\omega$ and $\Xi$ has the low Laurent slots of $\zeta(z)+\widehat\theta z$ below degree $p$. Write
$$
  K_{r,s}=[z^r u^s]\,e^{\widehat\theta zu}\Theta(z,u),
       \qquad \Theta(z,u)=\frac{\sigma(z+u)}{\sigma(z)\sigma(u)} .
$$
These coefficients are symmetric over characteristic zero.

**Theorem (proved).** For every odd $3\le b\le p-2$ the following coefficients are integral and satisfy
$$
 \boxed{\displaystyle
        \bar G_{1+bp}=\bar K_{b,p-1}
           =\bar K_{p-1,b}=-\frac{\beta^b}{b!}\bar G_{p^2-b}.}      \tag{1}
$$
In particular the first expression on the left means the reduction of the actual quotient $X_{bp-1}/(bp)$. Its reduction cannot be read from $X_{bp-1}\bmod p$ alone. The assertion supplies the missing $q=p$ boundary in (6) of R1763, together with the transposed $n=p-1$ range actually paired with it. It makes no assertion at $b=1$.

As a consequence, all the conclusions on the local image, simultaneous global primitivity for integral sources, and vanishing of Hilbert symbols in [the interior result](R2119-the-full-interior-rectangle-of-tate-dual-local-coordinate-ratios.md) extend to **all** even exponents whose two base-$p$ digits are in $[1,p-1]$, excluding the trivial and cyclotomic characters. Use $G_m$ in place of $X_{m-2}$ in the nonvanishing test, with the indicated division performed in characteristic zero.

## 1. An auxiliary function with simple torsion poles

Take an integer $2\le a<p$ generating $\mathbf F_p^\times$ modulo $p$ and put
$$
                    f(z)=\zeta(az)-a\zeta(z).
$$
It is rational on the curve, since it is a sum of chord slopes in the zeta addition law, using the tangent for the first term. It has simple poles only at $E[a]$, with residue $1/a$ in the translated logarithmic coordinate at every nonzero $T\in E[a]$ and $1/a-a$ at zero. Here and below residues refer to multiplication by $\omega$. The chord formulas reduce at the generic point on the good fibre, so there is no vertical pole. Since $E[a]$ is étale, the horizontal divisor bound extends over the smooth model by normality. Thus the same poles and residues apply on reduction.

In characteristic $p$ the function $D^{p-1}f+f^p$ has no poles. Indeed a simple pole of residue $r$ in the translated truncated logarithm contributes $-r z^{-p}$ and $r^p z^{-p}$, respectively. The residues lie in $\mathbf F_p$, and the function is odd, so it vanishes. Since $Df=-a x([a]P_0)+a x(P_0)$, with $P_0$ a variable point, this gives
$$
       (D^{p-2}x)([a]P_0)-a(D^{p-2}x)(P_0)=f(P_0)^p,\qquad
       P([a]P_0)-aP(P_0)=-\beta^{-1}f(P_0)^p.                       \tag{2}
$$
For $T\ne O$ in $E[a]$ let $d_T$ denote the constant term of $f$ at $T$ in the translated odd coordinate. The constant term of $P([a]P_0)$ there vanishes by oddness. Hence
$$
                         d_T^p=a\beta P(T).                        \tag{3}
$$

## 2. The integral torsion-pole kernel

Define over characteristic zero
$$
              H(z,u)=e^{-\zeta(z)u}
                     \big(\Theta(az,u/a)-a\Theta(z,u)\big),
                   \qquad H_j=j![u^j]H .
$$
The poles $a/u$ cancel and $H_0=f$. These coefficients are elliptic in $z$ by the common quasi-period and are rational on the chosen model. In fact with
$$
        B(z,u)=\sum_{r\ge2}
               \left(\frac{G_r}{r}-\frac{D^{r-2}x(z)}{r!}\right)u^r
$$
and $G_2=0$ they come from the identity
$$
         H(z,u)=\frac{a}{u}\left(
             \exp\big(f(z)u/a+B(az,u/a)\big)-\exp(B(z,u))\right).
$$
All $G_r$ for $2\le r<p$ are integral on this lift by the integral truncated logarithm and $G_p=0$. Thus $H_j$ is integral at the generic point of the good model for $0\le j<p-1$. For $j=p-1$, the only possibly nonintegral part, after multiplication by $p$, reduces to
$$
            a\left(\frac{f^p}{a^p}
                -\frac{(D^{p-2}x)([a]P_0)}{a^p}
                +(D^{p-2}x)(P_0)\right)=0
$$
by (2). This proves integrality through $p-1$.

The only possible poles outside the origin are simple at the nonzero $a$-torsion. In characteristic zero at such a $T$ the residue of $H(z,u)$ in $z$ is
$$
                          a^{-1}\exp(d_T u/a)
$$
with $d_T$ taken first over the lift. Indeed for a complex coordinate $z_T$ with $a z_T$ a period, the quasi-period multiplier in $\Theta(az,u/a)$ is $\exp(\eta(a z_T)u/a)$ and $d_T=\eta(a z_T)-a\zeta(z_T)$. This equality of algebraic Laurent coefficients also follows after embedding the field of definition of the equation and torsion points into $\mathbf C$. The coefficients and translated local coordinates are integral at the required orders for the residues. Normality and the étaleness of the pole divisor again allow reduction with this pole bound. In particular
$$
                   \operatorname{res}_T(\bar H_j\bar\omega)
                              =a^{-1}(d_T/a)^j.                     \tag{4}
$$

## 3. Comparison with Cartier

Write $C$ for the absolute Cartier operator, and form
$$
   A_j^f=\beta^{j/p} C(P^j f\bar\omega)/\bar\omega,\qquad
   L_q^f=\beta^{q/p} C(Z^q f\bar\omega)/\bar\omega
           =\sum_{j=0}^q\binom qj\Xi^{q-j} A_j^f .
$$
The $A_j^f$ are rational functions. Outside $O$ they have only possible simple poles at the nonzero $a$-torsion, with residues $a^{-1}(\beta P(T))^{j/p}$. These coincide with (4) by (3). At $O$, $L_q^f$ is regular for $q\ge1$, and $A_0^f=\bar f$ by the simple residues at every pole and oddness.

As in R1763 compare $L_q^f$ with $\sum_{j=0}^q\binom qj\Xi^{q-j}\bar H_j$. Before reduction the corresponding expression with $\zeta+\widehat\theta z$ in place of $\Xi$ is
$$
           q![u^q]\, e^{\widehat\theta zu}
                 \big(\Theta(az,u/a)-a\Theta(z,u)\big).               \tag{5}
$$
This has at most a simple pole at $z=0$ for $q=0$ and is regular there for $q\ge1$. For precision, first take an integral Laurent lift of $\Xi$ agreeing literally with $\zeta+\widehat\theta z$ below degree $p$. In characteristic zero its discrepancy has order at least $p$. Expanding in this discrepancy and using the pole bound on all the lower kernels (5) shows that the comparison is exact through degree $p-2$. The lifted expression using the $H_j$ has integral Laurent coefficients because the pole bounds at the origin extend over the good model as above. Thus all needed slots of (5) are integral. This avoids reducing a high, potentially nonintegral coefficient of $\zeta$.

It follows by induction that
$$
                            A_j^f=\bar H_j\quad(0\le j\le p-1).
$$
Indeed if the two lists agree below $j$, the difference at $j$ is regular at $O$ by the two Appell expressions, and regular everywhere else by the residues. It is constant. For even $j$ it is odd and therefore zero. For odd $j$ one has $j+1\le p-1$. A nonzero constant would require the difference at $j+1$ to have a simple pole at $O$ with nonzero coefficient, since $\Xi$ has leading term $z^{-1}$ and $(j+1)$ is a unit. There are no other poles by (4), contradicting $L(O)$ consisting of constants.

## 4. Reading the two boundary coefficients

Take $q=p-1$ and read the $Z^b$ coefficient. By Cartier, on the $\mathbf F_p$-model the left side is $[Z^{bp}]f$, since $\beta^{p-1}=1$. The coefficient is computed by the true Laurent series $f(z)$ in the lift, because the logarithm comparison extends before degree $p^2$ and the pole of $f$ has order only one. In particular it equals the reduction of
$$
                        -(a^{bp}-a)G_{1+bp}.
$$
This proves integrality of $G_{1+bp}$ as $a^b-a\ne0$ modulo $p$. On the right side (5) gives
$$
                    (p-1)!(a^{b-(p-1)}-a)K_{b,p-1}.
$$
Indeed the exponential factor is unchanged by the simultaneous scaling $(z,u)\mapsto(az,u/a)$. The scalar is a unit reducing to $-(a^b-a)$. This proves integrality and the first equality in (1).

For the last equality take $q=b+1$ and $n=p-1$ in the argument of R1763, (4)–(6). Here $q\ge4$. In comparing the integral lift of $\Xi$ with $\zeta+\widehat\theta z$, the linear discrepancy of order $p$ now multiplies the regular kernel of index $q-1\ge3$, and higher powers cannot affect degree $p-1$. Thus that slot is valid. If $q=p-1$ the identity of the two $A_q$ lists in R1763 was proved only through $p-2$. At $q=p-1$ the coefficient $A_q^0$ is still integral since $G_{p-1}$ is integral. The Appell comparison shows the difference at this last index is constant, because the preceding indices agree and both expressions are regular at the origin. This constant does not affect degree $p-1$. The input exponent for $x$ is $p^2-b-2\le p^2-5$, in the valid range of the truncated logarithm. Consequently the same coefficient comparison gives
$$
                       \bar G_{p^2-b}=-b!\beta^{-b}\bar K_{p-1,b}.
$$
Symmetry of the original characteristic-zero kernel now finishes (1).


## 5. The complete range with both digits positive

For the additional orbits write
$$
 k=1+bp,\quad k'=b+p,\quad l=p-1+(p-b)p,\quad l'=p^2-b
$$
with $3\le b\le p-2$ odd. This also covers every new case with a digit $p-1$ by interchanging the dual orbits and conjugating. All four depths are strictly above $p+1$ and below $p^2-1$, and are units modulo $p$. In (2) of the interior result the local scalar at $m$ now reads
$$
                              L_m=-\bar G_m/m.
$$
For $m=k$ do the division by $m-1$ in the differentiated addition formula of [the local angular calculation, §2](R2119-the-local-odd-angular-index-test-and-its-variation-on-supersingular-lifts.md) **before** reduction. The coefficient at weight $m$ of the logarithmic derivative then has the factor $-G_m$ times the four-term expression using the characteristic-zero lifts of the labels. The latter reduces to the same four-term expression over the residue field, and integrality of the former follows from (1). At all the other depths the earlier division by $m-1$ was by a unit.

For $q=2$ and $q=p+1-b$, respectively, (6) of R1763 gives
$$
             \bar G_l=-\beta^{-1}\bar K_{p-b,1},\qquad
             \bar G_{k'}=-(p-b)!\beta^{-(p-b)}\bar K_{1,p-b}.
$$
Together with (1) this pairs the zero tests for $k,l'$ and for $k',l$. Also
$$
                    b\bar G_k\bar G_l=\bar G_{k'}\bar G_{l'}
$$
since $b!(p-b)!=-b$ and $\beta^{p-1}=1$. This identity uses no cancellation of a possibly vanishing kernel. It says precisely $kL_k L_l=k'L_{k'} L_{l'}$. The filtration, simple-module and Hilbert-symbol arguments of §§1 and 3 of the interior result now apply without change. The only remaining nontrivial noncyclotomic orbits have a zero digit.
