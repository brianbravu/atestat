// subiectul_19.cpp : This file contains the 'main' function. Program execution begins and ends there.
//

#include <iostream>
#include <fstream>
#include <cstring>
using namespace std;
ifstream fin("atestat.in");
ofstream fout("atestat.out");
int main()
{
    char s[51];
    fin.get(s, 51);
    //a)
    char s1[51];
    strcpy_s(s1, s);
    _strupr_s(s1);
    cout << s1 << endl;
    //b)
    strcpy_s(s1, s);
    char seps[] = " ,\t\n";
    char* token1 = NULL;
    char* next_token1 = NULL;
    for (token1 = strtok_s(s1, seps, &next_token1); token1; token1 = strtok_s(NULL, seps, &next_token1))
        cout << token1;
    cout << endl;
    //c)
    char* next_token2 = NULL;
    char *token2 = strtok_s(s, seps, &next_token2);//primul cuvant
    int n = strlen(token2);//lungimea
    for (int i = 0; i < (n + 1) / 2; i++)
    {
        for (int j = 0; j < i; j++)//afisez i spatii
            fout << " ";
        for (int j = i; j < n - i; j++)
            fout << token2[j];
        fout << endl;
    }
    fout.close();
    return 0;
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
