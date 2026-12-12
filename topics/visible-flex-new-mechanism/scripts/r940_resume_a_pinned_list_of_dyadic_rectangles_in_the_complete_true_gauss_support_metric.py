from pathlib import Path
import subprocess
import sharper_supported_initial_cover as first

def compile_remaining_rectangles(count):
    first.compile_source();cpp=Path('exact_joined_metric.cpp').read_text();cpp=first.replace(cpp,'load_normal_terms();terminal_points();','load_normal_terms();')
    a=cpp.index('    ofstream log("world/continuous-joined');b=cpp.index('    return 0;',a)
    cpp=cpp[:a]+r'''
    ifstream roots("remaining-addresses.meta");vector<Tile> pending;vector<pair<int,int>> tiles;int i,j;Tile t;
    while(roots>>i>>j>>t.x0>>t.x1>>t.y0>>t.y1>>t.k0>>t.k1>>t.level>>t.a>>t.b){
    if(i<0||i>=nx||j<0||j>=ny||t.k0<0||t.k0>=t.k1||t.k1>=nt||t.x0<0||t.x0>=t.x1||t.x1>1||t.y0<0||t.y0>=t.y1||t.y1>1||t.a<0||t.a>=t.b||t.b>1)return 8;
    t.level=0;pending.push_back(t);tiles.emplace_back(i,j);
    }
    if(!roots.eof()||pending.size()!=42)return 9;
    vector<Count> rows(pending.size());
    #pragma omp parallel for schedule(dynamic,1) num_threads(3)
    for(int k=0;k<int(pending.size());k++){
    box_power_cache.clear();initial_reference_cache.clear();
    visit(tiles[k].first,tiles[k].second,pending[k],rows[k]);
    }
    ofstream report("world/resumed-tensor-rectangles.txt");
    for(int k=0;k<int(rows.size());k++)report<<k<<" "<<rows[k].visits<<" "<<rows[k].leaves<<" "<<rows[k].left<<"\n";
''' + cpp[b:]
    cpp=first.replace(cpp,'c.visits>=350000','c.visits>=850000')
    cpp=first.replace(cpp,'pending.size()!=42','pending.size()!='+str(int(count)))
    Path('resume_true_tensor.cpp').write_text(cpp)
    subprocess.run(['g++','-O3','-std=c++17','-fopenmp','-ffp-contract=off','-fno-fast-math','resume_true_tensor.cpp','-o','resume_true_tensor'],check=True)

