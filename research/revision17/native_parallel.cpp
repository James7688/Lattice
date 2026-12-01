// Exact centered disk counts, with widened arithmetic and corrected square roots.
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <iostream>
#include <random>
#include <stdexcept>
#include <thread>
#include <vector>
#include <boost/multiprecision/cpp_int.hpp>
using Wide=boost::multiprecision::int256_t;
using I=__int128_t;
using Clock=std::chrono::steady_clock;
std::string decimal(I n){if(!n)return "0";std::string s;while(n){s.push_back('0'+int(n%10));n/=10;}std::reverse(s.begin(),s.end());return s;}
std::string decimal(Wide n){return n.str();}
template<class T> T root(T n){if(n<0)throw std::runtime_error("negative root");T y=static_cast<T>(sqrtl(static_cast<long double>(n)));while(y*y>n)--y;while((y+1)*(y+1)<=n)++y;return y;}
template<class T> T fdiv(T a,T b){T q=a/b;if(a%b<0)--q;return q;}
template<class T> T floor_sum(T n,T m,T a,T b){T s=0;for(;;){T q=fdiv(a,m);a-=q*m;s+=q*n*(n-1)/2;q=fdiv(b,m);b-=q*m;s+=q*n;T z=a*n+b;if(z<m)return s;n=z/m;b=z%m;std::swap(m,a);}}
template<class T> struct Disk{
 T r,R,d,L;
 explicit Disk(long long radius):r(radius),R(r*r),d(root<T>(R/2)),L(1){while((L+1)*(L+1)*(L+1)<=r)++L;}
 T scaled(T x)const{return root<T>((R-x*x)*R);}
 T block(T a,T b)const{if(a==b)return root<T>(R-a*a);T h=b-a,A=scaled(a),B=scaled(b),m=r*h;T lo=floor_sum<T>(h+1,m,B-A,A*h),hi=floor_sum<T>(h+1,m,B-A,(A+1+h*h)*h);if(lo==hi)return lo;T mid=(a+b)/2;return block(a,mid)+block(mid+1,b);}
 T count(int threads)const{if(!r)return 1;long long blocks=static_cast<long long>((d+L-1)/L);std::vector<T>s(threads,0);std::vector<std::thread>w;auto work=[&](int t){T sum=0;for(long long j=blocks*t/threads;j<blocks*(t+1)/threads;++j){T a=1+T(j)*L,b=a+L-1;if(b>d)b=d;sum+=block(a,b);}s[t]=sum;};for(int t=1;t<threads;++t)w.emplace_back(work,t);work(0);for(auto&t:w)t.join();T total=0;for(T v:s)total+=v;return 1+4*r+4*d+8*(total-d*(d+1)/2);}
};
template<class T> struct Vec{T x,y;};
template<class T> Vec<T> add(Vec<T>u,Vec<T>v,T k){return {u.x+k*v.x,u.y+k*v.y};}
template<class T> Vec<T> edge(Vec<T>p,T r){auto inside=[&](Vec<T>v){T x=p.x+v.x,y=p.y-v.y;return x*x+y*y<=r*r;};Vec<T>u{1,0},v{0,1},best{0,0};bool found=false;if(inside(u))return u;for(int i=0;i<128;++i){T x=p.x+u.x,y=p.y-u.y,dx=v.x,dy=-v.y,a=dx*dx+dy*dy,b=x*dx+y*dy,c=x*x+y*y-r*r,disc=b*b-a*c;if(disc<0)break;T rt=root<T>(disc),hi=fdiv<T>(-b+rt,a);if(hi<0)break;T lo=fdiv<T>(-b-rt-(rt*rt!=disc),a);if(lo<0)lo=0;T k=i%2?hi:lo;Vec<T> candidate;if(i%2){if(k==0)break;candidate=add(u,v,k);}else{candidate=add<T>(u,v,k+1);if(k>0&&inside(add(u,v,k)))candidate=add(u,v,k);}if(inside(candidate)&&(!found||candidate.y*best.x<best.y*candidate.x)){best=candidate;found=true;}if(k==0&&i>0)break;auto next=add(u,v,k);u=v;v=next;}if(!found)throw std::runtime_error("no hull edge");return best;}
template<class T> T gcd(T a,T b){while(b){T q=a%b;a=b;b=q;}return a;}
// Exact support point for primitive normals (1,2), (1,1), (2,1).
// Select the rightmost feasible lattice point on the outermost support line.
template<class T> Vec<T> support(T r,T a,T b){
    T A=a*a+b*b, k=root<T>(A*r*r);
    for(;k>=0;--k){
        T x=a==1?k:0,y=a==1?0:k;
        T B=b*x-a*y,C=x*x+y*y-r*r,D=B*B-A*C;
        if(D<0)continue;
        T t=fdiv<T>(-B+root<T>(D),A), cap=fdiv<T>(y,a);
        if(t>cap)t=cap;
        T u=x+b*t,v=y-a*t;
        if(u>=0&&v>=0&&u*u+v*v<=r*r)return {u,v};
    }
    throw std::runtime_error("support failure");
}
template<class T> struct Arc {T area2=0,boundary=0;};
template<class T> Arc<T> arc(T r,Vec<T> p,Vec<T> stop){
    Arc<T> result;
    while(p.x!=stop.x||p.y!=stop.y){
        auto v=edge(p,r);
        T a=v.x*v.x+v.y*v.y,b=p.x*v.x-p.y*v.y,c=p.x*p.x+p.y*p.y-r*r;
        T k=fdiv<T>(-b+root<T>(b*b-a*c),a);
        if(k<1)throw std::runtime_error("edge length");
        Vec<T> q{p.x+k*v.x,p.y-k*v.y};
        if(q.x>stop.x||q.y<stop.y)throw std::runtime_error("arc escape");
        result.area2+=p.y*q.x-p.x*q.y;
        result.boundary+=gcd<T>(q.x-p.x,p.y-q.y);p=q;
    }
    return result;
}
template<class T> T hull(long long radius,int threads=1){
    T r=radius;if(!r)return 1;
    if(threads==1){auto s=arc<T>(r,{0,r},{r,0});return 2*s.area2+2*s.boundary+1;}
    std::array<Vec<T>,5> pts{{{0,r},support<T>(r,1,2),support<T>(r,1,1),support<T>(r,2,1),{r,0}}};
    std::array<Arc<T>,4> results;
    std::array<std::thread,3> workers;
    for(int j=1;j<4;++j)workers[j-1]=std::thread([&,j]{results[j]=arc<T>(r,pts[j],pts[j+1]);});
    results[0]=arc<T>(r,pts[0],pts[1]);for(auto& w:workers)w.join();
    T a=0,b=0;for(auto s:results){a+=s.area2;b+=s.boundary;}
    return 2*a+2*b+1;
}
template<class T> T reference(long long r){T R=T(r)*r,s=0;for(long long x=1;x<=r;++x)s+=root<T>(R-T(x)*x);return 1+T(4)*r+4*s;}
template<class T> void benchmark(long long r,int trials){std::mt19937 rng(20261201);std::array<int,4>order{0,1,2,3};T expected=-1;for(int t=-1;t<trials;++t){std::shuffle(order.begin(),order.end(),rng);for(int m:order){auto start=Clock::now();T value=m==0?hull<T>(r,1):m==3?hull<T>(r,4):Disk<T>(r).count(m==1?1:4);double sec=std::chrono::duration<double>(Clock::now()-start).count();if(expected==-1)expected=value;if(value!=expected)throw std::runtime_error("count mismatch");if(t>=0)std::cout<<r<<','<<t<<','<<m<<','<<sec<<','<<decimal(value)<<std::endl;}}}
int main(int argc,char**argv){if(argc==1){for(int r=0;r<=1000;++r){auto n=reference<I>(r);if(hull<I>(r)!=n||hull<I>(r,4)!=n||Disk<I>(r).count(1)!=n||hull<Wide>(r)!=n||Disk<Wide>(r).count(1)!=n)throw std::runtime_error("validation mismatch");}std::cout<<"1001 radii matched reference in both integer widths\n";return 0;}long long r=std::stoll(argv[1]);int trials=argc>2?std::stoi(argv[2]):10;if(r<0||r>10000000000LL||trials<1)return 2;if(r<=1000000000LL)benchmark<I>(r,trials);else benchmark<Wide>(r,trials);}
