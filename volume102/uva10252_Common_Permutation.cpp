//Common Permutation
#include <bits/stdc++.h>
using namespace std;
int main()
{
    string s1,s2,s;
    while(getline(cin,s1),getline(cin,s2))
    {   
        if(s1==" "||s2==" ") {
            cout<<" "<<endl;
            continue;}
        //兩字串排序後取交集，重複的字母會依兩邊較少的次數保留，結果也已照字母順序排列
        sort(s1.begin(),s1.end());
        sort(s2.begin(),s2.end());
        set_intersection(s1.begin(),s1.end(),s2.begin(),s2.end(),back_inserter(s));
        cout<<s<<endl;
        s1.clear(),s2.clear(),s.clear();
    }
    return 0;
}