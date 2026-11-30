# R1084：原第二mixed读数的Hasse修正及真实q边Hecke缺陷

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

本条在原E389、全部q+1条真边与原index上消除第二Igusa矩的基依赖，并把留下的相对修正写成固定层的整cusp form。保留每个父点的修正和完整算术packet；下面的极点系数本身不证明原CM全迹非零。

Take E=389a1, study prime p>=11 supersingular for E and split for the ordinary CM source K=Q(sqrt(-7)), and an auxiliary inert q of the mixed p^2q result. Thus p||q+1 and a_q(E)=0 mod p^2. Use the original oriented 389 line, all Weil components, and the physical pullback f of the Neron differential under the fixed optimal map. One can divide by its fixed p-unit Manin constant everywhere to work with the normalized Hecke eigenform. Write w=p-1 and j(n) for the principal index of n relative to 1+p mod p^2, so n^w=1+pw j(n) mod p^2. Symbols for unaveraged sums below include all q+1 actual lines. The index I_i is the original integer index on those lines including the entire prime-to-p norm complement. It is not the sum along a single order-p orbit.

## Removing the basis dependence on the ordinary curve

On the ordinary Igusa tower use the normalized classical level-one Eisenstein series E_w. Its constant term is 1, and its positive Fourier coefficients are divisible by p: the usual Eisenstein coefficient is -2w/B_w and the von Staudt--Clausen denominator gives v_p(B_w)=-1. Modulo p this form is the Hasse invariant A by the q-expansion principle, so its value in the canonical Igusa trivialization reduces to 1 everywhere on the ordinary locus. Set

  L=(E_w-1)/(pw) mod p.

Use a polarized etale basis x, and identify each genuine completed Serre--Tate disk as in the original second-moment proof. The value of E_w changes by b^(-w) under x -> bx, so L(bx)=L(x)-j(b). For an integral weight-two cusp differential g with ordinary Katz function g, put

  d=p-2, e=p(p-1)-1, h_g=Theta^d g mod p,
  J_g=(Theta^d g-Theta^e g)/(pw) mod p,
  H_g=J_g-2 L h_g.

The two divided operators here are defined on the actual ordinary Igusa tower with integral coefficients, as in the original Igusa proof. As h_g(bx)=h_g(x) and J_g(bx)=J_g(x)-2j(b)h_g(x), H_g is invariant and descends through the full Igusa torsor to a tame function. Regularity on the ordinary locus and meromorphy on the proper normalization follow already by finite ordinary descent. An equivalent formula is the reduction of the same-weight ordinary modular form

  (E_w^(2w) Theta^d g - Theta^e g)/(pw),

of weight 2pw, divided by A^(2p) to read a function on the special fiber. Indeed E_w^(2w)=1+2w pw L mod p^2 and 2w=-2 mod p. This equality asserts no extension of a characteristic-zero Katz theta iterate across the supersingular locus.

Let Y be the full q-frame modular curve and X its quotient by the order-p subgroup H of its nonsplit Cartan. Use the actual group-map differential f_I=sum I_i d_i^*f on Y. The source result gives (sigma-1)f_I=p sum_{u}d_{ui0}^* f-a_q f_* with the orientation where the wrap-around block has positive sign. Here u runs over the whole prime-to-p complement of H and f_* is pulled back from the unmarked source. Reduction and the integral divided construction give h_I,J_I,H_I on the previously specified tame/wild quotients, with H_I already on X. At the physical ordinary center A_* with initial Artin index a the two original readings are

  M0=h_I(A_*),   M1=H_I(A_*)+(j(a)+2L(A_*,x)) h_I(A_*).

Accordingly the vanishing modulo p of the original first reading makes the second reading exactly H_I(A_*). For several parents the equation is termwise before the Pic trace; vanishing of a total mass does not license discarding a correction with variable coefficient.

## The actual edge cocycle

