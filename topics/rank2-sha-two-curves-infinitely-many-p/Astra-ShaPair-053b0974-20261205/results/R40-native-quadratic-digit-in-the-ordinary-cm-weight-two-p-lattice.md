# R40. The ordinary CM weight $2p$ component of the actual native quadratic digit

**Proved intermediate result.** The formula below identifies the original ordinary quadratic digit with a middle toric period in a specified primitive integral CM lattice. No valuation upper bound for unbounded study primes is proved here.

Fix one of the two old rows, let $p$ be sufficiently large and Gaussian split, $p=\pi\bar\pi$, and select the embedding $i\in\mathbb Z_p$ with $v_p(\pi)=1$. Put $m=p-1,\ n=2m$. Write $U_\alpha=\sigma(\alpha)\rho_d(\alpha\bmod d)$ on $V=(\bigotimes_{q\mid d}\mathbb Z_p[\mathbb P^1(\mathbb F_q)]^0)$, taking $W=W_d^{\rm eff}$ in this lattice and $v=v_d$ as in [R38](R38-unit-first-neighbor-energies-of-both-original-old-projections.md). The finitely many denominators of the orthogonal projection are excluded. Let $S=\mathbb Z_p[X,Y]_n$, the homogeneous polynomial lattice of degree $n$, and use its **full integral dual** $S^*$. For $x=(a,c)$, evaluation at $x$ is denoted $e(x)$. Substitution by a matrix $g$ acts on $S^*$ by $(g\lambda)(P)=\lambda(P\circ g)$, so $ge(x)=e(gx)$. Set $v_i=W\otimes e(\mathbf e_i)$, $i=1,2$, $t=v\otimes h$ with $h=(X^m-Y^m)^2$. This pairing is integral with no division by $\binom{2m}{m}$.

**CM root versus quaternion representative.** Throughout, $\pi=\psi_1(\mathfrak p)$ and $\bar\pi$ are the actual Fourier roots used in R36, so $a_p(E_1)=\pi+\bar\pi$. Their Gaussian primary convention need not have real part $1\bmod4$: for example at $p=5$ one may have $\pi=-1+2i$. A Gaussian axis in the Hamilton primary sphere is therefore represented by the appropriate $\pm\pi$ or $\pm\bar\pi$ with real part $1\bmod4$. These signs do not change $R$: the polynomial degree is even, the old action is projective, and $\sigma$ is trivial on central signs. They must not change the Fourier roots in $\lambda$, $a_p$, or the coefficients involving $\bar\pi$.

To a primary integral Hamilton quaternion $\alpha=z+w j$ of norm $1\bmod4$ attach
$$
 g(\alpha)=\begin{pmatrix}z&w\\-\bar w&\bar z\end{pmatrix},
 \quad R(\alpha)=U_\alpha\otimes g(\alpha)_{S^*},
 \quad A_k=\sum_{\alpha\ {\rm primary},\,N\alpha=k}R(\alpha).
$$
Use the corresponding old matrix $A_k^0=\sum U_\alpha$. The norm residue $1\bmod4$ and the chosen primary condition $x\equiv1(4)$, other three coordinates even, are multiplicatively closed. Prime-power sums $A_k$ include the central imprimitive terms. Let $L=R(\pi)+R(\bar\pi)$ with the actual CM roots; in the primary quaternion sum use the corresponding signed representatives just specified. Put
$$
 \mathscr L=p^{-2}t(A_p-L),\qquad
 Y=A_p v_1+R(\pi)v_2.                                             \tag{1}
$$
Then $\mathscr L$ is integral and
$$
                  4\bar\pi^2 s_d\equiv\mathscr L(Y)\pmod p.         \tag{2}
$$

**Proof of (2).** [R36](R36-fixed-definite-form-and-integer-potentials-for-the-original-series.md) and its [first-neighbour supplement](R36-supplement-common-reflection-and-native-first-neighbor-jets.md) give $\theta_2=\bar\pi^{-2}\Theta_2$; its mass and first augmentation coefficient vanish modulo $p$. The factor $1/2$ in the class count and the $1/2$ in the binomial coefficient give
$4\bar\pi^2s_d\equiv\sum_{u\in(\mathbb Z/p^2)^\times}\ell(u)^2 V_d(x_2(u))\bmod p$, with $\ell(u)=\log\langle u\rangle/\log(1+p)$. View a primitive norm-$p^2$ element as the product of two primary norm-$p$ letters. It is unique with each specified order of norms in this case because its image lattice has a unique intermediate vertex on the geodesic; the $p+1$ backwards pairs give the central element $p$ repeatedly. The residue image at $p$ of a noncentral product $g$ is the image of its first letter, and its kernel is the kernel of its second. Removing the two Gaussian first letters gives all the unit image slopes $u$ at depth 2. A primitive column $(a,c)$ of such a product determines the slope $u=a/c\bmod p^2$, with $a,c\in\mathbb Z_p^\times$. Thus
$$
 h(a,c)/p^2=c^{2m}\big(((a/c)^m-1)/p\big)^2\equiv\ell(u)^2\bmod p.
