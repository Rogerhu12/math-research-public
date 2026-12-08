# The complete products remaining after the three original marked orbits are removed

**Status: proved.** This theorem supplies the complete remaining products while deliberately making the original complete products zero. It does not supply an original nonzero value or prove either usual-primary goal.

Let $K=\mathbf Q(i)$, $d=219$, $E=E_d$ and put $D=iP$, $S=Q+D$, with the actual points $P,Q$ of R57.89. Use one Gaussian prime above the auxiliary rational prime $q$, write its normalized generator $\pi=a+bi$, and reduce $i$ to $I\in\mathbf F_q$. We work on the base ray of [R57.136](R57-one-hundred-thirty-sixth-supplement-the-original-marked-chord-and-the-two-complete-duplication-norms.md), commit 79d7ff8ad7209541cadd91eb1f7a988d820ffbcc: $q\equiv13\bmod24$, $(73/q)=-1$, $\pi\equiv3+2i\bmod8$, and the twelve old sign conditions in R57.97 (8). In the construction below we choose the first option of R57.106, taking the odd primes in the last column of that table to have positive sign. The more restricted Frobenius class used for the moving fibres of R57.125 and R57.127 is unnecessary here. Finitely many bad primes of all fixed data are understood to be removed.

For every sufficiently large split study prime $p$, every $a_0\ge1$, every subset $I_0\subset\{Q,D,S\}$, and every vector

$$

   (e_0,e_Q,e_D,e_S)\in(\mathbf Z/p^{a_0})^4

$$

there is a positive-density set of auxiliary prime ideals of $K$ of degree one with the following simultaneous properties. Their rational norms supply a positive-density set admitting the indicated choice of Gaussian prime. Set $m=p^{2a_0}$. On this set $m\mid q-1$ and both Gaussian study eigenvalues are different from $1,-1$ modulo $p$. In $P_-(B)$ of R57.136 the actual mark $B_T=(x(2T)/d)^2$ belongs to the selected factor $H_-$ exactly when $T\in I_0$. For the original oriented Miller value $C_q$, the complete four-colour product $\mathcal B_q$, and its specified root $B_{*,q}$ of R57.126 we have

$$

      j_m(C_q)=0,\qquad j_{p^{a_0}}(B_{*,q})
        =j_{p^{a_0}}(\mathcal B_q)=0.
                                                               \tag{1}

$$

If $J_0=-35/97$ is the short-orbit value and $J_T$ is the full $\mu_4$-orbit factor at $B_T$, then all four fixed values have their prescribed readings $j_{p^{a_0}}(J_T)=e_T$, including $j_{p^{a_0}}(J_0)=e_0$. Define $R_{I_0,q}$ to be the product over **all** the other selected free orbits in the two true Lang groups from R57.134. Then

$$

    j_{p^{a_0}}(R_{I_0,q})=-e_0-\sum_{T\in I_0}e_T.
                                                               \tag{2}

$$

This determines the reading of the entire remaining product. In particular that product can have a primitive reading even with both readings of the complete original products zero as in (1). The angular coordinate $j_m(u)$ uses a fixed primitive root $\zeta_m$ and a prime above the chosen Gaussian prime: $u^{(q-1)/m}=\bar\zeta_m^{j_m(u)}$. At lower precision we use the compatible primitive root, so the index reduces without a factor. Assertions about prescribed coordinates use these choices, and the density is for the fixed $p,a_0,I_0$ and vector.

## An integral certificate for the eight choices of actual orbit

Use the three first-column matrices of R57.136. For the following certificate encode the matrix by

$$

 \Gamma(A,B,C,E)=
 \begin{pmatrix}A+Bi&C-Ei\\-C-Ei&A-Bi\end{pmatrix}.

$$

