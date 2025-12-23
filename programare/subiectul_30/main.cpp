#include <iostream>
#include <fstream>
using namespace std;
ifstream f("atestat.in");
ofstream g("atestat.out");
int n,A[10][10];
int main()
{
    //citire date
    int x,y;
    f>>n;
    while(f>>x>>y) A[x][y]=1;
    //a)
    for(int i=1;i<=n;i++)
    {
        for(int j=1;j<=n;j++) cout<<A[i][j]<<" ";
        cout<<endl;
    }
    //b)
    for(int i=1;i<=n;i++)
        for(int j=1;j<=n;j++) A[i][0]+=A[i][j];
    for(int j=1;j<=n;j++)
        for(int i=1;i<=n;i++) A[0][j]+=A[i][j];
    for(int i=1;i<=n;i++)
        if(A[i][0]==A[0][i]) cout<<i<<" ";
    cout<<endl;
    //c)
    bool ok=true;
    cout<<"v = ";cin>>x;
    while(x)
    {
        cin>>y;
        if(y)
            if(!A[x][y]) ok=false;
        x=y;
    }
    g<<(ok?"DA\n":"NU\n");
    return 0;
}
