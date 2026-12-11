# An actual nonzero Legendre class in a fundamental Eisenstein quotient

**Proved.** Let $p>67$, let $x\in X_{\mathrm{ns}}^+(p)(\mathbf Q)$ be the point of a non-CM elliptic curve $E/\mathbf Q$, and suppose
$$
 L=\mathbf Q(E[2]),\qquad \operatorname{Gal}(L/\mathbf Q)=S_3.
$$
Choose a Legendre parameter $\lambda\in L$. Suppose that at least one of $[\lambda]$ and $[1-\lambda]$ in $L^\times/L^{\times p}$ is nonzero.

There is a weight-two newform $f$ of exact level $2p^2$ and trivial character, with a prime $\mathfrak p\mid p$ of its coefficient field $K_f$, having all the following properties.

* $a_2(f)=1$ and $w_{p^2}(f)=1$.
* Its residual representation has semisimplification $1\oplus\overline\chi_p$.
* Its finite cuspidal type at $p$ is labelled, up to inversion, by
  $$
    \theta(a)=\operatorname{Teich}(a/a^p),
       \qquad a\in\mathbf F_{p^2}^{\times}.
  $$
  This character has order $p+1$.
* The images of the three actual choices of a nonzero two-torsion point on $E$ give a nonzero standard $K_f[S_3]$-component of
  $A_f(L)\otimes\mathbf Q$.

In particular $A_f$ is not a CM abelian variety, it acquires good reduction at $p$ over a tame extension of ramification index $p+1$, and
$$
 [K_f:\mathbf Q]\ge \frac{\varphi(p+1)}2,\qquad
 \operatorname{rank}_{\mathbf Z}A_f(L)\ge\varphi(p+1).
$$
The non-CM assertion about $A_f$ does not exclude its receiving divisors of CM points on the modular curve. That distinction remains relevant.

The result supplies the actual existence hypothesis needed by [the ordinary class-group rank bound](R2119-an-ordinary-class-group-rank-bound-for-every-fundamental-eisenstein-constituent.md). It makes no assumption that $L$ is unramified at $p$, and it makes no Hecke multiplicity-one assumption at the Eisenstein maximal ideal. The rank bound in that earlier result has its own unramifiedness hypothesis.

## 1. The rational cuspidal class and the three actual points

Let $X=X_{\mathrm{ns}}^+(p)$, let $Y$ be the normalization of
$X\times_{X(1)}X_0(2)$, and write $\delta_1,\delta_2:Y\to X$ for the two degeneracy maps. On $X_0(2)$ use
$$
 t=\lambda(1-\lambda),\qquad
 j=256(1-t)^3/t^2.
$$
This is a rational parameter with a simple zero and a simple pole at the two cusps. Every cusp of $Y\to X_0(2)$ has ramification index $p$. Hence
$$
       D=\frac1p\operatorname{div}_Y(t)
$$
is a rational degree-zero divisor. Its class has exact order $p$.

Here is a direct argument for the exact order. If $D$ were principal, $t$ would be a $p$-th power in $\mathbf C(Y)$. It is not a $p$-th power in $\mathbf C(X_0(2))$, because its zero there is simple. Thus $Y\to X_0(2)$ would have a cyclic degree-$p$ intermediate cover. The geometric monodromy of its Galois closure is $\operatorname{PSL}_2(\mathbf F_p)$, by reduction of $\Gamma_0(2)$ modulo $p$. This group has no cyclic quotient of order $p$. The intermediate cover is impossible.

For primes $\ell\nmid2p$, the cuspidal divisors give
$$
 T_\ell D=(1+\ell)D,\qquad w_2D=-D.                       \tag{1}
$$
Indeed the prime-to-$2p$ correspondences preserve each of the two cusp sets and have degree $\ell+1$, and $w_2^*t=1/(16t)$. These are also the cuspidal classes of Darmon and Merel, *Winding quotients and some variants of Fermat's Last Theorem* (1997), Proposition 6.5.

