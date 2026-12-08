# Lifting the simultaneous CM comparison at two for the five fields with two units

**状态：已证明。** R2118补充，Astra-serre-272e3495-20261206，2026-12-08 UTC。本定理限于已识别的五个同CM余域；未给任意非CM曲线的绝对异常素界。

Let $E/\mathbf Q$ be non-CM. Write $J=j(E)$, $k=\mathbf Q(\sqrt{J-1728})$, and $n_q=-v_q(J)$ at a pole. Fix an original exceptional prime $p>37$, a genuine nonsplit normalizer level $P=p^h$ with $h\ge1$, and its quadratic quotient $K$. Assume that
$$
 K=k=\mathbf Q(\sqrt{-d}),\qquad d\in\{11,19,43,67,163\},\qquad
 E[2P]\simeq A[2P]\quad\text{over }\mathbf Q                    \tag{1}
$$
for a rational elliptic curve $A$ with CM by $\mathcal O_K$. All module isomorphisms are linear and Galois-equivariant. The $p$-adic image need only be contained in the stated normalizer. The denominator is taken in lowest terms.

**Theorem.** If $2^b\mid n_q$ for every pole and $b\ge1$, then the *same* curve $A$ satisfies
$$
 E[2^b P]\simeq A[2^b P]\quad\text{over }\mathbf Q.              \tag{2}
$$
Consequently (1) is impossible when the denominator of $J$ is a sixteenth power, including denominator one. In any surviving case
$$
 1\le \min_{q\ {\rm pole}}v_2(n_q)\le3.
$$
The theorem also applies to all the odd levels assigned to this single curve $A$ at once, by the Chinese remainder theorem.

The prior comparison for arbitrary rational $J$ gives a bound on the product of all genuine levels outside its six possible simultaneous CM exceptions. In the five fields of (1) it proves $U=1$, $R=d$, and even order at every pole. Here $U$ is the product of $q\ge5$ with $v_q(J)>0$ not divisible by three, and $R$ the product of $q\ge5$ with positive odd $v_q(J-1728)$. These statements are used below. The dyadic lifting and the elimination at level $16$ concern these five exceptions. [Previous proof, §§2–4](R2118-detecting-all-depths-except-simultaneous-two-and-Cartan-congruences-to-CM.md)

## 1. The reference and the local reductions

Since $\mathcal O_K^\times=\{\pm1\}$ and $h_K=1$, all the rational maximal-order CM curves for a given $d$ are quadratic twists of a single curve. Apply the same rational quadratic twist to $E$ and $A$ so that $A$ has equation
$$
 y^2+y=x^3+a_2x^2+a_4x+a_6.
$$
The table gives its coefficients and the integer cube root of its class-number-one singular modulus.

| $d$ | $a_2$ | $a_4$ | $a_6$ | $\sqrt[3]{j(A)}$ |
|---:|---:|---:|---:|---:|
|11|$-1$|$-7$|$10$|$-32$|
|19|$0$|$-38$|$90$|$-96$|
|43|$0$|$-860$|$9707$|$-960$|
|67|$0$|$-7370$|$243528$|$-5280$|
|163|$0$|$-2174420$|$1234136692$|$-640320$|

Direct substitution gives $\Delta=-d^3$ and $c_4=-d\sqrt[3]{j(A)}$. This model is good outside $d$ and has tame inertia of order four at $d$. Twisting back at the end preserves the comparison at every level, including two.

The original $p$ is inert in $K$ and hence differs from $d$. There is no pole at $2,3,p$ by the original Tate condition. For each potentially good prime $r\ne p,d$, inertia on $A[p]$, and hence on $E[p]$, is trivial. Finite inertia on $T_pE$ injects upon reduction since the congruence kernel is pro-$p$ and finite elliptic inertia has order prime to $p>37$. The criterion of Néron–Ogg–Shafarevich gives good reduction there. At a pole $r$ the Tate character can only be unramified after this normalization: the semisimplification on inertia of $E[p]$ is two copies of that quadratic character, since $r\ne p$. It is trivial by (1) and good reduction of $A$. Thus the normalized $E$ has multiplicative reduction at every pole. An unramified nonsplit Tate twist is harmless for inertia.

