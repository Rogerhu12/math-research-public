# R18: A fixed Gaussian definite form whose first residue is the original 219 test

**Proved intermediate result. The original infinitude problem remains open.**
2026-12-05. We use the usual Kummer local conditions throughout. All omissions of study primes below are from one fixed finite set.

## 1. The representation and the precise assertion

Use $K=\mathbb Q(i)$, the level-32 unitary CM character $\rho$, and the lattice $\Omega O_K$ for the arithmetic differential $dx/(2y)$ on $E_1$. Let $Q\equiv1\pmod8$ be a prime not dividing $2\cdot3\cdot73$, and put $G'=\mathbb F_Q^\times/\mu_4$. The identities in the full angular group precede the choice of a study prime.

Write $\tau_e=\chi_{-e}\circ N$ for $e=3,219$, with fundamental discriminants $-3,-219$, and $\chi=\chi_{73}$. Fix a Gaussian prime $\lambda_{73}$ above $73$. The quadratic ray character
$$
 \eta((\alpha))=\left({\alpha\bmod\lambda_{73}\over73}\right)
$$
is independent of the generator: $73\equiv1\pmod8$ makes all Gaussian units squares. It is ramified precisely at $\lambda_{73}$, trivial at infinity, and restricts to $\chi$ on rational ideles. The two conjugate residue symbols give
$\eta\eta^c=\chi\circ N=\tau_{219}\tau_3$.
Set
$$
 \xi=\tau_{219}\eta=\tau_3\eta^c,\qquad
 \Pi=\operatorname{AI}_{K/\mathbb Q}(\rho\xi).
$$
Its central character is $\chi$. For every character $\gamma$ of $G'$, the toric character $\eta\gamma$ has the required central restriction. Complete base change gives
$$
 L(1/2,\Pi_K\otimes\eta\gamma)
 =L_K(1/2,\rho\tau_{219}\gamma)
  L_K(1/2,\rho\tau_3\gamma^{-1}).                    \tag{1}
$$
Indeed the inducing characters are $\rho\xi$ and $(\rho\xi)^c$. Conjugating the ideals in the second Hecke series changes its finite weight to
$\xi\eta^c\gamma^{-1}=\tau_3\gamma^{-1}$. Both factors in (1) are primitive.

