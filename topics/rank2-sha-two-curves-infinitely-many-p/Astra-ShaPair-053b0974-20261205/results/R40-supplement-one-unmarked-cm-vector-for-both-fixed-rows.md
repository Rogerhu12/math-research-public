# R40 supplement. One unmarked ordinary CM vector for the two fixed rows

The symbols $\pi,\bar\pi,a_p$ retain R36's actual CM Fourier-root normalization. Signed representatives in the quaternion sphere have the same even-degree operator but do not replace these Fourier roots; see the explicit convention in [R40](R40-native-quadratic-digit-in-the-ordinary-cm-weight-two-p-lattice.md).

**Proved intermediate result.** This puts both original quadratic digits in the same integral test with a common unit factor. Their simultaneous nonvanishing for unbounded primes is not proved.

Use the two primitive fixed $W_d,v_d$, and (1)–(4) of [R40](R40-native-quadratic-digit-in-the-ordinary-cm-weight-two-p-lattice.md), with its normalization $m=p-1,\ n=2m$. All assertions concern the selected split $p$-adic place. Take $J_2,\sigma$ as there; $\mathcal H_2$ denotes the dyadic Hurwitz maximal order and $\mathcal H_2^\times$ its unit group. At maximal level at all odd places and in the identity spin component, take the same CM representation $\operatorname{AI}(\rho^{n+1})$, with degree-$n$ vector $Z_n\in S^*(\mathbb Q(i))$. Its type at 2 contains $(J_2,\sigma)$ and right translation by the fixed integral norm-3 element interchanges the spin components and preserves the type as in that result. Normalize $Z_n$ in the local polynomial-dual lattice to have residue
$$
  \overline Z_n=\sum_{a\in\mathbb P^1(\mathbb F_p)}
  (\sigma(\alpha_a)-a_p^{-1})e_a.                                  \tag{J1}
$$
Indeed the unmarked old module is one-dimensional with $W=1$, so the elementary old/ordinary identity $A_p^2-1$ from (3) already gives this line for the unit eigenvalue $\lambda_p\bmod p=a_p$. It is nonzero since $a_p\ne\pm1\bmod p$. One scalar unit lifts the requisite normalization; every subsequent formula uses this same $Z_n$. Such a unit may be taken in $\mathbb Z$ localized at $p$, as this is the residue field of the chosen Gaussian place.

Put $r_{137}=1,\ r_{219}=1+i+j$, $c_d=(r_d^{-1})_2$. In the finite test-vector table $\Phi_+(c_{137})=\Phi_-(c_{219})=1$. The same unmarked $Z_n$ may be evaluated in the component $c_d$ by right translating the unmarked adelic form by $c_d^{-1}$; this changes no odd eigenvalue and preserves $J_2,\sigma$. For each old direction tuple $y$, take a fixed integral generator $\gamma_y$ of its norm-$d$ right ideal, with coordinates congruent modulo 2 in the Lipschitz order to $r_d$. Indeed its integral generators differ by the eight Lipschitz units, and for $d=137$ there is one odd coordinate, for $d=219$ three; right multiplication by $1,i,j,k$ places the pattern in the required position uniquely, up to sign. Then $\gamma_y^{-1}=c_d j_y,\ j_y\in J_2$, and $\sigma(j_y)=W_d(y)$. For the last identity evaluate the primitive degree-zero test $\Phi_\pm$ at $\gamma_y^{-1}$ and use its character on integral representatives, with the displayed value $+1$ at $c_d$.

Let $g_y=g(\gamma_y)=\left(\begin{smallmatrix}A_y&B_y\\C_y&D_y\end{smallmatrix}\right)$ over $\mathbb Z[i]$. Form the vector on all old directions
$$
      B_{d,n}(y)=d^{-m} W_d(y)\,g_y Z_n.                            \tag{J2}
$$
The scalar $d^{-m}$ is the unitary normalization of the degree-$2m$ infinity action, a unit at $p$. This is precisely the vector of values at the norm-$d$ neighbours of the unmarked CM form: remove the old translates on the left by $\gamma_y^{-1}$, leaving the indicated dyadic component and the archimedean action. Equivalently the formula can be verified wholly on the Brandt operators. For every split $\ell\nmid 2d$, with $a$ an image line of a primary norm-$\ell$ letter $\alpha_a$, set $y'=\alpha_a^{-1}y$ and
$$
             \beta=\gamma_y^{-1}\alpha_a\gamma_{y'}.
$$
The specified old image lines show this is integral at every $q\mid d$; its determinant is $\ell$ and it is integral at all other odd primes. At 2 it lies in $c_dJ_2c_d^{-1}=J_2$, since $r_d$ commutes with $J_2$ modulo $4\mathcal H_2$. Therefore up to a central sign which affects neither $\sigma$ nor $S^*$, $\beta$ is a primary norm-$\ell$ generator. Its image modulo $\ell$ is $\gamma_y^{-1}a$, and these exhaust the $\ell+1$ lines. Its sign is
$$
       W_d(y)\sigma(\beta)=\sigma(\alpha_a)W_d(y').
$$
Here conjugation by $c_d$ preserves $\sigma$. It follows term by term that $A_\ell B_{d,n}=\lambda_\ell B_{d,n}$. In the full adelic construction (J2) takes local translates of the original CM form and so lies in that full CM eigensystem also at the good inert primes; the displayed split computation additionally fixes all normalization signs.

Taking $\ell=p$ in the same factorization and using (J1) gives
$$
 \overline{B}_{d,n}(y)=\sum_a
 \big(\sigma(\alpha_a)W_d(\alpha_a^{-1}y)-a_p^{-1}W_d(y)\big)e_a.
$$
We used $d^{-m}=1\bmod p$; linear substitutions on $e_a$ permute the projective evaluation vectors. After the augmentation-zero projection in each old coordinate, (J2) thus yields exactly $Y_d^{\rm ord}$ of the native CM result with scalar $b_p=1$ for **both** original rows. This projection never affects pairing with $v_d$.

Define the following forms with Gaussian integer coefficients, where all linear forms and all integer weights are fixed independently of $p$:
$$
 \begin{split}
 L_y&=A_yX+B_yY,\qquad M_y=C_yX+D_yY,\qquad \xi_y=v_d(y)W_d(y),\\
 G_{d,m}&=\sum_y\xi_y(L_y M_y)^m,\qquad
 H_{d,m}^{+}=\sum_y\xi_yL_y^{2m},\qquad H_{d,m}^{-}=\sum_y\xi_yM_y^{2m}.
 \end{split}
$$
The geometry and the original signs are retained. Substitution in the two extreme vanishings and the middle congruence (4) gives
$$
 \langle Z_n,H_{d,m}^+\rangle=\langle Z_n,H_{d,m}^-\rangle=0,
 \qquad p^2\mid\langle Z_n,G_{d,m}\rangle\quad\text{in }\mathbb Z_p,
$$
and simultaneously
$$
             2\bar\pi\,s_d\equiv-\langle Z_n,G_{d,m}\rangle/p^2\pmod p,
                   \qquad d=137,219 .                                \tag{J3}
$$
In fact (4) has $\lambda_p\equiv\bar\pi\pmod p$ and $d^{-m}\equiv1\pmod p$, while $m>2$. The exact extreme equations are those for the original old $\tau_d\rho^{\pm2m}$ characters and use their rank-two zero. This construction supplies a common integral test and common unit factor but does not show that either reduced pairing in (J3) is nonzero for unbounded $p$.