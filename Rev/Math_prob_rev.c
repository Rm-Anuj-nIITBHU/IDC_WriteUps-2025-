#include <stdio.h>

int main(){
    int perm[21]={18, 6, 20, 8, 11, 12, 14, 13, 16, 7, 10, 3, 15, 17, 4, 1, 2, 19, 5, 0, 9};
    int enc_flag[21]={21, 57, 210, 209, 73, 239, 22, 187, 236, 203, 14, 243, 220, 187, 251, 175, 11, 195, 62, 224, 6};
    unsigned int u=3237998098;
    char flag[21];
    int l=0;

    do{
        u=(u << 7 ^ u);
        u=(u ^ u >> 5);
        u=(u * 8 ^ u);
        
        *(flag + (*(perm+l)))=(char)(*(enc_flag+l)^(char)u);
        l+=1;
    }while(l!=21);

    printf("%s", flag);
    return 0;
}