Let $P_1,P_2,P_3\in Y(L)$ be the points of the same $E$, the same original nonsplit Cartan marking at $p$, and its three choices of nonzero two-torsion point. Their $t$-values can be labelled
$$
 t_1=\lambda(1-\lambda),\quad
 t_2=-\frac{1-\lambda}{\lambda^2},\quad
 t_3=-\frac{\lambda}{(1-\lambda)^2}.                       \tag{2}
$$
Thus
$$
 \prod_i t_i=1,\qquad t_1/t_2=-\lambda^3,\qquad
                       t_1/t_3=-(1-\lambda)^3.           \tag{3}
$$
The product identity holds for every fibre of $\delta_1$. Taking norms of $t$ proves $\delta_{1,*}D=0$ as a divisor. Equation (1) and the interchange of the degeneracies by $w_2$ give $\delta_{2,*}D=0$.

The Tate pairing with $D$ on the two point differences is therefore
$$
 \langle[P_1-P_2],D\rangle=[-\lambda^3],\qquad
 \langle[P_1-P_3],D\rangle=[-(1-\lambda)^3],                \tag{4}
$$
up to the common harmless inversion convention. We use the pairing valued in $L^\times/L^{\times p}$. Since $p$ is odd, $[-1]=0$.

The span of $[\lambda],[1-\lambda]$ is a quotient of the standard two-dimensional $\mathbf F_p[S_3]$-module. The usual anharmonic substitutions give this action directly. It is irreducible for $p>3$, so the hypothesis makes this span precisely that standard module.

## 2. Integral removal of the old part

Put
$$
 u=\delta_1^*+\delta_2^*:J_X^2\longrightarrow J_Y,\qquad
 B_{\mathrm{old}}=\operatorname{im}u,\qquad A=J_Y/B_{\mathrm{old}}.
$$
We need that the finite kernel of $J_X^2\to B_{\mathrm{old}}$ has no $p$-torsion. We give the group-theoretic argument, including the local congruence calculation.

Let $H=N_{\mathrm{ns}}\cap\operatorname{SL}_2(\mathbf F_p)$ and
$\Gamma_H=\{\gamma\in\operatorname{SL}_2(\mathbf Z):\overline\gamma\in H\}$.
Choose a matrix $h$ of determinant $2$ which represents an adjacent vertex of the $2$-adic tree and whose reduction modulo $p$ normalizes $H$. To do so choose an element of the nonsplit Cartan of determinant $2$, and lift its product with $\operatorname{diag}(2^{-1},1)$ to $\operatorname{SL}_2(\mathbf Z)$ using the Chinese remainder theorem. The lift can also be prescribed modulo $2$.

The two vertex stabilizers of
$$
 \Gamma=\{\gamma\in\operatorname{SL}_2(\mathbf Z[1/2]):
                                      \overline\gamma\in H\}
$$
are $\Gamma_H$ and $h\Gamma_Hh^{-1}$. Their edge stabilizer is the congruence group of $Y$. The quotient of the tree consists of these two vertices and one edge. Surjectivity of the congruence reductions, or the same Chinese remainder calculation, gives this assertion. The tree's amalgam exact sequence shows that a pair of $\mathbf F_p$-valued characters of the vertex groups with opposite identical restrictions to the edge extends to a character of $\Gamma$.

We show $\operatorname{Hom}(\Gamma,\mathbf F_p)=0$. Serre's congruence subgroup theorem for $\operatorname{SL}_2(\mathbf Z[1/2])$ implies that every finite quotient needed here is congruence. A possible central congruence kernel of order dividing two would also be harmless. See J.-P. Serre, *Le problème des groupes de congruence pour SL₂* (1970), Annals of Mathematics 92, 489–527, Corollary 3 on p. 499.

At primes different from $2,p$ the congruence factors are full $\operatorname{SL}_2(\mathbf Z_\ell)$ and have no quotient of order $p$. For example, a character restricts along dense $\operatorname{SL}_2(\mathbf Z)$, whose abelianization has order $12$. At $p$ the reduction group $H$ has order $2(p+1)$, prime to $p$. The Frattini quotient of its first congruence kernel is
$$
                        \mathfrak{sl}_2(\mathbf F_p).