For each line i let psi_i:A->B_i=A/i transport the tame markings and send x to x_i=psi_i x. If Q is the source Serre--Tate coordinate, the target coordinate in this transported basis pulls back to Q^q, and psi_i^*omega_{x_i}=q omega_x. For the Serre--Tate assertion use the other basis under the principal polarization and the identity psi_i^dual psi_i=[q]; see Katz, Serre--Tate Local Moduli, Theorem 2.1 (https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf). For the invariant differential use the same polarization on the multiplicative p-divisible group, or its canonical dlog at a Tate cusp. The two operations are distinguished: pullback of weight-w Hodge sections by the elliptic isogeny is denoted by psi^*, and curve pullback of a differential uses the relative Kodaira--Spencer factor.

Write K_i=L(B_i,x_i)-L(A,x). This is independent of x and equals the function kappa_i/A, where, in the source Hodge line on the compact q-edge curve,

  kappa_i=(q^(-w) psi_i^* E_w(B_i)-E_w(A))/(pw) mod p.

This is an integral holomorphic weight-w form before reduction. Hasse is compatible with every prime-to-p isogeny in characteristic p (Verschiebung functoriality), and q^(-w)=1 mod p, so the numerator is zero modulo p as a section on the whole special fiber. The compact integral modular curve has p-flat Hodge line, hence division by p is integral; the same equality for generalized Tate curves checks the cusps. Thus K_i has at most a simple pole at each supersingular point. For the reverse edge the transported x becomes qx after the double quotient. Therefore

  K_i+K_i^dual=-j(q).

The second term here is taken at the actual reverse edge, with its transported basis and flags. The full outgoing raw trace on weight-w functions in these frames is q^(1-w) times the usual normalized T_q, hence the Eisenstein eigenvalue 1+q^(w-1) gives

  sum_i K_i = [(1+q^(1-w)) E_w(A)-(q+1) E_w(A)]/(pw) = -q j(q) mod p.

This is nonzero since q=-(1+pc) mod p^2 with c!=0. The reverse-edge relation gives the full incoming sum -j(q) in the same normalization. In particular at EVERY ordinary parent the K_i cannot be all equal, since q+1=0 mod p. This statement is about the full q edge, and it supplies no particular Fourier pairing with h_f at those targets. On Y, for the selected deck generator acting by the index convention above,

  y_q=(sum_i I_i K_i)/(q j(q)),    (sigma-1)y_q=1.

Indeed the reduction of the integral index translation has difference -1 on each line, so the numerator changes by +q j(q). The existence of y_q exhibits the Artin--Schreier coordinate of the genuine H-torsor at the level of rational functions: y_q^p-y_q descends to X and the p distinct translations generate its function-field extension on each H-stable connected component. Its poles upstairs have order at most one at supersingularities. This calculation was performed on all original components; the same argument applies componentwise wherever the H cover is connected.

For the single curve-pullback d_i^*f, the ordinary differential coefficient in the Q disk is q f(B_i,x_i). Its two successive iterates acquire q^(d+1) and q^(e+1), respectively. Since q^(d+1)=1+pw j(q) mod p^2 and q^(e+1)=1 mod p^2, the invariants on source and target obey

  H_{d_i^*f}(A)=H_f(B_i)+(j(q)+2K_i) h_f(B_i).

Consequently the real full indexed source is

  H_I(A)=sum_i I_i [H_f(B_i)+(j(q)+2K_i) h_f(B_i)].

Here all targets are evaluated at the corresponding tame point. In particular K_i occurs INSIDE the index sum. Its contribution is not removed by the already known vanishing of sum_i I_i h_f(B_i). An unweighted sum, on the other hand, uses sum d_i^*f=a_q f and sum_i h_f(B_i)=a_q h_f(A); thus for these q,

  T_q^raw H_f(A) = -2 sum_i K_i h_f(B_i) mod p.

These identities retain the relative q scaling even when an unframed quotient map by itself can be described over a smaller field. A central [q] on a second tame marking must be kept as the usual diamond if the full marking is displayed; the unmarked level-one E_w is invariant under this diamond.

