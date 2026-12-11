# Both individual B2 torsion corrections from the prime and the local binary orientation

**Proved.** Assume the hypotheses and notation of
[the fixed theta coefficient theorem](R2119-a-fixed-quaternion-theta-coefficient-for-the-actual-b2-torsion-corrections.md).
In particular $v_3(u)=0$, $p+1=3m$, $3\nmid m$ and $J$ is integral. Put
$$
 y_0=\overline{3Y},\quad
 d=1-Y^2,\quad \kappa_2=(Y-1)/(Y+1),\quad
 [\kappa_p]_3=[\kappa_2]_3^\eta,\qquad \eta\in\{1,-1\}.
$$
Here $\kappa_p$ specifies the signs of the twists $\xi_\pm=d^2\kappa_p^{\pm1}$, and $\eta$ is unique by
[the primitive descent theorem](R2119-primitive-three-descent-and-three-possible-pairs-for-the-actual-b2-traces.md).
Write $s_\pm=s(Q_\pm)$. There are two quantities $G(p),D(p)\in\mathbf F_3$ depending only on $p$ such that
$$
                  s_\pm=\frac{y_0 G(p)\ \pm\ \eta D(p)}2 .       \tag{1}
$$
In particular the pair of local splitting tests on the unshifted thirds is determined without constructing the global Mordell points.

Here is a finite formula. Use $k=\mathbf F_9$ and the order
$\mathcal O=\mathbf Z[\gamma]\oplus\mathbf Z[\gamma]\iota$ of the preceding theorem. For $f=a+b\iota$ of norm $p$ with $f\equiv1\bmod2\mathcal O$, let $g_f$ be its marked target series in characteristic three, $V_f=z/g_f$, and put
$$
         h_f^3=(1-z^2)(1-g_f^2),\qquad w_f=h_f V_f.                \tag{2}
$$
The cube root in $k[[z]]$ exists by the differential identity in that theorem and is unique. Sum over the following subset of those $f$:
$$
             (-a/b)^m=-1\quad\text{in }\mathbf Z[\gamma]/(p).
                                                                    \tag{3}
$$
Then
$$
    G(p)=\tfrac14\sum_f\operatorname{Tr}_{k/\mathbf F_3}[z^4]V_f,
 \qquad D(p)=\tfrac14\sum_f\operatorname{Tr}_{k/\mathbf F_3}[z^4]w_f .
                                                                    \tag{4}
$$
All divisions in (1), (4) are by units of $\mathbf F_3$. Both weights in (4) depend only on $f\bmod18\mathcal O$. The variable condition (3) selects one block. In the first sum it can alternatively be removed using the integer theta formula already proved.

## 1. A common integral cube root for the marked branches

Use the notation
$$
 B(z)=z^2-3z+3,\qquad D_0(z)=-2+3z-z^2,\qquad
 F(z)=\frac{D_0(z)}{z(z-3)(2z-3)}.
$$
Thus $1/Y=3\theta F(z)$, $\theta^2=-3$, $v(3)=1$, $v(z)=1/6$. Write $r=-x(R)$ and $r_H=-x(R_H)$ on $A:y^2=x^3+1$. In the source and transported markings
$$
               r^3=d=\frac{4B(z)^3}{27D_0(z)^2},
 \qquad r_H^3=\frac{4B(Z_H)^3}{27D_0(Z_H)^2}.
$$
For each lifted kernel branch $Z_H=Z_H(z)$ over $W(k)[[z]]$ there is a unit $W_H$ with
$$
 W_H^3=16D_0(z)D_0(Z_H),\qquad
 \frac{r_H}{r^2}=\zeta\,\frac{12B(Z_H)D_0(z)^2}{B(z)^2 W_H^2}.    \tag{5}
$$
The cube root of unity $\zeta$ in the specialized identity is common to every $H$.

