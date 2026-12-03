# The actual local low-order coefficients at all depths are compatible Artin–Schreier–Witt inertia classes

Keep the R37 all-inert hypotheses, $q=p^2,N=q-1$, the fixed source $R_d$, $d=137$ or $219$, $L_n=\Phi(E[p^n])$, the elliptic division frame and Weil roots. Choose $i+j\le2$ and compatible coordinate functionals $\lambda_h:\mathcal O/p^h\to\mathbf Z/p^h$ from a $\mathbf Z_p$-linear $\lambda:\mathcal O\to\mathbf Z_p$. Write $m_h(u)$ for R37 (1), containing the complete $\bar u^{-1}$ and the two binomial weights. For $h\ge1$, $m=h+1$, and $n\ge m$, put
$$
  D_{n,h}=\prod_{u\in(\mathcal O/p^n)^\times}
       \bigl(\sigma_{u^{-1}}R_d(P_n)\bigr)^{Nu\,m_h(u)}
       \quad\bmod L_n^{\times p^h}.                                      \tag{1}
$$
All exponents are in $\mathbf Z/p^h$, not its residue field. In the R37 Lang character at every geometric unramified closed point, the same Galois move as in R38 replaces the complete angular sum by the single first input (1) and the unshifted second input $G(c_n+P_n)$. This uses the exact $Nu$ on $\mu_{p^h}$. Moreover,
$$
                   D_{n,h}=\operatorname{res}_{L_n/L_m}D_{m,h}.           \tag{2}
$$
Indeed $Nu\,m_h(u)$ factors modulo $1+p^m\mathcal O$. Over each such coset the product of the conjugates in (1) is the norm of $R_d(P_n)$ to $L_m$ with one conjugation. This is $R_d(P_m)$ by its true isogeny norm. Exponent lifts differ only by $p^h$-th powers.

For comparing the R37 Lang covers as $n$ changes, take the single periodic orbit of tame lifts $[\pi]c_{j+1}=c_j$, $c_0=\tilde c$. At a closed point the original Iwasawa Hilbert sums at level $n$ and $m$ agree modulo $p^h$ by norm compatibility. R37 chose the test phase by prescribing a finite $c_n$. Such a shift of phase only moves $c$ by a power of arithmetic $q$-Frobenius because $[\pi]$ is exactly that action on tame torsion. It does not change the trace: the unramified conjugation fixes $L_n$, the Weil root, the weights, and the original function coefficients. Likewise the forward $q^M$-power used in Greenberg descent there does not change any closed-point character. Thus these phases define the same finite étale character on the original punctured curve by Chebotarev. Reducing $h+1$ to $h$ agrees for the same reason and compatible roots.

## A high ramified layer with a genuinely equal-characteristic unit quotient

Use the integer-normalized valuation in each $L_n$, so $e_n=v_{L_n}(p)=Nq^{n-1}$. A uniform bound for the largest upper break over $L_m$ in the $p^h$ Kummer extension attached to $D_{m,h}$ is
$$
                          H_m=h e_m+e_m/(p-1).
$$
Indeed every $1+x$ with $v(x)>H_m$ is a $p^h$-th power by exponentiating $\log(1+x)/p^h$, whose valuation is strictly above the exponential threshold. By local class field theory the corresponding upper groups act trivially beyond this bound. The same bound holds for the compositum of *all* its conjugates over $\Phi$: they have the same bound, upper numbering is compatible with quotients, and their compositum over $L_m$ is abelian. This gives a finite Galois extension over $\Phi$, containing $L_m$.

For the Lubin–Tate extension $L_j/\Phi$, the last upper break is $j-1$ and the inverse Herbrand function satisfies $\psi_j(a)=q^a-1$ at integral $0\le a\le j-1$. These formulas follow from local reciprocity: the image of the $a$-th unit group is $1+p^a\mathcal O$ modulo $1+p^j\mathcal O$, with tame factor $N$; the derivative on $(a,a+1)$ is $Nq^a$ up to the last break and is $e_j$ thereafter. For $u>m-1$ the absolute upper group over $\Phi$ is already inside $G_{L_m}$. Its number on that subgroup is $\psi_m(u)=(q^{m-1}-1)+e_m(u-m+1)$. Consequently every upper group over $\Phi$ numbered
$$
                         u>2h+1/(p-1)
