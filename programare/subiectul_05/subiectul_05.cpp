// subiectul_05.cpp : This file contains the 'main' function. Program execution begins and ends there.
//

#include <iostream>
#include <fstream>
using namespace std;

ifstream f("atestat.in");
ofstream g("atestat.out");
int n, v[30];

bool cifre_impare(int x)
{
    do
    {
        if (!((x % 10) % 2)) return false;
        x /= 10;
    } while (x);
    return true;
}

bool prim(int x)
{
    if (!x || x == 1) return false;
    for (int j = 2; j <= x / 2; j++)
        if (!(x % j)) return false;
    return true;
}

int main()
{
    // Citim datele din fisier
    f >> n;
    for (int i = 0; i < n; i++) f >> v[i];
    // A)
    for (int i = 0; i < n; i++)
        if (!(v[i] % 2)) cout << v[i] << " ";
    cout << "\n";
    // B)
    for (int i = 0; i < n; i++)
        if (cifre_impare(v[i])) cout << v[i] << " ";
    cout << "\n";
    // C)
    int k; cout << "k="; cin >> k;
    for (int i = 0; i < n; i++)
    {
        int m = 0;
        for (int l = 2; l <= v[i] / 2; l++)
            if (!(v[i] % l) && prim(l)) m++;
        if (m == k) g << v[i] << " ";
    }
    g << "\n";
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
