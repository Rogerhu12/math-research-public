# R21 — A positive rational Gram kernel and an explicit archimedean determinant bound for the fixed period product

**已证明；中间进展。** This result uses exactly the two periods in [R18](R18-one-fixed-quadrature-on-the-same-nodes-at-all-primes.md). It supplies positive, nonzero rational determinants and their complex upper bound for the bare kernel and polynomial weights. It does not identify these polynomial weights with the complete original marked sections.

## The fixed analytic function is a Pick function

To distinguish the argument from the deformation parameter, write
$$
 \mathcal B(z)={}_2F_1(1/12,5/12;1/2;z),\qquad
 \mathcal U(z)={}_2F_1(7/12,11/12;3/2;z),
 \qquad J(z)=\frac1{\mathcal B(z)\mathcal U(z)}.
$$
Set \(g(z)=1-J(z)\). We use the branches at zero continued to \(\mathbb C\setminus[1,\infty)\). For \(0<a,b\) the Euler integral
$$
 {}_2F_1(a,b;a+b;z)
 =\frac1{\mathrm B(b,a)}
   \int_0^1 u^{b-1}(1-u)^{a-1}(1-zu)^{-a}\,du                  \tag{1}
$$
follows near zero by termwise binomial expansion and the beta integral, and then throughout the cut plane by analytic continuation. In the upper half-plane the argument of \(1-zu\) lies strictly between \(-\pi\) and zero for \(0<u<1\). If \(a<1\), every integrand value in (1) therefore lies in the open sector with arguments between zero and \(a\pi\). This convex sector has angle less than \(\pi\), so its positive integral has the same strict argument bounds and is nonzero.

Apply this with \(a=1/12,b=5/12\) and \(a=7/12,b=11/12\). The product of the two integrals has argument strictly between zero and \(2\pi/3\). Its reciprocal has negative imaginary part, so \(g\) maps the upper half-plane into itself. Both periods are positive and analytic on the real interval \((-\infty,1)\). Thus \(g\) is a Pick function, real analytic there, with \(g(0)=0\).

Define rational numbers
$$
 c_n=[z^{n+1}]g(z)=-[z^{n+1}]J(z),\qquad n\ge0.
$$
The Pick characterization of Hausdorff moments, Jian-Guo Liu and Robert L. Pego, *On generating functions of Hausdorff moment sequences*, Trans. AMS 368 (2016), 8499–8518, Theorem 1, (iii)\(\Rightarrow\)(i), gives a finite positive measure \(\mu\) on \([0,1]\) such that
$$
       \frac{g(z)}z=\int_0^1\frac{d\mu(x)}{1-zx},\qquad
       c_n=\int_0^1 x^n\,d\mu(x).                              \tag{2}