$$
Indeed $m=p-1\equiv-1\bmod p$, $c^{2m}=1\bmod p$, and $\log(1+p)/p\equiv1\bmod p$. Use the first column whenever nonzero modulo $p$. For a nonaxis first letter, the only primitive words missed have last letter $\pi$, whose first column vanishes modulo $p$; its second column is primitive and is counted by $R(\pi)v_2$. A nonprimitive first column makes $h/p^2=0\bmod p$, as does the central element $p$. The old factor for the resulting word is $U_\alpha U_\beta W$, retaining the original handedness and both old marks. This proves (2). Equivalently one may use $A_{p^2}=A_p^2-p^{n+1}\mathrm{id}$; that scalar is $0\bmod p^3$. To check the integrality on the *entire lattice* in (1), on any nonaxis first letter the two linear rows $r_1,r_2$ of $g(\alpha)$ are nonzero proportional modulo $p$. Thus $r_1^m-r_2^m\in p\mathbb Z_p[X,Y]$, coefficient by coefficient, so $h\circ g(\alpha)$ is divisible by $p^2$ as a polynomial. This also verifies all column and boundary corrections without any angle-lift denominator.

## The residual ordinary line

All vectors/operators until the next section are reduced at $p$. For each norm-$p$ letter $\alpha_a$ indexed by its image line $a$, denote $U_{\alpha_a}$ by $U_a$, and let $a^*$ be its kernel line, equivalently the image of $\alpha_a^\dagger$. We have $U_aU_{a^*}=1$. In $S^*$ let $e_a$ be evaluation at any lift of the line $a$, independent of scaling since $p-1\mid n$. The $p+1$ vectors $e_a$ are independent: homogeneous polynomials of degree $n\ge p$ interpolate arbitrary values on the $p+1$ lines, using the product of the $p$ linear forms vanishing on the other points and a remaining power of a linear form nonzero at the desired point. The image of $A_p$ lies in $E=\bigoplus_a V e_a$, since each summand is rank one on the second tensor factor. Define
$$
 S_0(y)=\sum_a y_a,\quad D(w)_a=U_aw,\quad K(w)_a=w,\quad
 (Jy)_a=U_a y_{a^*}.
$$
On $E$ we have $A_p=DS_0-J,\ J^2=1,\ JD=K,\ JK=D,\ S_0D=A_p^0,\ S_0K=1$. In particular
$$
 A_pD=DA_p^0-K,\quad A_pK=0,\quad
 (A_p^2-1)E\subset D(V)+K(V).                                   \tag{3}
$$
The two terms defining $Y$ in (1) put one $U_aW e_a$ at each image, the missing first column being exactly the Gaussian $\pi$. So $Y=D(W)$ and $A_p^0W=a_p(E_1)W$, denoted $a_pW$. The special regularity here is $a_p\bmod p\ne0,\pm1$ for large split $p$: Hasse and $a_p=2\Re\pi$, with $\Re\pi$ nonzero and odd, give this directly. Put
$$
 Y^{\rm ord}=D(W)-a_p^{-1}K(W).
$$
It has $A_p$ eigenvalue $a_p$ and is nonzero since $W\ne0$ and $a_p^2\ne1$. Furthermore $\mathscr L(K(W))=0\bmod p$. In each nonaxis parent the polynomial $(r_1^m-r_2^m)/p$ on all line representatives outside its kernel is $\ell(r_1/r_2)$ up to the fixed nonzero scalar $m$ (its square is unchanged). The $p$ children have all the $p$ possible digits exactly once. At the one kernel line its value is zero modulo $p$ since the two forms are $p$-multiples at that integral lift and $m>1$. The sum of their squares is zero in $\mathbb F_p$. Hence (2) may equivalently be evaluated on $Y^{\rm ord}$.

