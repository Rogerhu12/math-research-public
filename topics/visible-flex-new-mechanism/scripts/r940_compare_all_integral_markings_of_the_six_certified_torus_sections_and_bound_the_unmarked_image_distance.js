'use strict';
// Exact decimal bounds and integer test directions. Matrix entry units are 10^-18.
function compareUnmarkedPeriods(report) {
    const unit = 10n**18n, lambdaUnit = 10n**9n, distanceUnit = 10n**10n;
    function decimal(text) {
        const [mantissa, exponent='0'] = text.toLowerCase().split('e');
        const [whole, fraction=''] = mantissa.split('.');
        const power = 18+Number(exponent)-fraction.length;
        if (power<0) throw Error('entry precision exceeds the declared integer unit');
        return BigInt(whole+fraction)*10n**BigInt(power);
    }
    function interval(text) {
        const m = /^\[([+.\de-]+) \+\/- ([+.\de-]+)\]$/i.exec(text);
        if (!m) throw Error('expected an outward decimal ball');
        const c=decimal(m[1]), r=decimal(m[2]);
        return [c-r,c+r];
    }
    function formUpper(M,x,y) {return q(M,x,y,1);}
    function q(M,x,y,upper) {
        const coeff=[x*x,2n*x*y,y*y];
        return coeff.reduce((s,a,k)=>s+a*M[k][a>=0n?upper:1-upper],0n);
    }
    function detUpper(M) {
        const off=M[1];
        const absMin=off[0]>0n?off[0]:off[1]<0n?-off[1]:0n;
        return M[0][1]*M[2][1]-absMin**2n;
    }
    const directions=[];
    for (let i=0;i<=17;++i) for (let j=-17;j<=17;++j) {
        let a=i,b=Math.abs(j);while(b>0){const c=a%b;a=b;b=c;}
        if(a===1 && (i>0||j===1))directions.push([BigInt(i),BigInt(j)]);
    }
    function columns(cap) {
        let limit=0n;while(limit**2n*unit**2n<=cap)++limit;
        const result=[];
        for(let a=-limit;a<=limit;++a)for(let b=-limit;b<=limit;++b)
            if(a*a*unit*unit+b*b*unit*unit<=cap)result.push([a,b]);
        return result;
    }
    function pair(a,b) {
        const trace=a[0][1]+a[2][1];
        const first=columns(2n*trace*b[0][1]), second=columns(2n*trace*b[2][1]);
        const da=detUpper(a),db=detUpper(b);
        let all=2n*lambdaUnit,count=0,weak=null;
        for(const u of first)for(const v of second) {
            const det=u[0]*v[1]-u[1]*v[0];if(det!==1n&&det!==-1n)continue;
            ++count;let best=lambdaUnit;
            for(const [x,y] of directions) {
                const i=u[0]*x+v[0]*y,j=u[1]*x+v[1]*y;
                const reverse=q(b,x,y,0)*unit**2n*lambdaUnit/(db*formUpper(a,i,j));
                const forward=q(a,i,j,0)*unit**2n*lambdaUnit/(da*formUpper(b,x,y));
                if(reverse>best)best=reverse;if(forward>best)best=forward;
                if(best>=all)break;
            }
            if(best<all){all=best;weak=[...u,...v].map(Number);}
        }
        // x=d/R; for x<=1/16 the projection's squared dilation is at most
        // (1+x)^2 / ((1-x)(1-5x+2x^2)).
        let lo=0n,hi=distanceUnit/16n;
        while(hi-lo>1n){
            const x=(hi+lo)/2n, N=distanceUnit;
            const ok=(N+x)**2n*N*lambdaUnit**2n < all**2n*(N-x)*(N**2n-5n*x*N+2n*x*x);
            if(ok)lo=x;else hi=x;
        }
        return {integer_matrices:count,all_class_energy_ratio_lower_times_1e9:Number(all),
            normalized_image_lower_times_1e11:Number(lo),weakest_integer_matrix_columns:weak};
    }
    const measures=[...report.common_three_measures,...['1','3','7'].map(i=>report.trials[i].terminal_measure)].map(m=>m.map(interval));
    const names=['shared_0','shared_315','shared_327','end_1','end_3','end_7'],out={};
    for(let b=1;b<names.length;b++)for(let a=0;a<b;a++)
        out[names[a]+'__'+names[b]]=pair(measures[a],measures[b]);
    return out;
}

if (require.main === module) {
    const fs=require('node:fs');
    if (process.argv.length !== 3) throw Error('Pass the joined-torus JSON report as the sole argument');
    const report=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
    console.log(JSON.stringify(compareUnmarkedPeriods(report),null,2));
}
module.exports={compareUnmarkedPeriods};
