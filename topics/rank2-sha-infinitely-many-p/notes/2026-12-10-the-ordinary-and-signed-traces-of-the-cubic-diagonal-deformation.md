# The ordinary and signed traces of the cubic diagonal deformation

Let $E=E_{144}$ and use the ordinary prime $p$, the cubic Hecke character $\xi$ of $K=\mathbf Q(\sqrt{-3})$ and the $(+,-)$ refinement of [the transverse Beilinson–Kato class](2026-12-10-the-transverse-diagonal-class-on-the-fixed-beilinson-kato-line-of-the-coefficient-144-curve.md). Use characteristic-zero coefficients $L$ and write $A=1+Y$. On the slice $X=W_1=0$ we give two fixed global trace maps on the full geometric Galois representation, and determine both of them on the family class. The same calculation determines the coefficient-deformation Bockstein on the two constant constituents.

## The trace on the full representation

Let $\Psi_A$ denote the character called $\Psi_{A-1}$ in [Castella, (3.1) and (4.3)](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf#page=17). On our slice the two inducing characters for the weight-one Galois representations are $\xi^{-1}\Psi_A$ and $\xi\Psi_A^{-1}$. Their induced representations are contragredient. The self-dual twist in Castella, Proposition 4.3.1, is trivial on this slice since the two one-prime weight characters there are mutually inverse. Thus the full family has representation
$$
              V_pE\otimes \operatorname{End}(\rho_A),\qquad
       \rho_A=\operatorname{Ind}_{K}^{\mathbf Q}(\xi^{-1}\Psi_A).      \tag{1}
$$
Here and below tensoring the constant representation with $L[[Y]]$ is understood. In the standard induction model use the two cosets $1,c$, with $c$ complex conjugation. Pair the two induction models in dual order so the evaluations on their own cosets are one. Write $P_0,P_c$ for the diagonal projectors onto these two cosets and put $I=P_0+P_c$, $D=P_0-P_c$. Then $I$ spans the trivial representation and $D$ spans $\epsilon_K$, the quadratic character of $K/\mathbf Q$. The matrices $P_0,P_c,D$ are constant in $Y$. The off-diagonal subspace is the induction of the quotient of the two characters on restriction to $K$.

On the two CM summands of $V_pE$ in the same order let $J$ have eigenvalues $+1,-1$. Thus $J$ gives the isomorphism $V_pE\to V_pE\otimes\epsilon_K$. Write $\iota_{\rm rev}$ for the inclusion of the second summand of Castella (4.3), identified with the constant $V_pE$ on this slice. On the $1$-coset of $V_pE$, that summand uses the conjugates of both inducing characters of the other two factors, hence $P_c$; on the other coset it uses $P_0$. It follows, on both basis vectors and therefore over the full coefficient ring, that
$$
              \iota_{\rm rev}(v)=
                  \tfrac12\big(v\otimes I-Jv\otimes D\big).           \tag{2}
$$
For the first summand the sign of the second term is positive. This distinguishes two constant constituents even though $V_pE$ admits a quadratic self-twist.

The matrix trace and $M\mapsto\operatorname{tr}(DM)$ are Galois equivariant with targets $L$ and $L(\epsilon_K)$ respectively. They are defined on the entire endomorphism representation in (1). Let $\boldsymbol\kappa(0,Y)$ be the full balanced family class. The three usual compact summands are zero before specialization, as in [the four refinements](2026-12-10-the-four-ordinary-refinements-of-the-fixed-cubic-diagonal-class-and-its-comparison-with-the-hamilton-first-moment.md). Apply (2) to the surviving summand, keeping the normalization of its expression $k_p(Y)z_{144,p}$ in the transverse calculation. We obtain
$$
 \begin{aligned}
   (\mathrm{id}\otimes\mathrm{tr})_*\boldsymbol\kappa(0,Y)
       &= k_p(Y) z_{144,p},\\
   (\mathrm{id}\otimes\mathrm{tr}(D\,\cdot))_*
                       \boldsymbol\kappa(0,Y)
       &=-k_p(Y) J_* z_{144,p}.                                      \tag{3}
 \end{aligned}
$$
These are identities of global cohomology classes, including the sign and the contribution of the quadratic character. In particular the two traces have only one independent Taylor coefficient at each order. The normalized rank-zero class on the right has nonzero dual exponential given by (1) of the transverse calculation.

## The infinitesimal action on both diagonal summands

On restriction to $G_K$ put $l=\ell\circ\mathrm{res}_{K_{\mathfrak p,\infty}}$ in Castella's notation, so $\Psi_A=(1+Y)^l$. In the dual-number ring $L[Y]/Y^2$ the logarithmic derivative of $\rho_A$ on $G_K$ is the matrix
$$
            \frac{l+l^c}{2}\,I+\frac{l-l^c}{2}\,D .
$$
The coset action of $c$ itself has derivative zero. The endomorphism representation deforms by conjugation; its logarithmic derivative acts by commutator with the displayed matrix. Hence it acts as zero on the diagonal subspace. Equivalently, (2) and its counterpart with a plus sign identify its two induced copies of $V_pE$ as exactly constant representations on the entire slice. The strict and relaxed local conditions of the reversed copy are also the constant strict and relaxed restriction maps, and the conditions away from $p$ are unramified. Consequently
$$
 0\longrightarrow VY\longrightarrow V\otimes_L L[Y]/Y^2
              \longrightarrow V\longrightarrow0,\qquad V=V_{\psi_{144}},
$$
is split, both globally and with those local conditions, by the coefficient inclusion $v\mapsto v\otimes1$. The connecting homomorphism, or Bockstein, in the Selmer complex of this coefficient extension is zero. The derivative of (3), in contrast, differentiates the particular geometric class. It has scalar $k_p'(0)$, with the same sign relation for the two traces. Thus the coefficient representation does not force a nonzero class from an anticyclotomic cup product on the diagonal summands.

## What the prime above seven contributes to finite old projections

There is a separate test of whether the fixed $7$-unit found in [the Fourier calculation, (6)](2026-12-10-an-equality-of-the-two-ordinary-cubic-kernels-at-every-fourier-index.md) can be read directly by the global $f_{144}$ functional. In the usual central normalization the full Hsieh multiplier on the second input equals one for $p\nmid m$ along the transverse slice. The first derivative in an ideal-pair summand is proportional to
$$
                \xi(\mathfrak a)\xi^{-1}(\mathfrak b)
                      (l(\mathfrak a)-l(\mathfrak b)).
$$
Here on ideal Frobenius we use the Fourier convention $l(\mathfrak a)=-\ell(\sigma_{\mathfrak a})$. To take the part indexed by a fixed prime ideal $\mathfrak l\nmid 30p$ of residue degree one, replace $l$ in this expression by $v_{\mathfrak l}$ on generators of ideals. For an integer $D\ge1$ first replace that valuation by $\min(v_{\mathfrak l},D)$. This is an honest finite sum of old tests: for any ideal character $\eta$ in either weight-one slot,
$$
 \sum_{\mathfrak a}\eta(\mathfrak a)\min(v_{\mathfrak l}(\mathfrak a),D)
                                   q^{N\mathfrak a}
       =\sum_{i=1}^D\eta(\mathfrak l)^i
                                   V_{(N\mathfrak l)^i}g_\eta(q).    \tag{4}
$$
Indeed the indicator for $\mathfrak l^i\mid\mathfrak a$ permits division by $\mathfrak l^i$ and the sum of these indicators equals the truncated valuation. The same identity holds for the actual ordinary stabilization of the first slot and the $p$-depletion of the second: $\mathfrak l$ is away from $p$. In the product take the difference of the two applications of (4), retaining $V_{81}$ in the first slot and then applying $U_{10}$.

At its own finite raised level, pair this product with any old vector for $f_{144}$, allowing the usual trace back and the ordinary eigenprojection. Every such pairing is zero. To verify this, each summand is a product of vectors in the *same* two cuspidal weight-one representations of $g$, with only finitely many local translations. Depletion and stabilization at $p$ are also finite translations at this classical weight. A classical $U_{10}$ or trace is a finite double-coset linear combination and can equivalently be moved to the other test factors. The $f_{144}$-isotypic projection is detected by pairing against its old vectors. By [Ichino's trilinear central-value formula, Theorem 1.1](https://www.math.columbia.edu/~goldfeld/Ichino.pdf), every global trilinear period on these three representations vanishes: the central value is the product $L(E_{144},1)^2 L(E_{22500},1)L(E_{225},1)$ and its last factor is zero. This argument applies to every fixed $D$ separately and to any fixed finite linear combination of these tests at different prime ideals. For $\mathfrak l\mid7$, formula (4) with $D\ge2$ already reads the full contribution of that prime to the $q^{13}$ coefficient in the Fourier calculation. It does not read the derivative after passage to the ordinary $f_{144}$ line.

The full logarithm of an ideal generator involves primes of unbounded norm and arbitrary ideal valuations. The raised tame levels in (4) grow with $D$. No passage from their separate finite-level traces to a termwise trace of the infinite logarithmic kernel follows from this calculation. The surviving scalar in (3) may still encode a global reciprocity law; a finite combination of these particular old local trilinear tests cannot supply it.