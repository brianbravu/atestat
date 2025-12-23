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
    while(f>>x>>y) A[x][y]=A[y][x]=1;
    //a)
    for(int i=1;i<=n;i++)
    {
        for(int j=1;j<=n;j++) cout<<A[i][j]<<" ";
        cout<<endl;
    }
    //b)
    int grad_max=0;
    for(int i=1;i<=n;i++)
    {
        for(int j=1;j<=n;j++) A[i][0]+=A[i][j];
        if(grad_max<A[i][0]) grad_max=A[i][0];
    }
    for(int i=1;i<=n;i++)
        if(A[i][0]==grad_max) cout<<i<<" ";
    cout<<endl;
    //c)
    int v;cout<<"v = ";cin>>v;
    for(int i=1;i<=n;i++) A[i][v]=A[v][i]=0;
    for(int i=1;i<=n;i++)
    {
        for(int j=1;j<=n;j++) g<<A[i][j]<<" ";
        g<<endl;
    }
    return 0;
}
