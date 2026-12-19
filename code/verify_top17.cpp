// c++ -O3 -std=c++17 verify_top17.cpp -o verify_top17 && ./verify_top17
// Independent finite step for n=9. See ../notes/TOP17.md and ../notes/SWEEP17.md.
#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>
using namespace std;

constexpr int P = 17, T = 170, F = 1598, N = T+F;
using Top = bitset<T>;
using Five = bitset<F>;
using List = vector<int>;
vector<string> words;
uint32_t edge[N][N];  // bit d if i sends to j at tick d in the chart [0,16]
Top graph7[T];
Five graph5[F], mixed[T][T];
array<array<int,F>,68> color;
long long cliques, reps, viable, hard;
bool exhaustive;

void check(bool ok) {
    if (!ok) throw runtime_error("verification failed");
}

bool legal(char a, char b) {
    return (a=='*') != (b=='*') || (a=='1' && b=='0');
}
int sign(const string& w, int t) {
    if (w[t%P]=='*') ++t;
    return (w[t%P]-'0') ^ (t%2);
}
bool flip(const string& w, int t) {
    return sign(w,t+P-1) != sign(w,t+P);
}
void generate(int grade, string w="") {
    if (w.size()==P) {
        if (!legal(w.back(),w.front())) return;
        int r=0;
        for (int t=0;t<P;++t) r+=flip(w,t);
        if (r==grade) words.push_back(w);
        return;
    }
    for (char a : string("10*"))
        if (w.empty() || legal(w.back(),a)) generate(grade,w+a);
}

void pairs() {
    for (int i=0;i<N;++i) for (int j=0;j<N;++j) {
        const auto &x=words[i], &y=words[j];
        // For i to send, i starts below j. It lies above j from d onward.
        int lo=0, hi=P-1;
        for (int t=0;t<P;++t) if ((x[t]=='*') != (y[t]=='*')) {
            bool above = (x[t]=='*') != (t%2==1);
            if (above) hi=min(hi,t);
            else lo=max(lo,t+1);
        }
        for (int d=lo;d<=hi;++d)
            if (x[d]!='*' && y[d]!='*' && sign(x,d)==1 && sign(y,d)==0)
                edge[i][j]|=1u<<d;
    }
    for (int i=0;i<T;++i) for (int j=0;j<T;++j)
        graph7[i][j] = edge[i][j] || edge[j][i];
    for (int i=0;i<F;++i) for (int j=0;j<F;++j)
        graph5[i][j] = edge[i+T][j+T] || edge[j+T][i+T];
}

// If the short edges are in increasing order, the outer edge must lie
// between their values. Choosing the smallest and largest allowed values
// only enlarges the range. Also consider the other inequality.
int low[1<<P], high[1<<P];
bool increasing(uint32_t a, uint32_t b, uint32_t c) {
    return a && b && low[a]+2<=high[b] && (c & ((2u<<high[b])-(1u<<low[a])));
}
bool ordered(int i, int j, int k) {
    auto a=edge[i][j], b=edge[j][k], c=edge[i][k];
    return increasing(a,b,c) || increasing(b,a,c);
}
bool triangle(int i, int j, int k) {
    return ordered(i,j,k) || ordered(j,k,i) || ordered(k,i,j)
        || ordered(i,k,j) || ordered(k,j,i) || ordered(j,i,k);
}
void triples() {
    for (int v=1;v<(1<<P);++v) {
        for (int d=0;d<P;++d) if ((v>>d)&1) high[v]=d;
        while (!((v>>low[v])&1)) ++low[v];
    }
    for (int i=0;i<T;++i) for (int j=0;j<i;++j)
        for (int k=0;k<F;++k) mixed[i][j][k]=triangle(i,j,T+k);
}

// Each color class is directly checked, so construction of the candidate
// partitions does not require a theorem on the signs of a lift.
void partitions() {
    for (int t=0;t<P;++t) for (int h=0;h<4;++h) {
        auto &row=color[4*t+h];
        map<int,int> ids;
        for (int i=0;i<F;++i) {
            const auto &w=words[T+i];
            int c=sign(w,t), d=(h>>c)&1;
            bool j=flip(w,t+d);
            int u=t+(d^j), key=2*c+j;
            check(!flip(w,u));
            for (int k=1;k<P;k+=2)
                key=2*key+(flip(w,u+k)||flip(w,u+k+1));
            row[i]=ids.emplace(key,int(ids.size())).first->second;
            for (int a=0;a<i;++a) if (row[a]==row[i]) check(!graph5[i][a]);
        }
        check(ids.size()==182);
    }
}

