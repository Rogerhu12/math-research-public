# R2118 — The full powers of two and three in the original pole orders


**Proved.** Let a non-CM elliptic curve over $\mathbf Q$ have a quadratic twist $E_0$ semistable at every prime at least five. Let $J=j(E_0)$ and assume there is an actual exceptional prime $p>37$. By the [semistable-away-from-six comparison](./R2118-one-CM-curve-at-every-pole-depth-outside-two-and-three.md), there are poles and there is a single rational CM curve $C$, with good reduction outside $\{2,3\}$, realizing $E_0[M_0]$, where $M_0$ is the product of the full exceptional prime powers in the common pole orders. Let $b_\ell=\min_{v_q(J)<0}v_\ell(-v_q(J))$ for $\ell=2,3$. Then
$$
             E_0[N]\simeq C[N],\qquad N=M_0\,2^{b_2}3^{b_3}.
$$
Only one of $b_2,b_3$ can be positive. If $b_2>0$, the CM field is $M=\mathbf Q(\sqrt{-3})$ and $b_2\le3$. If $b_3>0$, it is $I=\mathbf Q(i)$ and $b_3\le2$. Consequently every non-CM curve in this family whose reduced $j$ denominator is a sixteenth or a twenty-seventh power has full residual image at every prime greater than 37. A sixth-power denominator was already settled in the cited note.

The comparisons are as linear representations of the absolute Galois group. Simultaneous quadratic twisting restores the original input $E$ if desired. At every actual pole $q$ inert in the common CM field, $N\mid q+1$. At every split pole, with the actual Tate sign $\epsilon_q$ of $E_0$ and either CM Frobenius generator $\pi_q$, one has $\pi_q\equiv\epsilon_q\bmod N\mathcal O_K$, hence $q\equiv1\bmod N$ and $q\ge(N-1)^2$.

## 1. The first difference and genuine trace measurements

The preceding comparison gives the assertion at each positive initial depth one with this same $C$. Its proof identifies the common residual representation at two as the full $S_3$ with sign field $M$ and at three as a Gaussian CM representation. We may use the Mordell representative $y^2=x^3+d$ in the former case and a Gaussian $y^2=x^3+u x$ in the latter: the rational isogenies between eligible representatives in the respective field have degrees powers of three and two respectively, hence preserve the comparison at the auxiliary prime and at $M_0$. All rational quadratic twists of these representatives are still included in their respective families.

Fix $\ell=2$ or $3$ with $b_\ell>0$. Choose bases identifying $E_0$ and $C$ modulo $\ell^n$, $1\le n<b_\ell$, and lift those bases. Write $\rho,\tau$ for the consecutive representations modulo $\ell^{n+1}$ and $A$ for the common residual representation. Define
$$
            \rho(g)\tau(g)^{-1}=1+\ell^n z(g).
$$
Multiplication proves $z(gh)=z(g)+A(g)z(h)A(g)^{-1}$, and equality of determinants gives $\operatorname{tr}z(g)=0$. Both representations are unramified outside $\{2,3\}$: at a pole away from this set the multiplicative Tate inertia coefficient is divisible by $\ell^{b_\ell}$, and at other primes away from $\ell$ this follows from good reduction. If $z$ is a coboundary in $\operatorname{Mat}_2(\mathbf F_\ell)$, conjugating a basis by $1+\ell^n B$ identifies the next depth. In particular conjugation does not require $B$ to have trace zero.

At every prime used below, $5\le q\le37$. These are good primes, since a pole satisfies $q\equiv\pm1\bmod p$ with $p>37$, and the comparison at $p$ implies exact integer equality $a_q(E_0)=a_q(C)$ by $4\sqrt{37}<37$. Thus the actual unramified Frobenius satisfies
$$
                    \operatorname{tr}(z(g)A(g))=0.                 \tag{1}
$$
Every coboundary pairs to zero in (1) by cyclicity of trace.

## 2. Two-adic comparison

