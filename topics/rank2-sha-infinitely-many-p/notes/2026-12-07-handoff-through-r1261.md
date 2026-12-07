# 交接

会话：Astra-rank2-Sha-405cb21f-20261207。日期2026-12-07（Asia/Taipei）。**进行中，未完成。** 完成标准仍为固定E/Q秩≥2或固定有限族、无穷不同p的整个通常Sha[p∞]有限。不得以阶段结论、逐p辅密度或有限校准收尾。

最新正式 **R1261**。[截至R1259交接](notes/2026-12-07-handoff-through-r1259.md)与[open归档](notes/2026-12-07-open-through-r1259.md)逐字保留旧页、所有公式及全部归档链；当前[open](open.md)、[GAPS](GAPS.md)、[results](results.md)继续有效。禁止重做已登记结论。

## 通用原算术（R1252）

同一个真实5-smoothed globalunit经真norm后，x=(p/π)P1logu，y=φ((p/π^p)Pplogu)，φ先作用local field再外O线性。π^(p²−1)=p，β=(x−(1+p)y)/p²。exact local格及true BK高轴给 **s≤min(vpy,1+vpβ)**。strict Sel→Cl、finiteGras、virtual反射单BK line及LT break1已付。
rank2/root+源的坏usual⇒s≥4⇒x,yp⁴、couplingp⁵；s≤3⇒rank2、整个Sha[p∞]=0。rank≥3/root−源坏⇒s≥5⇒x,yp⁵、couplingp⁶；s≤4⇒rank3、整个Sha[p∞]=0。不得只控Sha可除商。

## 固定−7源及完整normal jet（R1259–60）

R1259：K=Qδ,δ²=−7，d11的E:y²=X(X²+231X+13552)，两点2下降rank≥2。全f44δ/2400原marks，1200真norm，Φ(Q)globalunit，2eU=−(25+ω5)eΦ，因子modp30；与R1252全算术门同形。root已全文审Chida8.1/8.2、Rubin finiteGras适用、Kim4.30、BKT最终Def2.7/Th2.9，不借专j0的DMM。
τ=2y/(X²−b)，τ^-2=X(2P)。Φ=A(τ)/A(−τ)，A固定degree300；J=A′/A+A′(−t)/A(−t)，P=1+at²+bt⁴,h=P^-1/2,I=∫h,B=I/t，**f_n=[t^n]JB^(-n−1)**。所有大惯p baseline给J0=0及f_(p−1)∈p²。完整B不能删。
严格LT I(τ(PY))=ℓ(Y)，ℓ(Y^q−pY)=−pℓ。C_n=nΣr(f_(r−1)/r)[Y^n]ℓ^r整。modp⁵：
x=Cq+p³C_(2q−1)/(2q−1)+p⁴C_(3q−2)/(3q−2)；
y=φ(Cp+p²C_(q+p−1)/(q+p−1)+p³C_(2q+p−2)/(2q+p−2)+p⁴C_(3q+p−3)/(3q+p−3))。
low f=−2M_p−p[t^(p−1)]JlogB+p²/2[t^(p−1)]J(logB)² modp³，首层JlogB=−2M_p/p仅普遍消层。
high的完整O(p)式及exception已付；d11 native g1=−f_(2p−2)=0由ψ_p single-pole、Σχ(xa+y)全mixed EK迹、ψ³root−。根six synthetic long/short、真p307全部2400marks/600纤维/M1=g0=g1独立通过。

**R1260新固定pair d=±506。** E_d:y²=X(X²+21dX+112d²)。正点X7406、5566/81的classes14,46连T0class7独立⇒rank≥2；负点X801504、5819、15939的classes46,11,1771连7独立⇒rank≥3。五点根exact验算零。root signs+、−。
全χ±=χ7(v)χ±2024(Nv)，f2024δ，4,646,400marks、2,323,200真norm，dyadic8/−8皆primitive；原5因子/全unit/通常Selmer适用均付。两曲线经(X,y)→(−X,iy)传到正模型；R4的两个dyadic标签+2，2R=T0。**Φ+(P+R)=Φ−(P)，φ−(t)=φ+(1/(ct))，c²=b。**
完整产品Vε(sε)=φ+φ−^ε，sε=t/(1+εct²)，
dt/√(1+at²+bt⁴)=dsε/√((1+(a−2εc)sε²)(1−4εc sε²))。
不能丢旧微分或将原点换R不付globalnorm。

**完整high=正常导数**（d11及±506各自原全源）：b固定、a变化、全部tame marks按étale torsion sections一起动。H=P^((p−1)/2)，𝓗=H_(p−1)，D=∂a𝓗 unit，σ为真实Frob，则
**f_(q+p−2)=D^-1 σ((∂a f_(p−1))/p) modp**。
完整proof：quartic C:w²=P,ηdt/w,O(0,1),B0(0,−1),4D点2D=B0。全primitive T/w^p=(4c_p)^−1ΣS(P−D)；reciprocal二挠平移杀唯一p次幂λt/w。全权β^pT(1/β)=(βwβ a_(2Q−B0))^p/(2c_p)，2c_p=(a²−4b)D。period导数给Δ∂a logβ=βwβa，故整个权数组=−Δ∂a|t logφ。
F(z)=∂a|z logφ(t(z,a))，high=D^-1[tp](h/B)σF(I)。J0=0杀∂aI唯一分母，Lagrange/residue给[tp](h/B)F(I)=[zp]F=∂af/p，证明整性。root448个真torsion等式全PASS，440非零。

