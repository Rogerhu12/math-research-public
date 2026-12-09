# R1 — Exact logarithm Frobenius shear and original fixed old residue dual

2026-12-10. Proved local theorem, not either Sha endpoint. Extends the leading 3p jet of c7418b2e/R1 (f4b059828add13a13b55a52a5c0b61159d10374e) to the first Frobenius block and gives the explicit carry operator for the original Newton digits of 7d21c9af/R1 (8b162bd48836fb144f414d4f53fd0c5d6fe4b801), in the uncalibrated single-pole primitive. Old dual factors, not the full old residues, become fixed algebraic numbers on Frobenius classes.

## 1. Exact shear

Fix either original curve E:y²=x³-Dx with D=d², d=137,219. Let p=4k+3≥7 be good inert, T=(0,0), omega=dx/(2y), delta=d/omega. Work at a chosen place in a fixed finite Galois field containing the old torsion and weights, with perfect residue field. At O put w=x^(-1/2), y=-w^(-3)sqrt(1-Dw⁴). In characteristic zero let

$$h_n=4^{-n}{2n\choose n}D^n,\quad X(w)=\sum_{n\ge0}\frac{h_n}{4n+1}w^{4n+1},\quad S(X)=\zeta(X)+y(X)/x(X).$$

The zeta addition identity at T gives S(X)=zeta(X+T)-zeta(T); translation sends x to -D/x and y to Dy/x². Hence delta S=D/x, and

$$ S(X(w))=D\sum_{m\ge0}\frac{h_m}{4m+3}w^{4m+3},\qquad S(X)=DX^3/3+O(X^7). \tag{1}$$

Use the same rational unit u as in c7418b2e, namely -(-1)^(k+1) binom(2k+2,k+1)D^(k+1)/(2(p+1)); its reduction is D binom(2k+1,k)(-D)^k by the quadratic character formula for 2. In the residue field define

$$P_p=y\sum_{j=0}^k{2k+1\choose j}(-D)^j x^{2k-2j},\qquad r=-P_p(P+T)/u.$$

**Theorem.** The reduced jets satisfy

$$\boxed{r=X+u^{-1}S(X)^p\bmod X^{p^2},\qquad X=r-u^{-1}S(r)^p\bmod r^{p^2}.} \tag{2}$$

Here S is reduced only in degrees less than p before taking the power. Also dr=omega.

Proof. Every X coefficient in degree <p² is integral: the denominator 4n+1, when divisible by p, has valuation one, and the lowest base-p digit of n is a0=(3p-1)/4=3k+2, causing a carry in n+n. S is integral below degree p by (1) and integral reversion of X. For n=a+mp in the range 4n+1<p², 0≤a<p, 2m<p. Lucas gives h_n/(4n+1) ≡ h_a h_m/(4a+1) for a≤2k+1, and zero for a>2k+1 except a=a0. In the latter case the exact factorial ratio

$$\binom{2mp+2a_0}{mp+a_0}=\binom{2mp}{mp}
 \frac{\prod_{j=1}^{2a_0}(2mp+j)}{\prod_{j=1}^{a_0}(mp+j)^2}$$

has only the factor p(2m+1) at j=p in the displayed numerator, and all displayed denominators are units. Divide by p, reduce, and apply Lucas to the first binomial coefficient. This gives h_(a0+mp)/p ≡ (h_a0/p)(2m+1)h_m. Write κ=h_a0/p mod p. Wilson gives binom(2a0,a0)/p ≡ -(2k+1)!/(a0!)², a0! k! ≡ (-1)^(k+1), and ((2k+1)!)²≡1. Therefore

$$u\kappa=\frac{(-1)^{k+1}D^p}{(k+1)4^{a_0}}\equiv2D,$$

since 4^a0≡2(2/p)=2(-1)^(k+1) and 4(k+1)≡1. The resonant coefficient is thus (2D/u)(2m+1)h_m/(4m+3) at w^(p(4m+3)).