Its adjugate is quaternionic conjugation; its determinant is $A^2+B^2+C^2+E^2$. Take $g_Q=(0,169,-73,0)$, $g_D=(0,48,-73,0)$ and $g_S=(12480,4991,-8833,0)$. They send the line at infinity to the original slopes $I x(T)/d$. Their respective norms are $33890,\ 7633,\ 258682370$; the last is the product of the first two. At the chosen Gaussian place the normalized norm-$q$ matrix for infinity is $\beta_\infty=\Gamma(-a,-b,0,0)$.

Here is an integer certificate. In each row the first three bits indicate membership of $Q,D,S$, in that order. Write $A_0+B_0i$ for the listed Gaussian residue; impose $\pi\equiv A_0+B_0i\bmod 8\cdot258682370$. The next three entries are integer quaternions $g'_Q,g'_D,g'_S$ and the final triple gives the actual labels $0,i,j,\mathbf k$ encoded by $0,1,2,3$. The signs of the fourth matrix coordinate are part of the stated convention.

| Mask | $A_0$ | $B_0$ | $g'_Q$ | $g'_D$ | $g'_S$ | Labels |
|---|---:|---:|---|---|---|---|
| 000 | -5 | 51736474 | $(0,-43,179,0)$ | $(0,48,-73,0)$ | $(7566,2457,6221,12518)$ | 2,1,0 |
| 001 | -165 | 3043322 | $(0,-43,179,0)$ | $(54,-60,-21,-26)$ | $(12986,-5715,6505,-3882)$ | 2,2,3 |
| 010 | -205 | 3043322 | $(0,-43,179,0)$ | $(-40,-46,-61,-14)$ | $(4356,-7337,-9361,-9912)$ | 2,3,1 |
| 011 | 131 | 15216610 | $(0,169,-73,0)$ | $(-40,-46,-61,-14)$ | $(7330,11949,-5287,-5850)$ | 2,3,3 |
| 100 | -58685 | 15266 | $(74,107,129,18)$ | $(0,48,-73,0)$ | $(-8280,-6057,3439,-11900)$ | 3,1,1 |
| 101 | 610555 | 898 | $(74,107,129,18)$ | $(0,-8,87,0)$ | $(-4254,-14275,-5655,2198)$ | 3,1,3 |
| 110 | -745045 | 898 | $(74,107,129,18)$ | $(-40,-46,-61,-14)$ | $(-380,10611,-1557,-11980)$ | 3,3,2 |
| 111 | -338365 | 898 | $(74,107,129,18)$ | $(40,-46,-61,14)$ | $(-4978,-7107,-7031,-11574)$ | 3,3,3 |

For verification compute $g'_T\,\Gamma(-A_0,-B_0,0,0)\operatorname{adj}(g_T)$ by ordinary matrix multiplication. The norm of $g'_T$ is the norm $M_T$ of $g_T$. Each coordinate of this product is divisible by $M_T$. In the quotient the real coordinate is $1\bmod4$ and the last three coordinates $b',c',e'$ are even. Put $b_2=b'/2\bmod2$, and similarly for $c_2,e_2$. The label in the last column is the two-bit sum of $b_2$, $2c_2$, and $3e_2$ in $(\mathbf Z/2)^2$, as in R57.124. These are direct integer equalities and reductions using the displayed table. Alternatively all the checks are given by this short verifier, where a triple following the real coordinate is multiplied with the negative of the usual vector cross product in the matrix convention above.

~~~python
def mul(x, y):
    a,b,c,e = x
    f,g,h,k = y
    return (a*f-b*g-c*h-e*k, a*g+b*f-c*k+e*h,
            a*h+b*k+c*f-e*g, a*k-b*h+c*g+e*f)

def nq(x):
    return sum(v*v for v in x)

