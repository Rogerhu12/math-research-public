# R4180 — A genuine inert-three quartic half and one split colour put the rank-two minus-thirty-nine curve on the same level-thirty-two projector

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-genuine-inert-three-quartic-half-and-one-split-colour-put-the-rank-two-minus-thirty-nine-curve-on-the-same-level-thirty-two-projector.md)。以下保留全部证明正文。

# A genuine inert-three quartic half and one split colour put the rank-two minus-thirty-nine curve on the same level-thirty-two projector

Let $K=\mathbf Q(i)$ and $E_d:y^2=x^3-dx$. Use $\psi_d$ for its marked CM character and orient quartic Kummer characters by $\psi_{ab}=\psi_a\kappa_b$. The four pure powers of the inert-three twist have different complete dyadic types by the [inert comparison](../notes/2026-12-14-an-inert-quartic-rank-two-test-with-two-rational-positive-centres-and-the-dyadic-obstruction-at-three.md). A fixed colour at the split prime thirteen supplies an actual conductor-three quartic component compatible both with the dyadic test and with a single rank-two curve. The weight-two projector is exactly the one for the [separate rank-two $E_{17}$ test](../notes/2026-12-14-the-gaussian-rank-two-quartic-block-has-a-one-sided-triple-product-and-an-exact-dyadic-eight-projective-trace.md).

## Construction on the two small residue rings

Put $d=-351=-3^3\cdot13$ and $\kappa=\kappa_d$. Since $d\equiv1\bmod16$, $d$ is a fourth power in $\mathbf Q_2$ by the logarithm on $1+4\mathbf Z_2$. The quartic Kummer field is dihedral over $\mathbf Q$. Its quartic character restricts trivially to rational ideles: under the index-two transfer each rotation maps to its product with its conjugate, and each reflection to its square, both one. Tame Kummer theory gives exact order-four inertia at $3$ and both primes of $13$, since the valuations of $d$ there are odd. There is no other ramification. At three conjugation is $x\mapsto x^3$ on $\mathbf F_9$, and at thirteen it exchanges the two coordinates.

There is a ray character $\lambda$ of conductor dividing $3\cdot13$ with $\lambda^{1-c}=\kappa$ and the following actual finite components. Here generators of ideals give the ray group convention, with the inverse convention changing all characters simultaneously. Choose $\omega$ generating the character group of $\mathbf F_9^\times$. The inert component of $\kappa$ is $\omega^{\pm2}$, so choose $\lambda_3=\omega^k$ with $k$ odd and $-2k$ the specified exponent modulo eight. At thirteen take a character on just the plus component whose quotient by its conjugate is the prescribed quartic ratio. Write $L$ for this product of local functions on generators. It is trivial on $\mu_4$. In fact $i=(1+i)/(1-i)$, so
$$
              L(i)=(L/L^c)(1+i)=\kappa((1+i))=1.
$$
The middle equality uses the two true tame characters of $\kappa$ on generators, and the last uses its complete dyadic triviality. Since $\mathbf Z[i]$ is principal, $L$ descends to an ideal character as claimed. The identity with $\kappa$ is global, since it holds on all principal generators away from the modulus. In particular this construction does not posit an anticyclotomic order-eight character of the ring class group of conductor three. The Artin character is genuinely nontrivial on $\mathbf F_3^\times$ at three, and its split component pays for the global-unit relation.

Let $\epsilon=\chi_{-3}$ be the rational primitive quadratic character, and write $\epsilon_K=\epsilon\circ N$. The quadratic twist of $E_1$ by $-3$ is $E_9$. Thus the weight-two base $E_1$, and the two inducing ray characters
$$
                         (\lambda\epsilon_K,\ \lambda^{-1})               \tag{1}
$$
give the same tensor as the weight-two base $E_9$ and the two opposite characters $\lambda,\lambda^{-1}$. On the crossed slice the four constituents in the order $(++),(--),(+-),(-+)$ are
$$
          \psi_9,\quad\psi_9,\quad A=\psi_9\kappa,\quad C=\psi_9\kappa^{-1}.
$$
Their rational curves are respectively $E_9,E_9,E_{-39},E_{-59319}$. Indeed $9d=(-39)3^4$ and $9/d$ differs from $-27\cdot13^3=-59319$ by a rational fourth power. This change uses a genuine Dirichlet twist of the primitive automorphic input and retains the rank-zero base constituents.

