# A fixed rational function for the two-prime mixed central coefficient at ordinary and supersingular study primes

Let $E=E_1:y^2=x^3-x$, with $\omega=dx/(2y)$. Choose the positive real period $\Omega$ such that $E(\mathbf C)=\mathbf C/(\Omega\mathbf Z[i])$ with $\omega=dz$, $x=\wp,\ y=\wp'/2$. For $C=d$ and $C=5\cdot311d$, $d\in\{137,219\}$, write $\psi_C$ for the ideal Hecke character of $E_C$, and let $\mathcal O_K=\mathbf Z[i]$. Choose a positive rational integer $f=f_C>2$ divisible as an ideal by the conductor of $\psi_C$, having exactly its rational prime support. The conductor is stable under conjugation. Hence no Euler factor of the primitive $\psi_C$ is lost at a fixed good prime by this choice. The same $f_C$ works for every $p,s,\ell,m$. On $(\mathcal O_K/f)^\times$ define the finite character $\epsilon_C$ by $\psi_C((b))=\epsilon_C(b)b$. It has values in $\mu_4$ and restricts on $\mu_4$ to inversion. Put $a_t=\epsilon_C(\bar t)$ and $T_t=\Omega t/f$ on $E$. The following explicit function is independent of the choices of representatives in its sum:
$$
 r_C(Z)=\sqrt C\,\left\{\frac{4f L(\psi_C,1)}{\Omega}
    -4\!\!\sum_{t\in(\mathcal O_K/f)^\times/\mu_4}
      \frac{a_t\,x(T_t)y(T_t)}{x(Z)^2-x(T_t)^2}\right\}.
 \tag{1}
$$
It belongs to $\mathbf Q(x^2)$, with genuine simple poles on $E$ at the displayed primitive old torsion orbit. In the $d$ branch its constant at $O$ is exactly zero. For $5\cdot311d$ it is nonzero, by the fixed central-value certificate.

Fix the two genuine inert ring-class primes $s,\ell$ of the point-lattice comparison, $m=p^a\mid(s+1,\ell+1)$. Write $G=C_m\times C_m$. An element $b\in(\mathcal O_K/q)^\times$, for $q=s,\ell$, is sent to its original ring-class angle $\langle b\rangle_q$ in the actual quotient of $(\mathcal O_K/q)^\times/\mathbf F_q^\times$. These maps kill all Gaussian units in the odd quotient, including the diagonal units in the full ring-class group. Fix the Artin convention so that the ideal character $\chi$ at an ideal $(b)$ evaluates on this label; simultaneous inversion of label coordinates changes both the written curve formula and the point comparison accordingly. The positive sign in (2) below comes from conjugating the Gaussian ideal generator explicitly. Define
$$
 \mathscr R_C=
 \frac{\epsilon_C(s\ell)}{4fs\ell}
 \sum_{\substack{b\in(\mathcal O_K/s)^\times\\ e\in(\mathcal O_K/\ell)^\times}}
 r_C\!\left(\frac{\Omega b}{s}+\frac{\Omega e}{\ell}\right)
       [\langle b\rangle_s,\langle e\rangle_\ell].
 \tag{2}
$$
Both indices run over the full punctured torsion groups. The denominator 4 is the number of Gaussian generators of an ideal, even when both characters are imprimitive. No angular group order is divided out. At these inert primes $\epsilon_C(s)=\epsilon_C(\ell)=-1$. For every character, including the two axes and the center,
$$
 \mathscr R_C(\chi)=\frac{\sqrt C}{\Omega}L(\psi_C\chi^{-1},1)
                 \prod_{\substack{q=s,\ell\\\chi_q=1}}(1+q^{-1}).
 \tag{3}
$$
The coefficients of $\mathscr R_C$ belong to the integers of the maximal unramified $p$-adic extension at every sufficiently large good $p\ne s,\ell$, including inert $p$. At an ordinary place (3) differs from the normalized full Katz element $\Theta_C$ in (5) of the preceding comparison by $\sqrt C/\Omega_p$. The quotient is a unit at all allowed ordinary places. At inert $p$ the construction uses the finite group ring and the ordinary period never enters.

## The completed Eisenstein sum and the old rational function

For a square lattice $\Lambda$ use $E^*(z;\Lambda)$ given by continuation to $h=1$ of $\sum_{\lambda\in\Lambda}\overline{z+\lambda}|z+\lambda|^{-2h}$ away from the lattice. The series converges absolutely for $\Re h>3/2$. Standard Eisenstein--Kronecker continuation gives a periodic function equal to the Weierstrass zeta function plus a real-linear function of $z$; it has one simple pole with residue 1 on the torus. Its positive real scaling at $h=1$ is $E^*(tz;t\Lambda)=t^{-1}E^*(z;\Lambda)$. Equivalently, the continued difference at two translates is given by the zeta addition formula. See Bannai--Furusho--Kobayashi, *p-adic Eisenstein–Kronecker series for CM elliptic curves and the Kronecker limit formulas*, §§2--3; their Theorem 3.8 and Corollary 3.9 give algebraicity of the targeted torsion values in the algebraic uniformization.

