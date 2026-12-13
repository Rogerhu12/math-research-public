# An exact relative two-part index for the units of marked CM sixteen-isogenies

Let $p>73$ be $7\bmod 8$, $K=\mathbf Q(\sqrt{-p})$, $H$ its Hilbert class field, $C=\mathrm{Cl}(K)$ and $h=|C|$. Let $t\in C$ translate a CM class by the isogeny at a fixed prime $\mathfrak p$ above two. Write $k=\overline{\mathbf F}_2$. We use the strict dihedral class group $\mathcal S(\chi)$ of [the half-line theorem](R2119-a-dyadic-obstruction-from-sums-over-half-the-lines.md).

Let $A\subset C$ be any subgroup. In the application use $A=\langle a\rangle$ for the actual vertex label, or $A=C$ to test every direction seen by the ordinary branches. Put
$$
 \Omega=\{\chi:C\to k^\times:\ \chi(t)\ne1,\quad\chi|_A\ne1\}.
$$
Index the CM elliptic curves of maximal order and a fixed CM type by $c\in C$. At $c$ take the chain of four consecutive $\mathfrak p$-isogenies **centered** at this curve, with starting class $ct^{-2}$. Use the $X_0(16)$ coordinate $u_c$ of [the two-isogeny path theorem, §§1–2](R2119-the-binary-word-of-a-cm-path-at-three-forces-strict-characters.md): the cusps $0,1/2,\infty$ have values $0,\infty,1$. Each $u_c-1$ is a $2$-unit of $H$.

For $B\subset C$ put $e_B=|B|^{-1}\sum_{b\in B}b$, and let
$$
          E=(1-e_{\langle t\rangle})(1-e_A),\qquad
          I=\mathbf Z[C]^0,\qquad U=\mathcal O_H^\times/\mu_H.
$$
The projector $E$ is integral at two since $h$ is odd. Write $I_2,U_2$ for tensor products with $\mathbf Z_2$ and use the same convention for class groups. Write $\mathcal U$ for the map defined below.

**Theorem (proved).** The relative index satisfies
$$
           [E U_2:\mathcal U(E I_2)]
                            =|E\,\mathrm{Cl}(H)_2|,                \tag{3}
$$
where $\mathcal U$ takes a formal sum of classes to the corresponding multiplicative combination of $u_c-1$. This homomorphism is well-defined on the stated summand: the units outside two are automatic from the cusps, and the valuations at two of $u_c-1$ are constant along each $\langle t\rangle$-orbit since $\langle t\rangle$ is the decomposition group at either dyadic prime. One may initially clear the odd denominators of $E$. The indexing may use the direct or inverse ideal action throughout, as both the summand and the products below are stable under inversion.

**Proof.** Use complex periods $\tau_c$ and put
$$
               D(c)=\log\big((\operatorname{Im}\tau_c)^6
                                     |\Delta(\tau_c)|\big).
$$
Write $T$ for the shift $c\mapsto ct$. In the identities of logarithms below constants independent of $c$ are suppressed. First index the sixteen-chain by its **starting** class instead of its center and denote its coordinate by $u$. With this temporary indexing,
$$
 \begin{aligned}
            12\log |u|&=(2-3T+T^2)D,\\
            12\log|1-u^2|&=(2-5T+T^2+2T^3)D .
 \end{aligned}                                                    \tag{4}
$$
Here one chooses a complex parameter $\tau$ adapted to the chain so that successive quotients have parameters $2^j\tau$. To check the first formula, $u^4$ descends to $X_0(4)$ with divisor $(0)-(1/2)$. Its cube is proportional to $\Delta(\tau)^2\Delta(4\tau)/\Delta(2\tau)^3$ by the orders at the three cusps. For the second, $1-u^2$ on $X_0(8)$ has divisor $(\infty)-(1/2)$. Its twelfth power is proportional to the product of $\Delta(2^j\tau)$ for $j=0,1,2,3$ with exponents $2,-5,1,2$. Indeed the cusp orders of the four weight-twelve forms at $\infty,0,1/2,1/4$ respectively are
$$
              (1,2,4,8),\quad(8,4,2,1),\quad
              (2,4,2,1),\quad(1,2,4,2).
$$
These identities of modular functions prove (4), since the powers of the imaginary part contribute only constants. Now $(Tu)^2=2u/(u^2+1)$. Using $1-(Tu)^2=(u-1)^2/(u^2+1)$ and returning to the centered indexing gives
$$
          24\log|u_c-1|=(T^{-2}P(T)D)(c)+\mathrm{constant},\qquad
          P(X)=2-5X+2X^2-X^3+2X^4.                                \tag{5}