Use $\mathbf F_4$ for the residual space, scalar multiplications $m_a$, and $\sigma:x\mapsto x^2$. Every endomorphism has the unique form $m_a+m_b\sigma$. The second summand always has trace zero (use a basis $1,\omega$ with $\omega^2+\omega+1=0$), and $\operatorname{tr}m_a=\operatorname{Tr}_{4/2}(a)$. Hence $\mathfrak{sl}_2(\mathbf F_2)=\mathbf F_2\mathrm{Id}\oplus V$ for $V=\mathbf F_4\sigma$. The Cartan rotations act on $V$ by the nontrivial order-three multipliers and conjugation acts by $\sigma$. In particular $V$ is irreducible and $H^1(S_3,V)=0$: restriction-inflation at the normal subgroup $C_3$ applies since $V^{C_3}=0$ and $3$ is invertible. The image of $g\mapsto(z_V(g),A(g))$ in $V\rtimes S_3$ is either a complement (a coboundary) or the whole affine group $S_4$, since its translation kernel is an invariant subspace. In the latter case the four-point action has sign equal to the original sign $M$; translations are even and the linear $S_3$ acts on the three nonzero points.

There are just eight quartic point fields unramified outside $\{2,3\}$ with discriminant of square class $-3$, even including smaller groups. In the [Jones–Roberts cumulative quartic vector](https://hobbes.la.asu.edu/Number_Fields/quartic-cum/quart2-3c.gp) these are rows 6 through 13, with one-based indexing. Rows 6–11 have irreducible reduction at 5 and rows 12–13 have irreducible reduction at 11. Both primes are inert in $M$ and the chosen prime does not divide the polynomial discriminant in any row. The complete source counts are $22,1,28,4,7$ for $S_4,A_4,D_4,C_4,V_4$; see Jones and Roberts, *Sextic number fields with discriminant $(-1)^j2^a3^b$*, CRM Proc. Lecture Notes 19 (1999), 141–172, §1.2. Each putative affine image therefore supplies a true Frobenius of order four with $A(g)=m_u\sigma$, $u\in\mathbf F_4^\times$. Write $z_V=m_b\sigma$. The square of this affine element is the translation with coefficient $b+(u/\bar u)\bar b$. This coefficient is nonzero exactly when $\operatorname{Tr}_{4/2}(b\bar u)\ne0$ (multiply by $\bar u$). But this field trace equals $\operatorname{tr}(z_V A)$. The scalar summand contributes zero since $\operatorname{tr}A=0$. This contradicts (1). We may therefore wipe out $z_V$ by conjugation.

The remaining scalar character $z=\chi\mathrm{Id}$ is additive quadratic, unramified outside $\{2,3\}$. On residual three-cycles (1) forces $\chi(g)=0$ because $\operatorname{tr}A=1$. The cubic point field of $y^2=x^3+d$ is one of $\mathbf Q(\sqrt[3]{t})$ for $t=2,3,6,12$: the nonzero $2,3$-supported classes modulo cubes give the four projective lines, and sign is a cube. For $t=2,3,6,12$ respectively we may take pairs of residual three-cycle primes $(7,13),(7,13),(31,13),(7,37)$. Each is $1\bmod3$ and $t$ is a noncube modulo it, checked by $t^{(q-1)/3}\not\equiv1\bmod q$. In each pair the first prime has signs $(-,+,-)$ on the square classes $-1,2,3$ and the second has $(+,-,+)$. Quadratic characters supported at $2,3$ are indexed by the eight products of these square classes. The surviving characters are trivial and the character of $M$. For the latter choose $\omega\in\mathbf F_4$ with $\omega+\bar\omega=1$. The coboundary of $m_\omega$ vanishes on rotations and equals $\mathrm{Id}$ on the other coset, exactly this scalar character. This proves the inductive step for every $n<b_2$.

## 3. Three-adic comparison

Identify the residual space with $\mathbf F_9=\mathbf F_3(i)$, $i^2=-1$ and $\sigma:x\mapsto\bar x$. The actual projective image of the Gaussian CM curve is the entire dihedral group of order eight: at 5 each generator of norm 5 has coordinates $\pm1,\pm2$ in either order, both nonzero modulo three. Its projective class in $\mathbf F_9^\times/\mathbf F_3^\times$ has order four, since $(a+bi)^2$ is non-real when $ab\ne0$. Complex conjugation is in the other coset and acts by inversion. A quadratic twist leaves this projective argument unchanged. Write
$$
             \mathfrak{sl}_2(\mathbf F_3)=L\oplus V,\qquad
             L=\mathbf F_3 m_i,\quad V=\mathbf F_9\sigma.
$$
Indeed all semilinear multiplications $m_b\sigma$ have trace zero and the ordinary multipliers have the field trace. The action on $L$ is the sign of $I$, and on $V$ the rotations act by $u/\bar u$ (a generator acts with order four), and conjugation reflects. The two-dimensional $V$ is irreducible, since an order-four rotation has irreducible minimal polynomial $T^2+1$ over $\mathbf F_3$. Both $H^1(D_8,L)$ and $H^1(D_8,V)$ vanish by averaging. For each summand a non-coboundary consequently gives the whole semidirect product with the effective group on this summand: an invariant nonzero translation kernel fills the module; a complement would have trivial cohomology.

For $L$ the effective quotient has order two, giving an $S_3$ extension with quadratic sign $I$ unramified outside $\{2,3\}$. In the complete nine-row cubic list in §4 of the preceding note, the only polynomial of discriminant class $-1$ is $x^3-3x-4$; it has discriminant $-324$ and is irreducible modulo 5. Thus 5 gives a nonzero value in $L$ while $A=m_{a+bi}$, $ab\ne0$. The contribution from $V$ to (1) is zero, whereas $\operatorname{tr}(m_{ti} A)=-2tb$ for $t\ne0$. This contradicts (1).

For $V$ the putative image is $W=\mathbf F_3^2\rtimes D_8$. It acts faithfully and transitively on six points as follows. Choose axes in $\mathbf F_9$ given by $1,i$; a different reflection representative is allowed because full $D_8$ occurs. In these coordinates the rotations and reflections are all signed permutation matrices. Let them act on the two coordinate triples, and let the two translation coordinates act independently on the corresponding triples. This realizes $(S_3\times S_3)\rtimes S_2$, of order 72. A translation is even, changing one coordinate sign is odd, and interchanging the triples is odd. The sign is thus the determinant of the signed permutation matrix on $V$, trivial on rotations and negative on reflections, exactly $\chi_I$.

The six-point field is one of the new sextics in Jones–Roberts in the preceding citation, §§1, 3.4 and Table 6: their $S_3\wr S_2$ group is precisely this degree-six action. Their published proof gives 282 old sextics, 62 new nonsolvable ones, and by class field theory exactly 54 new solvable ones. For $S=\{2,3\}$ it therefore establishes completeness for the particular solvable group used here, including fields ramified at just one of these primes. The [published paper and abstract](https://digitalcommons.morris.umn.edu/mathematics/29/) and [116 new defining polynomials](https://hobbes.la.asu.edu/Number_Fields/sextic-cum/sextic2-3c_new.gp) use this same census. Filtering all 116 by discriminant square class $-1$ retains precisely rows 29 through 50 (one-based). At 7 the successive factor degrees, writing 123 for $1,2,3$, are
$$
123,123,6,123,6,6,6,6,222,6,123,123,11112,123,123,6,123,6,114,114,6,123.
$$
All but rows $37,41,47,48$ have order six here. At 11 those four have types $123,6,6,123$. Both 7 and 11 are prime to the displayed polynomial discriminant in all 22 rows, so these are field Frobenius orders. The factor degrees need only have least common multiple six.

For reproduction in PARI/GP, assign the two authors' literal polynomial vectors to $Q$ and $S$. The following expression returns all rows used above, enforces separability at the chosen primes, and works with the authors' one-based order.

~~~gp
degs(f,q)={my(F=factormod(f,q));if(vecmax(F[,2])!=1,error("index or ramification"));vecsort(vector(matsize(F)[1],j,poldegree(F[j,1])))};
rows(T,d,q,r)={my(v=List());for(j=1,#T,if(core(poldisc(T[j]))==d,listput(v,[j,degs(T[j],q),degs(T[j],r)])));Vec(v)};
if(#Q!=62 || #S!=116,error("wrong census"));
print(rows(Q,-3,5,11)); print(rows(S,-1,7,11));
~~~

At either inert prime the residual $A=m_u\sigma$ is a reflection projectively, and $z_V=m_b\sigma$. Its pairing in (1) is $\operatorname{Tr}_{9/3}(b\bar u)$, whereas $L$ contributes zero. In the affine group the square of this lifted reflection is translation by $b+(u/\bar u)\bar b$. Multiplication by $\bar u$ identifies this with $\operatorname{Tr}_{9/3}(b\bar u)$. An element above this reflection has order six precisely when its squared translation is nonzero. The actual field Frobenius of order six contradicts (1). This excludes the last summand, and finishes the induction through $b_3$.

## 4. Modular curves and local consequences

The induction and the Chinese remainder theorem prove the simultaneous linear comparison. For $b_2\ge4$ the mod-16 image is contained in a nonsplit Cartan normalizer, since 2 is inert in $M$. Rouse and Zureick-Brown, *Elliptic curves over $\mathbf Q$ and 2-adic images of Galois*, Res. Number Theory 1 (2015), Remark 1.5 and §8.3, find exactly two non-CM noncuspidal $j$ on $X_{\rm ns}^+(16)$:
$$
           -3\cdot18249920^3/17^{16},\qquad
           -7\cdot1723187806080^3/79^{16}.
$$
Both pole orders are exactly 16, inconsistent with the original $p>37$ dividing each pole order. [Paper, DOI 10.1007/s40993-015-0013-7](https://doi.org/10.1007/s40993-015-0013-7). For $b_3\ge3$ the mod-27 image is in a nonsplit Cartan normalizer because 3 is inert in $I$. Balakrishnan, Betts, Hast, Jha and Müller, *Rational points on the non-split Cartan modular curve of level 27 and quadratic Chabauty over number fields*, Theorem 1.3, determine all eight rational points of $X_{\rm ns}^+(27)$ and all are CM. [arXiv:2501.07833](https://arxiv.org/abs/2501.07833).

At an actual pole $q$, the Tate quotient on every $E_0[\ell^n]$ in $N$ is free of rank one with Frobenius eigenvalue $\epsilon_q$. At an inert pole the CM trace zero gives $N\mid q+1$. At a split pole the CM action over the unramified quadratic coefficient ring $\mathcal O_K/\ell^n$ is multiplication by $\pi_q$. Each prime $\ell\mid N$ is inert in $K$: this holds for the exceptional primes by the common comparison, for two in $M$ and for three in $I$. A surjective $\mathbf Z/\ell^n$-linear functional on this ring kills the image of multiplication by $\pi_q-\epsilon_q$. If its valuation were $k<n$, that image would contain $\ell^k$ times the entire module, whose image under the functional is nonzero. Therefore $\pi_q\equiv\epsilon_q\bmod\ell^n$, and the same congruence holds for its conjugate. The CRT sign is the same actual Tate sign at every factor. The integer $q=\operatorname{Norm}(\pi_q)$ is congruent to one modulo $N$. Writing $\pi_q=\epsilon_q+N\alpha$ with $\alpha\ne0$ in an imaginary quadratic ring gives $|\pi_q|\ge N|\alpha|-1\ge N-1$, proving the stated size bound. In particular these comparisons do not require a bound on the size, support or number of the original poles.

## 5. Complete sextic certificate and primary-source audit

The full source is [the note at immutable commit 4533b33ddded2f15022ab6597c5bed36a475f370](https://github.com/Rogerhu12/math-research-public/blob/4533b33ddded2f15022ab6597c5bed36a475f370/topics/serre-uniformity/notes/2026-12-08-the-full-two-and-three-power-comparisons-at-the-original-poles.md), blob `5cd26479d484b8419ac73dcd54903b6c8a1790e0`. The main session read its full proof and independently verified the complete 116-polynomial sextic filter and both Frobenius factorizations using exact integer and finite-field arithmetic. The program below contains the complete authors' polynomial vector as coefficients in increasing degree, not just the retained rows. Its determinant calculation uses fraction-free Bareiss elimination and checks every division. Its square-class test for $-1$ is an exact integer square test. Its finite-field calculation first checks squarefreeness and then obtains all irreducible factor counts from $\gcd(f,X^{q^d}-X)$. This separately checks that a factorization measures a true unramified Frobenius of the point field.

Completeness is supplied by Jones–Roberts's [authors' published-paper manuscript](https://hobbes.la.asu.edu/papers/for-proc5.pdf), introduction, §1.2, §3.4 and Proposition 3.1. The latter proves the full list of 54 new solvable sextics by the anti-invariant 3-adic unit quotient over the 32 cyclic or dihedral quartic resolvents. Only this proved solvable case is necessary for the group $\mathbf F_3^2\rtimes D_8$ here; no conjectural field-table completeness or unproved class-number assumption is used. The main session read the actual class-field argument and the unit-cokernel criterion, rather than inferring completeness from the length of the raw list. Together with the 62 new nonsolvable fields this gives the exact 116-entry file. The first 282 old sextics do not contain this degree-six permutation group.

~~~javascript
const S = [[6,4,-2,-4,-1,2,1],[24,24,18,8,0,0,1],[12,-12,9,4,-6,0,1],[-12,36,9,-12,-6,0,1],[16,24,-18,-8,-6,0,1],[24,0,27,8,6,0,1],[24,-72,54,8,-12,0,1],[96,-144,54,24,-18,0,1],[-12,-36,-27,0,0,0,1],[132,-216,81,24,-18,0,1],[12,12,15,4,6,0,1],[4,0,0,8,-9,0,1],[2,-4,2,0,-1,2,1],[33,14,-11,-4,1,2,1],[4,0,-6,8,-6,0,1],[12,-36,27,-4,6,0,1],[96,-144,54,16,-12,0,1],[12,36,81,-4,6,0,1],[-32,48,-18,16,-12,0,1],[12,-108,81,12,-18,0,1],[-180,-108,81,12,-18,0,1],[12,-36,27,12,-18,0,1],[2,0,21,-12,6,0,1],[3,72,9,-24,-9,0,1],[4,-12,9,0,0,0,1],[-4,-12,9,4,-6,0,1],[20,12,9,8,0,0,1],[8,-24,-18,8,0,0,1],[4,-12,9,-2,3,0,1],[52,30,9,-4,3,0,1],[12,-12,9,-4,6,0,1],[-4,12,-9,4,-6,0,1],[2,4,10,0,-1,2,1],[-2,-6,9,2,-6,0,1],[4,-24,9,8,-6,0,1],[68,-36,9,12,-6,0,1],[36,36,27,12,6,0,1],[12,-36,27,4,-6,0,1],[32,-48,-18,16,0,0,1],[160,-96,36,-16,12,0,1],[252,-324,81,36,-18,0,1],[36,108,-81,36,-18,0,1],[-36,-108,81,12,-18,0,1],[36,-108,27,12,-18,0,1],[28,60,63,4,-6,0,1],[4,-60,9,20,-6,0,1],[28,-24,0,8,-6,0,1],[28,-48,27,4,-6,0,1],[52,-12,-9,4,-6,0,1],[10,-12,27,4,12,0,1],[-4,-12,9,-4,6,0,1],[-4,-12,-9,4,6,0,1],[28,-36,9,-12,6,0,1],[-16,-48,-18,-8,0,0,1],[-1,-3,-3,2,3,3,1],[1,0,-9,12,-3,0,1],[-12,-12,-3,-4,6,0,1],[-6,0,9,8,0,0,1],[-34,12,21,-12,0,0,1],[2,0,-6,12,-3,0,1],[-40,36,-15,-12,6,0,1],[-4,36,57,12,6,0,1],[-2,0,0,-4,3,0,1],[-2,-12,-3,-4,0,0,1],[-32,48,-18,8,-6,0,1],[-44,-12,9,4,-6,0,1],[4,-12,9,-8,12,0,1],[-32,96,36,16,12,0,1],[-20,-12,9,4,-6,0,1],[40,24,-45,16,-6,0,1],[-3,-6,-3,2,0,0,1],[-2,-6,0,-4,3,0,1],[-6,0,6,4,-6,0,1],[-4,0,6,4,-6,0,1],[-6,12,-12,8,0,0,1],[3,3,3,14,9,3,1],[-2,-36,12,6,3,0,1],[-18,0,0,6,-9,0,1],[1,6,-9,10,-6,0,1],[-32,-24,18,8,-6,0,1],[12,0,0,8,-3,0,1],[-24,-36,9,4,-6,0,1],[-29,48,-27,8,3,0,1],[-26,-12,18,4,-6,0,1],[4,0,-6,12,-6,0,1],[-18,0,0,-12,-9,0,1],[-20,42,-30,8,6,-3,1],[16,-36,12,4,0,-3,1],[1,-9,21,-14,9,-3,1],[4,24,-18,16,-6,0,1],[-2,-96,-9,-16,12,0,1],[-8,36,-15,12,-6,0,1],[-9,0,-27,-24,-9,0,1],[-71,-24,27,8,3,0,1],[-20,12,-9,20,-6,0,1],[28,-36,3,12,-6,0,1],[-9,0,9,4,-3,0,1],[2,0,-15,-12,6,0,1],[69,-72,27,24,-9,0,1],[-23,51,-39,14,-3,-3,1],[-12,0,6,-16,-6,0,1],[-4,0,30,24,6,0,1],[6,-36,63,-36,0,0,1],[-12,0,-18,48,-18,0,1],[-1,-2,1,0,1,-2,1],[4,24,18,4,-6,0,1],[9,0,9,8,-3,0,1],[-8,6,6,-10,6,-3,1],[-12,72,18,16,6,0,1],[-6,-36,45,4,-12,0,1],[3,0,-3,8,3,0,1],[-18,0,27,12,0,0,1],[-18,0,54,12,0,0,1],[-6,0,0,12,-9,0,1],[-72,0,54,24,0,0,1],[-123,-72,27,24,-9,0,1]];
function censusCertificate(S){
 function det(M){let A=M.map(r=>r.map(BigInt)),sgn=1n,d=1n,n=A.length;for(let k=0;k<n-1;k++){if(A[k][k]===0n){let z=k+1;while(z<n&&A[z][k]===0n)z++;if(z===n)return 0n;[A[k],A[z]]=[A[z],A[k]];sgn=-sgn;}const p=A[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){const v=A[i][j]*p-A[i][k]*A[k][j];if(v%d!==0n)throw Error("nonexact Bareiss");A[i][j]=v/d;}for(let i=k+1;i<n;i++)A[i][k]=0n;d=p;}return sgn*A[n-1][n-1];}
 function discr(f){const n=f.length-1,g=f.slice(1).map((v,i)=>BigInt(v)*BigInt(i+1)),a=f.map(BigInt).reverse(),b=g.reverse(),m=n-1,A=Array.from({length:n+m},()=>Array(n+m).fill(0n));for(let i=0;i<m;i++)for(let j=0;j<=n;j++)A[i][i+j]=a[j];for(let i=0;i<n;i++)for(let j=0;j<=m;j++)A[m+i][i+j]=b[j];return (n*(n-1)/2%2?-1n:1n)*det(A)/BigInt(f[n]);}
 function sqrt(n){if(n<0n)throw Error("negative sqrt");if(n<2n)return n;let a=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let b=(a+n/a)/2n;if(b>=a)return a;a=b;}}
 function degrees(f,q){
  const mod=a=>((a%q)+q)%q,trim=a=>{while(a.length>1&&a.at(-1)===0)a.pop();return a;};
  const pow=(a,n)=>{let b=1;for(;n;n>>=1,a=mod(a*a))if(n&1)b=mod(b*a);return b;};
  function rem(a,b){a=trim(a.map(mod));b=trim(b.map(mod));const inv=pow(b.at(-1),q-2);while(a.length>=b.length&&!(a.length===1&&a[0]===0)){let k=a.length-b.length,c=mod(a.at(-1)*inv);for(let j=0;j<b.length;j++)a[k+j]=mod(a[k+j]-c*b[j]);trim(a);}return a;}
  function gcd(a,b){while(!(b.length===1&&b[0]===0)){[a,b]=[b,rem(a,b)];}const iv=pow(a.at(-1),q-2);return a.map(v=>mod(v*iv));}
  const F=trim(f.map(mod));if(gcd(F,F.slice(1).map((v,i)=>mod(v*(i+1)))).length!==1)throw Error("not separable at "+q);
  function mul(a,b){const c=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=mod(c[i+j]+a[i]*b[j]);return rem(c,F);}
  function ppow(a,n){let b=[1];for(;n;n>>=1,a=mul(a,a))if(n&1)b=mul(b,a);return b;}
  const counts=[0],out=[];let x=[0,1];for(let d=1;d<F.length;d++){x=ppow(x,q);let y=x.slice();while(y.length<2)y.push(0);y[1]=mod(y[1]-1);let k=gcd(F,trim(y)).length-1;for(let e=1;e<d;e++)if(d%e===0)k-=e*counts[e];if(k%d)throw Error("factor count");counts[d]=k/d;for(let i=0;i<counts[d];i++)out.push(d);}if(out.reduce((a,b)=>a+b,0)!==F.length-1)throw Error("degree sum");return out;
 }
 const rows=[];for(let i=0;i<S.length;i++){const D=discr(S[i]);if(D<0n&&sqrt(-D)**2n===-D)rows.push({row:i+1,disc:D.toString(),at7:degrees(S[i],7),at11:degrees(S[i],11)});}
 if(S.length!==116||rows.length!==22||rows.some((r,i)=>r.row!==29+i))throw Error("wrong filtered rows");
 const gcd=(a,b)=>b?gcd(b,a%b):a,lcm=a=>a.reduce((x,y)=>x*y/gcd(x,y),1);
 if(rows.some(r=>lcm(r.at7)!==6&&lcm(r.at11)!==6))throw Error("no order six");
 return {total:S.length,filtered:rows.length,rows};
}
const certificate = censusCertificate(S);
console.log(JSON.stringify(certificate));
~~~

The main-session output was `total=116`, `filtered=22`, with exactly rows 29 through 50. The following columns give the full factor degrees at the two measured primes; the code verifies that at least one has least common multiple six in every row.

| Authors' row | Degrees at 7 | Degrees at 11 |
|---|---|---|
| 29 | 1,2,3 | 6 |
| 30 | 1,2,3 | 6 |
| 31 | 6 | 1,1,1,1,2 |
| 32 | 1,2,3 | 2,2,2 |
| 33 | 6 | 1,2,3 |
| 34 | 6 | 1,2,3 |
| 35 | 6 | 1,2,3 |
| 36 | 6 | 1,2,3 |
| 37 | 2,2,2 | 1,2,3 |
| 38 | 6 | 1,2,3 |
| 39 | 1,2,3 | 6 |
| 40 | 1,2,3 | 1,2,3 |
| 41 | 1,1,1,1,2 | 6 |
| 42 | 1,2,3 | 6 |
| 43 | 1,2,3 | 6 |
| 44 | 6 | 2,2,2 |
| 45 | 1,2,3 | 1,1,1,1,2 |
| 46 | 6 | 6 |
| 47 | 1,1,4 | 6 |
| 48 | 1,1,4 | 1,2,3 |
| 49 | 6 | 1,2,3 |
| 50 | 1,2,3 | 6 |

For the terminal modular-curve obstruction, the main session checked Balakrishnan–Betts–Hast–Jha–Müller, [Theorem 1.3 and §3.8](https://arxiv.org/pdf/2501.07833): the full rational-point set at level 27 is determined and every point is CM. It also checked Rouse–Zureick-Brown's published Remark 1.5 and §8.3 for the two level-16 non-CM invariants displayed above. Their pole orders are exactly 16; even if a pole prime equalled the original $p$, the original nonsplit local obstruction first rules out that potentially multiplicative case. Thus no reduction modulo a small auxiliary prime has been mistaken for a statement about all its lifts.

The proof concerns the actual common pole orders and the same CM curve fixed by the original low Frobenius traces. The degree-six representation in §3 is built from the actual first difference, and its action factors through the projective group of order eight; no assertion that the full linear mod-three image has order eight is needed. The final scalar two-adic cocycle is killed in the entire matrix module, which is the allowed change-of-basis space. The argument covers every lifting step and arbitrary pole support. It settles the stated sixteenth- and twenty-seventh-power denominator subfamilies under the semistability hypothesis. An arbitrary denominator and arbitrary positive-contact supports remain outside this conclusion.
