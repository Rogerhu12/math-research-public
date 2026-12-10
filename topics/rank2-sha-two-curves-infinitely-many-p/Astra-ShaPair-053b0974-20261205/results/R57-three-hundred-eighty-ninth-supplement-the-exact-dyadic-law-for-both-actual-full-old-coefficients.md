# R57.389. An exact dyadic law for both actual full-old coefficients

For the integral common tests of R378 and R383 the answer at the dyadic place is (7) below. **Both individual reduced denominators grow at least exponentially** on the common ray. In contrast their quotient loses the whole exponential, including the binary digit term. The argument uses the original marked central values, with no change of the study-prime local conditions.

Let $K=\mathbf Q(i)$, $E_1:y^2=x^3-x$, $\Omega>0$ the positive generator of the real period lattice for $dx/(2y)$, and $\psi=\psi_1$ its primary Gaussian Hecke character. Write $L_s=L_K(\psi^{4s+2},2s+2)$, with the primitive Euler factors. Use the minimal adjoint modulus $f=2$ in the normalization of R308, so that
$$
 d_{\min}(s)=-\frac{2\pi^{2s}L_s}{(2s)!\Omega^{4s+2}} .
$$
The character $\psi^{4s+2}$ has conductor $(2)$. Indeed its finite part is the square of the primary character at $(1+i)^3$, hence factors modulo $(2)$; on the two units $1,i$ modulo $(2)$ it has respective values $1,-1$. At its nontrivial dyadic inertia it has no primitive Euler factor. For every $s\ge0$ we prove
$$
                v_2\!\bigl((2s+1)!\,d_{\min}(s)\bigr)=-2.                 \tag{1}
$$
The result holds independently of the study prime and for every weight, including the even weights used for the two full-old projection coefficients. Auxiliary omissions in a nonminimal presentation of (1) must be restored.

## 1. The weight-two Eisenstein series at the marked level

Extend the character on $\mathbf Z[i]/2$ by zero on nonunits, writing $h(m,n)=1$ for $(m,n)=(1,0)\bmod2$, $-1$ for $(0,1)\bmod2$. Consider
$$
 E(\tau)=\sum_{m,n} h(m,n)(m+n\tau)^{-2}.
$$
Group the two congruence classes by translates of $2\mathbf Z+2\tau\mathbf Z$. Their difference converges absolutely in this grouping, by a uniform $O((|m|+|n|)^{-3})$ subtraction on compact subsets of the upper half-plane. With $e_1,e_3$ denoting the values of the Weierstrass function of $\mathbf Z+\tau\mathbf Z$ at $1/2,\tau/2$, respectively,
$$
 E(\tau)=\tfrac14(e_1-e_3)=\tfrac{\pi^2}{4}\vartheta_3(\tau)^4 .
$$
The second equality is Jacobi's half-period formula for the full lattice, for which the real half-period is $1/2$. Let $w=(i-\tau)/(i+\tau)$. The term indexed by $a=m+ni$ in $(1+w)^{-2}E(\tau)$ becomes $h(a)(a+\bar a w)^{-2}$. Consequently
$$
 [w^{2s}](1+w)^{-2}E(i(1-w)/(1+w))=4(2s+1)L_s .                    \tag{2}
$$
To match the boundary Hecke sum to its primitive value, insert $N(a)^{-u}$ for $\Re u>0$, use all four associates, then let $u\downarrow0$. For real $u$ near zero the derivative of the smoothed homogeneous summand defining the translated-class difference is $O_s(|a|^{-3-2u})$ uniformly outside a finite set. Dominated convergence in these groupings therefore gives exactly the Taylor coefficient. The local primitive unitary value is accounted for by $h=\epsilon^{4s+2}$; conjugating ideals leaves the series unchanged.

## 2. A pair of rational differential equations

Put
$$
 A(x)={}_2F_1(1/4,1/4;1/2;4x^2),\qquad
 B(x)=x\,{}_2F_1(3/4,3/4;3/2;4x^2),\qquad U(x)=B(x)/A(x).
$$
Romik, *The Taylor coefficients of the Jacobi theta constant $\theta_3$*, Ramanujan J. 52 (2020), Theorems 2–3, equations (7), (9)–(11), gives the formal identity
$$
 \frac{(1+w)^{-2}\vartheta_3(i(1-w)/(1+w))^4}{\vartheta_3(i)^4}
       =S(\sqrt{2\Phi}\,w),\qquad S(U(x))=A(x)^2,
 \quad \Phi=\frac{\Gamma(1/4)^8}{128\pi^4}.