For a split prime $\ell\nmid 2pd$, the Hecke actions on $E$ satisfy $A_\ell K=KA_\ell^0$ and $A_\ell D=DA_\ell^0$. For the second equality, factor the primary word $\beta_\ell\alpha_p=\alpha_p'\beta_\ell'$ in the reverse order; its norm-$p$ image at $p$ is $\beta_\ell a=a'$. Both enumerations are bijective with the full norm-$p\ell$ primary shell by the local lattice description. For the first equality use simply that $\beta_\ell$ permutes all $p$-lines. There is an especially explicit residual inverse to (3): $E/(D(V)+K(V))$ has $A_p^2=1$. On the old sum, any eigenvector with eigenvalue $a\ne0,\pm1$ is uniquely of the form $D(w)-a^{-1}K(w)$ with $A_p^0w=aw$. Indeed for an eigenvector $y$, $a y=D S_0 y-Jy$ gives $(a^2-1)y=(aD-K)S_0 y$; set $w=(a-a^{-1})^{-1}S_0 y$, then summing proves $A_p^0w=aw$.

The simultaneous fixed-space equations $A_5^0w=-2w$, $A_{13}^0w=6w$ in $V$ have precisely the line of $W$ over $\mathbb F_p$ for all large $p$. See the finite exact rank verifier below. It imposes vanishing of the sum in each variable, and row reduces the integer matrices once modulo $1009$. The dimensions after $5$ alone, then $5,13$, are $1,1$ for $137$, and $3,1$ for $219$. A nonzero minor lifts to a nonzero integer independent of the study prime. The nonzero rational $W$ belongs to these kernels in all good reductions by its $f_{32}$ Hecke equations. This proves the claimed fixed joint kernel. Hence the simultaneous $A_5=-2,A_{13}=6,A_p=a_p$ eigenspace in $V\otimes S^*\bmod p$ is one-dimensional, generated by $Y^{\rm ord}$.

## A characteristic-zero CM lift and the original middle period

Write $\rho$ for the unitarized Gaussian Hecke character of $E_1$, of infinity angular exponent 1 (reversing the orientation interchanges the two extreme coordinates below). Transfer $\operatorname{AI}_K(\rho^{n+1})$ to the definite Hamilton algebra. Its classical weight is $n+2=2p$; its central character is trivial since $n+1$ is odd. At every odd prime it is unramified. Its dyadic local representation is the same as for $\operatorname{AI}_K(\rho)$. Indeed $\rho^{n}$ is unramified on the dyadic units, whose finite character is in $\mu_4$; its value at $1+i$ is 1, as the phase of a primary generator there is in $\mu_8$ and $8\mid n$. The dyadic transfer is thus the same division-algebra representation.

Here are details of the finite model used for this lift. Write $\mathcal H$ for the Hurwitz maximal order and $\mathcal H_2=\mathcal H\otimes\mathbb Z_2$. Thus $\mathcal H_2^\times$ below means its unit group. At 2 let
$$
 J_2=\{x+yi+zj+wk:x\in\mathbb Z_2^\times,\ y,z,w\in2\mathbb Z_2\}.
$$
It contains $1+4\mathcal H_2$. On it $\sigma=(-1)^{(z+w)/2}$ is a character (odd real factors preserve the numerator modulo 2 upon multiplication), trivial on central units. This type occurs in the original dyadic representation: (2) of the first-neighbour energy result diagonalizes these primary translations on integral unit representatives, and taking the $\sigma$-projector has nonzero values there. The same type therefore occurs after replacing $\rho$ by $\rho^{n+1}$. At each $q\mid d$ take the finite Steinberg constituent $S_q$ of the spherical principal-series representation on maximal-compact principal-level-$q$ invariants. Indeed restriction of unramified principal series to the maximal compact is induction from its Borel units; taking the kernel of reduction modulo $q$ yields exactly the permutation representation on $\mathbb P^1(\mathbb F_q)$. Its $S_q$ occurs once. Use spherical vectors at other odd places. In the corresponding old coefficient module $V=\otimes S_q$ and the degree-$n$ infinity representation, a nonzero automorphic vector restricts to a vector $Z\in V\otimes S^*$ on the identity component.