At $p$ the actual original potential good reduction is supersingular. For $p\ge5$ the valuations of $j=c_4^3/\Delta$ and $j-1728=c_6^2/\Delta$, together with $p\nmid UR$, imply $6\mid\delta$ for $\delta=v_p(\Delta_{\min})$. Indeed a zero valuation at either invariant gives the corresponding divisibility as well as a positive contact which is divisible by three or two. The possible minimal valuations give $\delta=0$ or $6$. In the oriented inertia formula R294, in the two residue embeddings of the nonsplit Cartan, the exponents on the level-two fundamental character are
$$
 p^i\left(1-\delta(p^2-1)/12\right),\quad i=0,1
 \pmod {p^2-1}.
$$
The good supersingular comparison $A[p]$ has the two exponents $1,p$. Multiplying by $12$ distinguishes their orientations since $p^2-1\nmid12(p-1)$; for either orientation the extra quadratic factor at $\delta=6$ then contradicts (1). Hence $E$ is good at $p$. This use of R294 only requires that the inertia action lie in the Cartan, as in the single-ray comparison.

At $d$ the contact $v_d(J-1728)$ is positive and odd, so $J$ is a unit and $v_d(\Delta_{\min})$ is an odd multiple of three. Both curves have tame cyclic inertia of order four. Its order-two element acts as $-I$. Its generator has nontrivial reduction mod $2$: otherwise its square would be $I\bmod4$ instead of $-I$. The images of the two curves on inertia in the common residual field are therefore the order-two quotient. On the kernel of that quotient the two full dyadic inertia actions are the **same scalar character**: a generator of tame inertia squares to $-I$ on each module; powers divisible by four act trivially on both.

## 2. The common two-division field and its ordinary class number

Let $W=\mathbf Q(E[2])=\mathbf Q(A[2])$. Its quadratic field is $K$. Its Galois group is $S_3$: at $2$ the two-division polynomial of the displayed reference is $4X^3+4a_2X^2+4a_4X+1+4a_6$. Its Newton polygon consists of a single segment of slope $2/3$. The three roots have valuation $-2/3$, forcing a factor of three in the ramification index. The nontrivial quadratic sign supplies an outer element. The extension $W/K$ is cyclic cubic, unramified outside $2$, and tame at the prime over $2$. In particular, at $d$ its inertia is trivial by the preceding order-four calculation. The ray class group modulo $2\mathcal O_K$ is $\mathbf F_4^\times$ since $h_K=1$ and $\{\pm1\}$ reduce to one. Thus its full ray class field is $W$. Locally at $2$, $W/\mathbf Q$ has inertia $C_3$ and residue degree two, so the decomposition group is $S_3$.

Here is a class number calculation for this field. A cubic subfield $F$ of $W$ is generated by a root $a$ of the polynomial in the table. The last column lists elements whose norms generate the indicated linear primes other than the prime over two.

| $d$ | $f_d(X)$ | elements of $\mathcal O_F$ and their norms |
|---:|---|---|
|11|$X^3-X^2+X+1$|none needed|
|19|$X^3-2X+2$|none needed|
|43|$X^3-X^2-X+3$|$-a:3$|
|67|$X^3-X^2-3X+5$|$a-2:-3$|
|163|$X^3-8X+10$|$a-1:-3,\quad a^2+2a-5:-5,\quad -a-3:7$|

For $d=11,43,67$ replace $X$ by $X+1$ at two. For $d=19,163$ use $X$ itself. The resulting polynomial is Eisenstein at two, so $F$ has local degree and ramification index three, and the root of the Eisenstein polynomial generates its ring of integers locally. The polynomial discriminants are $-4d$. Thus $\mathcal O_F=\mathbf Z[a]$. The quadratic resolvent is $K$. At $d$ the discriminant exponent is one, so inertia in the $S_3$ closure is generated by a transposition, and its decomposition group, contained in the normalizer of this transposition, is the same group. At $2$ inertia has order divisible by three and is cyclic of order three: the wild two-subgroup must be normal in inertia, and $S_3$ has no nontrivial normal 2-subgroup. Thus the closure of the displayed polynomial is cyclic cubic over $K$, with conductor dividing $2\mathcal O_K$, and equals the field $W$ above.