Let $F_C(z)=\sum_{t\in(\mathcal O_K/f)^\times}a_t E^*(z+T_t;\Omega\mathcal O_K)$. The sum of the $a_t$ vanishes because $a_{-t}=-a_t$; thus both the nonholomorphic term depending on $\bar z$ and any linear term depending on $z$ cancel. The remaining constant is retained. From the addition formula one has exactly
$$
 F_C(z)=F_C(0)+\frac12\sum_{t}a_t
     \frac{\wp'(z)-\wp'(T_t)}{\wp(z)-\wp(T_t)}.
$$
The terms with $\wp'(z)$ cancel in each pair $t,-t$. Use $a_{it}=ia_t$ and $(x(iT),y(iT))=(-x(T),iy(T))$ to sum the remaining four terms in each $\mu_4$-orbit. This gives the rational-function part in (1), divided by $\sqrt C$. No residue vanishes: $x(T_t)y(T_t)\ne0$ at these primitive points of order $f>2$, and the fibers of $x^2$ away from the branch points are exactly the displayed four-point orbits.

For any positive integer $N$ divisible by $f$, the ideal series with primes dividing $N$ removed can be written, away from its continuation point,
$$
 L_{(N)}(\psi_C\chi^{-1},h)
 =\tfrac14\sum_{(b,N)=1}
        \epsilon_C(\bar b)\chi((b))\,\bar b/|b|^{2h}.
$$
This is just the sum over the four generators of each ideal followed by reindexing $b\mapsto\bar b$. In particular the inverse of the original anticyclotomic character becomes $\chi$. Group this series by the invertible residue classes mod $N$, then continue the finite sum to $h=1$. Rescaling the lattice gives
$$
 \frac{L_{(N)}(\psi_C\chi^{-1},1)}{\Omega}
 =\frac1{4N}\sum_{b\in(\mathcal O_K/N)^\times}
              \epsilon_C(\bar b)\chi((b))\,E^*(\Omega b/N;\Omega\mathcal O_K).
 \tag{4}
$$
On the right, $\chi((b))$ means its finite residue label on representatives prime to $N$, and the equality holds whenever its conductor divides $N$. First take $N=f,\ \chi=1$ to determine $F_C(0)=4fL(\psi_C,1)/\Omega$. For $N=fs\ell$ write $b/N=t/f+x/s+y/\ell$ by CRT, with $x,y$ denoting residue indices here. Modulo $f$, $b=s\ell t$. At $s,\ell$ the extra multipliers $f\ell,fs$ are rational units in the respective residue fields and have angular label one. Equation (4) gives (2)--(3). Primes dividing $f$ are primitive bad places, and at each omitted unramified inert prime $q$ the restored local character on the principal rational ideal $(q)$ is one and $\psi_C((q))=-q$.

For the rational descent, $\psi_C=\psi_1(\chi_C\circ\mathbf N)$ with $\chi_C$ the Dirichlet character for the fixed quadratic twist. At an element of ${\rm Gal}(\overline K/K)$ acting by $g$ on $E[f]$, one has $\epsilon_C(\bar g)=\chi_C(\mathbf N g)$: on ideals prime to $2f$ the $\psi_1$-generator is primary, its conjugate remains primary, and extension to the finite image follows by Frobenius density. This factor is the action on $\sqrt C$. Relabeling the partial fractions under Galois gives the same quadratic factor, so the normalized nonconstant part in (1) belongs to $K(x^2)$. The constant has the same descent: $E_C$ is the real quadratic twist of $E_1$, its real period is $\Omega/\sqrt C$ up to the fixed rational choice of integral differential and the number of real components, and $L(E_C,1)$ divided by that period is rational by the modular-symbol path from 0 to infinity (Manin--Drinfeld). Equivalently this is the constant from the fixed normalized rational elliptic differential. Complex conjugation exchanges $t,\bar t$ and conjugates their coefficients, hence fixes (1). This proves $r_C\in\mathbf Q(x^2)$.

Choose a good study prime outside the fixed old denominators of (1) and of the models. The old marked torsion is finite étale, as are the two auxiliary torsion groups. Since their orders are pairwise coprime, $Z=\Omega b/s+\Omega e/\ell$ retains order $s\ell$ on reduction. It cannot reduce to $O$ or a point with $x(Z)^2=x(T_t)^2$. In particular every summand in (2) is integral on the model, every coefficient lies in the maximal unramified extension, and the factor $4fs\ell$ is a unit. This argument applies with no ordinary condition.

