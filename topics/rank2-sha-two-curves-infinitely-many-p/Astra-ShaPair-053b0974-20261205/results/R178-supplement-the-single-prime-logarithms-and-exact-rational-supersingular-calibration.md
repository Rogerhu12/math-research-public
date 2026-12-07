# The single-prime logarithms and exact rational calibration of the supersingular divisor

Use the primitive curve, infinity orbit, fixed Fourier minor $J$, and Néron-normalized original marked functional of the corrected R178. The original test is a section of $\omega=W(C_{\mathrm{cusps}})$ with its fixed simple $W$-poles at all cusps. Their Tate constants pair to zero with the cuspidal tangent and all R170 representatives. The affine geometric lattices below retain these fixed cusp principal parts, while all homogeneous corrections remain in $W(C_L-S)$. The tame level is $N=4\ell$, with $\ell=137$ or $73$, the nebentypus is $\epsilon=\chi_{-4}\chi_\ell$, and the Gaussian field is $K=\mathbf Q(i)$. Fix a sufficiently large irregular split study prime $p$, hence $\chi_\ell(p)=1$, a Gaussian embedding at $p$, and $\mathcal l_p(x)=\log_p(x)/\log_p(1+p)$ on $p$-adic units. The tangent is $D_{i,p}=\partial_T(H_--H_+)(0)$ in R165's weight variable $T=(1+p)^m-1$. All old signs below are values of its actual quadratic character $\eta=\eta_\delta$, conductor $(\delta)$ above $\ell$. We use the finite character on ideals and the single normalized ideal theta series; thus no extra count of four unit generators is made.

Rationally one can prescribe every prime exponent while retaining the full characteristic-zero supersingular interpolation. The integral loss of a right inverse treating all targets at once is at least linear in the precision, unconditionally. The possible arithmetic question concerns a selected affine target for the fixed original CM charges; its congruence is (5).

### The complete coefficient table

Let $\mathcal R$ consist of $\ell$ and those split rational primes $r=\lambda\bar\lambda$, away from $N$, for which $\chi_\ell(r)=-1$. Make one fixed choice of $\lambda$ for each such $r$. Put $\beta_r=\bar\lambda/\lambda$. At the old prime take $\lambda=\bar\delta$, the ideal prime to the conductor, so $\beta_\ell=\delta/\bar\delta$. Changing a unit generator changes the quotient by a root of unity and has no effect. Distinct $\beta_r$ are multiplicatively independent modulo roots of unity by their prime-ideal divisors. Every $\mathcal l_p(\beta_r)$ is defined and nonzero: $p\notin\mathcal R$, and a unit in $\mathbf Q_p^\times$ with zero logarithm is a root of unity.

There are integral vectors $e_p(n)=(e_{p,r}(n))_{r\in\mathcal R}$, $e_p(0)=0$, each supported on at most one prime dividing $n$, such that
$$
                 a_n(D_{i,p})=\sum_r e_{p,r}(n)\,\mathcal l_p(\beta_r).
                                                                        \tag{1}
$$
The following rules for $n>0$ include all local Euler factors. For each prime-power factor $s^k\parallel n$, form a value $A_s(k)$ and a vector $E_s(k)$. Then
$$
    e_p(n)=\sum_{s^k\parallel n}E_s(k)
                             \prod_{t^b\parallel n,\ t\ne s}A_t(b).
$$
The empty sum is zero. Here ${\bf e}_r$ denotes the indicated coordinate unit.

* For a good split $s\ne p$ with $\chi_\ell(s)=+1$, let $e=\eta((\lambda))=\eta((\bar\lambda))$. Take $A_s(k)=(k+1)e^k,\ E_s(k)=0$.
* For a good split $r\in\mathcal R$, put $e=\eta((\lambda))=-\eta((\bar\lambda))$. If $k$ is even take $A_r(k)=e^k,E_r(k)=0$. If $k$ is odd take $A_r(k)=0,E_r(k)=(k+1)e^k{\bf e}_r$. Indeed the anti-log sum is $e^k\sum_{j=0}^k(-1)^{k-j}(2j-k)\mathcal l_p(\bar\lambda/\lambda)$ over the ideals $(\lambda)^j(\bar\lambda)^{k-j}$.
* At an inert $s$, odd $k$ gives $A_s(k)=0$; even $k$ gives $A_s(k)=\chi_\ell(s)^{k/2}$, since the ideal is $(s)^{k/2}$. Always $E_s(k)=0$.
* At 2 the unique ideal is $(1+i)^k$. Thus $A_2(k)=\eta((1+i))^k$, with the actual signs $+1,-1$ at the two levels, respectively. Its angular quotient is a fourth root of unity, so $E_2(k)=0$.
* At $\ell$ the only surviving ideal is $(\bar\delta)^k$: $A_\ell(k)=\eta((\bar\delta))^k,\ E_\ell(k)=k A_\ell(k){\bf e}_\ell$. This is a one-sided ramified factor.
* At the ordinary $p$ take $A_p(k)=\alpha^k,E_p(k)=0$, $\alpha=\eta((\pi))=\eta((\bar\pi))$. Indeed the two single-sided ordinary stabilizations leave conjugate ideal endpoints and exactly the same analytic local eigenvalue $\eta((\pi))\langle\pi_{\rm unit}\rangle^m$ on this weight branch (the finite Teichmüller power is fixed). Their weight-zero specializations agree. The derivative of this common factor therefore cancels in the signed difference. In particular $a_{p^k n'}(D)=\alpha^k a_{n'}(D)$ for $p\nmid n'$, including both prime orientations. No logarithm at the moving prime remains.