int used(const List& s, int r) {
    bool seen[182]={};
    int n=0;
    for (int i:s) if (!seen[color[r][i]]) {
        seen[color[r][i]]=true;
        ++n;
    }
    return n;
}
bool peel(List s) {
    vector<pair<int,int>> order;
    for (int r=0;r<68;++r) {
        int n=used(s,r);
        if (n<148) return true;
        order.emplace_back(n,r);
    }
    ++hard;
    sort(order.begin(),order.end());
    List q;
    while (true) {
        size_t before=s.size();
        for (size_t a=0;a<s.size();) {
            int v=s[a];
            q.clear();
            for (int j:s) if (v==j || graph5[v][j]) q.push_back(j);
            bool erase=false;
            for (auto entry:order) if (used(q,entry.second)<148) {
                erase=true;
                break;
            }
            if (erase) {
                s[a]=s.back();
                s.pop_back();
            } else ++a;
        }
        if (s.size()<148) return true;
        if (s.size()==before) return false;
    }
}

// Rotate by two ticks. In the full 34-tick system directed labels simply
// increase by two, with an antipodal label encoding a reversed edge.
int rot[N];
void symmetry() {
    for (int i=0;i<N;++i) {
        string w=words[i].substr(P-2)+words[i].substr(0,P-2);
        rot[i]=int(find(words.begin(),words.end(),w)-words.begin());
        check(rot[i]<N && (i<T)==(rot[i]<T));
    }
    for (int i=0;i<N;++i) for (int j=0;j<N;++j) {
        uint32_t translated=((edge[i][j]<<2)&((1u<<P)-1)) | (edge[j][i]>>(P-2));
        check(translated==edge[rot[i]][rot[j]]);
    }
}

void visit(List a) {
    ++cliques;
    Top extra;
    extra.set();
    for (int i:a) extra &= graph7[i];
    check(extra.none());  // no 24-clique
    sort(a.begin(),a.end());
    List b=a;
    for (int s=1;!exhaustive && s<P;++s) {
        for (int &i:b) i=rot[i];
        sort(b.begin(),b.end());
        if (b<a) return;
    }
    ++reps;
    Five pool;
    pool.set();
    for (int i:a) for (int j:a) if (j<i) {
        for (int k:a) if (k<j && !triangle(i,j,k)) return;
        pool &= mixed[i][j];
    }
    ++viable;
    List s;
    for (int i=0;i<F;++i) if (pool[i]) s.push_back(i);
    check(peel(s));
}

// A clique with at least "need" further vertices must use some vertex
// outside any union of "need-1" independent sets. Branch on its first
// such vertex and exclude that choice from all subsequent branches.
void enumerate(List& chosen, const List& pool) {
    if (chosen.size()==23) { visit(chosen); return; }
    int need=23-int(chosen.size());
    if (int(pool.size())<need) return;
    Top blocked[22], excluded;
    int candidates[T], count=0;
    for (int i:pool) {
        int c=0;
        while (c<need-1 && blocked[c][i]) ++c;
        if (c<need-1) blocked[c] |= graph7[i];
        else candidates[count++]=i;
    }
    List next;
    while (count) {
        int i=candidates[--count];
        excluded.set(i);
        next.clear();
        for (int j:pool) if (graph7[i][j] && !excluded[j]) next.push_back(j);
        chosen.push_back(i);
        enumerate(chosen,next);
        chosen.pop_back();
    }
}

int main(int argc, char** argv) {
    exhaustive = argc==2 && string(argv[1])=="--all";
    check(argc==1 || exhaustive);
    generate(7);
    check(words.size()==T);
    generate(5);
    check(words.size()==N);
    pairs();
    if (!exhaustive) symmetry();
    triples();
    partitions();
    List chosen;
    List pool;
    for (int i=0;i<T;++i) pool.push_back(i);
    stable_sort(pool.begin(),pool.end(),[](int i,int j){
        return graph7[i].count()>graph7[j].count();
    });
    enumerate(chosen,pool);
    cout << cliques << " labeled 23-cliques, " << reps << " tested for triples\n"
         << viable << " pass the triple test, " << hard << " need neighborhood deletion\n";
    check(cliques==1823029 && reps==(exhaustive ? cliques : 107237));
    cout << "At most 23 grade-seven copies. With 23, at most 147 grade-five copies.\n";
}