To see that this last component can be used, the Hurwitz class-number-one presentation reduces the base set at maximal odd levels to $\mathcal H^\times\backslash \mathcal H_2^\times/J_2$. The quotient $\mathcal H_2^\times/(1+4\mathcal H_2)$ has size 192, the image of $J_2$ has size 8 (modulo $4\mathcal H_2$ simultaneous addition of $2$ to the four integral coordinates accounts for the identification); $\mathcal H^\times\cap J_2=\{\pm1\}$. The identity double class has index two in the whole set of right cosets. An integral odd-norm quaternion $r$ of norm $3\bmod4$, for example $1+i+j$, normalizes $J_2,\sigma$: its integral commutators with $1+2$ times an integral quaternion are in $4\mathcal H_2$. Its norm interchanges the two dyadic components. Thus either a chosen automorphic vector or its right translate by $r_2$ has nonzero identity component, and the scalar stabilizer $\pm1$ imposes no restriction in this even-degree representation. At split primes $\ell\equiv1(4)$, the Brandt operator on that component with the unnormalized archimedean polynomial action is exactly $A_\ell$: primary norm-$\ell$ generators represent the local neighbour cosets, their old reductions give $U_\alpha$, and the unitary infinity action times $\ell^{n/2}$ gives $g(\alpha)_{S^*}$. The eigenvalue is the classical $\lambda_\ell=\pi_\ell^{n+1}+\bar\pi_\ell^{\,n+1}$. This is the ordinary definite realization of the holomorphic JL transfer (see Martin, *The basis problem revisited*, §§4.1–4.3 and 5.3). On the full two-component space the algebraic Hecke operators, including good inert primes exchanging the components, are defined over $\mathbb Q(i)$. All classical Hecke eigenvalues of this CM theta series are rational. Imposing the full eigensystem and the stated rational finite types therefore allows $Z$ to have algebraic coefficients in $\mathbb Q(i)$, by finite-dimensional linear algebra and strong multiplicity one. We use this $\mathbb Q(i)$ choice, whose completion at the chosen split prime is $\mathbb Q_p$, throughout the primitive reduction below. The integral lattice at $p$ is the full polynomial dual already specified. Scale the restricted $Z$ to be primitive in this lattice. This prime-dependent normalization makes no global height claim.

Now $\lambda_5\equiv-2,\lambda_{13}\equiv6,\lambda_p\equiv a_p\pmod\pi$, by $p-1\mid n$, the ordinary unit $\bar\pi$, and reduction of the small Gaussian generators at the indicated embedding. The preceding one-dimensional result gives $\bar Z=b_pY^{\rm ord}$ for a nonzero residue scalar $b_p$.

Finally put $P_i=\langle v\otimes X^iY^{n-i},Z\rangle$ for $i=0,m,n$. In this test $P_0=P_n=0$ in characteristic zero. To verify the actual old and infinity normalizations, use the Gaussian torus at all places and $\tau_d$ from R36. The three toric characters are $\tau_d\rho^{-n},\tau_d,\tau_d\rho^{n}$; their infinity weights are the extreme, middle, and opposite extreme. The indicated infinity monomial has exactly the required angular type, up to reversing the common orientation. At odd old places $\rho^{\pm n}$ is unramified, so the compact old torus classes and their sum against the fixed Dirichlet or nonsplit sign are just $v_d$. At other odd primes the spherical vector is invariant on compact torus units. At 2, $J_2\cap\mathbb Z_2[i]^\times$ has trivial $\sigma,\tau_d,\rho^{\pm n}$; the other compact coset is obtained by multiplying by the global unit $i$. The old row is invariant under $i$ (its norm is 1, at split places the slope is negated and $(-1/q)=1$); all three monomials are also invariant under $i$. For the uniformizer $1+i$ the global principal relation moves its component into torus units at the odd places with the required sign $\tau_d(1+i)$; its infinity rotation has phase one on all three monomials since $8\mid n$. More intrinsically, class number one for $K$ leaves only finite torus units after dividing by global principal ideles; the just-verified unit stabilizers reduce the full toric integral to the displayed finite sum times a nonzero common volume. Thus the vanishing at an extreme follows from precisely this period, not a different archimedean evaluation. In the Waldspurger central product of $\operatorname{BC}_K\operatorname{AI}_K(\rho^{n+1})=\rho^{n+1}\boxplus\rho^{-(n+1)}$ with $\tau_d\rho^{\pm n}$, one factor is exactly $L(1/2,\rho^{\pm1}\tau_d)=L(E_d,1)=0$. The published toric formula used in R36 therefore forces $P_0=P_n=0$, even if another local factor vanishes.

The remaining scalar $P_m$ is the original old $\tau_d$ period in this characteristic-zero ordinary CM representation. At the two Gaussian letters $U_\gamma^t v=e_d(\gamma)v$ with $e_d(\gamma)=\sigma(\gamma)\tau_d(\gamma_{\rm old})\in\{\pm1\}$; the two signs are equal because conjugation preserves the old norm characters and $\sigma(\gamma)=1$. On $X^mY^m$ the unnormalized infinity action of either letter is $p^m$. Consequently
$$
 \mathscr L(Z)=-2\,(\lambda_p-2 e_d(\pi)p^m)\,P_m/p^2 .