These rules are the product rule for the two signed deformations; common scalar derivatives cancel. An inert odd exponent kills the entire coefficient. Two odd mismatch exponents also kill it. With one odd mismatch exponent only its own vector survives; with none only the one-sided old $\ell$ can contribute. Except at multiples of $p$ the displayed integers are independent of the study prime. For $p\mid n$ the ordinary rule replaces the good-split primitive value $(k+1)\alpha^k$ by $\alpha^k$. In the window $n\le L\ll_{\rm old}ap$ only $O_{\rm old}(a)$ indices are affected.

For $L\ge\ell$ the integral span of the rows $e_p(n)$, $0\le n\le L$, is exactly
$$
        \mathbf Z{\bf e}_\ell\ \oplus\
                 \bigoplus_{\substack{r\in\mathcal R,\ r\le L\\r\ne\ell}}
                                      2\mathbf Z{\bf e}_r.                  \tag{2}
$$
The mismatch coefficients are all even; the row $n=r$ gives the signed 2 in its own coordinate, and the row $n=\ell$ gives the signed 1. Each $j\in J$ has $e_p(j)=0$ already as an integral vector, by the split-matched and inert rules. This describes the whole coefficient array before imposing the supersingular jets.

### Keeping every jet and prescribing every prime exponent over $\mathbf Q$

Write $C_L=(L+1)\sum_{c\in\mathcal C_\infty}[c]$ on the primitive fine curve, and $W=K_X\otimes\omega^{-1}$. The $L+1$ permits the $dq/q$ Laurent coefficient indexed by $n=L$; $n=0$ is included. Let $S$ be the full effective divisor $N_{p,a}\operatorname{div}(E_{p-1})$ used in R178, in characteristic zero. For a test $u$ in R178's types with complete polar part $i\sum_{n=0}^L x_n q^{-n}$ at the primitive infinity cusp, set
$$
                 {\bf m}(u)=\sum_{n=0}^L x_n e_p(n).                       \tag{3}
$$
For the descended rational type $x_n\in\mathbf Q$; the other infinity charts are determined by diamonds. Sections regular at the infinity orbit give zero in (3). The complete cusp reading on the ordinary tangent is $i_p d_\infty\,{\bf m}(u)\cdot(\mathcal l_p(\beta_r))_r$, with $d_\infty=\varphi(N)/2$.

For a fixed old constant $C$, any $L\ge C(1+\deg S)$ includes $J,\ell$ and satisfies
$$
  {\bf m}:H^0\big(X,W(C_L-S)\big)_{\rm indicated\ types}
       \longrightarrow \mathbf Q^{\{r\in\mathcal R:r\le L\}}
                 \quad\hbox{is onto over }\mathbf Q.                       \tag{4}
$$
This statement concerns characteristic zero, including its pole divisor. We prove it with the single good Hecke operator $T_3$.

Over $\overline{\mathbf Q}$, extend each coefficient column to the formal series $\mathcal E_r(q)=\sum_{n\ge0}e_{p,r}(n)q^n$. These need not be modular forms. In the weight-one good Hecke formula they do satisfy $T_3\mathcal E_r=0$ term by term. Indeed $3$ is inert in $K$ and is prime to $N,p$. The table gives $e_{p,r}(3n)+\epsilon(3)e_{p,r}(n/3)=0$, with a nonintegral index giving zero, because $\chi_\ell(3)=-\epsilon(3)$. Their constant terms vanish as well.

If (4) fails, a nonzero combination $\mathcal E=\sum_{r\le L}d_r\mathcal E_r$ annihilates the complete polar parts of $H^0(W(C_L-S))$. To see the precise dual, place its truncation through $q^L$ in the jet space of $\omega(S)|_{C_L}$, and propagate the jet from the primitive cusp through the diamond orbit with character $\epsilon$. The residue sum against a test is $i d_\infty$ times its prescribed pairing. The other diamond types pair to zero. The R176 rational type spans this diamond space over $\overline{\mathbf Q}$ by descent, with a fixed quadratic twist. The exact sequence for $\omega(S-C_L)\subset\omega(S)$ and Serre duality now lift the entire jet to $f\in H^0(X,\omega(S))_\epsilon$. In particular $a_n(f)=a_n(\mathcal E)$ for every $0\le n\le L$, including zero.

