# The first ordinary logarithmic digit as an unweighted trace on one opposite isogeny

Use the original $C=\sigma^d R$, $d=90$, $R=R_C$ on $E_1:y^2=x^3+1$, with rational Néron differential $\omega=dz$, $D=d/\omega$ and $C(0)=0$. Fix a sufficiently large good split prime $p$. Choose the generator $\pi$ at the study place to be the actual arithmetic Frobenius endomorphism of $E_1$ on its reduction over $\mathbf F_p$; $p=\pi\bar\pi$. The finite old multiplier in the ordinary Euler formula is taken with this same generator and $\kappa=\eta_{\pi,C}/\bar\pi$. All reductions and congruences below are at the study place over $\pi$, with $v(p)=1$. Put $\phi=[\bar\pi]$, of degree $p$ and étale there. Let $\psi_\phi$ be the algebraic division function with leading term $\bar\pi z^{1-p}$ and divisor $\phi^*[O]-p[O]$.

For $P\in E_1[\bar\pi]\setminus\{O\}$ put
$$
 s(P)=C_{\bar\pi}(P),\qquad
 B(P)=\frac{D^2\psi_\phi(P)}{2D\psi_\phi(P)} .
$$
These are in the unramified-at-study-place algebra of the opposite ray; $s(P)$ is the algebraic value with the physical conjugate-prime sigma frame. Write $M=\int_{\mathbf Z_p^\times}\log\langle x\rangle/\log(1+p)\,d\nu_{\pi,C}(x)$ for the original normalized logarithmic tangent. Then
$$
 M^p\equiv\kappa^p
 \sum_{P\in E_1[\bar\pi]\setminus\{O\}}
     s(P)\left\{\frac{\bar\pi B(P)^{1-p}-1}{p}
        -\frac{\bar\pi}{d B(P)^p}\frac{DR(P)}{R(P)}\right\}\pmod p .
 \tag{1}
$$
The sum is the full, unweighted finite étale trace. Each first quotient by $p$ is integral on its own. In the second term $s(P)DR(P)/R(P)$ means $\sigma_{\bar\pi}(P)^dDR(P)$, which includes every possible zero on reduction. No choice of generator, Teichmüller representatives, or point on the $p^2$-ray occurs in (1). The formula supplies a necessary congruence for a vanishing tangent and an exact test for a unit tangent.

## The translation character of the étale kernel

Write $J=D\log\psi_\phi$ in the special fibre $E/k$, $k=\overline{\mathbf F}_p$. For a nonzero $T\in\ker\phi$ its translation difference is a constant
$$
                     J(P+T)-J(P)=c_T\ne0.                           \tag{2}
$$
Indeed the divisor of $\tau_T^*\psi_\phi/\psi_\phi$ is $p([O]-[-T])$. This function is not a $p$th power since $[O]-[-T]$ is not principal. Its logarithmic differential has no pole and is nonzero, hence equals $c_T\omega$. The constants are additive in $T$, giving an injective $\mathbf F_p$-linear map on the order-$p$ geometric kernel. The Laurent constant of $J$ at $O$ is zero by parity. At a nonzero simple root of the division function the Laurent constant in the translated odd Néron parameter equals $B(T)$. The simple poles at $O$ and $T$ have equal residues after reduction since $1-p\equiv1$. Thus
$$
              B(T)\equiv c_T\pmod p,\qquad
              B([u]T)\equiv uB(T)\pmod p.                            \tag{3}
$$
The lifts and these quotients are integral: the opposite kernel has good étale reduction and the division function has unit leading coefficient and distinct simple roots there. Arithmetic Frobenius acts on its points by $[\pi]$. Since $J$ is over the residue field of $K$ and $\pi$ acts on the opposite kernel by the integer $\pi\bmod\bar\pi$, equations (2)–(3) imply
$$
                         B(P)^p\equiv\bar\pi B(P)\pmod p.             \tag{4}
$$
Here $\pi\bmod\bar\pi$ equals $\bar\pi\bmod\pi$ in the common prime field. This proves the individual integrality asserted under (1).

## The true relative translation sums

Temporarily work entirely in the special fibre. Use also $s(P)$ for the reduction of the opposite-ray value at any geometric étale $p$-power point. Put
$$
                          r(P)=R(P)^p/\psi_\phi(P)^d\in k(E).
$$
The opposite sigma division and [the exact opposite-ray cylinder identity](2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) yield
$$
 \begin{split}
        s(P)^p&=\sigma_{\bar\pi}(\phi P)^d\,r(P),\\
        \sum_{i\in\mathbf F_p}s(P+iT)&=\kappa^{-1}
                     s\big(([\bar\pi]/[\pi])P\big),\\
        \sum_{i\in\mathbf F_p}r(P+iT)&=\kappa^{-p}R(\phi P).
 \end{split}                                                        \tag{5}
$$
The quotient endomorphism in the middle line is on the geometric étale $p$-primary points, where $[\pi]$ is invertible. For a point of order at least $p^2$ the right generator is the actual parent of the original cylinders. These points suffice: use $[\bar\pi]Q'_{h+1}=[\pi]Q'_h$ and sum the masses over the $p$ children. Opposite-ray Galois equivariance and the rational section $C$ give $s(P)^p=s([\pi]P)$ in the reduction. Raise the middle identity to its $p$th power, cancel $\sigma_{\bar\pi}(\phi P)^d$ by the first identity, and use density of the infinite étale torsion to obtain the last identity of rational functions. The cancellation is made away from finitely many points and then extends as an identity.

Since $Dr=-dJr$, equations (2) and (5) give the exact weighted formula
$$
 \frac{\sum_i i r(P+iT)}{\sum_i r(P+iT)}
     =-\frac{1}{c_T}\left(J(P)+\frac{\bar\pi}{d}
                                        \frac{DR}{R}(\phi P)\right). \tag{6}