We justify this last compatibility. Over the generic characteristic-zero Legendre line with one $p$-kernel, adjoin $\mu_3$ and a symplectic three-marking. On its three necklace labels the projective symplectic group acts through $A_4/V_4=C_3$, multiplying the chosen cube root of $j/1728$ by a cube root of unity. The induced target marking reverses the orientation because $p=-1\bmod3$. Thus a source shift by $\omega$ shifts the target by $\omega^{-1}$. This is the same determinant action as in the marked Hesse calculation of
[the exact thirds theorem](R2119-exact-rational-thirds-of-the-two-actual-cubic-hecke-traces.md).
Consequently $r_H/r^2$ is invariant under the geometric changes of symplectic marking and belongs to the function field of the marked binary line with one $p$-kernel over $\mathbf Q(\omega)$.

The cube of this quotient belongs to the field over $\mathbf Q$. The involution of the constants therefore multiplies the quotient by some $\omega^j$. Multiplying it by $\omega^b$ with $2b=j\bmod3$ gives a rational function $L$ over $\mathbf Q$. There is just one choice of this adjustment on the whole correspondence: the geometric full-six marking cover with a $p$-line is connected for fixed Weil pairing, since $\Gamma(6)$ acts transitively on the $p$-lines by reduction modulo $p$. Thus the identity with $L$ holds with the same scalar on all the branches for a common source marking.

For $C_0=12B(Z_H)D_0(z)^2/B(z)^2$ one has
$$
                       (C_0/L)^3=(16D_0(z)D_0(Z_H))^2.
$$
The element $16D_0(z)D_0(Z_H)/(C_0/L)$ in the fraction field of the local branch is the required $W_H$. Normality of $W(k)[[z]]$ and the unit on the right of its cube equation give integrality and invertibility. Its reduction is $h_H$ of (2). This construction also explains why separate arbitrary cube roots on the specialized branches would be insufficient.

## 2. The two rational logarithms at the first two depths

Let $\ell$ be the integral formal logarithm on $A$ in the parameter $T=-x/y$. For any actual block $S_B$ put
$$
                       N_B=\frac{\ell(T(S_B))}{9r^2}.
$$
Choose the local representative of $\kappa_p$ to be a three-adic unit. For $h^3=\kappa_p$ let $c=\pm1$ be its residue lift, $\nu=h/c-1$. Then $v(\nu)=1/3$, since $\kappa_p$ has the nontrivial unit class of $\kappa_2^\eta$. On the distinguished block the exact decomposition into the two thirds gives
$$
                        N_B=h A_+ +h^{-1}A_-,\qquad A_\pm\in\mathbf Z_3.
$$
Indeed the parameter of each normalized third is $\sqrt[3]{\xi_\pm}$ times a rational number. The logarithm has only degrees $1\bmod6$, and $v(T(Q_\pm))\ge2/3=v(9r^2)$. Factors of $\omega$ from choices of cube roots can be retained as in the conjugate blocks. They change each normalized summand only by terms of valuation at least $1/2$. By the correction theorem $-\overline{T(Q_\pm)^3/9}=s_\pm$, and $(9d)^2\equiv1\bmod3$. Cubing each normalized summand thus gives residue $-s_\pm$ and the summand itself has that same residue. Expanding $h/c$ and its reciprocal yields, on every block,
$$
         N_B\equiv -(s_++s_-)-(s_+-s_-)\nu
                                   \pmod{v>1/3}.                  \tag{6}
$$

Moreover
$$
                         \overline{\nu/z^2}=-\eta/y_0 .           \tag{7}
$$
For $h_2^3=\kappa_2$ we have $v(h_2-1)=1/3$. By the signed binary identity $z^3/(-\theta)$ has residue $y_0$, hence
$$
       \overline{(h_2-1)^3/z^6}
                 =\overline{(\kappa_2-1)/z^6}=2/y_0^3 .