def verify(A, B, g, gprime):
    M = nq(g)
    assert nq(gprime) == M
    prod = mul(mul(gprime, (-A, -B, 0, 0)), (g[0],-g[1],-g[2],-g[3]))
    assert all(v % M == 0 for v in prod)
    a,b,c,e = (v//M for v in prod)
    assert a % 4 == 1 and all(v % 2 == 0 for v in (b,c,e))
    return (b//2 % 2) ^ (2*(c//2 % 2)) ^ (3*(e//2 % 2))
~~~

In each row $A_0\equiv3,\ B_0\equiv2\bmod8$ and, for each $r=5,17,449,3389$, direct powering gives $(A_0^2+B_0^2)^{(r-1)/2}\equiv1\bmod r$. These are all the odd primes dividing the modulus displayed above. Thus the residues are invertible there and satisfy the first R57.106 choice whenever there is an overlap. The separate requirements at $3,73$ and the remaining primes of R57.97 are imposed by CRT. In particular $\pi\equiv-1\bmod3$ may be retained. For any $\pi$ so chosen $g'_T\beta_\infty\operatorname{adj}(g_T)/M_T$ has the same integral residue modulo $4$ as in the certificate. Its norm is $q$ and it annihilates $g_T\infty$, since $q\nmid M_T$ and $\beta_\infty$ annihilates infinity. Hence it is the normalized original row on that line by the uniqueness in R57.124. The translations between lifts under $[2]$ preserve membership in the $\mathbf k$ set, by the action explicitly computed in R57.134. This proves the claimed memberships. The three values are distinct simple roots in the full minus-group polynomial after excluding the finitely many primes where their distinct characteristic-zero ordinates on the quotient coincide. It also identifies the collision in the logarithm-free formula from R57.136: at a selected root $P_-'=H_-'(P_-/H_-)$, and at a complementary root $P_-'=H_-(P_-/H_-)'$, each evaluation being at that very root.

## Four specified multiplicative factors

In the coordinates of R57.134 define

$$

 w(z)=-z/(z-1),\quad
 g(z)=\frac{49-121w(z)}{25-169w(z)}
       \frac{(25+187w(z))^2-104^2w(z)}{(97+187w(z))^2-40^2w(z)}.

$$

If $r=x(T)/d$, duplication gives $z=x(2T)/d=(r^2+1)^2/(4r(r^2-1))$. Put $J_T=g(z)g(-z)$. In order $Q,D,S$ the inputs $r$ are $169/73,\ 48/73,\ (4991-12480i)/8833$. The marked orbit contains both signs of the abscissa, each once modulo negation. Thus for all primes of a chosen row the actual full product, before any angular map, is

$$

          B_{*,q}=J_0\prod_{T\in I_0}J_T\, R_{I_0,q}.
                                                               \tag{3}

$$

The factor $J_0$ accounts for the unique short orbit in the plus group. The reductions of the same fixed $J_T$ exist for every row; a factor enters (3) exactly when its label is $\mathbf k$.

The following small valuation certificate ensures independent Kummer coordinates. All entries are valuations of the rational field norms from $K$. The columns are $J_Q,J_D,J_S,J_0$.

$$

 \begin{array}{c|rrrr}
 101&-2&0&0&0\\
 197&0&-2&0&0\\
 17&0&0&1&0\\
 7&0&0&8&2
 \end{array}                                                     \tag{4}

$$

For a reproducible calculation use the rational duplication formula above, substitute into $g(z)g(-z)$, and for $(u+vi)/w$ in integer coordinates take $v_\ell(u^2+v^2)-2v_\ell(w)$. The following Sage expressions give (4) directly.

~~~python
K.<i> = QuadraticField(-1)
def g(z):
    w = -z/(z-1)
    return (49-121*w)/(25-169*w) * ((25+187*w)^2-104^2*w)/((97+187*w)^2-40^2*w)
def orbit(r):
    z = (r^2+1)^2/(4*r*(r^2-1))
    return g(z)*g(-z)
values = [orbit(K(r)) for r in (169/73,48/73,(4991-12480*i)/8833)] + [K(-35/97)]
table = [[val.norm().valuation(l) for val in values] for l in (101,197,17,7)]
assert table == [[-2,0,0,0],[0,-2,0,0],[0,0,1,0],[0,0,8,2]]
~~~

Let $L=K(\mu_m)$. At all four row primes $L/K$ is unramified once $p$ avoids that fixed list. If a product $\prod J_T^{u_T}$, including $T=0$, is an $m$th power in $L$, every valuation in $K$ at those four rational primes is divisible by $m$: restriction to $K$ multiplies each valuation by the ramification index one. Taking their sums weighted by residue degrees gives (4) times the column $(u_T)$ modulo $m$. The determinant is $8$, a unit, so all exponents vanish modulo $m$. Kummer theory gives a full $(\mathbf Z/m)^4$ translation group for $L(J_T^{1/m}:T=0,Q,D,S)/L$. The whole field is Galois over $K$. Conjugation on this group by an element over $\operatorname{Gal}(L/K)$ is multiplication by its cyclotomic character, since the four base elements are fixed. As $K\cap\mathbf Q(\mu_m)=\mathbf Q$, some such character differs from $1$ by a $p$-unit. The full translation group is therefore in the commutator subgroup over $K$. In particular the intersection with any abelian extension of $K$ is contained in $L$.

## Correcting the Miller reading while fixing all four radicals

Let $F/K$ be a finite abelian extension containing $L$, the full CM torsion field $K(E[m])$, and the ray fields imposing the selected row and study conditions. The torsion extension over the CM field is abelian. In the two study coordinates prescribe $\pi=(u,u^{-1})\bmod m$ for a unit $u$ different from $1,-1\bmod p$. The original signs give the same generic eigenvalue restrictions used in R57.107–108. These congruences can also have exact $v_p(q-1)=2a_0$ by prescribing the norm one digit further. They occur for a Gaussian ray class by CRT with the fixed row. Its Frobenius fixes $L$. By the preceding intersection calculation it has lifts acting on the four radicals by any prescribed elements of $\mu_m$. We may take arbitrary lifts of the four desired indices from precision $p^{a_0}$ to $m$. Fix one such Galois element.

Here it is important to correct the actual $C_q$ without changing these four actions. We give the argument using the fixed generalized Jacobian of R57.107. Over $K$ put $G_0=J_{[D]+[-D]}(E)$, with its torus written as $\mathbf G_m$, and $y_0=[Q]-[O]\in G_0(K)$. Choose the identification on principal divisors given by $h\mapsto h(D)/h(-D)$. The extension parameter is $2D$ up to the corresponding simultaneous sign. The field of $G_0[m]$ and $[m]^{-1}y_0$ over $F$ has the following central translations of the division point. Write $V=E[m]$, and choose a module splitting of $G_0[m]$ and one point $[m]^{-1}y_0$. On $G_F$ the two off-diagonal actions are a character-valued row $\lambda:V\to\mu_m$ and a translation $v\in V$; these are the Weil-paired Kummer class of $2D$ and the Kummer class of $Q$. This is the torsion of the Poincaré extension used in R57.87, now in the R57.107 fixed model. In upper triangular coordinates $(\lambda,v,c)$ the middle product contributes $\lambda(v')$ to $c$ for two composed elements. Their commutator contributes

$$

                     \lambda(v')-\lambda'(v)

$$

and has zero row and zero $V$ translation. We use additive coordinates for $\mu_m$ in this calculation.

The two translation coordinates have full joint image over $F$. For completeness, $P,Q$ are independent over $\mathbf Z[i]$ over $K$: rational and imaginary parts separate using conjugation, and these two rational points are independent by R57.89. The saturation index of their submodule in the fixed Mordell--Weil group, and the factor $2$ in $2D$, exclude only finitely many $p$. Kummer theory then gives independent classes in the two copies over $\mathbf Z[i]/p$. Their restriction to $G_F$ remains injective on their span: the abelian group $\operatorname{Gal}(F/K)$ contains an element acting by $-1$ on $E[p]$ from CM study inertia, so Sah's identity kills $H^1(\operatorname{Gal}(F/K),E[p])$. Explicitly, for a central element $z$ acting as $-1$ and any cocycle $c$, commutativity gives $(z-1)c(g)=(g-1)c(z)$; hence $-2[c]=0$, which forces $[c]=0$ for odd $p$. The two split CM axes have distinct residual characters. On each axis a proper image in the two translation coordinates would give a nonzero linear combination of the two Kummer classes with zero restriction in that axis; apply the corresponding idempotent in $\mathbf Z[i]/p$ and use the preceding independence. Thus the joint image modulo $p$ is the full pair of copies of $E[p]$. For the $m$-division actions over the same $F$, multiplication down to $p$ gives precisely these mod-$p$ actions. Nakayama gives the full image at $m$. These arguments are unchanged on enlarging the abelian ray field.

It follows from the perfect Weil pairing that any central coordinate can be supplied by such a commutator of two elements of $G_F$. Both elements can be lifted to the compositum containing the four radicals. Their commutator fixes every radical: its action on $F(J_T^{1/m}:T=0,Q,D,S)/F$ is trivial because that extension is abelian. This proves the required independence even though the central coordinate and the radical coordinates can have the same cyclotomic Galois character. Compose the fixed Frobenius lift with this commutator. It retains the selected row, torsion action and all four prescribed angles.

To see exactly what this changes at $q$, take a prime giving the specified Frobenius conjugacy class in the finite compositum, with a prime above it selecting the specified element. Put $N=\#E(\mathbf F_q)=q+1+2a$. Both $N$ and $2b$ are $p$-units in the generic case. On $V$ Frobenius minus identity is invertible; on $\mu_m$ Frobenius is identity. For a lift of $y_0$ under $[m]$, adjust its projection in $E[m]$ so that its elliptic projection is Frobenius-fixed. This adjustment depends only on the row's lower translation $v$ and torsion action, which the central commutator left unchanged. Its $N$-multiple now lies on the torus, since its elliptic projection lies in $E(\mathbf F_q)$. The Kummer discrepancy of that multiple changes by precisely $N$ times the chosen central translation in $\mu_m$. In the displayed torus convention the point being divided is

$$

       [N]y_0= h_{N,Q}(D)/h_{N,Q}(-D)=Y_q .

$$

Good reduction is used away from the fixed supports and $p$. Thus $j_m(Y_q)$ can be varied freely. Equivalently $j_m(C_q)$ can be varied freely, by the actual finite-field identity $C_q^N=Y_q^{2b}$ of R57.94 and R57.107. For the zero value in particular, first fix the unique Frobenius-fixed elliptic projection of an $m$-division point as above. On the lifts with that projection the displacement is a single toric element of $\mu_m$, because Frobenius fixes $\mu_m$. Compose with its inverse central translation. The resulting Frobenius fixes an entire division point of $y_0$. This is a condition on the finite Galois element before Chebotarev; at every resulting prime it makes $Y_q$ an $m$th power on the torus. The set of resulting prime ideals has positive density, and degree greater than one has density zero among prime ideals of the quadratic field. In particular we may impose $j_m(C_q)=0$ with all four prescribed residue indices.

Finally use the integral formula of R57.107–108 on these original generic primes:

$$

           (j_m(\mathcal B_q)/12)^2
                =\gamma_p^{\rm mark}\,j_m(C_q)^2 \pmod m .

$$

Only the integral direction is needed. In its no-division presentation one can choose the auxiliary test pair with unit $d_{P,Q}$ as in R57.88; the same formula follows. No nonvanishing of $\gamma_p^{\rm mark}$ is used. The right side is zero, so $j_m(\mathcal B_q)$ is divisible by $p^{a_0}$. Since $\mathcal B_q=B_{*,q}^{96}$ and $96$ is a $p$-unit, the asserted lower-precision vanishing of both complete readings follows. Taking the angular reading at that lower precision in the literal product (3) proves (2). This gives no nonzero angular reading for the complete original product.

The displayed integer tables can also be regenerated by [the exact Gaussian-matrix and Gaussian-rational checker](../scripts/r137-original-orbits-and-four-factor-valuations.mjs). It uses no floating-point operations for the certificates. The proof's conclusion is (1)–(2), not an estimate for the number of auxiliary primes as the number of marked orbits or the study modulus grows.