$$
fixes the entire normal compositum: its $L_m$ number exceeds $H_m$. Now take $n\ge2h+2$. By the subgroup Herbrand formula for $G_{L_n}\subset G_\Phi$, the largest possible break for the restricted character is at most
$$
 \psi_n(2h+1/(p-1))
       =q^{2h}-1+Nq^{2h}/(p-1)=(p+2)q^{2h}-1.                            \tag{3}
$$
This uses the same absolute upper groups, so does not require the chosen Kummer extension and $L_n$ to be disjoint. Thus $\rho_{n,h}(v)=\log_{\zeta_h}(D_{n,h},v)_{L_n,p^h}$ kills $1+\mathfrak m_n^{M_h}$ for $M_h=(p+2)q^{2h}+1$. The same holds over unramified extensions by the norm projection formula. Most importantly $M_h<e_n$.

Use the strict LT parameter $\varpi_n=w(P_n)$, a uniformizer. The units through this conductor are computed in the **equal-characteristic ring**
$$
             \mathcal O_{L_n}/\mathfrak m_n^{M_h}
                   =k[\varpi_n]/(\varpi_n^{M_h}).
$$
Indeed $p$ is zero at this precision, the unramified coefficient ring supplies the actual copy of $k$, and a uniformizer of the totally ramified extension has Eisenstein degree $e_n$. This applies over each unramified residue extension. It does not say that the character itself has exponent $p$: principal units of a truncated equal-characteristic ring can have order $p^h$.

## A canonical affine-line Witt character with the actual elliptic inertia

Apply the Lang construction on the truncated unit group with $\rho_{n,h}$ and the affine-line morphism $Z\mapsto1-Z\varpi_n$. Write $W_{d,i,j,\lambda,h}$ for the resulting element of $H^1_{\rm et}(\mathbf A^1_k,\mathbf Z/p^h)$, with arithmetic Frobenius sign. It vanishes at $Z=0$. Its inertia at infinity, identified by the local parameter substitution $Z=1/[-1]_{\widehat E}(x)$ in the strict source parameter, is exactly the universal R37 marked inertia of the initial level $m$, after the harmless Frobenius phase noted above. Here is a direct check. The folded Hilbert character equals that of the single map $G(\tilde c+P_n)$ at every closed point. Near a tame mark factor out the unit as in R37; it extends across the mark as a Greenberg-unit morphism. In the remaining formal germ use a strict integral parameter instead of the rational local parameter, changing by a power-series unit extending across the origin. The truncated tame lift is a point in the unramified coefficient field because the precision is below $e_n$. The reduced formal group gives $\mathcal F(x,Y)=(Y-[-1]x)V(x,Y)$ with $V$ a unit at $(0,0)$. Set $Y=\varpi_n$. As in R38 the factor $V$ extends; the coefficient-field torus factor $-[-1]x$ has zero Lang character since its $k$-point group has prime-to-$p$ order. The remaining factor is the asserted affine-line map. Any Frobenius pullback gives the same étale class over $k$.

One can also check independence of $n$ directly on this line, with shifted phases and ramification both accounted for. For a Teichmüller scalar $z$ in an unramified extension,
$$
 \operatorname{Norm}_{L_{n+1}/L_n}(1-z\varpi_{n+1})
                 =1-pz^{q-1}-z^q\varpi_n.                                \tag{4}
$$
The same formula after base change follows from the monic minimal polynomial $X^q-pX-\varpi_n$, because the relative degree is $q$. At the conductor (3) this equals $1-z^q\varpi_n$. Equations (2) and the Hilbert projection formula therefore compare the two closed-point traces; replacing $z$ by $z^q$ is a residue conjugation and has the same unramified trace. They agree with no unramified-degree multiple. Chebotarev proves equality of the two line characters. At a common sufficiently high $n$ the classes at $h+1$ reduce to those at $h$ by (1); raising the Hilbert root to its $p$th power is compatible with the prescribed Weil roots. Hence the $W_{d,i,j,\lambda,h}$ give one continuous character of $\pi_1(\mathbf A^1_k)$ with values in $\mathbf Z_p$.