$$
Indeed summing $(J(P)+ic_T)r(P+iT)$ differentiates the last sum in (5) with the factor $-1/d$. After multiplication by the denominator this holds at a zero of the parent as well. All the other relative powers can equally be retained. In the truncated invariant Taylor variable $z$ through degree $p-1$ one has
$$
 \sum_{i\in\mathbf F_p}\exp(-dc_T i z)\,r(P+iT)
    =\kappa^{-p}R(\phi P+\bar\pi z)
                   \left(\frac{\psi_\phi(P+z)}{\psi_\phi(P)}\right)^d
                    \pmod {z^p}.                                    \tag{7}
$$
Here $f(P+z)$ denotes $\sum_{j<p} D^jf(P)z^j/j!$. The exponential is truncated at the same degree. Its sign follows from the logarithmic derivative of $r(P+iT+z)$ relative to $r(P+z)$, equal to $-dc_T i$. Coefficient comparison through $p-1$ integrates this constant with no denominator divisible by $p$. The $p$th-power numerator of $r$ contributes only its constant in this truncation. Equation (7) yields the moments of $i^j$ for every $j<p$; only its linear term is used for (1).

## Removing the wild division and the discrete logarithms

Take the true generator $P_2=Q'_2$ of the opposite $p^2$-ray temporarily and put $A=\phi P_2$, $T=[p]P_2=[\pi]A$. Every unit modulo $p^2$ is $n_u(1+p)^i$ with $u\in\mathbf F_p^\times$, $i\in\mathbf F_p$, where $n_u$ is an integral lift of the Teichmüller representative of $u$ modulo $p^2$. Since the reduced normalized logarithm on this class is $i$, the physical measure gives
$$
                M\equiv\kappa^2\sum_{u,i} i\,
                           s([n_u]P_2+[ui]T)\pmod p.                \tag{8}
$$
Reindex $ui$ in each inner sum, take the $p$th power and apply (5)–(6). This gives
$$
 M^p\equiv-\frac{\kappa^p}{c_T}
 \sum_{u\ne0}\frac{s([u]A)}u
     \left(J([n_u]P_2)+\frac{\bar\pi}{d}\frac{DR}{R}([u]A)\right).
 \tag{9}
$$
These equations can be used after multiplying by $s([u]A)$ exactly as specified under (1). For $p\nmid n$ the commutation of $[n]$ and $\phi$ in the two normalized sigma division identities gives
$$
 J([n]P)=n J(P)+\frac{\bar\pi}{n}D\log\psi_n(\phi P)
                                                 \quad\text{in }k(E).
$$
In (9) the term $J(P_2)$ is common to all $u$. Its coefficient vanishes even before reduction:
$$
                 \sum_{u\ne0} s([u]A)=0.
$$
Indeed this is the first-layer mass of all units divided by $\kappa$, using (2) of the Fourier comparison and the fact that $A$ is a generator of the same cyclic group as $Q'_1$. We obtain
$$
 M^p\equiv-\frac{\kappa^p\bar\pi}{c_T}
   \sum_{u\ne0}s([u]A)\left(
       \frac{D\log\psi_{n_u}(A)}{n_u^2}
                +\frac{1}{d n_u}\frac{DR}{R}([u]A)\right)\pmod p.    \tag{10}
$$
The division logarithms in (10) are integral at $A$ because the unit multipliers $n_u$ are prime to $p$ and $A$ remains a nonzero $p$-point on reduction.

There is a mixed-characteristic identity at the simple division roots which removes $n_u$ completely. In the opposite ordinary frame,
$$
        B(P)=-p\zeta_{\bar\pi}(P),\qquad
 \frac{D\log\psi_n(A)}{n^2}=
             \frac{B(A)-n^{-1}B([n]A)}p .                            \tag{11}
$$
For the first identity take the Laurent constant at $P$ of $D\log\psi_\phi=\bar\pi\,\zeta_{\bar\pi}\circ\phi-p\zeta_{\bar\pi}$. The constant at the identity of the first term in its translated parameter is zero. The second identity follows from $D\log\psi_n=n\zeta_{\bar\pi}\circ[n]-n^2\zeta_{\bar\pi}$. Both are algebraic identities, by the torsion division formulas. The term $B(A)/p$ in (10) multiplies the exact zero mass and can be removed before reduction. By (3) and the unramified integral structure,
$$
        n_u^{-1}\equiv B(A)^p/B([u]A)^p \pmod{p^2}.
$$
In fact $B([u]A)/B(A)$ has residue $u$ and its $p$th power agrees with the Teichmüller $n_u$ modulo $p^2$. Thus (10) equals
$$
 \frac{\kappa^p\bar\pi B(A)^p}{p\,c_T}
 \sum_{P\in E_1[\bar\pi]\setminus\{O\}}
    s(P)\left(B(P)^{1-p}
            -\frac{p}{d B(P)^p}\frac{DR(P)}{R(P)}\right)\pmod p.
$$
Use any unit lift of $c_T$ in this expression. By (3)–(4), $B(A)^p\equiv c_T$ as $T=[\pi]A$. The sum in the numerator is divisible by $p$: by (4) its first term is the fixed scalar $\bar\pi^{-1}$ times the zero mass modulo $p$, and the second is integral after removing its displayed factor $p$. Finally subtract the same constant mass before the division by $p$. This proves (1). In particular no regular value of a different theta section at a new auxiliary mark was substituted for the original finite trace. Infinitely many primes with nonzero (1), or a higher nonzero digit when its first digit vanishes, remain to be proved.
