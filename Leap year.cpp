#include <iostream>
#include <vector>
using namespace std;

#define ll long long
#define vi vector<int>
#define vll vector<long long>

int main()
{
#ifndef ONLINE_JUDGE
    freopen("in.txt", "r", stdin);
    freopen("out.txt", "w", stdout);
#endif

    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int T,Y;

    cin >> T;
    for(int i = 1; i <= T; i++)
    {
        cin >> Y;

        if((Y % 4 == 0 && Y % 100 != 0) || Y % 400 == 0)
        {
            cout << "Case # " << i << ":"<< "leap year" << endl;
        }
        else
        {
            cout << "Case # " << i << ":"<< "not leap year" << endl;
        }
    }
    return 0;
}