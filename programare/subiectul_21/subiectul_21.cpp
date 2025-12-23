// subiectul_21.cpp : This file contains the 'main' function. Program execution begins and ends there.
//

#include <iostream>
#include <fstream>
using namespace std;

ifstream f("atestat.in");
ofstream g("atestat.out");
char s[127];

bool palindrom(char* v)
{
    int x = strlen(v);
    for (int i = 0; i <= x / 2; i++)
        if (v[i] != v[x - i - 1]) return false;
    return true;
}

int main()
{
    // Citim datele din fisier
    f.getline(s, 127);
    // A)
    char t[127] = ""; strcpy_s(t, s); _strlwr_s(t);
    cout << t << "\n";
    // B)
    for (int i = 0; s[i]; i++)
        if (s[i] == ' ')
            for (int j = i; j < strlen(s); j++) s[j] = s[j + 1];
    cout << s << "\n";
    // C)
    char seps[] = " ,\t\n";
    char* token1 = NULL;
    char* next_token1 = NULL;
    token1 = strtok_s(t, seps, &next_token1);
    while ((token1 != NULL))
    {
        if (palindrom(token1)) g << token1 << " ";
        token1 = strtok_s(NULL, seps, &next_token1);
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
