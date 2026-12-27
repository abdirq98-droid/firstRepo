#include <iostream>
#include <string>
using namespace std;

int main() {
    string name;
    int age;
    
    cout << "اكتب اسمك: ";
    cin >> name;
    
    cout << "اكتب عمرك: ";
    cin >> age;
    
    if (age >= 18) {
        cout << "أهلاً" << " " << name << "، أنت بالغ." << endl;
}
    else {
        cout << "أهلاً" << " " << name << "، أنت أصغر من 18." << endl;
}

    
    return 0;
}