Put V(w)=(1-Dw⁴)^(-1/2) and U(w)=sum_(a=0)^(2k+1) h_a w^(4a+1)/(4a+1). The entire reduced logarithm is

$$X(w)=U(w)V(w^p)+(2D/u)\sum_{p(4m+3)<p^2}\frac{(2m+1)h_m}{4m+3}w^{p(4m+3)}\pmod{w^{p^2}}. \tag{3}$$

P_p is the polynomial polar part of (y/x)^p at O, with principal part -w^(-p), by the binomial expansion. Its derivative is regular everywhere, hence constant, and evaluating at T gives delta P_p=-u. Thus dr=omega, r(O)=0, and r has its sole pole of order p at T. Translation gives

$$r(w)=(D/u)w\sqrt{1-Dw^4}\sum_{j=0}^k{2k+1\choose j}(-D)^{2k-j}w^{4k-4j}.$$

Consequently r(w)/V(w^p) is a polynomial of degree 3p and exponents 1 mod 4. Its derivative, V(w)/V(w^p)=(1-Dw⁴)^((p-1)/2), equals U'. Their difference is a polynomial in w^p, so it is a multiple of w^(3p). The highest coefficient from j=0 is D^p/u=D/u. Therefore r(w)=(U(w)+(D/u)w^(3p))V(w^p). Subtract (3) and use 1-2(2m+1)/(4m+3)=1/(4m+3). By (1) the difference is u^(-1)S(X(w))^p mod w^(p²). Integral invertible change to X proves (2); replacing S(X) by S(r) before taking the pth power changes nothing at this precision, since r-X=O(X^(3p)). This proves both directions.

## 2. Original Newton carry operator

Fix 1≤L≤p-2. Keep the original Q=Omega_d c/(8d) for units c modulo 8d in Z[i], weights a_Q=conj(psi°(c))/(4·8d), e_Q=E_1^*(Q), T_Q=(y-y(Q))/(x-x(Q)), x_Q(P)=x(P+Q). Use any rational Z as in 7d21c9af/R1, with possible poles only O (simple) and T, matching the actual corrected zeta zeta_c(X)=zeta(X)-(u/p)X^p through degree Lp. Its existence, integral corrected jet, and original row identification were proved there; the finite part was made explicit in 7518d5b0/R1 (a0a028b5264d7b676555399184348665b690f59f). All three full local proofs were read. Write

$$K_b=\sum_Q a_Q[Y^b]\exp\left((e_Q+T_Q+Z)Y-\sum_{j=2}^{b}\delta^{j-2}x_Q\,Y^j/j!+G(Y)\right),\quad G(Y)=\log(Y/\sigma(Y))\bmod Y^p.$$

Let C_l=overline(u^l b_l/p^l) denote the actual critical Newton digit. The exact local input is C_l=[X^(pl)]K_(l+1), not an arbitrary row. Indeed with the original kernel H_Q=Y exp(-Y conj(z_Q)/A) sigma(z_Q+X+Y)/(sigma(z_Q+X)sigma(Y)), put H_Q^c=H_Q exp(-(u/p)(X^pY+XY^p)), R_j=j!(p/u)^j[X^(pj)Y^(j+1)]H_Q. Since j≤L, XY^p is invisible, and expanding the other exponential gives R_j=sum_(i=0)^j (j)_i(p/u)^i[X^(pi)Y^(i+1)]H_Q^c. The original finite difference b_l=sum_Q a_Q Delta^l R_0/l! selects i=l. Zeta addition identifies the logarithmic expansion with K_b using zeta_c. The cited local theorem gives integral jets and their exact Z realization. K_b is regular at O since the slope and Z principal parts cancel.

Set s_(j,m)=[t^m]S(t)^j, fixed rational numbers with s_(0,0)=1, s_(0,m)=0 otherwise, and only m≥3j, m≡3j mod4 for j≥1 by the CM weight of S. Then the full carry identity is

