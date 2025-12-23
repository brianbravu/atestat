// subiectul_01.cpp : This file contains the 'main' function. Program execution begins and ends there.
//

#include <iostream>
#include <fstream>
using namespace std;

ifstream f("atestat.in");
ofstream g("atestat.out");
int n, v[15];

void citire_date()
{
    f >> n;
    for (int i = 0; i < n; i++) f >> v[i];
}

int oglindit(int x)
{
    int ogl = 0;
    do
    {
        ogl = ogl * 10 + x % 10;
        x /= 10;
    } while (x);
    return ogl;
}

bool palindrom(int x)
{
    return x == oglindit(x);
}

int numarul_divizorilor_proprii(int x)
{
    int k = 0;
    for (int j = 2; j <= x / 2; j++)
        if (!(x % j)) k++;
    return k;
}

void a()
{
    for (int i = 0; i < n; i++)
        if (palindrom(v[i])) cout << v[i] << ' ';
    cout << '\n';
}

void b()
{
    for (int i = 0; i < n; i++)
        cout << numarul_divizorilor_proprii(v[i]) << ' ';
    cout << '\n';
}

void c()
{
    for (int i = 0; i < n; i++)
        if (v[i] % 2) g << v[i] << ' ';
    g << '\n';
}

int main()
{
    citire_date();
    a();
    b();
    c();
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
