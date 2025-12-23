// subiectul_04.cpp : This file contains the 'main' function. Program execution begins and ends there.
//

#include <iostream>
#include <fstream>
using namespace std;

ifstream f("atestat.in");
ofstream g("atestat.out");
int n, v[30];

bool cifre_pare(int x)
{
    do
    {
        if ((x % 10) % 2) return false;
        x /= 10;
    } while (x);
    return true;
}

int main()
{
    // citim datele
    f >> n;
    for (int i = 0; i < n; i++) f >> v[i];
    // a)
    for (int i = 0; i < n; i++)
        if (v[i] % 2) cout << v[i] << " ";
    cout << "\n";
    // b)
    bool ok = false;
    for (int i = 0; i < n; i++)
        if (cifre_pare(v[i]))
        {
            cout << v[i] << " ";
            ok = true;
        }
    if (!ok) cout << "Nu exista";
    // c)
    int m = v[0], f[10] = { 0 };
    do
    {
        if (m % 10) f[m % 10]++;
        m /= 10;
    } while (m);
    int p = 0, q = 0;
    for (int i = 9; i > 0; i--) 
        if(f[i]) p = p * 10 + i;
    for (int i = 0; i < 10; i++) 
        if(f[i]) q = q * 10 + i;
    g << p << " " << q << "\n";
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
