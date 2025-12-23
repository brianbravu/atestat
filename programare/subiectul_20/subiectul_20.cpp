// subiectul_20.cpp : This file contains the 'main' function. Program execution begins and ends there.
//

#include <iostream>
#include <fstream>
#include <cstring>
using namespace std;
ifstream fin("atestat.in");
ofstream fout("atestat.out");
bool anagrame(char* p1, char* p2)
{
    char p3[101] = "", p4[101] = "";
    strcpy_s(p3, p1); strcpy_s(p4, p2);
    _strupr_s(p3); _strupr_s(p4);
    if (strlen(p3) != strlen(p4))
        return false;
    for (int i = 0; i < strlen(p3); i++)//fiecare litera din primul cuvant
        if (!strchr(p4, p3[i]))//caracterul p1[i] nu exista in sirul p2
            return false;
    for (int i = 0; i < strlen(p4); i++)//fiecare litera din al doilea cuvant
        if (!strchr(p3, p4[i]))
            return false;
    return true;
}
int main()
{
    char s[101];
    fin.get(s, 101);
    //a)
    char s1[101];
    strcpy_s(s1, s);
    _strupr_s(s1);
    cout << s1 << endl;
    //b)
    strcpy_s(s1, s);
    char* p, * q;
    for (p = strtok_s(s1, " ", &q); p; p = strtok_s(NULL, " ", &q))
        cout << p;
    cout << endl;
    //c)
    char m[101][101]{ "" };
    int i = 0;//linia 0 a matricei s1
    q = NULL;
    for (p = strtok_s(s, " ", &q); p; p = strtok_s(NULL, " ", &q))
    {
        strcpy_s(m[i], p);
        cout << p << endl;
        i++;
    }
    for (int j = 0; j < i - 1; j++)//compar fiecare linie j
        for (int k = j + 1; k < i; k++)//cu toate liniile k, de dupa j
            if (anagrame(m[j], m[k]))
                fout << m[j] << " " << m[k] << endl;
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