$$
This follows by taking $p$-th powers and commutators in $1+pM_2(\mathbf Z_p)$, with determinant one. The norm-one nonsplit torus fixes exactly its trace-zero Cartan line in this module. An element of $H$ outside that torus acts by $-1$ on that line. Thus the $H$-invariant part of its dual is zero. There is no character of the $p$-adic factor either. This proves the claim about $\Gamma$.

Applying the amalgam sequence to the cohomology classes of the compact curves proves injectivity of
$$
 J_X[p]^2\xrightarrow{\,u\,}J_Y[p].
$$
The ordinary characteristic-zero independence of the two degeneracies gives the finite-kernel assertion for $J_X^2\to B_{\mathrm{old}}$.

Dualize $J_X^2\to B_{\mathrm{old}}$. Its dual kernel also has order prime to $p$. As both $\delta_{i,*}D$ vanish, the image of $D$ in $B_{\mathrm{old}}^\vee$ is zero. The exact dual sequence therefore places the exact-order-$p$ class $D$ inside
$$
                              A^\vee[p].                          \tag{5}
$$
Consequently (4) is the pairing of the actual images of $[P_i-P_j]$ in $A(L)$ with this integral class. No rational projector denominator has been used.

## 3. The detected Eisenstein part cannot consist of torsion

Use the integral commutative Hecke algebra generated by $T_\ell$ for $\ell\nmid2p$ and by $w_2$ on $A$. It acts also on the dual. Equation (1) defines its Eisenstein maximal ideal
$$
 \mathfrak m=(p,\ T_\ell-1-\ell,\ w_2+1).
$$
The completed algebra over $\mathbf Z_p$ has an integral idempotent $e_{\mathfrak m}$ for this maximal ideal. Its action on $D$ is the identity. Hecke self-adjointness shows that (4) is unchanged by applying this idempotent to the actual point differences in $A(L)\otimes\mathbf Z_p$.

Suppose that the completed standard component generated by these differences is torsion. Its Hecke span is a nonzero finite $p$-primary subgroup $U$ of $A(L)$ supported at $\mathfrak m$. It is standard as an $S_3$-module, since the three-point differences come from the augmentation lattice and $p\nmid6$. Its nonzero $\mathfrak m$-socle
$$
                          U[\mathfrak m]
$$
is therefore a sum of standard $\mathbf F_p[S_3]$-modules. Nonvanishing of the socle is the elementary fact that a nonzero finite module over an Artinian local ring has a simple submodule. Hecke operators commute with Galois, so taking this socle preserves the standard isotypic condition.

Choose a good prime $\ell\nmid2p$ with $\ell\equiv1\pmod p$ and with Frobenius a $3$-cycle on $L$. Such primes exist by Chebotarev. A $3$-cycle fixes $L\cap\mathbf Q(\mu_p)$, since this intersection is abelian, so the prescribed two Frobenius conditions are compatible. Eichler–Shimura gives
$$
          \operatorname{Frob}_\ell^2-T_\ell\operatorname{Frob}_\ell
                                      +\ell=0
$$
on the prime-to-$\ell$ torsion of the modular Jacobian and its Hecke quotient $A$. On $U[\mathfrak m]$ this is
$$
                          (\operatorname{Frob}_\ell-1)^2=0.
$$
But Frobenius there has order dividing three, because the points are defined over $L$. Since $p>3$, such an operator is semisimple. The displayed equation makes it the identity. A $3$-cycle has no invariants on the standard module, giving a contradiction.

At least one actual difference consequently has a nonzero free $\mathfrak m$-component. Passing to a characteristic-zero Hecke constituent gives a newform and a nonzero standard Mordell–Weil component. Its traces satisfy $a_\ell\equiv1+\ell$ at good primes and its determinant is the cyclotomic character. Chebotarev and Brauer–Nesbitt give residual semisimplification $1\oplus\overline\chi_p$.

All operations above can be performed on the finitely generated $\mathbf Z_p$-module $A(L)\otimes\mathbf Z_p$. In particular a completed torsion projection is a point in its finite actual $p$-primary torsion subgroup. This explains the use of $U$ without representing a formal $p$-adic coefficient by an algebraic point.

## 4. Exact level and the possible finite types at p