$$
A rational cube factor in $\kappa_p/\kappa_2^\eta$ affects the normalized root only by a factor in $1+3\mathbf Z_3$ and a possible cube root of unity. Both errors have valuation $>1/3$, proving (7).

## 3. The same logarithm on the Legendre disc

The parameters $t_H=r_H/Y_H$ have valuation $1/3$. Replace $\ell(t_H)$ by $t_H$ using $\ell(t)=t+O(t^7)$ and divide by $9r^2$. The error has valuation at least $5/3$. Formula (5) gives
$$
         N_B\equiv \frac{4\theta D_0(z)^2}{B(z)^2}
                       \sum_{H\in B}\frac{L_0(Z_H)}{W_H^2}
                             \pmod{v>1/3},\qquad L_0=B F.          \tag{8}
$$
Here the common $\zeta$ can be dropped after summation since $N_B$ is integral and $v(\zeta-1)\ge1/2$.

Write $Z_H=c_H+zU_H$ with $c_H\in3W(k)$, $\widetilde V_H=1/U_H$. To verify the endpoint precision, direct expansion gives
$$
  L_0(Z)=\frac{-Z^4+6Z^3-14Z^2+15Z-6}{2Z^3-9Z^2+9Z}
       \equiv -7/Z-Z/2-3/Z^3\pmod{v>1/2}.
$$
Replacing $Z$ by $zU_H$ in these last terms changes them by valuation $>1/2$. The prefactor in (8) has valuation $-1/6$. In $B(z)^{-2}=z^{-4}(1-6/z^2+\cdots)$ the omitted terms inside parentheses have valuation $>2/3$. The only borderline contribution beyond the first two terms of $L_0$ is proportional to
$$
                 3\theta z^{-7}\big(-\widetilde V_H(0)^3+
                                              14\widetilde V_H(0)\big).
$$
It vanishes to the required precision since $V_H(0)^2=-1$ in $k$. All other retained coefficients can be reduced modulo three because $v(\theta z^{-5})=-1/3$. Thus for the following polynomial through degree four, with coefficients lifted arbitrarily from $k$,
$$
 \begin{split}
 P(z)&=\sum_{j=0}^4 P_j z^j\\
     &\equiv (1+z^2+z^4)\sum_{H\in B}h_H^{-2}(-V_H+z^2/V_H)
                 \equiv -(1-z^2)\sum_{H\in B} h_H V_H\pmod{z^5},\\
 N_B&\equiv \theta z^{-5}P(z)\pmod{v>1/3}.
 \end{split}                                                     \tag{9}
$$
The second equality uses $(1-g_H^2)(1-z^2)=h_H^3$ and $(1-z^2)^{-2}\equiv1-z^2\bmod z^5$ in characteristic three.

By (6) the terms of negative valuation vanish, so $P_0=P_1=0$. Also
$$
              \theta/z^3\equiv -(3Y)^{-1}(1-z^2/2)
                                              \pmod{v>1/3}
$$
by the signed binary identity. The coefficient of valuation $1/6$ must vanish by comparison with (6), so $P_3=0$. We obtain
$$
              N_B\equiv -(3Y)^{-1}\big(P_2+(P_4+P_2)z^2\big)
                                              \pmod{v>1/3}.
$$
Comparing with (6)–(7), using $y_0^2=1$ and the preceding sum theorem, gives
$$
          P_2=G(p),\qquad s_+-s_-=-\eta(P_4+P_2)
                       =\eta [z^4]\sum_{H\in B}w_H .             \tag{10}
$$
The constant coefficient of the sum of $w_H$ is zero by opposite Frobenius pairs. This proves (10) for every actual block.

## 4. An intrinsic choice of block