$$
In detail Romik's $U_{\rm R}(t)=B(\sqrt t)/(\sqrt t\,A(\sqrt t))$, $V_{\rm R}(t)^2=A(\sqrt t)$; his fourth power sends $tU_{\rm R}(t)^2$ to our $U(x)^2$ and contributes the normalization $2\Phi$. His $\vartheta_3(1)$ uses the positive real variable, equal to $\vartheta_3(i)$ in upper-half-plane convention. Author's article: https://danromik.com/resources/papers/jac3.pdf .

There is an elementary dyadic proof of
$$
   S(U)\in\mathbf Z_2[[U^2]],\qquad S(U)\equiv(1+U^2)^{-1}\pmod2. \tag{3}
$$
Write $D=1-4x^2$. Both $A$ and $B$ solve $(Dy')'=y$, with leading terms $1,x$. For any two solutions their product $F$ satisfies
$$
 D^2F'''-24xD F''-(12-112x^2)F'+16xF=0.
$$
This follows by twice substituting $y''=(8xy'+y)/D$ after differentiating the product. For $F=A^2=\sum f_n x^{2n}$ and $q_n=2(n!)f_n/2^n$, comparison gives $q_0=2,\ q_1=1$ and, for $n\ge2$,
$$
 (2n-1)q_n=(8(n-1)^2+1)q_{n-1}-(2n-3)^3q_{n-2}.
$$
Hence $q_n\in\mathbf Z_2$ and its reduction is the period-three sequence $0,1,1$. For $n>0$,
$$
 v_2(f_n)=s_2(n)-1+v_2(q_n),
$$
where $s_2(n)$ counts the binary ones. Thus $A^2$ is integral, and the only positive indices $n$ with $f_n$ odd are powers of two: no power of two is divisible by three. Its reduction is $E(x)=1+\sum_{j\ge0}x^{2^{j+1}}$, with $E^2+E=x^2$.

For $F=AB=x\sum b_n x^{2n}$, set $r_n=n!b_n/2^n$. Here $r_0=1,r_1=1$; the same symmetric-square equation gives, for $n\ge2$,
$$
 (2n+1)(2n-1)r_n
 =(2n-1)\bigl(2(2n-1)^2+1\bigr)r_{n-1}
       -16(n-1)^4r_{n-2}.
$$
Therefore every $r_n$ is odd, $v_2(b_n)=s_2(n)$, and $AB\equiv x\pmod2$. It follows that $U=(AB)/(A^2)$ is an integral odd series with unit linear coefficient. Its inverse $X(U)$ is also integral, and $U\equiv x/E(x)$. Substituting $E^2+E=x^2$ gives $(1+U^2)E=1$ in characteristic two. This proves (3). In particular $b_s^\star=[U^{2s}]S$ is a dyadic unit for every $s$. No inference about the valuation of a fourfold sum is made just from oddness of the individual Romik integers.

## 3. Period and factorial

For the Gaussian curve as above the full real period is $\Omega=\Gamma(1/4)^2/(2\sqrt{2\pi})$. For example $2\int_1^\infty dx/(2\sqrt{x^3-x})=\frac12 B(1/4,1/2)$. Thus $2\Phi=\Omega^4/\pi^2$. The exact Jacobi formula at $i$ gives $L_0=\pi^2\vartheta_3(i)^4/16=\Omega^2/8$. Equations (2)–(3) now say
$$
 L_s=\frac{\Omega^{4s+2}}{8\pi^{2s}(2s+1)}b_s^\star,\qquad
 d_{\min}(s)=-\frac{b_s^\star}{4(2s+1)!},
$$
which proves (1).

Specifically use R376 (5), with the full-old projection and the tests of R378, R383. With $V_b$ containing all normalized local factors, the corrected old norm and any finite test factors, the square is
$$
 Q_b(s)^2=\mathrm{const}_b\,V_b(s)
 \frac{(4\pi)^2}{(2s+1)^2}
 \frac{\prod_h L_{h,s}}{((\pi/4)L_s)^2}
 =\mathrm{const}'_b\,V_b(s)\,
 \frac{\prod_h(\pi^s L_{h,s}/\Omega^{2s+1})}{(b_s^\star)^2}.
 \tag{4}
$$
Here the four $L_{h,s}$ are primitive as specified just below; $L(1,\chi_K)=\pi/4$. As in R376 (6), calibrating at any one nonzero weight shows that the final constant is a nonzero algebraic number. This identity uses the coefficient of the full projector: the depleted line is orthogonal to all the positive degeneracies, with the norm correction of R378 (3). Every old odd prime contributes only unit powers at the dyadic coefficient place. The finite factors and inverses which are nonzero at $s=0$ therefore have bounded dyadic valuation in a fixed sufficiently small arithmetic neighborhood of zero. The unitary dyadic representation is fixed for $4\mid s$: $(1+i)/\sqrt2\in\mu_8$, the unit character has order dividing four, and $\chi_{137,2}=1$. Its Whittaker newvector is $1_{\mathbf Z_2^\times}$, its primitive $L$-factor is one, and its deleted norm ratio is one. These conclusions account for all five fixed-old local inputs in the primitive adjoint calculation. The four primitive numerator rows require a separate argument.

## 4. A single common dyadic model for the four genuine numerators

Let $h$ now be any of the four primitive marks for either $b$, and write $L_{h,s}=L_K(\psi^{2s+1}\xi_h,s+1)$ on the fixed branch $4\mid s$. The finite part is included in the weight $h$. On Gaussian restriction the rational quadratic characters from $T,k,F$ can all be taken of odd discriminant: replace a rational square class by its negative when necessary, since $-1$ is a square over $K$. Thus the complete mark has dyadic conductor dividing $(1+i)^3$, and is realized at level $N=4m$, where for each row $m$ is the product of the odd rational primes of its primitive conductor. Indeed at each odd prime the finite twist is quadratic via norm, ramified at both primes above a split conductor prime and at the one prime above an inert conductor prime. Thus $m\mid3\cdot73\cdot137\cdot419$, and there is no unwanted omission. For $\Psi=\psi^{2s+1}\xi_h$ use the weight $h(a)=\overline{\epsilon_\Psi(a)}$, extended by zero off units, with $\Psi((a))=\epsilon_\Psi(a)a^{2s+1}$. This weight is independent of $s$ on our branch.

Define $E_h(\tau)$ by taking at $u=0$ the continuation of
$$
 \sum_{m',n} h(m'+ni)(m'+n\tau)^{-1}|m'+n\tau|^{-2u},
$$
with zero terms omitted. For clarity, the shifted lattice sum for $z$ off a lattice $\Lambda$ is regular there: apply the Mellin integral with kernel
$\sum_{\ell\in\Lambda}\overline{z+\ell}\exp(-t|z+\ell|^2)$
and multiplier $t^u/\Gamma(1+u)$. By Poisson summation the zero mode is zero and the small-$t$ end decays exponentially in $1/t$ times a polynomial. This holds with any fixed derivatives on compact sets of marked lattices. At $u=0$ the resulting periodic function is the completed zeta $e_\Lambda(z)=\zeta_\Lambda(z)-\eta_\Lambda(z)$, with $\eta$ the real-linear extension of the quasi-periods. Indeed its $\bar z$-derivative continues from
$-u\sum |z+\ell|^{-2-2u}$ to $-\pi/\mathrm{area}(\Lambda)$ by the ordinary Gaussian zero mode, agreeing by Legendre's relation. Its principal part is $1/z$ by separating the local summand. The difference is then holomorphic, periodic and odd, hence zero. Thus $E_h$ is the finite sum of $h(a)e_{\mathbf Z+\tau\mathbf Z}((m'+n\tau)/N)/N$ over the marked classes. These are holomorphic weight-one sections on the open modular curve, algebraic in the differential and marking: the zeta addition formula gives their sums and differences by chord and tangent slopes. Explicitly, for $P$ of order $d>2$, sum the addition formula for $e(kP+P)-e(kP)-e(P)$ for $1\le k\le d-2$; the left side is $-d e(P)$, and $e(P)=0$ for order two.

Now take the pure holomorphic disk coefficient of $(1+w)^{-1}E_h(\tau(w))$. In the regularized sum the holomorphic part of a term is obtained from
$$
  a^{-1}|a|^{-2u}(1+w)^u(1+\bar a w/a)^{-1-u},\qquad a=m'+ni .
$$
Every fixed coefficient continues regularly to zero, also with a fixed angular monomial $\bar a^k/a^k$ inserted: the shifted Mellin kernel then uses the harmonic polynomial $\bar z^{2k+1}$ with zero average, and exponent $t^{k+u}/\Gamma(1+k+u)$. Hence only the constant of $(1+w)^u$ contributes in the limit. For $4\mid s$, the coefficient is $4(-1)^s L_{h,s}$ by counting associates as in R376 (2) and conjugating ideals.

Use $\lambda=(e_2-e_3)/(e_1-e_3)$ and $x=\lambda-\tfrac12$ (the opposite sign for $x$ gives the same bounds). The elliptic curve can be scaled and translated to
$$
 {\cal E}_x:\quad y^2=(v^2-1)(v-2x),\quad \omega_x=dv/(2y).
$$
The full real period is $\pi\vartheta_3(\tau)^2/\sqrt2$, since the extremal normalized roots differ by two. The ratio of the odd and even solutions of the Legendre period equation gives $U(x)=\sqrt{2\Phi}\,w$. Indeed in the two real periods $K(\lambda),K(1-\lambda)$ the even half-sum is $K(1/2) A(x)$; their normalized difference is a constant times $B(x)$. The ratio is $w$ and Romik's identity fixes the positive scalar. The normalized centered period is $A(x)$. Consequently the normalized algebraic weight-one modular section $G_h(x)$, obtained by evaluating on $({\cal E}_x,\omega_x,\mathrm{mark})$, satisfies, up to one nonzero fixed algebraic factor,
$$
 [U^s]\;A(X(U))\,G_h(X(U))
       = (-1)^s\pi^s L_{h,s}/\Omega^{2s+1}.
$$
Here $X$ is the integral inverse of $U$ from §2. This uses the genuine period for weight one rather than its square.

We use a quotient on a larger disk in §6, so no assertion about the boundedness of this weight-one series by itself is required.

## 5. The exact primitive reference numerator

For the mark $b=1,\xi=1$ one can evaluate all coefficients individually. For every $4\mid s,\ s\ge0$,
$$
 v_2\!\left(\frac{\pi^s L_K(\psi^{2s+1},s+1)}
                     {\Omega^{2s+1}}\right)
       = -2-\frac{s}{2}+s_2(s).                                      \tag{5}
$$
This is one of the four actual numerator factors in the reference projection. Its exponential dyadic denominator is present before combining the four rows.

Here are the phases, including the ground constant. On the odd classes modulo 4 of $m+ni$ the character for the lattice summand $1/(m+ni)$ is $\bar\epsilon$; indeed the sum over the four associates uses $\bar\psi/N=\bar\epsilon/(m+ni)$. Its values on $(1,0),(1,2),(0,1),(2,1)$ are $1,-1,i,-i$, with negatives on the negatives of these classes. For a lattice of periods $1,\tau$ put $e(Q)=\zeta(Q)-\eta(Q)$, where $\eta$ is the real-linear quasi-period homomorphism at torsion points. Pairing the eight marked classes and scaling the lattice by four gives
$$
 E_h(\tau)=\tfrac12\{e(1/4)-e(1/4+\tau/2)
                    +i[e(\tau/4)-e(1/2+\tau/4)]\}.
$$
This follows also by regularized summation of the odd marked classes. Write $e_j$ for the three half-period roots. At a quarter point above $e_j$ one has $e(Q)=-m_Q/2$, where $m_Q=\wp''(Q)/(2\wp'(Q))$: apply the zeta duplication formula and $e(2Q)=0$. The four possible slopes at halves are $\pm\sqrt{e_j-e_k}\pm\sqrt{e_j-e_l}$; in $e(Q)-e(Q+e_l)$ only the root $\sqrt{e_j-e_k}$ survives, up to its sign. One can see this without assigning either sign to an abstract point: set $r^2=e_j-e_k,\ h^2=e_j-e_l$ and $x(Q)=e_j+rh,\ y(Q)=-rh(r+h)$. Then $m_Q=-(r+h)$, the addition law at $e_l$ gives $x(Q+e_l)=e_j-rh,\ y(Q+e_l)=rh(h-r)$, and $m_{Q+e_l}=-(h-r)$. The signs on the original analytic branches are fixed by $\tau=i$: for the full real lattice of $E_1$ the first difference equals $1$, whereas the second difference equals $-i$ by $e(iz)=-i\,e(z)$. Consequently $E_h(i)=\Omega$ on the unit-period lattice and $L_K(\psi,1)=\Omega/4$. On $\mathcal E_x$ of §4 the first difference is $+\sqrt{1-2x}$, and the second, multiplied by $i$, is $+\sqrt{1+2x}$. This accounts for all marks and preserves the varying period of its differential.

It follows from the normalized disk expansion that
$$
  \frac{4\pi^s L_K(\psi^{2s+1},s+1)}{\Omega^{2s+1}}
    =[U^s]\,W(U),\qquad
 W(U)=A(X(U))\,
   \frac{\sqrt{1-2X(U)}+\sqrt{1+2X(U)}}2 .
$$
Set $x=y/(1+y^2)$, $C(y)=A(x)/\sqrt{1+y^2}$. Over the formal disk, the factor comprising the average of the two roots equals $1/\sqrt{1+y^2}$, as $(1\pm y)^2/(1+y^2)=1\pm 2x$. The transformed differential equation $((1-4x^2)A')'=A$ is
$$
 ((1-y^4) C')'=2y^2 C .
$$
It has $C(0)=1,C'(0)=0$; in particular $C=\sum c_j y^{4j}$ and
$$
 (4j)!c_j=\prod_{t=0}^{j-1}(4t+1)^2(4t+2)^2 .
$$
For $j\ge1$, this gives $v_2(c_j)=-2j+s_2(j)$. The sequence of valuations strictly decreases since its increment from $j-1$ is $-1-v_2(j)$. The period quotient $U(y)=U(x(y))$ and its inverse are integral by (3), with unit linear coefficient. In addition $U(y)/y\in\mathbf Q[[y^4]]$, since its numerator is the odd partner transformed by the same differential equation and gauge. In composing $C$ with the inverse, the last term in degree $4j$ has strictly smaller valuation than every preceding term and has multiplier 1. This proves (5).


## 6. Bounded ratios on the full unscaled disk, with all four original marks

Work in $R={\cal O}_L[[y]]$, $F=\operatorname{Frac}R$, with $L/\mathbf Q_2$ fixed and sufficiently large. Set $x=y/(1+y^2)$; all these changes have integral coefficients. The ratio of the weight-one sections
$$
             R_h(y)=G_h(x(y))/G_{\bar\epsilon}(x(y))
$$
belongs to $2^{-C}R$ for *every* original mark. Here the denominator is the primitive reference section of §5, taken in the same algebraic differential. The proof must treat odd torsion and the dyadic marking separately.

First all four abscissas of nonzero points of order three on ${\cal E}_x$ belong to $R$. Indeed the division polynomial is
$$
 P_x(v)=3v^4-6v^2-1-8xv(v^2-3)-16x^2 .
$$
For every root $r$ at $x=0$, $r^2=1\pm2/\sqrt3$, so
$v_2(r)=0,\ v_2(r^2-1)=1,\ v_2(r^2-3)=3/2,\ v_2(3r^2-1)=3/2$.
In $P_x(r+2z)/16$ all coefficients are integral. At $(x,z)=(0,0)$ the derivative in $z$ is $24r(r^2-1)/16$, a unit. The implicit-function theorem over $\mathcal O_L$ gives a root $r+2z(x)$ with $z(0)=0$. The four roots are distinct in the fraction field. They enumerate the four lines in ${\cal E}_x[3]$; the kernel of the permutation action of $\mathrm{GL}_2(\mathbf F_3)$ on those lines is precisely its scalar subgroup. The quadratic twist by this scalar Galois character therefore has full rational 3-torsion over $F$.

This twist has good reduction over the entire ring $R$. Its full-level-three point is $F$-rational and its $j$-invariant belongs to $R$: in Legendre coordinates the only possible varying denominator divides a power of $1-4x^2$, an $R$-unit. The fixed-determinant noncuspidal fine scheme $Y(3)$ is finite over the $j$-line over $\mathcal O_L$ (3 is invertible, and $\mu_3$ is adjoined). The point extends over $R$, because the image of its finite coordinate ring in $F$ is integral over $R$, which is normal. Pull back the universal elliptic curve. This is the prime-to-characteristic finite modular scheme theorem of Deligne–Rapoport/Katz–Mazur; see Conrad, *Arithmetic moduli of generalized elliptic curves*, (2007), introduction and §4, https://math.stanford.edu/~conrad/papers/kmpaper.pdf . Equivalently use the Hesse pencil with full three marking. Consequently on the good twist every fixed odd level $m$ splits after a fixed unramified extension of the residue field: the finite étale $m$-torsion over the henselian local ring $R$ is determined by its closed fiber. Over the original curve every Galois action on this fixed odd torsion is therefore a common sign.

At level four the roots of ${\cal E}_x$ are $1,2x,-1$. The field of all their halves is contained in $F(\sqrt{1+y^2})$, after adjoining $i,\sqrt2$ to the constants. This follows from
$\sqrt{1\pm2x}=(1\pm y)/\sqrt{1+y^2}$ and the halving formula of §5. Its possible nontrivial automorphism flips each of these two small roots and fixes the root of the difference of the extreme half-periods. Denoting $Q_1=1/4,\ Q_3=\tau/4$ in the marked coordinates, the computation of $Q+e_l$ in §5 shows that this automorphism sends
$$
 Q_1\mapsto Q_1+2Q_3,\qquad Q_3\mapsto Q_3+2Q_1 .
$$
Thus on the four primitive pairs $(1,0),(1,2),(0,1),(2,1)$, and their negatives, the dyadic weight $\bar\epsilon$ is multiplied by the same $-1$. Each $h$ is, in CRT coordinates, this same dyadic weight times the old odd finite character evaluated at the Gaussian norm, apart from a fixed scale/choice of unit generator. The odd factor is invariant under changing the sign of its odd coordinate. CRT-identification at the two factors may multiply either coordinate by a fixed odd rational integer, which commutes with the displayed matrix; an unramified local character contributes only a fixed uniformizer factor. It follows that $G_h$ and $G_{\bar\epsilon}$ transform by exactly the same sign under every element of $G_F$. The reference is generically nonzero by §5. Their ratio belongs to $F$, with the very marking fixed above; no invariance under independent rotations of the labels has been used.

Finally, $G_h^{12}/\Delta$ is a modular function with no poles on the characteristic-zero open elliptic modular curve: $G_h$ is holomorphic and $\Delta$ has only cuspidal zeros. Since the curve of its finite level is finite over $\mathbf A^1_j$, this function is integral over $L[j]$. Multiply it by a fixed power of 2 to make an integral equation over $\mathcal O_L[j]$ (the monic relation has only finitely many coefficients). Evaluating at the marked family gives an element integral over $R$. In the chosen model $\Delta$ is $2^6(1-4x^2)^2$ up to a fixed convention, while $G_{\bar\epsilon}$ is a fixed constant times $1/\sqrt{1+y^2}$ by §5. Hence $\Delta/G_{\bar\epsilon}^{12}$ is a bounded element of $R$. We conclude that a fixed multiple of $R_h(y)^{12}$, hence of $R_h(y)$, is integral over $R$; this ratio lies in $F$, so normality gives $2^C R_h(y)\in R$. This division is used only for the explicit primitive reference. A generic modular form can have horizontal zeros that preclude the same argument.

## 7. Interpolation after the common hypergeometric factor and the valuation of each original old coefficient

Write $t=y^4$ and $c_j=[y^{4j}]C(y)$ as in §5. Define $Q(t)=y/U(x(y))$ and $K(t)=y\,d\log(U(x(y)))/dy$. Both are integral series in $t$, with constant one. Write $R_h^{[0]}(t)=\sum_{d\ge0}[y^{4d}]R_h(y)t^d$. Fix the constant normalization $\lambda_h\in L^\times$ including the comparison of distributions in §§4–5, so that the true normalized primitive coefficient
$N_h(j)=\pi^{4j}L_{h,4j}/\Omega^{8j+1}$
is $\lambda_h[U^{4j}](C(y)R_h(y))$. For the reference the constant is $1/4$. Factors from using different odd twist Néron frames are a fixed scalar and a power of a fixed odd unit, and may instead be retained analytically on a fixed dyadic weight component. Define
$$
 \begin{split}
 T_a(J)&=\prod_{r=0}^{a-1}
 \frac{2(J-r)(4(J-r)-1)}{(4(J-r)-3)(2(J-r)-1)},\\
 F_h(J)&=\lambda_h\sum_{a\ge0}T_a(J)[t^a]\{K(t)\,R_h^{[0]}(t)\,Q(t)^{4J}\}.
 \end{split}
$$
Then $F_h\in L\langle J\rangle$, and for every nonnegative integer $j$,
$$
                       N_h(j)=c_j F_h(j).                                \tag{6}
$$
Indeed the denominators in $T_a$ are Gauss units, so $v_{\rm Gauss}(T_a)\ge a$. The degree $a$ coefficient of $Q^{4J}$ is a sum of $\binom{4J}{k}$ times integral scalars, $k\le a$. In the numerator of this binomial the $k$ linear factors have total Gauss valuation at least $\lfloor k/2\rfloor+\lfloor k/4\rfloor$, while $v_2(k!)\le k$. The coefficient has Gauss valuation $\ge-a/4-O(1)$; multiplication by $K R_h^{[0]}$ costs at most one fixed bound independent of $a$. This proves convergence even in the closed-disk Tate algebra. At a nonnegative integer, $T_a(j)=0$ for $a>j$ and $T_a(j)=c_{j-a}/c_j$ otherwise by the two factors in the §5 recurrence (including $T_0=1$). Formal change of variable in $\operatorname{res} C(y)R_h(y) U^{-4j}\,dU/U$ yields (6).

For the actual fixed character choice, R348–R372 certify all four reference ground central values nonzero, and two target ground central values vanish from the original rank-two factors. No $F_h$ is the zero analytic function. Indeed by R378 both genuine projections are nonzero at every sufficiently large $s$ divisible by four. Equation (4) and (6) force each of the eight factors to be nonzero at all such weights.

Set $m_b=\sum_h\operatorname{ord}_{J=0} F_h(J)$. Then $m_1=0,\ m_{137}\ge2$. On integers $s=4j>0$ on a fixed ray $L\mid s$ (including a sufficiently small dyadic neighborhood of zero on the ground tame component), there are constants $A_b$ such that
$$
 v_2(Q_b(s))=-s+2s_2(s)+\frac{m_b}{2}v_2(s)+A_b,\qquad
 v_2\!\left(Q_{137}(s)/Q_1(s)\right)
       =\frac{m_{137}}2 v_2(s)+A_{137}-A_1 .                            \tag{7}
$$
For this choose $j$ sufficiently close to zero that the valuation of $F_h(j)/j^{\mathrm{ord}_0 F_h}$ equals that of its nonzero constant. Retain the fixed tame residue classes, including the odd torsion root-of-unity factors in the finite extensions used as dyadic coefficient fields. For rational odd tame primes split in $K$, it suffices to keep any odd-order residue parameters in the finitely many normalizations on the ground branch. For the actual Gaussian generators their residue field at 2 is $\mathbf F_2$, while any old finite characters and metaplectic phases are constant on the chosen component. Fixed old local factors and Euler factors in §3 are nonzero at zero, so their valuations are constant on that neighborhood. The unit $b_s^\star$ from (3) guarantees the adjoint costs no additional amount. Insert (6) and $v_2(c_j)=-2j+s_2(j)$ in the exact full-old square formula of §3 and divide by two. This gives both assertions. Since this formula on rational values holds at adjacent arbitrarily high $v_2(s)$, it also implies $m_{137}$ is even since the Q-values are rational. In particular each individual denominator contains an exponentially large dyadic power along the indicated split study-prime progression $s=p-1$. In their ratio this entire linear and digit-sum contribution cancels. The residual valuation measures the order of a dyadic analytic function at one point; its order at 2 need not equal the order of any study-$p$ Selmer group.


## 8. A consequence for the integral Hecke lattice

Take $L$ also divisible by the common modulus of R383. Its denominator divisibility applied to the **reference alone** proves
$$
 v_2(J_{\rm CM}(s))\ge s-2s_2(s)-O(1)
 \qquad (s>0,\ L\mid s).
$$
Indeed for this row $m_1=0$, and the internal CM projection has a fixed denominator on this ray. Thus the exponent of the collective CM versus non-CM congruence module has at least this much dyadic valuation, irrespective of any study-prime lower bound. In particular an attempt to contradict a *fixed polynomial* lower bound for the whole denominator from R377 by a small upper bound for this exponent fails already at the single old prime 2. Passing to the actual ratio does cancel this loss. No control of the remaining prime divisors of the ratio, or of the varying order $r_p$, is inferred.
