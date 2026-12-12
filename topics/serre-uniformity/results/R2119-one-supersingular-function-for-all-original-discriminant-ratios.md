# A common supersingular function for every auxiliary prime

Let $p>37$, $e=(p-1)/2$. Write $\mathcal S$ for the geometric supersingular elliptic curves in characteristic $p$ up to isomorphism, and $w_E=|\operatorname{Aut}(E)|/2$. The operator $T_r$ on functions sums over the $r+1$ lines $A\subset E[r]$, with multiplicities, for any prime $r\ne p$. Use the discriminant ratios
$$
 u_A=\frac{\Delta(E/A,\omega_A)}{\Delta(E,\omega)},\qquad
 \phi_A^*\omega_A=\omega,\qquad
 V_A=\frac{u_A^{r+1}}{r^{12}}.
$$
Thus $\prod_Au_A=(-1)^{r-1}r^{12}$ by the cusp calculation in [the original norm construction](R2119-a-growing-cuspidal-norm-character-on-an-original-small-line-divisor.md). The assertions about $V_A$ below use odd $r$, as in the moving-level application.

**Theorem (proved).** There is one function $\Phi:\mathcal S\to\mathbf F_{p^2}^\times$, defined over $\mathbf F_p$, with the following identities at every auxiliary prime:
$$
 u_A^{p+1}=r^{12}\frac{\Phi(E/A)}{\Phi(E)},\qquad
 V_A^{p+1}=r^{12(r-1)}\left(\frac{\Phi(E/A)}{\Phi(E)}\right)^{r+1}.        \tag{1}
$$
If $E=E_0/\mathbf F_p$ has trace zero and $\mathcal O$ is the Frobenius orbit of $A$, the left side in the second identity equals $V_{\mathcal O}^{2/|\mathcal O|}$, where $V_{\mathcal O}=\prod_{B\in\mathcal O} V_B$. Thus the common function gives the actual orbit products up to the square on singleton orbits. All the identities hold before extracting the Eisenstein quotient on any Mordell–Weil group.

Fix $m\mid e$ prime to six, a primitive residue $a\bmod p$, and $L=\log_a\bmod m$. Extend $L$ to $\mathbf F_{p^2}^\times$ by $\frac12L\circ\operatorname{Norm}$. Put
$$
        \psi=L\Phi,\qquad \mathcal M=\sum_{t=1}^e t L(t)\in\mathbf Z/m.
$$
Then
$$
  (T_r-(r+1))\psi=-12(r-1)L(r)\mathbf 1,\qquad
          \sum_{E\in\mathcal S}\frac{\psi(E)}{w_E}=-8\mathcal M.           \tag{2}