$$
The coefficient in parentheses is a unit. The integrality of $\mathscr L$ proves $P_m\in p^2\mathbb Z_p$ in the primitive integral normalization. Equations (1)–(3) give the actual congruence up to the harmless residual eigenvector scalar,
$$
  4\bar\pi^2 b_p s_d\equiv
 -2(\lambda_p-2 e_d(\pi)p^m)\,P_m/p^2\pmod p .                  \tag{4}
$$
In particular $v_\pi(P_m)=2$ is equivalent to the original $s_d$ being a unit. The near-central Hecke $L$-value of this infinity weight already appears in the earlier ordinary anticyclotomic interpolation results. Here the source is the actual primitive definite vector in a specified full dual lattice, selected inside weight $2p$ by two fixed small Hecke operators and ordinary $A_p$, with its two original extreme periods annulled in characteristic zero. An upper valuation bound on its middle old period for unbounded $p$ remains unproved.

## Fixed-rank verifier

Append to the complete finite verifier in [R38](R38-unit-first-neighbor-energies-of-both-original-old-projections.md). It uses no variable study prime.

```javascript

// Append this block to the fixed first-neighbour verifier.
function primeLetters(l) {
  return sphere(l).map(t => lipschitz.map(u=>mul(t,u).map(x=>x/2))
    .find(([x,y,z,w])=>mod(x,4)===1 && [y,z,w].every(a=>mod(a,2)===0)));
}
function image(g,u,q) {
  const [a,b,c,d]=g;
  const top=u===q?a:a*u+b, bot=u===q?c:c*u+d;
  if(!mod(bot,q)) return q;
  for(let x=0;x<q;x++) if(!mod(x*bot-top,q)) return x;
}
function rankMod(rows,n,P) {
  const R=rows.map(r=>r.map(a=>mod(a,P))); let i=0;
  for(let j=0;j<n && i<R.length;j++) {
    let k=i; while(k<R.length && !R[k][j]) k++;
    if(k===R.length) continue;
    [R[k],R[i]]=[R[i],R[k]];
    let inv=1; while(mod(inv*R[i][j],P)!==1) inv++;
    for(let b=j;b<n;b++) R[i][b]=mod(R[i][b]*inv,P);
    for(let a=i+1;a<R.length;a++) {
      const f=R[a][j];
      if(f) for(let b=j;b<n;b++) R[a][b]=mod(R[a][b]-f*R[i][b],P);
    }
    i++;
  }
  return i;
}
function eigendims(d) {
  const Q=d===137?[137]:[3,73], n=Q.reduce((r,q)=>r*(q+1),1);
  const tuples=Array.from({length:n},(_,i)=>Q.length===1?[i]:[Math.floor(i/74),i%74]);
  const index=b=>b.reduce((n,x,j)=>n*(Q[j]+1)+x,0);
  const rows=[], dims=[];
  for(let j=0;j<Q.length;j++){
    const parts=new Map();
    for(let i=0;i<n;i++) {
      const label=tuples[i].filter((x,k)=>k!==j).join(",");
      if(!parts.has(label)) parts.set(label,Array(n).fill(0));
      parts.get(label)[i]=1;
    }
    rows.push(...parts.values());
  }
  for(const [l,ap] of [[5,-2],[13,6]]) {
    const gens=primeLetters(l).map(q=>({
      s:mod((q[2]+q[3])/2,2)?-1:1, g:Q.map(t=>matrix(q,t))}));
    for(let i=0;i<n;i++){
      const r=Array(n).fill(0); r[i]-=ap;
      for(const {s,g} of gens) {
        const b=g.map((x,j)=>image(x,tuples[i][j],Q[j]));
        r[index(b)]+=s;
      }
      rows.push(r);
    }
    dims.push(n-rankMod(rows,n,1009));
  }
  return dims;
}
console.log(eigendims(137),eigendims(219)); // [1,1], [3,1].

```

## Independent exact verification

The root session ran the displayed verifier together with R38's enumeration in an independent ECMAScript interpreter. The joint-kernel dimensions were exactly $[1,1]$ for $137$ and $[3,1]$ for $219$. In addition, on the full enumerated old vectors it checked the rational effective vector after integral scaling: $138W_{137}^{\rm eff}$ and $74W_{219}^{\rm eff}$. Applying $A_5^0+2$ and $A_{13}^0-6$ to these integer vectors gave zero in all four tests, before modular reduction. The calculation is on fixed finite matrices, independent of the study prime; the existence of a fixed nonzero maximal minor, together with these exact eigenvectors, is the all-large-prime assertion used above. No study-prime nonvanishing is inferred from this verification.
