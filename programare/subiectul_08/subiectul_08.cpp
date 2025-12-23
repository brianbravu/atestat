// subiectul_08.cpp : This file contains the 'main' function. Program execution begins and ends there.
//

#include <iostream>
#include <fstream>
using namespace std;

ifstream f("atestat.in");
ofstream g("atestat.out");
int n, v[30];

bool cautare_binara(int st, int dr, int x)
{
    int poz = n;
    while (st<=dr)
    {
        int m = (st + dr) / 2;
        if (v[m] <= x)
        {
            poz = m;
            dr = m - 1;
        }
        else st = m + 1;
    }
    return v[poz] == x;
}

int main()
{
    // Citim datele din fisier
    f >> n;
    for (int i = 0; i < n; i++) f >> v[i];
    // A)
    for (int i = n - 1; i > -1; i--) cout << v[i] << " ";
    cout << "\n";
    // B)
    int x; cout << "x="; cin >> x;
    cout << (cautare_binara(0, n - 1, x) ? "DA" : "NU") << "\n";
    // C)
    int s = 0;
    for (int i = 0; i < n; i++)
        if (v[i] > 0) s += v[i];
    g << s << "\n";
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
