// subiectul_25.cpp : This file contains the 'main' function. Program execution begins and ends there.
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
        a[i][j] = a[j][i] = 1;
    fin.close();
    //a)
    for (i = 1; i <= n; i++)
    {
        for (j = 1; j <= n; j++)
            cout << a[i][j] << " ";
        cout << endl;
    }
    //b)
    int v;
    cout << "v="; cin >> v;
    int grad = 0;
    for (i = 1; i <= n; i++)//suma pe linia v sau pe coloana v
        grad += a[i][v];
    cout << grad << endl;
    //c)
    for (i = 1; i <= n; i++)
    {
        for (j = 1; j <= n; j++)
        {
            if (i != j) a[i][j] = 1;
            fout << a[i][j] << " ";
        }
        fout << endl;
    }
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
