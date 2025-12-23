// subiectul_10.cpp : This file contains the 'main' function. Program execution begins and ends there.
//

#include <iostream>
#include <fstream>
using namespace std;

ifstream f("atestat.in");
ofstream g("atestat.out");
int n, m, A[20][20], k;

int main()
{
    // Citim datele din fisier
    f >> m >> n;
    for (int i = 0; i < m; i++)
        for (int j = 0; j < n; j++) f >> A[i][j];
    f >> k;
    // A)
    for (int i = 0; i < m; i++)
    {
        for (int j = 0; j < n; j++) cout << A[i][j] << " ";
        cout << "\n";
    }
    // B)
    int l;
    for (int i = 0; i < m; i++)
    {
        l = 0;
        for (int j = 0; j < n; j++)
            if (!A[i][j]) l++;
        if (l == k) cout << i + 1 << " ";
    }
    cout << "\n";
    // C)
    int c; cout << "c="; cin >> c;
    for (int i = 0; i < m; i++)
        if (A[i][c - 1] % 2) g << A[i][c - 1] << " ";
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
