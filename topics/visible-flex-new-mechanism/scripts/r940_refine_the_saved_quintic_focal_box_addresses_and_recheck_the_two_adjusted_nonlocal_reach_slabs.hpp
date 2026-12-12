#include <tuple>
int main(int argc,char**argv){
    if(argc!=6)return 2;setup();is_chart=false;
    const long long dn=stoll(argv[1]),dd=stoll(argv[2]),num=stoll(argv[3]),den=stoll(argv[4]);
    const bool pairs=stoi(argv[5])!=0;
    if(!(dn>0&&dd>0&&num>=den&&den>0&&dn<(1LL<<50)&&dd<(1LL<<50)&&num<(1LL<<50)))return 3;
    r=(I(double(dn))*I(double(den)))/(I(double(dd))*I(10)*I(double(num)));
    radius_upper=r.h;path_limit=(PI*r).l;
    ifstream f("specific-old-focal-addresses.txt");map<int,vector<tuple<int,int,long long>>> rows;
    int t,ix,level;long long addr;
    while(f>>t>>ix>>level>>addr){
        if((t!=430&&t!=431)||ix<0||ix>=n*m||level<0||level>16||addr<0)return 4;
        rows[t].emplace_back(ix,level,addr);
    }
    if(rows.size()!=2)return 5;
    if(pairs)unresolved.open("world/new-core-two-foot-left.txt");
    else frem.open("world/new-core-subbox-left.txt");
    for(const auto& each:rows){
        t=each.first;early=loadphase(t);late=loadphase(t+1);
        if(!pairs){
            fvisit=fastpass=affpass=fleft=0;
            for(const auto &de:each.second){
                tie(ix,level,addr)=de;int route[17]={};
                for(int j=level-1;j>=0;j--){route[j]=int(addr%8);addr/=8;if(route[j]>5)return 6;}
                if(addr!=0)return 7;
                Net q=net(early[ix],late[ix]);
                for(int j=0;j<level;j++){Net a,b;bisect(q,a,b,route[j]/2);q=route[j]%2?b:a;}
                int depth[3]={0,0,0},fuel=0;stablechase(q,depth,t,ix,0,0,fuel);
            }
            cout<<"focused "<<t<<" "<<each.second.size()<<" "<<fvisit<<" "<<fleft<<endl;
        }else{
            hier.clear();tiles.resize(n*m);visit=big=disjoint=station=near=finevis=openpairs=bypath=0;fill_n(deep,5,0);
            for(int i=0;i<n*m;i++)tiles[i]=spatial(early[i],late[i]);
            spline_path_bounds::table(early,late);window_table();hierarchy(0,0,n,m);search_pair(0,0,t);
            cout<<"rechecked "<<t<<" "<<visit<<" "<<openpairs<<endl;
        }
    }
}