The Chen–Edixhoven isogeny, in the Hecke-compatible form used by Darmon and Merel, Theorem 6.1, identifies $J_Y$ up to $\mathbf Q$-isogeny with the $p$-new, $w_{p^2}=1$ part of $J_0(2p^2)$. Removing both old degeneracies in §2 removes its $2$-old part. Thus the constituent just found has exact level $2p^2$ and trivial character. Since $w_2$ is an involution and $p>2$, its value congruent to $-1$ is exactly $-1$. On the $2$-new space this is $a_2=1$.

We determine its type at $p$ using a small weight argument. This also checks that the residual condition alone is being used at this step.

Let $\mathcal O$ be a sufficiently large $p$-adic integer ring. The definite quaternion algebra ramified at $2$ and infinity has a Hurwitz maximal order of class number one. Its units modulo scalars form $A_4$. The weight-two full projective-$p$-level Brandt module is
$$
            \mathcal M=\mathcal O[A_4\backslash G],
                    \qquad G=\operatorname{PGL}_2(\mathbf F_p).
$$
It is projective over $\mathcal O[G]$, since $p\nmid12$. The Hecke operators away from $2p$ commute with $G$. Every completed Hecke summand, in particular the Eisenstein summand, is also projective.

Suppose that a characteristic-zero irreducible finite $G$-type $\pi$ occurs in that summand. Brauer reciprocity for projective modules gives an irreducible characteristic-$p$ module $W$ which occurs in the reduction of $\pi$ and for which
$$
                  \operatorname{Hom}_G(\mathcal M_{\mathfrak m},W)
                                                      \ne0.        \tag{7}
$$
Write
$$
 W=\det^a\operatorname{Sym}^b,\qquad
 0\le b\le p-1,\qquad 2a+b\equiv0\pmod {p-1}.
$$
By Frobenius reciprocity (7) is a Hecke eigensystem on $W^{A_4}$ with eigenvalues $1+\ell$. A Brandt correspondence of norm $\ell$ contributes the factor $\ell^a$ from $\det^a$. Removing that factor gives on the symmetric-power coefficient space the eigenvalues
$$
                             \ell^{-a}(1+\ell).                    \tag{8}
$$
Averaging over the group of order $12$ shows that integral symmetric-power invariants reduce onto their characteristic-$p$ invariants. The standard eigenvalue lifting lemma for a finite commutative algebra acting on a finite free integer module lifts (8) to characteristic zero. For $b>0$, weighted Jacquet–Langlands identifies this coefficient space with weight $b+2$ cuspidal forms of level $2$. These are the weighted Brandt modules in A. Pizer, *An Algorithm for Computing Modular Forms on Γ₀(N)* (1980), Journal of Algebra 64, 340–390. For $b=0$ the class-number-one module is constant.

For $b>0$ the lifted residual representation has semisimplification
$$
                    \overline\chi_p^{-a}
                         \oplus\overline\chi_p^{\,1-a}.             \tag{9}
$$
At a prime not dividing the level, the Deligne and Fontaine inertia descriptions for weights $2\le k\le p+1$ give a short necessary condition. A reducible residual representation of such a form is ordinary, and its inertia semisimplification contains the trivial character. In the nonordinary case the two niveau-two characters have exponents $k-1$ and $p(k-1)$, and are irreducible throughout this weight range. See B. Edixhoven, *The weight in Serre's conjectures on modular forms* (1992), Inventiones Mathematicae 109, 563–594, Theorems 2.5 and 2.6.

Applying this to (9) gives $a=0$ or $a=1$ modulo $p-1$. Combining with the central-character condition leaves exactly
$$
                  W=\mathbf1,\quad \mathrm{St},\quad
                  \sigma=\det\operatorname{Sym}^{p-3}.             \tag{10}
$$
For $b=0$, the constant Brandt eigenvalues are $\ell^a(1+\ell)$, so the same conclusion gives $a=0$.

Now use the finite group decomposition formulas. With
$\sigma_{n,m}=\det^m\operatorname{Sym}^n$, a finite cuspidal type labelled by
$$
 \chi(c)=\operatorname{Teich}(c)^{\,i+(p+1)j},
       \qquad 1\le i\le p,
