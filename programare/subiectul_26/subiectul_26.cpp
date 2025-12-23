// subiectul_26.cpp : This file contains the 'main' function. Program execution begins and ends there.
//

#include <iostream>
#include <fstream>
using namespace std;
ifstream fin("atestat.in");
ofstream fout("atestat.out");
int main()
{
    int a[10][10] = {}, n, i, j;
    fin >> n;
    while (fin >> i >> j)
        a[i][j] = 1;
    fin.close();
    //a)
    for (i = 1; i <= n; i++)
    {
        for (j = 1; j <= n; j++)
            cout << a[i][j] << " ";
        cout << endl;
    }
    //b)
    int grad_i = 0, grad_e = 0;
    int v;
    cout << "v="; cin >> v;
    for (i = 1; i <= n; i++)//i este linie si coloana
    {
        grad_i += a[i][v];//suma pe coloana v
        grad_e += a[v][i];//suma pe coloana i
    }
    cout << grad_i << " " << grad_e << endl;
    //c)
    for (i = 1; i <= n; i++)
        if (a[v][i] == 1)
            for (j = 1; j <= n; j++)
                if (a[i][j] == 1)
                    fout << v << " " << i << " " << j << endl;
    fout.close();
    return 0;
}

// Run program: Ctrl + F5 or Debug > Start Without Debugging menu
// Debug program: F5 or Debug > Start Debugging menu

// Tips for Getting Started: 
//   1. Use the Solution Explorer window to add/manage files
//   2. Use the Team Explorer window to connect to source control
//   3. Use the Output window to see build output and other messages
//   4. Use the Error List window to view errors
//   5. Go to Project > Add New Item to create new code files, or Project > Add Existing Item to add existing code files to the project
//   6. In the future, to open this project again, go to File > Open > Project and select the .sln file
