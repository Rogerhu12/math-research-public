'use strict';
// Independent design inputs for a finite north boundary word. No coordinate seed.
const {A}=require('./r389_two_cap_tail_cold');
const design={northA0:.15530364923230427,northC:.06407633631167686,northCut:1.4686704517346918,northF:[-.4185744469524439,.08556002398336444,-.06986493161496699,.02313927803837741,-.0066937080912547724,-.002792412865831629,.002017710223665416],baseline:{E:.6400649240635485,bound:2.6031415592019043,ramp:.02813622292589813,endK:.4382246102502985,endFraction:.08064769560369578,ctrl:[-.7570111590061339,.3582901752284665,-.19075526600639553,-.04771182125328526,-.1609444867600817]},collarLength:.7161478712670958,endK:.2053165408502873,bumpCos:[.10784033049756986,.21562008360691753,.07390593737418241,-.2531610318144053,.05743230908757229,-.05359688301069071,-.17892283249922886,.05784151509400898,.005012243343880017,.012319794716581473,-.0960119487992767,.13497602208390322,-.11206674990458793],capAngularDegree:12,capRadialNodes:16,j:19,q:204,steps:165};
function word(input=design){
 const w=input,donor=A.polarDonor(w.northA0,w.northCut,w.northC,3500),ref=A.controlledShoulder(A,donor,w.baseline,{j:7,q:80,steps:720,keep:true}),rr=ref.rows,nk=rr.length-1;
 function baseK(x){const i=Math.min(nk-1,Math.floor(x*nk)),t=x*nk-i,a=rr[i].K,c=rr[i+1].K,da=(c-rr[Math.max(0,i-1)].K)/(i?2:1),dc=(rr[Math.min(nk,i+2)].K-a)/(i+1<nk?2:1);return a*(1-t)+c*t+t*(1-t)*((1-t)*(da-c+a)+t*(c-a-dc));}
 const d=A.northPolarFamily(A,donor,w.capAngularDegree,w.capRadialNodes,'C').fit(w.northF),targetK=x=>baseK(x)+Math.sin(Math.PI*x)**2*w.bumpCos.reduce((s,c,k)=>s+c*Math.cos(k*Math.PI*x),0)+x**3*(10-15*x+6*x*x)*(w.endK-baseK(1));
 const tr=A.controlledShoulder(A,d,{...w.baseline,E:w.collarLength},{j:w.j,q:w.q,steps:w.steps,keep:true,targetK}),y=tr.rows.at(-1).y,j=w.j,R=y[2*j+1];
 return {R,pout:-y[2*j+2],K:tr.rows.at(-1).K,n:y.slice(0,j+1).map(v=>v/R),mout:y.slice(j+1,2*j+1).map(v=>-v/R)};
}
module.exports={design,word};
if(require.main===module){const w=word();if(process.argv.includes('--certificate'))console.log(JSON.stringify(require('./all_shift_certificate').certificate(w)));else console.log(JSON.stringify(w));}
