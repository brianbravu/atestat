// subiectul_02.cpp : This file contains the 'main' function. Program execution begins and ends there.
//

#include <iostream>
#include <fstream>
using namespace std;

ifstream f("atestat.in");
ofstream g("atestat.out");
int n, v[30];

bool prim(int x)
{
    if (!x || x == 1) return false;
    for (int j = 2; j <= x / 2; j++)
        if (!(x % j)) return false;
    return true;
}

int suma_cifrelor(int x)
{
    int s = 0;
    do
    {
        s += x % 10;
        x /= 10;
    } while (x);
    return s;
}

int main()
{
    f >> n;
    for (int i = 0; i < n; i++) f >> v[i];
    // a)
    for (int i = 0; i < n; i++)
        if (prim(v[i])) cout << v[i] << ' ';
    cout << '\n';
    // b)
    int max_par = -1, min_impar = 10000;
    for (int i = 0; i < n; i++)
        if (max_par < v[i] && !(v[i] % 2)) max_par = v[i];
        else if (min_impar > v[i] && v[i] % 2) min_impar = v[i];
    cout << max_par << ' ' << min_impar << '\n';
    // c)
    int k = 0;
    for (int i = 3; true; i += 2)
    {
        if (k == 2) break;
        if (prim(i) && suma_cifrelor(i) == min_impar)
        {
            g << i << ' ';
            k++;
        }
    }
    g << '\n';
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