Identify $C[p]$ with a one-dimensional vector space over $\mathbf Z[\gamma]/(p)=\mathbf F_{p^2}$. In a choice of basis $\iota x=c_0 x^p$ with $c_0^{p+1}=-1$. The ratio $\iota x/x$ bijects the $p$-lines with the norm-minus-one elements. The cube subgroup of the projective Cartan has orbits exactly the fibres of $(\iota x/x)^m$ on this coset. One of the three possible values is $-1$, since $(-1)^3=-1$. On the kernel of $f=a+b\iota$ the ratio is $-a/b$. Neither $a$ nor $b$ can vanish modulo $p$: the norm identity would force both to vanish, contradicting $Nf=p$. Thus (3) selects exactly one block.

The trace of each coefficient over $k/\mathbf F_3$ doubles its sum over a whole block, which is Frobenius stable. Each line has two opposite representatives $f$. This proves the factors $1/4$ in (4), and (1) follows from (10) and the preceding sum theorem.

## 5. The longer jets still require only modulus nine at three

To obtain $h_f\bmod z^5$ we need its cube through degree twelve. Let $A_0=k[z]/(z^{13})$, $I=(z^9)$, so $I^2=0$. Lift $f:X\to Y$ on the marked disc over $A_0$. For $f'=f+9a$ with the same marking we again construct an additional map with special fibre $9a$ and target $Y$.

The ninth relative twists $X^{(9)},Y^{(9)}$ are constant over $A_0/I$. Lift the map $a^{(9)}$ there locally on affine open sets to maps into $Y^{(9)}$ over $A_0$ by smoothness. On overlaps the differences take values in the square-zero kernel $\operatorname{Lie}(Y^{(9)})\otimes I$ with coefficients on the open set. The derivative of $V_Y^2$ is divisible by $z^4$, being the product of the target Hasse coefficient and its cube. Hence it annihilates this kernel. The composites with $V_Y^2$ glue, and the same argument applied to the difference under addition on $X^{(9)}\times X^{(9)}$ proves that the resulting map is a homomorphism. Its value at the origin is zero for the same reason. Precompose with the second relative Frobenius of $X$. The special fibre is $[9]a$ as required.

Adding this homomorphism to the lift of $f$ realizes $f'$ on the same marked target. As in the preceding theorem, étaleness and uniqueness of the lifted kernel identify the target series modulo $z^{13}$. This proves the fixed modulus assertion for both weights. The proof leaves the global simultaneous descent and the unbounded-prime exclusion open.

## Reproduction of the finite weights

The accompanying [standalone JavaScript implementation](../notes/b2-individual-corrections.js) evaluates (4) by integer arithmetic (Node.js, pass the primes as command-line arguments). It is optional for the proof. The auxiliary implementation bounds its input for memory use. There is no such bound in (1)–(4).

For the starting isogeny $f=1+2\iota$, its kernel satisfies $[2]P=\iota P$. The tangent slope on $C$ is $1/y$. Substitution in both coordinates gives the kernel polynomial $X^2-i/(1+i)$. The program lifts that factor of $\psi_5$ one coefficient at a time through degree twelve. For a root $e$ of the Legendre cubic put $A_e=\prod_{e'\ne e}(e-e')$. For the lifted monic kernel polynomial $K$, the quotient abscissa at $e$, up to a common translation, is $5e-2A_e K'(e)/K(e)$. This follows by summing $x(P+(e,0))=e+A_e/(x(P)-e)$ over the four nonzero kernel points in the quotient formula. Normalizing the resulting three abscissas gives the starting jet.

The other generators are the conjugates by $\gamma^{\pm1}$ and the scalar $-1$. Their series follow by conjugating by $z/(1-z)$ and its inverse, and taking the identity for the scalar. Composition of marked isogenies gives composition of their series. The program traverses the generated residues modulo nine, verifies the jet for every generator edge including previously visited targets, and checks that all $9^4-3^6=5832$ units occur. The nonunits have both Eisenstein components divisible by $1-\gamma$. For a requested norm it checks the three block sums separately, their cardinalities and the integer division in the sum formula.