In ordinary Artin–Schreier–Witt language the characters are classes in
$$
 W_h(k[Z])/(\operatorname{Fr}_p-1)W_h(k[Z]).
$$
This follows from the exact Artin–Schreier–Witt sequence and vanishing of $H^1(\mathbf A^1,W_h\mathcal O)$, inductively from its additive successive quotients. Representatives may be made compatible by lifting successive corrections under Witt truncation. Their polynomial coordinates need not have bounded degrees as $h$ varies. This is a construction on the fixed affine line for every $h$, without identifying different rational primes' Witt classes.

## Exact power test and the characteristic-zero consequence

The affine-line character has zero geometric inertia at infinity if and only if $D_{m,h}\in L_m^{\times p^h}$. Indeed, when that inertia is zero it extends across infinity as a finite étale character of $\mathbf P^1_k$, hence is constant, and it vanishes at $0$. For every $z$ in a finite residue extension the norm of $1-z\varpi_n$ consequently has zero $\rho_{n,h}$. Such polynomial norms generate the whole group of principal units mod $\varpi_n^{M_h}$: factor each polynomial with constant term one into Frobenius orbits of factors $1-z\varpi_n$ over $\bar k$. The residue torus is already killed. Local reciprocity now shows that the restriction of the Kummer class to $L_n$ is unramified.

For descent, $L_m$ contains $\mu_{p^h}$, so the Kummer class is a homomorphism $G_{L_m}\to\mu_{p^h}$. If it becomes unramified over $L_n$, it kills $G_{L_nL_m^{\rm nr}}$ and factors through $\operatorname{Gal}(L_nL_m^{\rm nr}/L_m)$. Tame $\Delta$ acts trivially by conjugation on this quotient because the whole LT tower is abelian over $\Phi$ and is disjoint from the unramified tower. On the target $\mu_{p^h}$ its character is $\omega^{p+1}$, with $\omega$ now the Teichmüller character at the full precision. In contrast $Nu\,m_h(u)=\lambda_h(u\,\binom{e_1(u)}i\binom{e_2(u)}j)$ holds exactly mod $p^h$. The classes produced as the coordinate functional varies belong after unramified scalar extension to the $\omega,\omega^p$ tame summands, by multiplying $u$ by a tame element in (1). These idempotents are integral as $p\nmid|\Delta|$ and disjoint from $\omega^{p+1}$. Thus the initial class is zero already over $L_m$. Conversely a $p^h$-th power has identically zero Hilbert character, hence zero inertia. This proves the equivalence.

Testing all $i+j\le2$ and the two integral coordinate functionals gives all of the true local pair coefficients up to degree two at every precision. If all the just constructed continuous Witt characters vanish, the local class $X_d$ belongs to $I^3$ in its integral Iwasawa module. Indeed for every dual norm-compatible local column one may move $\sigma_{u^{-1}}$ just as in (1), giving the corresponding Hilbert character evaluated on the finite-level value of that column, componentwise under scalar extension. The powers above force these coefficients all zero mod $p^h$ for every $h$. The integral free two-column Tate pairing is perfect (its matrix is invertible by its residual local Tate specialization as in R27), and $\Lambda/I^3$ is finite free over $\mathcal O$. Hence the original assertion follows. If $X_d\in I^3$, restriction and the R37 closed-point calculation give zero whole-curve character at every precision, hence zero universal inertia and zero line characters. In particular a nonzero Witt character, even if its first several finite reductions vanish, forces finiteness of the original usual group at that prime by R20. The horizontal problem is to prove at least one of these two specific systems nonzero at infinitely many primes.

**Primary reference for the geometric realization.** The finite group Lang torsor and its norm formula are proved in R37; compare [Cunningham–Roe](https://doi.org/10.1017/S1474748015000286). The Lubin–Tate upper filtration and the subgroup formula are the usual local reciprocity and Herbrand theorems.
