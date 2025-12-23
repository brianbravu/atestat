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
    bool ok=true;
    cout<<"v = ";cin>>x;
    while(x)
    {
        cin>>y;
        if(y)
            if(!A[x][y]) ok=false;
        x=y;
    }
    cout<<(ok?"DA\n":"NU\n");
    //c)
    int v;cout<<"v = ";cin>>v;
    for(int j=1;j<=n;j++)
        if(A[v][j]) g<<j<<" ";
    g<<endl;
    return 0;
}
