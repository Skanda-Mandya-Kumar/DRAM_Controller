#include <iostream>
#include <algorithm>
#include <optional>
#include <utility>
class Bank{std::optional<int> row;int free=0;public:std::pair<int,bool> request(int r,int arrival){bool hit=row&&*row==r;int delay=14+(hit?0:14+(row?14:0));free=std::max(arrival,free)+delay;row=r;return {free,hit};}};
int main(){Bank b;for(auto [r,a]:{std::pair<int,int>{0,0},{0,10},{1,20}}){auto [end,hit]=b.request(r,a);std::cout<<end<<' '<<hit<<'\n';}}