$$
In particular the denominator in the Kummer normalization $-(p+1)/(8\mathcal M)$ is explained by the weighted sum of the same function. In §2 the normalization $-\psi/24$ is identified, up to a constant, with the usual first higher Eisenstein function in the supersingular module, in its Legendre resultant formula. For the higher Eisenstein element see E. Lecouturier, [doctoral thesis](https://theses.md.univ-paris-diderot.fr/LECOUTURIER_Emmanuel_1_va_20180528.pdf), 2018, Theorem 2.1.1. We give the calculations including the link with the original line units.

## 1. A weight-zero formula

Let $\mathscr A(E,\omega)$ be the Hasse invariant of weight $p-1$. At a supersingular point put
$$
                D(E,\omega)=\frac{d\mathscr A(E,\omega)}
                                         {\operatorname{KS}(\omega^{\otimes 2})}.
$$
Here one works on an étale parameter space, with $\omega$ extended to a local frame for the Hodge line, and $\operatorname{KS}$ is Kodaira–Spencer. At a zero the numerator is independent of the extension of the frame, and $D$ has weight $p+1$. The explicit formula below shows it is nonzero. The required function is
$$
               \Phi(E)=\frac{\Delta(E,\omega)^{p+1}}{D(E,\omega)^{12}} .
$$
The weights cancel. The formula is defined over $\mathbf F_p$ and its values belong to $\mathbf F_{p^2}$ since supersingular $j$-invariants do. For every prime-to-$p$ isogeny $\phi:E\to E'$ of degree $r$ and $\phi^*\omega'=\omega$, the Hasse invariants agree on the isogeny family by functoriality of Verschiebung. In the de Rham description $\operatorname{KS}(\omega^2)=\langle\omega,\nabla\omega\rangle$ up to the fixed common sign. Pullback commutes with the connection and multiplies the cup pairing by $r$. Consequently
$$
      \operatorname{KS}(\omega^2)=r\operatorname{KS}((\omega')^2),
                 \qquad D(E',\omega')=rD(E,\omega).
$$
Both projections of the isogeny correspondence are étale on the moduli stack here. This proves (1). For the original $E_0$, the projective Frobenius has square one, so $u_A,V_A\in\mathbf F_{p^2}$ and the claimed orbit interpretation follows. Multiplying the first identity over the lines gives
$$
         \prod_A \frac{\Phi(E/A)}{\Phi(E)}
               =r^{12(p-r)}=r^{-12(r-1)},
$$
which proves the first part of (2).

## 2. The Legendre resultant

Take $E_\lambda:y^2=x(x-1)(x-\lambda)$ and $\omega=dx/(2y)$. With
$$
 H(T)=\sum_{i=0}^e\binom ei^2 T^i
$$
one has
$$
 \mathscr A=(-1)^eH(\lambda),\quad
 \Delta=16\lambda^2(1-\lambda)^2,\quad
 D=c\lambda(1-\lambda)H'(\lambda)
$$
for a constant $c\in\mathbf F_p^\times$. Indeed the Hasse invariant is the coefficient of $x^{p-1}$ in $(x(x-1)(x-\lambda))^e$ by the Cartier operator formula. For the last equality, the Kodaira–Spencer pairing against $\partial_\lambda$ is the pairing of $\omega$ with $\omega/(2(x-\lambda))$. At $x=\lambda$ in a parameter $t^2=x-\lambda$, the first form has leading term $dt/\sqrt{\lambda(\lambda-1)}$ and the second has only a double pole there. The residue of a primitive of the first times the second gives $1/(2\lambda(\lambda-1))$ up to sign. One can compute this in characteristic zero on the Legendre family and reduce the equality of regular Kodaira–Spencer forms over $\mathbf Z[1/2]$. The polynomial $H$ has no zeros at $0,1$, and its roots are simple by the Legendre equation in §3.

For $j=j(E)$ define
$$
 P(j)=\operatorname{Res}_T\left(256(T^2-T+1)^3-jT^2(1-T)^2,\ H'(T)\right).
$$
The six roots of the first polynomial with multiplicity are the transforms of any Legendre parameter of $E$ by the anharmonic group. They lie in $\mathbf F_{p^2}$, since a supersingular model with $p^2$-Frobenius $-p$ has rational two-torsion there. In this list the product of $\lambda(1-\lambda)$ is one. Multiplying the formulas for $\Phi$ over the list, and using the leading coefficient $256$ in the resultant, proves
$$
            \psi(E)=-2L(P(j(E)))+\text{constant}.                 \tag{3}
$$
This also handles $j=0,1728$ because each distinct parameter there occurs $w_E$ times. Thus $e_1(E)=L(P(j(E)))/12$ has
$$
              (T_r-r-1)e_1=\tfrac12(r-1)L(r)\mathbf 1.
$$
In the divisor convention the coefficient is $e_1(E)/w_E$ by dual isogenies. This is the first higher Eisenstein normalization.

## 3. Weighted sum and the Merel number

Every supersingular $E$ supplies $6/w_E$ distinct roots of $H$. In particular $\sum_E1/w_E=e/6=0\bmod m$, so constant shifts are immaterial. Further
$$
       \prod_{H(\lambda)=0}\lambda(1-\lambda)
                =(-1)^e H(1)=(-1)^e\binom{2e}e=1\quad\text{in }\mathbf F_p.
$$
Hence the sum in (2) is $-2L(\operatorname{disc} H)$. To evaluate it, write $P_i^{\rm Leg}$ for the usual Legendre polynomial of degree $i$ normalized at one, with leading coefficient $a_i=2^{-i}\binom{2i}i$. The identity
$$
                     H(T)=P_e^{\rm Leg}(1-2T)\bmod p
$$
follows by expansion since $\binom ei\equiv(-1)^i\binom{e+i}i\bmod p$. The Legendre differential equation gives simplicity away from $0,1$ by comparing the lowest Taylor coefficient at a multiple root of multiplicity at most $e<p$. The linear change in the discriminant contributes $2^{e(e-1)}$, of zero logarithm.

For completeness, $\operatorname{disc} P_j^{\rm Leg}=j!a_j\prod_{i<j}a_i^2$. In fact the recurrence for consecutive polynomials gives their resultant
$$
 R_j=a_{j-1}^2\big(-(j-1)/j\big)^{j-1}R_{j-1},\qquad R_1=1.
$$
Multiplication of $(1-x^2)(P_j^{\rm Leg})'=jP_{j-1}^{\rm Leg}$ over the roots of $P_j^{\rm Leg}$ gives the discriminant $(-1)^{j(j-1)/2}j^j a_jR_j$, proving the formula.

Pairing $t$ with $p-t$ shows $L(e!)=0$ and $\sum_{t=1}^{2e}tL(t)=0$. Also $L(a_e)=0$. The powers of two in $\prod_{i<e}a_i^2$ contribute zero. Now
$$
 \sum_{i=1}^{e-1}L(i!)=-\mathcal M,\qquad
 \sum_{i=1}^{e-1}L((2i)!)=
      \sum_{t=1}^{2e}(e-\lceil t/2\rceil)L(t)=0.
$$
For the second identity the odd-index logarithms sum to zero, since the even-index logarithms sum to $eL(2)+L(e!)=0$. This yields $L(\operatorname{disc} H)=4\mathcal M$, proving (2), and also $\sum_E e_1(E)/w_E=\mathcal M/3$.

When $\mathcal M\ne0$, no shift of $\psi$ by a constant can be the reduction of a degree-zero integral supersingular divisor in the weighted coefficient convention. For the obstruction on the original nonsplit-normalizer Jacobian see [the integral diamond argument](R2119-the-full-merel-obstruction-on-the-original-good-hecke-algebra.md).
