# The exact supersingular mass of the isogeny translations

Let $p>37$, $k=\mathbf F_{p^2}$ and $\mathscr S$ be the geometric supersingular invariants. Choose models $E_x/k$ with $p^2$-Frobenius $[-p]$, short coordinates $y^2=X^3+AX+B$, differential $\omega=dX/(2y)$ and Cartier coefficient $\beta_x=[X^{p-2}](X^3+AX+B)^{(p-1)/2}\in\mathbf F_p^\times$. Write $w_x=|\operatorname{Aut}_{\bar k}(E_x)|$, including the central sign. For a prime $\ell\ne p$ and a cyclic subgroup $C$ of order $\ell$ set
$$
               b_C=\sum_{R\in C\setminus\{O\}}X(R),\qquad
               q_p(\ell)=\frac{\ell^{p-1}-1}p\bmod p .
$$

**Theorem (proved).** One has the frame-independent identity
$$
       \boxed{\displaystyle
       \sum_{x\in\mathscr S}\frac1{w_x}\sum_{|C|=\ell}
                 \frac{b_C^{p+1}}{\ell^2\beta_x^2}
                       =-\frac{\ell-1}{24}q_p(\ell).}                \tag{1}
$$
In particular some prime $\ell<p$ has nonzero mass. In fact there are such primes outside any prescribed finite set of primes, for fixed $p$.

## 1. A modular unit and its derivative

For the quotient isogeny $\phi_C:E\to E/C$ take the normalized differential $\phi_C^*\omega_C=\omega$ and put
$$
                 U(E,C)=\Delta(E/C,\omega_C)/\Delta(E,\omega).
$$
This modular unit is independent of the frame and invertible on the elliptic locus over $\mathbf Z_{(p)}$. In the short frame use
$$
                  \partial=6B\partial_A-\tfrac43 A^2\partial_B
$$
extended along the finite étale marking. Then
$$
                     \partial\log U=-12 b_C/\ell .                   \tag{2}
$$
To check this take the complex lattice $\mathbf Z+\tau\mathbf Z$ with differential $2\pi i\,dz$ and $C=\langle1/\ell\rangle$. Here $A=-E_4/48$, $B=E_6/864$, and on weight zero functions $\partial$ gives $q\,d/dq$ by the Ramanujan identities. The normalized quotient has lattice $(1/\ell)\mathbf Z+\tau\mathbf Z$ and $U=\ell^{12}\Delta(\ell\tau)/\Delta(\tau)$, so the derivative is $\ell E_2(\ell\tau)-E_2(\tau)$. The normalized quasi-period along the first full period divided by that period is $-E_2(\tau)/12$, and the corresponding ratio for the quotient along the same period is $-\ell^2 E_2(\ell\tau)/12$. The integrated Vélu formula, or (8) of [R1763](R1763-original-supersingular-Cartier-Kronecker-moments-and-four-marked-CM-Hasse-digits.md), gives the second ratio as $\ell$ times the first plus $b_C$. This proves (2) over characteristic zero and hence integrally at $p$. We also use
$$
                   \partial H=\beta_x
$$
at a supersingular point, where $H$ is the coefficient of $X^{p-1}$ in the same Hasse polynomial as for $\beta_x$. This is the short Hasse derivative formula of [the rational residue-disk theorem, (4)](R2119-the-zero-digit-determinant-is-constant-on-every-rational-supersingular-disk.md).

## 2. A rational function on the Frobenius branch

Use auxiliary ordered full level $N=3$ if $\ell\ne3$, and $N=4$ otherwise. This makes the prime-to-$p$ moduli problem representable, adding the $\ell$-subgroup as well. Work over the completed maximal unramified base at $p$. Add a cyclic $p$-isogeny $\phi:E\to E'$ and let $\hat\phi$ be its dual. We use the two-branch description on the special fibre of the finite flat modular scheme on the elliptic locus, as in Katz and Mazur, [*Arithmetic Moduli of Elliptic Curves*, §§13.1–13.4, especially Theorem 13.4.7](https://math.bu.edu/people/jsweinst/AWS/Files/KatzMazurArithmeticModuli.pdf). The two reduced branches meet at the supersingular points. One is parametrized by $E$ with $\phi$ the relative Frobenius, the other by $E'$ with $\hat\phi$ the relative Frobenius, transporting the prime-to-$p$ data by the isogeny.

We record explicit local coordinates. Near a crossing trivialize the two invariant differentials, taking $\omega$ as chosen and $\omega'=\omega^{(p)}$ at the crossing under the identification $E'=E^{(p)}$. Put
$$
                    \phi^*\omega'=a\omega,\qquad
                    \hat\phi^*\omega=b\omega',\qquad ab=p .
