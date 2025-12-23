// subiectul_09.cpp : This file contains the 'main' function. Program execution begins and ends there.
//

#include <iostream>
#include <fstream>
#include <cmath>
using namespace std;

ifstream f("atestat.in");
ofstream g("atestat.out");
int n, A[20][20];

bool este_prim(int x)
{
    for (int i = 2; i <= x / 2; i++)
        if (!(x % i)) return false;
    return true;
}

int main()
{
    // Citim datele din fisier
    f >> n;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) f >> A[i][j];
    // A)
    for (int i = 0; i < n; i++)
    {
        for (int j = 0; j < n; j++) cout << A[i][j] << " ";
        cout << "\n";
    }
    // B)
    int k; cout << "k="; cin >> k;
    for (int i = 0; i < n; i++) A[i][n - i - 1] = k;
    for (int i = 0; i < n; i++)
    {
        for (int j = 0; j < n; j++) cout << A[i][j] << " ";
        cout << "\n";
    }
    // C)
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            if (este_prim(A[i][j])) g << A[i][j] << " ";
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
