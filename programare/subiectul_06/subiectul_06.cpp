// subiectul_06.cpp : This file contains the 'main' function. Program execution begins and ends there.
//

#include <iostream>
#include <fstream>
#include <iomanip>
#include <algorithm>
using namespace std;

ifstream f("atestat.in");
ofstream g("atestat.out");
int n;
float v[30];

int main()
{
    //cit dat
    f >> n;
    for (int i = 0; i < n; i++) f >> v[i];
    //a
    for (int i = 0; i < n; i++) cout << v[i] << " ";
    cout << "\n";
    //b
    float s = 0;
    int m = 0;
    for (int i = 0; i < n; i++)
        if (v[i] < 0)
        {
            m++;
            s += v[i];
        }
    if (!m) cout << 0;
    else cout << setprecision(4) << s / m;
    cout << "\n";
    //c
    int p1, p2;
    cout << "p1="; cin >> p1;
    cout << "p2="; cin >> p2;
    sort(v + p1 - 1, v + p2);
    for (int i = 0; i < n; i++) g << v[i] << " ";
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
