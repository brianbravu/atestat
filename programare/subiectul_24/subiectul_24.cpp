// subiectul_24.cpp : This file contains the 'main' function. Program execution begins and ends there.
//

#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <algorithm>

std::ifstream f("atestat.in");
std::ofstream g("atestat.out");
std::size_t length;
std::vector<std::string> v;

std::size_t Euclid(std::size_t x, std::size_t y) // Calculates gcd(x, y) throughout Euclid's algorithm
{
	std::size_t r;
	while (y)
	{
		r = x % y;
		x = y;
		y = r;
	}
	return x;
}

int main()
{
	// We read the data from the file
	f >> length;
	std::string s;
	for (size_t i = 0; i < length; i++)
	{
		f >> s;
		v.push_back(s);
	}
	// 1st
	s.assign("");
	for (size_t i = 0; i < length; i++)
	{
		s.append(v[i]);
		s.append(" ");
	}
	std::transform(s.begin(), s.end(), s.begin(),
		[](unsigned char c) { return std::tolower(c); });
	std::cout << s << std::endl;
	// 2nd
	size_t lungime_maxima = v[0].size(), i_max = 0;
	for (size_t i = 1; i < length; i++)
	{
		if (lungime_maxima < v[i].size())
		{
			lungime_maxima = v[i].size();
			i_max = i;
		}
	}
	std::cout << v[i_max] << "\n";
	// 3rd
	for (size_t i = 0; i < length; i++)
	{
		if (v[i].size()>i) g << v[i][i];
		else g << " ";
	}
	g << "." << std::endl;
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