$$
On the Frobenius branch $a=0$, and $b$ equals $H(E)$ times a unit of value one at the crossing, by the differential of Verschiebung. On the other branch $b=0$, and $a$ equals $H(E')$ times a unit of value **minus one** there. Indeed at the crossing the dual of $F:E\to E^{(p)}$ is $-F^{(p)}$ because $F^{(p)}F=[-p]$ on the chosen model. The identification of $E'^{(p)}$ with $E$ carrying $F_{E'}$ to $\hat\phi$ acts by $-1$ on the chosen differentials. Both parameters have simple zeros on the indicated branches by the Hasse derivative. This also verifies the local normalization without any unspecified smoothing unit. In the completed local ring the images of $a,b$ generate the maximal ideal modulo $p$ and $ab=p$, so they give a surjection from $W(\bar k)[[a,b]]/(ab-p)$. It is an isomorphism by dimension two, flatness of the modular scheme and the fact that the source is a domain. Equivalently the special-fibre presentation follows from the crossing description with the two parameters just calculated.

Write $U'=U(E',\phi C)$. The function $U^p/U'-1$ vanishes identically on the Frobenius branch in characteristic $p$. Consequently there is a rational function on the reduction of the prime-to-$p$ curve given on the ordinary locus by
$$
                           L=\frac{U^p/U'-1}{p}\bmod p             \tag{3}
$$
using the Frobenius branch. This is regular on that ordinary elliptic locus, where the branch is the only component through its points. At a crossing one can divide the numerator first by $a$ in the completed local ring, then by $b$ on the branch. Thus $L$ has at most a simple pole there.

## 3. Residues

At the crossing put
$$
                  \lambda_x=-12 b_C/(\ell\beta_x).
$$
On the Frobenius branch the coefficient of $d\log U$ in $db$ at the crossing is $\lambda_x$ by (2). On the other branch the coefficient of $d\log U'$ in $da$ there is $-\lambda_x^p$ by the sign of the Hasse parameter on that branch. Since $U^p/U'$ is one at the crossing, the derivative of $U^p/U'-1$ along that second branch with respect to $a$ is $\lambda_x^p$. By (3) the principal part of $L$ is therefore $\lambda_x^p/b$. The residue of $L\,d\log U$ is
$$
                \lambda_x^{p+1}=\frac{144\, b_C^{p+1}}
                                               {\ell^2\beta_x^2}.   \tag{4}
$$

For the cusps use the Tate curve with parameter $Q$. On the Frobenius branch the canonical $p$-isogeny takes $Q$ to $Q^p$ and transports the cyclic subgroup. At the cusp with $C=\mu_\ell$ one has
$$
     U=\ell^{12}Q^{\ell-1}(1+O(Q)),\qquad
     U'=\ell^{12}Q^{p(\ell-1)}(1+O(Q^p)).
$$
Thus $L$ is regular there and has constant term $12q_p(\ell)$, giving residue $12(\ell-1)q_p(\ell)$ on the coarse $\ell$-level parameter. At the other cusp take the parameter $Q^{1/\ell}$ and $C$ generated by it. Then $U=\Delta(Q^{1/\ell})/\Delta(Q)$ in Tate notation, with leading coefficient one. The constant term of $L$ is zero. In both expansions the quotient in (3) is integral before reduction since its numerator after subtraction of one vanishes modulo $p$ coefficientwise. These computations may be made on the punctured Tate charts, which lift precisely the ordinary Frobenius branch.

Finally sum the residues on all geometric components of the smooth compactified prime-to-$p$ curve. Put $d_N=|\mathrm{GL}_2(\mathbf Z/N)|$, a unit modulo $p$. At each supersingular invariant $x$ the full markings are free under the simultaneous automorphism action, so the sum of (4) is counted with factor $d_N/w_x$ on summing over all $C$. The degree over the coarse $\ell$-level curve is $d_N/2$, since the generic stabilizer has order two. Hence the combined cusp term, including the ramification indices of the auxiliary marking, is $(d_N/2)\,12(\ell-1)q_p(\ell)$. The residue theorem gives (1) after division by $144d_N$.

If all primes below $p$ had zero Fermat quotient, then so would $p-1$ by additivity of the quotient under multiplication. But $(p-1)^{p-1}\equiv1+p\bmod p^2$. This proves the assertion below $p$. For the assertion outside a finite set take primes in the class $p-1\bmod p^2$ by Dirichlet's theorem.