Consequently $T_3 f$ vanishes at the primitive cusp to order at least $\lfloor L/3\rfloor+1$. Its poles are bounded by the pushforward under one degree-four Hecke degeneracy of the pullback of $S$ under the other; the total degree is at most $4\deg S$. Indeed each input pole contributes at most its multiplicity on each of the four lifts, and the normalized trace creates none elsewhere. At all cusps the form remains regular. Choose $\lfloor L/3\rfloor>\deg\omega+4\deg S$; the degree of the line then forces $T_3 f=0$. In characteristic zero Schaeffer's Hecke-stability theorem implies that this $f$ is holomorphic: its span is a finite-dimensional $T_3$-stable space of modular ratios. A meromorphic weight-one section with these finite poles is a modular ratio, by multiplying by a sufficiently high-weight section vanishing on its polar divisor. See G. J. Schaeffer, *Hecke stability and weight 1 modular forms*, Math. Z. **281** (2015), 159–191, Theorem 1.1(a), [published record](https://doi.org/10.1007/s00209-015-1477-9), [author version](https://arxiv.org/abs/1406.0408). Now $a_j(f)=0$ for every $j\in J$, as every $\mathcal E_r(j)=0$. The invertible minor of R178 gives $f=0$, and (2) gives $d_r=0$ for every $r\le L$, a contradiction. This proves surjectivity over the algebraic closure; all coefficient and jet maps are defined on the indicated rational descent, so (4) follows over $\mathbf Q$.

For each $p,a$, choose $L\ll_{\rm old}ap+1$ satisfying that bound as well as R178's interpolation bound. First correct $h$, the fixed original test, to cancel exactly on $S$ using the R178 restriction sequence. The divisor $S$ is defined in characteristic zero by the rational level-one Eisenstein form; its disjointness from the fixed CM polar supports follows from ordinary reduction at this $p$. This first interpolation can be performed over the rational descended space; integrally at $p$ the restriction map is already surjective in R178. By (4) a further rational correction with zero on $S$ now prescribes the entire vector (3) arbitrarily, preserving the fixed original CM charges. In particular any one fixed coefficient vector of (2) can be retained and every other prime coefficient removed. In contrast to (2), (4) is not asserted on an integral lattice.

### The denominator measured by the original period

For a rational vector ${\bf b}$ integral at $p$, let $t_{p,a}({\bf b};h)$ be the minimum $t\ge0$ such that such a corrected test $u$, with ${\bf m}(u)={\bf b}$, has $p^t u$ integral in the geometric lattice with its prescribed pole bounds. This minimum is finite by (4). Fix the previous exclusions, and use one uniform integral model containing the fixed $h$. For every $p,a$,
$$
 t_{p,a}({\bf b};h)+
 v_p\left(M'_i(0)+i_p d_\infty\sum_r b_r\mathcal l_p(\beta_r)\right)
             \ \ge\ a .                                                       \tag{5}
$$
Indeed $p^t u$ vanishes along the full lifted pole divisor $S$ and is integral, so its product with R170's integral representative has no supersingular residue. More explicitly this vanishing also holds integrally: the jet restriction to the flat Cartier subscheme $S$ is zero after inversion of $p$, and its target is torsion free. At the old simple poles and at every cusp one can therefore use R170's congruence to precision $p^a$ against the integral test. The old residue is $p^tM'_i(0)$ and the cusp residue is $p^t i_pd_\infty{\bf b}\cdot(\mathcal l_p(\beta_r))_r$, giving (5).

If $M'_i(0)=0$, selecting a single fixed $\beta_r$ with exponent $1$ forces $t_{p,a}\ge a-v_p(\mathcal l_p(\beta_r))$ at this study prime, for $p\nmid d_\infty$. Even unconditionally the integral right inverse for *all* vectors in (4) must have loss growing at least $a-O_{p,r}(1)$: apply the same argument to a test with no marked poles, vector ${\bf e}_r$, and the nonzero logarithm of $\beta_r$. Thus rational single-prime calibration is exact, while an integral estimate uniform over all calibration targets with slope less than one is impossible. A bound for the individual affine problem with its actual fixed CM charges would be a different assertion. For the zero target itself, (5) gives $t_{p,a}(0;h)+v_p(M'_i(0))\ge a$; it is vacuous under exact vanishing. If one instead allows a single rational exponent $b_a$ to vary with $a$ at a fixed $r$, any sequence with $a-t_{p,a}\to\infty$ necessarily satisfies $b_a\to -M'_i(0)/(i_pd_\infty\mathcal l_p(\beta_r))$ in $\mathbf Q_p$. This necessary affine relation does not supply an integral preimage or a nonzero limit. No passage from the finite prime logarithms to an exact fixed algebraic-unit formula for $M'_i(0)$ is used here.