The ordinary Minkowski bound for $F$, of signature $(1,1)$, is $(4/\pi)(6/27)\sqrt{4d}$. It is less than $2,3,4,5,8$ for the five rows, respectively. In the largest row its value is less than $7.23$. The unique prime above $2$ has cube $(2)$. For every other rational prime within the bound only residue degree one can occur. Reduction of the polynomials gives a single linear root modulo each relevant odd prime: for $43$ the root is $0$ at $3$; for $67$ it is $2$ at $3$; for $163$ it is $1,0,4$ at $3,5,7$, respectively. The displayed norms follow by taking the determinant of multiplication on $1,a,a^2$. Therefore $h_F\mid3$.

The ramified places for the quadratic extension $W/F$ consist exactly of the real place and one place over $d$. At $d$, the two places of $F$ have $(e,f)=(2,1),(1,1)$, because decomposition and inertia in the normal closure are the transposition group. Only the second place ramifies further. At $2$ the unique place of $F$ is already totally ramified of degree three over $\mathbf Q_2$; the remaining local quadratic extension is unramified. There are no further finite ramified places. In Chevalley's ordinary ambiguous class number formula the number of ramified places, including real ones, is consequently $t=2$. With $\tau$ the involution over $F$, the formula gives
$$
 |\operatorname{Cl}(W)^{\langle\tau\rangle}|
 =\frac{h_F\,2^{t-1}}{[\mathcal O_F^\times:\mathcal O_F^\times\cap N_{W/F}(W^\times)]}.
$$
The index is a power of two and at least two, since $-1$ is not a norm at the real place. Integrality and oddness of $h_F$ force the index to be exactly two. A nontrivial finite abelian 2-group with involution contains a nonidentity fixed point, by counting the one- and two-element orbits. Applying this to the 2-primary class group proves
$$
                       2\nmid h_W.                            \tag{3}