## The original coefficient and its field after reduction

In the full order write $J=(u-1)(v-1)$. The two one-prime axes vanish for $\mathscr R_d$ by their negative functional-equation signs. Its center vanishes by $L(E_d,1)=0$. Thus $\mathscr R_d=J\mathscr H_d$, uniquely in the same quotient order as in the point/Katz comparison. The donor has the same central correction as there after multiplication by $\sqrt{5A}/\Omega_p$ in the ordinary formula, or directly from (3) at the trivial character, and the old positive Euler at 5 is retained. At either splitting type the identical integral division by $J$ gives the lower bound $2/(p-1)$ at every order-$p$ mixed character. The rank-zero augmentation BSD product, two Tamagawa factors, and true primitive lower-level points are exactly those of the preceding proof and apply also at inert good $p$ under the same point-packet hypotheses. Therefore the donor quotient is a unit and $\mathscr H_d$ generates the ideal $(F_mF_m^\dagger)$ after unramified scalar extension, up to the fixed period change $\sqrt d/\sqrt{5A}$. The same truncated-valuation and additive-order statements hold; in the inert case Gaussian conjugation is an automorphism of the one coefficient DVR.

The normalization in (1) also gives descent after taking the mixed derivative. Over $K$ a Galois element acts on the two division groups by scalar multiplication on each CM module. In (2) reindexing changes the group-ring element only by an overall group translation. Complex conjugation acts by simultaneously inverting the two angle coordinates because the chosen generators $\Omega/s,\Omega/\ell$ are real. On dividing a double-augmentation element by $J$, a translation is a unit with augmentation 1; inverting both coordinates multiplies $J$ by $(uv)^{-1}$, also of augmentation 1. Thus $\epsilon_m(\mathscr H_d)$ lies in $\mathbf Z_p/m$, not just its unramified extension: it is fixed by the arithmetic Frobenius on that extension (and all finite label changes above). In explicit terms one may choose any integral lifts of the two group logarithms $j_s,j_\ell$, sending $u,v$ to 1 in their respective factors, and compute
$$
 \epsilon_m(\mathscr H_d)=
 \frac{\epsilon_C(s\ell)}{4fs\ell}
 \sum_{b,e} j_s(b)j_\ell(e)
      \,r_d(\Omega b/s+\Omega e/\ell)\pmod m\qquad(C=d).
 \tag{5}
$$
The change of a representative of either logarithm is a multiple of $m$. Changing the two generators of the cyclic quotients multiplies (5) by the corresponding two units. Nonvanishing of (5) on a successful packet gives a true nonzero $F_m$-augmentation, hence the original R64 criterion at that study prime. Establishing such a packet outside every finite set of study primes remains open.

### Earlier source comparisons

R140 (04fdadffc6dcbd9faed251b5fec6fe9018122236) gives a dual-number Weil symbol for one split auxiliary and the original positive theta section, with auxiliary-division velocities involving the reference section. R147 (5714b7d6cbdef934190686948efe3373d70b981b) and its four supplements (6d63a1587391b3297844a38cbe3b03b3d61c70d6, 6d675694846e7c5363a3c032e2a33bed983d024d, 5cdefac32278b7ede2197bd46c2d0f615a277bad, 29bd166cc7c3f3bbf8d26cbeab7cb359cd9fe98f) give one split auxiliary's two angular Hecke columns, the completed ray periods and their fixed Hecke/Artin factors. The parent R1084 computations of the integral bicyclic point, integrated coefficient and low-order faces (f1f8dc2050689609a4e328b08a8c348ea136ac90, ac027feb693cfd8606a9d98184cb5e8c5716dfe4, 11517586ae102af397fc76d3b1361e010310819f) concern the parent curve and its ring-class point, and its ordered finite-row theorem e06c8a9b1f1e8192fd5e36126de85dfaae798426 concerns two prescribed cyclotomic inputs. Formula (2) instead interpolates the positive CM Hecke values of the current curves at every character of the two actual inert tame primes. Its all-good-prime integrality comes from a fixed rational function and disjoint prime-to-$p$ division loci.

Primary references: [Bannai--Furusho--Kobayashi, §§2--3](https://www.math.nagoya-u.ac.jp/~furusho/paper/BFK.pdf), Damerell, *L-functions of elliptic curves with complex multiplication I*, Acta Arithmetica 17 (1970), 287–301, and the ordinary and finite-level references of the preceding point/Katz comparison.
