// subiectul_22.cpp : This file contains the 'main' function. Program execution begins and ends there.
//

#include <iostream>
#include <fstream>
#include <vector>

std::ifstream f("atestat.in");
std::ofstream g("atestat.out");
std::size_t length;
std::vector<std::pair<std::size_t, std::size_t>> v;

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
	size_t a, b;
	for (size_t i = 0; i < length; i++)
	{
		f >> a >> b;
		v.push_back({ a, b });
	}
	// 1st
	for (size_t i = 0; i < length; i++)
	{
		std::cout << v[i].first << "/" << v[i].second << " ";
	}
	std::cout << std::endl;
	// 2nd
	size_t numaratorul_maxim = v[0].second;
	for (size_t i = 1; i < length; i++)
	{
		if (numaratorul_maxim < v[i].second) numaratorul_maxim = v[i].second;
	}
	for (size_t i = 0; i < length; i++)
	{
		if (numaratorul_maxim == v[i].second) std::cout << v[i].first << "/" << v[i].second << std::endl;
	}
	// 3rd
	for (size_t i = 0; i < length; i++)
	{
		if(Euclid(v[i].first,v[i].second)==1) g << v[i].first << "/" << v[i].second << " ";
	}
	g << std::endl;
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