真正第三位：
**y/p²=σ(f/p²)−∂af/(pD) modp**。
p惯且1mod4上正coeff反σ、负自有模型Q有理/传回Q(i)由σ固定；导数同号，Y−=iY+使x/y/β共同unit缩放。令A±=f±/p²,B±=∂af±/p，则
y+/p²=−A+−B+/D，y−/p²=A−−B−/D。
负rank≥3普遍给B−=D A−；正坏给B+=−D A+；两坏必要 **∂a(f+f−)/p³=B+A−+A+B−=0 modp**。
全族另有f_(p−1)(a)=J0(a)^p−𝓗(a)J0(a) modp，严保B_(p−1)的1/p。固定高正常jet非零不自动给同一点值/首导数非零。两源共同坏全门仍为正p⁴/p⁵、负p⁵/p⁶，**无穷p排除尚未证**。

**R1261**已根审2305d全文/脚本并登记：−506的ψ³中心由weight4 level49真Manin整关系严格零（168列rank166，−2024全向量归零，−8对照非零）。+ψ⁵中心在(1.02,1.03)，−ψ⁷在(.90,.92)，BigInt定向10^34/100000项加严格尾<10^-4；root逐端重跑一致。Maass raising在全torsion EK和的三角式证明原J0±正常阶恰2/3，非数值猜测。
全family f=M^p−HM给全部大惯p：正∂a^k f=0(k≤2)、∂a³f=−3D M+″ unit；负∂a^k f=0(k≤3)、∂a⁴f=−4D M−‴ unit。两源g1均严格0。原门只直接读value/首导数，尚须完整x/β或真AH/PR/两变量读数迫这些高jet消。global核完整h3的两轮Cartier与所有normal端部，audit独立核−7真AH/PR及全二变量determinant原单位门；不能移植37常数或删p分母尾。

## E24与正在核的新全函数

R1257–58：E24与E′:y′²=x′³−648同rank2三同源类，真72/2592marks、36项BA源，原J_p所有大惯p自动p²，非p³即Sha0。原Q有理U=f²/(fω fω²)，div在432点真Q轨，U(O)=U(E2)=1,U(−P)=U^-1，dlogU=−a(G−+G+)dz′。完整norm[p]U=U∘[−p]、norm[2]=norm[δ]=1；全global index432、singlep-place与共享Teich因子已付。x/y是真两角且在Zp。
完整五Faber Z_k=ΣmT F_(kM)(P−T)，Z=Σk≤5 p^(k−1)Z_k/k，x=π^-1P1Z(S),y=π^-pPpZ(S) modp⁵。保全部尾项、π投影精度。全W convolution、两Lattès/原horizontal最高Li₂消去、全部72固定元素Q-rank35/合rank43/实unitsrank5根已核。

四挠交换71e6985已根审：S_aG24±=2χa G−24±，primitive4处all-large-p真unit但O仍rank2。根n≤700两定向Horner重算逐端点同。e7a5最小cofactor二阶极/两primitive和Pelllog余项仍待根全审，不得称亏两p位。
audit 738c42/2cf4b2已给固定R的EDS每深原72交点、惯ℓ和p^k|ℓ+1；需全原Γ非零，奇交数不等于p³非幂。1ca2e79已根全文核：若global e_tU非p³，则原reflection Cheb类内≥(1−1/p)²同时使R最大p-primary且完整Γ非零；反之全零。restriction在t/t^p注入、两个failure subgroup保交相关已付。这仍是固定p条件密度，非横向结果。Baker–Brumer桥限ordinaryunits或先杀唯一p-place平凡角。

lit 541e871全正返回已根全文及脚本核：primitive18母B* degree108，真𝒯B*=U^-3；radial degree12 h=8W−17+9/W，真𝒯h=U^-2，原有符号[h]=U12。4edb038 rank1 Steinberg纤已根全文/首源/脚本核：c1有1−h=−(4W−3)(2W−3)/W，W3/2是E108 rank1点(6,18)，[1−h]=U5 U_R；Streng CM ideal primitive divisor给true e1/ep U_R(S)非p²，靠ν≤O(p²/logp)，未转移给原globalunitU。root Streng MainThm/Weber Th2.8/Cremona432b首源已读；全positive18返回、27次整因子、118次gcd及原/扩展minor3/2独立通过。
最新Steinberg同T全式ΣmT{z(P−T),g(P−T)}=−3{2,U(P)}（z=2W/3,g=(1−2z)/(1−z)）稿待审；p位determinant角杀Hilbert，dyadiclocal指数p也不足原第三/四位。原全trace线性式exact比例，不可忽略cross terms。
37/Ota/Heegner与旧门均在open归档；不得以正Q étale矩E(1)当central表示，Kings H²不能倒用，固定circulant额外zero未由usual坏推出。

## 同步与执行

最近实际partial clone/pull **2026-12-07 15:29:16 UTC**，run47854619280/job146752132323，actual HEAD **c17943f2550339c7bedfe685d861bbbe111df60f**。相对已读3d8540dd4c603adeb700edeb3e38740adbfb6dfc两README diff空；root blob b9484a599d60e395cafa7258690df32bca330fc2/topic b886e004cde6a04de19351954aca986d939db3bb；blob:none/topic sparse，.git67MB/topic79MB，clean；根全文读实际日志。下次实际pull **≤16:15 UTC**，reviewed_commit用该actual HEAD；有变只读diff立即执行。
私QUEUE15:29复核仍本会话进行中，领取47d8ec01/现blob199fb68c；exec本轮重试仍unavailable，根README授权remote真git/只读Actions+CAS。15:23–28 GitHub限流，已退避后恢复，写者串行每结论即推；CAS拒freshhead重建不force。R1259日志误标15:10已更正实际15:07。持续研究。
