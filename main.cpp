
#include <iostream>
using namespace std;
double geometric(int n, double r) {
    if (n == 0)
        return 1;   // base case: r^0 = 1

    return (r * geometric(n - 1, r)) + 1;
}

int main() {
    int n;
    double r;

    cout << "n : ";
    cin >> n;

    cout << "r : ";
    cin >> r;

    double result = geometric(n, r);

    cout << "result " << result << endl;

    return 0;
}