## The fixed-level holomorphic form in the correction

The same correction applied to f as a differential before taking the primitive gives a genuine fixed-level cusp form

  G_q=(q^(1-p) T_q(E_w f)-a_q E_w f)/(pw) in S_(p+1)(Gamma_0(389),Z_p).

For the usual weight-p+1 Hecke normalization the trace of Hodge pullbacks along the q-edges is q T_q. A weight-two differential d_i^*f corresponds under Kodaira--Spencer to q^(-1) psi_i^*f. It follows term by term that

  G_q=q^(-1) sum_i kappa_i psi_i^*f,
  sum_i K_i d_i^*f = G_q/A

as sections on the ordinary part, with the last equality read under Kodaira--Spencer. The first formula before reduction uses the holomorphic integral kappa_i before its reduction, which proves integrality and the cusp condition. The T_q in this definition acts on the actual product E_w f.

There is a leading-coefficient check using the physical Hasse frame. At a supersingular point choose a relative differential e_0, let t=A/e_0^w, and write KS(e_0^2)=b dt, b a unit. On each q etale branch choose e_i so that psi_i^*e_i=e_0. In these local frames the target Hasse coordinate equals t and target KS coefficient is b/q. On the tame Igusa cover write u^w=t, so the canonical differential is u e_0 and KS of its square is u^2 b dt. Starting with g(t)u^(-2), the ordinary theta operator is u^(-2)b^(-1)d/dt in this trivialization. To compute the coefficient of the largest possible pole after m iterations, put b and g equal to their central values after extracting that leading term. At step s=0,...,m-1 the leading scalar is -(2+s(w+2))/w=2+s mod p, times b(0)^(-1). The other terms have strictly higher t-valuation. For m=p-2 the product of the 2+s is -1, and the final t exponent is -(2+(p-2)(w+2))/w=-p. The same calculation works on every target with b_i=b/q, including when g(0)=0 (then the displayed coefficient is zero). Thus in arbitrary frames

  [t^(-p-1)] sum_i K_i h_f(B_i)
       = -b^(-(p-2)) G_q(A,e_0),
  [t^(-p-1)] T_q^raw H_f
       =  2 b^(-(p-2)) G_q(A,e_0).

Indeed (b/q)^(-(p-2))=b^(-(p-2))/q in F_p, and kappa_i(A,e_0) is the numerator coefficient of the simple pole of K_i. In particular the statement that this coefficient is nonzero is independent of any residual frame. For the original weighted source the analogous expression uses the flagged section q^(-1)sum_i I_i kappa_i psi_i^*f. Its deck difference is -G_q. Neither the fixed-level form nor the pole coefficient alone measures the full proper CM class sum in the mixed theorem. The arithmetic obstruction that remains is the nonvanishing of an admissible complete-packet reading with its relative edge correction.

## 与已付原读数的连接

The input divided operator and its finite-level descent are those of the [global original second moment](R1084-global-igusa-second-moment.md). The normalization Q_i=Q^q is the actual isogeny identity in Katz, *Serre–Tate Local Moduli*, Theorem 2.1(4), with the polarized transported basis; it agrees with the [unaveraged away-Hecke computation](R1084-away-hecke-igusa-derivative-and-trace.md). Extension of the Hasse invariant and its simple supersingular zeros use the genuine compactified Igusa curve, as in Katz–Mazur, *Arithmetic Moduli of Elliptic Curves*, Chapters 12.7–12.8 ([original text](https://math.bu.edu/people/jsweinst/AWS/Files/KatzMazurArithmeticModuli.pdf)).

The local calculation retains the arbitrary Kodaira–Spencer unit b: the coefficient is -b^(-(p-2))G_q, not a substitution of b by its prime-field value. Neither selecting an f-component of G_q nor pairing a newly chosen differential with the [old-orthogonal Serre class](R1084-integral-old-orthogonal-differential.md) is yet an identification with the original complete Picard reading. That remaining identification and its nonvanishing must be proved separately.