We construct below a fixed quaternionic form with Gaussian integer values, and a full angular vector
$H_Q\in\mathbb Z[i][G']$, each coefficient a sum of **eight** values from a fixed finite signed alphabet. A primitive cross product of the complete original $219$ resolvent and the rank-zero $3$ resolvent is, up to a fixed nonzero rational constant and a group translation, exactly $H_Q^2$. On the original regular ray, the reference resolvent is an integral unit. Therefore the first augmentation residue of the order-$p$ pushforward of $H_Q$ is nonzero exactly when the original $219$ test succeeds.

Neither the existence of that first residue nor its frequency is asserted. The proof also gives a constraint at every auxiliary $p^a$ depth under original usual primary infinitude.

## 2. One fixed Gaussian integral vector

Use the Hamilton quaternion algebra $B$ ramified at $2,\infty$, with its fixed embedding of $K$. At $2$, $\xi_2$ is unramified on the ramified quadratic extension $K_2/\mathbb Q_2$. It equals $\omega_2\circ N$, with $\omega_2$ the unramified rational character satisfying
$\omega_2(2)=\xi_2(1+i)$. Thus $\Pi_2$ is a fixed determinant twist of the level-32 CM representation. Removing this twist identifies its torus Hom for $\eta_2^{-1}$ with the already established division-algebra Hom for
$(\xi\eta)_2^{-1}=\tau_{219,2}^{-1}$ in R16.

Every $\gamma$ on $G'$ is trivial at this local torus: it is unramified, and the Gaussian uniformizer $1+i$ has ratio $i$, killed in $G'$. The Gaussian unit $i$ has ratio $-1$, already killed in $\mathbb F_Q^\times/\{\pm1\}$; these two statements are distinct.

At $3$, $\eta_3=\eta^c_3=1$, since $3$ is inert and $(3/73)=1$. The representation is the $\chi_{-3,3}(\det)$ twist of the unramified $E_1$ representation. At $73$ the two split inducing characters have conductor exponents $1,0$. The Jacquet–Langlands transfer to $B$ consequently has fixed classical level $32\cdot3^2\cdot73$.

Choose a finite adelic vector $\Phi$ with the $\eta_2^{-1}$ line at $2$, the twisted spherical line at $3$, the standard $K_0(73)$ new line at $73$, and spherical lines elsewhere, with trivial archimedean weight on the definite side. Label the branch where $\eta$ is ramified as the second diagonal entry at $73$. The newvector transforms by $\chi_{73}(d)$ for the bottom-right entry $d$, hence by $\eta_{73}^{-1}$ on all torus units. No translate at $73$ is used.

This vector can be scaled once to have Gaussian integer values. Here is a rationality argument on the actual definite space. Take a small normal-mod-center dyadic compact level in the smooth kernel, impose the indicated finite types, and first quotient the center only by the kernel of its quadratic character if necessary. This is a finite set. In its delta-function basis, all compact-type and central equations are integral permutation equations with signs. Unnormalized Brandt Hecke operators have integer matrices. The arithmetic Hecke eigenvalues of $\Pi$ belong to $K$: at split primes they are sums of Gaussian primary generators times the signs $\xi$, and at inert primes they vanish. By multiplicity one and the selected local one-dimensional lines, the simultaneous complex eigenspace is one-dimensional. The infinite family of equations has the same common kernel as a finite subfamily, by finite-dimensional descent. It is therefore defined over $K$. Clearing the finitely many denominators gives the stated fixed finite alphabet in $\mathbb Z[i]$.

Let $g_3$ translate the original vertex to one neighbor for the nonsplit unramified torus at $3$, and let $g_Q$ choose an off-apartment neighbor for the split torus at $Q$. Both determinants have valuation one at their respective primes. Put $g=g_3g_Q$. For
$$
 C=\operatorname{Pic}(\mathbb Z+3QO_K),
$$
let $e:C\to G'$ forget the conductor at $3$ and then take the angular quotient. Define
$$
 H_Q=\sum_{t\in C}\eta(t)\Phi(tg)[e(t)].             \tag{2}
$$
The product in a summand descends even when its two factors separately do not. Central characters cancel. Torus-unit factors cancel at $2,73$ by the chosen lines. At $3$, a torus unit preserving the selected neighbor has rational residue, with square norm, so the determinant twist is trivial there. At $Q$ the stabilizing torus units are precisely those of the conductor-$Q$ order, while $\eta_Q$ is unramified. The other local data are unramified.

Since $K$ has class number one, $C$ is the product
$(\mathbb F_9^\times/\mathbb F_3^\times)\times\mathbb F_Q^\times$
modulo the Gaussian global units of residual order two. Consequently
$|C|=2(Q-1)$ and $|G'|=(Q-1)/4$: each coefficient in (2) is a sum of exactly eight signed fixed values. No assertion that a character evaluation $H_Q(\gamma)$ lies in $K$ is needed; it usually lies in $K(\mu_{\operatorname{ord}\gamma})$.

## 3. All angular characters and the local factors

Use the general Hermitian Waldspurger formula of [Cai–Shu–Tian, §2, (2-1)](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf), with the central compatibility just checked. The normalized local factor is
$$
 \beta_v={L_v(1,\chi_K)L_v(1,\operatorname{Ad}\Pi)
       \over\zeta_v(2)L_v(1/2,\Pi_K\otimes\eta\gamma)}
 \int_{K_v^\times/\mathbb Q_v^\times}
 {\langle\Pi_v(t)v,v\rangle\over\langle v,v\rangle}
        (\eta\gamma)(t)\,dt .                       \tag{3}
$$

At $Q$, every nontrivial $\gamma\in\widehat{G'}$ has conductor exponent one at both split places. The normalized factor is
$Q/(Q-1)^2$, also with the possibly nontrivial unramified central character of $\Pi$. To see the latter directly, adjacency followed by its adjoint gives the determinant-valuation-zero spherical coefficient at distance two:
$$
 \phi_2={|a_Q(\Pi)|^2-Q-1\over Q(Q+1)} .
$$
For unitary Satake parameters $\alpha,\beta$,
$|a_Q|^2/Q=2+\alpha/\beta+\beta/\alpha$.
At an off-apartment neighbor the integral on torus units, with unit mass one, is
$(1-\phi_2)/(Q-1)$. On a shell of nonzero valuation the spherical distance is $|v_Q(t)|+2$, independent of the unit part; integrating the ramified angular character gives zero. Cancelling the two adjoint factors
$(1-\alpha/(\beta Q))(1-\beta/(\alpha Q))$
in (3) gives exactly $Q/(Q-1)^2$.

At $3$, move the determinant twist to the torus character; the result is the fixed old ramified-character neighbor integral from R16, nonzero. At $2$ and infinity the factors are fixed and nonzero by the specified torus lines. All other unmarked unramified factors are one.

At $73$, write $\Pi_{73}=I(\mu_1,\mu_2)$ with $\mu_1$ ramified, $\mu_2$ unramified, and
$(\eta\gamma)_{73}=(\omega_1,\omega_2)$ with $\omega_1$ unramified, $\omega_2$ ramified. Central compatibility says
$\mu_1\mu_2\omega_1\omega_2=1$.
For an additive character of conductor zero, [Schmidt, §2.4, (51)](https://math.ou.edu/~rschmidt/papers/gl2.pdf) gives the normalized Kirillov newvector
$$
 w(y)=1_{v(y)\ge0}\mu_2(y)|y|^{1/2}.
$$
The split torus modulo center acts by $w(y)\mapsto w(ty)$. Using the invariant unitary Kirillov pairing, Fubini gives its raw normalized integral as
$$
 {\left|\int w(y)\omega_1(y)\,d^\times y\right|^2
      \over\int|w(y)|^2\,d^\times y}
 =
 {|L(1/2,\mu_2\omega_1)|^2
      \over\int|w(y)|^2\,d^\times y}.               \tag{4}
$$
Absolute convergence follows from the displayed geometric tail. The other unramified inducing product is
$\mu_1\omega_2=(\mu_2\omega_1)^{-1}$; the two crossed products are ramified. Thus the numerator in (4) is the **complete primitive local base-change factor** in (3). It cancels for every unramified value of $\gamma_{73}$. The remaining adjoint, norm and measure factors are fixed positive constants.

Passing from the global torus integral to the unnormalized class sum multiplies by $|C|=2(Q-1)$ and a fixed measure constant. Its square cancels the moving denominator in the $Q$-factor. Hence one fixed $c_1>0$ satisfies, for every nontrivial $\gamma$,
$$
 |H_Q(\gamma)|^2
 =c_1 Q\,L_K(1/2,\rho\tau_{219}\gamma)
             L_K(1/2,\rho\tau_3\gamma^{-1}).         \tag{5}
$$
At $\gamma=1$, the period vanishes by the original central zero
$L(E_{219},1)=0$ and Waldspurger for the same translated vector. The conductor-one local calculation is not asserted at the trivial character. In particular $H_Q(1)=0$ exactly.

## 4. The phase at the same character

Coefficient conjugation gives $\bar\Pi=\Pi\otimes\chi$, since
$\xi^c/\xi=\chi\circ N$ and
$\operatorname{AI}(\rho^c\xi)=\operatorname{AI}(\rho\xi^c)$.
Let $w_{73}=\left(\begin{smallmatrix}0&1\\-73&0\end{smallmatrix}\right)$ at $73$ and identity elsewhere. Comparison of the actual fixed lines gives $b\in K^\times$, $|b|=1$, with
$$
 \bar\Phi(x)=b\,\chi(\operatorname{nrd}x)\Phi(xw_{73}).        \tag{6}
$$
At $73$, conjugation by $w_{73}$ interchanges the two residual diagonal entries of $K_0(73)$; multiplication by $\chi(\det)$ restores the bottom-right sign. The local character $\chi_2$ is wholly trivial, not just trivial on units: it is unramified and $(2/73)=1$. Likewise $\chi_3=1$ because $(3/73)=1$. Other local lines are unchanged by the unramified twist, and $\chi$ is even at infinity. Thus the two sides of (6) lie in the same one-dimensional fixed type and Hecke eigensystem. Their values are in $K$, so evaluation at one nonzero value gives $b\in K$. Their invariant norms are equal, yielding $|b|=1$. This does not introduce an Atkin–Lehner eigenvalue for a representation with nontrivial central character.

Choose $j\in B^\times(\mathbb Q)$ with $jij^{-1}=-i$, $j^2=-1$ and reduced norm one. At $Q$ it is antidiagonal with integral unit entries $b_Q,d_Q$, $b_Qd_Q=-1$. On off-axis slopes its action is
$u\mapsto(b_Q/d_Q)/u$. Since $b_Q/d_Q=-b_Q^2$ is a square for $Q\equiv1\pmod4$, choose $g_Q$ at a fixed off-axis neighbor. Then $g_Q^{-1}jg_Q$ is in the spherical compact subgroup. Changing the chosen neighbor only translates the angular marking.

At $3$, choose one fixed torus unit carrying the $g_3$ neighbor to its $j$-image; the four residue classes act simply transitively. The leftover compact transformation contributes a fixed determinant sign. At $2$, $j$ preserves the $\eta_2^{-1}$ line: for a vector $v$ on it,
$\Pi_2(t)\Pi_2(j)v=\eta_2(t^c)^{-1}\Pi_2(j)v$, and
$\eta_2(t^c)=\eta_2(t)$ because $\eta_2$ is unramified. Its scalar is $\pm1$, since $j^2=-1$ acts trivially centrally. At $73$, $jw_{73}$ is diagonal toric, with one valuation-one component up to fixed units. At other places $j$ fixes the spherical vector. Let $t_0$ be the torus idele formed by these fixed $3,73$ components.

In the conjugated sum, $\chi(Nt)$ changes $\eta(t)$ to $\eta^c(t)$. Replace $t$ by $t^c$ and use left invariance under the rational $j$. The resulting argument is $t jg w_{73}$; $j^{-1}=-j$ makes no difference since the central character is even. The local calculation changes it to $tt_0g$, up to the stated line scalars. Shifting the torus variable by $t_0$ gives the exact group-ring identity
$$
       (\bar H_Q)^\#=\varepsilon_Q[e(t_0)]^{-1}H_Q.          \tag{7}
$$
Here $\#$ inverts the group and the bar conjugates coefficients.
The factor $\varepsilon_Q$ is $b$ times the fixed signs from $2,3,t_0$ and the sign $\chi(Q)$. It therefore belongs to $\{b,-b\}\subset K^\times$, and is a unit outside a fixed finite set of study primes. On the original ray $\chi(Q)=-1$ is fixed. Equation (7) equivalently relates $\overline{H_Q(\gamma)}$ and $H_Q(\gamma)$ **at the same angular character**, with the displayed translation factor. It makes no assumption that complex conjugation fixes a chosen split study place.

## 5. The integral original resolvents and the rank-zero reference

Keep $F_{219}=\delta\,\partial\log R_{219}/\sqrt{219}$, $\delta=-1+i$, from R15. For $e=3$ use the explicit same-marked expression
$$
 F_3={2\delta\over\sqrt3}
 \sum_b\left({N(1+\bar\lambda_0b)\over3}\right)v(\,\cdot+P_{b,3}),
 \quad \lambda_0=(1+i)^3,\quad v=y/x ,
$$
with the identical primary dyadic marking and $e=3$ replacing $219$ in R15. The primary Gaussian Galois action on the Jacobi weights is
$\chi_{-3}(N\alpha)$, the same as its action on $\sqrt3$ over $K$; the dyadic component is fixed by primary generators. Thus $F_3\in K(E_1)$.

R15's complete good-reduction and potentially-good specialization proof applies to these old poles of order dividing $12$. Fix $D_3>0$ clearing the finitely many vertical poles, just as $D_{219}$ was fixed. These constants do not depend on $Q$ or any study prime. Define
$$
 W_e=\sum_{u\in(O_K/Q)^\times}D_eF_e(P_u)
          [\operatorname{ang}(u)]^{-1},
 \qquad e=3,219,                                  \tag{8}
$$
grouped into the full $G'$. Its coefficients are integral angular blocks in the full ring class field. For all nontrivial $\gamma\in\widehat{G'}$, the primary residue-class Eisenstein–Kronecker calculation of
[#86 R26, (3)–(8)](../../Astra-ShaPair-c9c9d1e4-20261205/results/R26-the-original-tame-second-residue-on-both-auxiliary-torsion-directions-of-the-fixed-robert-unit.md)
gives
$$
 W_e(\gamma)=-{16D_e\sqrt e\,Q\over\Omega}
               L_K(1/2,\rho\tau_e\gamma).           \tag{9}
$$
For $e=3$ its proof is literal: the old primary Jacobi character is nontrivial; the two dyadic lifts have the same weight; $P_b\mapsto T_0-P_b$ preserves the weighted marked orbit; and $\gamma$ kills $\delta/\bar\delta=-i$. Primitivity holds at $3$ and both $Q$ places, with the original dyadic conductor unchanged. This verifies (9) rather than assuming the $219$ formula for a different twist.

At the trivial character the same residue-class identity gives
$$
 W_3(1)=-16D_3\sqrt3\,Q\,{L(E_3,1)\over\Omega}
       \prod_{\mathfrak l\mid Q}
       \left(1-{\lambda(\mathfrak l)\tau_3(\mathfrak l)\over Q}\right).
                                                               \tag{10}
$$
[Tunnell, Theorem 3 and its proof, pp.328–329](https://sites.math.rutgers.edu/~zeilberg/EM22/JT1983.pdf)
gives, for odd squarefree $d$,
$L(E_d,1)=a(d)^2\beta/(4\sqrt d)$, with $a(3)=2$ and
$\beta=\int_1^\infty dx/\sqrt{x^3-x}$.
This $\beta$ is exactly our real period $\Omega$ for $dx/(2y)$, since the real identity oval traverses both branches. Thus
$\sqrt3L(E_3,1)/\Omega=1$.

On the original regular ray, $Q\equiv1\pmod{p^a}$,
$\chi_{-3}(Q)=1$, $\chi_{73}(Q)=-1$, and the two residual Gaussian roots $r,s$ avoid $\pm1$. The two factors in (10) reduce to $1-r,1-s$, so $W_3(1)$ is a study unit. In the complete local group ring $O[C_{p^a}]$, augmentation is a unit criterion: its reduction modulo the maximal ideal is the local group algebra of a finite $p$-group, whose augmentation ideal is nilpotent. Therefore the pushforward of $W_3$, and also of $W_3^\#$, is a unit at every depth $a$.

The complete cross product
$Q^{-1}W_{219}W_3^\#$ has coefficients in $\mathbb Z[i]$.
Before division each coefficient is a field trace to $K$ of products of two integral full angular blocks. At both Gaussian places above $Q$, the $219$ blocks lie in the maximal ideal by the full-inertia and zero-total-trace argument of R15. This suffices although the reference trace is nonzero. The product trace is an integer of $K$ divisible by both Gaussian primes above $Q$, hence by the rational integer $Q$. Passing to $G'$ preserves this assertion.

Comparing (5) and (9) at every nontrivial character, and using the zero of both sides at augmentation, Fourier inversion yields
$$
 \boxed{\quad
 Q^{-1}W_{219}W_3^\#
   =c_2 H_Q(\bar H_Q)^\#
   =c_2\varepsilon_Q[e(t_0)]^{-1}H_Q^2,
 \qquad c_2\in\mathbb Q_{>0}\ \text{fixed}.
 \quad}                                                       \tag{11}
$$
Initially the constant is fixed and positive real by the period comparison. Its rationality requires a nonzero calibration; it is not inferred merely from integrality. Use $Q=1321$. R16's recorded #86 R20/R23 Petersson certificate gives a nonzero characteristic-zero order-eleven $219$ value. The reference $3$ value at the inverse character is nonzero as well: its augmentation in (10) is an $11$-unit. Indeed $1321\equiv1\pmod{11}$, $\chi_{-3}(1321)=1$, and the Frobenius trace is $10\bmod11$ with determinant one, so neither root is one. The reference values are integral at $11$ by the good-reduction no-collision proof for old $12$-torsion; $D_3$ can be chosen prime to $11$. All eleventh roots reduce to one, proving the claimed unit. Thus both Gaussian integer group elements in the first equality of (11) are nonzero. A quotient of corresponding nonzero coefficients shows that $c_2\in K\cap\mathbb R=\mathbb Q$. No theorem requiring a large split study prime was used at the inert prime $11$.

## 6. The first residue and all auxiliary depths

Let $p$ be a sufficiently large split study prime, choose one of its Gaussian places, and let $O$ contain the unramified angular coefficients there. Exclude the fixed prime divisors of $D_e,c_2,\varepsilon_Q$ and the already registered exceptions. For $p^a\mid Q-1$, write $H_{Q,a},W_{e,a}$ for the actual pushforwards to $C_{p^a}$. By (10)–(11), all factors other than $W_{219,a}$ and $H_{Q,a}^2$ are units, so
$$
             (W_{219,a})=(H_{Q,a}^2)
                         \quad\text{in }O[C_{p^a}].             \tag{12}
$$
This is an equality of integral ideals on the entire group ring, not just an equality of primitive-character values.

For $a=1$, put
$$
 m_{1,p}(H_Q)=\sum_{j=0}^{p-1}j[T^j]H_{Q,1}.
$$
The augmentation is exactly zero. At a primitive $p$th root, $H_{Q,1}$ has valuation one precisely when $m_{1,p}$ is nonzero modulo the chosen study place. Equation (11) doubles that valuation without loss. The original comparison
[#86 R23](../../Astra-ShaPair-c9c9d1e4-20261205/results/R23-a-single-horizontal-central-value-for-the-original-first-residue.md),
R26, and our [R13](R13-full-generic-ray-dyadic-periods.md) therefore gives
$$
 m_{1,p}(H_Q)\not\equiv0
 \quad\Longleftrightarrow\quad
 \operatorname{ind}_Q(\mathcal B_Q)\ne0 .                         \tag{13}
$$
Indeed the primitive valuation of $W_{219,1}$ is $2$ on success and at least $4$ on failure. R13 removes the extra $\nu(2)=1$ restriction from the original comparison.

Now assume the original usual $219$ primary group is infinite. Use the registered
[#53 R17](../../Astra-ShaPair-371d49f5-20261204/results/R17-integral-augmentation-and-arbitrarily-deep-actual-paired-points.md),
at commit b1a09ed1c47aeba100ac62cf1a4073cccaa13b1e, blob
2891100aa843cb2bf522abbe129e7aa695e5081c.
The paragraph “Which integral central section is read” proves
$W_{219,a}\in I^rO[C_{p^a}]$, $r\ge3$, already for the completely raw coset resolvent of $f_d$, before the final two ordinary Euler operators. This exact input is essential.

For clarity, the identification there sums every old Jacobi mark and the whole kernel of $(u,v)\mapsto u/v$; no $p$-part of a diagonal trace is divided away. Its smoothing transfer multiplier is
$5-\chi_d(5)\alpha[\alpha_\lambda/\alpha_{\bar\lambda}]^{\pm1}$,
whose augmentation has norm $20$ or $40$, hence is a unit here. The other preceding Euler and $\pi-\operatorname{Frob}^{-1}$ operations are explicitly invertible. Its $R$-linear resolvent map
$b\mapsto\sum_h(\iota h b)[h]^{-1}$ therefore proves the raw $I^r$ containment. Our factor $D_{219}\delta/\sqrt{219}$ is fixed and a study unit. Generator changes only translate the complete sum. The auxiliary hypothesis $p\nmid\operatorname{Im}\lambda$ holds on our ray, because the residual roots are inverse and avoid $\pm1$, so
$2i\operatorname{Im}\lambda\equiv r-r^{-1}\ne0$.

It follows from (12) that $H_{Q,a}^2\in I^3$. Put $n=p^a$ and
$$
 m_{1,n}(H_Q)=\sum_{j=0}^{n-1}j[T^j]H_{Q,a}.
$$
In $O[C_n]/(p^a,(T-1)^3)$, the relation $T^n=1$ has zero linear and quadratic coefficients modulo $p^a$, since $p$ is odd. The quadratic coefficient of $H_{Q,a}^2$ is $m_{1,n}^2$ because its augmentation is zero. The coefficient ring is unramified at the study prime. Hence
$$
        v_{\mathfrak p}(m_{1,n}(H_Q))
                        \ge\lceil a/2\rceil .                  \tag{14}
$$
This holds at either split place. Changing integer lifts of the group labels changes $m_{1,n}$ by a multiple of $n$.

For $a=1$, differentiating (7) also gives
$-\overline{m_{1,p}}=\varepsilon_Qm_{1,p}\pmod p$
in the full Gaussian split residue ring, with conjugation exchanging its two components as usual. The individual eight-term coefficients need not lie on one rational line.

## 7. The unproved step

We have moved the actual $219$ test, with a genuine unit reference and all integral local factors retained, to the first moment of one fixed definite Gaussian form. Under primary infinitude that same moment must satisfy (14) at every eligible auxiliary depth. We have not proved infinitely many study primes with a nonzero first residue in (13), nor an auxiliary contradicting (14). A nonzero full vector, a positive characteristic-zero period, or a bound on individual coefficients does not supply either assertion.

The full-angle energy from R16 and #84 R23's actual order-$p$ spectral/correlation bounds concern different aggregate quantities. No inference from those bounds to (13) is made. The usual two-curve goal and the subsequent whole-$\Sha$ finiteness goal remain open.