$$
[Published theorem and proof, pp. 8500–8502](https://sites.math.duke.edu/~jliu/pdf/Liu_Pego_TAMS_2016.pdf).
Its mass is explicitly
$$
 \mu([0,1])=c_0=\mathcal B'(0)+\mathcal U'(0)
            =\frac5{72}+\frac{77}{216}=\frac{23}{54}.           \tag{3}
$$
Only this published characterization is imported; the particular Pick verification above and the determinant estimates below are given here.

## Infinite support and every positive Hankel determinant

For the positive parameters in (1), as \(z=1-\epsilon\) increases to one along the real interval, substitution \(v=1-u\) shows
$$
 {}_2F_1(a,b;a+b;1-\epsilon)
        =\frac{\log(1/\epsilon)+O(1)}{\mathrm B(b,a)}.
                                                                    \tag{4}
$$
Indeed on \(0<v<\epsilon\) the integral is bounded, and on \(\epsilon<v<1/2\) its integrand is \(v^{-1}(1+O(v)+O(\epsilon/v))\). The errors integrate to \(O(1)\), as does the part \(v\ge1/2\). All constants here may depend on the two fixed parameters. Hence
$$
 J(1-\epsilon)\sim
 \frac{\mathrm B(5/12,1/12)\mathrm B(11/12,7/12)}
      {\log^2(1/\epsilon)} .                                  \tag{5}
$$
The function \(g\) is not rational. If it were rational, its finite limit \(g(1)=1\) would make the singularity at one removable, and the nonzero rational function \(1-g\), which tends to zero, would vanish there to a positive integral order. This contradicts (5). A finite-support measure in (2) would give a rational function, so \(\mu\) has infinite support.

For every \(m\ge1\) set
$$
             D_m=\det(c_{i+j})_{0\le i,j<m}.
$$
This is a rational number, and \(D_m>0\). To prove strictness, its matrix is the Gram matrix of \(1,x,\ldots,x^{m-1}\) in \(L^2(\mu)\). A nonzero polynomial has only finitely many real zeros and therefore cannot vanish on the infinite support of \(\mu\). Its squared norm is positive. The same argument applies to each shifted determinant \(\det(c_{i+j+r})\), \(r\ge0\), since multiplying the measure by \(x^r\) leaves infinite support.

There is an explicit upper bound, with no asymptotic capacity theorem needed:
$$
       0<D_m\le
          \left(\frac{23}{54}\right)^m4^{-(m-1)^2},\qquad
       \limsup_{m\to\infty}D_m^{1/m^2}\le\frac14.              \tag{6}
$$
Let \(T_j\) denote the usual Chebyshev polynomial, with \(T_j(\cos\theta)=\cos(j\theta)\). The polynomials
$$
 Q_0(x)=1,\qquad Q_j(x)=2^{1-2j}T_j(2x-1)\quad(j\ge1)
$$
are monic, and satisfy \(\|Q_j\|_{[0,1]}\le2\cdot4^{-j}\). The triangular change from monomials to this basis has determinant one. Hadamard's inequality for their Gram matrix therefore gives
$$
 D_m\le \prod_{j=0}^{m-1}\int Q_j^2\,d\mu
 \le c_0^m\prod_{j=1}^{m-1}(4\cdot16^{-j})
 =c_0^m4^{-(m-1)^2},
$$
which proves (6).

## Exact polynomial-weight Gram entries

Let \(P_i\in\mathbb Q[z]\), and choose integers \(u_i\ge\deg P_i\). Then the *specified coefficients of the same kernel* obey
$$
 K_{ij}:=-[z^{u_i+u_j+1}]P_i(z)P_j(z)J(z)
      =\int_0^1 Q_i(x)Q_j(x)\,d\mu(x),\qquad
 Q_i(x)=x^{u_i}P_i(x^{-1}).                                   \tag{7}
$$
Here \(Q_i\) is a polynomial. The constant term \(1\) in \(J=1-z\sum c_nz^n\) cannot contribute, because the requested degree exceeds \(\deg(P_iP_j)\). Expanding the remaining product and applying (2) proves (7) term by term. Consequently this matrix is positive semidefinite, and positive definite exactly when the \(Q_i\) are linearly independent. Taking \(P_i=1,u_i=i\) recovers \(D_m\).

This is an actual comparison with R18, including the rational coordinate factor. For \(A=-a^2\), put
$$
 \kappa=-27/(4A^3)=27/(4a^6),\qquad z=\kappa t^2.
$$
Then \(B_a(t)=\mathcal B(\kappa t^2)\), \(U_a(t)=\mathcal U(\kappa t^2)\), and if \(s_{ij}=u_i+u_j+1\),
$$
 K_{ij}=-\kappa^{-s_{ij}}\,
 [t^{2s_{ij}}]\frac{P_i(\kappa t^2)P_j(\kappa t^2)}
                         {B_a(t)U_a(t)}.                     \tag{8}
$$
The factors in (8) are fixed rational row, column and common scalings. They are units outside a fixed finite set of primes. In the stated range of R18, this precise coefficient has the actual finite-node comparison proved there.

For these polynomial inputs, the nodes also pair exactly under \(t_C\mapsto-t_C\): they are the complete simple zeros of the even vanishing period. They are nonzero, so their \(z_C=\kappa t_C^2\) form exactly \((p-\chi_{-4}(p))/2\) distinct nodes. The two terms of each pair in R18 are identical for the even numerator and exponent in (8), and can be combined with the factor two. This reduces the node count for these precise entries, while leaving R18's denominator and error qualifications in force.


## A positive determinant for the exact truncations of any fixed marked germ

The preceding positivity also gives a nonzero matrix for the actual Taylor truncations of a specified algebraic marked germ, with no need for that germ itself to be a Pick function. Retain \(J_a(t)=J(\kappa t^2)=1/(B_a(t)U_a(t))\). Define a positive symmetric measure \(\nu\) on \([-\sqrt\kappa,\sqrt\kappa]\) as \(\kappa/2\) times the sum of the pushforwards of \(\mu\) under \(x\mapsto\sqrt{\kappa x}\) and \(x\mapsto-\sqrt{\kappa x}\). Its moments satisfy
$$
 b_n:=\int y^n\,d\nu(y)=-[t^{n+2}]J_a(t),\quad
 b_{2j}=\kappa^{j+1}c_j,\quad b_{2j+1}=0.                     \tag{9}
$$
Let \(F(t)=f_rt^r+f_{r+1}t^{r+1}+\cdots\) be any fixed nonzero convergent germ with first nonzero coefficient \(f_r\), and set
$$
 P_i(t)=\sum_{k=r}^{r+i}f_k t^k,\quad u_i=r+i,\qquad
 \mathcal K^{F}_{ij}
 =-[t^{i+j+2r+2}]P_i(t)\overline{P_j}(t)J_a(t).
$$
The bar conjugates coefficients, not the variable. As in (7), this is precisely the Hermitian Gram matrix in \(L^2(\nu)\) of
$$
 Q_i(y)=y^{r+i}P_i(y^{-1})
       =f_r y^i+f_{r+1}y^{i-1}+\cdots+f_{r+i}.
$$
The change from \(1,y,\ldots,y^{m-1}\) is triangular with diagonal \(f_r\), so for every \(m\ge1\) we have the exact identity
$$
 \boxed{\quad
 \det(\mathcal K^{F}_{ij})_{0\le i,j<m}
  =(f_r\overline f_r)^m\,\det(b_{i+j})_{0\le i,j<m}>0.
 \quad}                                                        \tag{10}
$$
It holds for the actual germ in any fixed complex embedding; if its coefficients are algebraic it is also an equality of algebraic numbers.

For completeness the latter bare determinant is explicit in terms of the positive rational determinants already controlled. Put \(e=\lceil m/2\rceil\), \(o=\lfloor m/2\rfloor\), and \(D_o^{(1)}=\det(c_{i+j+1})_{0\le i,j<o}\), with the empty determinant equal to one. Permuting even and odd rows and the same columns in (9) gives
$$
 \det(b_{i+j})=\kappa^{m(m+1)/2}D_e D_o^{(1)}.                \tag{11}
$$
The measure \(x\,d\mu\) has mass at most \(23/54\), so the same Chebyshev proof bounds \(D_o^{(1)}\). Equations (6), (10), (11) imply
$$
 \limsup_{m\to\infty}
 \left|\det\mathcal K^F_m\right|^{1/m^2}
          \le\frac{\sqrt\kappa}{2}.                            \tag{12}
$$
All Taylor coefficients above \(f_r\) cancel from the determinant; this is an exact triangular-basis fact, not a bound on their sizes.

For either original weight-one marked section the registered transverse result gives \(r=1\) and a nonzero algebraic \(f_1\), a unit away from fixed exceptions. Thus (10) genuinely supplies fixed, everywhere nonzero characteristic-zero determinants built from those original truncations, and keeps the prescribed conjugate germ. The trace formula of R18 applies to each of their polynomial numerators in its stated range.

What is not proved is a transfer of the simultaneous bad central conditions to a sufficient extra rank loss of these particular truncated matrices. Substituting truncations for the complete original section in a Fourier identity requires an estimate for each omitted tail in that identity. Neither positivity nor (10) supplies that arithmetic estimate.


## Integral Smith invariance of the original truncation matrix

There is an integral consequence of (10) that must be retained in any arithmetic use. Let \(L\) be a number field containing all coefficients and their complex conjugates, and let \(\mathfrak p\) be a finite prime of \(L\). Assume
\[
 F,\overline F\in\mathcal O_{L,\mathfrak p}[[t]],\qquad
 f_r,\overline f_r\in\mathcal O_{L,\mathfrak p}^{\times}.
\]
For each \(m\), let \(C_m\) be the triangular coefficient matrix of the polynomials \(Q_i\) in the ordered monomial basis \(1,y,\ldots,y^{m-1}\). Its diagonal is \(f_r\), and hence
\[
 C_m,\overline C_m\in\mathrm{GL}_m(\mathcal O_{L,\mathfrak p}),
 \qquad
 \mathcal K^F_m=C_m(b_{i+j})_{0\le i,j<m}\overline C_m^{\,t}.
\]
Both matrices therefore have exactly the same Smith elementary divisors at \(\mathfrak p\), not merely determinants of equal valuation. If the bare moments are not integral, multiply both matrices by a common uniformizer power first; integral row and column equivalence then gives the assertion after shifting every elementary-divisor valuation back by that power. This argument works for every \(m\).

For the two original algebraic marked sections, the good fine model makes their entire raw power series and conjugates integral outside a fixed finite set, independently of \(m\). Their first transverse coefficients are nonzero algebraic numbers, so enlarging that fixed set makes them units. Thus the preceding Smith statement applies simultaneously to all the original truncations at every remaining prime.

In particular, an additional rank or valuation consequence of the bad central hypothesis for this matrix would also be a consequence for the bare period matrix. It cannot be obtained simply by replacing the complete section in an angular projection with its truncation. Such an implication still needs a precise identity or tail bound for the very entries under consideration.
