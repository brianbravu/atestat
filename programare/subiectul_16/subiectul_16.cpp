// subiectul_16.cpp : This file contains the 'main' function. Program execution begins and ends there.
//

#include <iostream>
#include <fstream>
using namespace std;

ifstream f("atestat.in");
ofstream g("atestat.out");
char s[127];

int main()
{
    //cit dat
    f.getline(s, 127);
    //a)
    char t[255] = ""; strcpy_s(t, s); _strupr_s(t);
    cout << t << "\n";
    //b)
    int c = 0;
    for (int i = 0; i < strlen(t); i++)
        if (strchr("AEIOU", t[i])) c++;
    cout << c << "\n";
    //c)
    int d = 0;
    char seps[] = " ,\t\n";
    char* token1 = NULL;
    char* next_token1 = NULL;
    token1 = strtok_s(s, seps, &next_token1);
    while ((token1 != NULL))
    {
        if (token1[0] == 'a') d++;
        token1 = strtok_s(NULL, seps, &next_token1);
    }
    g << d << "\n";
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
