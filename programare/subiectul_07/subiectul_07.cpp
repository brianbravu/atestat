// subiectul_07.cpp : This file contains the 'main' function. Program execution begins and ends there.
//

#include <iostream>
#include <fstream>
using namespace std;

ifstream f("atestat.in");
ofstream g("atestat.out");
int n, v[30];

int numar_cifre(int x)
{
    int c = 0;
    do
    {
        if (x % 10 >= 0) c++;
        x /= 10;
    } while (x);
    return c;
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
    for (int i = 0; i < n; i++) cout << numar_cifre(v[i]) << " ";
    cout << "\n";
    // C)
    int s = 0;
    for (int i = 0; i < n; i++)
        if (v[i] % 2) s += v[i];
    g << s << " ";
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