$$\boxed{C_l=\sum_{j=0}^{\lfloor l/3\rfloor}u^{-j}\sum_{m=3j}^l\overline{s_{j,m}}^{\,p}[r^{p(l-m)+j}]K_{l+1}.} \tag{4}$$

Proof. In (2) let z=u^(-1)S(r)^p/r, of order 3p-1. Formal residue change, using dX=dr to the requisite precision, gives C_l=[r^(pl)](1-z)^(-pl-1) K_(l+1). In characteristic p this power equals (1-z^p)^(-l)(1-z)^(-1). The first factor is 1 through pl. The second expands in powers z^j for j≤floor(pl/(3p-1))=floor(l/3) because l≤p-2. Expand z^j; regularity and j<p require m≤l. This proves (4). In particular C_1=[r^p]K_2, C_2=[r^(2p)]K_3 and

$$C_3=[r^{3p}]K_4+(D/(3u))[r]K_4. \tag{5}$$

The last coefficient is the reduction of the fixed original characteristic-zero coefficient [XY⁴]sum_Q a_Q H_Q. The correction of H_Q starts at degree p in X in these Y degrees, and r-X starts at 3p. Its nonvanishing is not asserted.

Equivalently let eta_(l,j)=Cartier(r^(p-1-j) K_(l+1) omega). Formula (4) equals the pth power of sum_(j,m) u^(-j) overline(s_(j,m)) [r^(l-m)] eta_(l,j)/omega, by the local Cartier formula. This is the first output, not the second.

## 3. Fixed old dual factors

Define F_0=-y/x, and F_n=(-1)^(n-1) delta^(n-1)x/n! for n≥1. These are fixed rational functions; at O their sole principal terms in X are X^(-n-1) (differentiate x=X^(-2)+O(X²) for n≥1). For n≤p-2 the same principal terms hold in r by (2). F_0 has one additional possible pole at T, and all F_n for n≥1 are regular off O. Put

$$\mathcal D_{l,p}=\sum_{j=0}^{\lfloor l/3\rfloor}\sum_{m=3j}^l u^{-j}\overline{s_{j,m}}^p F_{l-m}^p r^{p-1-j}.$$

Each F_n^p r^(p-1-j) has principal part exactly r^(-pn-1-j); the other terms are regular since p-1-j≥0. Thus (4) gives C_l=Res_O(D_(l,p) K_(l+1) omega).

At -Q in its invariant local parameter s the slope T_Q has expansion s^(-1)+O(s). The defining exponential for each original Y coefficient is the coefficient of exp((e_Q+T_Q+Z-zeta(s))Y) Y sigma(s+Y)/(sigma(s)sigma(Y)). This identity follows by taking logarithms through Y-degree b<p; the relevant finite coefficients have integral factorial denominators. The exponential factor is regular in s, and the remaining factor has at most a simple pole with residue Y. Thus K_(l+1) omega has at -Q residue a_Q(e_Q+Z(-Q))^l/l!. This is also the old pole calculation of 7d21c9af/R1. Distinct old prime-to-p torsion sections remain disjoint, different from O,T; there are no other possible poles except T. Consequently all other residues in the preceding O identity are at -Q and T.