Both Artin forms in (1) are ramified at three while the actual modular form selected by the projector is spherical there. Both inducing characters are unramified at the Gaussian dyadic place, including $\epsilon_K$ since $-3$ is an unramified quadratic discriminant at two. At thirteen both Artin representations are twist-minimal principal series of exponent one, from their single-sided ramification. The common level condition (T) and the central character condition of [Castella, Theorem 2.2.1 and Proposition 3.3.1](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf) therefore hold with $f$ at tame level $32$. At sufficiently large split study primes with $\kappa(\mathfrak p)\ne1$ both Artin pairs are residual-distinguished. This condition has positive density. It may be imposed together with the $E_{17}$ condition, since the two quartic Kummer fields have disjoint ramification and class number one excludes a common unramified subextension.

Cremona's free basis on $48672\mathrm i1$ is $(3,12),(27,144)$. On $288\mathrm d1=E_9$ and $48672\mathrm h1=E_{-59319}$ the exact ratios $L(E,1)/\Omega$ are respectively $1/2,8$: their triples (torsion order, Tamagawa product, analytic rank-zero order) are $(4,8,1),(2,8,4)$. See the [generators](https://raw.githubusercontent.com/JohnCremona/ecdata/master/allgens/allgens.40000-49999), [first centre](https://raw.githubusercontent.com/JohnCremona/ecdata/master/allbsd/allbsd.00000-09999), [second centre](https://raw.githubusercontent.com/JohnCremona/ecdata/master/allbsd/allbsd.40000-49999) and [precise interpretation in rank zero](https://www.lmfdb.org/knowledge/show/rcs.rigor.ec.q). The two rank-zero Katz specializations are nonzero at all the indicated large primes, as their ordinary Euler factors are nonzero.

With $\iota T=(1+T)^{-1}-1$ and $W_1=0,W_2=T$, the interpolation-normalized function satisfies
$$
     \mathcal L_{-39,p}(T)^2=w_p K_{\psi_9}(0)^2 K_A(\iota T)K_C(T),
                      \qquad w_p\ne0 .                                  \tag{2}
$$
A nonzero actual first derivative therefore forces order two in the original Katz slot of $E_{-39}$. By the ordinary CM main conjecture and ground-field control in the [crossed comparison](../notes/2026-12-14-the-entire-original-cm-point-quotient-is-the-explicit-regulator-of-a-fixed-rank-zero-kato-line-in-a-crossed-diagonal-family.md), its two rational point directions then exhaust the rational usual Selmer group, so its entire usual primary is finite. Together with the $E_{17}$ formula, this gives two individual first derivatives on a single genus-one tame projector, with both original curves above the rank threshold. The central ratios alone do not prove that the first derivatives have no common zero as the study prime varies.

## The genuine inert place in the raw test

At three the restrictions of the two Weil parameters to tame inertia have exponents
$$
      \{k+4,3k+4\},\qquad \{-k,-3k\}\pmod8 .
$$
Here $\epsilon_K$ takes the norm from $\mathbf F_9^\times$ and adds the exponent four. All four tensor exponents $4,4,4+2k,4-2k$ are nonzero. Thus the weight-one inputs are twist-minimal tame supercuspidals of exponent two, their Rankin tensor has conductor exponent four, and its local $L$-factor equals one. A rational tame twist can change either pair only by an exponent divisible by four, and a wild twist cannot reduce its tame conductor. This is precisely case IIb of [Hsieh, §§3.4, 6.5](https://www.math.ntu.edu.tw/~mlhsieh/research/TRIPLE3.pdf). At two the exponents are $(5,2,2)$, giving the same $V_8$ on the first auxiliary input as in the Gaussian seventeen calculation. At the split place thirteen there is no displacement. Hence $d_f=9,d_g=8,d_h=1$.

More explicitly let $H=(V_8g)\,h|[\Theta]$ be Hsieh's unprojected product, with genuine $p$-unit deletion and the self-dual critical twist. At fixed weight two write $s(r)=\psi_{1,(p)}(r)\langle r\rangle_{I_1}$ for Hsieh's specialized weight character on rational $p$-units. The two legal auxiliary forms in his (3.8), before the tame trace, are
$$
       9s(1/9)U_9 H-\frac{3s(1/3)}{\beta}\,U_3 H,\qquad
                              \beta=\pm\sqrt{-3}.
$$
The quadratic roots here are those of the spherical $f$ at three. In Proposition 6.12 changing $\beta$ changes the unramified companion root by a sign. In its IIb formula the epsilon factor of the four-dimensional tensor changes by $(-1)^4$ since its conductor exponent is four and the standard additive character has conductor zero. The term with power $-2c^*$ changes by $(-1)^{-4}$, where $c^*=2$. All remaining local factors are unchanged. Consequently the two interpolation correction factors have the same square on the crossed slice. The normalized squares agree by (2), so the squares of the two projected raw tests agree as power series as well. In the integral domain of coefficients after inverting $p$ this implies that the product of the separately projected $U_9H$ and $U_3H$ vanishes identically. The local newvector calculation determines which radial term survives.
