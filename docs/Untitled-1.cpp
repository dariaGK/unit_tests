
#include <iostream>
#include <utility>
#include <ctime>
#include <cstdlib>
using namespace std;
void quicksort(int a[][3], int up, int under){
    if(up >= under) return;
    int ind = up + rand() % (under - up + 1);
    int i = up;
    int j = under;
    while(i <= j){
        while((a[i][1] < a[ind][1]) or (a[i][1] == a[ind][1] and a[i][2] < a[ind][2]) or ((a[i][1] == a[ind][1] and a[i][2] == a[ind][2] and i < ind))){
            i++;
        }
        while((a[j][1] > a[ind][1]) or (a[j][1] == a[ind][1] and a[j][2] > a[ind][2]) or ((a[j][1] == a[ind][1] and a[j][2] == a[ind][2] and j > ind))){
            j--;
        }
        if (i <= j){
            swap(a[i], a[j]);
            i++;
            j--;
        }
    }
    quicksort(a,up, j);
    quicksort(a,i,under);
}

int main(){
    int n;
    cin >> n;
    int a[n][3];
    int j = 1;
    for(int i = 0; i < n; i++){
        a[i][0] = j;
        cin >> a[i][1] >> a[i][2];
        j += 1;
    }
    quicksort1(a, 0, n - 1);
    quicksort2(a, 0, n - 1);
    for(int i = 0; i < n; i++){
        cout << a[i][0] << " ";
    }
}