To compute the dual values, let L_R=e_R+T_R for prime-to-p nonzero torsion R, and v_Q=L_(-Q)(T), a fixed algebraic number. We prove r(-Q)=overline(v_Q)^p/u. The normalized meromorphic sigma ratio f_R=exp(-X conj(z_R)/A) sigma(X+z_R)/(sigma(X)sigma(z_R)) has logarithmic derivative L_R. For M=ord(R), quasi-periodicity makes f_R^M rational with divisor M[-R]-M[O] and leading coefficient one at O. This proves its algebraicity over the torsion field; disjoint sections and the normalization remove any vertical divisor at a good prime prime to M. Hence L_R omega=(1/M)dlog(f_R^M) is Cartier-fixed on reduction. Since dr=omega, r is a p-basis, and writing L_R=sum_(a=0)^(p-1) c_a^p r^a shows delta^(p-1)L_R=-L_R^p by Cartier and Wilson. Also delta L_R=x(P)-x(P+R), and delta^(p-2)x=-P_p because both sides have principal part r^(-p) at O, their difference is regular everywhere and odd. Applying delta^(p-2) to the slope identity gives P_p(P)-P_p(P+R)=L_R(P)^p, so r(P+R)-r(P)=L_R(P+T)^p/u. At P=O,R=-Q this gives the claimed translation.

For nonzero characteristic-zero v_Q define

$$D_{l,Q}=\sum_{j=0}^{\lfloor l/3\rfloor}\sum_{m=3j}^l s_{j,m}F_{l-m}(-Q)v_Q^{-j}
=[t^l]\frac{\sum_{n=0}^l F_n(-Q)t^n}{1-S(t)/v_Q}. \tag{6}$$

When the reduction of v_Q is nonzero, substitution of r(-Q) into D_(l,p) gives precisely (overline(v_Q)^(p-1) overline(D_(l,Q)))^p, since u^(-(p-1))=1. When the reduction is zero, every exponent p-1-j>0, and the entire dual value is zero. By the global residue theorem this proves the exact full weighted identity

$$\boxed{C_l=-\sum_{Q:\bar v_Q\ne0} a_Q\frac{(e_Q+Z(-Q))^l}{l!}
 (\bar v_Q^{p-1}\overline{D_{l,Q}})^p
 -\operatorname{Res}_T(\mathcal D_{l,p}K_{l+1}\omega).} \tag{7}$$

For fixed l the constants of (6) lie in a fixed finite Galois number field. At an unramified place with specified Frobenius tau, outside the finitely many denominators and primes dividing nonzero v_Q, the dual multiplier in (7) is the reduction of tau(tau(v_Q) D_(l,Q)/v_Q). This follows by applying Frobenius to the preceding explicit product; no averaging over places is involved. For instance D_(1,Q)=x(Q), D_(2,Q)=y(Q), D_(3,Q)=x(Q)^2-D/3+(D/(3v_Q))y(Q)/x(Q).

## 4. Strict scope and check

The new claims are the full exact shear (2) below p², explicit complete carries (4) and fixed old dual factors (6)-(7). The direct finite rational arithmetic script compared the coefficient of every w^(4n+1)<p² in r and X using the exact rational translation formula for r and the correction (1), for p=7,11,19,23,31,43,47,59,67, D=1,137²,219² (10,557 exact identities). This is a check of the local theorem, not a finite-prime Sha computation.

Z(-Q) and the full residue at T remain p-dependent; different Z realizations redistribute residues without changing C_l. It is incorrect to freeze the entire old residue, discard T, or infer a first Cartier coefficient from the second. No original low-digit infinite nonvanishing or higher-depth estimate is proved here, and no new successful Sha prime follows. Both original goals remain open.

Sources: cited public local proofs; Bannai–Kobayashi, Algebraic theta functions and p-adic interpolation of Eisenstein–Kronecker numbers, Duke Math. J. 153 (2010), Theorem 1.17 (normalization as in the cited proofs); standard Lucas/Wilson, Cartier, and formal residues. No unreviewed global result used. Literature increment: Jaswal Dec 9 2026 public author abstract https://manvirjaswal.github.io/ states a fixed-p criterion, not an infinite-prime theorem; OpenAI math Dec 4 catalog entry 002 and all-prime converse require Selmer corank zero/one, which cannot hold for either rank-two curve. Searches including arXiv/Hexagon/Zenodo and author pages did not yield a new verified covering theorem; no exhaustive new full-text audit or new Lean input claimed. Full repository-wide duplication check and prescribed subagents not completed.