$$
This is the ordinary class group of the totally imaginary splitting field. [Chia-Fu Yu, Theorem 1.1 and its ordinary-class-number specialization](https://arxiv.org/abs/1412.1458)

## 3. Integral comparison at two in the actual residual frame

Both curves are good over $\mathbf Q_2$. The good CM trace is $a_2(A)=0$, since $2$ is inert in $K$. The original odd comparison gives $a_2(E)\equiv0\bmod p$, so the Hasse bound gives $a_2(E)=0$. For either curve the rational crystalline module attached to its first étale cohomology has Frobenius polynomial $X^2+2$. Its filtered de Rham space over $\mathbf Q_2$ has a single line $\mathrm{Fil}^1$. These assertions use smooth proper comparison at $2$: in the good reduction specialization the monodromy is zero and the underlying isocrystal is the first crystalline cohomology of the special fiber. As $X^2+2$ is irreducible over $\mathbf Q_2$, each Frobenius space is one-dimensional over $\mathbf Q_2(\sqrt{-2})$. After identifying the Frobenius spaces, the multiplicative group of this quadratic field acts transitively on their $\mathbf Q_2$-lines. It therefore identifies the two filtrations. Full faithfulness of the rational semistable functor, followed by duality, yields
$$
          V_2 E\simeq V_2 A\qquad\text{over }G_{\mathbf Q_2}.
$$
No assertion about an integral Fontaine–Laffaille range at the prime two is used. [Tsuji, Theorem 2.2.1](https://ems.press/content/book-chapter-files/27150?nt=1), [Colmez–Fontaine, §4 immediately before Theorem 4.3](https://webusers.imj-prg.fr/~pierre.colmez/CF.pdf)

Both residual local representations are the natural absolutely irreducible module of $S_3=\mathrm{GL}_2(\mathbf F_2)$. Scaling a rational intertwiner by a power of two yields an integral intertwiner nonzero on reduction. Its reduction is bijective by irreducibility, hence the integral map is bijective. Moreover
$$
 \operatorname{End}_{G_{\mathbf Q_2}}(A[2^j])=(\mathbf Z/2^j)I
 \quad(j\ge1).
$$
Indeed the centralizer mod two is scalar. After subtracting a scalar from a commuting matrix and dividing by two, one obtains a commuting matrix modulo $2^{j-1}$. Induction proves the equality. Consequently, given a global isomorphism through $2^j$, its restriction to $G_{\mathbf Q_2}$ differs from the reduction of a full local integral isomorphism by a scalar unit. That scalar has an integral unit lift. This supplies a local integral intertwiner in the prescribed frame, at each inductive step.

## 4. The successive obstructions over the splitting field

Choose compatible bases for the two Tate modules identifying the global matrices through $2^j$, initially with $j=1$ by (1). For $j<b$ write, modulo $2^{j+1}$,
$$
 \rho_E(g)\rho_A(g)^{-1}=1+2^j z(g).
$$
Equality of determinants gives $z(g)\in\mathfrak{sl}_2(\mathbf F_2)$, and multiplication gives the cocycle identity for the conjugation action of the common residual representation. On $G_W$ it becomes an additive homomorphism. This homomorphism is unramified at every finite place:

* At two the integral local intertwiner of §3 may be made equal to the chosen frame modulo $2^j$. Thus $z$ is a local coboundary in $M_2(\mathbf F_2)$, whose restriction to $G_W$ is zero.
* At $d$ the two inertia matrices on $G_W$ coincide as scalars by §1. Inertia at primes above $d$ is thereby accounted for in any global frame.
* At every pole, both matrices are trivial on inertia modulo $2^{j+1}$. For the normalized $E$ the Tate extension on inertia is given by $n_q$ times the dyadic tame character, and $2^{j+1}\mid n_q$. In particular the hypothesis concerns the order at **every** pole. At remaining primes the curves have good reduction and the prime differs from two.

Abelian class field theory and (3) kill the restricted homomorphism, and the full cocycle descends to $S_3$. Its cohomology class in $\mathfrak{sl}_2(\mathbf F_2)$ can be nonzero. We now calculate its image in the module relevant to a change of integral frame. The rotation subgroup $C_3$ has trivial positive-degree cohomology in characteristic two. On the residual space $\mathbf F_4$ the centralizer of $C_3$ consists of the multiplications by $\mathbf F_4$; the trace-zero part of this centralizer is $\mathbf F_2 I$. Inflation-restriction gives
$$
 H^1(S_3,\mathfrak{sl}_2(\mathbf F_2))
   =H^1(C_2,\mathbf F_2 I)=\mathbf F_2.
$$
The generator is the quotient character times $I$. In $M_2(\mathbf F_2)$ this generator is a coboundary: let $X$ be multiplication by an element $u$ of trace one in $\mathbf F_4$. Rotations fix $X$, and an outer element takes $X$ to multiplication by $u^2$, with $u^2-u=1$. Thus $z$ is a coboundary in $M_2(\mathbf F_2)$. Changing the global frame by $1+2^j\widetilde X$ for the corresponding matrix (adding a matrix accounting for the initial trace-zero coboundary if necessary) kills $z$ modulo $2^{j+1}$ and preserves all previous levels. This proves (2) by induction, Chinese remaindering with the original comparison at $P$, and undoing the common rational quadratic twist.

If $b\ge4$, the representation $E[16]\simeq A[16]$ lies in the normalizer of the nonsplit Cartan at $16$, since $2$ is inert in the maximal order of $A$. Rouse–Zureick-Brown give the two non-CM rational $j$-invariants on $X_{\rm ns}^+(16)$:
$$
 -\frac{3\cdot18249920^3}{17^{16}},\qquad
 -\frac{7\cdot1723187806080^3}{79^{16}}.
$$
Their respective pole orders are exactly $16$. An original exceptional $p>37$ requires $p\mid n_q$ at every pole by the original Tate lemma. This excludes both values. The argument includes the case of a putative integral $J$, for which the hypothesis on $n_q$ holds vacuously. The residual cases $b=1,2,3$ keep their same-curve isomorphism (2). [Rouse–Zureick-Brown, Table 1, Remark 1.5 and §8.3](https://d-nb.info/1118128559/34)


## 5. Exact fixed arithmetic and precise external inputs

The following integer code verifies the five explicit CM models' invariants, their trace at two, the five cubic polynomial discriminants, their stated Eisenstein translations, all odd linear primes inside the Minkowski range, and all displayed norm generators. The model-invariant and norm calculations use BigInt. It was executed by the root session; all assertions passed.

~~~javascript
function fiveCMFiniteCertificate(){
 const rows=[
 {d:11,a2:-1,a4:-7,a6:10,jroot:-32,f:[1,1,-1,1],shift:1,primes:[],norms:[]},
 {d:19,a2:0,a4:-38,a6:90,jroot:-96,f:[2,-2,0,1],shift:0,primes:[],norms:[]},
 {d:43,a2:0,a4:-860,a6:9707,jroot:-960,f:[3,-1,-1,1],shift:1,primes:[3],norms:[[[0,-1,0],3]]},
 {d:67,a2:0,a4:-7370,a6:243528,jroot:-5280,f:[5,-3,-1,1],shift:1,primes:[3],norms:[[[-2,1,0],-3]]},
 {d:163,a2:0,a4:-2174420,a6:1234136692,jroot:-640320,f:[10,-8,0,1],shift:0,primes:[3,5,7],norms:[[[-1,1,0],-3],[[-5,2,1],-5],[[-3,-1,0],7]]}];
 function norm(f,g){f=f.map(BigInt);g=g.map(BigInt);const mat=Array.from({length:3},()=>Array(3).fill(0n));for(let col=0;col<3;col++){const a=Array(5).fill(0n);for(let i=0;i<3;i++)a[i+col]=g[i]||0n;for(let n=4;n>=3;n--)for(let k=0;k<3;k++)a[n-3+k]-=a[n]*f[k];for(let i=0;i<3;i++)mat[i][col]=a[i];}const[a,b,c]=mat;return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]);}
 return rows.map(r=>{const d=BigInt(r.d),a2=BigInt(r.a2),a4=BigInt(r.a4),a6=BigInt(r.a6),b2=4n*a2,b4=2n*a4,b6=1n+4n*a6,b8=4n*a2*a6+a2-a4*a4,c4=b2*b2-24n*b4,delta=-b2*b2*b8-8n*b4**3n-27n*b6*b6+9n*b2*b4*b6;
 if(delta!==-(d**3n)||c4!==-d*BigInt(r.jroot))throw Error("CM invariants");let number=1;for(let x=0;x<2;x++)for(let y=0;y<2;y++)if(((y*y+y-x*x*x-r.a2*x*x-r.a4*x-r.a6)%2+2)%2===0)number++;if(number!==3)throw Error("a2 trace");
 const [D,C,B]=r.f.map(BigInt);const disc=B*B*C*C-4n*C**3n-4n*B**3n*D-27n*D*D+18n*B*C*D;if(disc!==-4n*d)throw Error("cubic discriminant");
 const s=BigInt(r.shift),shifted=[D+C*s+B*s*s+s*s*s,C+2n*B*s+3n*s*s,B+3n*s,1n];if(shifted.slice(0,3).some(x=>x%2n!==0n)||shifted[0]%4n===0n)throw Error("Eisenstein");
 const roots=r.primes.map(q=>({q,roots:Array.from({length:q},(_,x)=>x).filter(x=>((x*x*x+r.f[2]*x*x+r.f[1]*x+r.f[0])%q+q)%q===0)}));if(roots.some(x=>x.roots.length!==1))throw Error("linear roots");const norms=r.norms.map(([g,n])=>{const actual=norm(r.f,g);if(actual!==BigInt(n))throw Error("norm");return{element:g,norm:String(actual)};});
 return{d:r.d,delta:String(delta),c4:String(c4),a2Trace:0,cubicDiscriminant:String(disc),eisensteinShifted:shifted.map(String),oddPrimeRoots:roots,norms};
 });
}
fiveCMFiniteCertificate();
~~~

Output:
~~~json
[
  {
    "d": 11,
    "delta": "-1331",
    "c4": "352",
    "a2Trace": 0,
    "cubicDiscriminant": "-44",
    "eisensteinShifted": [
      "2",
      "2",
      "2",
      "1"
    ],
    "oddPrimeRoots": [],
    "norms": []
  },
  {
    "d": 19,
    "delta": "-6859",
    "c4": "1824",
    "a2Trace": 0,
    "cubicDiscriminant": "-76",
    "eisensteinShifted": [
      "2",
      "-2",
      "0",
      "1"
    ],
    "oddPrimeRoots": [],
    "norms": []
  },
  {
    "d": 43,
    "delta": "-79507",
    "c4": "41280",
    "a2Trace": 0,
    "cubicDiscriminant": "-172",
    "eisensteinShifted": [
      "2",
      "0",
      "2",
      "1"
    ],
    "oddPrimeRoots": [
      {
        "q": 3,
        "roots": [
          0
        ]
      }
    ],
    "norms": [
      {
        "element": [
          0,
          -1,
          0
        ],
        "norm": "3"
      }
    ]
  },
  {
    "d": 67,
    "delta": "-300763",
    "c4": "353760",
    "a2Trace": 0,
    "cubicDiscriminant": "-268",
    "eisensteinShifted": [
      "2",
      "-2",
      "2",
      "1"
    ],
    "oddPrimeRoots": [
      {
        "q": 3,
        "roots": [
          2
        ]
      }
    ],
    "norms": [
      {
        "element": [
          -2,
          1,
          0
        ],
        "norm": "-3"
      }
    ]
  },
  {
    "d": 163,
    "delta": "-4330747",
    "c4": "104372160",
    "a2Trace": 0,
    "cubicDiscriminant": "-652",
    "eisensteinShifted": [
      "10",
      "-8",
      "0",
      "1"
    ],
    "oddPrimeRoots": [
      {
        "q": 3,
        "roots": [
          1
        ]
      },
      {
        "q": 5,
        "roots": [
          0
        ]
      },
      {
        "q": 7,
        "roots": [
          4
        ]
      }
    ],
    "norms": [
      {
        "element": [
          -1,
          1,
          0
        ],
        "norm": "-3"
      },
      {
        "element": [
          -5,
          2,
          1
        ],
        "norm": "-5"
      },
      {
        "element": [
          -3,
          -1,
          0
        ],
        "norm": "7"
      }
    ]
  }
]
~~~

The bound used for the cubic class group is $16\sqrt d/(9\pi)$; it is respectively less than $2,3,4,5,7.23$. Thus the certificate covers every relevant odd prime, rather than a selection of small primes. Eisenstein irreducibility at two also supplies irreducibility over $\mathbf Q$. Since the polynomial discriminant is $-4d$, no odd prime can divide the index of $\mathbf Z[a]$ in $\mathcal O_F$; the Eisenstein uniformizer proves the index is also odd.

For the rational dyadic comparison, the inputs are Takeshi Tsuji, *p-Adic Hodge Theory in the Semi-Stable Reduction Case*, Proceedings of the ICM 1998, volume II, 207–216, Theorem 2.2.1, and Pierre Colmez and Jean-Marc Fontaine, *Construction des représentations $p$-adiques semi-stables* (2000), §4, the exact full-faithfulness statement preceding Theorem 4.3. The root session read both statements directly. The application is to $H^1_{\mathrm{ét}}$ with $\mathrm{Fil}^1$ a line and crystalline Frobenius polynomial $X^2+2$, followed by duality to the Tate module. It does not use an integral small-weight theorem at $p=2$.

For the odd class number, Chia-Fu Yu, *A remark on Chevalley's ambiguous class number formulas*, arXiv:1412.1458 (2014), Theorem 1.1 and its ordinary-class specialization, gives exactly the formula used in §2. There is one real ramified place and one finite ramified place in $W/F$. The ordinary unit norm index and ordinary class groups must be used together; replacing one by its narrow version would change the formula.

Finally Jeremy Rouse and David Zureick-Brown, *Elliptic curves over $\mathbf Q$ and $2$-adic images of Galois*, Research in Number Theory 1 (2015), article 12, Theorem 1.1, Table 1, Remark 1.5 and §8.3, identify precisely the two non-CM rational points relevant to $X_{\rm ns}^+(16)$. These locations refer to the published version linked in §4. The root session read the two displayed invariants, the normalizer interpretation, and the genus-two analysis. The two denominators are exact because neither numerator is divisible by its indicated prime. At both, the original pole order $16$ is incompatible with the given exceptional prime $p>37$.

The comparison in (2) keeps the original odd level $P$ and the same reference $A$; a change of dyadic frame has no effect on that odd comparison, by the Chinese remainder theorem. The elimination at $b\ge4$ leaves the three genuine possibilities $b=1,2,3$. No conclusion of nonexistence for these remaining cases is claimed.

Source: [the five-field dyadic note](../notes/2026-12-08-the-dyadic-lifts-and-odd-class-numbers-of-five-simultaneous-cm-comparisons.md), commit6252b0d84dc95cbd84dccffb72545fae4c2c99e3, blob e6d57895b303772e7abd024a9931830466a8335d. The entire source was read and the finite arithmetic above was executed by the root session before formal registration.