$$
In particular $P(X)\equiv X(1+X)^2\bmod2$. At each odd-order character in $\Omega$ read by its characteristic-zero lift, $P(\chi(t))$ is a $2$-adic unit.

Let $Z_c(s)$ denote the partial zeta function of the ideal class $c$ (or its inverse, which gives the same function). The first Kronecker limit formula at zero gives
$$
                          Z_c'(0)=-D(c)/12+\mathrm{constant}.
$$
In this normalization $Z_c(s)$ is one half times $(\sqrt p/2)^{-s}$ times the Epstein series $\sum'(\operatorname{Im}\tau_c)^s/|m+n\tau_c|^{2s}$. The latter has derivative $-2\log(2\pi\sqrt{\operatorname{Im}\tau_c}|\eta(\tau_c)|^2)$ at zero. Since $|\Delta|=|\eta|^{24}$, this gives the stated factor.
For instance the Epstein derivative used here follows by separating $n=0$ and applying Poisson summation in $m$ to the remaining Mellin integrals. For $\tau=x+iy$ the first two terms of the Epstein series are
$$
 2\zeta(2s)y^s+
 2\sqrt\pi\,\frac{\Gamma(s-1/2)}{\Gamma(s)}\zeta(2s-1)y^{1-s}.
$$
Their derivatives at zero sum to $-2\log(2\pi)-\log y+\pi y/3$. The nonzero dual frequencies give derivative
$$
                 4\sum_{n,k\ge1}\cos(2\pi knx)e^{-2\pi kny}/k
$$
by the Gaussian integral
$\sqrt{\pi}\int_0^\infty v^{-3/2}\exp(-n^2y^2v-\pi^2 k^2/v)\,dv=e^{-2\pi kny}/k$ and $1/\Gamma(s)=s+O(s^2)$. The exponential decay justifies termwise differentiation. The product of $\eta$ gives the stated identity.

Use logarithms $2\log|\cdot|$ at complex places for the regulator. The determinant in absolute value of the matrix $\log\mathcal U$ on the real $E$-space therefore equals
$$
             \left|\prod_{\chi\in\Omega}
                      P(\widetilde\chi(t))\,L'(0,\widetilde\chi)\right| . \tag{6}
$$
Here the complex characters $\widetilde\chi$ are the lifts of the indicated odd-order characters and $L$ denotes the unramified class $L$-series of $K$. Indeed the matrix of conjugate logarithms is a group convolution up to inversion and translation. The factor $T^{-2}$ has determinant of absolute value one. This proves (6) with no extra power of two.

We explain the regulator comparison carefully. For $B\subset C$ let $H_B=H^B$, and write $R_B,h_B$ for its regulator and class number. In the $e_B$-space the ratio of the covolumes of the projected logarithmic unit lattice and the projected integral augmentation lattice is $R_B$ up to a positive rational factor of odd numerator and denominator. To see this, replace the projections by invariant lattices, which changes indices only by factors of $|B|$-power order. On the unit side, norm and extension identify the invariant lattice with the units of $H_B$ up to the same type of index, since any invariant unit modulo torsion raised to $|B|$ is represented by a norm. Each embedding coordinate of $H_B$ is repeated $|B|$ times in $H$. This scales both covolumes identically, and the ratio in the augmentation space is exactly the regulator by deleting one coordinate in both lattices.

Orthogonal splitting by the two commuting averages for $\langle t\rangle,A$ therefore gives the covolume ratio on the $E$-space, again up to rational $2$-units, as
$$
                       \frac{R_{\{1\}} R_{\langle t,A\rangle}}
                              {R_{\langle t\rangle} R_A}.
$$
All index corrections here are odd because all the projectors have odd denominators. On the other hand the product of the $L'$ factors in (6) is the leading coefficient at zero of
$$
                      \frac{\zeta_H(s)\zeta_{H_{\langle t,A\rangle}}(s)}
                           {\zeta_{H_{\langle t\rangle}}(s)\zeta_{H_A}(s)} .
$$
Every field in this ratio contains only the roots of unity $\pm1$: the maximal abelian subextension of $H/\mathbf Q$ is $K$. The analytic class number formula at zero thus gives, in absolute value, the displayed regulator ratio times precisely the analogous class number ratio. The $P$ factors in (6) have product a rational $2$-unit, since the lifted character set is Galois stable. Dividing the determinant by the covolume ratio gives the $2$-part of the index in (3). Finally extension and norm identify the $2$-class group of $H_B$ with $e_B\mathrm{Cl}(H)_2$ because $|B|$ is odd. The class number ratio has $2$-part $|E\,\mathrm{Cl}(H)_2|$, proving (3).
