#include <iostream>
#include <fstream>
#include <vector>
#include <map>
#include <algorithm>
using namespace std;

int main(int argc, char* argv[]) {
    ifstream in("input.in");
    ofstream out("output.out");

    // count how many times ids appear
    map<int, int> counts;
    int x;
    while (in >> x) {
        counts[x]++;
    }

    // copy into a vector, sort orders by count
    vector<pair<int, int>> sortByCount;
    for (auto& [id, count] : counts) {
        sortByCount.push_back({count, id});
    }

    // largest first
    sort(sortByCount.rbegin(), sortByCount.rend());

    long long part1 = 1;
    // multiply IDs of top 3
    for (int i = 0; i < 3; i++) {
        part1 *= sortByCount[i].second;
    }

    long long part2 = 1;
    // manipulate to sort by least first
    sort(sortByCount.begin(), sortByCount.end());
    for (int i = 0; i < 3; i++) {
        part2 *= sortByCount[i].second;
    }

    out << "Part 1: " << part1 << "\n";
    out << "Part 2: " << part2 << "\n";
}