$$
has reduction with the two possible factors
$$
                    \sigma_{i-2,\,1+j},\qquad
                    \sigma_{p-1-i,\,i+j},                          \tag{11}
$$
omitting a negative symmetric power at an endpoint. These formulas, as well as the corresponding principal-series formulas, are Lemma 3.1.1 of B. Conrad, F. Diamond and R. Taylor, *Modularity of certain potentially Barsotti–Tate Galois representations* (1999), Journal of the American Mathematical Society 12, 521–567.

A cuspidal representation with trivial central character can contain a factor in (10) only for
$$
                          \chi(c)=\operatorname{Teich}(c)^{p-1}
                       \quad\hbox{or its inverse}.                 \tag{12}
$$
This follows at once from (11). Its two factors are $\mathbf1$ and $\sigma$.

For completeness the remaining finite types do not give an extra possibility. A nontrivial principal series whose reduction contains a factor in (10) must be
$\operatorname{Ind}(\operatorname{Teich},\operatorname{Teich}^{-1})$. The projective nonsplit Cartan acts regularly on $\mathbf P^1(\mathbf F_p)$, so its invariant line in this induction is one-dimensional. The normalizer element fixing a point has eigenvalue ratio $-1$. It acts on that line by $\operatorname{Teich}(-1)=-1$, hence there is no normalizer invariant. The Steinberg representation has no nonsplit-Cartan invariant, since it is the permutation representation on that same regular set with its constant line removed. Nontrivial scalar twists of the trivial or Steinberg representation have none of the factors in (10). The trivial finite type would be unramified at $p$, contrary to the exact new level. Thus (12) is forced.

The finite type corresponding to (12) is exactly the fundamental type in the theorem. The use of projectivity in (7) permits this argument for every constituent supported at the Eisenstein ideal, even when several such constituents are congruent.

## 5. Consequences and remaining scope

The fundamental type has inertia order $p+1$ and zero monodromy at $p$. The Néron–Ogg–Shafarevich criterion for the auxiliary-adic representation gives good reduction over a tame extension of that ramification index. Its type character contains
$\zeta_{p+1}+\zeta_{p+1}^{-1}$, so the field of rationality of the local representation is $\mathbf Q(\zeta_{p+1})^+$. Galois compatibility of the local type places this field inside $K_f$. This proves the degree bound. The standard component has $K_f$-dimension at least two, proving the rank bound.

The split Steinberg factor at $2$ gives positive toric rank. An abelian variety of CM type has potentially good reduction everywhere, so $A_f$ cannot be of CM type.

Every point and every Kummer class in this proof came from the original $E$ and its actual two-division fibre. The proof does not show that this standard component is disjoint from divisors of CM points, does not bound the varying cubic class groups, and does not prove the Serre uniformity completion criterion. The zero Legendre-class case is governed instead by [the uniform height and matched-pole estimate](R2119-uniform-height-and-matched-pole-mass-on-the-zero-legendre-kummer-branch.md).

## Sources

* H. Darmon and L. Merel, *Winding quotients and some variants of Fermat's Last Theorem* (1997), Theorem 6.1 and Proposition 6.5. [Author manuscript](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf).
* J.-P. Serre, *Le problème des groupes de congruence pour SL₂* (1970), Corollary 3, p. 499. [Author copy](https://www.college-de-france.fr/media/jean-pierre-serre/UPL8543926451197744553_Serre_Pb._Congruence_SL2.pdf).
* A. Pizer, *An Algorithm for Computing Modular Forms on Γ₀(N)* (1980). [Paper](https://wstein.org/msri06/refs/Pizer-An_Algorithm_for_Computing_Modular_Forms_on_Gamma0N.pdf).
* B. Edixhoven, *The weight in Serre's conjectures on modular forms* (1992), Theorems 2.5 and 2.6. [Author publication page](https://websites.math.leidenuniv.nl/edixhoven/public_html_rennes/publications/weight.html).
* B. Conrad, F. Diamond and R. Taylor, *Modularity of certain potentially Barsotti–Tate Galois representations* (1999), Lemma 3.1.1. [Author manuscript](https://math.stanford.edu/~conrad/papers/cdtmaster.pdf).
